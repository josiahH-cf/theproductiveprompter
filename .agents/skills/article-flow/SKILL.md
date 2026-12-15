---
name: article-flow
description: Start, resume, revise, inspect, or improve The Productive Prompter Article Flow workflow, including evidence-backed author voice, bounded editorial collaboration, article maintenance, and automatic model-release articles. Use for $article-flow, /article-flow, or requests to use Article Flow.
---

Use ChatGPT Work as the default launch and authoring conversation for new articles. Follow the installed pack's `docs/chatgpt-work.md` to bind the original Work conversation, exact model and effort, and writing packets to one native Run on JO. With cloud-only Work, use the private `article-flow work-session` file exchange through the native owner. The same Work conversation receives drafts and the bound questions. Codex can own native verification and publication, or author when Jo requests that entry point.

Run the installed article-flow command with no arguments and follow its returned protocol and exact command arrays. The controller owns task packets, decisions, publication, and live verification.

For ordinary new articles, preserve the supplied seed verbatim in the returned start_command. If no idea was supplied, present the returned question and wait. For an existing run, preserve its stored seed and inspect or resume its run ID. Inspection does not start an article.

For a new-model article or automatic model-release campaign, use the returned model_release_command. It publishes a researched article using the pinned voice guide authorized by the author, verifies it, runs only missing frozen-prompt model/settings trials, and republishes the linked model cards and immutable run pages. This author explicitly authorized automatic approved-voice reuse for model-release articles; ordinary articles retain their voice choice. Supply an exact --model ID only when the user specifies one; never substitute a successor. A custom article seed can be supplied as a UTF-8 --seed-file. Read the final controller report; no live URL is established until verified.

If the command does not resolve, use article-flow.cmd on native Windows or /home/josiah/.local/bin/article-flow in WSL. In Git Bash use article-flow.cmd, including in returned arrays. If Work cannot reach JO, prepare the bound request for the native owner and retain the returned Run ID. Read article-flow --help for inspection or revision commands.

For perform_task, read only the task_packet, create the expected_output, then execute submission_command. Wait for an ongoing stage before resuming or retrying. For a normal human_decision, present all three exact passages through the host's selectable-question tool and wait for the author's actual answer; elapsed time and a preselected option are not answers. Continue with the returned command after selection.

Honor explicit holds and report the failed check or unavailable operation. Use the returned `draft_work` commands to continue editing or reviewing locally or with outside help. Export into a new private folder and return complete Markdown with the recorded base hash. A working check or handoff leaves requests for author judgment, verification and publication to their actual owners. Use `resume-intake` for the original Run after a write interruption.

For a model-release campaign's routine source, citation, or formatting repair that the authorized inputs resolve, follow the returned repair command, obtain its new task packet, submit the repaired current artifact, and resume the campaign. Preserve unaffected content and original experiment records. Ask only for a genuinely missing material decision or source; never invent a gate PASS.

For editorial improvement, use `article-flow editorial --help` and read [the editorial reference](references/editorial.md). The run-pinned compact profile owns voice; the article contract owns audience, register, person, form and author angle. Do not import archived prompt bodies, full profile history or candidate labels into prose instructions. Treat generated articles and selected AI paragraphs as generated evidence, not human-original writing. The goal is reader understanding of what the author means, not agreement or a manufactured thesis or attitude; current runs carry the author's core idea, intended understanding, exact-excerpt firsthand evidence and supplied tone through review.

Follow the EDIT scope in the run's task packet. An ordinary edit considers the whole current article conservatively under its pinned guide and contract; effective passages can stay unchanged. A targeted repair changes only what its bound findings require. Both preserve protected evidence, selected passages and unaffected accepted edits. Older frozen runs retain their original scope; see the installed editorial-system reference for the release boundary.

When the author wants a voice comparison, show the actual A/B/C passages and wait for their answer. Keep draft work available while the question is pending. A choice applies locally and creates a pending reusable-learning proposal. Never supply human reasons or confirmation on the author's behalf. Once the answer arrives, continue automatically through publication; do not introduce another routine approval.


When a question crosses to Dot or another client, retain the returned question_id, question_revision, question_record and every --question-id command argument with the exact passages. The controller stores a pending question; delivery_status unverified is not a receipt. Use the actual supported receiving owner and keep account, host, workspace and session correlated with the Article Flow identity. Native question transport must also retain its actual native question/version. An explicitly authorized parent-supervised relay may return the exact payload through durable task messages and the actual answer through that same saved client session; retain the parent's receipt and delivery/answer acknowledgment without inventing native IDs or claiming automatic attachment. Execute the original bound command only after the actual answer. Do not reconstruct a bare A/B/C command, invent a bridge, claim delivery from a saved file, or silently change clients when requested Dot delivery is unavailable. Report the exact missing or denied operation and preserve the waiting run. Local command access, skill discovery, downstream writing models and cross-client transport are separate capabilities.

