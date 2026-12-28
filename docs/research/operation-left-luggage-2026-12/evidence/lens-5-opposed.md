---
okf_version: "0.2"
title: "Operation Left Luggage, lens 5 (opposed): the case against"
description: "The opposed review of Operation Left Luggage: against the candidate custody decomposition, the commission's assumptions and the other four lenses, with thirteen spot checks in Core main at b003da20."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, left-luggage, opposed]
related:
  - research/operation-left-luggage-2026-12/evidence
  - research/operation-left-luggage-2026-12/debrief
---

*Research evidence, kept as returned by the delegate. Not architecture and not
a decision. Core `open-kitty/spec-kitty` is cited at
`b003da20c0d9b6eda133e7eff71d01554faa7fd8`; code paths are relative to that
repository's root. The [debrief](../debrief.md) is the session's reading of it.*

# L5: Opposed review of Operation Left Luggage (candidate direction, commission, lenses L1–L4)

Role: opposed reviewer. Read-only. Core `open-kitty/spec-kitty` at
`b003da20c0d9b6eda133e7eff71d01554faa7fd8`; Wayfinder at the research branch
off `ee9d5ee`. Markers: [O] observed by running; [R] read at the pin;
[I] interpretation; [Rec] recommendation. I ran nothing of Core; my checks
are [R] (grep and reading at the pin). Core paths are relative to the Core
repository root.

## 0. Verdict in brief

- [I] The candidate's *problem* is real and well demonstrated (L3 D1–D8):
  a Mission's identity, its material and its Target are answered by
  "what this checkout holds". The candidate's *decomposition* is weaker
  than its problem. "Undertaking custody" as drafted is (a) Wayfinder's
  existing work-context concern renamed, (b) plus an identity role that
  Wayfinder gives to establishing an Undertaking, (c) keyed by an
  arrangement identifier (`mission_id`) that is not an Undertaking
  identifier.
- [I] The meaning/mechanism split holds as **layering** (domain → adapter →
  Git), not as **two capabilities**: in the Git arrangement a commit is at
  once the mechanism, the revision identity and the act of handing in.
- [Rec] What survives opposition: a narrow Core change (refuse instead of
  default; one identity index that does not depend on HEAD; a read/list verb
  with a refusal vocabulary) delivered first as CLI `--json`, with the
  HTTP adapter (composition A) added when #455 actually integrates. Naming a
  new logical capability should wait for a second consumer or a write path.
- [I] The lenses' agreement is not independent: one brief, one
  coordinator, shared vocabulary, and all four take S1b's scope from Wayfinder
  records without finding S1b itself. Their counts disagree with each other
  at the same pin (§2).

## 1. Review actually performed

