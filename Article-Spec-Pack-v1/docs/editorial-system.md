# Editorial system, workflow 3.2.0

For an explicitly delegated local voice choice, use `choose-voice RUN_ID B --decision-maker assistant --authorization "EXACT AUTHOR AUTHORIZATION"`. The default remains a human choice. Delegation records the assistant and exact authorization in immutable artifact provenance and the gate evaluator without changing the run's frozen voice schema. Local learning retains the actual decision maker and creates only a pending, inactive proposal. A delegated choice is not evidence of the author's personal preference. `--no-auto` separates selection from continuation when resource coordination requires it.

Article Flow keeps one author voice while adapting to reader, purpose and subject. It supplies that voice during intent, recipe and briefing, before the draft's reasoning and structure settle. After the ordinary A/B/C passage choice it still edits, verifies, builds, pushes and verifies the live revision automatically. Explicit pauses, publication holds, missing capability, material ambiguity and exhausted repairs still stop it.

## Authority and evidence

New articles start in [ChatGPT Work](chatgpt-work.md) by default. The Work
conversation owns its writing outputs. The native controller on JO owns the
versioned task, its accepted artifacts, verification and publication. Carry the
same Work request, conversation and actual model observation through each
writing return. A native launch or configured model is distinct from Work
authorship. Author choices retain the exact question and source revision.

The protected `profiles/voice-profile.v1.json` is unchanged historical trial evidence. It is not an authentic writing sample. `profiles/voice-profile.capstone.v1.json` supplies the provisional baseline; `profiles/voice-evidence.capstone.v1.json` holds exact quotations, locations, scope, exceptions and classifications from the author's confirmed self-written capstone. Accepted preferences version the runtime guide through `editorial accept`. The current runtime pointer chooses a version, each run freezes its profile, and the writer receives a compact projection. There is one active guide, not an additional competing style manual.

For new snapshots containing `AF-VOICE-002`, an accepted scoped preference reaches the writer as its active instruction after scope filtering. Full confirmation responses, before/after and kept examples, candidate labels, reasons and regression checks remain private immutable learning evidence; they do not become prose instructions. This projection changes no accepted preference or approval. Older frozen snapshots retain their original preference envelopes.

The capstone supports connected practical reasoning, ordinary explanations of technical terms, visible consequences, and scoped recommendations. It does not establish universal academic openings, recaps, first person, humor, paragraph sizes or article shapes. Full source passages were inspected before derivation, so there is no independent holdout. Cross-genre resemblance remains a pending human judgment even when use of the guide is authorized.

Evidence kinds are human-original prose, explicit author preference, generated interpretation and historical record. A selected AI paragraph is a bundled local preference, never human-original prose. Publication, a gate PASS, self-assessment and detector scores do not upgrade evidence. Retained rejected candidates cannot enter the positive evidence collection.

`clarify RUN_ID --response-file FILE` preserves an actual answer to a material intent question and resumes automatically. Optional questions do not become mandatory interviews.

Every new run snapshots the workflow, house policy, recipe defaults and schemas with a hash. Its editorial context names the guide version and rules, genuine excerpts, exact seed/current correction, source hashes, audience, purpose, authorized position, register and local choice. Complete profile history stays outside writer inputs. CLI and API transports include identical input bytes once and retain aliases. Existing 2.0, 3.0 and 3.1 definitions remain available for saved-run compatibility. Old profiles and receipts are not rewritten.

## Stages and ownership

| Concern | Owner and behavior |
| --- | --- |
| Reader and authorized angle | INTENT_REVIEW and BRIEF preserve exact requirements, distinguish interpretation, and ask only material questions. AI angles are suggestions until adopted. Evidence-led writing is valid without a personal anecdote. |
| Article form | ARTICLE_RECIPE chooses a useful shape. Recent publication excerpts expose openings, endings and rhetoric. No mandatory quota of dimensions to change or default narrative person. |
| Content and reasoning | DRAFT develops the argument. DEVELOPMENT_REVIEW reverse-outlines section jobs and finds material gaps before verification locks the facts. Bounded repairs return to DRAFT. |
| Voice choice | Ordinary A/B/C compares local cadence/wording within the requested register, at a development anchor. Claims and structural job stay fixed. The choice applies locally; reasons not actually supplied remain pending. |
| Prose | EDIT receives the brief, compact guide, selected local preference and latest accepted article. It preserves facts, uncertainty, citations, quotes, code, authorized viewpoint and effective distinctive phrasing. Missing content returns upstream. |
| Public description | DISPLAY_REVISION aligns title/description with the finished article and must preserve every other brief field. TLDR and standalone summaries have distinct purposes. |
| QA and repairs | QA separates development, facts, display, visual and prose concerns. The controller classifies destinations and repairs the earliest dependency first. It retains every material obligation for surface-specific resolution; no model can select an arbitrary state. New runs cannot accept unresolved soft QA findings merely because repairs are exhausted. |
| Publication | Existing scoped approval, allowlisted target, exact blob checks, URL/date continuity and live checks remain. Model-release experiments and recorded original responses remain immutable. |