For an explicit writing provider/model/effort choice, use --draft-provider with the exact --draft-model, including a choice on the existing Codex provider. Both must qualify for draft, voice probe and edit before starting. This freezes the provider/model pair without rotation or fallback. New explicit-provider assignment receipts also retain configured_reasoning_effort; verify it matches the user's choice and actual client invocation, and stop if route effort drifts. Configuration is not independent server proof of effort. For an agent-hosted route, verify that the actual calling client uses the exact model and effort; a Claude wrapper around a Codex writer does not establish Claude authorship. Do not change credentials or grants to hide an unavailable route.


If the user explicitly delegates an unattended revision, use `revise --unattended-editorial --authorization` with their actual instruction and the scoped request file. Reuse the pinned guide without claiming a human voice choice or quality judgment. This exception applies to that revision only. Honor review-before-publication requests with `--hold-before-publish`; release the hold only within the existing authorization after the required review.

For a published article without a usable completed run, use the verified `revise --published-slug --expected-source-sha256` variant described in the editorial reference. Never resume or mark an old run complete merely to revise its live page. Preserve the verified current first-publication timestamp, source-bound quotations/code and original URL. Collection revisions use article-specific reader/register briefs under one guide and publish serially; approval or publication does not create new human voice evidence.

Use optional AI help for a concrete uncertainty: an argument rehearsal, one focused critic, reader simulation, or local alternatives. Keep one lead writer responsible for accepting/rejecting findings. Missing reasoning and supplied author perspective belong before claim locks; later prose editing preserves effective distinctive phrasing. Simulated readers are hypotheses. A fluent rewrite, successful gate or publication is not proof of author resemblance.

For feedback and weekly improvement, retain actual before/after and deliberately kept passages with the author's reason. Record the actual actor; inferred reasons and author judgments remain pending. Propose at most one scoped reusable change, check retained examples and a different form, then await actual human confirmation. Use maintenance source events on request; do not create schedules or publish merely because a source changed.

For visual review, inspect the actual rendered SVG relationships as well as the prose, plan, caption and alt text. Do not treat a renderer or QA PASS as proof that arrows represent the explanation. For a held editorial article, `amend RUN_ID --diagrams auto|off --reason "SPECIFIC FINDING"` reopens visual planning from EDITORIAL_QA, PACKAGE or PUBLISH_APPROVAL while preserving current prose and renewing downstream verification. The reason is a bound model input. Include a useful corrected diagram or record an article-specific omission; source inspection cannot prove browser appearance.

For a late missing-reasoning finding in a held editorial run, use `amend RUN_ID --reopen-development --reason "SPECIFIC FINDING"` to return to DRAFT and renew downstream checks. Preserve the current article and protected evidence; do not develop content by weakening final-edit locks. A blocked edit with a controller-proven source/lock conflict can use the same explicit upstream recovery; see the editorial reference. Honor the authorized repair limit.

If actual author clarification or new source material changes the approved scope, use `amend RUN_ID --reopen-research --reason "ACTUAL SCOPED CORRECTION AND SOURCE EVIDENCE"` from held editorial review, DRAFT or DEVELOPMENT_REVIEW. This rebuilds research, intent, recipe and brief in the same unpublished run and supplies the correction to every downstream model stage. Preserve the raw seed, current prose and real voice evidence; verify new claims normally and obtain any genuinely new source-bound voice answer. Do not hand-edit frozen briefs or delete an approved addition because an older ledger omits it. An interrupted amendment must resume its original command before dispatch or publication; repeating a completed correction creates no new cycle. Existing publication authorization remains scoped to the resulting checked article.


For a returned post-publication GPT ZIP, read [the revision handoff reference](references/article-flow-revision-prompt.md).
Use `revise --bundle-file RETURNED.zip --unattended-editorial --authorization
ACTUAL_INSTRUCTION --auto --json`. The ZIP contains the article-body Markdown,
exact feedback, private notes, authentic source or a declared missing-source
fallback, and optional semantic diagrams and local captures. The backend checks
and unpacks it; notes and instructions never enter the article. Never ask the
author to paste source.json or article.md. A legacy review ZIP without a manifest
must be inspected, matched to its canonical article and adapted privately with
verified backend source and explicit asset declarations; keep its original files.
Do not guess source identity or publish an undeclared image. A failed check keeps
its owner and candidate; report findings rather than silently rewriting or
resubmitting. Existing copied-block/separate-file intake and revision-export
remain supported. The optional GPT session contextualizes first, confirms its
article identity and any source limitation, asks for thoughts and waits before
editing. Only the author's actual instruction authorizes republication.
