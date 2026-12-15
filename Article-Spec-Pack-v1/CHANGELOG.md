# Article-Spec-Pack-v1 Changelog

**Purpose**
Complete record of all changes made during migration from chapter-oriented documentation to article-oriented documentation pack.

**Migration Date:** November 3, 2025
**Migration Source:** `9 Planning Docs - Chapter by Chapter Experiment/`
**Meta-Prompt:** `meta-prompt-plan v2.md`

---

## December 15, 2026 · Article Flow from ChatGPT Work (3.2.29)

- Start new articles in ChatGPT Work. Use the installed JO controller for
  validation and publication, including when a local Codex session owns those
  steps. The documented file exchange supports cloud Work with a native relay.
- Reserve one Run per Work request and return the same receipt after a retry.
  Bind each returned draft, voice probe or edit to its conversation, exact
  controller task, observed route and bytes. Preserve the native voice and
  publication gates and keep handoff receipts in the private package.

## November 26, 2026: Continue Article Flow draft work while verification is pending (3.2.28)

- Preserve the seed and writer request before acquiring the shared model lock. A denied write returns the original Run ID, a recovery command and an export path.
- Add private Markdown and JSON handoffs, bound visual assets, optional private author decisions and open findings. Accept exact returned Markdown independently of stage or editor and detect a stale base.
- Recheck affected ledger rows while retaining dated evidence for unchanged, unambiguous claims. Resume normal verification on the returned draft and keep author judgments and publication scoped to their own evidence.

## November 6, 2026: Deliver bound raster images to provider review (3.2.26)

- Recognize PNG/JPEG task inputs by their bound asset identity even when stored under opaque private filenames. Verify each hash, snapshot immutable bytes, and attach the images through native Codex CLI image inputs instead of decoding binary pixels as UTF-8.
- Keep text/SVG inputs and host-tool restrictions unchanged. Record image IDs, hashes, MIME types and byte sizes in the transport receipt; do not log image bytes or temporary paths. Deduplicate identical inputs and bound images to 5 MiB each, 24 distinct images and 20 MiB total.
- Reject changed or oversized image inputs, image-format mismatches and unknown binary inputs. Explain the separate generated-diagram and imported-capture binding registries to the reviewer. An explicit repair of a blocked provider-only failure with no rejected assessment retries that same stage, without reopening accepted prose or granting a gate PASS.

## November 6, 2026: Keep external verification and draft coverage consistent (3.2.25)

- Reject used web evidence requiring a citation absent from an immutable external candidate before locking it. Require the verifier to use the candidate's existing exact citations or report a genuine unresolved conflict; never rewrite the supplied article silently.
- Recover the exact legacy EDIT citation conflict through `repair RUN G-CLAIMS-VERIFIED`, bound to its unchanged failed carry and original verification task. Reverify normally and renew locks and downstream checks; preserve the candidate, owner and old receipts.
- Resolve prefixed claim-ID groups and bounded ranges in brief coverage against the ledger instead of searching public prose for editorial instructions. Missing IDs, range gaps and unrelated drafts still fail under the unchanged coverage thresholds.

## November 6, 2026: Bound source observations for evidence repairs (3.2.24)

- Add `repair --source-note-file` for a hash-bound rejected research or factual-verification task. Copy the caller's source-access or inspection observations into private immutable evidence, then include them in subsequent model packets.
- Keep original findings, manuscript bytes, source identity, owner, voice questions and gate controls. Notes are corpus data, not author instructions, human-original writing or a PASS; ordinary verification must still resolve every finding.
- Bound notes to 16 KiB each and four per Run. Reject changed task inputs, invalid notes and use outside a current evidence-stage repair. Existing repair calls retain their prior behavior.

## November 6, 2026: Recover rejected controller-owned carries (3.2.23)

- Route `repair RUN GATE` for an unaccepted external controller carry through its own receipt, not a nonexistent model task. Require an intact event history, unchanged bound inputs and source, and a fresh PASS from the real code gate before reopening the same owner.
- Preserve the original failing receipt and candidate bytes, create no writer task or voice judgment, and keep Stops for genuine failures, changed inputs or an already accepted stage. Repeated recovery before continuation reuses its recorded identity.

## November 6, 2026: Revision review ZIPs and local captures (3.2.22)

- Return a downloadable review ZIP and ingestion prompt from `:article-flow-revision`, preserving the contextualize/ask/wait sequence. Include readable article Markdown, exact feedback, private notes, authentic source when available, semantic diagram plans and actual captures.
- Add bounded `revise --bundle-file` intake and explicit PNG/JPEG capture bindings. Keep archive instructions separate from author authorization; verify source, preserve source evidence, reject unsafe archives/asset conflicts, and include capture bytes in package/live checks.
- Resolve brief claim IDs through their actual ledger statements before draft coverage, including IDs longer than two characters; missing references and unrelated drafts still fail.
- Cache missing legacy source exports once under a shared Windows/WSL lock. Recompressed retries retain their source and owner. Existing block/separate-file imports and ordinary voice/build/publication controls remain supported.

## November 5, 2026: Atomic revision ownership and WSL verification (3.2.18)

- Reserve the hashes of an external revision's three separate input files under one durable, cross-host intake owner before creating its Run or reserving a writer. Concurrent submissions and retries after an interrupted installation retain that owner, including interruption before the Run record exists. An incomplete intake cannot dispatch or resume as an ordinary article. Preserve legacy import identities, Stops and existing continuation controls.
- Use Linux Git for read-only object and index access to Windows-created linked worktrees from WSL, resolving their Git directory explicitly and disabling optional index writes. Retain Windows Git for repository mutations and preserve underlying integrity-read errors in diagnostics.
- Add real simultaneous-process, early-interruption, damaged-owner, legacy-retry and Git-routing regressions. Keep the author prompt, feedback, article content, provider configuration and ordinary voice/publication controls unchanged.

## October 29, 2026: Ordinary editing scope and confirmed voice learning (3.2.16)

- Distinguish an ordinary whole-article conservative EDIT from a targeted repair limited to bound findings. The current article remains canonical in both cases; source evidence, selected passages, effective phrasing and unaffected accepted edits stay protected. An ordinary edit can retain the article unchanged when no supported improvement exists.
- Freeze this distinction in new workflow rules `AF-EDIT-001` and `AF-EDIT-002`, retaining workflow 3.2.0 and all older run snapshots and receipts. A controller upgrade does not revise a historical run's editing contract.
- Add frozen rule `AF-VOICE-002` for instruction-only delivery of accepted scoped preferences to new writers. Keep full human confirmation, candidate labels, reasons, examples and regression checks in private immutable learning records; preserve legacy projection envelopes for older snapshots.
- Clarify the same procedure in the mirrored host skills and editorial documentation. Keep author-confirmed reusable learning in the versioned runtime guide, with actual before/after and kept passages, scope, exceptions and retained-example/different-form checks; do not duplicate it as another voice manual or claim independent cross-genre validation.

## October 28, 2026: Agent-hosted writing provenance at packaging (3.2.15)

- Accept an in-session writing submission's existing controller evidence instead of requiring a provider API-call receipt that this route never creates. Validate its hash-chained acceptance, original dispatched task, exact provider/model/configured effort, accepted output and task-bound gate before packaging.
- Keep the evidence private and use its real gate-receipt hashes for package attribution. Preserve ordinary provider call receipts, frozen run definitions, human choices, downstream checks and publication authority. Missing, changed or mismatched host evidence still blocks packaging.
- Describe controller acceptance separately from independent client/server model or effort proof. Do not create API/usage receipts; record unavailable writing-call latency as null instead of measured zero. Retain existing integer-valued history.
- Exercise the current synthetic controller flow through host submission, voice selection and packaging without external publication, plus evidence tampering, identity mismatch, missing evidence and existing command-provider regression.

## October 28, 2026: Exact editorial evidence and repair-origin recovery (3.2.14)

- Preserve the verified QA origin through a verifier's own rejected-output retry, so supported factual changes still return to DRAFT before new locks.
- Recover a legacy quoted-sentence locator only from the intact original review, task, article and affected-surface hash plus a unique link label named by that finding. Preserve its original finding, ER identity and factual owner; never widen evidence to unrelated prose.
- Supply exact current resolution surfaces to QA, including raw Markdown and compact visual JSON. Keep exact excerpts and substantive resolution checks mandatory.
- Add explicit `repair RUN_ID G-EDITORIAL-QA --reassess-editorial-evidence --finding "SPECIFIC REASON"` at an untouched QA-to-verification boundary when the model reported no defects but code rejected its evidence. Verify unchanged material and author/voice authority, open one fresh normal QA window, and preserve rejected receipts. Repeats before task creation and an interrupted recovery reconcile once; changed inputs or already-started work refuse recovery. No gate, author answer or publication approval is created.
- Require claim ledgers to retain every exact current citation locator instead of silently substituting a different URL.

