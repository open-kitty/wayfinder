---
title: "Hidden Treasure: remediation and its relationship to the research"
description: What Core's ongoing remediation changed since Operation Switchyard's pin, which earlier findings still hold, and where remediation does and does not converge. Evidence only.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, remediation, migrations, historical-evidence]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
---

# Hidden Treasure: remediation and its relationship to the research

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This is the remediation line of Operation Hidden Treasure. It read the
> commits on Core's `main` between Operation Switchyard's pin and the current
> pin, the heads of a set of unmerged remediation branches, and the syntheses,
> corrections and write-ups of the earlier research held in Wayfinder. It ran
> no Core test and no CLI path, did not query GitHub, and did not read the
> Operation Legacy reports themselves. It shares its commissioning context and
> sources with the other lines of the investigation and is not independent
> corroboration of them. "Draft" above means unapproved.
>
> **The approved upgrade-floor decision and the authority under which
> remediation runs are not evaluated or changed by this page.** It describes
> what the remediation is observably doing and how that relates to earlier
> findings. Nothing on this page is ratified or decided; its recommendations
> stay recommendations.

The executive debrief and index of the investigation is [README.md](./README.md).
Sibling lines: [architectural review](./architectural-review.md),
[capability assessment](./capability-assessment.md),
[existing capabilities in Core](./existing-capabilities-core.md),
[existing capabilities in governance and events](./existing-capabilities-governance-and-events.md),
[operational evidence](./operational-evidence.md),
[evolutionary options](./evolutionary-options.md) and
[architectural feedback](./architectural-feedback.md).

## Pins and labels

- Core, `open-kitty/spec-kitty`, at
  `b7b31eceeb1a84342a4707726191bd95f5b69356` (`main`, 11 December 2026).
  Paths are cited as `path:line` under this pin unless a branch is named.
- Comparison pin: Core at `7b376ae019` (10 December 2026), the pin of
  [Operation Switchyard](../operation-switchyard.md).
- Wayfinder at `a9d6475`.

Code and commits in Core are cited as evidence, never as intended
architecture.

