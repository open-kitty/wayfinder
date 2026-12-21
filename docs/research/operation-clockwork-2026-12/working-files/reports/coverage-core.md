# Coverage check: existing investigations of Spec Kitty Core against the Clockwork gap topics G1–G6

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Unit of work: read-only coverage check for Operation Clockwork (researcher-robbie profile loaded via `spec-kitty profiles show researcher-robbie` in /home/user/wayfinder). Nothing was edited, committed, pushed, installed or run in any repository. I analysed no source code. I only confirmed that a few cited files exist (`git cat-file -e`).

Date of check: 2026-12-20.

## Refs used (repository open-kitty/spec-kitty unless stated)

| Ref | Commit | Date (commit) |
|---|---|---|
| `main` | `0a610f50efd39932ee4ed68ebb7310f99f021088` | 2026-12-20 08:05 +0100 |
| tag `v4.0.0rc9` (RC9) | `5876f31f` (tag object `30a16be5`) | 2026-12-16 06:12 +0100 |
| `kitty/mission-core-consumes-only-01MA3P9W` (Saving Grace planning/coord branch) | `fce2d8fe61dfa0ff840d2fdd100d271a171ecc19` | 2026-12-20 10:21 Z |
| `kitty/mission-core-consumes-only-01MA3P9W-lane-a` | `20e584ef02dd8bac3cb4dab9b7a028fda5e2fd59` | 2026-12-20 12:21 Z |
| `feat/core-consumes-only` (Saving Grace target branch) | `09c76ee62fd73a47fa2deb025557d4dc146c1af2` | 2026-12-18 |
| `ops/forward-bearings-core` | `dfec8ae3fa49adf0b30195013c9ef8c30ed61038` | 2026-12-20 09:39 Z |
| `research/unshackled-kitty` | `0c5f0de8cd569d321da9adf4d9f6185c22db5c17` | 2026-12-19 14:07 Z |
| `ops/core-governance-retirement-proposal` | `0b0a6311160ce605d34054eebd9cf1a0942ad5f8` | 2026-12-17 22:08 Z |
| `claude/a2-charter-evidence` | `710be9ff1255977bfd207114c8ffb294288836f8` | 2026-12-20 12:04 Z |
| `claude/sg3-op-records` | `f62735c08141935422226e29057f119f675ad02c` | 2026-12-19 21:53 Z |
| `claude/sg3-charter-provider` | `d9f3c88e55740cfc6fcc7682f5f395cfc63210d5` | 2026-12-20 11:25 Z |
| open-kitty/spec-kitty-orchestrator `HEAD` (depth-1 clone) | `55df93b12bb8afea93ad1729681b8646685915eb` | 2026-12-18 16:04 +0100 |

Saving Grace's spec exists in two versions. The coord branch `fce2d8fe` (66,093 B) is newer and fuller than lane-a `20e584ef` (61,096 B): lane-a is missing about 20 lines of spec/tasks/WP06/WP07 text. Quotes below come from the coord branch unless stated.

---

## 1. Documents found

The G column marks which gap topics each document bears on: ● = substantive, ○ = touches.