## October 28, 2026: Same-run source and scope reconciliation (3.2.13)

- Add explicit `amend --reopen-research --reason` for actual author/source corrections in unpublished editorial runs, including a failed development checkpoint.
- Rebuild research, intent, recipe and brief in the same run; bind the immutable correction and article baseline into every model stage so downstream reviewers see the authorized scope.
- Preserve seed, selected writer/effort, original article, frozen definitions, human answers and rejected review evidence. Renew bounded attempt windows with new ordinals and normal fact, voice, editorial and publication gates.
- Reconcile identical and interrupted amendments without duplicate cycles; block dispatch/package/publication on an incomplete or changed amendment. No article executes, publishes or acquires an approval through the amendment itself.

## October 28, 2026: Exact configured writing-provider pin (3.2.12)

- Add `--draft-provider` with an exact model for already configured, qualified
  providers, including a genuinely observed Claude agent-hosted session.
- Validate draft, probe and edit eligibility before creating a run; freeze the
  provider/model pair without consuming rotation or offering fallback routes.
  Preserve default assignments, existing providers and frozen historical runs.
- Distinguish actual parent-supervised question receipts from automatic native
  attachment; retain same-session/run correlation without inventing grants.
- Freeze configured writing effort in new explicit-provider assignment receipts, expose it in
  route/stage provenance and hold changed or missing effort on resumption.
  Preserve earlier assignments and use packet effort for Codex CLI execution.

## October 28, 2026: Source-bound cross-client questions (3.2.11)

- Persist immutable pending clarification and voice questions with stable run,
  source and candidate revision identity. Reconnects return the same question;
  regenerated candidates cannot receive an older bound answer.
- Carry the identity in returned clarification, selection and regeneration
  commands and the optional MCP voice gate. Reject unknown, changed, cross-run
  and no-longer-pending questions under the run lock; retain exact clarification
  text and existing committed-selection recovery and automatic continuation.
- Preserve legacy local commands, frozen definitions and publication controls.
  A pending file is explicitly unverified delivery. Document the actual native
  receiving receipt/answer boundary and limited MCP surface without inventing a
  Dot transport, granting access or claiming an end-to-end run.

## October 27, 2026: Exact configured writing-model compatibility (3.2.10)

- Accept an explicit configured writing model outside the unchanged experiment
  rotation only when its current provider route qualifies for draft, voice probe
  and edit, including the existing provider/version canary requirement.
- Hold new explicit models outside the pool when their exact model becomes unavailable.
  Existing frozen runs retain their recorded assignment and fallback policy.
  Existing experiment-pool fallback rules remain. Model identifiers and effort
  remain configured values; an explicit model outside the pool is not substituted.
- Refuse an unsupported explicit choice before creating a new article directory.
  Compatibility checks generate no article or publication.

## October 22, 2026: Faithful expression and reader comprehension (3.2.9)

- Record the author's core idea or question, intended reader understanding, exact-excerpt firsthand evidence and supplied tone at intent review, and reject firsthand or tone excerpts that are not exact author text. Position, tone and anecdotes remain optional; explanatory, exploratory and reference articles need no thesis.
- Project these fields with comprehension, evidence, qualification and tone policies to recipe, brief, draft, development review, edit and QA packets. Research supports facts without replacing the author's subject.
- Add an evidence-based reader takeaway to development review and a reader-paraphrase comprehension review to editorial QA. Missing meaning routes to DRAFT, obscuring prose to EDIT; comprehension stays separate from facts, resemblance and fluency, and a model PASS stays advisory.
- Runs frozen earlier keep their exact contract, guidance and gates; offline material receives the guidance only when it names a target. No new stage, interview, approval gate or phrase list.

## October 15, 2026: Admit an exact reviewed return-arrow correction (3.2.7)

- Permit one explicitly authorized, hash-bound removal of the built-in parallel-review return loops and their dependent stub before a new claim task. Reject arbitrary SVG changes, pending tasks, Stop gates and mismatched source bytes.
- Retain all other asset and prose bytes, immutable history, approval policy and attempt counters. Record the corrected asset and manifest, keep normal verification pending, and preserve the correction during subsequent rendering of the same plan.
- Add regression coverage for preservation, idempotent retries, held refresh, tampering and authority boundaries.

## October 9, 2026: One checked recovery after deployment settles (3.2.6)

- Keep exhausted deployment propagation in LIVE_VERIFICATION. An explicit repair first binds historical failures and the original pushed package/approval to a clean exact remote descendant, then observes exact live bytes for every packaged site file.
- Preserve publication, approval and failed receipts; record a separate settled observation and one durable check allowance. Do not republish to reopen verification. Repeated repair cannot reset the allowance, and concurrent live checks serialize under the run lock.

## October 9, 2026: Preserve legacy discovery cards during revision (3.2.5)

- Resolve older cards through their canonical title link when a controller identifier is absent. Require the canonical scheme, host and effective port for mutation, ignore inert/raw-text markup and bases, and reject duplicate cards, conflicting identifiers and malformed populated fields.
- Update only controller-owned display fields on populated cards; retain thumbnails, categories, classes, featured state and original position, including subsequent revisions. Share URL/card parsing with live discovery verification.

## October 9, 2026: Literal source integrity before claim locks (3.2.4)

- Preserve fenced code and preformatted payloads through visual cleanup/materialization, including blank lines and trailing whitespace. Recheck source evidence before accepting the visualized draft and creating factual locks.
- Permit explicit upstream recovery of an older blocked editorial edit only when intact original evidence and the historical locked draft prove a source/lock conflict. Keep prior artifacts, restore original evidence before new locks, and renew normal downstream verification.
- Verify delayed collection publication against a separately recorded current discovery commit only when it descends from the original publication, matches the remote target, and preserves the exact article, assets, stylesheet and article-owned discovery entries/positions. Never republish stale shared surfaces or rewrite the original approval/receipt.

## October 9, 2026: Revision preservation, bounded repairs and current publication scope (3.2.3)

- Keep referenced challenge and component word limits local instead of rejecting the whole article; retain explicit article limits and source-integrity checks.
- Preserve and render the exact source-bound model-experiment results panel once through normal publication, with a narrow HTML allowlist and rejection of changed, missing or duplicate panels. Arbitrary HTML remains escaped and no trials run.

- Keep current revision prose and the current manifest authoritative; reject omitted controller SVGs restored from historical articles at edit, QA and publication.

- Let an explicit late editorial development finding reopen DRAFT with a bound reason and renewed verification; preserve prior receipts and final-edit locks.

- Refresh publication scope after late amendments before held or automatic approval; reject stale direct approvals.
- Avoid repeating a visual title when its preserved caption already begins with that title.

## October 9, 2026: Rendered visual review and held-article repair (3.2.2)

- Supply the approved visual plan, bound manifest and actual SVG geometry to editorial QA, including existing frozen 3.2 runs; missing or modified assets fail before dispatch.
- Keep topology and capacity instructions on the compact editorial path. State the exact audit/deferral slot order and reject a loop where the explanation is one-way.
- Allow an explicit visual-policy amendment on held editorial articles to reopen visual planning with its recorded reason, preserve current prose and renew downstream verification. Published articles still require a new revision.
- Align the active character rule with the existing narrow source-bound evidence exception. Visual checks and publication do not establish author resemblance or browser appearance.

- Retire visually blind pending QA packets on upgrade, route contextual findings by owned field, and recover older malformed locators only from original hash-bound review evidence while preserving IDs and findings.
- Serialize JSON-LD fields as safe JSON rather than HTML entities, preserving apostrophes, quotes and script delimiters exactly after decoding.

## October 9, 2026: Verified published revision sources (3.2.1)

- Verify current committed/worktree/live bytes before revisions, preserve exact original publication timestamps and support legacy published pages without fabricating a completed parent run.
- Bind source quotations and code to immutable exact evidence; permit their punctuation only under the scoped frozen policy while keeping editable prose and summaries strict.
- Preserve nested code in links, literal placeholder markers and verbatim HTML evidence through safe Markdown rendering. Recheck the baseline before packaging and publication.

