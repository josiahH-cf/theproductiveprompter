"""Private, operator-carried handoffs between ChatGPT Work and Article Flow."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any


PROVIDER = "chatgpt-work"
INTERFACE = "article-flow-work-session-v1"
UUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
CONVERSATION = rf"https://chatgpt\.com/c/{UUID}"
TEXT_INPUTS = {
    "article", "article-recipe", "brief", "claim-ledger", "current-article", "draft",
    "editorial-context", "intent", "locked-fields", "naturalization-directive",
    "research", "seed", "verified-claim-ledger", "visual-manifest", "voice-anchor",
}


def parser(sub: Any, add_json: Any) -> None:
    root = sub.add_parser("work-session", help="Carry an exact ChatGPT Work handoff to the local owner.")
    commands = root.add_subparsers(dest="work_session_command", required=True)
    launch = commands.add_parser("launch", help="Reserve or recover one run for a Work request.")
    launch.add_argument("--request", required=True, type=Path)
    launch.add_argument("--hold-before-publish", action="store_true")
    status = commands.add_parser("status", help="Read the run receipt for an original Work request ID.")
    status.add_argument("request_id")
    export = commands.add_parser("packet", help="Write only the Work inputs reviewed by the local owner.")
    export.add_argument("run_id")
    export.add_argument("--output", required=True, type=Path)
    export.add_argument("--include-input", action="append", default=[], metavar="INPUT_ID")
    submit = commands.add_parser("return", help="Validate one exact response from the same Work conversation.")
    submit.add_argument("run_id")
    submit.add_argument("--packet", required=True, metavar="HANDOFF_SHA256")
    submit.add_argument("--file", required=True, type=Path)
    submit.add_argument("--output-sha256", required=True, help="SHA-256 reported for the returned Work file.")
    submit.add_argument("--existing-draft", action="store_true",
                        help="Use a pre-existing Work manuscript as a DRAFT candidate, with its original provenance.")
    for command in (launch, submit):
        command.add_argument("--observed-conversation", required=True)
        command.add_argument("--observed-model", required=True)
        command.add_argument("--observed-effort", required=True)
        command.add_argument("--observed-label", required=True, help="Exact visible model and effort label.")
    for command in (launch, status, export, submit):
        add_json(command)


def request_path(af: Any, request_id: str) -> Path:
    if not re.fullmatch(UUID, request_id):
        raise af.FlowError("Work request ID must be a lowercase UUID", af.EXIT_USAGE)
    return af.runs_root() / ".work-sessions" / f"{request_id}.json"


def route(model: str, effort: str) -> dict:
    return {"provider": PROVIDER, "kind": "agent-hosted", "model": model, "reasoning_effort": effort}


def observation(af: Any, args: argparse.Namespace, conversation: str, requested: dict) -> dict:
    observed = route(args.observed_model, args.observed_effort)
    if (args.observed_conversation != conversation or observed != requested
            or not args.observed_label.strip()):
        raise af.FlowError("Observed Work conversation, model and effort must match the request", af.EXIT_APPROVAL)
    return {
        "basis": "local-operator-observed-work-ui",
        "conversation_url": conversation,
        "route": observed,
        "visible_label": args.observed_label,
    }


def run_binding(af: Any, run: dict) -> dict:
    binding = run.get("run_overrides", {}).get("work_session")
    if not isinstance(binding, dict) or binding.get("run_id") != run["run_id"]:
        raise af.FlowError("Run has no bound ChatGPT Work request", af.EXIT_USAGE)
    return binding


def request_receipt(af: Any, binding: dict) -> dict:
    directory = af.run_dir(binding["run_id"])
    result = {**binding, "ok": True, "status": "reserved"}
    if not (directory / "run.json").is_file():
        return result
    _, run = af.load_run(binding["run_id"])
    if run_binding(af, run) != binding:
        raise af.FlowError("Work request or owner binding changed", af.EXIT_INTEGRITY)
    result.update(state=run["state"], status=run["status"],
                  run_revision=(run.get("applied_event_head") or {}).get("event_hash"))
    if run["state"] not in {"NEW", "INTAKE"}:
        result["next_command"] = ["article-flow", "advance", run["run_id"], "--json"]
    return result


def qualify(af: Any, requested: dict) -> None:
    af.validate_draft_model(requested["model"], PROVIDER)
    for stage in sorted(af.V3_WRITING_STATES):
        candidates = af.route_candidates(stage)["candidates"]
        if not any(item.get("eligible") and all(item.get(k) == v for k, v in requested.items())
                   for item in candidates):
            raise af.FlowError(f"Exact Work route and effort are unavailable for {stage}", af.EXIT_WAITING)


def launch(af: Any, args: argparse.Namespace) -> dict:
    value = af.load_json(args.request)
    fields = {"interface", "request_id", "conversation_url", "model", "effort", "seed"}
    if (not isinstance(value, dict) or set(value) != fields or value["interface"] != INTERFACE
            or any(not isinstance(item, str) or not item.strip() for item in value.values())
            or not re.fullmatch(CONVERSATION, value["conversation_url"])):
        raise af.FlowError("Expected a Work request with exact conversation URL, model, effort and seed", af.EXIT_USAGE)
    request_id = value["request_id"]
    path = request_path(af, request_id)
    requested = route(value["model"], value["effort"])
    observed = observation(af, args, value["conversation_url"], requested)
    identity = {
        "interface": INTERFACE, "request_id": request_id,
        "request_sha256": af.sha256_bytes(af.canonical_json(value)),
        "seed_sha256": af.sha256_bytes(value["seed"].encode("utf-8")),
        "conversation_url": value["conversation_url"],
        "requested": requested, "observed": observed,
        "transport": "operator-carried-files", "hold_before_publish": args.hold_before_publish,
    }
    with af.shared_lock(path.with_suffix(".lock")):
        if path.exists():
            binding = af.load_json(path)
            if not all(binding.get(k) == v for k, v in identity.items()):
                raise af.FlowError("Work request ID is already reserved for different inputs", af.EXIT_INTEGRITY)
        else:
            qualify(af, requested)
            binding = {
                **identity, "run_id": af.new_run_id(value["seed"]),
                "owner": {"controller_version": af.CONTROLLER_VERSION,
                          "source_commit": af.release_source_commit(),
                          "execution_namespace": af.lock_namespace()},
            }
            af.write_json_immutable(path, binding)
        directory = af.run_dir(binding["run_id"])
        if not directory.exists():
            qualify(af, requested)
            af._silent_command(af.command_start, argparse.Namespace(
                seed=value["seed"], seed_file=None, slug=None, draft_provider=PROVIDER,
                draft_model=value["model"], hold_before_publish=args.hold_before_publish,
                auto=False, json=True, _work_session=binding,
            ))
        else:
            current = request_receipt(af, binding)
            if current["status"] == "reserved":
                raise af.FlowError("The reserved Run directory is incomplete; reconcile that identity",
                                   af.EXIT_WAITING, current)
            if current["state"] in {"NEW", "INTAKE"}:
                qualify(af, requested)
                af._silent_command(af.command_resume_intake, argparse.Namespace(
                    run_id=binding["run_id"], seed_file=None, draft_model=None, draft_provider=None,
                    use_rotation=False, json=True,
                ))
        return request_receipt(af, binding)


def checked_turn(af: Any, run: dict, packet: dict, selected: dict) -> dict:
    binding = run_binding(af, run)
    if packet["stage"] not in af.V3_WRITING_STATES or any(
        selected.get(k) != v for k, v in binding["requested"].items()
    ):
        raise af.FlowError("Task doesn't match the bound Work writing route", af.EXIT_APPROVAL)
    return binding


def writing_task(af: Any, run: dict, stage: str) -> bool:
    return stage in af.V3_WRITING_STATES and bool(run.get("run_overrides", {}).get("work_session"))


def task_action(af: Any, run: dict, packet: dict, packet_sha: str) -> dict:
    binding = checked_turn(af, run, packet, packet["selected_route"].get("chosen") or {})
    run_id = run["run_id"]
    return {
        "action": "work_writing_task", "run_id": run_id, "state": packet["stage"],
        "attempt": packet["attempt"], "native_packet_sha256": packet_sha,
        "work_request_id": binding["request_id"], "conversation_url": binding["conversation_url"],
        "route": binding["requested"],
        "command": ["article-flow", "work-session", "packet", run_id, "--output",
                    "<new private Work packet file>", "--json"],
    }


def export_packet(af: Any, args: argparse.Namespace) -> dict:
    directory, run = af.load_run(args.run_id)
    with af.run_lock(directory, run):
        stage = run["state"]
        if stage not in af.V3_WRITING_STATES or run["status"] != "WAITING_MODEL":
            raise af.FlowError("The run is not waiting for a Work writing task", af.EXIT_WAITING)
        item = af.latest_task_packet_item(directory, run, stage)
        path, packet, issue = af.validate_recorded_task_packet(directory, run, item or {})
        if issue or path is None or packet is None:
            raise af.FlowError("No intact Work writing task is dispatched", af.EXIT_INTEGRITY, issue)
        selected = packet["selected_route"].get("chosen") or {}
        binding = checked_turn(af, run, packet, selected)
        packet_sha = item["sha256"]
        attempt = packet["attempt"]
        dispatch = af.task_packet_dispatch_sequence(directory, run, stage, attempt, path)
        if dispatch is None or af.task_packet_gate_consumed(directory, run, stage, attempt, packet_sha, dispatch):
            raise af.FlowError("Task dispatch is missing or already consumed", af.EXIT_WAITING)
        chosen_inputs = set(args.include_input)
        inputs = {item["id"]: item for item in packet["inputs"]}
        if chosen_inputs - inputs.keys() or chosen_inputs - TEXT_INPUTS:
            raise af.FlowError("Only reviewed, shareable inputs from the exact task may be included", af.EXIT_USAGE,
                               {"allowed_inputs": sorted(inputs.keys() & TEXT_INPUTS)})
        portable_inputs = []
        for name, item in inputs.items():
            exported = {"id": name, "sha256": item["sha256"]}
            if name in chosen_inputs:
                data = Path(item["path"]).read_bytes()
                if af.sha256_bytes(data) != item["sha256"]:
                    raise af.FlowError(f"Work writing input changed: {name}", af.EXIT_INTEGRITY)
                exported["utf8"] = data.decode("utf-8")
            portable_inputs.append(exported)
        context = {k: packet[k] for k in ("objective", "reader_job", "constraints",
                                          "success_criteria", "non_authorities", "stop_conditions")}
        if "repair_context" in packet:
            context["repair_findings"] = [
                {k: item[k] for k in ("criterion", "location", "finding", "repair_instruction")}
                for item in packet["repair_context"]["findings"]
            ]
        result = {
            "interface": INTERFACE, "run_id": run["run_id"], "stage": stage, "attempt": attempt,
            "request_id": binding["request_id"], "conversation_url": binding["conversation_url"],
            "native_packet_sha256": packet_sha, "dispatch_sequence": dispatch, "route": binding["requested"],
            "context": context, "inputs": portable_inputs,
            "expected_output": {k: v for k, v in packet["expected_outputs"][0].items() if k != "path"},
        }
        handoff = af.sha256_bytes(af.canonical_json(result))
        af.write_json_immutable(args.output, {**result, "handoff_sha256": handoff})
        receipt_type = f"work-packet:{handoff}"
        if not af.artifact(run, receipt_type):
            receipt_path = directory / "receipts" / f"work-packet-{handoff}.json"
            receipt = {k: v for k, v in result.items() if k not in {"context", "inputs", "expected_output"}}
            receipt["handoff_sha256"] = handoff
            receipt["export_sha256"] = af.sha256_path(args.output)
            receipt["shared_input_ids"] = sorted(chosen_inputs)
            receipt["execution_namespace"] = af.lock_namespace()
            af.write_json_immutable(receipt_path, receipt)
            af.record_artifact(directory, run, receipt_path, receipt_type, {"actor": "controller"})
            af.save_run(directory, run)
        return {"ok": True, "run_id": run["run_id"], "stage": stage, "attempt": attempt,
                "handoff_sha256": handoff, "file": str(args.output), "input_ids": sorted(inputs),
                "eligible_input_ids": sorted(inputs.keys() & TEXT_INPUTS)}


def read_packet_receipt(af: Any, directory: Path, run: dict, handoff: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{64}", handoff):
        raise af.FlowError("Expected the exact Work handoff SHA-256", af.EXIT_USAGE)
    from editorial_context import checked_json

    receipt = checked_json(af, directory, run, f"work-packet:{handoff}")
    if not receipt or receipt.get("handoff_sha256") != handoff or receipt.get("run_id") != run["run_id"]:
        raise af.FlowError("Work packet is unknown to this run", af.EXIT_INTEGRITY)
    return receipt


def return_type(receipt: dict) -> str:
    return f"work-return:{receipt['native_packet_sha256']}"


def reply(af: Any, directory: Path, run: dict, receipt: dict, incoming: dict) -> dict | None:
    from editorial_context import checked_json

    existing = checked_json(af, directory, run, return_type(receipt))
    if not existing:
        return None
    if existing != incoming:
        raise af.FlowError("This Work task already has a different exact return", af.EXIT_INTEGRITY)
    stage, attempt, packet_hash = receipt["stage"], receipt["attempt"], receipt["native_packet_sha256"]
    gate, issue = af.validated_gate_receipt_for_attempt(directory, run, stage, attempt, packet_hash,
                                                       receipt["dispatch_sequence"])
    if issue:
        raise af.FlowError("Work return needs exact-run reconciliation", af.EXIT_WAITING, issue)
    if not gate:
        return None
    committed = af.task_packet_gate_consumed(directory, run, stage, attempt, packet_hash,
                                            receipt["dispatch_sequence"])
    item = af.artifact(run, return_type(receipt))
    return {
        "ok": committed, "run_id": run["run_id"], "stage": stage, "state": run["state"],
        "status": run["status"], "outcome": gate["receipt"]["outcome"],
        "return_receipt_sha256": item["sha256"], "gate_receipt_sha256": gate["item"]["sha256"],
        "output_sha256": existing["output_sha256"], "handoff_sha256": receipt["handoff_sha256"],
        "action": "read_existing_outcome" if committed else "reconciliation_required",
        "next_command": ["article-flow", "next", run["run_id"], "--json"],
    }


def return_packet(af: Any, args: argparse.Namespace) -> tuple[int, dict]:
    directory, run = af.load_run(args.run_id)
    binding = run_binding(af, run)
    receipt = read_packet_receipt(af, directory, run, args.packet)
    observed = observation(af, args, binding["conversation_url"], binding["requested"])
    if args.existing_draft and receipt["stage"] != "DRAFT":
        raise af.FlowError("An existing Work manuscript can only be proposed at DRAFT", af.EXIT_APPROVAL)
    output_hash = af.sha256_path(args.file)
    if output_hash != args.output_sha256.lower():
        raise af.FlowError("Returned file bytes do not match the Work output hash", af.EXIT_INTEGRITY)
    incoming = {
        **receipt, "observed": observed, "output_sha256": output_hash,
        "authorship_basis": "existing-work-draft" if args.existing_draft else "current-work-task",
    }
    prior = reply(af, directory, run, receipt, incoming)
    if prior:
        return (af.EXIT_OK if prior["ok"] else af.EXIT_WAITING), {**prior, "replayed": True}
    try:
        code, result = af._silent_command(af.command_submit, argparse.Namespace(
            run_id=args.run_id, stage=receipt["stage"], file=str(args.file), json=True, _work_return=incoming,
        ))
    except af.FlowError:
        _, run = af.load_run(args.run_id)
        prior = reply(af, directory, run, receipt, incoming)
        if prior:
            return (af.EXIT_OK if prior["ok"] else af.EXIT_WAITING), {**prior, "replayed": True}
        raise
    _, run = af.load_run(args.run_id)
    committed = reply(af, directory, run, receipt, incoming)
    return code, {**(result or {}), "work_return": committed}


def record_return(af: Any, directory: Path, run: dict, packet: dict, packet_hash: str,
                  dispatch: int, source_hash: str, incoming: dict | None) -> None:
    """Called by native submit under its lock before an output is adopted."""
    expected = writing_task(af, run, packet["stage"])
    if not expected and incoming is None:
        return
    if not expected or incoming is None:
        raise af.FlowError("This writing task requires a bound Work return", af.EXIT_APPROVAL)
    selected = packet["selected_route"].get("chosen") or {}
    binding = checked_turn(af, run, packet, selected)
    handoff = read_packet_receipt(af, directory, run, incoming["handoff_sha256"])
    if (handoff["native_packet_sha256"] != packet_hash or handoff["dispatch_sequence"] != dispatch
            or handoff["stage"] != packet["stage"] or handoff["attempt"] != packet["attempt"]
            or handoff["request_id"] != binding["request_id"]
            or handoff["execution_namespace"] != af.lock_namespace()
            or not all(incoming.get(k) == v for k, v in handoff.items())
            or incoming["output_sha256"] != source_hash):
        raise af.FlowError("Work return is stale or its artifact bytes changed", af.EXIT_INTEGRITY)
    kind = return_type(handoff)
    path = directory / "receipts" / f"work-return-{packet_hash}.json"
    af.write_json_immutable(path, incoming)
    if not af.artifact(run, kind):
        af.record_artifact(directory, run, path, kind, {"actor": "controller"})
        af.save_run(directory, run)


def command(af: Any, args: argparse.Namespace) -> int:
    action = args.work_session_command
    if action == "return":
        code, result = return_packet(af, args)
    else:
        code = af.EXIT_OK
        if action == "launch":
            result = launch(af, args)
        elif action == "packet":
            result = export_packet(af, args)
        else:
            path = request_path(af, args.request_id)
            result = request_receipt(af, af.load_json(path))
    af.emit(result, args.json)
    return code
