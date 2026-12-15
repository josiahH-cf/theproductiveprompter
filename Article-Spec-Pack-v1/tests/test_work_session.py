"""Exercise the owner-facing Work CLI with a synthetic, unpublished article."""

import contextlib
import io
import json
import os
from pathlib import Path
from unittest import mock

import test_article_flow_v3 as fixtures
import test_editorial_system as editorial_fixtures

af = fixtures.af
REQUEST = "5da271b1-5532-4f3d-9770-fa1b946cbaf0"
CONVERSATION = "https://chatgpt.com/c/de8f4e7a-306d-4e7d-a047-d6369494da86"
MODEL = "gpt-test-sol"


class WorkSessionTests(fixtures.TemporaryRuntime):
    def setUp(self):
        super().setUp()
        path = self.root / "providers.json"
        af.write_json(path, {"provider_config_schema_version": "1.0.0", "providers": [{
            "provider_id": "chatgpt-work", "kind": "agent-hosted", "enabled": True,
            "reasoning_effort": "max", "models": [{"model_id": MODEL,
                "stages": sorted(af.V3_WRITING_STATES), "capabilities": ["structured-output", "long-form"]}],
        }]})
        self.enterContext(mock.patch.dict(os.environ, {"ARTICLE_FLOW_PROVIDER_CONFIG": str(path)}))
        real_routes = af.route_candidates

        def routes(stage, excluded_routes=None):
            if stage in af.V3_WRITING_STATES:
                return real_routes(stage, excluded_routes)
            return fixtures.NoPublishAutomationTests.route_set(self, stage)

        self.enterContext(mock.patch.object(af, "route_candidates", side_effect=routes))
        execute_stage = af.command_execute_stage

        def execute(args):
            _, run = af.load_run(args.run_id)
            if run["state"] in af.V3_WRITING_STATES:
                return execute_stage(args)
            return fixtures.NoPublishAutomationTests.execute_fixture_stage(self, args)

        self.enterContext(mock.patch.object(af, "command_execute_stage", side_effect=execute))
        self.publish = self.enterContext(mock.patch.object(
            af, "command_publish_execute", side_effect=AssertionError("Work fixture must never publish"),
        ))
        self.request = self.root / "request.json"
        self.values = {"interface": "article-flow-work-session-v1", "request_id": REQUEST,
                       "conversation_url": CONVERSATION, "model": MODEL, "effort": "max",
                       "seed": "A fixture handoff.\r\nPreserve the original text. "}
        af.write_json(self.request, self.values)
        self.observed = ["--observed-conversation", CONVERSATION, "--observed-model", MODEL,
                         "--observed-effort", "max", "--observed-label", "Synthetic Work Max"]

    def cli(self, *args):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            code = af.main([*args, "--json"])
        return code, json.loads(stream.getvalue())

    def launch(self):
        return self.cli("work-session", "launch", "--request", str(self.request),
                        "--hold-before-publish", *self.observed)

    def stage_value(self, stage, directory, run):
        return editorial_fixtures.CurrentAutomationTests().stage_value(stage, directory, run)

    def export_and_return(self, run_id, stage, include):
        path = self.root / f"{stage}.json"
        code, packet = self.cli("work-session", "packet", run_id, "--output", str(path),
                                "--include-input", include)
        self.assertEqual(code, 0, packet)
        value = af.load_json(path)
        self.assertEqual((value["run_id"], value["stage"], value["conversation_url"]),
                         (run_id, stage, CONVERSATION))
        self.assertEqual({x["id"] for x in value["inputs"] if "utf8" in x}, {include})
        self.assertFalse(any("path" in x for x in value["inputs"]))
        directory, run = af.load_run(run_id)
        raw = self.stage_value(stage, directory, run)
        output = self.root / f"{stage}.return"
        if isinstance(raw, dict):
            af.write_json(output, raw)
        else:
            output.write_bytes(raw.encode("utf-8"))
        args = ("work-session", "return", run_id, "--packet", packet["handoff_sha256"],
                "--file", str(output), "--output-sha256", af.sha256_path(output), *self.observed)
        return args, output

    def test_work_launch_exchange_voice_and_publication_hold(self):
        code, launched = self.launch()
        self.assertEqual(code, 0, launched)
        run_id = launched["run_id"]
        self.assertEqual(self.launch(), (code, launched))
        self.assertEqual(self.cli("work-session", "status", REQUEST), (code, launched))
        self.assertEqual(af.artifact_path(*af.load_run(run_id), "seed").read_bytes(),
                         self.values["seed"].encode("utf-8"))
        self.assertEqual(launched["transport"], "operator-carried-files")
        self.assertEqual(launched["requested"], launched["observed"]["route"])

        code, waiting = self.cli("advance", run_id)
        self.assertEqual((code, waiting.get("state")), (af.EXIT_WAITING, "DRAFT"), waiting)
        args, output = self.export_and_return(run_id, "DRAFT", "brief")
        directory, run = af.load_run(run_id)
        _, native = af.current_packet(directory, run)
        expected = native["expected_outputs"][0]["path"]
        af.immutable_write(Path(expected), output.read_bytes())
        code, bypass = self.cli("submit", run_id, "--stage", "DRAFT", "--file", expected)
        self.assertEqual(code, af.EXIT_APPROVAL, bypass)

        code, first = self.cli(*args)
        self.assertEqual(code, 0, first)
        self.assertEqual(first["work_return"]["outcome"], "PASS")
        self.assertEqual(first["work_return"]["output_sha256"], af.sha256_path(output))
        revision = self.cli("work-session", "status", REQUEST)[1]["run_revision"]
        replay_code, replay = self.cli(*args)
        self.assertEqual(replay_code, 0, replay)
        self.assertTrue(replay["replayed"])
        self.assertEqual(replay["gate_receipt_sha256"], first["work_return"]["gate_receipt_sha256"])
        self.assertEqual(self.cli("work-session", "status", REQUEST)[1]["run_revision"], revision)
        output.write_bytes(output.read_bytes() + b"\nDifferent result.")
        self.assertEqual(self.cli(*args)[0], af.EXIT_INTEGRITY)
        changed_return = (*args[:8], af.sha256_path(output), *args[9:])
        self.assertEqual(self.cli(*changed_return)[0], af.EXIT_INTEGRITY)

        code, waiting = self.cli("advance", run_id)
        self.assertEqual((code, waiting["state"]), (af.EXIT_WAITING, "VOICE_PROBE"), waiting)
        args, _ = self.export_and_return(run_id, "VOICE_PROBE", "voice-anchor")
        code, question = self.cli(*args)
        self.assertEqual((code, question["action"]), (af.EXIT_WAITING, "human_decision"), question)
        self.assertEqual(question["delivery_status"], "unverified")
        self.assertEqual(set(question["selection_commands"]), {"A", "B", "C"})
        self.assertEqual(self.cli("next", run_id)[1]["question_revision"], question["question_revision"])
        self.assertFalse(af.artifact(af.load_run(run_id)[1], "voice-learning"))
        invalid = self.cli("choose-voice", run_id, "B", "--question-id", "Q-stale", "--no-auto")
        self.assertEqual(invalid[0], af.EXIT_APPROVAL, invalid)
        # Test data stands in for the real operator's choice in this fixture.
        code, _ = self.cli("choose-voice", run_id, "B", "--question-id", question["question_id"], "--no-auto")
        self.assertEqual(code, 0)
        code, waiting = self.cli("advance", run_id)
        self.assertEqual((code, waiting["state"]), (af.EXIT_WAITING, "EDIT"), waiting)
        args, _ = self.export_and_return(run_id, "EDIT", "editorial-context")
        self.assertEqual(self.cli(*args)[0], 0)
        code, held = self.cli("advance", run_id)
        self.assertEqual((code, held["state"]), (af.EXIT_WAITING, "PUBLISH_APPROVAL"), held)
        directory, run = af.load_run(run_id)
        self.assertIsNone(af.artifact(run, "publish-approval"))
        self.publish.assert_not_called()
        evidence = af.load_json(directory / "package/private/writing-provenance.json")
        self.assertEqual({row["stage"] for row in evidence["agent_hosted_acceptances"]}, af.V3_WRITING_STATES)
        self.assertTrue(all(row["work_return"]["receipt"]["observed"]["conversation_url"] == CONVERSATION
                            for row in evidence["agent_hosted_acceptances"]))
        self.assertFalse(any(CONVERSATION.encode() in path.read_bytes()
                             for path in (directory / "package/site").rglob("*") if path.is_file()))

    def test_launch_rejects_drift_and_recovers_a_lost_reply(self):
        wrong = [token if token != "max" else "high" for token in self.observed]
        code, _ = self.cli("work-session", "launch", "--request", str(self.request), *wrong)
        self.assertEqual(code, af.EXIT_APPROVAL)
        self.assertFalse(af.runs_root().exists())

        start = af.command_start

        def lose_reply(args):
            start(args)
            raise af.FlowError("Fixture dropped response after intake", af.EXIT_WAITING)

        with mock.patch.object(af, "command_start", side_effect=lose_reply):
            self.assertEqual(self.launch()[0], af.EXIT_WAITING)
        _, receipt = self.cli("work-session", "status", REQUEST)
        self.assertEqual(receipt["state"], "RESEARCH_PLAN")
        self.assertEqual(self.launch(), (0, receipt))
        self.assertEqual(len(list(af.runs_root().glob("AF-*"))), 1)
        af.write_json(self.request, {**self.values, "seed": "A conflicting request."})
        self.assertEqual(self.launch()[0], af.EXIT_INTEGRITY)
