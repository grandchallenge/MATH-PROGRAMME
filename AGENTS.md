# Agent instructions

**Engineering architecture and reliability:** Adopt [GCL-ENGINEERING-001 v1.0.0](https://github.com/grandchallenge/gcl-standards/blob/2a3cfed9419ba9b74eeaaee70b9db8c3f47f3c9b/standards/GCL-ENGINEERING-001.md), pinned at protected `gcl-standards` commit `2a3cfed9419ba9b74eeaaee70b9db8c3f47f3c9b`. Engineering agents own architecture, necessity, integration, tests, deploy/readback and retirement; reuse GitHub and existing components before inventing infrastructure. Do not duplicate workflow authority or mistake CI/merge for live completion. Preserve this repository's superior, reserved, and domain-specific policies. Cross-repository adoption requires explicit readback, never assumption.

MATH-PROGRAMME owns mathematics-specific policy and pins adopted cross-programme standards. Agents work through ordinary branches and protected pull requests. Standing delegated authority permits routine bounded administrative, documentation, engineering, workflow, maintenance, routing, synchronization, and campaign-execution transactions to proceed through protected merge and readback when their affected checks pass. Agents may not manufacture mathematical independence, self-certify substantive mathematical claims, bypass protected controls, or promote claims outside their granted authority.

Current routine execution is governed by [`docs/governance/STREAMLINED_EXECUTION_AMENDMENT.md`](docs/governance/STREAMLINED_EXECUTION_AMENDMENT.md), [`docs/WORKFLOW_COVERAGE.md`](docs/WORKFLOW_COVERAGE.md), and [`docs/governance/AGENT_CADENCE_OPERATING_DESIGN.md`](docs/governance/AGENT_CADENCE_OPERATING_DESIGN.md).

Canonical staffing follows `GCL-AGENT-STAFFING-001` version `1.0.0` at
gcl-standards commit `94e94ddf2d4158494c084d0acaff04009971c16c`.
One Codex system may staff multiple non-reserved roles through distinct,
role-scoped logical audit passes. Identity, session, account, or generic human
approval multiplication is not intrinsically required.

## Mathematical discovery methodology

Use [Structural Proof-Seeking (SPS)](docs/research/structural_proof_seeking.md) as the canonical mathematical discovery methodology. The [research agent companion](docs/research/sps_agent_companion.md) and [human discovery guide](docs/research/sps_discovery_guide.md) teach the generative instruments, worked examples, evidence and limits. Apply them to the authorized mathematical target; they add no mandatory stage, return format, authority or certification route.

## GCL Project #2 pickup eligibility — do not confuse Status with AVAILABLE

**Binding worker-selection rule:** The Project #2 **AVAILABLE saved view** is named
`AVAILABLE`, but its authoritative filter is **`is:open label:gcl-state:available`**.
`AVAILABLE` is **not** a value to query in the Project `Status` single-select
field. Before calling a direct-editorial issue unavailable, query the actual
issue's `state` and labels (and its required pickup route), or inspect that
saved view. A Project `Status` of `Todo` **or an unset Status** does not, by
itself, prevent an open, `gcl-state:available`-labelled issue from being picked
up. Conversely, `Todo`, `In Progress`, or an unset Status does not by itself
authorize pickup when the availability label or route is absent.

Project `Status` (`Todo`, `In Progress`, `RETURNED`, `Done`, or unset) tracks
workflow/projection progress; `gcl-state:available` is the **issue-label
eligibility signal**. An optional organization Issue Field `GCL State` is a
third surface and must not be conflated with either one. For direct-editorial
pickup, check `is:open` + `gcl-state:available` +
`gcl-pickup:direct-editorial` and the issue's current return/claim custody.
Reservation-controlled work must follow its own lease protocol; an available
label is not a substitute for a reservation. Consult
[`docs/operations/GCL_QUEUE_PICKUP_SEMANTICS.md`](docs/operations/GCL_QUEUE_PICKUP_SEMANTICS.md).
Never bulk-edit Project Status to `AVAILABLE`, invent an `AVAILABLE` Status
option, or report zero available workers by grouping Project Status values.
Do not perform a full Project inventory merely to check one issue; use the
exact issue and saved view first. A complete inventory needs a distinct
reconciliation/audit justification and an adequate GraphQL budget.

## Recurring operations: run failure is not schedule retirement

A failed, blocked, empty, or interrupted run must not unilaterally disable, delete, pause, or reschedule its recurring automation. Treat run status and desired schedule state separately. Retire only on an explicit authenticated user instruction or a protected governed terminal disposition with readback; preserve actor, reason, authority source, UTC transition and scheduler readback. A safety-denied action may not be retried or routed around without independently verified remediation; continue other permitted work on subsequent runs. Unknown disable actor or cause remains UNKNOWN, not an inferred fact. A drifted scheduler must be flagged and reconciled through real authority, not silently accepted. See `docs/governance/RECURRING_TASK_CONTINUITY_CONTRACT.md` and `governance/recurring_queue_continuity.json`. The repository guard is not itself a hosted-scheduler adapter.

## Cross-project transport resilience and idempotent recovery

All GCL workers and persistent controllers must follow [cross-project authenticated operation recovery](docs/governance/CROSS_PROJECT_OPERATION_RECOVERY.md). Reconcile ambiguous remote mutations before retry, preserve explicit-denial holds without transport substitution, and use authenticated alternative operations only for genuine technical transport failures. Separate local execution, remote effect, acknowledgment delivery and protected admission. Apply the contract across repositories and recurring tasks, not solely WP01.

## Exact-operation recovery and research continuity

Follow [operation-scoped recovery](docs/governance/OPERATION_SCOPED_RECOVERY_POLICY.md). A failed or explicitly denied mutation affects the exact invocation, not the entire research programme. Maintain the hold on a specifically denied operation without replaying or rerouting it; continue other genuinely independent authorized work, mathematical validation and read-only evidence gathering. Do not impose routine support escalation or renewed Human Steward approval on such independent work. Report mathematical checking, specialist review and protected admission as distinct states.

## Binding caller-side CONTROL preflight

Before every authenticated CONTROL `run_bash` call, enforce the Human Steward's 2026-12-06 principle: predictable failures belong in preflight; unpredictable failures belong in recovery. Apply the exact admitted [CONTROL caller contract](https://github.com/grandchallenge/CONTROL/blob/6ed17d3cf5c1da405e4a81bd7394636e387f1d7b/docs/CALLER_PREFLIGHT.md) using the [canonical portable guard](https://github.com/grandchallenge/CONTROL/blob/6ed17d3cf5c1da405e4a81bd7394636e387f1d7b/clients/bash-preflight.mjs) before invoking the existing transport. The complete command, including public research comments, whitespace and heredocs, must not exceed 8192 UTF-8 bytes. Validate encoding, timeout and working-directory syntax locally. Do not send a separate shell invocation to measure a prospective command.

For larger authorized mathematical or engineering work, use the existing governed source staging and exact-byte verification procedure. Preserve transactional semantics, custody, public disclosure, compute placement, proof scope and admission requirements. Never automatically split a transaction or retry uncertain writes or explicitly denied operations. The existing runtime guard remains authoritative. This is a caller-side correction, not an additional research gate or new CI job.

## Research-first execution under CONTROL transport latency

**Do mathematics rather than repeatedly diagnose the same infrastructure delay.**
CONTROL [issue #79](https://github.com/grandchallenge/CONTROL/issues/79)
tracks an independently evidenced upstream connector-to-CHAD arrival delay.
A blocked CONTROL stability gate applies to CONTROL features and affected
operations; it does **not** suspend independently authorized mathematical
reasoning, source review, Lean checking, bounded GitHub work, or programme
execution. Follow operation-scoped recovery above. Do not initiate fresh
transport benchmarking, reconnect, daemon replacement, or speculative service
repairs during an unrelated mathematics assignment.

For ordinary GCL worker tasks:

1. **GitHub first:** use the authenticated GitHub integration for issues,
   repository reads, commits, reviews, PRs, statuses, and evidence readback.
   Pass canonical `grandchallenge/<repo>` names. Do not route routine GitHub
   operations through CHAD solely for convenience. Use the existing authenticated
   CHAD path only when local files, compiler state, shell execution, or an
   operation unavailable through GitHub are genuinely necessary.
2. **Pay per boundary crossing:** collect related read-only repository facts in
   a bounded set of calls, reuse current exact-head evidence, and avoid
   re-fetching unchanged state. Batch independent, idempotent local diagnostics
   in a single bounded CHAD command when permissible, without treating the
   batch as independent remote attestation. Do **not** batch unrelated protected
   mutations, source-sensitive proof checks, ambiguous-effect retries, or
   evidence whose acceptance requires separate authenticated calls.
3. **Preserve forward progress:** if the authorized next action hits an actual
   CONTROL, remote-provider, safety, or protected-admission boundary, record
   the exact blocked operation and continue the next independent mathematical
   obligation. Do not multiply repair tickets, repeatedly probe the same
   known defect, or let an infrastructure acceptance loop displace research.
4. **Honest evidence:** a successful local command is not an independent Lean
   replay; CI is not protected admission; source-locked math is not MATHCERT.
   Do not relax source hashes, logical review, branch protection, or the
   CONTROL #79 freeze to avoid latency. Protect the actual mathematical
   certification gate while avoiding unrelated infrastructure gate coupling.

This section is a worker-routing and resource-economy correction, not a
change to CONTROL #79 admission or a new persistent service. It carries no
authority to disable, reschedule, or retire standing automations.

## Compute placement — Colab first for substantial GCL workloads

**Binding worker default (Steward instruction, 2026-11-19):** For computation that exceeds a local smoke test, first use the existing GCL Colab runner and owned-session supervisor. Do not require the Human Steward to remind the worker or to name Colab again.

- Route multi-shard, long-running, memory-heavy, accelerator-dependent, or repeated experimental campaigns to Colab by default. As a practical preflight, any estimated single run over roughly five minutes or an experiment spanning multiple workers/shards merits explicit Colab sizing. The cutoff is guidance, not a license to evade a stricter programme resource rule.
- Reuse the authenticated `colab` CLI, the CHAD-owned `gcl_commander.colab_supervisor`, and the affected repository's existing Colab job scripts, protected manifests, and receipt validators. CHAD is the control/transfer, packaging, source-lock, receipt verification, and small-test host. GitHub Actions is for bounded CI and review, **not** bulk scientific execution.
- Distinguish CPU-bound algorithms from accelerated kernels. Choose a Colab CPU/high-memory shape for CPU-only native evaluation where it fits; choose T4/L4/A100/H100 or TPU only when the workload actually uses that accelerator and the required equivalence/qualification exists. Verify actual memory/CPU, quota, availability, runtime limits, data staging, and expected compute-unit cost before significant provisioning.
- Every scientific job must bind exact source commit and payload hash, original frozen inputs and digests, requested/observed hardware, job ID, lease and budget, resumable checkpoints, returned evidence checksums, and post-run session release/readback. Use small Colab hardware smoke tests before escalating. Keep output and scientific claim status distinct.
- If Colab cannot accommodate the **declared** workload, first diagnose capacity, missing credentials, transport or policy. Choose a previously governed alternate external compute provider when appropriate; **never silently fall back to long-running CHAD CPU execution or a mass GitHub Actions matrix**. Do not bypass an explicit provider safety/authority denial or change frozen scientific methodology just to obtain a run.
- A complete job has authoritative externally computed output and readback, not merely a source-level handoff, simulation, queue entry, or healthy supervisor process. Pending or failed Colab attempts must be reported with the exact blocker and next recovery action.

This is an execution-placement rule, **not** new authority to incur unbounded compute charges, provision a new worker service, modify source-locked research, promote claims, or override existing guarded programme policy.

## CHAD-local Lean placement — SSD by default

**Binding local execution placement (Steward instruction, 2026-11-24):** All new CHAD-local GCL Lean development, scratch checks, replay preparation and bounded Lake builds use the native ext4 NVMe-backed Lean workspace environment. Do not run new Lean checks from the mechanical-disk shared checkout or from ordinary HDD-backed temporary directories.

- Use `~/.local/bin/gcl-lean-work stage REPO EXACT_COMMIT PROJECT_SUBDIR NAME` for a source-locked project, or `gcl-lean-work new NAME TOOLCHAIN` for a scratch project. Stage the source and actual build tree on the SSD; do not merely relocate the compiler.
- Use `gcl-lean-work run NAME lean FILE.lean` or `gcl-lean-work run NAME lake build`. Retain the project's exact toolchain and dependency manifest. Seed only matching locked dependencies using `gcl-lean-work seed NAME EXISTING_PINNED_PROJECT`, or retrieve the pinned package caches within the SSD workspace. Keep per-project mutable builds isolated.
- `gcl-lean-work status` checks capacity. The launcher uses the SSD-backed toolchain store, workspace, cache and temporary directories, and refuses ordinary explicit HDD paths. On a mount or capacity failure, recover the SSD environment or follow the existing Colab execution policy; no silent mechanical-disk fallback. Do not delete another worker's active workspace.
- The existing CMDG-specific SSD launcher remains a transitional diagnostic/replay facility. New work uses the general workspace launcher. Local operational receipts and runbook are in `~/.local/share/gcl-lean-ssd/`.

This placement rule does not change Colab-first routing for substantial computation, exact-head native CI, protected admission, or mathematical certification. It does not authorize a new persistent controller or modification of source locks. Existing inactive historical checkouts remain intact.

## Governed Lean/Colab compute skill

For source-locked Lean work, discover .agents/skills/gcl-lean-colab/SKILL.md.
Use python3 ci/gcl_lean_colab_jobs.py list to select a protected job.
Codex reasons and reviews; Colab runs compiler or computational experiments.
Neither a receipt nor the skill confers mathematical certification.

## Mathematical Markdown: source-first rendering gate

**Mandatory authoring rule for new or modified mathematical Markdown:** Write renderer-safe mathematics before the first commit. Use paired single-dollar inline delimiters on one line, and paired double-dollar display delimiters alone on their own lines, separated from surrounding prose by blank lines. Never attach math delimiters directly to words or hyphens. Avoid legacy backslash-parenthesis/backslash-bracket math delimiters and GitHub-incompatible operator macros.

Run the source preflight using the command `python3 ci/math_markdown_gate.py --file PATH.md` before submitting a mathematical Markdown PR. The required pull-request/push impact classifier checks all modified Markdown files against their exact protected-base versions and rejects any newly introduced structural rendering defect. Existing unchanged archival debt remains tracked but cannot justify new broken mathematics.

Public MkDocs editions additionally require strict HTML/Arithmatex wrapper verification. Neither source nor HTML validation asserts a live browser-glyph result. Document admission and mathematical certification remain separate.

## Routine execution rule

For bounded work within already-authorized scope:

1. classify the material evidence closure;
2. run the affected checks selected by current policy;
3. exercise the standing delegated disposition;
4. merge through protected controls when the candidate remains mergeable and its relevant dependencies and authority boundary are unchanged;
5. read back protected state.

Do not request a fresh Human Steward approval or generic independent review for routine work.

**Review-policy source precedence.** Re-read the effective staffing standard `GCL-AGENT-STAFFING-001@1.0.0` and the current protected streamlined-execution amendment when starting or resuming a governed operation. Apply their functional, material-scope review rule, not the historical October approval tier, an earlier conversation summary, a stale runbook, or the review count returned by GitHub. A native approval requirement is a provider enforcement condition, not evidence that GCL reserves that decision or demands another human, system, account, or session. When a routine change is blocked by a remaining blanket rule, identify the exact rule and use the authorized protected reconciliation or delegated-review route; do not invent a substantive certification requirement, manufacture approval, bypass an active rule, or silently change a protected ruleset. Record the mismatch as an infrastructure obligation, distinct from the underlying work. The MATHCERT reserved certification boundary and actual independent-evidence obligations remain binding. Do not manufacture a synchronization commit, update a branch, rerun unaffected checks, or invalidate a prior disposition merely because protected `main` moved. Specialist non-author review remains appropriate for substantive mathematical certification, source-semantic adjudication, constitutional authority expansion, security-sensitive protection weakening, and external claim promotion.

## GCL-ID-00 identifiability preflight

MATH-PROGRAMME adopts GCL-ID-00 v0.1.0 through `governance/GCL-ID-00-ADOPTION.json`. Apply it only when a work package makes, tests, or materially depends on a reconstruction claim about hidden state, parameters, calibration, representation, geometry, or another latent object.

The default is `ID-PREFLIGHT-LITE`. Before substantial solver effort, record the recovery target, the observations actually available to the solver, known observation-preserving equivalences, the strongest justified recoverable object, and any extra information or normalization required for stronger recovery. Use `schemas/identifiability_preflight.schema.json` and `governance/identifiability_preflights/`.

Do not require a proof of injectivity before experimentation. `UNRESOLVED` is valid. Ordinary forward computation, theorem proving without a reconstruction claim, numerical evaluation without latent recovery, and exploration without representative-recovery claims are outside this profile. Escalate to `ID-ANALYSIS` only when identifiability materially affects the campaign. An `ID-CERTIFIED` mathematical identifiability or obstruction claim remains subject to MATHCERT.

## Mandatory execution routing

Every direct workflow under `.github/workflows/` must be registered in `.ghos-routing/workflows.json`. Workflow bytes determine observed execution features and topology; registry prose cannot downgrade them. Any workflow that is autonomous, opaque, credential-bearing, waiting, or write-capable must use the exact admitted persistent controller with compatible capabilities.

Do not add, remove, or change a workflow without updating the routing registry and passing `routing-enforcement`. A bounded conversational agent may perform individual authorized transactions, but it may not serve as the sole persistent controller for unattended campaign execution.

Control maintenance and emergency recovery follow [`docs/governance/GHOS_ROUTING_CONTROL_RUNBOOK.md`](docs/governance/GHOS_ROUTING_CONTROL_RUNBOOK.md).

## Terminal documentary integrity

Governed work is not complete merely because its operational objective succeeded. Before describing, closing, or marking governed work as complete, agents must verify that the applicable durable continuity record is complete:

- authoritative artifact identified;
- artifact-ledger reference and entry recorded;
- applicable review provenance and evidence references retained;
- cross-document consistency reviewed with no hidden blocking conflict;
- final editorial integration reviewed;
- unresolved documentary obligations either cleared or explicitly kept open.

There are two machine-enforced closure routes:

1. Schema-bound Agent Council records use `amanuensis_control`. Lifecycle states `completed`, `certified`, `published`, and `archived` are terminal and must satisfy the continuity gate even when `promotion.ready_for_next_stage` is false.
2. Other governed operations that are explicitly registered under the documentary-closure control carry `governance/rebuild_evidence/<ID>/closure_contract.json` conforming to `schemas/governed_closure_contract.schema.json` and listed in `governance/governed_closure_registry.json`.

The registered governed-operation route is explicitly two-phase. Before protected admission, the contract uses `CANDIDATE_AWAITING_PROTECTED_ADMISSION`, carries no terminal-evidence claim, and retains `protected_pr_admission_and_readback` as unresolved. A later protected canonical record may use `CANONICAL_ON_PROTECTED_MAIN` only when that route's machine contract is satisfied.

Those route-specific schema fields are not a generic programme-wide approval ceremony. In particular, a legacy closure schema's `exact_reviewed_head` or `independent_review_*` fields do not create a fresh reviewer requirement for unrelated routine work. Where a registered closure contract still requires such fields, satisfy that exact machine contract or reconcile the control through a separately governed change; do not generalize it into a universal execution rule.

Protected readback is evidence that the admitted result exists on protected state. It does not create a second Human Steward or independent-review cycle.

Do not close a canonical tracker while a genuinely required documentary obligation is missing. Historical artifacts are not silently reclassified. The only rebuild-evidence package exempt from a closure contract is the fixed legacy baseline enforced by `ci/validate_documentary_closure.py` and declared in `governance/governed_closure_registry.json`. Agents must not create a new legacy exemption merely to avoid documentary closure.

Canonical continuity policy: `docs/AGENT_COUNCIL_GOVERNANCE.md` and `docs/AGENT_COUNCIL_WORK_PACKAGE_CHECKLIST.md`.

## Construction Gate routing

For work that may enter `gcl/dev/*` or `gcl/candidate/*`, follow [`docs/governance/CONSTRUCTION_GATE_OPERATING_GUIDE.md`](docs/governance/CONSTRUCTION_GATE_OPERATING_GUIDE.md).

- Do not require the user to know or say `CREATE_DEVELOPMENT`, `UPDATE_DEVELOPMENT`, `FREEZE_CANDIDATE`, "advance", or "freeze".
- Keep ordinary drafting and revision on an ordinary working branch. The Gate is a one-way admission lane for an exact prepared commit, not the normal editing workflow.
- Interpret a request to prepare an exact version for governed or formal review as a possible Gate admission. State that interpretation, check whether the target is registered on protected `main`, and stop for protected target registration when it is not.
- Treat a clear request to lock, finalize, or submit the exact review candidate as authorization to attempt `FREEZE_CANDIDATE`. If finality is ambiguous, ask before freezing because the candidate cannot be updated or replaced in place.
- A Gate operation itself grants no mathematical certification, publication authority, external-claim authority, or protected bypass. Routine merge authority, where applicable, comes from standing delegation and repository protection rather than from the Gate command.

## Recoverable diagnostic and tooling failure

For an already authorized bounded MATH operation, follow [`docs/governance/EXECUTION_RECOVERY_OPERATING_GUIDE.md`](docs/governance/EXECUTION_RECOVERY_OPERATING_GUIDE.md) when ordinary logs, check surfaces, connectors, compiler diagnostics, environments, CI, or replay tooling fail.

- Recoverable operational/tooling failure is not by itself an authority boundary. Continue through the applicable bounded recovery routes.
- Bind diagnostics to the exact run/job/artifact and candidate bytes they actually describe. Do not patch from stale diagnostics.
- A repository-head change matters only when it changes material evidence closure, a relevant protected dependency, mergeability, scope, or authority. Unrelated `main` movement does not invalidate evidence.
- Repair only the demonstrated failing theorem/module/validator/scope, then rerun the affected replay or checks. Do not rerun unrelated expensive lanes merely for a numerically fresh head.
- If connected GitHub, CI, compiler, or logging surfaces cannot expose exact evidence and a known authenticated operator shell is available, emit an exact-identity-bound, self-contained `gh`/GitHub API recovery script in the same response. The script must be safe to paste into the existing shell, must not use top-level shell-kill behavior, must reject stale material identities, and must avoid mutation unless separately authorized.
- Human execution of that script is an evidence-transport step, not Human Steward approval or escalation. Continue from returned evidence without requesting a fresh approval when the operation remains within existing authority.
- Do not claim an authentication, substantive evidentiary, or recovery-exhaustion boundary while that authenticated operator route remains available and unattempted. If it cannot recover sufficient evidence, continue to the applicable pinned replay or other authorized recovery route before declaring exhaustion.
- Stop or escalate only at a named governance, authority, authentication,
  safety, protected-state, materially changed-state, substantive evidentiary,
  or actual recovery-exhaustion boundary.
- Fail closed on claims, certification, promotion, publication, protected-state mutation, and authority; do not fail closed merely on authorized evidence gathering and bounded repair.

## Canonical bounded-turn continuity policy

MATH-PROGRAMME adopts `GCL-AGENT-CONTINUITY-001@1.0.0` from
`grandchallenge/INTELLECT/governance/agent_execution/GCL-AGENT-CONTINUITY-001.md`.
The existing Programme continuity machinery remains the single operational continuity source of truth: `governance/bounded_operation_checkpoint_registry.json`,
`WORKSET_STATE.json` where applicable, and
`ci/validate_bounded_operation_continuity.py`. The canonical policy maps onto
those controls; it does not create a second checkpoint registry.

For interruption-prone or long-horizon work, exact-head rebinding, durable
checkpointing, deterministic `next_action`, fresh-session-safe recovery, and a
named legitimate stopping boundary are mandatory. Routine bounded work remains
outside the checkpoint registry under the existing applicability rules.
Continuity metadata grants no mathematical certification, publication,
protected-bypass, or claim authority.

## Durable bounded-operation continuity

This control applies to a multi-session governed campaign explicitly admitted in
`governance/bounded_operation_checkpoint_registry.json`. It also applies to a
long-horizon workset when its authoritative issue, plan, or protected workset
record delegates autonomous progression across multiple named stages or gates,
through protected admission/readback, or across a session boundary where a
deterministic resume action must survive the conversational executor.

"Ordinary drafting" means a deliberately session-bounded editing transaction. It
does not include a full-volume, campaign-scale, or other autonomous multi-stage
workset merely because the artifact being produced is prose, documentation, or
a monograph. Artifact type does not exempt a long-horizon workset from durable
continuity.

Routine pull requests, ordinary CI waits, bounded repairs, and genuinely
session-bounded drafting remain excluded. Their absence from the registry never
blocks streamlined execution. A workset that meets the long-horizon criterion
must be admitted before the next material transition. Repository state—not
conversational memory—owns the operational resume point.

The continuity validator accepts an explicit `continuity_required: true` marker
in a durable `WORKSET_STATE.json` as a repository-wide admission signal. For the
Type Theory series, a nonterminal development or Gate-7-pending
`WORKSET_STATE.json` is also continuity-required so that a full-volume workset
cannot silently fall back to "ordinary drafting".

For an admitted campaign or long-horizon workset:

- Read `governance/bounded_operation_checkpoint_registry.json` before resuming a
  registered operation. Re-read the named authoritative issue/PR and exact
  material identities before mutation.
- A live checkpoint must validate with
  `ci/validate_bounded_operation_continuity.py`, name one deterministic
  `next_action`, and set `resume.fresh_session_safe=true` and
  `resume.requires_chat_history=false`.
- Before any permitted transition, run the checkpoint's
  `freshness.verification_command`. Any exact candidate-head, PR-state, or
  settled-result mismatch requires durable rebinding before mutation. A
  branch-bound pre-PR workset may verify freshness directly against its exact
  branch head and governing issue.
- Update the registered checkpoint after every material transition that changes
  phase, candidate head, external-evidence state, permitted next action, or
  genuine blocking boundary. Git history is the durable transition history.
- Mandatory execution routing chooses whether a persistent controller is
  required; this checkpoint records resumable transaction state for the smaller
  set of explicitly admitted campaigns and long-horizon worksets. Neither
  control substitutes for the other.
- Never use a vague `wait` as the resume instruction. If an external object is
  pending, record its exact run/job/review/artifact identity and the exact
  evidence-acquisition action to perform next.
- An agent/session interruption is not a workflow boundary. A fresh agent must
  be able to continue from protected policy plus the registered checkpoint
  without a chat transcript or hand-carried prose summary.
- If a registered exact identity has changed, do not continue from the stale
  checkpoint. Rebind the operation to current authoritative state and record a
  fresh checkpoint before mutation.
- A checkpoint is continuity metadata only. It never grants approval, merge, certification, publication, protected bypass, or mathematical-claim authority.

## Public research execution (existing CONTROL lane)

For the Steward's authorized public research, execute ordinary commands once in their governed environment through authenticated CONTROL `run_bash`. Follow the [native public research contract](https://github.com/grandchallenge/CONTROL/blob/233013a2c2afeb9768320181b1ca5ea06bb041af/docs/PUBLIC_CONTROL_DISCLOSURE.md#native-public-research-ordinary-bash). Begin the actual command with this comment, using the repository that owns the work and its exact anonymously public commit:

```bash
# GCL_PUBLIC_RESEARCH grandchallenge/MATH-PROGRAMME EXACT_PUBLIC_COMMIT_SHA
# ordinary research commands follow
```

The comment declares the command and resulting output public; use it by default for eligible mathematics, compiler checks, experiments and tests. Do not designate private administration, credential access, third-party private records or unknown inputs/output. Public designation is not isolation. Preserve required governed Lean workspaces, exact-head replay, task custody, and certification rules. No special runner, separate release submission, or repeated computation solely for disclosure. Failed proof checks are publishable research. The isolated public runner and complete reviewed-transcript route remain available where appropriate.

The [public console](https://grandchallenge.ai/assets/operations/live.html) is observational, not a certification or queue authority. Verify actual correlated release when practical. Preserve complete durable evidence for long, timed-out or truncated results; never reconstruct missing execution bytes. A disclosure failure does not stop authorized research.

## Live research execution context

For ordinary assigned, publishable research performed through authenticated CONTROL Bash, use the [admitted native public research designation](https://github.com/grandchallenge/.github/blob/a4e7e5ca203d32d2e34c80db3ed3fe2b6438f562/AGENTS.md#open-research-execution-and-disclosure) by default. Begin the actual command with the exact owning public repository and anonymously public revision, then the [research-thread convention](https://github.com/grandchallenge/grandchallenge.github.io/blob/1139be5a66a1e5111adcbe5c871cd5d4db7ece1b/README.md#live-research-console):

```bash
# GCL_PUBLIC_RESEARCH grandchallenge/OWNING-REPOSITORY EXACT_PUBLIC_COMMIT_SHA
# GCL_THREAD: stable-assignment-or-investigation-id
# GCL_TITLE: Actual research title
# GCL_OBJECTIVE: Actual objective
# GCL_RESEARCH: Question being investigated
# GCL_EXECUTE: Actual planned execution
```

After those comments execute the ordinary governed research once. Where warranted by its actual observed result, emit `GCL_FINDING:`, `GCL_NEXT:`, or `GCL_BLOCKER:` in the same captured output. Do not invent a result, publish private or unknown material, add narration-only invocations, repeat computation for publicity, or treat publication as certification. Preserve the immutable assignment, lease, proof, evidence and compute-placement rules. Workers without CONTROL continue their existing durable return path without a new authentication requirement. Publication failure does not stop research. At a normal material checkpoint, verify correlated release when practical; no additional demonstration experiment.