- [R] Read: the commission; the common brief; L1–L4 in full;
  `logical-architecture.md` (responsibility table, "Carried together, and
  not fused"); `information-ownership.md` (authority table);
  `placement-and-lifetimes.md` (roles, arrangements, refusal candidate);
  `work-context.md`; `open-decisions.md` entries "Custody, the operational
  record and the Coordination destination", "The Events write port and
  Core's append module", "Where an undertaking's records are kept", "The
  default placement of coordination records"; glossary rows Undertaking,
  coordination arrangement, Mission, Governed Operation.
- [R] Spot-checked 13 lens claims in Core at the pin (§2).
- Not done: I did not run Core; did not read #163, #164, #165, #455 or #180
  (no lens read #163–#165 either; L4 read #180 only); did not look for S1b
  beyond the lenses' reports.

## 2. Spot-checks of load-bearing lens claims

| # | Claim (lens) | Check at `b003da20` | Result |
|---|---|---|---|
| 1 | `resolve_primary_branch` falls through origin/HEAD → current branch → main/master/develop → `"main"` (L1) | `core/git_ops.py:354-407` [R] | **Held.** But the docstring calls the current-branch step a deliberate "feature-branch bias" (`:362-379`). It is a documented policy, not an accident. |
| 2 | `branch-context` falls back to the current branch, then `"main"`; "fabricated Target" (L1 §4.2) | `cli/commands/agent/mission_branch_context.py:65-81` [R] | **Held, overstated in tone.** The fallback is documented as "this call site's own deliberate degradation". L1's own observation shows the output labels it `target_branch_source: current_branch`. It is wrong, but it is not silent. |
| 3 | Create-time Target defaults to the checked-out branch (L1 M9) | `core/mission_creation_protected_mint.py:435-470` [R] | **Held.** But it is recorded in `meta.json` and reported (`TargetReplacement`). A default taken at create from what the user stands on, then recorded, is not "a destination that cannot be determined". L1 puts it in the same class as the read-time fallback. They are different. |
| 4 | `PlacementSeam` has no read/write/list/exists operation (L2) | `mission_runtime/resolution.py:3430-3700`: public `write_target`, `read_dir`, `write_dir` only [R] | **Held.** |
| 5 | `write_dir`'s closed-phase redirect is a "silent or declared fallback" that violates refuse-not-default (L2 §3.3, §4) | `resolution.py:3612-3640` [R] | **Overstated.** This is the #8149 phase rule. Once consolidation has closed, nothing integrates the coordination branch again, so the destination is *determined* as the Target. Only the inner `if consolidated is None: return fallback` (`:3631-3632`) is a fallback. |
| 6 | Review-cycle "silent read fallback to PRIMARY" (L2) | `review/cycle.py:240-262` [R] | **Overstated.** This is a recorded decision (`plan.design.review-cycle-read-fallback`). It is read-only, and the coordination copy always wins. It exists so that a real rejection recorded before the write flip is not missed ("fail-open"). Removing it has a user-visible consequence: a reviewer could miss an earlier rejection. |
| 7 | Decisions ledger written into a `read_dir` result (L2) | `decisions/service.py:280-320` [R] | **Held.** The docstring justifies it (PRIMARY kind, identical dir). L2 says this too. There is no consequence today. |
| 8 | Op records "silently" fall back to the project root (L1) | `invocation/op_custody.py:72-91` [R] | **Overstated.** The fallback is documented. It applies only when cwd is not a checkout of the project's repository, and it is the pre-#6564 behaviour. "Finding by searching every checkout" (`:118-137`) held. |
| 9 | `".worktrees" in cwd.parts` guard (L3 D6) | `core/context_validation.py:69-70` [R] | **Held.** |
| 10 | `mission-events.jsonl` is absent from the basename classifier (L2) | `mission_runtime/artifacts.py:270-297`: no entry [R]; committed with an explicit target, `specify_cli/mission_v1/events.py:49-90` | **Held.** L2's path `mission_v1/events.py` omits `specify_cli/`. The finding has no demonstrated consequence, and it is superseded anyway (S1b). |
| 11 | `spec.md` intentionally uncommitted at create (#846) (L2, L3) | `core/mission_creation_scaffold.py:159-166` [R] | **Held.** |
| 12 | Call counts: `placement_seam` 271 (L1), 288 (L3), 291 (L2); `routes_through_coordination` 43 (L1), 51 (L3), 57 (L2) | My grep: `placement_seam(` 291 lines / 129 files; `routes_through_coordination(` 57 lines / 26 files, excluding the def [R] | **Wrong or inconsistent in two of three lenses.** L3's "grown from 48 to 51" and L2's "grown to 57" rest on different methods. L1 rightly says the figure is "not directly comparable". No trend claim should go into the debrief. |
| 13 | Core already reads Missions from refs without a checkout, `branch_only_mission_metas` (L4) | `missions/_read_path_resolver.py:2112-2142` [R]; one caller, `_coordination_doctor.py:1194` | **Held, and underused.** It is used only by the doctor. That is relevant to the narrow fix (§3.5), and no lens drew the connection. |

Summary: 8 held (one with a path slip), 4 overstated (2, 5, 6, 8), 1
wrong/inconsistent (12). None of the overstatements reverses a finding. They
do change which mechanisms are "compensating" and which are phase rules or
recorded guarantees.

## 3. Challenge to the candidate decomposition

### 3.1 Is "undertaking custody" a responsibility, or a rename?

- [R] Wayfinder's work-context concern already includes "What a piece of
  work needs to know and to use; the contributions and results it produces;
  where each is held …" (`work-context.md:68`). It also "Resolve[s] the
  placement roles" (`:110`). Its audience note says "The concern is what is
  held and whether it is still there, not where files live" (`:13`).
- [R] "Custody remains seated within the work context … No domain is added"
  is **Decided** (`open-decisions.md:114-121`; `work-context.md:37-46`).
- [I] So "discovery, access and custody of authored working material" is
  work context's existing scope: the "needs to know and to use" half
  of it. This half is distinct from custody of contributions and results,
  which is in the Target and Contribution roles. The candidate adds no new
  concern. It adds a **name** and a **seat beside coordination** (the
  candidate lists it as a peer capability). L4 C2 saw this. My stronger
  reading is that, without the identity clause, "undertaking custody" is
  *Holding what work needs* inside work context. With the identity clause,
  it is a new authority (§3.2).
- [Rec] If the Architect wants the name, record it as a sub-concern of work
  context ("holding what work needs"), beside "custody of contributions and
  results". Do not record it as an eleventh responsibility. Clear Deck 2.6
  says "Responsibilities must earn their existence"; one read-only consumer
  (#455) has not earned one yet.

### 3.2 Identity folded into custody makes custody a hub, and the identity is the wrong one

- [R] Authority for "Undertaking: Objective, scope, accountable party" is
  the accountable party, with "Metadata of a Mission" as a *derived
  representation* (`information-ownership.md`, first row). Authority for the
  "Work Package: statement and identity" is coordinating work, with "Task
  files, prompts" as derived representations. Authority for "Arrangement
  state … placement binding" is coordinating work, with "a plan document" as
  derived (same table).
- [R] Establishing an Undertaking ("To establish, amend or end") belongs to
  *Answering for an Undertaking* (`logical-architecture.md` table). Today
  Core mints `mission_id` at create (`core/mission_creation.py:713`).
- [I] Folding "undertaking identity" into custody gives one capability three
  jobs: the identity register, the index from identity to material, and
  scope enforcement. Then coordination (to address WPs), Events clients
  (which address by `mission_id`, rulings of 25 Dec), Charter's recorded
  definition per undertaking, and every consumer depend on custody. That is
  the hub L4 §7.6 named, and L4 then recommended anyway ("held and resolved
  by custody").
- [R] **The identifier is not the Undertaking's.** The glossary (Decided)
  makes Mission and Governed Operation *coordination arrangements* of an
  Undertaking. The Undertaking "is independent of its coordination
  arrangement", and "several [arrangements] may follow one another under one
  Undertaking" (`information-ownership.md`, arrangement-state row). L4 §6.2
  sets `undertakingId := mission_id`. [I] That keys custody to one
  arrangement kind and one arrangement instance. It excludes Governed
  Operations, whose records Core keeps under `kitty-ops/` by invocation id,
  and it cannot express a succession of arrangements. The commission's own
  phrase "undertaking identity" therefore has no realisation in Core today.
  No lens noticed this.
- [Rec] Separate three things in the Wayfinder PR:
  1. *Who establishes and answers for* an Undertaking's identity: Answering
     for an Undertaking (Decided seat of the authority).
  2. *Which identifier the ecosystem addresses by today*: `mission_id`,
     which is a Mission-arrangement identifier.
  3. *Who holds the index from identifier to material*: work context.

  Ask the Architect whether Governed Operations are in scope of "undertaking
  custody" (§7, Q1).

### 3.3 "Workspace infrastructure" against "Providing places to work"

- [R] *Providing places to work*: "Provides a place to perform, isolated
  where that is wanted … Does not own: Anything that must outlive the
  environment" (`logical-architecture.md:63`).
- [I] The candidate's "execution locations, scoped filesystem operations,
  Git and isolation primitives" is Providing places to work **plus** the
  Git primitives that custody uses to apply effects (commit, ref update,
  merge). In the Git arrangement those primitives *are* the custodian's acts
  ("Applies conditional effects", custody row). Putting them under workspace
  infrastructure fuses the environment's mechanism with custody's effect.
  That is a design the "not fused" table excludes ("An environment's
  lifetime with a contribution's"). It becomes harmful when workspace
  teardown and branch retirement share code: L3 row 31 (#7173/#7211, prune
  dropped reflog-only commits) is exactly that fusion.
- [Rec] Keep Wayfinder's row and treat "workspace infrastructure" as its
  realisation for places only. Git operations that change what a destination
  holds stay custody's, even when one library implements both. "Carried
  together" already allows one library ("A working place that also holds the
  contribution").

### 3.4 Does meaning versus mechanism hold when Git is the custody?

- [R] L2 §7.1 lists "Record/publish the artefact set at a point" as
  *meaning* and `safe_commit`/`commit_for_mission` as *mechanism*. At the
  pin, the only way any artefact gets a revision is a commit. `spec.md` has
  none until the agent commits (#846, `mission_creation_scaffold.py:164-166`).
- [I] In Git, a revision is a commit, durability is a commit, publication is
  a push, and the "content identity" a disposition names is a blob or commit
  id. The meaning ("this revision of the spec") does not exist apart from
  the mechanism. The separation is real only as a port: the domain asks for
  `revision(undertaking, ref)`, and the adapter answers with a commit or
  blob id or with `revision-unsupported`. That is a clean adapter. It is not
  a reason for two logical capabilities.
- [I] The candidate says that "filesystem and Git operations are not
  undertaking-artefact operations". It is true for *callers*: callers must
  not compose paths. It is false for *custody's implementation*: custody's
  operations are implemented by Git operations and by nothing else.

### 3.5 Would a narrower move deliver the user benefit?

[I] What #455 and the observed defects (L3 C2, C8; L1 §4.2) need:

1. [Rec] **Refuse instead of default** at read time. This covers
   `get_feature_target_branch` → `resolve_primary_branch` and the
   `branch-context` fallback (spot-checks 1–2), finishing #6152 and #8238.
   No new capability is needed. It is Wayfinder's Candidate already.
2. [Rec] **One identity index that does not depend on HEAD.** Wire the
   existing ref reader (`branch_only_mission_metas`, spot-check 13) into
   `resolve_mission` for every topology, not only explicit `lanes_with_coord`
   (`resolution.py:1222-1236`). Replace `MISSION_NOT_FOUND` + "backfill" with
   "held on branch B, not checked out here" (L3 D1). Cost: it breaks NFR-001
   "no git calls on ordinary lookups" (`context/mission_resolver.py:1006,
   1083`), which is a guarantee to trade explicitly, not to drop silently.
3. [Rec] **Refuse `create` on a protected target** when identity cannot be
   committed (L3 D2), rather than report `success` with `meta.json`
   untracked.
4. [Rec] **One read/list verb** (`--json`) over `resolve_artifact_surface`
   (`resolution.py:3998`) plus git blob reads at a ref. It returns refs, not
   host paths, with L4's refusal vocabulary.

[I] Items 1–4 are a Core Mission's worth of change. They give #455
everything it asks (list by identity, read at a revision, distinct
refusals), and they introduce no logical capability. What they do **not**
give is write-side scope enforcement for agent writes (L2 Q2) and a shared
authority for concurrent sessions (#163). Neither is demonstrated as needed
by a consumer today.

## 4. Challenge to the commission's assumptions

| # | Assumption | Challenge | Standing after challenge |
|---|---|---|---|
| A1 | #455 is evidence of a general capability | [R] One consumer, a third party, local. [R] L4 §1.4: the same artefact routes existed in Events until `cc4ec683`/`8e3000d9` (25 Dec) and were cut by ruling. [I] #455 is partly a regression report caused by the cut, not independent evidence of demand. A second consumer (agents reading another session's plan; review tools) is plausible but undemonstrated. | Weak evidence. It justifies a read verb. It does not justify a capability or a service. |
| A2 | An HTTP API is needed | [R] The dashboard's HTTP artefact routes had traversal (#4249), token-leak (#4768) and `.env`-serving (#6422) defects (L4 §7.4). [I] For local use, a CLI `--json` reached by subprocess serves the desktop app. HTTP's genuine gain is that the app already speaks HTTP to the Events read service, so one client style. | Partly survives. HTTP is justified for #455's ergonomics, not for local CLI use. Sequence it after the CLI verb. |
| A3 | Only compositions A and B | **C:** consumers read Git at a ref through a documented layout contract. **D:** Core CLI `--json` only. [I] C fails: a published layout contract freezes a layout that is unstable (21 kinds; `<slug>` against `<slug>-<mid8>` names, `_read_path_resolver.py:149-175`; the PRIMARY/COORD split pending "default placement"). It also pushes secret and traversal safety into every consumer, and it is the same layout knowledge the Architect ruled out for Events. D is A minus the HTTP adapter. | D is the right *first* step. A is D plus an adapter. B is unjustified until a hosted custodian exists (L4 §4.3, agreed). |
| A4 | "Keep today's file-based arrangement initially" is compatible with "must not infer undertaking identity from a checkout path" | [R] Core finds Missions by walking `<root>/kitty-specs/*/meta.json` in the working tree (`mission_resolver.py:239,643,1027`). [O, L3 D1/D2/D8] The set of findable Missions is a function of HEAD and of which checkout you stand in. [I] L4 §3.2 lets the adapter keep the walk "as that arrangement's index". That keeps defect C2 inside the adapter. The two are compatible only if "file-based" means *committed Git objects at declared refs*, with an index that does not depend on HEAD. It is not compatible with working-tree files. | Incompatible as worded. Needs the qualification. |
| A5 | "No mandatory documents per methodology" | [R] `setup-plan` refuses `SPEC_FILE_MISSING` before any definition check (`mission_setup_plan.py:399-404`). Substantiveness is definition-driven (`missions/_substantive.py:445-465`), but presence is not. The classifier is keyed by software-development basenames (`spec.md`, `plan.md`, `tasks.md`, `wps.yaml`, `lanes.json`; `artifacts.py:270-297`). Create makes `checklists/`, `research/`, `tasks/` unconditionally (`mission_creation_scaffold.py:236-239`). `"spec.md"` appears 35 times in 29 files. | Contradicted by Core today. L4's "eligibility from the recorded definition" fixes *listing*. Placement and partition stay basename-keyed, so a storage adapter that "wraps" the classifier carries one methodology's taxonomy as its placement rule. |
| A6 | A decision referring to an artefact revision can be honoured | [R] Artefacts are uncommitted by design until substantive (#846). Agent writes are invisible to Core until commit (L2 §3.2). The decisions ledger's own commit path is uncertain (L2 limitation). [I] A content hash (`dossier/hasher.py:29`) makes a revision *distinguishable*, but nothing *retains* it. "Where the arrangement promises it" is then an escape hatch: today's arrangement states no promise. | Honourable only for committed artefacts. The debrief should say that today's arrangement promises nothing for uncommitted material. |
| A7 | "Custody … not a second authority" | [R] Wayfinder treats plan and task files as *derived representations* of coordination's facts. [R] Core inverts this: WP identity comes from `wps.yaml` and `tasks/WP*.md`, and `tasks.md` is regenerated from `wps.yaml` (L2 table). [I] In Core the document is the source and the fact is derived. A custody that holds "authored working material" holds Core's de facto authority. | This inversion is the real Architect question. L4 C1 softened it to "content in custody, facts in coordination", which is not how Core works. |

## 5. Challenge to the lenses

### 5.1 Overstatement

- [R] Counts disagree across lenses (spot-check 12). Every "grown",
  "not reduced" and "compared with Switchyard" claim is method-dependent.
  [Rec] Drop the trend claims. Keep the orders of magnitude.
- [R] Labels such as "silent" or "fabricated": spot-checks 2, 5, 6 and 8 are
  documented, recorded or labelled in output. [Rec] Re-classify `write_dir`
  #8149 as a phase rule and the review-cycle read as a recorded guarantee.
  Keep the read-time Target fallback as a defect ("documented and wrong"
  is still wrong).
- [I] L3's test-name proxy (100 of 353) and L3 §0 "five of six mechanisms"
  measure the settings named in L3's own brief. They are not a defect share,
  as L3 itself concedes.

### 5.2 Removal recommended without the user-visible consequence

- [R] L2 §7.2: "replace the per-module write primitives with one atomic,
  no-follow write". No defect is shown from the 11 implementations. The
  only odd one (the non-atomic `frontmatter.py:198`) has no observed
  corruption. [I] This is tidiness, not a demonstrated need; the commission
  asks for the consequence before removal.
- [R] L2 §3.2: "about 17 families and 45 call sites bypass the seam". For
  PRIMARY kinds the seam returns the same directory. L2 admits that it did
  not trace origins. [I] The consequence is shown only for coordination
  kinds, which are mostly status and are superseded.
- [R] L1 M1: the root resolvers are "historical duplication, not supported
  topologies". L3 D7 shows that two of them encode opposite guarantees
  (#984, #6466). Removal needs both guarantees restated. L3 does this; L1
  does not.

### 5.3 Preservation of what the reconstruction supersedes, or leaves open

- [I] L4 §6.3 maps `CoordinationWorktreeUnmaterialized` and
  `CoordinationBranchDeleted` into a published refusal `custody-unavailable`
  (503). That turns the coordination-worktree mechanism into contract
  vocabulary. S1b retires it for status, and its future for other kinds is
  the open "default placement" decision. It also makes a *workspace* state
  (unmaterialised) a custody answer, against "workspaces are places, not
  identifiers". [Rec] Refusals in the contract must name the
  arrangement-neutral condition ("material held at a place not reachable
  here"), never the worktree.
- [I] L2 §7.2 would "wrap `commit_for_mission`" (with its partition by path
  and staging copy) as the adapter's publish. The COORD half of that
  machinery is compensating for status and is superseded. [Rec] Wrap only
  the PRIMARY publish. Leave COORD publish out until the placement decision.
- [R] L4's Op-record row ("Events-owned fact (target)") has no ruling
  behind it. L1 rightly puts it to the Architect.

### 5.4 What the lenses missed

1. [R] **Governed Operations are Undertaking arrangements** (glossary,
   Decided). Custody keyed by `mission_id` excludes them (§3.2). [R] Wayfinder
   itself tracks 100 Op records (`git ls-files kitty-ops | wc -l` = 100 in
   this repository). Op records are the governance evidence of Wayfinder's own work.
   Where they live (the invoking checkout today, `op_custody.py:72`) is an
   undertaking-records question that the candidate leaves out.
2. [R] **Guidance delivery material.**
   - Step prompts go to a namespace keyed by *repository* identity, not
     Mission (`runtime/next/_tmp_namespace.py:103-104`), and are reaped at
     session finish.
   - The frozen definition is copied into the Mission (`mission_creation_scaffold.py:261`).
   - [I] The Attempt row requires a "reference to what applied". No lens
     asked whether delivered material must be retained or referenced by
     revision. The frozen copy is Charter content held in the undertaking's
     directory, which is the "second copy" shape the candidate warns about.
3. [I] **Shared canvas (#163).** No lens addresses concurrent authorship of
   one spec or plan by several agents or people. In Git, concurrency is
   merge. An HTTP write path for custody would need its own concurrency
   control beside Git's. That is "two competing custody definitions" by
   construction, unless every write goes through one of them. This is the
   strongest argument for keeping the first slice read-only.
4. [R] **Universal search.** L3's "Mission M is held at checkout X / branch
   B" for every topology requires enumerating checkouts and branches. The
   placement page says "No … universal search of historical locations is
   implied", and Core's NFR-001 forbids git on ordinary lookups.
   [Rec] Prefer a recorded identity index, committed at a declared place,
   over search. Search can remain a doctor-only aid (as
   `branch_only_mission_metas` is today).
5. [R] **#163/#164/#165 unread.** The reconciliation the commission asks for
   rests on the commission's summary of them. That is a limitation the
   debrief must state.
6. [I] **S1b is relayed intent.** No lens found an S1b Mission, branch or
   PR. Every "superseded by S1b" is a statement about commissioned intent,
   not about code.

## 6. Strongest case for the opposite of each main recommendation

| Recommendation | Strongest opposite case | Survives? |
|---|---|---|
| R1 Candidate: name "undertaking custody" a logical capability, with identity | It is work context renamed. Identity makes it a hub. `mission_id` is an arrangement id. One consumer. "Responsibilities must earn their existence." | **Opposite largely survives.** Keep the concern inside work context; keep the identity *authority* with Answering for an Undertaking; let custody hold the index. Re-test when there is a write path or a second consumer. |
| R2 L4: composition A first slice, CLI + loopback HTTP + OpenAPI | HTTP over host files has a security record (#4249, #4768, #6422). The app can shell out. D is A minus risk. | **A survives as the target, D as the first step.** The HTTP adapter goes in when #455 integrates, over the same domain call. B: opposite (do not build) survives. |
| R3 L1/L3: identity by `mission_id`, found for every topology | Search conflicts with NFR-001 and with "no universal search". `mission_id` excludes Ops. A recorded index is cleaner. | **Survives, modified:** an identity index that does not depend on HEAD, recorded rather than searched, with "held elsewhere" refusals. |
| R4 L1: Target recorded, one reader, refuse when absent | The current-branch bias is documented UX for ticket-branch work (`git_ops.py:362-379`). Refusing adds friction for single-branch users. | **Survives.** The bias may stay at *create* (recorded and reported). On *read* it fabricates a Target with exit 0 (L1 §4.2). The friction is a one-time `--target-branch`. |
| R5 L2: storage adapter with read/write/list/publish, absorbing agent writes, one atomic primitive | Agents write files directly; the adapter cannot see or enforce writes without changing every harness. No consequence shown for primitive duplication. COORD publish is superseded or open. | **Read/list survives.** Write and publish via the adapter do not, yet. The atomic-primitive consolidation is tidiness; do it inside other work. |
| R6 L3: drop the `.worktrees` guard from queries; owned-ness a recorded fact | The guard is cheap and protects against nested worktrees. Owned-ness recorded in the Mission would be wrong in a second clone, where the checkout differs. | **Guard change survives** (D6 shows a refused pure query). **Owned-ness: the opposite partly survives.** Owned-ness is a property of a *workspace binding*, which is clone-local by nature ("workspaces are places"). Record the binding as workspace-local, not as an undertaking fact. |
| R7 L4: eligibility from the recorded definition; split decisions and reviews into document and fact | Core's documents *are* the source of WP facts (A7). Splitting presumes a model Core does not implement. | **Survives for listing.** The split is the Architect's question (A7), not a design default. |
| R8 Op records → Events facts (L4) | No ruling. Ops are Undertaking arrangements whose records Wayfinder relies on in Git. | **Opposite survives:** put it to the Architect (with L1). |

## 7. Questions for the Architect (proposed)

1. Is "undertaking custody" a new logical responsibility, or the
   "holding what work needs" part of work context (Decided seat, "No domain
   is added")?
2. Does "undertaking identity" mean the Undertaking's identity (independent
   of its arrangement) or the Mission's `mission_id`? Are Governed
   Operations, and their `kitty-ops` records, within scope?
3. Wayfinder lists plan and task files as derived representations of
   coordination's facts, while Core derives WP facts from those files.
   Which direction is intended?
4. Does "keep today's file-based arrangement" mean committed objects at
   declared refs (identity independent of HEAD), or working-tree files?
5. Is an HTTP adapter wanted before a consumer integrates, given the
   dashboard's security record, or is a CLI `--json` verb the first slice?
6. For a decision citing an uncommitted artefact, is "distinguishable" (a
   hash) enough, or must the revision be retained?

## Limitations

- I ran nothing; all checks are [R] at the pin. I did not reproduce any
  [O] demonstration from L1 or L3.
- I did not read #163, #164, #165, #180 or #455. My challenge on #163 rests on
  the coordinator's description ("multi-agent shared canvas").
- I did not read S1b, the Architect's 25–26 Dec source records in full, or
  Wayfinder's `candidate-realisations.md` and `arrangement-statements.md`.
- My counts use one grep method (call lines, excluding the def). They are
  as method-dependent as the lenses' counts. My point is the disagreement
  between lenses, not my figure.
- I share the coordinator and the vocabulary with L1–L4, so this review is
  opposed but not independent.

## Open questions

- Is NFR-001 ("no git calls on ordinary lookups") a guarantee anyone relies
  on? It is the price of an identity index that does not depend on HEAD.
- Is `SPEC_FILE_MISSING` in `setup-plan` reached by any non-software
  Mission Type, or is `setup-plan` itself a software-development step
  command (Afterimage's step-name methodology)?
- Who reaps the prompt namespace, and does any record reference a
  delivered prompt after the reap?