## October 9, 2026: Evidence-backed voice and editorial collaboration (3.2.0)

- Freeze effective definitions and supply one compact capstone-backed voice guide before briefing; keep full profile history outside new writer inputs.
- Make passage selections local and reusable feedback pending, with typed actors, scope, exact reasons, regression checks and immutable profile rollback. Retire automatic global learning, feedback-clearing and reactivation code.
- Add development review before factual locks, title/description revision after editing, classified repair routes, explicit material clarification, and bounded same-URL continuity from the latest article.
- Add an isolated, budgeted on-demand AI workbench for rehearsal, focused criticism, local alternatives, reader simulations, matched evaluations, weekly review and source-change maintenance. No scheduled task is created.
- Remove retired carryover instruction bodies, align generated docs and global skill copies, and include editorial regressions in CI. Ordinary voice selection still continues through automatic publication and exact live verification.
- The initial guide is authorized for provisional use. Human cross-genre resemblance and future weekly observations remain pending; no quality judgment is inferred from publication.

## September 9, 2026: Selectable voice choices and automatic publication

- Added a native single-select console handoff for A, B, C with the exact passages, explicit-answer semantics, and free-text regeneration feedback.
- Made voice selection continue through editing, verification, build, push, and live verification by default. Explicit pauses, publication holds, and capability blockers remain effective; `--no-auto` records a choice without continuing.
- Aligned the entrypoint protocol, machine workflow, house policy, generated instructions, and operational guide; exercised default selection through the full no-publish fixture.
- Preserve the latest accepted article in repair packets so a later adjustment cannot accidentally restart from the pre-selection draft. Treat external-link connection failures as bounded retryable failures, with an audited recovery window once connectivity returns; every live check still has to pass.

## September 9, 2026: Useful diagrams and paragraph placement

- Aligned active workflow rules, recipe guidance, task packets, schemas, and publication validation around including diagrams if and when useful. Auto and optional plans may be empty with an article-specific reason; required and off remain explicit article-specific constraints.
- Added exact paragraph placement for continuous prose and a branching-effects renderer for one premise with two competing effects and a combined implication. Included visuals retain accessibility, claim provenance, asset coverage, metadata, and hash checks through publication.
- Added an audited diagram-policy amendment before rendering so the operator can revise an approved recipe without replacing the article or its history.
- Fixed Windows Unicode decoding in the model adapter and added regressions for useful and omitted visuals, ambiguous placement, provenance, missing assets, immutable recipe amendments, and transport encoding.
- Closed a verification gap exposed while resuming the article: a ledger that reports an evidence escalation or omits sources still cited in the article now fails instead of advancing to voice selection.

## September 2, 2026: Article Flow workflow 3.1.0 (controller 3.1.0)

Implemented the correction loop proved necessary by the first workflow 3 article, while retaining the voice decision as the only routine human pause.

- Added a model-authored visual plan followed by a deterministic, controller-owned SVG renderer. Visuals use a bounded vocabulary, exact heading placement, accessible titles and descriptions, and SHA-256 bindings carried through packaging and live verification.
- Added native Markdown tables, safe images, explicit hard line breaks, entity handling, responsive table and figure styles, and continued raw-HTML escaping. The publication package now includes the reviewed stylesheet and article assets.
- Reduced the voice model's job to three genuinely distinct paragraphs over a controller-selected opening or thesis anchor. Candidate IDs, source and passage hashes, comparison order, artifact bindings, and held-out instructions are now controller-owned.
- Added an operator path to reject all three voice candidates and regenerate them without applying voice learning. A selected candidate remains the only normal human gate.
- Separated content rejection from provider failure. A schema or editorial rejection consumes the bounded repair window but does not make an otherwise healthy model route ineligible; provider failures still drive model fallback.
- Compacted provider prompts without changing the immutable task packet. The adapter includes the article recipe and normative output schema once instead of repeating each inside the packet and transport instructions.
- Added immutable published-article feedback. A rejected article becomes negative evidence, active provisional rules derived from the affected learning history are retired, prior profile files remain intact, and a new field-note-oriented provisional rule is activated.
- Added first-class same-URL correction runs. The historical seed remains immutable, the correction request is a separate hash-bound input with explicit precedence, the original publication date and page position are retained, and modified metadata is updated.
- Replaced loose live checks with attempt-specific receipts over the exact article, discovery surfaces, and visual bytes. Deployment propagation retries use a bounded 10/20/40-second schedule; permanent validation failures block immediately, and a fourth failed propagation check ends the retry window.
- Archived the exact workflow 3.0.0 authority for resumability and regenerated the human workflow view from the 3.1 machine definition.
- Added `VISUAL_PLAN` to the enabled controller-hosted model route and every matching provider example. The real correction run exposed that the state existed in the workflow but had no executable route, so active-session automation stopped at a task packet instead of rendering the planned visuals. A pending agent-hosted packet is now durably retired and reminted when an eligible controller route becomes available after an upgrade, and doctor checks every model stage for an automatable route instead of checking research alone.
- Kept source identity stable through post-edit verification. Verification packets now require exactly one source locator per claim, tell the second verifier to preserve the accepted locator for unchanged claims, and reserve qualifications for the wording or supporting excerpt instead of concatenating them into a URL field.
- Recovered same-state directed repairs correctly. When a code-owned finding sends a post-edit ledger back to post-edit verification instead of the workflow's broader article-rewrite destination, the repair context now records that effective destination; runs written by the earlier 3.1 build are normalized from their hash-bound findings during replay.
- Made rendered visuals authoritative before claim locking. The deterministic renderer now replaces model-guessed image blocks in the draft with the manifest's exact public SVG paths and captions, image links are excluded from factual-link locking, and packaging rematerializes canonical visual Markdown before inserting one hash-bound accessible HTML figure. This prevents broken placeholder assets, stale package Markdown, and duplicate diagrams.
- Preserved direct operator amendments through editorial repair. If editorial QA finds a bounded issue in an operator-authored article, the controller now stops with a scoped `amend` instruction instead of silently sending the whole article through a writing model; the amended article then repeats claim verification and editorial QA. This exceptional correction path does not add a routine human gate, so voice selection remains the workflow's only normal pause.
- Made compact comparison tables readable at phone widths. The safe Markdown renderer now records each table's column count, and the publication stylesheet gives three-column tables a fixed responsive layout instead of hiding the decision column behind an unannounced horizontal pan. Wider tables retain the bounded scroll wrapper.
- Stopped console reconstructions from silently dropping planned rows. The deterministic renderer now fits up to seven bounded labels inside the visual, with regression coverage for the request, all four clarifying questions, and the observed recurrence marker used by this correction run.
- Added a safe held-publication visual refresh. Rendered source assets and their manifest are now content-addressed by both the approved plan and their output bytes, so a deterministic renderer upgrade creates new immutable evidence instead of colliding with an older artifact. `render-visuals --refresh` is limited to `PUBLISH_APPROVAL`, keeps the approved plan and article unchanged, records both manifest hashes, and returns the run to `PACKAGE` without reopening the voice gate.
- Classified article-derived live checks by their exact-byte dependency. During a normal Pages rollout, stale article bytes can also carry an old embedded revision or old links; those findings now remain bounded propagation retries, and external links are inspected only after the deployed article matches the approved bytes. Current bytes with broken markup still block immediately.
- Allowed one model to retain multiple hash-approved canary receipts and select the receipt matching the active Codex CLI version. Windows and WSL can now remain independently release-ready when their native CLIs differ, without overwriting or weakening either host's isolated transport evidence.

**Maturity note:** The new contracts and no-publish path are covered by regression tests. Release acceptance additionally requires a real same-URL correction of the article that exposed these defects, desktop and mobile visual inspection, and exact live-byte verification.

---

## September 2, 2026: Article Flow workflow 3.0.0 (controller 3.0.0)

Defects found by the first full live run of the workflow 3 pipeline, from intake through a published article. The regression suite was green before this work; every item below was reachable only by running the workflow end to end against real providers.

