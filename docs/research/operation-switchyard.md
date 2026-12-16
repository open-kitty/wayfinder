---
title: Operation Switchyard
description: A pinned, read-only investigation of Core comparing original design intent with the implementation, and what could be simplified. Evidence, not guidance.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, switchyard, placement, topology, historical-calcification, historical-evidence]
related:
  - research
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: Section 4, "Switchyard findings", asks for this.
  - context/architect-direction-2026-12-11-historical-calcification
  - handbook/failure-patterns
  - plans/research-programme
  - architecture/domain/placement-and-lifetimes
---

# Operation Switchyard

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This page is derived from the Operation Switchyard synthesis, which was
> supplied with the Architect's
> [reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
> of 11 December 2026. Section 4 of the commission asks Wayfinder to
> incorporate it, to keep its kinds of statement apart, and "Do not ratify
> implementation recommendations." Nothing below is ratified. The
> simplification opportunities and the recommendations on Architect decisions
> are the investigation's, and they stay recommendations. Code in the Core
> repository is cited as **evidence**, never as intended architecture.
> "Draft" above means unapproved.
>
> **Standing, in the Architect's words (11 December 2026):** "Switchyard
> findings constitute historical investigation evidence, not automatically
> current implementation facts or approved remedies." The
> [acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md#status-and-use)
> says the same of the synthesis: use it "as historical investigation
> evidence, not current architecture or approved remedies". So a finding
> below says what the investigation found in Core at the pinned revision
> (`7b376ae019`) on 10 December 2026. It is not automatically a current
> implementation fact or an approved remedy.

> [!NOTE]
> **The source and how it is used.** The synthesis is dated 10 December
> 2026, with additions of 11 December. The version used here has SHA-256
> `ff397f71a65d8c8c0c6063723b2aa89f2b7e0f2f6a24b88531a075d770ab6450`. The
> synthesis itself is not held in this repository. This page restates it in
> its own words, keeps its evidence labels, and leaves out its index of
> working files, which were reachable only in the session that wrote it. Its
> figures were not re-checked when this page was written.
>
> **A third version.** On 11 December the synthesis was updated again
> (68,787 bytes, SHA-256
> `081d2036180c2070c92da1230d30ace5178ecb9bbf14b4d45be753a31dfdd554`). It
> adds only the full ruling on AD-5, with its inventory and caution, and an
> architectural finding on independent lifetimes in migrations. Both are
> carried below; the rest of this page was derived from the earlier version.
>
> **Two earlier versions.** The Architect later supplied the synthesis as first
> published: 63,757 bytes, SHA-256
> `23c3923217cac59f8a7bac207f671f3fb567c5e00a438d313a3c9636c1eea676`. This
> page was derived from the later version named above. The later version
> differs from the first-published one only by the operator decision block
> on AD-5, which it adds. Nothing in the first-published version is missing
> from this page.

## Labels

The synthesis marks each statement. This page keeps the marks.

| Label | Meaning |
|---|---|
| **[O]** | Observed in code, in execution or in GitHub data at the pinned revision. |
| **[R]** | Read in documents, or reported by another runner, and not re-verified by the investigation. |
| **[I]** | Interpretation. |
| unknown | No evidence. |

A ruling relayed to the investigation is marked as such below; one is marked
"[RAT]" in the synthesis, a label its legend does not define.

## In brief

- **Intended.** Most of the Architect's original intent for placement and
  layering is already in Core's accepted records [R]. Three ideas are not:
  base locations as a configurable dimension, storage as a swappable
  dimension beyond events, and Target, Contribution and Coordination as the
  invariant topology must preserve. These are **new direction, not lost
  intent** [I].
- **Implemented.** The placement seam works but is narrower and more porous
  than intended: about 40 entry points answer "where does X live", the
  router runs git and materialises worktrees, and resolution and authority
  are fused at several points [O]. Topology changes which physical place
  plays which role [O].
- **Why.** Mostly incremental remediation under an adversarial completeness
  standard, and amendments that added a second mechanism without retiring
  the first [I]. Unusual operator setups are a minor cause: 3 of 34 sampled
  special cases [I].
- **Still justified?** Most refusals are. The duplicate mechanisms are not,
  and already produce defects. Several modes and git branches are justified
  only by a support policy nobody has stated [I].
- **Removable.** Bounded, guarantee-preserving work exists; larger
  reductions need the Architect's decisions [I]. During one simplification
  check, a **data-loss defect** was found and confirmed [R]
  ([below](#the-confirmed-data-loss-defect)).

## What was asked, and the baseline

The investigation asked what the Architect originally intended for Core's
placement, topology and coordination; what is implemented; why material
divergences arose; whether they are still justified; and what can
responsibly be removed.

- **Reference for intent.** The Architect's design debrief "Operation
  Switchyard: Original Architectural Intent" (10 December 2026), checked
  against Core's original decision records and architecture notes. The
  debrief is treated as a reference, not as a description of the code. Its
  hypotheses were treated as leads. The debrief is not held in this
  repository.
- **Pinned revisions.** Core, `open-kitty/spec-kitty` at `7b376ae019`
  (2026-12-10). Wayfinder at `25b31b5`. Charter at `80f820fa`. Code
  references below are paths in Core at that revision, relative to `src/`
  unless they begin with `tests/` or `docs/`.
- **Nature.** Read-only. No code changed, no pull request opened, no runner
  started. Execution happened only in throwaway repositories.
- **Authority, as the synthesis states it.** Bounded simplification may
  proceed through Core's existing Decalcification runners (Phase I, tests and
  gates; Phase II, implementation). Material architectural and support
  decisions are the Architect's. The synthesis "authorises nothing", and
  there is no release freeze or publication.

## Method and limits

Five read-only strands at the pinned revision:

| Strand | Subject |
|---|---|
| A | Placement and layering |
| B | Topology, traced by executing the real CLI end to end in throwaway repositories |
| C | Duplicate mechanisms, verifying ten items raised by the Phase II runner and three further leads |
| D | Accommodation (hypothesis A) |
| E | Migration retention (hypothesis B) and measurement of merged pull requests |

It also drew on the evidence of the Decalcification Phase I and Phase II
runners, and on the earlier Operation Legacy and First Light records.

**Limits the synthesis states.**

- **Not verified by execution:** the `coord` topology with code work
  packages; a stray commit on the coordination branch; lead (d), widened
  ownership after approval; the effect of yanked PyPI versions.
- **Earlier history.** History before 2026-05-01 was not available. Origins
  before then come from issue references in code comments and from the issue
  API. **Historical causation for hypothesis A is not established.**
- **Approximate counts.** File counts in strands A and D come from text
  search; margins are given where known.
- **Not inspected.** The built-in mission-step prompt templates (sourced from
  `spec-kitty-open-packs`) were not checked for topology recipes.
- **Not counted.** Special-case code embedded in executor and reconciliation
  modules.
- **Unknown.** The user population on each historical release line.
- **The debrief's figures** (1,000 code lines against 5,000 coordination
  lines; 20 to 30 thousand migration lines) were tested against
  measurement, not adopted.

## Findings by theme

### Intended design and dated intent

The Architect's debrief, in brief [R]:

- **Three logical destination roles.** Target (where incorporated work
  belongs), Contribution (a participant's allocated destination) and
  Coordination (planning, scope, status, decisions, operational records).
  They are roles, not necessarily distinct branches, worktrees, repositories
  or stores. "Physical topology must not independently redefine operational
  semantics."
- **Topologies.** Single-branch, where all three roles coincide; parallel
  lanes, converging on a coordination or intermediate destination and then
  on the target. Whether coordination and intermediate incorporation are
  distinct roles is **open** in the debrief.
- **Resolve placement, then perform I/O.** The router resolves and locates;
  it is not a dispatcher. An I/O library performs storage operations at
  resolved locations. Domain services hold semantics. Skills explain
  conduct and never implement infrastructure. "Resolution does not confer
  authority."
- **Independent dimensions.** Execution topology, artefact placement and
  storage mechanism, with backend adaptation localised in I/O.
- **Traceability without review pollution.** Configurable base locations
  per artefact class. Relocation is user-managed: **the Architect has ruled
  against automated relocation machinery.**

**What Core's record already said** [R], from its decision records and
architecture notes, 24 June to November 2026:

| Date | Core record | Intent |
|---|---|---|
| 2026-06-24 | Decision record 2026-06-24-1 (Accepted) | Placement is a partition of artefact kinds, a "single swappable locus": one authority, not a parallel resolver. |
| 2026-07-23 | Decision record 2026-07-23-1 | Naming a topology is fine; branching on it at call sites is forbidden. |
| 2026-07-30 | Decision record 2026-07-30-1 | A single write resolver; fixes the "#3076 regression floor". |
| 2026-10-10 | Decision record 2026-10-10-1 | "The authority is the placement seam", with a scoped write capability as its dual. |
| 2026-10-14, 10-22 | Decision records 2026-10-14-1, 2026-10-22-1 | One canonical event writer behind a port; storage swappable for events only. |
| 2026-10-17 | `docs/architecture/artifact-placement-seam.md` | A five-layer seam; 23 bypassing callers counted on 2026-10-02. |
| 2026-10-18 | `docs/architecture/branch-target-routing.md` | Lane, coordination and target destinations; "you do not choose a landing branch manually". |
| 2026-11-06 | Decision record 2026-11-06-2 (Accepted 11-24) | `resolve_status_read` is the only way a status read finds its source. |
| 2026-11-06 | Decision record 2026-11-06-3 (Accepted, amended to 12-04) | Topology settled once, at the first finalize; never re-inferred. |
| 2026-11-06 | Decision records 2026-11-06-4 to -6 (Proposed) | A coordination branch written without a worktree; a storage-adapter direction. |
| 2026-11 | `git-worktrees.md`, `execution-lanes.md` | "The runtime chooses the lane worktree." |

**Reading** [I]. The debrief's layering and single-authority ideas are
faithful to the record. Its placement independence and storage independence
go beyond it: no decision record made base locations, or storage other than
events, a configuration dimension. That is **new design intent, not lost
intent.**

### Coordination, lanes and work packages

Both default paths were executed end to end with the real CLI [O].

**The three roles as implemented** [O, except where marked]:

| Topology | Target | Contribution | Coordination | Intermediate incorporation |
|---|---|---|---|---|
| `single_branch` (default) | target branch | the Mission's topic branch, in the repository root checkout, shared by work packages one at a time | the same topic branch | none |
| `single_branch --commit-to-target` | target branch | target branch | target branch | none: all roles coincide on the target |
| `lanes` (explicit only) | target branch | a lane branch and worktree | **the target branch**: writing status is writing to the Target | a separate integration branch |
| `lanes_with_coord` | target branch | a lane branch and worktree | the coordination branch | **the same ref as Coordination** |
| `coord` (explicit only) | target branch | lanes, if code work packages exist [I, not executed] | the coordination branch | the same ref as Coordination |

```mermaid
flowchart TB
  subgraph Intended["Intended: logical roles, topology-transparent"]
    C1["Contribution"] --> CO1["Coordination"] --> T1["Target"]
  end
  subgraph Actual["Observed: the place playing each role varies by topology"]
    SB["single_branch: Contribution and Coordination share the topic branch"]
    LN["lanes: Coordination is the Target"]
    LC["lanes_with_coord and coord: Coordination is the intermediate incorporation ref"]
  end
  Intended -. "topology must not redefine semantics" .-> Actual
```

**Topology-dependent semantics** [I unless marked]:

- Physical topology does redefine the roles. In `lanes`, writing status is
  writing to the Target, which is why a `lanes` Mission on a protected
  target is refused at creation (`LANES_PROTECTED_TARGET_REFUSED`, #7632).
- The debrief's open question, whether intermediate incorporation is a
  separate role, is in effect answered **"yes" in `lanes` and "no" in the
  coordination topologies**. Nothing records that asymmetry as a decision.
- **The approval bound differs by topology** [O]. A stray commit was refused
  on a `single_branch` Mission branch; made on `main` in a lanes run, it was
  not judged. It follows from Contribution and Coordination coinciding, but
  an operator cannot predict it from the topology name.
- **One rule, two names.** Separate `SINGLE_BRANCH_*` evidence refusal codes
  duplicate the ordinary codes one for one [O].
- **Two authorities for where planning work lands**, and two shapes for the
  same landed record depending on topology [O].
- **`coord` and `lanes_with_coord`** showed no behavioural difference once
  code work packages exist [I, not executed].
- **Stale guidance** [O]. The implement prompt says both "status is tracked
  in `main`" and "auto-commit to the coordination branch", whatever the
  topology. Shipped skills still teach topology (`cd .worktrees/...`,
  `git rebase <mission-branch>`, `git merge-base HEAD main`).
- **Legitimate differences** [I]: the refusal of a second concurrent write
  in `single_branch` (it is sequential), refusal families specific to the
  coordination store, and the owned-checkout review refusal (an operator
  ruling).

**Cardinalities** [O, reading I]. Work packages map to lanes many to one,
by overlap of owned files and dependencies, frozen after start.
`single_branch` puts every work package into one lane named `lane-planning`,
reusing the planning lane's id. The code keeps work package and lane apart,
but **binds a work package's evidence to its lane's history**: the approval
stamp is the lane head, so two work packages claimed in parallel on one lane
is a known residual.

**Topology transparency** [O]. On the happy path, largely achieved: the
implement command prints the workspace, the commit command and the next
step, and a checkout-identity gate refuses writes from the wrong checkout.
At the edges, not achieved: the stale status text, review-feedback paths
inside the coordination worktree, a recovery that names a sibling lane, and
manual pushes of lanes across clones.

**Persistence, incorporation and publication** are separate in code [I].
Gaps: origin-freshness gates rely on lane and coordination branches the CLI
never publishes, so coordination across machines depends on manual pushes;
under `lanes`, persisting coordination is a write to the Target; and the
orchestrator API's consolidation has no rollback door [R].

### Router, placement, I/O and authority

From strand A [O unless marked].

- **Duplicate resolution.** About 40 distinct entry points answer the
  debrief's one question, "where does artefact X live, on which branch, in
  which checkout" [I, from 128 matching functions].
- **Three live status-read doors**: `resolve_status_read` (35 call sites),
  `PlacementSeam.read_dir(STATUS_STATE)` (14) and `resolve_status_surface*`
  (7). Core's accepted decision record makes the first "the only way"; the
  record's own rejected option notes that two of them can disagree on an
  unmaterialised coordination worktree [R/O].
- At least ten functions in four modules read the Mission's target and
  Mission branches from `meta.json` independently.
- **The router is not a lower layer.** `mission_runtime` imports
  `specify_cli` 93 times, held by a shrink-only ledger. It runs git itself,
  and its write accessor materialises, seeds or refuses a coordination
  worktree (`coordination/coord_seed.py:1164`).
- **Authority is entangled with resolution and I/O.** One verdict returns a
  route or a refusal (`coordination/surface_authority.py:167`). The commit
  primitive refuses protected destinations unless a guard capability is
  asserted (`git/commit_helpers.py:1956`). A bookkeeping transaction bundles
  lock, guard, policy, append and commit (`coordination/transaction.py:580`).
  Conformant counter-examples exist: the transition pipeline is pure, and
  `resolve_status_read` only fails closed.
- **Reading** [I]. A last-line guard in the commit primitive is defensible
  as defence in depth. But the types do not separate the judgement that
  authorises an operation from its execution, so a reader cannot tell a
  "cannot resolve" refusal from a policy refusal.
- **Raw git** argument lists appear in 132 files outside the kernel's git
  package.
- **Configuration dimensions.** Topology is stored per Mission and settled
  once, but it also decides placement: the predicate `routes_through_coordination`
  has 48 call sites in 25 files, plus 54 references to topology members
  outside the router, contrary to Core's decision record against branching
  on topology at call sites. **Placement is not configurable**: `kitty-specs`
  is a constant with 334 to 337 uses and several local re-declarations,
  `kitty-ops` is defined at least four times, and no configuration key sets
  any base location. **Storage**: git is the only backend; the event port
  exists, but its payload carries a filesystem path.
- **Stale documentation** [O]: line references in `artifact-placement-seam.md`
  are stale, and `post-merge-partition-authority.md` cites deleted modules.

### Review pollution, measured

Strand E measured 98 merged pull requests, excluding five automated ones
[O].

| Sample | n | Median share of changed lines that are records | p90 | Pooled |
|---|---|---|---|---|
| Last 30 non-automated | 25 | 0.7% | 41.7% | 26.9% |
| All non-automated | 79 | 0.5% | 55.3% | 12.8% |
| **Pull requests that carry a Mission** (100 or more record lines) | 18 | **46.9%** | — | records exceed `src` lines 2.8 to 1 (45.8k against 16.2k) |

- **The distribution is bimodal.** Pull requests that carry a Mission are
  about half records; small ones carry about three record lines [O].
- **The Architect's illustration** (1,000 code lines against 5,000
  coordination lines) has the right direction but a higher ratio than
  measured: about 1 to 2.8 against `src` alone, or about 1 to 0.9 against
  `src` and tests [I].
- **What dominates** [O]: work package prompts 23.5%, review cycles 9.8%,
  decisions 7.5%, other Mission prose 7.3%, `spec.md` 5.9%, retrospectives
  5.6%; machine state about 15% together; `kitty-ops/` under 0.5%. The noise
  is planning and lifecycle **prose**, not the event log [I].
- **Placement today chooses the branch, not the directory** [O]. Records
  reach the target branch in every topology, so the pull request that lands
  a Mission carries them [I].
- **What the Architect's ruling implies** [I]. With relocation user-managed,
  configurable placement needs one authority per record class's base
  location, every reader and writer resolving through it (today about 200
  hard-coded literals and about 40 resolvers), and an accurate report for
  missing artefacts. None of it needs migration machinery.

### Accommodation: hypothesis A

The operator's guidance applied: documented prerequisites and actionable
refusal are legitimate product behaviour, so a clear refusal is not
accidental complexity merely because it exists.

**Inventory** [O]. Seven core packages: 375 files, 137.6k lines, about 228
named refusal or error codes (within 20%) and 105 error classes. The most
frequent environment branches, "protected", "sparse" and "detached", are
**modes the product created**, not operator idiosyncrasies.

**The 34-case sample** (22 in consolidation or lanes) [I]:

| Class | Count |
|---|---|
| Genuine defect | **20** |
| Legitimate variation | **10** |
| Existing configuration | 3 |
| Operator setup problem | 1 |
| Disproportionate accommodation | **0 clear**; 4 candidates: the `merge.renormalize` refusal, committed `union` gated on git 2.40 or later, `--commit-to-target`, `--dependency-ref` |

- Remedies: 22 actionable refusals, 11 added behaviours, 4 escape hatches,
  2 or 3 documented or ruled.
- Triggers: one operator's unusual arrangement in **3 of 34**; constructed
  probes in 6; mainstream or product-created paths in the rest.
- Origins of the 53 issues fetched: 29 maintainers, 16 a systematic prober,
  5 an external operator [O].

**Verdict: partly supported** [I].

- **The loop is real.** Six chains were traced. The longest runs from an
  approval bound through merge-content attribution and a merge attribute
  guard to the rollback of the tool's own auto-rebase (#5604 to #7767, with
  #5721 still open).
- **But it is not driven mainly by unusual operator setups.** It is driven by
  an **adversarial completeness standard** applied to rare interleavings on
  supported paths (probes, review folds, strict expected-failure residual
  lists), and by the product's own modes and earlier advice. This is
  assurance-driven complexity more than accommodation.
- **Since mid-November the trend has turned** toward the preferred remedies:
  refusal at creation, a precondition kept by ruling, one kernel classifier
  replacing per-site handling, a refusal that prints the exact command.

**Size** [O/I]. About 9.7k source lines (1.8% of `src`) are dedicated to the
sampled special cases; embedded code is not counted and may be as large
again. Tests named after these features total about 43k lines.

**Legitimate refusals: do not simplify** [I]. They protect mainstream
integrity, or rare integrity within supported operations:
`LANE_MOVED_AFTER_APPROVAL`, `RESOLUTION_MERGE_UNREVIEWED`, `DESTROYED_LANE`,
origin-freshness enforcement, the rollback authority,
`APPROVED_CONTENT_MISSING`, `CANCELED_REACHABLE_VIA_DEPENDENCY` and
`UNEXPLAINED_BRANCH_MOVE`. Most refusals protect "unreviewed, rejected or
canceled work never lands with exit 0" on supported paths.

### Migration retention: hypothesis B

The operator's guidance applied: the **cost** of retaining historical
implementations is assessed separately from the **value** of historical
upgrade capability; the size of the inventory does not stand in for the
decision. The figures are a one-off snapshot.

**Reachability** [O], over a static import graph of 1,500 modules and 448k
non-blank lines:

| Class | Static | With runtime registry discovery |
|---|---|---|
| Runtime only | 159 modules, 44.2k lines | same |
| Shared | 1,155, 373.0k | 1,306, 393.7k |
| Migration only | **170, 28.7k** | 19, 7.9k |
| Reached from neither | 16, 2.6k (all referenced by tests: to check, not dead) | same |

**Reading** [I]. Migrations reach nearly all of Core, so "shared" is mostly
ordinary runtime code. Internal APIs kept alive only by migrations are
small: 73 symbols, 2.0k lines. Runtime imports every migration on `init`
and in the compatibility planner, but executes them only in `upgrade`. The
ledger already floors execution: a project recorded at 3.2.x or later never
runs a pre-3.2 migration.

**Cost** [O]. 144 registered migrations. 47 commits touched pre-3.2
migrations since 2026-05-01.

| Option | Source lines leaving Core | Test lines |
|---|---|---|
| Floor at 3.2.x | about 8.4k (range 8.0–9.5k) | 15.6k–22.2k |
| Core keeps 4.x migrations only; an external tool handles older | about 14.8k (range 14–17k) | 38.5k–44.2k |

The Architect's unverified estimate of 20 to 30 thousand lines matches the
whole static migration-only class, but the **removable** part is **8 to 15
thousand source lines**. **Tests are the larger cost.** Neither option
removes the upgrade runner, the ledger or the upgrade commands.

**Value** [O/I]. Under a 3.2.x floor, projects on 0.x, 2.x and 3.0–3.1 lose
one-step upgrade; 0.2.0 is not on PyPI and 2.0.x is on GitHub only. Under a
4.x-only option, projects on the latest stable line, 3.2.7, lose it too.
The affected population is **unknown**; so is whether old releases install
on current Python, and whether those projects have Missions in flight.
**No upgrade floor is enforced and no support policy is written**, so Core in
effect promises upgrade from any version, undocumented [O].

### Duplicate mechanisms

Strand C verified the Phase II runner's items at the pinned revision [O
unless marked]:

| Item | Status |
|---|---|
| Two "landed" signals: write placement keys on a baseline merge commit, the read door on `merged_at` | **Confirmed.** Reopening a Mission clears one and not the other, so a reopened Mission reads as not landed but writes as consolidated. One resolver uses both. |
| Two implementer-of-record authorities | **Confirmed.** The "real actor" test appears 32 times in six files; none excludes the recovery actor (#8006). |
| `requirement_refs` in three stores, one with no product writer | **Confirmed** (#7988). |
| Three retrospective resolvers | **Confirmed.** The writer ignores the default-Mission rule: the mechanism of #7905. |
| "Finished" lane semantics | **Confirmed.** About eight literal sets for four questions; one treats `for_review`, `in_review` and `blocked` as complete, in a warning only. |
| Organisation-pack precedence: last wins against earliest wins | **Confirmed.** The rule belongs to the charter contract and was never applied uniformly. |
| Core reimplements the charter contract | **Partly.** An intentional strangler, on hold by operator ruling. |
| Template resolver near-copied | **Confirmed.** Tiers 1–5 copied; tier 6 differs on an environment override. |
| No upgrade floor | **Confirmed.** |
| Shim-registry apparatus guarding an empty registry | **Confirmed.** No workflow runs its doctor command; the scanner test still prevents new unregistered shims. |
| The #3076 floor: after consolidation, coordination kinds still route to the coordination branch | Confirmed in code and tests. rc9 ships a fail-closed refusal only (#8048), by operator ruling. |
| After a rollback, a reused anchor triggers a late-projection refusal | **Confirmed by reading** (#8051). |
| `owned_files` widened after approval is honoured without re-review | **Confirmed by reading, not executed.** No tracking issue found. |

**Duplicate mechanisms answering one question already produce defects**
[O]: #7990 (writes to a kept branch, reads from the target), #7905 and
#8006. **Reading** [I]: they arise from two resolvers for one question,
persisted projections kept under an authority's name, and retention after
migrations that did not retire the old path. Root-cause clusters: landed and
finished semantics (which hold the #3076 guarantee); resolution against
authority; persistence, incorporation and publication; configuration
precedence; historical retention.

**Assurance-driven duplication** [R], from the Phase I runner: duplicated
gates (formatting checked twice, a self-checking inventory, ten pin gates for
one rule), census oracles that exclude nothing, mirrored CI-structure gates
(adding one CI lane needed five edits), and a freshness test run per pull
request and again nightly.

## Simplification opportunities

**Recommendations of the investigation, not ratified.** Each goes through
Core's existing runners and interrupts neither the rc9 runners nor Legacy
remediation. "P-I" is Decalcification Phase I (tests and gates), "P-II" is
Phase II (implementation). The dispositions are Phase II's, of 11 December,
relayed [R].

| ID | Opportunity | Guarantee impact, as stated | Owner | Disposition |
|---|---|---|---|---|
| SO-1 | Move the other status-read callers onto `resolve_status_read`, completing the accepted decision | None intended; keep the door's behaviour where the two differ | P-II | **Not implemented**: 21 call sites, a Mission of its own |
| SO-2 | One authority each for the `kitty-specs` and `kitty-ops` base names | None; the prerequisite for configurable placement | P-II | **Not implemented**: 57 literals in files many open pull requests touch |
| SO-3 | Name the four lane predicates and replace the literal sets | None, except the warning list | P-II, **with no new gate**: Phase I declined a predicate test as a new structural assertion | — |
| SO-4 | One store for `requirement_refs`; the task list a pure render | Keeps "an authored list is never overwritten" | P-II, with a P-I agreement test | — |
| SO-5 | One "real implementer" predicate excluding system and recovery actors | Strengthens independence (#8006); removing the persisted slot is AD-8 | P-II | — |
| SO-6 | Retrospective generator uses the shared resolver | Keeps #1771; the unlanded default Mission's home is AD-1 | P-II | — |
| SO-7 | Runtime template tiers delegate to the charter copy | Keeps the tier-6 repair property; the override is AD-7 | P-II | **Not implemented; stays a Wayfinder item**: the two bodies differ in 53 lines, so unifying them changes semantics |
| SO-8 | Retire the shim-registry doctor; keep the scanner | Keeps "no new unregistered shim" | P-II / P-I | **Parked for an operator decision**: it also retires the enforcement half of the rulebook |
| SO-9 | Skills and messages stop teaching topology | None; restores transparency | P-II | — |
| SO-10 | Correct the stale status-location prompt and message | None | P-II | — |
| SO-11 | One evidence-code family instead of the `SINGLE_BRANCH_*` twins | Changes refusal codes seen by API clients: needs a contract note and a version bump | P-II after a contract check | — |
| SO-12 | One origin-check surface on all four commands | None | P-II | **Not implemented**: adds a flag; a decision record keeps the no-flag state deliberately |
| SO-13 | Check whether every merge a gate relies on runs in the pinned merge environment | "Must prove nothing is weakened first" | P-II, then AD-6 | **Check done; found a guarantee gap** ([below](#the-confirmed-data-loss-defect)) |
| SO-14 | Move an agent-directory mapping out of a migration | None | — | **Dropped**: it would orphan a re-export, fixable only by a permanent allowlist row or editing a shipped migration |
| SO-15 | Check the 16 unreached modules | None, if dead | P-II | **In progress**: removing an unreached retrospective gate chain |
| SO-16 | Correct stale architecture docs | None | P-II | — |
| SO-17 | CI-structure gates check intent, not exact sets | None for product | — | **Moved to AD-10**: a successor design decision |
| SO-18 | The completion-manifest freshness test runs once | None | P-I | — |
| SO-19 | The planning-lane write authority defers to `planning_write_ref` | None; removes a second authority | P-II | **Not implemented**: it would make a pure naming function read state and refuse |

"—" means the synthesis gives no disposition. **Deliberately not
proposed:** deletion quotas, new gates or censuses, a topology redesign, and
removing refusals that protect integrity.

## Decisions put to the Architect: AD-1 to AD-10

The synthesis phrases each as **a decision with options, put to the
Architect**. Its recommendations are marked [I] and are "this report's
reading, not decisions". It judges that none of AD-1 to AD-10 blocks rc9 as
then scoped [I].

**Decisions already made**, as the synthesis records them:

- **The Architect's ruling**: relocation of records is user-managed; no
  automated relocation machinery (context of AD-3).
- **The operator's rulings** (the operator is whoever drives the sessions;
  see the [glossary](../context/glossary.md#authority-and-architectural-knowledge)):
  actionable refusal and documented prerequisites are legitimate product
  behaviour; cost and value of retention are assessed separately; rc9 ships
  #8048 as a fail-closed refusal only (AD-1 context); the SO-13 gap is an rc9
  item (AD-6, below); a CI router gate is report-only (AD-10 context).
- **AD-5, ruled directionally on 11 December 2026 by the operator, here the
  Architect; the exact floor is pending** [relayed]. The Architect clarified
  on 9 December 2026 that "the operator" means the actor driving the
  sessions, currently the Architect (glossary,
  [Operator](../context/glossary.md#authority-and-architectural-knowledge)).
  The synthesis itself records only an "Operator decision", relayed. The three superseded
  migrations are removed. Core takes only the **previous version** into
  account for upgrades. Older migrations move to a separate repository or
  are deleted. Users upgrade incrementally through older releases. A project
  keeps its own upgrade ledger. A migrations-pruning runner is to ask for
  "previous version" to be defined exactly. The synthesis reads this as
  closest to the 4.x-only option applied per release line, so its cost
  figures are **lower bounds** for what leaves Core. Its value caveats remain
  for that runner's plan, mattering most for users on 3.2.7 and on releases
  not on PyPI (0.2.0, 2.0.x).
- **AD-5, fully ruled later on 11 December 2026** [R, relayed by the
  migrations-pruning runner]. The floor is 3.2.7, the latest stable release
  on PyPI. Migrations below the floor are deleted outright, with no archive
  repository. Users below the floor get a refusal from the CLI with a named
  code (install 3.2.7, upgrade, then reinstall the current version) and a
  migration page in the docs. This replaces "the exact floor is pending"
  above; the directional ruling is kept as the record of how it was reached.
  - *Inventory at the pin for that floor* [O]. Every migration except the 28
    that target 4.0 release candidates has a `target_version` below 3.2.7:
    116 modules, about 14.8 thousand net source lines and 38.5 to 44.2
    thousand test lines. Three must be relocated, not deleted, because
    ordinary runtime code imports them. Helpers of 977 lines become
    unreachable.
  - *Caution, the backdated migrations* [O for the facts; the consequence is
    a hypothesis]. Five migrations with a `target_version` below 3.2.7 were
    not in the 3.2.7 release. One of them, the rewrite of legacy lifecycle
    envelopes, has target 3.2.6rc2 and first shipped in 4.0.0rc1, so a
    project at 3.2.7 has never run it. Whether 3.2.7 writes such envelopes
    and 4.x reads them is unverified. The synthesis concludes that pruning
    should classify migrations by whether they shipped in the floor release,
    not by `target_version`.

### An architectural finding: independent lifetimes in migrations

Recorded by the operator on 11 December 2026 as a finding. The synthesis
marks it "not a work item, inventory, gate or investigation".

**The finding.** The migration subsystem groups responsibilities by
execution mechanism, not by purpose and lifetime. Each responsibility's
lifetime is governed independently:

| Responsibility | Its lifetime is set by |
|---|---|
| Historical data transformation | the supported upgrade paths |
| Environment provisioning | the creation or configuration of an environment |
| Operational repair | whether the condition needing repair can still occur |
| Shared implementation | its active consumers |
| Historical execution evidence | evidence retention and interpretation needs |

**The consequence.** A migration's introduction version, or its
`target_version`, cannot by itself decide whether its responsibility has
expired.

**Evidence from the 3.2.7 pruning.** Each of these is kept although it sits
below the floor: six clone-local migrations, as environment provisioning;
two migrations named by their doctors, as operational repair; two as shared
implementation; and one as evidence that its successor reads. Core issue
#8095 records a discrepancy between a writer and a migration. The backdated
migration above is the same problem from the other side: a historical data
transformation whose version label misstates the paths it must serve.

**Scope, as the synthesis gives it.** "Preserve the guarantee, not the
implementation." The finding should inform successor architecture and future
simplification. It does not prescribe a service decomposition and
commissions no implementation work. The synthesis notes the same theme in
Operation Legacy (competing ownership and retirement), in its own findings
on worktree against contribution lifetime and on duplicate mechanisms, and
in [Operation Independent Lives](./independent-lives/README.md).

In Wayfinder's terms this is evidence for keeping lifetimes distinct
([placement and lifetimes](../architecture/domain/placement-and-lifetimes.md)),
and an instance of the invariant that historical evidence does not establish
present applicability (I-06). That reading is this page's, not the
synthesis's.

**Decisions put to the Architect and still open:**

| AD | Question | Options | Recommendation [I], not a decision |
|---|---|---|---|
| AD-1 | What "landed" means, and the #3076 guarantee | (a) one reopen-aware landed bit; coordination kinds route to the target after landing, amending Core's decision record and the #3076 floor; (b) keep the routing, make every post-landing coordination write fail closed, and make reopen clear both signals; (c) as (b), and forbid writes to a kept branch | (b) now; (a) as the end state, with an amendment |
| AD-2 | The Coordination role and the topology set | (a) converge on `single_branch` and `lanes_with_coord`; Coordination is never the Target; (b) keep four and document the asymmetry and the protected-target gap; (c) separate the coordination store from the incorporation ref everywhere | (a), subject to a defined path for existing Missions; retiring a topology is a support-policy change |
| AD-3 | Configurable placement of records | (a) one base location per repository; (b) per-class base locations, as in the debrief; (c) no path configuration, branch placement only; (d) defer until SO-2 and measured demand | None given. Questions: does a separate tracking repository count? Are review presentation and storage placement decided separately? |
| AD-4 | Layering: router purity; resolution against authority | (a) the router returns a location and preconditions and never materialises, and authority becomes a separate step; (b) accept the current shape; (c) (a) for new code only | (c) |
| AD-6 | Support policy for git environment variants | Per item, support as today or a documented prerequisite with a refusal: one git floor (2.40); committed `merge=union`; submodules, separate git directories and global hooks paths; the `merge.renormalize` refusal | Documented prerequisites with refusals |
| AD-7 | Escape modes and special routes | Keep or retire with a refusal: `--commit-to-target`, `--dependency-ref`, `--retarget`, a sunset for attesting old approvals, the template-root override, canceled-content attribution, "review never commits to the lane" | None; each retirement removes supported behaviour |
| AD-8 | Persisted records whose removal changes data shape | The implementer-of-record slot (two parked changes, #7943 and #7902); write-only VCS fields; `origin_binding`; hidden CLI aliases | None |
| AD-9 | Raised elsewhere, for completeness | Approval-time ownership (freeze or re-review; with the operator); #8051 (amends a Core decision record); organisation-pack precedence (owned by the charter contract) | None |
| AD-10 | CI-structure gate model (from SO-17) | (a) gates check intent from one source; (b) keep exact-set pins; (c) collapse into one gate. Also: wire in or retire an unrun canonical-producers lint and its 14 exemption markers | None; Phase I's commission excludes successor design |

AD-6 stands apart from its SO-13 part, which the operator has decided.

## The confirmed data-loss defect

Found during simplification: the SO-13 check, by Phase II on 11 December
2026 [R]. Call sites confirmed at the pinned revision [O]. Not reproduced by
the investigation itself.

- **The gap.** The squash-absorption proofs run `git merge-tree --write-tree`
  without the pinned merge environment and without the merge attribute
  guard: `lanes/lane_tip.py:207` (absorption, behind `DESTROYED_LANE` and
  lane cleanup), `lanes/lane_tip.py:504` and `git/destructive_guard.py:1096`.
- **The risk** [I]. A merge driver or merge configuration, clone-local or
  committed (for example a path marked `merge=ours`), could make unabsorbed
  lane work read as absorbed. A delete guarded only by that proof could then
  remove unique work, breaching the charter's general-availability gate
  "never losing work".
- **Not affected.** The real lane merge is also unpinned, but a
  reconciliation gate judges its result afterwards, so it fails closed. A
  partial defence already distrusts merge results for `kitty-specs/` paths;
  code paths have none.
- **The operator's decision, 11 December 2026: an rc9 item now.** The fix
  lands with its reproduction test under the rc9 runner R-1; the rest of
  AD-6 stands.
- **Confirmed** [R]. R-1 reproduced fail-open data loss through the real CLI
  with `merge=ours` and a no-op `ours` merge driver. Tracked as **#8083**; the
  fix is draft pull request **#8084**, which runs the probes behind the
  existing guard and the pinned environment, treats any refusal as no
  proof, and was shown failing first. **The executed cleanup and doctor
  paths were still pending.**

This is the strongest single piece of counterevidence on the page: a
simplification check, done to remove a refusal, found that a guarantee was
weaker than believed.

## Contrary evidence and qualifications

- **Old safeguards carry real guarantees.** Of 34 sampled special cases, 20
  were genuine defects, 10 legitimate variation and none clearly
  disproportionate accommodation [I]. Eight named refusals are not to be
  simplified [I]. The data-loss defect shows removal can be dangerous [R].
- **Accommodation is only part of the story.** Hypothesis A is only partly
  supported; unusual operator setups account for 3 of 34 cases, and
  historical causation is not established [I].
- **Retention is not automatically debt.** Migrations reach nearly all of
  Core; the code kept alive only by migrations is about 2.0k lines; the
  removable part is 8 to 15 thousand source lines, not 20 to 30; the value of
  historical upgrade is a separate question with an unknown population
  [O/I].
- **Not all intent was lost.** Most of the debrief's layering and
  single-authority intent is already in Core's records; the placement and
  storage independence ideas are new direction [I].
- **Some divergence is legitimate.** Concurrency, isolation and
  store-specific refusals differ by topology for good reason; the happy path
  is largely topology-transparent [O/I].
- **Some fusion is defensible.** A last-line guard in the commit primitive is
  defence in depth [I].
- **The debrief's illustrations overstated.** Review pollution is real for
  Mission-carrying pull requests (46.9% median records) but the ratio is
  lower than the illustration; most small pull requests carry almost no
  records [O/I].
- **The trend is improving.** Since mid-November remedies have moved toward
  refusal at creation and single classifiers [I].
- **Phase II declined several opportunities** on grounds of semantics, scope
  or collision, which qualifies the synthesis's own estimate of what is
  bounded [R].

## Traceability

- [Untangled Kitty reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), 11 December 2026, section 4.
- [Historical Calcification commission](../context/architect-direction-2026-12-11-historical-calcification.md), 11 December 2026, "Evidence and counterevidence".
- The Architect's instruction of 11 December 2026, given with the recovered [acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md), for the standing: "Switchyard findings constitute historical investigation evidence, not automatically current implementation facts or approved remedies." The acceptance material's "Status and use" has the matching line.
- Source: the Operation Switchyard synthesis, dated 2026-12-10, version SHA-256 `ff397f71…6450`, with the AD-5 ruling and the migrations finding from version `081d2036…d554`. The `ff397f71` version adds the AD-5 operator decision block to the first-published version (63,757 bytes, SHA-256 `23c39232…a676`); neither is held in this repository. Core `open-kitty/spec-kitty` at `7b376ae019`; Wayfinder `25b31b5`; Charter `80f820fa`.
- Related: [failure patterns](../handbook/failure-patterns.md); [placement and lifetimes](../architecture/domain/placement-and-lifetimes.md); [research programme](../plans/research-programme.md#operation-switchyard).