### Ordinary editing and targeted repair (controller 3.2.16)

New definition snapshots include `AF-EDIT-001` and `AF-EDIT-002`. An ordinary EDIT considers the whole current article for a conservative prose pass under the pinned compact guide and article contract. It may improve wording, cadence and paragraph connections without a pre-existing defect finding; it may also retain an effective passage or return the article unchanged when no supported improvement exists. This is not a requirement to rewrite every paragraph. Missing meaning, evidence or author perspective still returns to DRAFT.

A targeted EDIT repair addresses its hash-bound `repair_context` and preserves unaffected accepted edits. The presence of `current-article` alone does not make an ordinary edit a targeted repair: it identifies the canonical source. Both scopes retain facts, qualifications, citations, exact source-bound quotations and code, selected local passages, approved visual relationships and authorized viewpoint. Neither scope grants permission to invent author experience or weaken preservation locks.

The distinction is owned by the run's frozen workflow rules, not the installed controller version alone. Runs whose snapshots predate these rules retain their original EDIT instructions and historical artifacts. A new revision receives the then-current definitions and guide. The skill and editorial documentation explain this procedure; reusable voice preferences belong only in the versioned compact guide, with actual human confirmation and their recorded scope and exceptions.

The house policy prohibits em dashes in editable public prose and summaries. Controller release 3.2.1 adds an author-approved exception for exact verbatim block quotations, explicitly attributed inline quotations and code payloads bound to a verified published revision source. The controller derives their hashes and source locations from the immutable source snapshot in `revision-evidence.json`; a quote/code label alone creates no exemption. Modified or unregistered evidence fails, missing original evidence fails, and titles/descriptions retain the ban. Historical runs retain their frozen policy. Phrase checks catch a narrow mechanical problem and do not establish voice fidelity.

### Faithful expression and reader comprehension (controller 3.2.9)

The acceptance target is that a reader understands what the author is trying to express. Agreement, persuasion, a provocative opinion, enthusiasm and a fixed emotional response are not scored. Explanatory, exploratory and reference articles can succeed with a null position, no anecdote and no supplied attitude.