- Reconciled an interrupted voice gate. The approved probe was recorded over the `voice-probe` artifact type, so a crash between the durable operator selection and its state transition left the three-candidate authority unreachable and made every retry fail `operator_selection_authority`. The candidates are now preserved under `voice-probe-candidates`, a durable selection plus its passing receipt is recognized as a committed human decision, retrying the same choice completes exactly one transition without duplicating selection or learning evidence, a conflicting choice fails closed, and `advance` reconciles instead of redispatching a probe task.
- Stopped `command_submit` re-reading the model output file after the single snapshot its model-call receipt validated. The re-read reopened the exact time-of-check to time-of-use window that snapshot exists to close.
- Made a malformed evidence source URL fail closed instead of crashing the controller. `http.client.InvalidURL` derives from `HTTPException` rather than `OSError` or `ValueError`, so a claim citing several URLs joined into one field escaped `fetch_url` and aborted the run with an unhandled traceback. A distinct negative status keeps a broken source from being misreported as an unreachable host, which the evidence gate accepts.
- Made `G-DRAFT-COVERAGE` check coverage. The brief's required `claims_to_support` was written and never read, so a draft that declined to write anything passed with no findings and carried an empty article through claim verification to the operator's only manual gate. Coverage is measured on distinctive-term overlap with deliberately forgiving bounds, because a rough draft may paraphrase and a false rejection consumes one of three attempts.
- Stopped offering the voice choice for a probe its own gate rejected. The produced artifact is recorded before the gate receipt, so a rejected probe was presented as the human decision, choosing was refused as an integrity failure, and the repair window the rejection opened never dispatched its next attempt.
- Allowed naturalization to add a required citation the draft never carried. Claim verification can accept a claim the draft did not cite, and the citation gate then requires that URL while `urls` is a locked token category compared for exact equality, which made the two gates unsatisfiable together. The locked record now names the permitted additions and the gate subtracts them before comparing.
- Locked verified values rather than how often they are said. Locked tokens were compared as lists including duplicates, so mentioning an unchanged value one more time counted as altering it. Introducing, altering, and dropping a value all still fail.
- Named the claim and the exact URL a lost citation needs. Repair context carries gate findings verbatim to the next attempt, and the previous message identified neither the claim nor the string.
- Closed a stage's bounded repair window when its gate passes, and derived that floor from the last settled gate so runs already recorded recover. POST_EDIT_CLAIM_VERIFICATION and EDITORIAL_QA declare EDIT as their repair state, so their own baselines were never advanced and each could execute only max_attempts times in an entire run: a live run escalated as attempt_window_exhausted reporting two attempts of two with zero rejections. An exhausted-window stop is now also lifted when its window reopens, while the many integrity paths that persist BLOCKED are deliberately never lifted automatically.
- Stopped counting the active host as a routing alternative while automation drives the run. Each content rejection records a route failure, so once every model capable of a stage had produced one rejected output the fallback rule excluded them all and selected a route that execute-stage refuses to perform, which is the outcome that rule exists to prevent.
- Routed a repair by what its findings are about. Every code-owned check at POST_EDIT_CLAIM_VERIFICATION validates the ledger it just produced, yet the stage declares EDIT, so a malformed source URL rewrote the article and regressed citations the ledger had already accepted. The gate-receipt and task-packet schemas already carried `repair_state` on each finding; the verification gates now set it, and both automatic and operator repairs follow it when the findings agree. A receipt written before the field was populated recovers its destination from its own criteria, so a run already stopped at one of these gates routes correctly too.
- Checked and repaired public display text where it is owned. The deterministic character policy this pack has documented since August 25, 2026 was never applied to the brief's title and description, and `amend` could not reach them before `PACKAGE`, so editorial QA could report a display-text problem that no reachable command could fix. The brief gate now applies the documented policy, and `amend --title/--description` is accepted from `EDIT` onward while `amend --article` stays restricted to `PACKAGE` and `PUBLISH_APPROVAL`.

- Left the voice choice as the only pause. A soft review gate the run delegates to policy no longer becomes a second stop: once its bounded repairs are spent the reviewed artifact is accepted and the unresolved findings are recorded on the receipt and in a POLICY_APPROVAL event. Scoped by the workflow's own hard and soft classification, so every code-owned gate still blocks and the voice probe, which is soft but never policy-owned, still waits for the operator.
- Stopped locking a URL the verified evidence does not cite. A draft may cite a legacy address while verification records the current one, and locking the draft's variant made the citation gate and the lock unsatisfiable together. Removing an address the evidence does cite still fails.
- Kept repair routing out of model hands. Editorial QA relays the assessing model's findings verbatim, so once findings carried a destination a model could choose where its own rejection was repaired. The field is stripped from relayed findings and the router is bounded to the two stages already implicated.

- Applied the deterministic character policy and the formulaic-phrase scan to voice candidates. The probe gate checked hashes, paragraph count, and comparison orders but never the prose itself, so an operator could select a passage containing a forbidden em dash and promote it into the voice profile as a positive exemplar, teaching the profile a character the house style rejects in drafts, articles, titles, and descriptions.

- Made publication all-or-nothing at the target. Approved files were verified and copied in one pass, so a target that had moved left the live site checkout partially published: earlier files written, the rest abandoned, and the dirty checkout then refused by the clean-checkout guard, which left the run unable to finish or retry. Every target is verified before any is written, and a target that moved drops the stale plan and returns to approval so a fresh one is built against what is actually there.

- Let a repair supersede a pending voice decision. A rejected probe leaves a decision recorded against the voice gate, and only a dispatched probe task cleared it, so the repair that the rejection itself opened could never dispatch: the run held for an operator choice over candidates its own gate had refused.
- Replanned instead of stopping when the publication target moves. Both staleness checks told the operator to create and approve a new plan while leaving the run at PUBLISH, where planning is unreachable, so a target repository that advanced for any unrelated reason stopped the run permanently. Nothing has been copied at that point, so the stale plan is dropped and the run returns to approval, where a fresh plan is built against the current head.
- Bound a name both publication recoveries read but never defined. Each raised NameError the first time its branch was reached, and a live run retried one of them twenty-five times without ever reaching the recovery. Their tests passed because they asserted on the controller's source text and matched the very lines that were broken. The suite now runs CPython's own scope analysis over the module, so a name that resolves to a global which does not exist fails the build wherever it appears, including in branches no test reaches.

**Known limitations:** Operator guidance supplied to `repair --finding` is recorded in the event log but does not reach the writer on a code-owned gate, because repair context sources its findings from the latest gate receipt and `command_repair` writes none. The draft stage may also cite a URL that differs from the verified ledger's string for the same claim; nothing compares them until naturalization, by which point the draft's form is already locked. Both are recorded here rather than fixed.

---

## August 25, 2026: Article Flow workflow 2.0.1 (controller 2.1.5)

- Added a deterministic character policy that rejects U+2014 in drafts, edited articles, titles, descriptions, and packaged article Markdown. This operates independently from the contextual cliché review.
- Strengthened the naturalization directive so each occurrence must be repaired according to meaning with punctuation or sentence boundaries, while protected quotations and code reopen the appropriate evidence decision instead of being silently changed.
- Extended the amend command with a bounded article repair path. Any changed article must pass deterministic naturalization checks and then repeat post-edit claim verification and editorial QA before packaging.
- Added regression coverage for draft, edit, metadata amendment, article amendment, and package defense-in-depth failures.

---

## August 19, 2026 — Article Flow 2.1 (controller 2.1.4)

- Made `capture` the plain-language raw-idea entrypoint and added `list` as a compact index of seeds, resumable runs, canonical locations, and returned live links.
- Added public-surface voice review for the article title and description, a narrow deterministic check for high-confidence formulaic display text, and `amend` so the operator can repair those fields without replaying completed research or drafting.
- Kept repairs local to the failed stage, reset exhausted route counters after an explicit repair, allowed a disclosed same-route verification fallback when no independent route exists, and stopped treating an unreachable verification network as proof that a cited source is broken.
- Made repeated review of an unchanged approved artifact safe and allowed an operator to end a run at a hard gate without pretending the gate passed.
- Added publish-capability preflight and one resumable human handoff when the active host cannot push. A handoff can advance only after the approved file hashes are present at the current remote publication-branch commit; exact live-site verification remains the final gate.
- Added regression coverage for raw capture, findability, public metadata repair, targeted repairs, route recovery, inconclusive network transport, credential handoff, remote deployment proof, and continuation into live verification.
- Controller 2.1.1 aligns the installed-host bootstrap proof with the new `capture` command and adds a cross-platform regression for that exact launcher contract.
- Controller 2.1.2 makes release health native-host-scoped: WSL and Windows each validate their own installation and conformance receipt instead of inventing a path for the other operating system.
- Controller 2.1.3 lets the operator renew an expired publication approval only when its target, package revision, and plan hash are unchanged. A renewed credential handoff is versioned rather than overwriting its prior evidence, so a delayed manual deployment can still be attested and live-verified.
- Controller 2.1.4 keeps native installation and conformance receipts separate while giving Windows and WSL one canonical captured-material directory. Both global commands now list and resume the same article runs, launcher conformance verifies that shared root, and a recent lock from the other host cannot be mistaken for a stale local process and reclaimed.