| Label | Meaning |
|---|---|
| [O] | Observed at the pin (path and line, or commit) |
| [X] | Reproduced by execution. On this page that means a `git` or `grep` measurement only |
| [H] | Historical evidence; may no longer hold |
| [I] | Interpretation by this line |
| [?] | Hypothesis |
| [Rec] | Recommendation |
| [R] | Relayed by another researcher and not re-verified (used only in the [last section](#facts-relayed-by-the-legacy-researcher)) |

Section numbers such as "§3.2" and the identifiers SO-1 to SO-19 and AD-1 to
AD-10 are those of the Switchyard synthesis, as carried on the
[Switchyard page](../operation-switchyard.md).

## In brief

Between the two pins `main` moved by 33 commits in about one day. What landed
is almost entirely *subtraction of things with no consumer* (tests and gates:
about −19.5k lines; source: about −2.9k lines), plus *recovery-text and
refusal fixes* for release candidate 9 (rc9).

**None of the files that carry Switchyard's architecturally significant
findings changed.** The placement router, the two "landed" signals, the three
status-read doors, the evidence-code twins, the skills that teach topology,
the hard-coded `kitty-specs` literal, the migration registry and manifest, and
the unpinned merge probes behind #8083 are byte-identical at both pins [X].

The upgrade floor, the #8083 fix and eight Phase II clusters exist only as
unmerged branches.

Remediation is observably doing four things: deleting unconsumed stock,
converging predicates inside one module, repairing recovery instructions, and
closing integrity gaps by extending existing guards. It has declined
everything that would change the semantics of a diverged pair. The mechanisms
that *produce* liabilities are still running. One, gate proliferation,
reversed for a day under a commissioned runner, with no change to the rule
that generates it.

## What changed between the pins

### Reachability and size [X]

- After a bounded fetch (depth 400), `7b376ae019` is reachable.
  `7b376ae019..b7b31eceeb` is **33 commits**, 10 to 11 December 2026.
- Whole diff: 293 files, +33,084 / −57,343. **About 31k of each side is one
  file**, `.github/ci-shard-timings.json`, an automated recapture. It is noise
  for this purpose.
- Net of that file:

| Area | Files | Added | Deleted | Dominant content |
|---|---|---|---|---|
| `tests/` | 183 | 1,435 | 19,488 | 13.6k deleted under `tests/architectural`; 2.4k under `tests/release` |
| `src/` | 73 | 664 | 2,907 | `core/vcs/*` (−1.5k), `upgrade/metadata.py`, caller-less modules |
| `research/home_pin_gate`, `scripts/` | 4 | 0 | 3,785 | A spent verdict ledger; an inventory deriver; two one-off scripts |
| `docs/` | 22 | 57 | 16 | 14 changelog fragments; three ADR touch-ups |
| `kitty-specs/`, `kitty-ops/` | 0 | 0 | 0 | No Mission or Op record changed |

[O] `kitty-specs/` and `kitty-ops/` did not change at all. Decalcification
and the rc9 work leave **no Mission or Op record** in the repository between
the pins. Their trace is commit messages and changelog fragments
(`docs/changelog/unreleased/decalc2-*.md`,
`decalcify-test-suite.internal.md`).

[I] Remediation is therefore running outside the product's own coordination
mechanism. That is neither good nor bad in itself. It does mean the
remediation is not evidence about how the Mission machinery behaves under
simplification work.

### Themes on `main` [O, from commit messages and diffs]

| Theme | Commits | Size | What it is |
|---|---|---|---|
| Phase I: tests and gates | `cf8f3efc`, `428b7e74`, `2ac72f0e`, `51011fa6`, `1a70563f`, `107d97d4`, `feed9aa1` | ≈ −19k test and gate lines | Retires gates whose subject is retired, that have a stronger twin, or that check wording. Collapses ten `SPEC_KITTY_HOME` pin gates, five helpers and five ledgers into one gate (−12.0k in one commit). Retires a census oracle whose exclusions "excluded nothing". Keeps one run of the completion-manifest freshness check |
| Phase II: implementation liabilities, cluster 1 | `a5af39b6` | 89 files, −5.3k | Removes the unused VCS abstraction (`GitVCS`, `VCSProtocol`, backend detection), `consolidation/ordering.py`, `context/middleware.py`, a retrospective shim and a dozen caller-less functions |
| Phase II: cluster 3, migration-runner residue | `82e38ee4` | 39 files, −1.6k | Removes `ProjectMetadata.record_migration` and `has_migration` (dead since the ledger cutover), `BaseMigration.min_version` and two one-off scripts; rewrites the migrations README. "No shipped migration, order-manifest entry, ledger record or selection decision changes." |
| rc9: refusals whose printed recovery must run as printed | `0c3c8fac`, `6faeacf6`, `eab44b07`, `cde8d715`…`c9ce8bf5`, `da0e7420`, `b7b31ece` | ≈ +0.5k source | #7887 G4 recovery, #7881 accept fix-order, #8011 canceled-lane tip |
| rc9: agent asset install (ruling DL6) | `6fc0351c`, `344188b2`, `12caf575` | +0.5k | Startup only *refreshes* assets already installed. A *first* install is explicit (`init`, `agent config add`, `sync --create-missing`, `upgrade`, doctor repairs). ADR 2026-10-20-1 amended |
| Housekeeping | `69c73e12`, `74ef8bc8`, `ff2572bb`, changelog commits | Small | Stale references repointed |

### In flight, unmerged at the pin [X]

Branch heads were fetched as objects only and read at one moment. They may
change before landing. The branches are described here, not named.

| Branch | Ahead of `main` | Size | Content |
|---|---|---|---|
| The upgrade-floor branch | 9 commits (6 are `wip(tests)`) | 263 files, −39,951 / +697 | `UPGRADE_FLOOR_REFUSED` at 3.2.7; deletes 102 migrations; manifest 144 → 42; unversioned projects need ledger evidence |
| The superseded-migrations branch | 2 | −2,062 | Removes two superseded gitignore backfill migrations |
| The rc9 absorption-probe branch | 5 | +427 / −20 | The #8083 fix: the three absorption proofs run the merge-attribute guard and the pinned merge environment, and fail closed on an unregistered driver |
| Three rc9 branches: containment sequence, recovery texts, issue-verdict fail-closed | 5 / 18 / 4 | +0.3k / +1.0k / +0.3k | Printed release and recovery sequences; #8048 fail-closed |
| The Phase II lane-predicates branch | 1 | +57 / −30 | SO-3: one definition of "reviewed" lanes; one dependency-readiness loop |
| The Phase II one-actor-rule branch | 1 | +308 / −39 | SO-5, #8006, #7902: one `classify_actor`; a system write is never implementer of record |
| The Phase II resolver-reuse branch | 1 | +23 / −123 | SO-6: the retrospective generator resolves a handle as the record writer does |
| The Phase II shim-registry retirement branch | 1 | −2,464 | SO-8 (operator decision, 11 December 2026): removes `doctor shim-registry` and its engine; keeps the unregistered-shim scanner |
| The Phase II retrospective gate-chain branch | 1 | −5,084 | SO-15: removes a completion gate chain "nothing called" |
| The Phase II stale-texts branch | 2 | +69 / −64 | SO-10, SO-16: prompt and consolidate messages; architecture-doc references |
| Two Phase II branches: pack residue, pending-origin remedy | 3 / 1 | −547 / small | Caller-less charter pack residue; one remedy text |

[I] **The larger part of remediation by line count is not on `main` at the
pin.** Anything said below about the floor, #8083, or SO-3, 5, 6, 8, 10, 15
and 16 is about branches.

## Currency of the Switchyard findings

Method: `git diff --quiet 7b376ae019..b7b31eceeb -- <path>` for each cited
path, then a re-measurement at the pin [X]. "Unchanged" means byte-identical
between the pins, so Switchyard's line references still hold.

| Finding (Switchyard §) | State at the pin | Evidence |
|---|---|---|
| Three-role and topology table (§2.1): the physical place of Coordination differs by topology; four topologies | **Unchanged** | `src/mission_runtime/` has no diff. `MissionTopology`, "four mission shapes", at `src/mission_runtime/context.py:44-52` [O]. `lanes/` and `coordination/` changed in one file each, neither on a role-resolution path (`lanes/claim_base.py` +13 for #8011; `coordination/workspace.py` one line) |
| Status-read doors (§3.2; SO-1) | **Unchanged; SO-1 declined** | Call-site counts at the pin: `resolve_status_read(` 35; `read_dir(…STATUS_STATE` 21 lines matched (Switchyard: 14 callers; this line's grep is looser); `resolve_status_surface*(` 10 lines (Switchyard: 7) [X]. `status/read_surface.py` unchanged. The count difference is method, not change |
| Two "landed" signals (§7 item 1; AD-1) | **Unchanged** | `mission_runtime/lifecycle_phase.py:61-69,99-105` keys on `baseline_merge_commit`; `mission_runtime/landing.py:12` keys on `merged_at` [O]. No diff in either. The issue-verdict fail-closed branch (#8048, #7990) is unmerged |
| Implementer of record, two authorities (§7 item 2; AD-8; #8006) | **Unchanged on `main`; fix in flight** | `status/reducer.py:125` `IMPLEMENTER_OF_RECORD_SLOT` and `status/review_roles.py` unchanged [O]. The one-actor-rule branch adds one classifier and settles #7902's "which event names the implementer" by operator ruling. The persisted reducer slot is not removed (AD-8 stays open) |
| Resolver count ≈ 40 (§3.2) | **Unchanged in the router; one resolver fewer in flight** | `src/mission_runtime/` and `src/specify_cli/missions/` have no diff. The resolver-reuse branch removes the retrospective generator's private scan (SO-6). The 40 was not recounted |
| Router purity (§3.1, §3.3; AD-4) | **Unchanged** | 93 `specify_cli` imports under `src/mission_runtime` at the pin, the same number Switchyard reports [X]. The shrink-only ledger entry is untouched. `routes_through_coordination` appears on 124 lines of `src` (Switchyard: 48 call sites in 25 files; different counting) |
| Hard-coded `kitty-specs` (§3.4; SO-2) | **Unchanged; SO-2 declined** | `core/constants.py:5` `KITTY_SPECS_DIR = "kitty-specs"`; 57 literal `"kitty-specs"` and 5 literal `"kitty-ops"` lines in `src/**/*.py` [X]. 57 is the figure Phase II itself gave when declining |
| Duplicate evidence codes (§2.4 B-D2; SO-11) | **Unchanged** | `consolidation/wp_evidence.py:58-59,99-104`: the `SINGLE_BRANCH_*` twins and the `_SINGLE_BRANCH_ALIASES` map [O]; no diff. The lane-predicates branch touches this file for the lane predicate only |
| Skills teach topology (§2.6; SO-9) | **Unchanged; not in any fetched branch** | `src/charter/offering/skills/` has no diff. `spec-kitty-git-workflow/SKILL.md:149,217` (`cd .worktrees/…`), `references/git-operations-matrix.md:37-38` (`git rebase <mission-branch>`), `spec-kitty-implement-review/SKILL.md:306` (`git merge-base HEAD main`), `core/context_validation.py:166`: all at the same lines [O]. The stale-texts branch covers SO-10 and SO-16 by its own message, **not SO-9** |
| Implement prompt "status is tracked in `<target>`" (B-D4; SO-10) | **Unchanged on `main`; fix in flight** | `cli/commands/agent/workflow_executor.py:1785-1786, 2538` [O] |
| Migrations count and floor (§6; AD-5) | **Count unchanged (144); no floor enforced on `main`; floor in flight** | `order_manifest.txt` has no diff; 144 non-comment ids; 144 `m_*` modules [X]. No `UPGRADE_FLOOR` symbol in `src` at the pin. The branch sets `UPGRADE_FLOOR_VERSION = "3.2.7"` (`upgrade/runner.py:159` on the branch) |
| "The three superseded migrations are removed" (AD-5, relayed) | **Not on `main`** | `supersession.py` lists 13 superseded ids, all still registered [O]. The superseded-migrations branch removes two, not three |
| Runtime imports migrations for ordinary work (§6.1; SO-14) | **Unchanged in code; documentation moved** | `cli/commands/agent/config.py:28` still imports `AGENT_DIR_TO_KEY` and `CompleteLaneMigration` from `m_0_9_1_complete_lane_migration` [O]. The constant's home is already `agent_utils/directories.py:26,45`; the migration re-exports it (`m_0_9_1…:20-22,65`), and `82e38ee4` repointed `AGENTS.md` at that home. SO-14 was "dropped" by Phase II and is then done inside the floor branch, as AD-5's note predicted |
| Merge-probe guarantee gap #8083 (AD-6) | **Unchanged on `main`: the confirmed fail-open path is still present at the pin** | `lanes/lane_tip.py:207` runs `git merge-tree --write-tree` by bare `subprocess.run` with no environment; `git/destructive_guard.py:1096` likewise. Neither file imports `pinned_merge_env`; only `auto_rebase.py`, `incorporate.py`, `merge_attribute_guard.py` and `git_probes.py` do [X]. The fix is the five-commit rc9 absorption-probe branch |
| Shim-registry apparatus guards an empty registry (§7 item 10; SO-8) | **Unchanged on `main`; retirement in flight** | `cli/commands/doctor.py:680` still defines `shim-registry`; `compat/doctor.py` and `compat/registry.py` are present [O] |
| VCS abstraction with one backend (§3.4, "Storage mechanism") | **Changed** | `a5af39b6` removed `GitVCS`, `VCSProtocol`, `get_vcs` and backend detection; kept `is_git_available`, `VCSBackend`, `OperationInfo`. See [the neutral group](#neutral) for what this means |
| Stale architecture docs (A-D9; SO-16) | **Unchanged on `main`; fix in flight** | `docs/architecture/` has no diff |
| Mirrored CI-structure gates (AD-10) | **Cannot tell precisely** | Phase I removed several mirrored gates. The "five edits to add a lane" claim was not re-derived |
| Completion-manifest freshness run twice (SO-18) | **Changed (done)** | `1a70563f` |

**Summary [I].** Of roughly twenty architecturally relevant Switchyard
findings, **two changed on `main`** (the VCS abstraction was removed; SO-18),
**about seven have an unmerged branch**, and **the rest are untouched with no
branch seen**. The untouched set includes every item the Architect was asked
to decide: AD-1 (landed), AD-2 (topology set), AD-3 (placement) and AD-4
(layering). Switchyard remains an accurate description of the placement,
topology and resolution structure at the current pin. Its relayed statements
about decisions ("superseded migrations are removed", the floor) describe
intent and branches, not `main`.

## What remediation is observably doing

Each item is a classification by this line [I] of observed changes [O].
"Main" and "branch" say where the change is.

### Restores useful original architectural intentions

- **Topology transparency for the runner** (ADR 2026-07-23-1; "the runtime
  chooses the workspace"). Branch, stale texts: prompts stop naming a branch
  and "name the command that reads status and say where changes are
  committed". Small, and it leaves the skills (SO-9) alone.
- **One actor-role authority.** Branch, one-actor rule: "the one place that
  decides what a recorded actor stands for"; `review_roles` "has no predicate
  of its own". This restores the single-authority intent for one question.
- **One resolver for one question.** Branch, resolver reuse (SO-6).
- **Explicit provisioning.** Main, `6fc0351c`: a first install of agent assets
  is an explicit act; startup only refreshes. [I] This separates *creating an
  environment's configuration* from *keeping an installed thing current*. It
  is the same distinction the independent-lifetimes finding draws for
  migrations, and it was reached from a user-facing defect (every command
  wrote into every agent's global root), not from the finding.

### Preserves important supported guarantees

- Phase II's stated discipline: "No shipped migration, order-manifest entry,
  ledger record or selection decision changes" (`82e38ee4`); tests of
  surviving behaviour are "re-pointed at the live entry point" (`a5af39b6`).
- Phase I keeps the behavioural half when it retires a twin:
  `test_retirement_scrub.py` "keeps the live-path and dotted-form checks";
  the planted fixture "gains `event_journal`, the one retired surface no
  planted example named" (`51011fa6`).
- The floor branch refuses *before anything is written* and names the remedy;
  `migrate ledger` reports removed migrations' records as "retired history"
  (`f88aed0a`, on the branch). The guarantee "an upgrade never silently
  mis-migrates" is kept while the capability "upgrade from any version" is
  withdrawn.
- The #8083 fix treats "any refusal as no proof", and "without [an env
  provider] a reflog-only commit has no replay proof and is kept"
  (`8a6518aa`, on the branch).

### Removes mechanisms that produce recurring liabilities

- **A ledger that charged unrelated changes.** `cf8f3efc`: the pinning
  inventory "kept charging line-number re-derivations on unrelated changes
  (#7947) and a ~2 minute scheduled strict re-derivation". This is the removal
  of a *flow*, with the cost named.
- **Ledgers policing ledgers.** `feed9aa1`: "Ten gate files, five helper
  modules and five ledgers still policed the scanner, the ledgers and each
  other." One behavioural gate replaces them.
- **Caps beside the baselines they cap.** `107d97d4`: "each cap sat beside the
  baseline it capped, with free slots."
- Branch: the shim-registry apparatus (SO-8), by operator decision.

[I] These are the clearest cases where remediation removed a generator and not
only its output. All are in the test and CI estate. **No comparable removal of
a generator exists in `src` between the pins.**

### Improves capability boundaries or independent utility

- Branch, `8a6518aa`: `destructive_guard` "takes the merge-env provider by
  injection (it stays git-plumbing pure)". A boundary was defended while a
  guard was added.
- Floor branch: `agent config` "reads agent directories from
  `agent_utils.directories` instead of a migration module". One
  shared-implementation dependency leaves the migration package.
- Main, `a5af39b6`: `ops log` "built the object and discarded it; it now
  checks `is_git_available()`."

[I] Thin. Nothing between the pins makes any subsystem usable on its own that
was not before.

### Reduces incidental coupling

- Removal of caller-less modules and of a re-export shim
  (`retrospective/config.py`); the dead-symbol allowlist went 231 → 226 and
  83 → 75 (`tests/architectural/_baselines.yaml`, diff) [O].
- `1a70563f`: a gate stops setting an environment variable "which nothing in
  src reads since the sync transport was retired".

[I] This is coupling to *dead* things. Coupling between live things is
unchanged: `mission_runtime` → `specify_cli` (93 imports), topology checks at
call sites, doctors → migration modules.

### Fixes defects without changing architectural semantics

- The largest category on `main` by commit count: #7887 G4 recovery ("prints
  a recovery that runs as printed"), #7881 accept fix-order (five commits),
  #8011 canceled-lane tip (two commits).
- [H] This is the class Operation Legacy named as the surviving treadmill:
  "fix X adds a refusal or teardown step, and the refusal's recovery is wrong
  or untested" (Legacy L2 line 557, as quoted in item 6 of the
  [Legacy correlation](../crime-scene/legacy/legacy-correlation.md)). [I] The
  rc9 work is paying that class down item by item.

### Reveals architectural questions nobody has answered

- **SO-13 → #8083.** A check made *in order to delete* a refusal found that
  three destructive proofs trusted an unpinned merge. [I] The simplification
  effort's most consequential output so far is a defect in a guard, not a
  deletion. It shows that the question "which evidence is a destructive
  operation allowed to trust?" has an answer per probe, not one answer.
- **The floor's "unversioned project" case.** `f88aed0a` (branch) had to
  invent a rule: a project with no readable version passes only if "its
  migration ledger reads cleanly and some record was written by 3.2.7 or
  later". [I] The question "what is the authoritative evidence of a project's
  upgrade state?" was not answered by the version stamp. It is now answered by
  the ledger: a decision about evidence, made inside a pruning change.
- **#7902**, settled by ruling inside the one-actor-rule branch: which event
  establishes an implementer of record.
- **The twelve kept below-floor migrations**
  ([below](#is-the-finding-borne-out-by-what-pruning-had-to-do)): each needed
  an individual reason. The floor could not be applied as a rule.
- Still unanswered and untouched: AD-1 (what "landed" means), AD-2 (whether
  intermediate incorporation is a role), AD-3 and AD-4.

## What remediation declined, and what that shows

Phase II dispositions [H]: relayed in Switchyard §8, and consistent with the
absence of branches for these items.

| Declined | Reason given | Kind of limit [I] |
|---|---|---|
| SO-1 status doors | 21 call sites; "a Mission of its own" | Scale: completing a ratified ADR exceeds a bounded runner |
| SO-2 `kitty-specs` constant | 57 literals in files many open PRs touch | Collision with concurrent work |
| SO-7 template resolver | Bodies differ in 53 lines; unifying "changes resolution semantics" | The duplicates have diverged; convergence is a decision, not a refactor |
| SO-12 origin-check surface | Adds a flag; an ADR records the absence as deliberate | A recorded decision protects the current shape |
| SO-14 agent-directory mapping | Would orphan a re-export in a shipped migration | A frozen-artefact rule (DIRECTIVE_044) blocks it, until the floor deletes the artefact |
| SO-19 planning-lane authority | Would turn a pure naming function into one that reads `meta.json` and can refuse | Declining *preserved* a purity boundary at the price of two authorities |
| SO-8, SO-13 | Needed an operator decision; found a defect | Escalated, then acted on |

[I] **Limits of bounded simplification, as observed.** It reliably removes
(i) things with no consumer and (ii) literal duplication inside one module.
It does not reach a duplicate pair once the two members have acquired
different semantics, different callers at scale, or a recorded decision each.
Those are precisely the pairs Switchyard judged "not justified": status
doors, landed signals, template resolvers. Every such item came back as
"needs a Mission" or "needs a decision".

Two of the declines are *correct by the intended architecture*: SO-19 kept
resolution from acquiring authority, and SO-12 respected an ADR. So "declined"
is not uniformly evidence of entrenchment.

## Stock versus flow

**Stock** (accumulated liabilities) is what Decalcification removes: dead
modules, spent ledgers, superseded migrations, stale texts. About 22k lines
left `main` in a day. About 50k more are queued on branches, 40k of it the
floor.

**Flows** are the mechanisms that keep producing liabilities. What the pin
shows:

| Flow | Still running? | Evidence |
|---|---|---|
| **Adversarial-completeness loop** (fix → probe → residual → fix) | **Yes** | On `main` between the pins, `da0e7420` (#8011) adds a new hold: a fully canceled lane that a live lane depends on keeps its tip ref. The same commit records its own residual: "Nothing clears that kept ref later if the dependent lane is itself canceled afterwards or the Mission never lands. This is fail-safe" (`lanes/claim_base.py`, added docstring) [O]. This is the next link of the #7931 → #8010/#8011 chain that Independent Lives studied. `b7b31ece` then corrects the *wording* of that restore ("exact only when the recorder is active"). Strict-xfail markers went 199 → 197 over the day [X]: no growth, no real decline |
| **Second mechanism without retiring the first** | **Yes, and institutionalised in one place** | `upgrade/supersession.py`: 13 superseded migrations, each kept as a `SupersededMigration` substitute beside its successor, because "a shipped migration module is never edited (DIRECTIVE_044)" [O]. The newest pair is inside rc9 itself (`4.0.0rc9_report_newly_visible_agent_files` → `…report_exposed_agent_files`). The floor branch removes most of the stock, and one of its `wip` commits *restores a tombstone* ("keep the 0.9.1 superseded no-op whose successor was removed", `33f22f6c`). The rule that generates pairs is unchanged |
| **Amendment accumulation on a decision record** | **Yes** | `docs/adr/4.x/2026-10-17-1-explicit-migration-ledger.md`: 893 lines, about ten dated amendments between 18 and 30 October 2026 [O]. Same shape as the thirteen-amendment landing-gate ADR in the architectural-coherence research [H] |
| **Shrink-only ledgers as the control** | **Yes, as the only control on layering** | AD-4 is undecided, so option (b) holds de facto. Between the pins the baselines file lost one section and two caps were lowered to live counts; the justification strings for those two caps are single lines of several thousand characters of history [O]. `AGENTS.md:323` still prescribes the shrink-only form |
| **Gate proliferation and census gates** | **Reversed for one day; generator unchanged** | `tests/architectural` test files: 311 at the window start (7 December 2026), 311 at Switchyard's pin, **284** at the current pin [X]. Crime Scene measured 13 → 311 over seven months [H]. This is the first net decline this line can see. It was produced by a commissioned runner, not by a changed rule. The pattern "a removal adds an absence gate" recurs in the shim-registry retirement branch (scanner kept, "now fails on any `__deprecated__ = True` module"), and one rc9 branch adds an allowlist row to an architectural gate (`cc3c4cfb`) |
| **Refusal-code growth** | **Flat over the window** | Same-name upper-case string constants in `src`: 288 → 289 → 289 [X, a crude proxy]. The floor branch adds one (`UPGRADE_FLOOR_REFUSED`) |
| **Version labels that misstate what they govern** | **Yes** | Ties in `order_manifest.txt`: `0_9_4_roo_deprecation` "shares target_version 3.2.0rc44"; `3_3_0_session_presence_*` "shares target_version 3.2.0rc39"; `3.2.8_provision_kitty_env` "shares target_version 3.2.6rc2" [O]. A migration's id, its `target_version` and the release that first shipped it are three different facts |

**Has any flow slowed?** [I] On the evidence of one day: the gate count fell,
and Phase I removed three self-charging ledgers. That is a real reduction in
*recurring cost*. For the product-code flows there is no evidence of slowing
and some of continuation.

[H] The longer-window readings are Legacy's ("converging on data-loss
severity, treadmill-like on operability and complexity") and Switchyard's
("since mid-November the trend has turned toward the preferred remedies").
Neither is contradicted here; neither is confirmed by this window. **A one-day
window cannot distinguish a slowed flow from a quiet day.**

## The "grouped by execution mechanism" finding, verified for migrations

### The mechanism [O]

One package, `src/specify_cli/upgrade/migrations/`, holds one abstract base
(`base.py:186`), one registry decorator, one order manifest
(`order_manifest.txt`, 144 ids; "the single execution-order authority",
`README.md`), one ledger in two partitions, one selection rule ("ledger-diff.
The version window no longer selects anything", `README.md`) and one runner.
Membership is by *how the thing is executed*: `detect()`, `can_apply()` and
`apply()` under the upgrade scope.

### What is grouped, and what really sets each lifetime

[O] for the examples; [I] for the classification.

| # | Responsibility | Examples at the pin | Lifetime is set by | How the mechanism shows the strain |
|---|---|---|---|---|
| 1 | **Historical data transformation** | `0.9.0_frontmatter_only_lanes`, `2.0.0_historical_status_migration`, `3.1.1_normalize_status_json`, `migrate_lifecycle_envelope` | Supported upgrade paths (the floor) | The only class a floor cleanly retires |
| 2 | **Environment provisioning, per clone** | 11 modules set `clone_local_effect = True`: `0.13.1_exclude_worktrees`, the merge-driver installers (`_merge_driver_seeding.py` and its subclasses), `4.0.0rc5_install_lane_tip_recorder`, `4.0.0rc7_exclude_spec_kitty`, `4.0.0rc9_exclude_project_local_codex_home` | Every fresh clone of every supported project, for as long as the feature exists | A second ledger partition exists only for this class; `clone_local_effect` "survives only as the ledger's routing key" (`base.py:356-362`). The tracked ledger "records one clone's local state yet propagates to every clone" (`base.py:253-256`, #6233) |
| 3 | **Operational repair, shared with `doctor`** | `3.2.7_heal_provenance_paths`, `4.0.0rc5_heal_template_set_provenance`, `4.0.0rc5_heal_run_index_paths`, `4.0.0rc8_lane_checkout_status_exclusion` | Whether the condition can still occur | Doctor modules import from migration modules: `cli/commands/_provenance_doctor.py:37-38`, `_run_index_doctor.py:24`, `_sparse_checkout_doctor.py:135` |
| 4 | **Shared implementation and constants** | `m_0_9_1_complete_lane_migration` (`agent/config.py:28`), `m_3_2_8_provision_kitty_env.GOVERNED_*_VARS` (`_env_file_doctor.py:39`), `m_4_0_0rc8_narrow_agent_gitignore._newly_visible` (`agent/config.py:244`) | Active consumers | Ordinary commands depend on files whose bytes are frozen as a `content_hash` |
| 5 | **Historical execution evidence and identity** | `SupersededMigration` substitutes (identity and hash preserved, `supersession.py`); `unify_charter_activation_promote_answers` (its successor reads its ledger record); the ledger-adoption backfill (`m_4_0_0rc8_backfill_migration_ledger.py:135-160`) | Evidence retention and interpretation | A module must stay in the tree so that a *record about it* keeps its meaning |
| 6 | **Distribution and refresh of shipped assets** [I: added by this line] | `2.0.11_install_skills`, the `2.1.2_fix_*_skill` family, `3.0.3_globalize_skill_pack`, the slash-command and template updaters (0.10.x to 0.13.x) | The currently shipped asset set; each is obsolete once a later one runs | The same job is now also done outside migrations by startup refresh and `agent config sync` (`6fc0351c`). Two mechanisms for "make installed assets current" |
| 7 | **One-time operator notification** [I: added by this line] | `4.0.0rc9_report_exposed_agent_files`; its predecessor "settled only when it found a file to list" (`supersession.py` comment, #7878) | Whether the operator has been told | A report was modelled as a state change and needed a successor within one release candidate |
| 8 | **The mechanism's own bootstrap** [I] | `4.0.0rc8_backfill_migration_ledger` (`ledger_adoption`), `charter_pack_cutover` (`runs_first`) | One-time adoption | Special class variables and a "lead block" in the manifest exist for these alone |

Rows 1 to 5 are the operator's table in Switchyard AD-5, confirmed with
paths. Rows 6 to 8 are this line's additions; they fit the same statement.

### Is the finding borne out by what pruning had to do?

Yes [O, on the branch], in the branch's own commit message (`1c65b8be`). Of
114 below-floor migrations, 102 are deleted and **twelve stay**: "six
clone-local ones that re-apply on fresh clones of supported projects, two
imported by kept migrations, two named as doctor fixes,
`unify_charter_activation_promote_answers` (its successor reads its ledger
record) and `migrate_lifecycle_envelope` (not shipped in 3.2.7)". Those five
reasons are rows 2, 4, 3, 5 and a mislabelled row 1. Six `wip(tests)` commits
then follow, and one restores a superseded no-op.

**What pruning does not do [O, on the branch].** It does not regroup. The
twelve stay in the migration package under the same base class. Doctors still
import from migration modules (`_env_file_doctor.py:39`,
`_provenance_doctor.py:37-38` on the branch). No attribute, directory or type
records *why* a kept migration is kept; the reasons live in a commit message.
`base.py` is not changed by the branch.

[I] The floor removes the stock that the grouping made expensive and leaves
the grouping in place. The next floor will need the same case-by-case reading.

### Consequences, stated precisely

[I] unless marked.

1. A version label cannot decide expiry (the operator's statement). [O] It
   also cannot decide *order* (the manifest does) or *selection* (the ledger
   does). `target_version` survives as "an upper bound for a run and a
   monotonicity cross-check" (`README.md`).
2. Ordinary runtime loads every migration for metadata:
   `compat/planner.py:93-95`, `cli/commands/upgrade.py:2287-2291`,
   `migrate_cmd.py:1907-1923` [O].
3. The "never edit a shipped migration" rule is right for rows 1 and 5
   (evidence). It is also applied to rows 3 and 4 (live code), which is what
   generated the supersession table and the SO-14 dead end.
4. [H] Cost before the floor: 47 commits touched pre-3.2 migrations since
   1 May 2026 (Switchyard §6.2); tests were the larger cost. [O] The branch's
   40k deleted lines are mostly tests.

### Did earlier research already document comparable grouping?

| Source | What it documented | Consequence it reported | Standing |
|---|---|---|---|
| [Independent Lives synthesis](../independent-lives/00-synthesis.md), "five candidate sites" | One **lane branch** stands for "a group of work, a dependency node, an environment, a carrier of contribution and evidence". One **workspace context record** per lane holds five facts. The **review lock** lives in the lane checkout. The **landed-coordination reference** is evidence and also keeps commits reachable. The **coordination branch** is both the status store and a thing `consolidate` deletes | The #7931 family: a removal justified by "no commit is lost" removed something a later operation needed to read. "Core's maintainers already moved one fact out of [the context record] because the record's life was wrong for that fact" | [H] Interpretation in every case, by the dossier's own label. The hypothesis "explains three, partly explains three, does not explain seven" of sixteen rows; six pairs of lifetimes are read as **kept apart** |
| Operation Legacy (second-hand) | "Legitimate responsibilities whose implementation appears entangled across lifecycle state, lane topology, acceptance cleanup, Git references and consolidation bookkeeping"; "11 retire-while-required cases … 5 confirmed on both sides, 6 inferred" (L2 line 32) | Retirement, recovery and ownership "do not reliably converge" | [H] Reports not held in Wayfinder; read by three subagent readers; not checked against Core |
| [Architectural-coherence synthesis](../architectural-coherence/00-synthesis.md) (stream A, relayed) | The recovery investigation "attributes most compensation to a few upstream design choices, chiefly that status and planning artefacts are tracked files on branches that also carry code" | Compensation machinery | [H] Tagged [REPORTED]; "counts are pointers, not measurements" |
| [Switchyard](../operation-switchyard.md) §2.5 | "The approval stamp is the lane head, so per-WP evidence is bounded by lane-wide history" | A strict-xfail residual | [H] |
| [Crime Scene](../crime-scene/00-synthesis.md) | Not this pattern. Its nearest finding is duplication "held equal by tests" and ledgers that inspect tests, CI or docs (109 of 310 gate files) | Recurring re-derivation cost | [H] |

[I] So the *shape* (one carrier, several responsibilities, lifetimes governed
independently) was reported for git objects (branch, ref, checkout) before it
was reported for migrations. The migration case is the first where the shape
is **demonstrated by a forced enumeration** (twelve exceptions with five
reasons) and not only by reading. These sources are not independent of one
another; see [evidence limits](#evidence-limits).

## The convergence test, in both directions

"Convergence" here means only this: does a remediation change move toward
stating a purpose or guarantee separately from the mechanism that currently
realises it? This line does not assume that is the right direction for every
case.

### Moves toward separating purpose or guarantee from mechanism

| Change | Where | Why it counts |
|---|---|---|
| Gates judged by subject, twin and behaviour; wording-only checks retired | Main, Phase I | A gate must protect something that still exists and must test behaviour. This is "purpose before proxy" applied to the assurance estate |
| First install explicit; startup refresh only | Main, `6fc0351c` | Provisioning and refresh separated by lifetime |
| Ledger, not version, as the authority for upgrade state; unversioned project judged by ledger evidence | README on main; rule on the floor branch | Evidence of execution separated from the version label |
| Kept below-floor migrations enumerated by reason | Floor branch (commit message only) | The reasons are purpose-and-lifetime reasons. Weak: not recorded in code |
| Agent-directory mapping read from its real home | Floor branch | Shared implementation leaves the migration mechanism |
| One actor classifier; named lane predicates | Phase II branches | A question gets one named answer, independent of call site |
| Prompts name a command, not a branch | Stale-texts branch | The runner is told *what to do*, not *where storage lives* |
| Merge-environment provider injected into the guard | Branch, `8a6518aa` | Proof obligation separated from plumbing |

### Neutral

- Dead-code and residue removal, the bulk of `main`. It lowers reading cost
  and frees ledger rows. It neither separates nor fuses anything live.
- Recovery-text repairs (#7887, #7881, containment sequences). They make
  existing refusals honest.
- **Removal of the VCS abstraction**: neutral, with a caveat. Switchyard
  recorded "storage as a swappable dimension" as *new* intent, not lost
  intent, and noted that `VCSBackend` had one member. The removed protocol had
  no consumer (`ops log` "built the object and discarded it"). [I] A successor
  that wants storage independence loses nothing usable. It gains a data point:
  an abstraction introduced ahead of any second backend went unused and was
  carried for months.

### Entrenches or further invests in the current arrangement

These are investments in an arrangement that a purpose-and-lifetime
architecture would likely dissolve. The last column is [I].

| Investment | Where | Wasted under a different arrangement? |
|---|---|---|
| **Twelve mixed-purpose migrations kept inside the migration mechanism**, plus a restored tombstone | Floor branch | The *placement* is the thing that would dissolve. The enumeration of reasons carries forward entirely; it is the first worked classification |
| **`UPGRADE_FLOOR_REFUSED` and the ledger-plausibility rule** | Floor branch | Carries forward. It is a guarantee ("refuse below the floor, before writing, with a remedy") expressed against one evidence source. A different ledger design would re-express it, not discard it |
| **The #8083 fix extends the merge-attribute guard and pinned environment to three more probes**; "the read-cache budget grows by the guard's two live reads" | rc9 absorption-probe branch | The code is specific to git merge drivers. The two red-first reproductions (`tests/integration/test_absorption_cleanup_paths_8083.py`, `tests/lanes/test_destroyed_lane_merge_driver_absorption.py`) are **portable guarantee tests**: "a destructive operation's absorption proof must not be satisfiable by configuration". The budget increase is the visible price of guard-on-guard |
| **The #8011 hold keyed on lane dependency**, with a new named residual | Main, `da0e7420` | The hold is a case of "continued need" answered for one more caller. Independent Lives asked whether continued need is a domain concern or an artefact of git-hosted evidence; this change answers it once more *in the artefact*. The test and the stated residual carry forward as knowledge. The placement inside a lane-tip-clearing helper would not |
| **Shrink-only ledgers re-set to live counts** | Main | Maintenance of the existing control. Carries forward only as an inventory |
| **Shim retirement keeps an absence gate** | Branch | Small. The rule "a moved package migrates its callers in one change" is the durable part |
| **`SINGLE_BRANCH_*` twins, four topologies and three status doors left as they are** | Main (inaction) | Inaction is not investment. But every rc9 fix written against the current role table adds tests that encode it; for example, the stale-texts branch updates `test_single_branch_bookkeeping_only.py` |
| **An allowlist row for a hand landing on a protected target** | rc9 branch, `cc3c4cfb` | A topology-specific exception recorded in a gate. Likely dissolves if `lanes`-on-protected-target (AD-2) is decided |

### Reading

```mermaid
flowchart LR
    R["Remediation between the pins<br/>(main and unmerged branches)"]
    A["Assurance estate<br/>(tests, gates, ledgers)"]
    M["Edges of the migration mechanism<br/>(ledger as evidence, explicit install,<br/>shared constants moved out)"]
    C["Placement, topology and<br/>resolution core"]
    P["Purpose or guarantee stated<br/>apart from its mechanism"]
    S["Current arrangement kept;<br/>correct fixes added in its shape"]
    R --> A
    R --> M
    R --> C
    A -->|"converges"| P
    M -->|"converges at the edges"| P
    C -->|"no structural change"| S
    S -.->|"durable product: reproductions<br/>and named guarantees"| P
```

[I] Convergence is real in the *assurance estate* (Phase I) and at the *edges
of the migration mechanism*. It is absent from the *placement, topology and
resolution core*, where remediation is adding correct, guarantee-preserving
fixes shaped by the current arrangement.

The entrenching investments are mostly **not wasted**. Their durable product
is reproductions and named guarantees. Those are what a successor needs, and
what the earlier research said was missing: "most of the guarantees that broke
had never been written down before the incident"
([Independent Lives write-up](../independent-lives/write-up.md)). What would
be wasted is the *placement* of those guarantees inside topology-specific
helpers, and the tests that pin refusal text and topology-specific codes.

**The strongest evidence against convergence.**

1. No file carrying the role, topology or resolution structure changed, and
   every item that would change it was declined or escalated.
2. The floor is the one place where the independent-lifetimes finding was
   stated, and it is being implemented without regrouping anything.
3. The convergent vocabulary ("preserve the guarantee, not the
   implementation"; "purpose and lifetime") comes from the same authority
   that commissions both sides. Agreement in words is not independent
   evidence of agreement in direction.

**The strongest evidence for it.**

1. Phase I's retirement criteria are purpose criteria, and were applied at
   scale in a day.
2. DL6 and the floor's ledger rule arrived at lifetime and evidence
   separations from concrete defects, without reference to Wayfinder.
3. Two declines (SO-19, and the guard's injected provider) defended the
   resolution/authority and purity boundaries that Switchyard's AD-4 option
   (a) describes.

## Counterexamples to broad deterioration

[H] unless marked.

- **Kernel** is a "conformant dependency floor; holds no placement knowledge"
  (Switchyard §3.1). [O] It changed by 6 lines between the pins.
- **The pure transition pipeline**
  (`status/transition_pipeline.prepare_transition`, injected lane-head
  reader) and **`resolve_status_read`**, which "only fails closed", are named
  as conformant counter-examples (Switchyard §3.3). [O] Both are untouched.
- **Happy-path topology transparency is "largely achieved"**, observed by
  executing both default paths end to end (Switchyard §2.6).
- **Persist, incorporate and publish are separate in code** (Switchyard
  §2.7). **One rollback authority** exists for `consolidate`.
- **Eight refusals are named "do not simplify"** because they protect
  integrity on supported paths (Switchyard §5). Of 34 sampled special cases,
  20 were genuine defects, 10 legitimate variation, and **none clearly
  disproportionate**.
- **The migration ledger already floors execution**: a project at 3.2.x never
  *executes* a pre-3.2 migration. Code kept alive only by migrations is about
  2.0k lines; the removable part was 8–15k, not the 20–30k first supposed
  (Switchyard §6).
- **Six pairs of lifetimes are read as already kept apart** in Core:
  contribution/environment, evidence/environment, approval/integration,
  terminality/acceptability, claiming/workspace creation, retention/removal
  (Independent Lives, WP6; by reading, not run; one supporting ADR is
  Superseded with its core decision "in force").
- **Gates that caught real defects**: an archive-freeze gate caught a landing
  that rewrote four other Missions' records (#7887)
  ([Crime Scene synthesis](../crime-scene/00-synthesis.md), "legitimate
  assurance (counterexample)").
- **The git-spawn ceiling "was never raised; each breach met real
  optimisation"** (Crime Scene core review, R3).
- **Legacy's own bar**: "an effort that closed its integrity items on
  observed state"; verdict "converging on data-loss severity".
- **Whole-mechanism removals happen under explicit direction**
  (architectural-coherence stream C, F2): hosted surfaces, five shim
  namespaces, the sync transport, the reselection machinery, revert helpers
  replaced by one rollback authority, the bundled dashboard. [O]
  Decalcification continues this pattern; it is not a new behaviour.
- **A counter-review defended existing mechanisms**: of 36 proposed removals,
  7 would bring back a recorded failure and 15 keep their reason by other
  means (stream C, F3).
- **The one pre-registered test of erosion was inconclusive, "close to
  contradicted"** (H01); H07 was contradicted (stream C, F1).
- [O, this line] **#8083 is itself a counterexample to "old safeguards are
  debt"**: the attempt to delete a refusal exposed that three neighbouring
  proofs lacked it.

## Corrections that reduced earlier findings

**Crime Scene, core stream.** Private-name coupling shares roughly halved by
subsystem once two categories were separated (R1). "Margin of 3" was a
forecast; head was red (R2). The ceiling reading moved from proxy gaming to
"compensatory pressure on a deliberate proxy" (R3). "Vestigial" for the
pinning inventory softened to "transitional, possibly vestigial" (R5). [O]
Phase I has now retired that inventory, which supports the original instinct
but came after a row-by-row check. The causal reading of the fall in gate
additions was withdrawn: it coincides with the release-candidate freeze (R6).
"Evasion" became "a documented false-positive workaround" (R9). In round 2,
three complete loops in consolidation became one clean loop; H6 went back
from E5 to E4, "this favours the reading that fix work exposes old gaps"
(R2-2).

**Crime Scene, charter stream.** Both U0 items were withdrawn (gate bypass to
E4/U2; the fail-open gate to U3/U4, "found by the project, fixed in two
days"). Motive wording ("gamed", "ritual") was removed.

**Crime Scene synthesis review.** 41 findings, all acted on. Among them: an
unsourced "already ruled" claim, a forecast presented as a state, and
pre-review readings that had survived into the draft.

**Independent Lives.** Three statements in the draft were wrong or
unconfirmed: "only one check asks about need" (Core has several holds; the
true claim is narrower), "implementation defects are the larger share" (no
share is claimed), and "Core fails closed in every case but two" (three
incidents did not refuse: #7300, #7887, #7940). "Independently" was struck
from two reports that had read each other. The reflog claim for "D2" was not
supported by the kept probe outputs.

**Legacy read against Crime Scene.** It *raised* some findings: the abort
defect observed at three baselines through the real CLI; a wider mechanism; a
release blocker. It *lowered* others: "28 fix → defect chains" is 28 rows
over 15 fixes, 13 "caused", 6 "exposed", one fix with 7 rows; the treadmill
"does not hold for data loss"; L2 corrects L1, "D3 was not a product
regression".

**Pattern across the corrections [I].** Counts shrank, motive language was
removed, causal readings were downgraded to correlation, and "universal"
claims became "one family". What survived every review: private-name coupling
of tests, duplicated facts held equal by tests, recovery instructions that do
not work, and unstated guarantees.

## Evidence limits

### Inaccessible or second-hand

- **Operation Legacy reports** are not held in Wayfinder. Everything cited
  from them in the sections above is quotation relayed through
  [the Legacy pages under Crime Scene](../crime-scene/legacy/README.md), read
  there by three subagent readers who "ran nothing". The aggregating session
  did not read the seven reports end to end.
- **Operation Excavation**: no report located; "nothing on record".
- **The "relayed release-assurance findings"** in Independent Lives: "nothing
  in the relayed findings can be checked".
- **Switchyard's strand reports and the Phase I and II runner evidence** were
  working files not reachable outside the session that wrote them. The Phase
  II dispositions and all operator rulings in AD-5 and AD-6 are relayed by a
  dispatcher. This line corroborated them only by the presence or absence of
  branches and by commit messages.
- **GitHub issues and pull requests for Core** were not queried by this line.
  Issue numbers are taken from commit messages and code comments.
- **First Light's 6 December records** are not held.

### Where corroboration is not independent

- The independent-lifetimes idea has **one lineage**: an adviser's hypothesis
  in Legacy → the commission of Independent Lives → "hypothesis guide" for
  Crime Scene round 2 → an operator-recorded finding in Switchyard → this
  commission. Its reappearance in each is transmission. The only step that
  adds independent evidence is the floor branch's forced enumeration, and that
  branch was written by a runner briefed under the same ruling.
- Switchyard "drew on this session's earlier Operation Legacy and First Light
  records"; its synthesis author also dispatched its strands.
- Independent Lives: "Researchers were not independent of each other.
  Agreement among them is weaker than it looks."
- Crime Scene's reviews "share a model, an environment and a coordinating
  session with the draft's author"; reviews called independent "are run by
  subagents of the working session".
- Architectural coherence: the coordinating agent whose transcript is the
  main evidence "commissioned this research and this synthesis".
- Every remediation commit read here is agent-authored under operator rulings
  quoted in the commit. Commit messages are the runner's own account of its
  work. Several were checked against diffs (file lists, sizes), but not
  against behaviour.
- This line shares its brief and sources with the other Hidden Treasure
  lines.

### What this line did not do

- It ran no Core test and executed no CLI path. All [X] items are `git` and
  `grep` measurements.
- It did not recount Switchyard's 40 resolvers, 228 refusal codes or 132
  raw-git files. Its call-site counts use looser greps and are not comparable
  to Switchyard's numbers.
- It read branch heads at one moment; six of the nine floor-branch commits
  are `wip`. Branch facts may not survive to `main`.
- The history window is 400 commits, reaching back only to 7 December 2026.
  No statement here about trend rests on more than four days, and the
  inter-pin comparison rests on one.
- It did not read the work-package reports of the earlier dossiers, only
  syntheses, corrections and the write-up; nor the Rosetta dossier.
- It did not look for the mechanism-grouping pattern elsewhere in Core;
  another line does.
- It did not evaluate the floor decision or any remediation authority.

### How the figures were obtained

All commands were read-only against a Core clone: no checkout, reset or ref
creation. Branch heads were fetched without a destination refspec.

- Reachability and commit count: a depth-400 fetch of `main`, then
  `git log --oneline 7b376ae019..b7b31eceeb` (33).
- Sizes: `git diff --shortstat` between the pins, whole and per area.
- "Unchanged": `git diff --quiet` per path. No diff for `src/mission_runtime`,
  `src/charter/offering/skills`, `core/constants.py`,
  `consolidation/wp_evidence.py`, `lanes/lane_tip.py`, all of `git/`,
  `missions/`, `status/reducer.py`, `status/review_roles.py`,
  `status/read_surface.py`, `core/context_validation.py`,
  `cli/commands/agent/workflow_executor.py`, `lanes/branch_naming.py`,
  `upgrade/migrations/order_manifest.txt` and `docs/architecture`.
- Manifest ids: non-comment lines of `order_manifest.txt`: 144 at the pin, 42
  at the floor-branch head (`81af4167d9`).
- Clone-local modules: files containing `clone_local_effect = True` (11).
- Call-site and literal counts: `grep` at the pin, as given in the currency
  table.
- Flow indicators at `5732ffdf` (7 December 2026), `7b376ae019` and
  `b7b31eceeb`: architectural test files 311 / 311 / 284; top-level keys in
  the baselines file 19 / 19 / 18; `strict=True` occurrences in tests 199 /
  199 / 197; same-name upper-case constants in `src` 288 / 289 / 289;
  migration modules 144 / 144 / 144; `src` Python files 1,499 / 1,500 /
  1,494; test Python files 4,882 / 4,893 / 4,851.
- Branches: 427 remote heads listed; 14 fetched at depth 60; then
  `git merge-base`, `git diff --shortstat`, `git log`, `git show` and
  `git grep` per head.

## Recommendations

[Rec] None of these is ratified or decided.

1. **Treat Switchyard as current for structure and as intent for decisions.**
   Its placement, topology, resolver and duplicate-mechanism findings hold at
   `b7b31eceeb` line for line. Its statements that something "is removed" or
   "is ruled" should be re-read as "is on a branch".
2. **Do not cite the migration floor as evidence that remediation regroups by
   purpose.** Cite it as evidence that the grouping is real (twelve
   exceptions, five reasons) and that pruning leaves it in place. If the
   classification matters, the cheapest durable step is for the reasons to be
   recorded somewhere other than a commit message. Whether that is wanted is
   the Architect's call, and the operator has said the finding is "not a work
   item".
3. **Harvest guarantee statements and red-first reproductions from rc9 and
   Phase II as the carry-forward asset**, separately from the code that
   currently hosts them: #8083 (an absorption proof not satisfiable by
   configuration), #8011 (a restore source named by a refusal must exist),
   #7887 G4 (a printed recovery runs as printed), the floor refusal (refuse
   before writing, with a remedy), #8006 (a system write is never the
   implementer).
4. **When judging convergence, weigh the assurance estate and the product
   core separately.** The first is converging on purpose before proxy. The
   second is unchanged and accumulating correct fixes in the current shape.
5. **Ask for a longer window before saying any flow has slowed.** Gate-file
   count, strict-xfail count, superseded-pair count and amendments per ADR are
   cheap to read at a few dated revisions.

## Facts relayed by the Legacy researcher

> [!NOTE]
> Everything in this section is **[R]: relayed, not re-verified**. It is the
> reply of the researcher who holds the Operation Legacy material, given to
> this investigation on 11 December 2026. GitHub states were read by that
> researcher at about 18:40 UTC that day, against Core at `7b376ae0`
> (Switchyard's pin, not the current pin). This line checked none of it
> against Core or GitHub, and the sections above do not depend on it. Items
> headed "that researcher's judgement" are judgements, not observations.

### Legacy L0 to L2 in summary [R]

| Report | Pin, date | Subject |
|---|---|---|
| L0 | `d7daaf3f`, 29 November | Release baseline and record integrity. #7300: a coordination commit deleted with exit 0. The shapes of #7881, #7887 and #7931. Nightlies red. A governance incident: #7921 and #7922 merged outside the agreed path |
| L1 | `5b8f2318`, 30 November | Integrity remediation and qualification. Verdicts on G1 (coordination work preserved), G2 (canceled-lane accept → consolidate) and G4 (other Missions isolated). A real-integration test set. Nightly and timing lanes |
| L2 | `538f41cf`, 1 December | Ownership and convergence. A retirement map, C1 to C11: competing owners retire shared resources while dependents remain. The destructive guard checks only content uniqueness. Bookkeeping refs are deleted unconditionally. The printed recoveries for D1 and D2 do not work. Convergence is mixed |

**Corrected later [R].** D3, "the #7932 regression", was a fixture issue.
"Routing deletes through the guard fixes D2" was wrong. "#7797 out of 4.0"
has no public ruling. The hypothesis-first wording was present in the shipped
prompt.

**Standing [R].** D2 fixed by #8031 and #8034. The D1 printed recovery,
#8054, is open. G4 recovery texts: #8050. #7881 strict accept: #8052.
#7931/#8011 lane tip kept: #8053. #8009: #8017. R-6, no silent home install:
#8045. Open: R-7 isolation (#8047), R-3 upgrade guard (#8041), R-4 release
(#8040).

**The reconciliation record [R].** It reconciles Legacy against the
operator's remediation direction of 9 December (DL1 to DL14). It does **not**
reconcile Legacy against Crime Scene, Independent Lives or Cartography; no
such cross-analysis exists from that source. That researcher holds no
Cartography or Excavation material.

### Status of the simplification opportunities since `7b376ae019` [R]

| Item | Status as relayed |
|---|---|
| SO-1, SO-2, SO-7, SO-12, SO-19 | Not implemented |
| SO-3 | #8067, open |
| SO-4 | In P2-4 |
| SO-5 | #8066, open |
| SO-6 | #8080, open |
| SO-8 | #8086, open |
| SO-9, SO-10, SO-16 | #8076, open |
| SO-11 | Waits on the R-2 contract |
| SO-13 | Became #8083 and #8084, open; R-1 reproduced a fail-open loss |
| SO-14 | Dropped |
| SO-15 | #8082, open |
| SO-17 | Became AD-10 |
| SO-18 | #8057, merged |

Other items [R]:

- #8048 is open (fail-closed only). #8051, #7990 and #7971 are open.
- Pruning at 3.2.7: no pruning pull request yet. #8088, two superseded
  migrations, is open.
- #8095 was filed with an **executed reproduction**:
  `m_3_2_9_migrate_lifecycle_envelope` is recorded as a success without
  running for 3.2.7 projects.
- Decalcification merged: Phase II #8055 (P2-1) and #8058 (P2-3); Phase I
  #8038, #8042, #8044, #8046 and #8057. #8049 is open.

One difference from the currency table above is worth noting without
resolving it: the relayed list places SO-9 with SO-10 and SO-16 under #8076,
while this line found that the fetched stale-texts branch covers SO-10 and
SO-16 "by its own message, not SO-9". This line did not read #8076.

### That researcher's judgement: stable or successful subsystems [R]

- The append-only status event log, with one reducer and one read door.
- The migration ledger as the authority for what has run (ADR 2026-10-17-1).
- Topology settled once (ADR 2026-11-06-3).
- The kernel layer.
- The pure transition pipeline.
- Lean, modular CI (nightly green at #127).
- A refusal culture with actionable remedies (#7632, #7730, #7262;
  upstream-first #7794 in events).

### That researcher's judgement: guarantees that must be preserved [R]

- Never report success while losing or stranding work (charter GA gate a).
- Only reviewed content lands (the approval-stamp bound,
  `LANE_MOVED_AFTER_APPROVAL`, `RESOLUTION_MERGE_UNREVIEWED`).
- Canceled content never ships.
- Rollback never overwrites a foreign commit (#8030).
- Compare-and-swap ref advance.
- The destructive guard, with lane-tip and keep refs and pinned absorption
  proofs (#8084).
- Isolation of other Missions.
- Origin-freshness evidence gates.
- Review independence.
- The event log as the status authority.
- The ledger as the execution authority.

### That researcher's judgement: tensions between remediation and Wayfinder [R]

- #8048 keeps the #3076 routing and the two landed signals, which AD-1 might
  dissolve. Deliberately deferred.
- R-7 (#8047) uses `owned_files` as the authorised scope. The operator has
  said this is a representation, not the definition of ownership. It risks
  entrenching.
- Per-topology mechanisms keep growing (`incorporate`, `--dependency-ref`,
  the `SINGLE_BRANCH_*` codes), against topology transparency (AD-2).
- Events 11.5.0 defines its edge graph as Core's lane machine at a pin (F-6),
  the reverse of ADR-0004.
- #7797 widened the orchestrator API to 1.35.0, against the
  experimental-envelope direction (R-2 pending).
- Pruning by `target_version` would have cemented #8095.

Read as convergent by that researcher: R-6 implements DL6; Core adapts to
upstream (DL7).

### Evidence limits stated by that researcher [R]

- Git history before 1 May 2026 was unavailable.
- The `spec-kitty-events` repository was inaccessible to that researcher.
- Organisation rulesets returned 403.
- No telemetry.
- Packs and built-in mission-step templates were not inspected.
- Nothing from Excavation.
- Many of that researcher's own items are themselves relayed.