| # | Repo / ref @ commit | Path | Date | What it is | G1 | G2 | G3 | G4 | G5 | G6 |
|---|---|---|---|---|---|---|---|---|---|---|
| D1 | spec-kitty main @0a610f50 | `docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M2.md` | 2026-11-28 | Assessment of mission-type configuration and the step runtime: definition surfaces, "generations", literal names in code | ● | ● | | | ○ | |
| D2 | main @0a610f50 | `…/2026-11-28/mechanisms/M3.md` | 2026-11-28 | Assessment of the Mission/WP lifecycle: lanes, stores, state machine | ○ | ● | | | ○ | |
| D3 | main @0a610f50 | `…/2026-11-28/mechanisms/M6.md` | 2026-11-28 | Assessment of execution coordination: the seven ways to drive work, `next` generations, orchestrator-api, the external orchestrator | ● | ● | | ● | ○ | |
| D4 | main @0a610f50 | `…/2026-11-28/` rest: `README.md`, `01-capability-and-responsibility-map.md`, `06-capability-dispositions.md`, `04-candidate-architecture.md`, `09-open-decisions.md`, `12-control-surface-consolidation.md`, `13-event-sourced-mission-state.md`, `20-closure.md`, `21-consolidated-writeup.md`, `tests/TC-impact-lifecycle-types-charter-upgrade.md`, `challenge/*`, `candidates/*` | 2026-11-28/29 | The rest of the same assessment: capability map, dispositions, candidate architectures, decisions. Closed 2026-11-29 | ○ | ○ | | ○ | ○ | |
| D5 | Saving Grace coord @fce2d8fe | `kitty-specs/core-consumes-only-01MA3P9W/spec.md` | created 2026-12-18; revised to 2026-12-20 | Saving Grace mission spec: what is deleted, what survives, rulings A1–G, (a)–(c), R-1 to R-7 | ○ | ● | ○ | ○ | ● | |
| D6 | same | `…/research.md` | 2026-12-18 | Implementation decisions R-01 to R-11 (cut sequence, retiring migrations, gate binding, `code_producing`, stated losses) | ○ | ● | | | ● | |
| D7 | same | `…/plan.md`, `…/data-model.md`, `…/tasks.md`, `…/tasks/WP02,06,07,08,11*.md` | 2026-12-18 to 2026-12-20 | Plan (IC-01 to IC-09), data model (refused fields, incumbent paths), WP prompts | ○ | ● | | ○ | ● | |
| D8 | same | `…/research/post-spec-squad.md` | 2026-12-18 | Squad findings and dispositions, including "Nine guarantees ship with it" | | ○ | ○ | | ● | |
| D9 | same | `…/analysis-report.md`, `…/research/pending-planning-notes.md`, `…/research/tracer-*.md` | 2026-12-19/20 | Analyze report, verbatim rulings relayed, tracer friction logs | | ○ | ○ | | ○ | |
| D10 | `ops/forward-bearings-core` @dfec8ae3 | `kitty-ops/research/01MA96TGHGQ11Q5DGT9D61MCE0/forward-bearings-core.md` | 2026-12-20 | Forward Bearings (Core): recommendations R1–R5, nine "Core:" Charter issues, a "Capabilities and guarantees to preserve through Saving Grace" table | | ● | ○ | | ● | |
| D11 | same | `kitty-ops/research/01MA9CKZ9B9G45TCQ1YCH0REPD/six-candidates-assessment.md`, `.kittify/evidence/01MA9CKZ…/evidence.md`, `…/evidence/*.json` | 2026-12-20 | Six RC9 integrity defects reproduced on released rc9 and classified "survives / retired" against Saving Grace lane-a | | | ● | | ○ | |
| D12 | `research/unshackled-kitty` @0c5f0de8 | `kitty-ops/research/01MA7986D0FQ78TV4Z8ECPD5PH/research.md` and `A-acceptance-identity.md`, `B-lanes-axes.md`, `C-entrypoints-recovery.md`, `D-genealogy.md`, `E-opposed.md` | 2026-12-19 | Unshackled Kitty: consolidation, acceptance, lanes, recovery; "Guarantees that must survive"; "Engineering capital to keep"; the second (orchestrator-api) landing executor | | ○ | | ● | ● | |
| D13 | main @0a610f50 | `docs/architecture/runtime-loop.md` (upd. 2026-11-12), `mission-system.md` (2026-11-29), `mission-type-resolution.md` (2026-12-13), `status-model.md` (2026-12-14), `kanban-workflow.md` (2026-10-07), `execution-lanes.md` (2026-11-20), `mission-gates.md` (2026-11-12), `diagrams/02_containers/runtime-execution-domain.md` (2026-09-30), `docs/context/mission-types.md`, `execution.md`, `orchestration.md` | 2026-09-30 to 2026-12-14 | Explanation docs describing intended or current behaviour. These are not investigations | ○ | ○ | | ○ | | |
| D14 | main @0a610f50 | `docs/architecture/multi-agent-orchestration.md` (2026-09-30), `docs/api/orchestrator-api.md` (2026-12-10; `CONTRACT_VERSION: 2.0.0`), `docs/development/multi-session-orchestration.md` (2026-12-17) | various | Host/provider orchestration model; API reference; the maintainers' multi-session process (not product orchestration) | | | | ○ | | |
| D15 | main @0a610f50 | `docs/plans/investigations/mission-type-step-model-unification.md` | 2026-08-12 | Investigation, marked "RETIRED (shipped)" | ○ | ○ | | | | |
| D16 | main @0a610f50 | `kitty-specs/custom-mission-type-second-class-citizens-01M1FQXD/research.md` (2026-09-02, grounded at `d1474edb4`), `mission-type-capability-hardening-01M6BTT4/research.md` (grounded at `287a226cfe`, 2026-11-01), `mission-type-capability-contract-01M54BVT`, `mission-step-authority-01KXNZMT`, `wp-lane-state-machine-fsm-01KTGZAZ`, `mission-type-guard-registry-01KZY2FG`, `lifecycle-vocabulary-parity-01M6GSPC`, `next-lifecycle-integrity-01M77BWP`, `019-autonomous-multi-agent-orchestration-research` (2026-01-18), `020-…-orchestrator`, `design-phase-orchestrator-api-01M1HE6M`, `orchestrator-two-planning-01M4AB7R` | 2026-01 to 2026-11 | Earlier mission specs and research: point-in-time change records. Not read in depth | ○ | ○ | | ○ | | |
| D17 | main @0a610f50 | `docs/plans/4-0-0-milestone-roadmap.md`, `docs/plans/4-x-executive-overview.md`, `docs/changelog/4.0.0.md` (all 2026-12-10/11) | 2026-12-11 | 4.0.0 definition. Forward Bearings notes it predates the A1–C8 rulings | | | ○ | | ○ | |
| D18 | `claude/a2-charter-evidence` @710be9ff | `kitty-ops/research/a2-released-charter-evidence/README.md` | 2026-12-20 | A2 release-gate evidence: Core (#8334 wheel `a4bc3329`, 4.0.0rc10) against released Charter rc.6 | | | ○ | | ○ | |
| D19 | `claude/sg3-op-records` @f62735c0 | `kitty-ops/research/sg3-released-charter-journey/README.md` | 2026-12-19 | SG-3 journey harness notes | | | ○ | | | |
| D20 | `ops/core-governance-retirement-proposal` @0b0a6311 | `kitty-ops/01MA3058PN1N3DE949RYR5RQK5.jsonl` | 2026-12-17 | Op record only. The deliverable is Wayfinder PR #74 (`docs/research/governance-responsibility-transfer-2026-12/`). No proposal document exists in Core | | | | | ○ | |
| D21 | spec-kitty-orchestrator @55df93b1 | `README.md` (286 lines), `SECURITY-POSITION.md` ("Last updated: 2026-02-18") | repo HEAD 2026-12-18 | The only self-description of the orchestrator. The repo has no `docs/`, no CHANGELOG and no `kitty-specs/` | | | | ● | | |

Also inspected and found to hold no investigation documents for G1–G6: `feat/core-consumes-only` (Op records only: `kitty-ops/01MA2QF8…`, `01MA3P4V…`, `01MA3QY7…`, `01MA3SW7…`, which cover docs and allowlist work); `claude/sg3-charter-provider` (adds a how-to, `docs/guides/how-to/governance/connect-to-a-charter-service.md`, and changelog fragments).

---

## 2. Coverage per gap topic

### G1. Core's Mission Type interpretation and progression machinery

**Verdict: PARTLY covered.** The coverage is substantial but dated: it predates RC9 and Saving Grace.

**Best source: D1** (`docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M2.md` @0a610f50, dated 2026-11-28, written against "core at head"; no SHA is given). The same assessment's dialectic re-checked items at `5b1c26de4e` on 2026-11-29. What D1 covers:
- the nine file kinds that define a type;
- the code modules and their line counts;
- "Generations running at once" G0–G5, including the G2 runtime DAG "Internalized from spec-kitty-runtime 0.4.3";
- the per-type Python tables;
- the step lists disagreeing across seven surfaces.

Quote: "the four built-in types are governed by Python tables that the pack files only shadow."

**Supporting sources:**
- **D3** (M6, same date) covers the progression loop: `next`'s three generations (DAG engine, composition dispatch, board-driven WP iteration), "Two cursors for one Mission", and the decision kinds. Quote: "Decision kinds of `next`: `step`, `decision_required`, `blocked`, `terminal`, `query`".
- **D6** (Saving Grace `research.md` R-10, @fce2d8fe, 2026-12-18) states how the post-cut executor keys capabilities. Quote: "That is the property the executor already keys on: the `implement` / `review` step ids (`runtime/next/decision.py`)".
- **D5/D7** say the post-cut executor reads only the recorded definition (FR-003) and refuses unexecuted fields (FR-013). These are *intended* behaviour, not observed behaviour.
- **D13** explanation docs describe the loop as documented.

**Not covered:**
- No end-to-end trace of how RC9 or current main reads a type, advances a step and records progress.
- No account of the Mission Type reader after Saving Grace (WP06/WP07 are still `planned`).
- No account of what happens to `_internal_runtime`, the frozen run template and the run cursor after the cut.
- D1 §11 itself leaves open "Whether step contracts have a consumer that needs their sub-step structure… Not traced here".

**Limits on reliance:**
- D1/D3 predate RC9 (2026-12-16), the main changes since, and Saving Grace. The charter-side readers they name (`charter/offering/missions/*`) are deleted on lane-a (`src/charter/offering/missions/capabilities.py` is absent there).
- D1/D3 are delegate reports in squad mode, mixing [read], [executed] and [inferred].
- The assessment README says "The rest of this folder is reference evidence, not a design baseline."
- D13 `mission-type-resolution.md` (2026-12-13) claims the core FSM "holds no hardcoded per-type knowledge", which D1 contradicts. Do not rely on D13 as a description of the code.

### G2. Hard-coded lifecycle, lane, action and Mission Type semantics

**Verdict: PARTLY covered.** This is the best-covered topic, but the inventory is as of 2026-11-28, with partial updates on 2026-12-20.

**Best sources:**

**D1** (M2 §5.2–5.3, 2026-11-28). Quotes:
- "Work-package iteration is switched on by a step being named `implement`"
- "53 parameters default to `"software-dev"`"

It also counts:
- 13 type-literal comparisons;
- 34 step-id literal comparisons (18 in `runtime_bridge_cores.py`);
- `_GUARD_TABLES`, `BUILTIN_TYPE_CAPABILITIES` and `RESERVED_BUILTIN_KEYS`.

**D2** (M3 §4, 2026-11-28) covers the lane machine. Quote: "Eleven `Lane` members and 29 edges: nine displayed lanes plus `genesis` and `uninitialized`". It also counts three implementations of the state machine and at least seventeen stores.

**D3** (M6 §5.3–5.4) covers `_STATE_ALIASES`, `mission == "software-dev"` branches, and the fixed command set of 14 software-dev names.

**D10** (Forward Bearings, @dfec8ae3, 2026-12-20) gives a newer partial count. Quote: "There are 28 `"software-dev"` literals in `src/runtime` and `src/specify_cli/runtime` on `main`, and 9 on lane-a." It also says Charter issue #338 (load the WP lane machine from a declared lifecycle) is deferred.

**D5/D6** (Saving Grace) record what is deliberately kept hard-coded for 4.0.0:
- C-005: "The work-package lifecycle stays Core's one configured lifecycle (R-1)";
- FR-016/R-06 keeps one gate binding constant (`in_progress->for_review` → `spec-kitty-pre-review`);
- FR-014/R-10 derives `code_producing` from declared WP-iterating steps, keyed on the `implement`/`review` step ids;
- round 6 adds a step-specific rule keyed on the step id `analyze`.

**Not covered:**
- No complete post-cut inventory of the hard-coded semantics that survive on lane-a or main today. D10 counts only `"software-dev"` literals in two directories.
- Step-id literals, lane literals and commit-gate coupling after the cut are uncounted.
- No document separates "deliberately retained for 4.0.0" from "accidental residue".
- Nothing covers the lane semantics in consolidation or acceptance as hard-coded semantics. D12 treats lanes as an acceptance and landing problem, not as a declared-lifecycle problem.

**Limits on reliance:**
- The counts in D1/D2/D3 are grep indicators at an unstated SHA from 2026-11-28, before RC9 and Saving Grace.
- D10's count was verified by an opposed subagent of the same session; the independence limit is stated in D10.
- Saving Grace WP06 and WP07, which would remove the capability tables, are `planned`, not done (coord `status.json` materialised 2026-12-19T23:26Z: WP01–04 approved, WP05 in_progress, WP06–11 planned).

### G3. RC9 vs current Core main vs Saving Grace

**Verdict: TOUCHED.** No document compares the three.

**Sources:**
- **D11** (six-candidates assessment, @dfec8ae3, 2026-12-20) reproduced six defects on released rc9 and judged them against Saving Grace lane-a. It concerns these six code sites only. Quote: "every defect's code site is present on lane-a, essentially unchanged."
- **D10** says how it measured. Quote: "Lane-a was measured against the Mission's recorded base, not current `main`." It also records which governance capabilities Saving Grace deletes (with D5).
- **D5** FR-001 plans a capability diff ("computed as the base revision's tree minus the new one"). That is a planned check in WP05, not a finished comparison.
- **D9** analysis-report and **D8** mention rc8/rc9 only as upgrade fixtures.
- **D17**: main's 53 `docs/changelog/unreleased/` fragments are the only record of main changes since rc9. They are release notes, not investigation.

**Not covered:**
- No diff of RC9 (`5876f31f`, 2026-12-16) against main (`0a610f50`).
- No account of where Saving Grace's base (`mission_base_sha bd614669…`) sits relative to RC9 and main.
- No behavioural comparison of the three for mission-type reading, the lifecycle or orchestration.
- Saving Grace explicitly declines to make "4.0 impersonate RC9" (post-spec-squad ruling), so its documents state intended differences, not observed ones.

**Limits on reliance:** D10 and D11 were written by same-session subagents. Lane-a is moving: it was measured at `e2443af9`/`859c1d69`, and is now `20e584ef`.

### G4. The orchestrator's actual capabilities and implementation

**Verdict: PARTLY covered for orchestration inside Core; TOUCHED for the external repo.**

**Best source: D3** (M6, 2026-11-28). It covers:
- Core's orchestrator-api (27 verbs, contract 1.31.0 at the time), including its parallel claim path;
- the external repository. Quotes: "`spec-kitty-orchestrator` (4.1k lines, 12 tool adapters, last commit 2026-10-23)" and "`spec-kitty-orchestrator` calls `merge-mission`; core registers `consolidate-mission` and no alias";
- its framing that executor supervision "is not in core at all".

**D12** (Unshackled Kitty §F6, Core `dfb06b81`, 2026-12-19) verified first-hand that the API's second landing executor "merges lanes with no claim and no gate behind it (and no rollback)", and that it is gated behind `SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL`.

**D4** (`challenge/*`, `09`, `12`) adds that the orchestrator uses one fixed actor per run, which collides with review independence. That claim is partly relayed.

**D21**, the orchestrator's own README at `55df93b1` (2026-12-18), is the only self-description:
- it integrates "exclusively via the versioned `orchestrator-api` CLI contract";
- it requires "contract ≥ 1.3.0";
- its lane path is `planned → claimed → in_progress → for_review → done`;
- it lists 11 agents and its `PolicyMetadata`;
- its `pyproject` version is 0.1.3.

**Not covered:**
- No current description of the external orchestrator against Core's contract now at 2.0.0. D14 `docs/api/orchestrator-api.md`, 2026-12-10, shows `CONTRACT_VERSION: 2.0.0`, while D3 says 1.31.0.
- No compatibility assessment of the orchestrator after Saving Grace. Ruling (c) withdraws `answer-decision` and requires a major version bump.
- No record of whether `merge-mission` was ever fixed.
- No record of whether any orchestration other than the orchestrator-api survives inside Core. D14 `multi-session-orchestration.md` is a maintainer process, not product capability.

**Limits on reliance:**
- D3 is 3 weeks old and pre-RC9. Its repo metrics ("last commit 2026-10-23") are superseded: the HEAD commit is now 2026-12-18, but that commit is release packaging.
- The orchestrator README's contract floor (≥1.3.0) and version example (0.1.3) look stale against host 2.0.0. I did not verify this, since I did not analyse source.
- The README links upstream as `Priivacy-ai/spec-kitty`.

### G5. Reusable execution capabilities that survive governance retirement

**Verdict: PARTLY covered.** It is covered at the level of guarantees and capability classes, not at the level of modules.

**Best source: D10** (Forward Bearings, "Capabilities and guarantees to preserve through Saving Grace" table, @dfec8ae3, 2026-12-20). Quote: "Execution engine: status fold, the one status read door, lanes, consolidation's gate-before-mutate, the CAS rollback door, the approval stamp, origin freshness, the refusal vocabulary | Stays (Core)". The table classes each capability as Stays, Stays-adapted, Moves or Disappears.

**Supporting sources:**
- **D5** (spec Intent Summary): "**What is preserved is guarantees, not mechanisms**" (six guarantees), plus FR-018 (utilities that move into `kernel/`, `runtime/` and `assets/`) and the stated losses.
- **D6** R-04 and R-11: where the moved code lives, and what ends.
- **D8**: "Nine guarantees ship with it; the rest fall or follow".
- **D12** §3 "Guarantees that must survive" and §6 "Engineering capital to keep".
- **D4** `06-capability-dispositions.md`, from before the retirement.

**Not covered:**
- No module-level inventory of what execution code remains reusable after the cut. D8 says "Retained slice shrinks to about 1,100 lines", marked "not verified per call site".
- Nothing on reuse outside Core (by Charter, Open Packs or an aggregator).
- Nothing on which survivors are coupled to the hard-coded semantics of G2.

**Limits on reliance:**
- D10's survivor claims 2–5 "were checked against plan text, not reproduced".
- The boundary rests on rulings that D10 says are relayed or Proposed. Quote: "ADR-0011 and ADR-0008 are still Proposed; the 4.0.0 boundary rests on relayed answers."
- Saving Grace is mid-flight (WP05 in progress).

### G6. Reconciliation with Operation Keystone

**Verdict: NOT covered in Core.**

No document on main or on any branch checked mentions "Keystone". The only Core-side hit for "keystone|clockwork|archaeolog" was `uk/B-lanes-axes.md` line 76, which does not mention Keystone. The Keystone source is a Charter branch, `op/keystone-charter-coherence` @`64f2002da`, `docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md`, per Wayfinder's Clockwork commission.

Outside Core, Wayfinder (local checkout `ed36b56`, 2026-12-20) already has `docs/research/operation-clockwork-2026-12/README.md` §7, "Reconciliation with Operation Keystone and the dispositions of 20 December". I did not read it, because it is outside this check's scope.

---

## 3. Which document is Saving Grace

Saving Grace is Mission `core-consumes-only-01MA3P9W` ("Core consumes only"; mission_id `01MA3P9WBX76V126GXP3PZ0XTM`; type software-dev; created 2026-12-18T04:24Z; base `bd6146695cb9ee77c611c6acd48951bcb5aeb39e`). Its documents are on:
- planning branch `kitty/mission-core-consumes-only-01MA3P9W` @fce2d8fe;
- lane `…-lane-a` @20e584ef;
- target branch `feat/core-consumes-only`.

Main has no copy.

Evidence:
- `meta.json`: `"purpose_tldr": "Make Core a consumer of governance only: delete the in-tree governance package, run Missions from recorded definitions, …"`, and `purpose_context` "Phase A of the retirement proposal in open-kitty/wayfinder#74 under Wayfinder ADR-0007".
- `spec.md` (coord, line 377) quotes Architect ruling G verbatim: "Continue Saving Grace without introducing additional functionality beyond the agreed release commitments." Rulings (a)–(c) of 20 Dec each end "Continue Saving Grace".
- D10 says it read "Mission `core-consumes-only-01MA3P9W`" and refers to it throughout as "Saving Grace" (for example "Saving Grace WP08/T043").
- `claude/sg3-*` branches use "SG-3" for PR #8334, a sibling Charter-integration track that D5's C-002 keeps separate from the Mission.

Its documents: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `analysis-report.md`, `contracts/cli-surface.md`, `checklists/requirements.md`, `decisions/DM-01MA3PA9…`, `DM-01MA3PAD…`, `DM-01MA3PAH…`, `research/{post-spec-squad, pending-planning-notes, tracer-approach, tracer-design-decisions, tracer-tooling-friction}.md`, `tasks.md`, and `tasks/WP01–WP11` with review cycles.

Other candidates:
- `research/unshackled-kitty` is Operation Unshackled Kitty (consolidation research).
- `ops/core-governance-retirement-proposal` holds only the Op record of the proposal, which is Wayfinder #74.
- `claude/a2-charter-evidence` is the A2 release-gate evidence.

---

## 4. Not found / not checked

**Not found:**
- No document in Core on main or on any branch I checked compares RC9 vs main vs Saving Grace (G3).
- None mentions Operation Keystone (G6).
- No Core proposal document for the governance retirement: it lives in Wayfinder PR #74.
- No "implementation archaeology" of Core exists.
- No docs, CHANGELOG or kitty-specs in spec-kitty-orchestrator.

**Not checked:**
- The other 2,000+ files under `docs/reports/` beyond the architecture-recovery-assessment `.md` files. Not opened: the `direction/`, `dialectic/` and `dispatch/` subfolders, the CSV evidence tables, `wayfinder-reconnaissance/2026-11-28/`, `dead-code-review/2026-09-30/`, `tracer-friction-recon/2026-09-26/`.
- The `kitty-ops/research/*` folders on main (`01M6…`, `01M7…`; titles were not checked against G1–G5).
- About 26,800 kitty-specs files on main beyond the D16 titles and two research heads.
- ADRs: `docs/adr/4.x` titles were listed and none read. Relevant-looking titles: `2026-10-04-2` (frozen lane membership), `2026-10-07-2` (governed planning seam), `2026-11-06-2` (one status read contract), `2026-11-08-2` (WP windows); 3.x `2026-07-14-2` (mission-type resolution), `2026-07-16-2` (step authority), `2026-08-13-1` (built-in mission subtree; retire legacy step contracts).
- Saving Grace WP01, WP03, WP04, WP05, WP09 and WP10 prompts, their review cycles, `quickstart.md` and `contracts/cli-surface.md`.
- Sibling lanes of the Saving Grace Mission: only lane-a exists on the remote. `ls-remote` shows no lane-b or later.
- `ops/slice-5443-5446-squad` and the `kitty/mission-charter-pack-cutover-01M491G6*` branches (a prior Mission, already on main as `kitty-specs/charter-pack-cutover-01M491G6`).
- Full git history: all clones are depth 1 or blobless, so document dates come from frontmatter or the branch tip commit, not from per-file history.
- Outside Core's scope:
  - Wayfinder research that the Core documents cite: `governance-responsibility-transfer-2026-12` (#74 proposal), `operation-bring-down-the-house`, `operation-event-horizon`, `operation-forward-bearings-2026-12`, `unencumbered-kitty`, `untangled-kitty`, `crime-scene`, `first-assembly`, `hidden-treasure`, `operation-switchyard.md`, and Clockwork's own §7;
  - the Charter repository (Keystone);
  - open-packs.
- The orchestrator's `src/`, `tests/` and `.kittify/` (mission templates and AGENTS.md treated as data and not followed); its `.github/`.