**Maturity note:** This release implements the lean reusable controller changes identified by the first real article trial. A fresh end-to-end article cycle under the corrected controller is still required before the target experience is proved. The author still owns journey scope, passage-level voice judgments, intent, recipe selection, proofreading, and publication approval. Those decisions are not inferred from a passing software suite.

---

## August 18, 2026 — Article Flow 2.0 (controller 2.0.8)

- Replaced the model-specific final rewrite prompt with `10-Final-Prose-Naturalization/Final-Prose-Naturalization-Directive.md`. Naturalization is now a conservative, model-neutral, fact-locked stage rather than the owner of the article's voice or structure.
- Made `workflow/workflow.json` the sole machine authority, generated `1-Master/Article-Workflow-v2.md` from it, declared one precedence chain, and marked superseded prose specifications as non-authoritative with machine-readable redirects.
- Rebuilt `scripts/article_flow.py` as a provider-neutral, resumable controller with JSON schemas, append-only event hashes, run locking, bounded repairs, complete task packets, hard and soft gates, and stable exit behavior.
- Added a paragraph-or-less seed entrypoint that preserves the seed verbatim, plans research before narrowing, and requires operator confirmation for intent, recipe, voice-probe, editorial, and publication decisions.
- Promoted the claim ledger, independent post-draft and post-edit verification, locked fields, article recipe, recent-post comparison, short voice probes, held-out voice testing, and public/private provenance boundary into reusable contracts.
- Added controller-hosted OpenAI, Anthropic, Google, OpenAI-compatible, and local-command adapters; a capability registry; fixture-backed evaluation records; canary controls; failure-aware fallback; and an honest active-host default until human-calibrated evaluations exist.
- Added versioned Windows and WSL installation, native launchers, thin Codex/Claude/shared Agent Skills adapters, adapter drift checks, and an optional local stdio MCP surface. Installed releases do not depend on the caller's working directory or the development repository's location.
- Replaced copied adapter command sequences with one disposable Agent Skills pointer. Local Codex/Claude adapters resolve the installed `article-flow` entrypoint, while separately uploaded ChatGPT and Claude account/Cowork skills dereference the same repository-owned `0-START-ARTICLE.md`; workflow changes therefore happen in one place.
- Superseded the Agent Skills entrypoint and copied runtime releases with the ordinary global `article-flow` command. Invoking it without arguments returns the complete machine-readable bootstrap and continuation contract; one PATH launcher per host points directly to the single local Git checkout, while installation retires controller-managed skills, redundant Windows launchers, and generated release copies. No account upload or provider-specific prompt remains.
- Added deterministic SHA-256 manifest build/check/explain commands and split health reporting into launcher, authoring, and release scopes. Protected drift blocks packaging, and release/publication require an approved clean checkout.
- Defined one package contract with `public/article.md` as the private-to-public source, rendered `docs/{slug}.html` as the public page, preserved prior article history across the home page, blog, feed, and sitemap, and separated package, publication plan, scoped approval, execution, and exact live verification.
- Added correction, refresh, supersession, and archival request states that preserve the current revision and require an explicit redirect/surface plan before any public change.
- Recorded the pre-implementation working tree byte-for-byte, classified all 22 observed entries, preserved three archival moves, and removed only the confirmed 46-byte `NUL` shell-error artifact.
- Independently verified the existing live article and discovery surfaces before changing publication templates; the live article and blog bytes matched the approved local revision at the time of the receipt.
- Controllers 2.0.1–2.0.7 made copied releases self-contained and hardened their provenance and portability checks. Controller 2.0.8 keeps the manifest, schema, clean-checkout, cross-host, and post-suite launcher proofs but makes both global launchers resolve the one editable local Git checkout instead of copying the controller. Product-specific discovery layers are replaced by the self-describing command.

**Maturity note:** The controller and local conformance suite are implemented, but empirical claims remain evidence-bound. Provider ranking is not promoted until the operator calibrates frozen fixtures across configured providers; the voice profile remains provisional until author judgments pass held-out checks; Gemini command invocation cannot be claimed until Gemini is installed; and each native host is reported separately until its launcher is actually exercised.

Entries below this point are historical migration records. They may describe superseded rules and do not override `workflow/workflow.json`, the current house policy, or an approved article recipe.

---

## Summary

This changelog documents the transformation of 9 chapter-oriented planning documents into a streamlined article-oriented specification pack. All changes align with the four binding decisions:

1. **Device authority:** Article Brief is the sole activation authority
2. **Length policy:** Dynamic, content-driven (no fixed bands)
3. **Stop-point protocol:** Disabled for single-pass articles
4. **Freshness horizon:** Dynamic, not fixed 12-month default

---

## New Documents Created

### 1-Master/

| File | Source | Change Type | Description |
|------|--------|-------------|-------------|
| `Article-Master-Spec.md` | Decomposed from `Meta-Prompt Instruction.md` | New | Single source of truth for article production; consolidates voice, structure, device gating, formatting, citations, QA gates, anti-redundancy, final-line rule, dynamic length policy |
| `Article-Process-Map.md` | Decomposed from `Meta-Prompt Instruction.md` | New | Single-pass workflow sequence without multi-section stop-points; replaces chapter movement mechanics |
| `Critic-Loop-(Single-Pass-Self-Check).md` | Updated from `Critic Loop (Single-Pass Self-Check).md` | Updated & Relocated | Updated Focus Check to reference Article Brief instead of Chapter/Sub-chapter Briefs; removed movement-level application; clarified article-scale scope |

### 2-Templates/

| File | Source | Change Type | Description |
|------|--------|-------------|-------------|
| `Article-Brief-Template.md` | Transformed from `Chapter Brief Template (Authoring Spec).md` | Transformed | Removed chapter movement/bridge/architecture steps; added fields for device activation (name, purpose, placement), dynamic freshness expectations, and evaluation criteria; positioned as device activation authority |

### 3-Annexes/

| File | Source | Change Type | Description |
|------|--------|-------------|-------------|
| `Device-Catalog.md` | Merged from `Device Toggle Guidance.md` + `Narrative Device Guidance and Formatting.md` | Merged | Consolidated device definitions, purposes, structural rules, and formatting; removed chapter-specific length bands and movement references; enforced activation header requirement; unified reflow-only formatting rules |
| `Evidence-and-IP-Annex.md` | Merged from `Citations & IP Note (APA + IP).md` + `Fact-Checking & Citation Protocol (APA Alignment).md` | Merged | Combined APA 7 usage, attribution/trademark guidance, companion-site callouts with Research Pass protocol; replaced fixed 12-month horizon with dynamic freshness policy (topic-specific, Article Brief-driven); retained "no-new-claims" rule and Critic Loop re-run requirement |

### 4-Carryover-Updated/

| File | Source | Change Type | Description |
|------|--------|-------------|-------------|
| `Brand-Pack-(Author-Compass).md` | Updated from `Brand Pack (Author Compass).md` | Updated | Updated precedence chain to reference Article Brief (position 3); removed chapter/sub-chapter mentions; clarified article-scale flowability; emphasized dynamic freshness policy; retained voice/neutrality guidance |
| `Style-Baseline-(Directive).md` | Updated from `Style Baseline (Directive).md` | Updated | Verified third-person requirement, prohibited practices, and compliance check remain intact; removed chapter-specific references; clarified article-scale application; retained all core voice and structural requirements including Style Anchor binding |

### Root-Level Documentation

| File | Source | Change Type | Description |
|------|--------|-------------|-------------|
| `0-README.md` | N/A | New | Pack overview, quick start guide, folder structure, precedence hierarchy, usage workflow, migration summary |
| `CHANGELOG.md` | N/A | New | This file; complete migration history with file-by-file changes |

---

## Documents Archived (Superseded)

### 9-Archive/_Superseded/

These documents are chapter-specific and replaced by article-focused equivalents:

| File | Reason for Superseding | Replacement |
|------|------------------------|-------------|
| `Sub-chapter Brief Template (Focused Spec).md` | Sub-chapter architecture not applicable to single-pass articles | `Article-Brief-Template.md` handles all article planning |
| `Meta-Prompt Instruction.md` | Chapter-oriented meta-prompt with stop-points and movement mechanics | Decomposed into `Article-Master-Spec.md` + `Article-Process-Map.md` |

**Note:** Original documents also copied to `9-Archive/_Originals/` for historical reference.

---

## Documents Archived (Originals)

### 9-Archive/_Originals/

Unmodified copies of all source documents for historical reference:

- `Brand Pack (Author Compass).md`
- `Chapter Brief Template (Authoring Spec).md`
- `Citations & IP Note (APA + IP).md`
- `Critic Loop (Single-Pass Self-Check).md`
- `Device Toggle Guidance.md`
- `Fact-Checking & Citation Protocol (APA Alignment).md`
- `Narrative Device Guidance and Formatting.md`
- `Style Baseline (Directive).md`
- `Sub-chapter Brief Template (Focused Spec).md`
- `Meta-Prompt Instruction.md`

---

## Detailed Changes by Document

### Article-Master-Spec.md (New)

**Created from:** Norms extracted from Meta-Prompt Instruction.md + consolidation of cross-document requirements

**Content:**
- Section 1: Scope & Application (article-specific, no chapter architecture)
- Section 2: Voice & Narrative Standards (from Style Baseline)
- Section 3: Dynamic Length Policy (content-strength-driven, no numeric bands)
- Section 4: Structural Requirements (hard shape, anti-redundancy, final-line rule)
- Section 5: Formatting & Reflowability (Kindle/EPUB3 requirements)
- Section 6: Device Activation & Gating (Article Brief as sole authority)
- Section 7: Evidence & Citation Standards (APA 7, dynamic freshness)
- Section 8: Quality Gates (A: Baseline & Shape, B: Critic Loop, C: Evidence & Freshness)
- Section 9: Single-Pass Article Workflow (one continuous draft cycle)
- Section 10: Precedence Model (Style Baseline → Brand Pack → Article Brief → etc.)
- Section 11: Compliance Checklist (binary gates)
- Section 12: Integration with Other Documents (cross-references)

**Removed:**
- Chapter/sub-chapter references
- Movement mechanics (700–1,200 word bands)
- Multi-section stop-points
- Chapter bridge directives

**Added:**
- Dynamic length policy language
- Article-scale scope definitions
- Single-pass workflow emphasis
- Links to annexes and templates

---

### Article-Process-Map.md (New)

**Created from:** Workflow sequence extracted from Meta-Prompt Instruction.md, adapted for articles

**Content:**
- Process overview (single-pass, no stop-points)
- Step 1: Plan (Article Brief)
- Step 2: Draft (complete article)
- Step 3: Critic Loop (silent self-check)
- Step 4: Research Pass (conditional, triggered by freshness gate)
- Step 5: Final QA (Gates A–C)
- Step 6: References (consolidated APA list)
- Precedence order for conflict resolution
- Control document mapping per step
- Key differences from chapter workflows

**Removed:**
- Multi-section drafting with stop-points ("Ready for next section?")
- Movement-level planning and bridges
- Chapter closing and transitional bridge steps
- Numeric length targets per movement

**Added:**
- Single-pass continuous drafting flow
- Dynamic freshness gate integration
- Conditional Research Pass trigger logic
- Comparison table (removed vs. retained mechanics)

---

### Article-Brief-Template.md (Transformed)

**Source:** Chapter Brief Template (Authoring Spec).md

**Changes:**
- Removed: Chapter architecture, movements, bridges, sub-chapter coordination
- Renamed: "Local Thesis" → "Central Thesis" (no chapter-level parent)
- Added: Device Activations section (name, purpose, placement fields)
- Added: Freshness Expectations section (dynamic horizons, time-sensitive vs. stable topics)
- Added: Success Criteria section (evaluation checks, quality benchmarks)
- Added: Risks & Assumptions section
- Simplified: Core Moves → Supporting Claims (argumentative structure, not movement sequence)
- Clarified: Article Brief is device activation authority and freshness source
- Retained: Objective, scope, constraints, integration notes

**New Fields:**
- Section 4: Device Activations (explicit name/purpose/placement per device)
- Section 5: Freshness Expectations (topic-specific horizons, companion-site policy)
- Section 6: Success Criteria (evaluation checks beyond standard gates)
- Section 7: Risks & Assumptions

---

### Device-Catalog.md (Merged)

**Sources:**
- Device Toggle Guidance.md
- Narrative Device Guidance and Formatting.md

**Merge Strategy:**
- Combined device purposes, activation rules, and formatting specifications
- Unified reflowability requirements
- Consolidated activation header enforcement

**Content:**
- Core Principles (OFF by default, activation header required, reflowable only)
- Activation Requirements (Article Brief authority, name/purpose/placement)
- Device Definitions:
  1. Prompt Plate
  2. Decision Tree / Checklist
  3. What the Papers Say
  4. Code Example Block (added)
- Formatting Standards (reflowability, accessibility, visual hierarchy)
- Device Gating Enforcement (Critic Loop checks)
- Future Device Extensions
- Quick Reference Checklist

**Removed:**
- Chapter-specific movement assumptions
- Numeric length bands for chapters/sub-chapters
- Sub-chapter device coordination

**Added:**
- Code Example Block device definition
- Unified activation header format enforcement
- Accessibility requirements
- Future extension protocol

---

### Evidence-and-IP-Annex.md (Merged)

**Sources:**
- Citations & IP Note (APA + IP).md
- Fact-Checking & Citation Protocol (APA Alignment).md

**Merge Strategy:**
- Combined APA citation standards with Research Pass protocol
- Integrated dynamic freshness policy throughout
- Unified companion-site callout guidance

**Content:**
- Section 1: Citation Standards (APA 7, format, content rules, common knowledge)
- Section 2: Dynamic Freshness Policy (principles, horizons by topic type, Article Brief controls, freshness gate trigger)
- Section 3: Research Pass Protocol (when to execute, 6-step process, no-new-claims rule)
- Section 4: Companion Website Integration (purpose, when to add callouts, placement)
- Section 5: Attribution of Third-Party Content (IP, trademarks, figures, datasets)
- Section 6: Reference List Requirements (structure, APA 7 formatting, DOIs/URLs, quality checks)
- Section 7: Integration with Drafting Process (during drafting, Research Pass, Final QA)
- Section 8: Error Handling (conflicting sources, unverifiable claims, paywalled sources)
- Quick Reference Checklist

**Removed:**
- Fixed 12-month freshness horizon
- Chapter-level fact-checking coordination
- Movement-scoped research passes

**Added:**
- Dynamic freshness horizons by topic type (rapidly evolving: 3–18 months; stable: any period)
- Article Brief as source of custom freshness requirements
- Detailed Research Pass 6-step protocol
- Error handling section (conflicting sources, unverifiable claims)
- Expanded companion-site integration guidance

---

### Brand-Pack-(Author-Compass).md (Updated)

**Source:** Brand Pack (Author Compass).md

**Changes:**
- Updated precedence chain: Position 3 now "Article Brief" (was "Chapter Brief")
- Updated precedence list to include Article Brief, remove Chapter/Sub-chapter Briefs
- Removed references to "chapter" and "sub-chapter" throughout
- Clarified: "Article Brief may override general guidance... but never overrides Style Baseline or Brand Pack voice fundamentals"
- Updated device policy: "activate only if Article Brief explicitly names..." (was "Chapter or Sub-chapter Brief")
- Updated integration notes: "At Article Start" (was "Movement Preamble")
- Updated freshness gate: "Dynamic freshness policy: No fixed 12-month default" (was implicit 12-month)
- Updated enforcement: References "article" instead of "chapter"
- Added: "Voice Consistency Across Articles" section (article-scale variation guidance)
- Added: Brand voice examples (preferred vs. avoid)

**Retained:**
- All core voice requirements (neutral, precise, evidence-led, third-person)
- Device policy fundamentals (OFF by default)
- Freshness gate mechanism (trigger Research Pass or bracket)
- Enforcement checks (Style Anchor, shape, final-line, device activation, freshness)

---

### Style-Baseline-(Directive).md (Updated)

**Source:** Style Baseline (Directive).md