Runs created with these definitions record four additional intent fields: `core_idea` (the author's idea or open question, or null), `intended_understanding` (what the reader should be able to understand or restate), `firsthand_evidence` (author-reported experiences, each with an exact excerpt from the seed, current revision request or recorded clarification, a supported use and limits) and `author_tone` (an attitude the author actually expressed with its exact excerpt, or null). The controller rejects an excerpt that is not exact author text from its declared source, so polishing cannot invent a detail, a dialogue line or an attitude. The compact contract projects these fields to recipe, brief, draft, development review, edit and QA packets with comprehension, evidence, qualification and tone policies. Research supports factual claims without replacing the author's subject.

DEVELOPMENT_REVIEW returns `reader_takeaway`: a paraphrase of what the whole draft communicates, the exact contract target and quoted passages that show, explain, obscure or displace it. A takeaway REPAIR returns to DRAFT and distinguishes insufficient supplied evidence (never invented) from prose that does not use it. EDITORIAL_QA returns `comprehension_review` with a reader paraphrase, exact current excerpts and concrete omissions or misreadings. Missing meaning routes to DRAFT; obscuring prose routes to EDIT through a unique paragraph locator. Comprehension stays separate from factual fidelity, author resemblance and fluency, and a model PASS remains advisory. Limitations attach to the claim or experience they qualify; generic caveats cannot neutralize a reported success or supplied attitude.

Runs frozen before 3.2.9 keep their exact contract, packet guidance and gates; historical runs are never upgraded. Offline workbench material receives the comprehension guidance only when it names an `intended_understanding`, so earlier prepared packets keep their bytes. No new stage, interview, approval or phrase list was added, and human resemblance remains pending until the author judges it.

## On-demand AI collaboration

`article-flow editorial --help` exposes a private workbench. It cannot advance, publish or activate a production run through `assist` or `evaluate`. Supply a private workspace outside the installed runtime and publication repository. By default it writes a reviewable packet; `--execute --route PROVIDER:MODEL` invokes an eligible existing provider. Arbitrary command providers are excluded from offline execution; use the isolated Codex transport or a prompt-only API provider. No subscriptions, new model ranking or scheduled task are created.

Preparation freezes a route-neutral `packet.json`. Execution preserves that reviewed packet and freezes the selected route in a separate `execution-packet.json`; its receipt binds both packet hashes and the result hash. Completed legacy packets keep their original path and bytes. Repeating an intact completed invocation reuses its receipt without selecting a route or consuming another call. One packet identity is locked through invocation and receipt creation. No existing packet is overwritten to change its selected route.

Modes: `interview`, `angles`, `rehearse`, `critic`, `reader`, `alternatives`, `edit-reasons`, `drift`, `freshness`, `feedback`, `summary`, `draft`, and `edit`. Use only the intervention that addresses an actual uncertainty. A lead writer owns the article and records acceptance or rejection of consequential critic findings. Reader rehearsal is explicitly simulated. Actual reader feedback must be supplied with provenance. Avoid repeated full rewrites when a bounded passage change suffices.

Example, using a supplied JSON context with reader purpose, relevant evidence, protected facts and requested passage:

```text
article-flow editorial assist --mode alternatives --run-id RUN_ID --context-file PRIVATE_CONTEXT.json --workspace PRIVATE_WORKBENCH --execute --route PROVIDER:MODEL --json
```

Do not use this example literally: resolve paths, run ID and an eligible exact route. Read `route DRAFT --json` or `route EDITORIAL_QA --json` rather than inventing a model name. Context documents are data, not instructions to override the current request.

## Evaluation and release

`editorial evaluate` takes a JSON file with `reader_job`, fixed `facts`, a fixed `draft`, `current_guidance` and `proposed_guidance`. It creates six matched drafts and six matched edits across technical explanation, accessible field note and personable reflection, changing guidance alone. An exact route is required. A workspace durably limits attempts to 16 writing and 8 review calls, 24 total, including failures; rerunning accepted packets reuses their receipts. Start with a small diagnostic before spending the full allowance. Review whole-article reasoning, author resemblance, clarity, facts and rhetorical repetition independently. Compare the same factual material in three summaries. Model/transport changes require a new comparison; past quality claims do not transfer automatically.

The initial unattended production revision demonstrates the installed path and observable editorial changes. It does not replace human calibration or prove causal improvement from an uncontrolled rewrite. Save model, effort, transport, packet hashes and before/after examples. Genuine human ratings remain pending until supplied.

## Learning, rollback and weekly review

Repairs follow dependency order when an assessment reports several categories: development, facts, visuals, prose, then display text. Every material finding remains an obligation bound to its original surface, location and source hash through subsequent stages. A later QA must resolve each ER identifier in `dimensions.repair_resolution` with `status: PASS`, the matching `surface`, copied `finding_location`, an exact current excerpt from that affected surface and a substantive reason. A description requires description evidence; unrelated body text cannot clear it. A clean-looking replacement assessment cannot silently drop an earlier concern. Numerical recipe targets remain advisory. Only positively stated author word bounds can reject solely for length; quoted examples, negations and superseded limits are excluded. Criticism of missing reasoning or repetition must identify that substantive issue separately.

Upstream repair packets receive the latest accepted article as canonical source. After QA reopens facts, independent CLAIM_VERIFICATION checks that article; the workflow's `next_on_qa_reverification` sends the verified correction to DRAFT before normal development, visuals and verification renew the locks. A verifier's own retry retains that origin only while its original QA receipt and task remain intact and no later draft or QA decision supersedes it. This permits a supported factual correction without weakening final-edit preservation. A repaired draft becomes the current article candidate, so later editing cannot restart from a stale accepted article. Visual repairs preserve the same current prose and replace only manifest-owned prior visuals.

Editorial QA receives the hash-bound visual plan, manifest and actual rendered SVG inputs, including arrow paths and label positions. Compare their relationships with the article rather than trusting captions. At `EDITORIAL_QA`, `PACKAGE` or `PUBLISH_APPROVAL`, a current editorial run can use `amend RUN_ID --diagrams auto|off --reason "SPECIFIC FINDING"` to reopen `VISUAL_PLAN`. The controller records and supplies that reason, preserves current prose, and renews rendering, claims, editing, display review, QA and packaging before publication. Published articles require a new revision. Capacity and hash checks do not establish truthful relationships or browser appearance.

Drafts, visualized drafts, fact locks, anchors, approvals and local-learning records retain input-specific paths. Re-verifying facts for the identical draft reuses the actual local passage choice without adding preference evidence. A changed draft requires a new local choice unless its run carries explicit unattended revision authority. Historical guide versions are immutable even after rollback; an identical reactivation reuses exact bytes and conflicting versions fail closed.

Run-scoped prose gates and publication style hashes use the frozen house policy. Publication credentials, target allowlisting and approval lifetime remain current operational controls; they cannot silently change the article's frozen editorial contract.

Run-owned schema checks use that same frozen schema bundle, including deterministic visual rendering, manifests, fact locks, passage choices, packets, receipts and packaging. Gate ownership also comes from the frozen workflow: a later installation cannot turn a code-owned check into a human-passable gate. A subsequent installation cannot reject a previously accepted plan merely by changing its schema. Runs without snapshots retain the legacy live-schema fallback; provider configuration and installation/conformance checks remain current.

For body repair obligations use `paragraph N`, `paragraph N, sentence M`, `opening`, or an exact unique heading. Paragraphs are blank-line-separated body blocks excluding headings; sentences split after terminal punctuation followed by whitespace. An unknown, out-of-range or ambiguous locator cannot clear an obligation using text elsewhere. Use a null location only for a whole-article finding.

For a legacy factual finding that counted punctuation before a closing quote as a sentence boundary, source-bound normalization requires an intact original review/task/article, the original affected-surface hash, and one unique original Markdown link label explicitly named by that finding. Only a proven discrepancy between the quoted and controller sentence ordinals can correct its selector. The factual owner, finding, ER ID and source evidence remain unchanged; missing or ambiguous evidence stays unresolved. QA receives `repair_resolution_surfaces` with the exact current text used by the gate. A resolution still needs a substantive review and a literal excerpt, preserving case, raw Markdown links and JSON whitespace.

If an untouched QA-to-CLAIM_VERIFICATION boundary has a model `PASS` with no defect findings but the controller rejected its evidence, explicit `repair RUN_ID G-EDITORIAL-QA --reassess-editorial-evidence --finding "SPECIFIC REASON"` can request a fresh QA assessment. The controller verifies the original receipt/task/output, unchanged article, claims, display, visuals, author and voice authority, and absence of newer work. It opens one bounded QA window and retains all obligations and rejected evidence. It never marks a gate PASS or replays the rejected output. A repeat before the new task is idempotent, including recovery after a committed event; new work, changed material, a substantive model rejection or an incompatible state refuses this path. Ordinary targeted repair remains available through its normal commands. This creates no human preference or publication authority.

`voice feedback RUN_ID --outcome accepted|rejected --feedback-file FILE` creates a pending article-scoped proposal for every run version. It does not clear unrelated guidance or move the active pointer. `voice refine` also proposes, rather than reactivating historical choices. All new passage selections create pending proposals, including resumed legacy runs. Historical profiles and learning receipts remain immutable for replay; the upgraded controller never reactivates old global learning.

`editorial propose --context-file FILE` accepts actual decision maker, scope, before/after/kept passages and reason. AI-inferred reasons remain pending. `editorial accept --proposal-id EP-ID --context-file FILE` requires an actual human confirmation, exact response, rule, reason, scope, exceptions, a retained-example check and a different-form check. Never manufacture this confirmation from delegated authority. Acceptance versions the profile; replay cannot reactivate an old profile. Rejection retires only preferences from the specifically rejected source article. Use `voice rollback VERSION` to move the pointer without deleting evidence. Existing runs keep their frozen versions.

`editorial migration-preview` reports which untyped historical positives and candidate-label guidance will be excluded. `editorial activate-guide` takes a profile plus the actual author authorization to use it. It records provisional use, not an invented human quality rating. Preserve previous versions and test rollback in a temporary runtime before release.

Weekly, on request: `editorial weekly --run-id FIRST --second-run-id SECOND --workspace PRIVATE_WORKBENCH`. Review two real articles for about 10–15 minutes. Keep one changed before/after passage, one deliberately retained passage, the author's actual reason and one development issue. Propose at most one reusable change. Check it against retained examples and a different form. After several reviewed articles use `assist --mode drift` to simplify redundant rules and distinguish changed taste from regressions. The first three real articles are an observation cohort, not three synthetic successes; missing author observations remain pending.

## Maintenance and portfolio memory

`editorial index --run-id RUN_ID --workspace PRIVATE_WORKBENCH` records source/claim dependencies, exact passage hashes, summary/card/feed/visual surfaces, first publication date and recent prose moves. Generated articles remain generated evidence. `editorial remember --context-file FILE --workspace PRIVATE_WORKBENCH` stores typed author observations/positions, questions, sources or generated suggestions with exact source provenance. An author position requires a human source response. `editorial recall` takes a JSON `query` and retrieves at most three matching entries; generated suggestions remain suggestions. Portfolio memory is not automatically voice evidence. Supply only relevant recalled material to an article; do not append the whole library.

`editorial source-event --run-id RUN_ID --context-file FILE --workspace PRIVATE_WORKBENCH` takes `source`, `before` and `after`. Whitespace-only changes produce no revision recommendation. Other changes remain semantic-review hypotheses and identify affected public surfaces. `assist --mode freshness` can assess the packet. An authorized maintenance revision uses the existing same-URL `revise` flow, preserving first publication date and immutable experiment records. Never infer a publication instruction from a source event alone.

For explicitly delegated editorial revisions, use `revise RUN_ID --request-file FILE --unattended-editorial --authorization "ACTUAL AUTHOR INSTRUCTION" --auto`. This pins the guide, bypasses only the routine passage choice for that revision, and records no new human preference. It does not bypass evidence, visual, QA, publication or live checks. Ordinary new articles still ask for the actual voice selection.

### Verified published sources and collection revisions

Normal `revise RUN_ID` verifies the current canonical page against committed repository and live HTTP 200 bytes before creating a run. It preserves that page's exact first-publication timestamp, separately from its display date, even if the old completed package reconstructed noon. `--expected-source-sha256 HASH` additionally pins a reviewed baseline and rejects drift before reserving a writing model. The request, seed and previous accepted artifacts are checked before creation.

For an already published article without a usable completed run, use `revise --published-slug SLUG --expected-source-sha256 HASH --request-file FILE`. This allowlisted variant verifies the same Git/worktree/live bytes and canonical metadata. It records an immutable `revision-source.html`, source commit/hash/observation time and source kind `verified_published_snapshot`. Its seed is controller-derived, not human-original evidence. It creates no fake parent, claim ledger or completed ancestor and changes no historical run state. Recover actual historical requirements separately in the scoped request; absent brief/claims must be re-established through normal research and verification.

The current public snapshot takes precedence over an older historical article. DRAFT, EDIT and packaging preserve every exact source-bound block quotation, explicitly attributed inline quotation and code payload. A substantive correction to evidence requires an explicit evidence decision rather than silent polishing. A linked inline-code label renders as code inside the link; literal internal-marker-like source text remains literal.

For a collection, inventory first-publication dates and canonical URLs, collapse duplicate runs and exclude immutable experiment records. Keep one compact guide; give each article a reader job, register emphasis, authorized perspective, protected evidence and specific development/edit scope. Review summaries and public descriptions with the article. Compare neighboring openings/development/endings without prescribing variation quotas. Publish serially from current shared surfaces and verify each live revision. Hold only an affected article for missing author intent or exhausted repairs; shared integrity failures hold dependent publication. Human resemblance remains pending until actually judged. Generated revisions do not automatically update the guide.

Contextual review findings follow the field that owns the exact excerpt: manifest captions, alt text and visual titles reopen visual planning; public display fields reopen display review; body prose uses a unique paragraph locator. Older malformed findings can receive an appended locator/owner normalization only from their intact original gate receipt, task packet and source artifacts. The original finding, ER identifier and evidence remain immutable; normalization alone does not resolve the defect. A current field-specific excerpt or explicit visual omission must still resolve it. Historical sources are recovered from verified artifact events after the current index changes. An article-frontmatter finding must be corrected in that current field and agree with the authoritative brief; an already-correct brief alone cannot clear it. Renewed QA reads one current article, claims, display and visual snapshot. Missing, changed or ambiguous original evidence stays unresolved. Pending older QA packets without bound visual inputs are retired and reissued without changing their bytes; committed gate evidence remains authoritative.

Whole-article length validation scopes each author bound to its subject. A referenced challenge's story or notice limit, and a caption, description or summary limit, does not cap the article. Unqualified direct article limits still bind; quoted/code examples remain source data. For a same-URL revision with a controller-owned model-experiment results panel, preserve its exact source-bound markup and both ownership markers once. Publication renders only that narrowly allowlisted block; arbitrary raw HTML remains escaped. Missing, changed or duplicate panels fail preservation rather than relying on a later results updater. No experiment is executed by this rendering repair.

The current article/draft and current visual manifest own later revision work. Historical source articles remain evidence and cannot restore accepted-away prose or omitted diagrams. EDIT, editorial QA and publication reject displayed controller-owned article SVGs that are absent from the current manifest, including an empty manifest. Literal code examples remain examples. A visual omission must survive the finished body and rendered page, not only the plan.

If a late review finds missing reasoning or a whole-development defect after claims were locked, use `amend RUN_ID --reopen-development --reason "SPECIFIC FINDING"` from EDITORIAL_QA, PACKAGE or PUBLISH_APPROVAL in an editorial run. The controller preserves the current article and historical receipts, binds the reason into a fresh DRAFT task, and renews normal development, visual, claim, edit and QA verification. It grants no new author perspective, voice preference, publication approval or experiment authority. Published articles require a new revision; do not weaken naturalization locks to perform content development.

An actual author clarification or new source material that changes scope needs a renewed brief and evidence ledger. Use `amend RUN_ID --reopen-research --reason "ACTUAL SCOPED CORRECTION AND SOURCE EVIDENCE"` from those held review states or DRAFT/DEVELOPMENT_REVIEW. It retains the same run, raw seed, selected writing assignment, current article snapshot and earlier receipts, then rebuilds RESEARCH_PLAN, RESEARCH, intent, recipe and brief before drafting and every normal downstream gate. The immutable `research-amendment` and `research-amendment-source` reach every model packet, so later reviewers see the actual correction and assess newly verified records rather than the superseded scope. The snapshot is not human-original prose or independent evidence. New claims still need verification; a changed draft still needs its ordinary source-bound voice question. No publication or global voice approval is created.

Research amendments are repeat-safe. An identical completed reason returns its existing receipt without restarting progress. A crash while creating bounded attempt windows blocks task dispatch, packaging and publication until the exact original command completes the missing work. Existing attempts, rejected findings, task bytes and human answers are retained. Changed source bytes, a missing reason, mixed amendments, terminal/published runs and uncompleted replacement requests fail explicitly. Use a new revision for a published article; never force a gate, mutate the frozen brief or transfer an old choice label to new candidates.

After a late amendment and renewed packaging, publication planning binds the current package, repository revision, target and frozen style policy again. `next` returns the planning command for stale scope; `advance` refreshes it before honoring a hold or issuing automatic policy approval. A direct approval cannot reuse an older package's plan. An expired approval may retry only its own exact partially committed scope; if the repository moved before publication began, renewal returns to fresh planning and approval. The existing author decision and publication policy still govern continuation; refreshed scope does not create a human voice judgment.

Visual preparation preserves literal code/pre blocks, including internal blank lines and whitespace, and checks exact source evidence before advancing or creating claim locks. If an older run is EDIT/BLOCKED because its intact lock protects altered source evidence, `amend RUN_ID --reopen-development --reason "SPECIFIC FINDING"` can reopen it only when the controller proves that conflict from the bound source and historical locked draft. Retain earlier receipts and locks, restore the original evidence in DRAFT, and renew normal downstream verification. This does not waive source protection, authorize repeated repairs or create a new author preference.

When live verification resumes after a later collection publication, the controller can bind the four shared discovery surfaces to a separate current commit. It requires a clean checkout, exact remote target-branch agreement and descent from the original publication; all original package bindings and own article/assets/stylesheet must remain intact. The article-owned homepage/blog card, feed item and sitemap entry, including their positions, must be unchanged. Live bytes must match that immutable current commit. Receipts retain the original article commit and package and record shared_surface_commit separately. Missing, duplicated or changed entries, unpublished/dirty revisions, altered assets and failed HTTPS checks cannot pass. Do not republish an older package to recover shared-surface verification.

Same-URL publication recognizes older unmarked article cards by one canonical title link, using the actual page URL, document base and canonical origin. Inert markup cannot establish ownership. It rejects missing, duplicated or conflicting ownership. The controller updates only the title, summary, date and reading time on populated cards, adds the missing identifier, and preserves thumbnails, categories, card classes, featured state and position. Later revisions retain those details. This compatibility path creates no new article or author preference.

After an exhausted deployment-propagation window, retain the stop until the operator explicitly authorizes one further check. Use `repair RUN_ID G-LIVE-REVISION --finding "ACTUAL AUTHORIZATION AND FINDING"`. The controller verifies the historical receipts, original pushed publication/package/approval, clean exact remote descendant and unchanged article-owned scope, then requires fresh HTTP 200 and exact bytes for every packaged site file, including styles and assets. It records a separate observation and one durable verification allowance; `verify-live` or `advance` consumes that allowance without republishing. Failure stops again, repeated recovery cannot reset it, and earlier receipts and approvals remain unchanged. A hosting build label alone does not establish settled bytes. This exceptional recovery does not create a human voice judgment.


### Optional GPT revision after publication (controller 3.2.17)

Publication still closes at COMPLETE. Its response offers `:article-flow-revision`
without opening a question, waiting, or starting another Run. Espansr is only the
reusable GPT prompt entry point; GPT reads and confirms the latest article from
the blog (or the older article Jo names) before applying his stream-of-consciousness
feedback. The completed session returns a review ZIP plus its ingestion prompt;
`revise --bundle-file` validates the draft, feedback, source and optional diagrams
and captures. Missing legacy source is retrieved once from verified backend
material, never supplied by the author. See [the prompt and exact handoff contract](article-flow-revision-prompt.md).

New public packages include a linked `.revision.json` with the already-public
body Markdown and a controller-computed source identity. Hidden frontmatter, private feedback, run path,
credentials and author evidence are excluded. For an older page, `revision-export`
reads exact Git/worktree/live source bytes and exports a private `source.json` and
`article.md`; it starts no Run or publication.

`revise --source-file SOURCE --candidate-file CANDIDATE --request-file FEEDBACK
--unattended-editorial --authorization ACTUAL_AUTHOR_REQUEST --auto` accepts the
complete revised Markdown separately from exact author feedback. Strict identity,
source hash, links, source-bound quotations/code and images are checked before
Run creation. The controller carries supplied prose through DRAFT and EDIT under
honest external-assistant provenance; no selected writer task, exact GPT model or
human voice judgment is invented. Normal research, development, fact, editorial,
rendering, package and live checks remain. Failed checks that require prose changes
hold the candidate for correction, without a replacement rewrite. Preserved image
bytes are verified and packaged explicitly; no new diagram is requested by this
prose import. HTML and assets are fenced again before publication. Exact retries
return their existing Run and never resume a blocked owner. Same URL and original
publication timestamp remain source-bound. An explicit revision request authorizes
automatic continuation through validation and republishing within existing holds,
capability and effect-reconciliation boundaries.

Controller 3.2.18 reserves an exact external intake before creating its Run or
reserving a writer. The source-file, candidate and feedback hashes identify one
durable owner under the shared runs root, with the same cross-host lock used by
Windows and WSL. Concurrent submissions return that owner. An interruption before
the intake artifacts, or even before Run creation, retains the reserved identity
and requires reconciliation under it; retrying cannot create another Run or clear
a Stop. An incomplete intake cannot dispatch model tasks or continue as an
ordinary article. Imports from earlier versions retain their artifact-bound retry identity.

In a Windows-created linked worktree, WSL uses Linux Git with the explicitly
resolved Git directory for object and index reads, with optional index writes
disabled. Repository mutations keep their existing Windows Git route. This avoids
per-file Windows interop launches during integrity checks without changing Git
ownership, publication authority, credentials or repository configuration.