**Changes:**
- Updated Section 8 Compliance Check: "article" instead of "chapter/section"
- Updated Section 9 Integration Rule: "Article Brief" in loading order (was "Chapter Brief")
- Added note: "All articles must pass compliance check before delivery"
- Clarified: Style Baseline is "first in precedence" for articles
- Updated examples: Removed chapter context, generalized to article scale
- Retained all prohibited practices and examples
- Added: "Anti-Patterns to Avoid" section with examples

**Retained:**
- All core voice requirements (third-person only, Style Anchor binding)
- All tone & cadence guidance (sentence variety, natural voicing, paragraph structure)
- All clarity & density requirements (written with intent, concrete over abstract)
- All prohibited practices (anthropomorphizing AI, over-explaining, rhetorical excess)
- Hard shape declaration requirement
- Final-line rule
- Anti-redundancy rule
- All writing style examples (use as style guide, not content)
- Full compliance checklist

**No chapter dependencies found** — Style Baseline was already content-agnostic.

---

### Critic-Loop-(Single-Pass-Self-Check).md (Updated & Relocated)

**Source:** Critic Loop (Single-Pass Self-Check).md
**New Location:** `1-Master/` (was in general planning docs folder)

**Changes:**
- Section title: "How the Critic Loop Fits in Article Production" (was "Drafting Process")
- Updated load order: "Article Brief" (was "Active Chapter Brief" and "Relevant Sub-chapter Briefs")
- Updated generation cycle: "complete article" (was "section (chapter or sub-chapter)")
- Updated Voice Check: Removed chapter-specific language
- Updated Focus Check:
  - "Article objective & thesis alignment" (was "Brand Pack's mission... Chapter and Sub-chapter Briefs")
  - Removed "Movement & length compliance" check (700–1,200 word bands)
  - Retained hard-shape conformity, final-line rule, device gating, anti-redundancy
- Updated Evidence Check: "Article Brief freshness horizons" (was implicit chapter-level)
- Updated Integration section: "Article Workflow" (was chapter workflow with movements)
- Updated precedence position: Shows Article Brief at position 3
- Added: "Re-Running After Research Pass" subsection
- Added: "Quality Gate Integration" section (Gate B)

**Retained:**
- Three-check structure (Voice, Focus, Evidence)
- Single silent pass requirement
- Output requirement (only final revised text, no notes)
- All check criteria and revision requirements
- "What This Document Solves" summary

---

## Precedence Chain Changes

**Original (Chapter-Oriented):**
1. Style Baseline (Directive)
2. Brand Pack (Author Compass)
3. Chapter Brief
4. Sub-chapter Brief
5. Critic Loop
6. Citations & IP Note
7. Narrative Devices

**New (Article-Oriented):**
1. Style Baseline (Directive)
2. Brand Pack (Author Compass)
3. **Article Brief** ← Changed
4. Critic Loop (Single-Pass Self-Check) ← Promoted
5. Evidence & IP Annex (APA + IP) ← Merged & renamed
6. Device Catalog (Annex) ← Merged & renamed

**Changes:**
- Removed: Chapter Brief, Sub-chapter Brief (replaced by single Article Brief)
- Renamed: "Citations & IP Note" → "Evidence & IP Annex"
- Renamed: "Narrative Devices" → "Device Catalog"
- Promoted: Critic Loop from position 5 to position 4

---

## Key Principle Changes

| Principle | Chapter-Oriented | Article-Oriented |
|-----------|------------------|------------------|
| **Workflow** | Multi-section with stop-points ("Ready for next section?") | Single-pass continuous draft |
| **Length** | Fixed bands (700–1,200 words per movement, 4,500–9,000 per chapter) | Dynamic, content-driven (generally ~2,000–5,000, varies by scope) |
| **Device Authority** | Chapter Brief OR Sub-chapter Brief | Article Brief ONLY |
| **Freshness** | Implicit 12-month default for time-sensitive claims | Dynamic, topic-specific (3–18 months for evolving; any period for stable) |
| **Structure** | Chapters → Sub-chapters → Movements → Sections | Single article (no internal architecture) |
| **Bridges** | Transitional bridges between movements/sub-chapters | Not applicable (single continuous piece) |
| **Critic Loop Scope** | Per movement or section | Entire article after complete draft |
| **Research Pass** | Movement-level or chapter-level | Article-level (after full draft) |

---

## File Moves & Migrations

### Created (New Files)
- `0-README.md` (root)
- `CHANGELOG.md` (root)
- `1-Master/Article-Master-Spec.md`
- `1-Master/Article-Process-Map.md`
- `1-Master/Critic-Loop-(Single-Pass-Self-Check).md` (relocated)
- `2-Templates/Article-Brief-Template.md`
- `3-Annexes/Device-Catalog.md`
- `3-Annexes/Evidence-and-IP-Annex.md`
- `4-Carryover-Updated/Brand-Pack-(Author-Compass).md`
- `4-Carryover-Updated/Style-Baseline-(Directive).md`

### Archived (Originals)
All source documents copied to `9-Archive/_Originals/`:
- `Brand Pack (Author Compass).md`
- `Chapter Brief Template (Authoring Spec).md`
- `Citations & IP Note (APA + IP).md`
- `Critic Loop (Single-Pass Self-Check).md`
- `Device Toggle Guidance.md`
- `Fact-Checking & Citation Protocol (APA Alignment).md`
- `Narrative Device Guidance and Formatting.md`
- `Style Baseline (Directive).md`
- `Sub-chapter Brief Template (Focused Spec).md`
- `Meta-Prompt Instruction.md`

### Archived (Superseded)
Moved to `9-Archive/_Superseded/`:
- `Sub-chapter Brief Template (Focused Spec).md` (replaced by Article Brief Template)
- `Meta-Prompt Instruction.md` (decomposed into Article Master Spec + Process Map)

---

## Quality Gate Changes

**Original (Chapter):**
- Gate checks were chapter/movement-scoped
- Length compliance against numeric bands
- Movement-level review

**New (Article):**
- **Gate A — Baseline & Shape Declared:** Style Anchor present, single hard shape declared, third-person voice
- **Gate B — Critic Loop:** Voice/Focus/Evidence checks completed, final-line rule satisfied, device activations validated, anti-redundancy passed
- **Gate C — Evidence & Freshness:** APA compliance verified, dynamic freshness satisfied or gaps bracketed, Research Pass executed if triggered

All gates apply to complete article as single unit.

---

## Testing & Validation

**Acceptance Criteria (from meta-prompt):**
- [x] New `Article-Spec-Pack-v1/` folder exists with exact structure
- [x] All chapter-specific documents archived; no chapter-only constraints in master/specs
- [x] Device activation governed solely by Article Brief
- [x] Length policy dynamic and not expressed as numeric bands
- [x] Freshness rules dynamic with topic-specific horizons; no fixed 12-month default
- [x] Gates A–C referenced by name across relevant files
- [x] Complete CHANGELOG.md records all changes and destinations

**Sanity Checks:**
- [x] All normative rules for article production in Article-Master-Spec.md
- [x] No contradictory requirements in annexes/templates
- [x] Precedence chain consistent across all documents
- [x] All cross-references use correct file paths
- [x] Device activation requirements consistent (Article Brief authority)
- [x] Dynamic freshness policy applied throughout (no fixed horizons)

---

## Migration Statistics

- **Source documents:** 10 (9 planning docs + 1 meta-prompt instruction)
- **New documents created:** 10
- **Documents updated and carried over:** 4
- **Documents merged:** 4 (into 2 annexes)
- **Documents superseded:** 2
- **Total lines of normative text:** ~2,800 (estimated)
- **Precedence chain positions:** 6 (reduced from 7)

---

## Version Control

**Pack Version:** 1.0
**Migration Date:** November 3, 2025
**Status:** Production-ready

All documents in `1-Master/`, `2-Templates/`, `3-Annexes/`, and `4-Carryover-Updated/` are normative and binding for article production as of this date.

---

## Future Changelog Entries

Future updates to this pack should append to this file with:
- Date of change
- Document(s) affected
- Change type (addition, update, removal, merge)
- Rationale
- Version number increment

**Format:**
```
## [Version X.Y] - YYYY-MM-DD

### Changed
- File: description of change

### Added
- File: description of addition

### Removed
- File: description of removal (with superseding document if applicable)
```

---

**End of Changelog**

---

## [Article Completion] - 2025-11-14 (From Logic to Prediction)

### Added
- `6-Completed-Articles/Article-20251114-From-Logic-to-Prediction-v1.0.md` — Final article with metadata, gates summary, and metrics
- `6-Completed-Articles/Article-20251114-From-Logic-to-Prediction/article.md` — Clean public article text (copy-paste ready)
- `6-Completed-Articles/Article-20251114-From-Logic-to-Prediction/brief.md` — Brief used for this article (archival copy alongside article)

### Moved
- Brief archived to `9-Archive/_Completed-Briefs/Article-Brief-from-logic-to-prediction.md` and copied to `6-Completed-Articles/Article-20251114-From-Logic-to-Prediction/brief.md`

### Notes
- Gates A–C passed on draft; single APA citation (Vaswani et al. 2017 — Transformer paper)
- Word count: 1,784 (within acceptable range for scope)
- Execution mode: One-shot audacious (all phases in single pass)
- Article bridges foundational concepts (Articles 1-2) to technical mechanics (Articles 4-5)

---

## [Version 1.1] - 2025-11-03 (Post-Migration Enhancement)

### Added
- **File:** `Article-Execution-Meta-Prompt.md` — Autonomous execution controller with 7-phase workflow, anti-degradation controls, and human-in-the-loop approval gates
- **File:** `manifest.json` — Integrity manifest with MD5 checksums for all normative documents, precedence tracking, and verification rules
- **Folder:** `5-Active-Briefs/` — Storage for Article Briefs in development with status tracking
- **Folder:** `6-Completed-Articles/` — Archive for finalized articles with metadata and quality gate verification
- **File:** `5-Active-Briefs/README.md` — Workflow documentation for brief creation and approval
- **File:** `6-Completed-Articles/README.md` — Structure documentation for completed article storage

### Changed
- **File:** `0-README.md` — Updated folder structure to include new folders and execution meta-prompt; added "Autonomous Execution Mode" section; enhanced Quick Start with manual vs. autonomous workflows

### Rationale
Enhancement to support fully automated article production with integrity checking and anti-degradation safeguards. The execution meta-prompt provides a controlled, traceable workflow that prevents semantic drift and ensures all articles meet quality gates A–C.

**Key Features:**
- Checksum verification prevents silent document changes
- Lock/unlock mechanism protects normative files
- Diff enforcement ensures transparency of all modifications
- Run ID tracking provides complete audit trail
- Phase-based execution with approval gates maintains human oversight

---

## [Version 1.2] - 2025-11-03 (One-Shot Execution Components)

### Added
- **File:** `Sample-Completed-Article-Annotated.md` — Annotated example article showing compliance with all Article-Spec-Pack-v1 requirements, including Article Brief, complete article text with inline annotations, Gate A/B/C validation, and article metrics
- **File:** `Article-Output-Format-Template.md` — Standardized delivery format for Phase 6 (Archival & Logging) with 6 sections: Article Metadata, Article Text, Gate Validation Summary, Article Metrics, Copy-Paste Ready Version, and Archival Information
- **File:** `PDF-Upload-Quick-Start-Guide.md` — Deployment guide for Gemini 2.5 Pro web GUI (PDF upload only), including PDF preparation, meta-prompt template, execution workflow, troubleshooting, and manual archival instructions
- **File:** `4-Carryover-Updated/Default-Style-Anchor-Card.md` — Default 112-word Style Anchor for articles that don't specify custom voice, with cadence patterns, lexicon patterns, and Critic Loop integration

### Changed
- **File:** `3-Annexes/Evidence-and-IP-Annex.md` — Added Section 7 "Citation Guidance for Models Without Real-Time Web Search" with no-search citation strategies, source hierarchy tiers, and bracketing templates; renumbered subsequent sections (7→8: Integration, 8→9: Error Handling)

### Rationale
Enables true one-shot article generation in constrained environments (Gemini web GUI with PDF uploads only). The sample article provides a concrete reference, the output template standardizes deliverables, the PDF guide enables deployment, the Default Style Anchor fills a common gap, and the no-search citation guidance supports models without web access.

**Key Features:**
- Sample article demonstrates all requirements with annotations for clarity
- Output template ensures consistent Phase 6 delivery across all executions
- PDF guide provides complete workflow for environments without file system access
- Default Style Anchor provides ready-to-use voice baseline (eliminates blocker)
- No-search citation guidance supports training-data-only execution environments

---

**Changelog updated with one-shot execution components**

---

## [Documentation Update] - 2025-11-13 (Blog Workflow + Copilot Instructions)

### Added
- **File:** `Blog-Output-Format-Template.md` — CMS/blog-ready format with YAML front matter, device headers, reflowable tables, and APA references.
- **File:** `copilot-instructions.md` — One-command operator flow to “write the next blog post” using Phases 0–9, precedence model, Gates A–C, packaging, and logging requirements.

### Changed
- **File:** `0-README.md` — Added Blog-Ready Output (End-State), Blog Packaging step, and references to the new template and Copilot instructions.

### Completed
- Finalized blog folder for Article 1 at `6-Completed-Articles/Article-1-Beyond-the-Hype/index.md`.
- Updated full article (Research Pass + voice refinement) at `6-Completed-Articles/Article-20251113-Beyond-the-Hype-Defining-Todays-AI-v1.1.md`.

### Rationale
Sets the end-state as a finalized, CMS-ready blog folder and provides a repeatable Copilot entrypoint to produce compliant blog posts that adhere to the Brand Pack, Style Baseline, and quality Gates A–C.

### Maintenance
- Retired `6-Completed-Articles/Article-20251113-Beyond-the-Hype-Defining-Todays-AI-v1.0.md` in favor of v1.1 as the single source of truth.
- Moved active brief out of `5-Active-Briefs` (archived Markdown copy already in `9-Archive/_Completed-Briefs/`).

---

## [Article Completion] - 2025-11-13 (Professionals Playbook — Early Win)

### Added
- `6-Completed-Articles/Article-20251113-Professionals-Playbook-Early-Win-v1.0.md` — Final article with metadata, internal gate summary, and metrics.
- `6-Completed-Articles/Article-20251113-Professionals-Playbook-Early-Win/article.md` — Clean public article text (copy‑paste ready).
- `6-Completed-Articles/Article-20251113-Professionals-Playbook-Early-Win/brief.md` — Brief used for this article (archival copy alongside article).

### Moved
- Brief archived to `6-Completed-Articles/Article-20251113-Professionals-Playbook-Early-Win/brief.md` and copied to `9-Archive/_Completed-Briefs/Article-Brief-professionals-playbook-early-win.md`.

### Notes
- Gates A–C passed on draft; no APA references required (no quantitative claims). Word count recorded at 1,753.


---

## [Article Completion] - 2026-03-17 (AI First Principles: Right Tool)

### Added
- 6-Completed-Articles/Article-20260317-ai-first-principles-right-tool/article.md - Clean public article text following the consolidated article spec.
- 6-Completed-Articles/Article-20260317-ai-first-principles-right-tool/briefs/brief.md - Approved brief used for the article.
- 6-Completed-Articles/Article-20260317-ai-first-principles-right-tool/reports/Article-20260317-ai-first-principles-right-tool-v1.0.md - Versioned draft/report copy.
- 6-Completed-Articles/Article-20260317-ai-first-principles-right-tool/references/references.md - Link-based supporting references.

### Moved
- Source intake moved from 0-Article-Content/20260317-ai-first-principles-right-tool.md to 6-Completed-Articles/Article-20260317-ai-first-principles-right-tool/sources/20260317-ai-first-principles-right-tool.md via scripts/package_article.py.

### Notes
- Public article kept the consolidated spec constraints: developer-facing voice, no internal scaffolding terms, practical workflow guidance, and link-based references.
- Article generated from vault intake source AI first principles and deciding when AI is the right tool.md and packaged into the completed-articles structure.


## Controller 3.2.17 — 2026-11-04

- Offer an optional GPT revision after COMPLETE without a mandatory wait.
- Export verified public Markdown/source identity and accept separately typed
  external Markdown and exact author feedback for same-page revision.
- Carry external prose without invented writer attribution; preserve citations,
  evidence, image bytes, URL and original date through normal checks.
- Recheck stale HTML/assets before publishing; exact retries keep their original
  owner. Requested revisions continue automatically and hold on material conflicts.
- Public source handoffs expose body Markdown only; hidden frontmatter and exact
  author feedback remain private. External revisions create no writer-experiment
  result or clean-completion credit for a reserved model.
