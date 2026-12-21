# Verification: Clockwork implementation archaeology (pages A and B)

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Reviewer profile loaded: `reviewer-renata` (released CLI 4.0.0rc9, `spec-kitty profiles show reviewer-renata`). Read only. Nothing from the examined checkouts was installed, imported or run. The Events 11.5 files were read as text (`grep`, and `python3 -I` counting enum lines in a text string); nothing was imported. Only this file was written.

- Page A: `/home/user/wayfinder/docs/research/operation-clockwork-2026-12/implementation-archaeology.md` (745 lines)
- Page B: `/home/user/wayfinder/docs/research/operation-clockwork-2026-12/execution-traces.md` (1,235 lines)

**Precondition note.** The brief calls both pages untracked working-tree files. They are not: both are committed on `research/operation-clockwork-archaeology-2026-12` in `893a62f` ("research: draft the Clockwork implementation archaeology (before review)"). `git status` shows only `kitty-ops/01MA9TCW1S8FQW1KRD6B1GPB00.jsonl` untracked. I verified the committed text, which is the same as the working tree.

---

## 1. Page A: quotation table

EXACT allows line wrap, dropped emphasis, and a capital or full stop at the edge of the quotation.

| # | A § | Quotation (short form) | Attributed to | Verdict | Notes |
|---|---|---|---|---|---|
| 1 | head, 3.x | "Distinguish observed behaviour, interpretation, hypothesis, candidate design and established architectural direction." | Commission | EXACT | commission l.102 |
| 2 | Short answer | "provide a suitable foundation for definition-driven undertaking execution and higher-level operational coordination" | Commission | EXACT | l.8 |
| 3 | 1 | "Proceed with the remaining implementation archaeology … reconciliation with Keystone." | Operator instruction | EXACT | operator-instruction-archaeology.txt |
| 4 | 1 | "No new implementation or 4.0.0 prerequisite is authorised." | Operator instruction | EXACT | same file |
| 5 | 3.1 | "Lifecycle untouched" / "The work-package lifecycle stays Core's one configured lifecycle (R-1)" | Saving Grace spec C-005 | EXACT | planning `spec.md` l.275 |
| 6 | 3.1 | "does not yet obtain inputs from a provider" | Core (lane) | EXACT | `lane:…/core/governance_provider.py` l.213. It is a code comment above the refusal, not the refusal message. A says Mission creation "is refused, because Core 'does not yet obtain…'", which matches the comment's meaning |
| 7 | 3.2 | "holds no hardcoded per-type knowledge" | Core `docs/architecture/mission-type-resolution.md` | EXACT | l.43 at all three pins. The subject in the source is "the runtime … a finite-state machine"; A's "the state machine" is fair |
| 8 | 3.3 | "Distinguish the nine-lane machine observed during Event Horizon from other historical or incumbent lifecycle representations." | Commission | EXACT | l.36 |
| 9 | 3.3 | "from one hard-coded machine of 11 state classes with no Mission Type input" | Event Horizon findings | EXACT | findings.md l.50 (bold dropped) |
| 10 | 3.4 | "The Architect suspects considerable hard-coding … rather than treating it as established fact." | Commission | EXACT | l.35 |
| 11 | 4 | "What a performer reports is evidence. It is never authority to move on" | Wayfinder | EXACT | `operational-coordination.md` l.104. No standing is attached in §4; §6 gives Candidate (INV-09), consistent with the Clockwork README |
| 12 | 4 | "observational evidence, not a prescribed architecture" | Operator, [Relayed] | EXACT | architect-answers l.108; operator-scoping.txt |
| 13 | 4 | "Forward Bearings, including the findings concerning Orchestrator" | Commission | EXACT | l.18 |
| 14 | 5 | "Mission Types specify or reference reusable Work Package lifecycles. Charter supplies applicable definitions for governed operation" | Wayfinder, Decided 17 Dec | EXACT; standing correct | `operational-coordination.md` l.137; disposition 2026-12-17 l.81. The source continues "; ungoverned operation uses explicitly supplied definitions", which A truncates (allowed) |
| 15 | 5 | "Establish and supply applicable governance and definitions." | Decided 18 Dec | EXACT; standing correct | `operational-coordination.md` l.180–187 |
| 16 | 5 | "Execute undertakings and determine transition legality against the supplied executable definitions and applicable authority." | Decided 18 Dec | EXACT; standing correct | same |
| 17 | 5 | "Record attributed facts, preserve record integrity and establish consistency of recorded state." | Decided 18 Dec | EXACT; standing correct | same |
| 18 | 5 | "State vocabulary belongs to the authored lifecycle definition" | Decided | EXACT; standing correct | disposition 2026-12-17 l.124 |
| 19 | 5 | "Operational coordination interprets the executable definition" | Decided | EXACT; standing correct | disposition 2026-12-17-event-horizon l.66 |
| 20 | 5 | D-1b "transitions, guards, actions and applicable verification" | Decided | EXACT; standing correct | rulings 2026-12-17 l.78 |
| 21 | 5 | "favour declared terminal outcomes, defined per lifecycle by its definition" | Decided | EXACT; standing correct | rulings 2026-12-17 l.55 |
| 22 | 5, 8 | ADR-0007 "identity, revision and provenance … must remain distinguishable" | Accepted | EXACT (ellipsis fair); standing correct | ADR-0007 l.263–266, `doc_status: active` |
| 23 | 5 | "Standalone undertaking execution without requiring an active external service" | Decided | EXACT; standing correct | 19-Dec answers l.63 ("Ratified") |
| 24 | 5, 8, 10 | "Events must not independently determine whether an operational transition is permitted" | Decided | EXACT; standing correct | direction 2026-12-18 l.84 |
| 25 | 5 | "A Boolean force flag is not, in itself, evidence of authority" | Decided | EXACT; standing correct | organisational-domain.md l.171–176 (Decided, D-5) |
| 26 | 5, 8 | "No compulsory central runtime orchestrator is implied" | Decided | EXACT | 19-Dec disposition l.99. ADR-0011 (draft) carries it as "(P)"; A's Decided follows the disposition and the glossary |
| 27 | 5, 6 | INV-08, UCap-14 as Candidate; ADR-0001/0003 Accepted | standings | Correct | ADR-0001/0003 active; INV-08 Candidate |
| 28 | 6 | "a candidate conceptual model for scale-independent undertaking coordination" | Commission | EXACT | l.97 |
| 29 | 6 | "Do not introduce a mandatory hierarchy … without demonstrating a need." | Commission | EXACT | l.69 |
| 30 | 6 | "its own identity, objective and applicable authority" | Operator answer 2 | EXACT | architect-answers l.91 |
| 31 | 6 | "they vary independently" (Decided) | Wayfinder | Paraphrase; standing correct | undertakings-and-coordination.md l.196–202 |
| 32 | 7 | "A feature implementation, research undertaking, release operation and multi-repository project" | Commission | EXACT | l.10 |
| 33 | 7 | "should not intrinsically require four different orchestration models" | Commission | EXACT | l.10 |
| 34 | 8 | "alternatives for retaining, adapting, composing, extracting, replacing or retiring existing machinery" | Commission | EXACT | l.99 |
| 35 | 8 | "must demonstrate materially different lifecycles" | Roadmap | EXACT | roadmap.md l.378 |
| 36 | 8 | "Retaining the agentic realisation is legitimate. Understanding permits automation; it does not oblige it." | ADR-0009 | EXACT | ADR-0009 l.130–132 (quoting the Architect's delegate) |
| 37 | 8 | "one environment, about two days and one coordinating session" | Living Blueprint | EXACT | Living Blueprint README l.256 |
| 38 | 8 | "In the commission's words, this investigated the clockwork and found no case for another clock factory." | Commission (unquoted paraphrase) | ALTERED (not in quotation marks) | Source l.112: "We are investigating the clockwork, not commissioning another clock factory." "In the commission's words" introduces a sentence the commission did not write; it turns the commission's framing into a finding |
| 39 | 9 | "Exchange findings with the Keystone investigation" / "Surface disagreements and missing conceptual distinctions jointly" | Commission | EXACT | l.81, l.88 |
| 40 | 9 | "Lifecycles declared, not run" | Keystone | EXACT | Keystone l.581 |
| 41 | 9 | "Guards declared, not run" | Keystone | EXACT | l.580 |
| 42 | 9 | "the recorded consumed definition (ADR-0007 I-1)" | Keystone | EXACT | l.613 |
| 43 | 9 | "In Saving Grace's lane-a, `code_producing` is inferred from a step named `implement`." | Keystone K13 | EXACT | l.288–289 |
| 44 | 9 | "no contract owns" | Keystone K13 | EXACT | l.506 |
| 45 | 9 | "R-1 lifecycle successor issue" | Keystone Phase 5 | EXACT | l.693 |
| 46 | 9 | "R-1 (relayed by the dispatcher as the Operator's direction, 2026-12-18): no lifecycle transfer in 4.0" | Saving Grace spec register | EXACT | spec.md l.315 (bold dropped) |
| 47 | 9 | "the lifecycle transfer (R-1)" | Core lane `gate_bindings.py` | EXACT | lane l.12 |
| 48 | 10 | "a lighter second path beside a heavy one" | attributed to D-12 | EXACT fragment | The words are page text of undertakings-and-coordination.md l.227 about D-12, not D-12's own text. "D-12 holds that" is a fair gloss |
| 49 | 3.1, 3.5 | "client missing", "not established" | Core outcome codes | Paraphrase in quotation marks | The codes are `CLIENT_MISSING` / `NOT_ESTABLISHED`. Acceptable as labels, but they are not anyone's words |

**Result:** 47 EXACT or fair, 1 ALTERED (#38), 0 NOT FOUND. Every Wayfinder standing checked is the one its source gives.

---

## 2. [Verified] re-check table (Page A, and the B marks it shares)

| Item | Claimed | Re-checked | Result |
|---|---|---|---|
| rc9 pin and date | `5876f31f…`, 2026-12-16 | `5876f31f3ab1…e864 2026-12-16T06:12:21+01:00` | OK |
| main pin and date | `0a610f50…`, 2026-12-20 | `0a610f50efd3…1088 2026-12-20T08:05:47+01:00` | OK |
| lane pin and date, "13:20 UTC" | `059b20c3…`, 2026-12-20 | `059b20c3392b…1850 2026-12-20T13:20:15+00:00` | OK |
| planning | `4a6dea37`, 2026-12-20 | `4a6dea3755d5… 2026-12-20T13:26:17Z` | OK |
| Orchestrator | `55df93b1…`, 2026-12-18 | `55df93b12bb8… 2026-12-18T16:04:08+01:00` | OK |
| Keystone | `64f2002da` | `origin/op/keystone-charter-coherence` = `64f2002da` | OK |
| Wayfinder base | `a5602fc` + two commits | `a5602fc`, `0e90bb6`, `fef95c4`; the pages are in a further commit, `893a62f` | OK (see precondition note) |
| `src/charter` Python lines | rc9 77,678; main 77,154; lane absent | 77,678 / 77,154 / absent (all files: 97,083 / 96,559) | OK |
| `mission_base_sha` `bd614669`, not in the repository | | lane `kitty-specs/core-consumes-only-01MA3P9W/meta.json` l.9 `bd6146695cb9…`; `git cat-file` fails | OK |
| `_ask` always CLIENT_MISSING; docstring | | lane `governance_provider.py` l.174–182, as quoted | OK |
| `_GUARD_TABLES`: four types, unchanged, consulted first | | rc9/main l.859, lane l.858; identical dicts; `evaluate_guards_strict` consults it before blocking outputs (main l.892, lane l.891) | OK |
| `mission_definition.py` at main and lane, not rc9 | | absent at rc9; 370 lines at main, 387 at lane | OK |
| `wp_state.py`, `transitions.py`, `transition_pipeline.py` identical across three pins | | `git diff --stat` empty for rc9→main, main→lane, rc9→lane | OK |
| Lane enumeration: 11 members, StrEnum, "nine post-genesis states" | | main `status/models.py` l.44–100, as stated; NON_DISPLAY l.94 | OK. Also counted 29 unforced edges from `allowed_targets()`: 2+0+3+3+5+3+6+5+0+2+0 |
| Open Packs lifecycle file exists; Core `src` does not read it | | `packs/foundation/lifecycles/work-package.lifecycle.yaml` at `780a158`; no `lifecycle.yaml`/`lifecycles` reference in any `src/**/*.py` at the three pins | OK |
| mission-type-resolution note | | l.43 at all three pins | OK |
| Orchestrator size | 4,125 lines | 29 `.py` files, 4,125 lines | OK |
| Contract floor | `_MIN_CONTRACT_VERSION = "1.3.0"`, check `host_ver < min_ver` | `host/client.py` l.37, l.194–195 | OK |
| Flags | `--dangerously-skip-permissions`, `--full-auto`, `--yolo` | claude.py l.26, codex.py l.26, `--yolo` in gemini, qwen, kilocode, copilot, letta | OK as listed. But see check 3: not "each" of the 11 |
| Config file | code reads TOML; README says YAML | `config.py` l.134 `.kittify/orchestrator.toml`; README l.135 `.kittify/orchestrator.yaml` | OK |
| Closing message | `spec-kitty merge --mission` names no command | `cli/main.py` l.83; no `merge` command registered at rc9, main or lane (`consolidate` only) | OK |
| CONTRACT_VERSION | 1.40.0 / 2.0.0 / 2.0.0 | envelope.py rc9 l.321, main l.325, lane l.329 | OK |
| C-005 and the "R-1" register entry | | spec.md l.275 and l.315 on `origin/planning` | OK |
| lane `gate_bindings.py` interim sentence | | lane l.11–12 | OK |
| Keystone 77,154 | | Keystone l.67; equals the main count | OK |
| B only: tracker absent at main, present and equal to rc9 at lane | | true (`git diff --stat` rc9→lane empty) | OK, but **outside the brief's verified list** (B l.49, l.112 twice) |
| B only: Core's `envelope.py` bans `--dangerously-skip-permissions` | | `BANNED_FLAGS` rc9 l.327, main l.331 | OK, but **outside the list** (B l.1101) |

All [Verified] items are true at the pins. Two groups of B's [Verified] marks fall outside the brief's verified list: the tracker (three marks) and Core's banned-flag list (one mark). Neither page lists the verified items explicitly: A §1 defines the label but lists only the pins.

---

## 3. Page A against Page B and the reports (sections 3, 4, 5, 7, 9)

**Not supported by B or any report**
1. §9, "Definition composition" row: "Core resolves no reference from one definition to another." This appears in neither B nor a report. It may be the coordinating session's own reading. If so, it should be labelled and disclosed like the other two searches in §12.
2. §9 intro: Keystone read "the Saving Grace lane at an earlier tip". Keystone's pinned revisions (l.28–31) name Core main `0a610f50` and PR heads #8334 `f868ca5d` and #8373 `393ee3c9`, and no lane commit. The "earlier tip" `e2443af9` belongs to Forward Bearings (B l.1157), not Keystone.
3. §5 test rows for dependencies across Missions and for fulfilment through a further Mission: these rest on "a search by the coordinating session". That search is not in B or the reports. It is disclosed in §12, so this is acceptable as labelled.

**Stronger than its support**
4. §4 table, "Native agent harness integration": "A launcher table for eleven tools, **each with an autonomy flag**". At `55df93b1`, `cursor.py`, `augment.py`, `opencode.py` and `pi.py` pass none of `--dangerously-skip-permissions`, `--full-auto` or `--yolo`, and `letta.py` adds `--yolo` only in the implementation role. B l.1044 and the orchestrator report §4g say the same and are equally wrong at source. The [Verified] flag list in B l.1097–1100 is correct.
5. §3.1 table, "Where a governance read goes", main: "A provider seam first, then the local engine". This holds for step prompts (`main:runtime/next/prompt_builder.py` l.571–600). It does not hold for `charter context`, which at main imports the local engine only and has no seam (B l.828–831).
6. §3.5 separability, "Write a coordination fact without writing the target": A says "Yes for Missions". B and the report say "Yes for Missions **with coordination topology**".
7. §4, "[Observed] … It could therefore drive a Mission against any of them, as far as reading shows." B l.1080 and the orchestrator report §5.4 label this [Interpretation]. A has upgraded the label.
8. §3.5, "Ops and Missions are two stores. **[Observed]** … They meet in one place. The small end and the large end of the scale are recorded by parallel code." B l.942–944 and three-states report §6 label "parallel stores … meet only where `next` writes" as [Interpretation]. A has upgraded it.
9. §3.5, "[Observed] None of these imports the governance engine on `main`. What ties them is their shape, not governance." The second sentence is [Interpretation] in B l.910–913.
10. §7, scenario 2, third column labelled [Observed]: "This is what it was built for, and the fit is good." That is interpretation.
11. §4 disagreements list, "[Observed] … Core records the declaration and cannot check it." In B (l.1106–1108) this is [Reused] Hidden Treasure CC-10, re-checked at main. "Observed" is defensible, but B's label is more precise.
12. §3.1, "[Observed] From rc9 to the lane, source loses about 153,000 lines … The execution packages … change by a few lines." The "few lines" figure in B (+7/−119) is for main→lane, not rc9→lane. The rc9→lane package sizes still change only a little (status +41, lanes −103 net), so the substance holds, but the pair is mixed.

**Numbers that differ**
13. "About 150,000 lines go" (Short answer) against "about 153,000" (§3.1), B's 153,229 (rc9→lane) and 152,821 (main→lane). These are consistent as rounding. The underlying B row has a scope error; see check 4, M3.
14. A uses "nineteen other vocabularies" (§3.3 heading) against B's twenty representations L1–L20. Consistent (20 − 1), but L20 is Open Packs' file, not a Core vocabulary.
15. A §3.4 counts (7→4 comparisons, 7→3 tables), A §3.3 (11 members, 29 edges), A §4 (4,125 lines, eleven tools, floor 1.3.0) and A §3.1 (77,678 / 77,154) all match B and the reports.

**Labels.** Apart from items 7–10, behavioural statements read from code are labelled [Observed] throughout, under §2's statement that "every statement about behaviour is a statement about what the code says". The two run-dependent conclusions, `REVIEW_NOT_INDEPENDENT` and "fails closed", are correctly marked [Hypothesis].

---

## 4. Page B: sampled citations

About 150 citations and quotations were checked. They include every hop citation in Traces 1–4 and the custom-type trace, about 55 from inventories and tables (L1–L20, the Mission Type mechanism table, binding, survivors, seam, Ops, size table, contract table), 32 for the Orchestrator, and every direct quotation of code, comments or documents.

**Hits** (summary; line numbers within ±1 counted as hits): T1 hops 1–13, every rc9, main and lane line (`__init__` 327; `next_step` 297; `_decide_and_pair` 448; `decide_next` 124–143 and 486; `decide_next_via_runtime` 1909; `_dn_bootstrap` 835/900, lane 890; never-rewind 788/813, lane 803; tier line 676/677; main 847; lane 503–514; front phase 1125 (def at 1117), lane 1109; `_dn_dependency_gate` 1287; `_check_cli_guards` call at 1425 (cited as 1424), lane 1395 (cited as 1394); table precedence main 892, lane 891; composition 509; materialise 1807; mapping 1155; `_state_to_action` 710; main 748–754; lane 603–610; prompt main 196–203, lane 94–120). T2: research chain 589–603; "No guard registered for research action" (lane l.604, cited as 603); 1127. Custom type: composition 526–533, planner 272–309, lane io 1236–1243. T3: hops 1, 3–12 (1759, 342, 388, 1715–1720, 1740, 313, 442, 68, 244, 731, 2486, 1196, 12 guards in `_GUARDS`, 296, `_FORWARD_ORDER`, 205, `commit_status`, 155–173). T4: 2712, 2128, 518, `action-review-claim`, 776, 991, 386/393, Events `_REVIEW_REJECTION_FAMILY ∋ (IN_REVIEW, PLANNED)`, 568–580, `dependency_graph` 44–48, 329, 273, MERGE_ACTOR. Inventory: L1–L20 symbols and lines; Events 11.5 `status.Lane` 10 members and `diary.Lane` 11; `GuardContext` 981; thresholds 7/14 and 14/30; `NEVER_STARTED_*` at main only; `_STATE_ALIASES` 599–612 and absent at lane; `BUILTIN_TYPE_CAPABILITIES`; `_IMPLEMENT_STEP_ID`; `code_producing` 126; `RESERVED_BUILTIN_KEYS`; `validate_custom_mission` 70; `resolve_mission_type_context` 644; `get_mission_type` returns `""`; `mission_creation_meta` 165; main creation 666–677; lane 692; `existing_template_path` 254–259; `gate_bindings` main 126/348, lane constant l.43 and `_code_producing` l.63; seam lines 140/160/185/203, `charter.py` 47/77/98; survivor line counts (status 21,220; lanes 17,101; invocation 2,722; orchestrator_api 6,212; consolidation 39,995; git 9,002; runtime 13,133; mission_runtime 8,292; decisions 3,654); executor 783/1,283; `profile_verified=False if profile_hint else None`; `op_commit_policy`; `archive_reclaim`; `_resolve_slug_or_exit`; `consolidation.py` l.692 and no `acquire_merge_lock` (0 at all pins); `review_roles` 427; preflight 656; `wp_lifecycle` 815, identical across pins; `list_ready` comment; `delivery_profile` items; `answer-decision` withdrawn at lane only; size rows 1–2 and both `runtime/next` shortstats. Orchestrator: `orchestrate`, `run_orchestration_loop`, entry point, dependencies, `_call`, `commit_lane_work`/`add -A`, `ensure_working_dir`, TOML config, `_DEFAULT_POLICY` values including `agent_family="claude"`, floor and check, `_recover_orphaned_reviews` 719, `RESUMABLE_LANES`, 2 s poll, `monitor` 32–34, `max_retries` 2, 3,600 s, `DeadlockError`, closing message, unused code, 14 fixtures, 18 test files / 2,927 lines, `release.yml` only, `.kittify` 2.0.1, `abort` writes nothing, all eight README quotations, and the SECURITY-POSITION quotation (source begins lower-case "core does not set…"). Quotations: mission_definition docstring; "Core does not yet obtain inputs…"; "no Mission Type is defined by default. Nothing was written."; spec l.59 and l.305; "The executor does not interpret them"; "non-authoritative derived projection"; "The nine post-genesis states"; "historically gave opposite answers…"; "`done` is emitted only by the whole-mission merge"; "deliberately **no hard-coded edge list**"; "This retention is interim…"; C-005; `_ask` docstring and message; "Governance: UNAVAILABLE … Obligations may apply…"; "Does NOT spawn any LLM call…"; "on whatever branch is checked out"; "proved landed"; "reasoning aids, not a gate"; "Pre-flight UX only … dependency_ready"; "provably independent of every implementer identity"; "merges lanes with no claim and no gate behind it (and no rollback)"; "ruling (c), 20 December 2026"; M2 l.27, M3 l.66, M6 ("Seventeen tools", "is not in core at all", "4.1k lines, 12 tool adapters", "re-implements the claim", "calls `merge-mission`"); Event Horizon l.49; Hidden Treasure "There is no attempt entity" and "The policy object is a declaration … recorded, not verified."; post-spec-squad l.56; "as stated, unverified" (spec l.203).

**Misses**

| # | B line | Citation or claim | Problem |
|---|---|---|---|
| M1 | 609–610 | Trace 3: "identical at main and the lane, the diff being empty for every hop's file, except where hop 1 says otherwise" | False for three files on the path. `cli/commands/agent/workflow_executor.py` (hop 2): rc9→main +39/−5, main→lane +9/−63. Main adds `refuse_without_governance` (a governance preflight before implement and review claims) and changes the governance-text path. `workflow.py` (hop 1): rc9→main +7/−5. `tasks.py` (hop 9): main→lane −1. Behaviour at main is therefore mis-described: the claim path gains a provider preflight. Inherited from lifecycle report §5 |
| M2 | 667–668 | Trace 4: "Identical in all three states (every file on the path has an empty diff)" | Same: `workflow.py::review` and `workflow_executor.py` (hops 1, 5) differ, and main adds the governance preflight on review |
| M3 | 96 | Size row "rc9 → lane, also with `scripts`, `hatch_build.py`, `Makefile` \| 812: 494 deleted, 228 modified, 118 renamed, 11 added \| 3,844 \| 153,229" | Mixed scopes. 812 / 3,844 / 153,229 is `src packs contracts pyproject.toml` only (whose name-status is 487 D, 198 M, 118 R, 9 A). With `scripts`, `hatch_build.py` and `Makefile`, the figures are 851 files, 4,750 insertions, 156,750 deletions, and 494/228/118/11 is that set (494+228+118+11 = 851, not 812). Inherited from three-states report §2.1 |
| M4 | 1044 | "11 invoker classes, each building an argv with that tool's autonomy flags" | `cursor`, `augment`, `opencode` and `pi` set none of the named flags; `letta` sets `--yolo` only for implementation (the report's own §2.2 says so). Inherited from orchestrator report §4g |
| M5 | 815–816 | "FR-013 says a definition declaring `work_package_lifecycle` is refused (line 185)" | spec l.185 is user story 7's text. The FR-013 row is l.249; C-005 (l.275) also names it. Minor |
| M6 | 817 | "no `work_package_lifecycle` in `lane:src`" | The string occurs at lane, as the module name `status.work_package_lifecycle` in comments (`workspace/root_resolver.py` l.40, `tasks_transition_core.py` l.544). The intended claim (no definition key and no refusal) holds. Say "no `work_package_lifecycle` key handling" |
| M7 | 1177 | Quotation "RC9 refuses it" attributed to coverage notes (Wayfinder) | Not found verbatim. coverage-wayfinder.md D20 says "RC9 refuses the repository", and Front Door l.153 says "RC9 refuses repositories last upgraded by an older line". Minor |
| P1 | 618–620 | T3 hop 2 `workflow_executor.py: build_operational_context_for_claim (928)` | Partial. Line 928 is an import; the function lives in `runtime/next/runtime_bridge.py`. The call is at l.941 |

**Hit rate:** 7 misses and 1 partial in about 150 checked, about 95 % (about 97 % for path, symbol and line alone; the misses are mostly scope or description). M1–M4 are substantive; M5–M7 and P1 are minor.

**[Verified] confinement in B:** every B [Verified] mark is on a true statement. Four marks are outside the brief's verified list: the tracker absent at main (l.49, l.112) and equal at the lane (l.112), and Core's banned-flag list (l.1101).

---

## 5. Page B against the four reports: 25 spot checks

| # | B statement | Report | Faithful? |
|---|---|---|---|
| 1 | Size rows 1–3 | three-states §2.1 | Yes (the error in row 3 is the report's; see M3) |
| 2 | Package table incl. `kernel`, `runtime`, `cli`, `upgrade`, `invocation` | §2.2 | Yes |
| 3 | `runtime/next` +683/−4,772; +280/−4,816 vs +428/−4,816 | three reports | Yes, and the disagreement is disclosed |
| 4 | Charter 423 files / 96,561 | lifecycle §7 | Yes |
| 5 | Progress summary: approved 4, in_progress 1, planned 6, done 0; last event 13:23:20 | three-states §4.1 | Yes (re-checked at planning) |
| 6 | Intent and tip table (FR-001…FR-020) | §4.2 | Yes. "Intended" is kept apart from "observed" |
| 7 | Three definition surfaces | mission-types §2.1 | Yes |
| 8 | Mechanism table (14 rows) | §3.2 | Yes |
| 9 | Definition fields used, ignored, linearised | §3.3 | Yes |
| 10 | Binding table | §4 | Yes |
| 11 | Literal inventory and classification | §6 | Yes; "~" kept |
| 12 | Verdicts per state | §8 | Yes, still [Interpretation] |
| 13 | L1–L20 | lifecycle §2 | Yes |
| 14 | 29 edges by state | §2 L3 | Yes |
| 15 | Legality table | §3.2 | Yes |
| 16 | blocked bypass: Observed / Interpretation / Hypothesis | §3.3 | Yes; labels kept |
| 17 | Saving Grace changes around the lifecycle | §7 | Yes; "intended" for C-005/FR-013 kept apart from "observed at tip" |
| 18 | Seam hop by hop | three-states §4.3 | Yes |
| 19 | Survivors | §5 | Yes; [Interpretation] column kept |
| 20 | Separability checks | §5.1 | Yes |
| 21 | Orchestrator property table | orchestrator §2.1 | Yes |
| 22 | Orchestrate trace | §3 | Yes |
| 23 | Eight aspects | §4 | Partly. l.1038 drops "nine canonical lanes" (harmless). l.1099 drops letta's "(implementation role)" qualifier |
| 24 | Accept/consolidate refusal | §5.4 | Yes; stays [Hypothesis] |
| 25 | Earlier claims rows (M6, CC-10, Unshackled F6, Clean Sweep, coverage notes) | orchestrator §8, §5.3 | Yes, apart from the quotation wording in M7 |

No number changed between report and B. No label upgraded in B. Nothing intended by the specification is presented as observed at the lane tip.

---

## 6. Keystone in A section 9

| A text | Keystone | Fair? |
|---|---|---|
| Keystone read main at `0a610f50` and two PR heads | l.29–30: main `0a610f50`, #8334 `f868ca5d`, #8373 `393ee3c9` | Yes |
| "… and the Saving Grace lane at an earlier tip" | No lane commit in Keystone's pins. It refers to "Saving Grace's lane-a" (l.272, l.288) without a revision | **Not supported** (see check 3, item 2) |
| Row 1: "a provider on pull requests #8334 and #8373 that asks Charter for the effective Mission Type, step and skeleton" | l.272–279: "The provider in #8373 … calls only these operations: … `getEffectiveMissionType/Step/Skeleton`"; the client is "#8334/#8373" (l.262) | Mostly fair. The operations are attributed to #8373 specifically |
| Row 2: "Lifecycles declared, not run" listed as no discrepancy | l.581, under "What is not a discrepancy" | Yes |
| Row 2: "This is Keystone's D8 seen from the consumer" | D8 (l.628): "R-1: do step and lifecycle semantics enter the packs and service contract?" | Yes |
| Row 3: "Guards declared, not run" | l.580 | Yes |
| Row 5: pointer confirms K13, bears on D7 | K13 l.506–512; D7 l.627 | Yes |
| Row 6: "the recorded consumed definition (ADR-0007 I-1)" among what to preserve, prospective | l.612–613, "On Core's side (#8373, PROSPECTIVE)" | Yes |
| Point 1: K13 quotation on `code_producing` | l.288–289, exact | Yes |
| Point 2: two pieces of knowledge "no contract owns": the workspace pointer and the executable meaning of step ids | l.506–511 | Yes |
| Point 3: K11, 77,154 lines | l.67 (K11's statement is at l.492) | Yes |
| Point 4: Phase 5 "R-1 lifecycle successor issue" | l.690–693 | Yes |

---

## 7. Constraints

| Constraint | A | B |
|---|---|---|
| `doc_status: draft` | yes | yes |
| no `verified:` key | none | none |
| description ≤ 180 characters | 177 | 167 |
| AI model name or identifier | none | Borderline: l.1105 quotes the code value `agent_family` is "claude". l.1099 names invoker tools gemini and qwen, which are allowed as agent tool names. Decide whether the quoted `agent_family` value is acceptable as data |
| personal names | none found | none found |
| session ids | none (the Op id `01MA9TCW…` is not a session id) | none |
| relative links resolve | all 14 resolve | all 6 resolve |
| `#fragments` match target headings | `#9-findings-for-operation-keystone`, `#11-dissent-and-what-the-review-changed`, `README.md#4-findings-on-the-domain`, `logical-architecture.md#five-separability-checks`, `roadmap.md#8-a-future-undertaking-definition-driven-transition-execution`: all match | `#the-lifecycle-representations`, `#five-separability-checks`: match |
| internal cross-references | "section 5" (§2) → §5 comparison ✓; "section 9" ✓; "section 11" ✓; "section 3.2" (§3.3) ✓; "section 1" (§9) ✓; commission "section 2" and "section 5" ✓; first record "section 4.2" ✓ | — |
| nothing presented as decided or approved | OK | OK |
| no recommendation as if commissioned | Mostly OK. Three places read as soft recommendations: §9 row 1 "Worth confirming which branch carries what."; §9 point 4 "The two registers need one name each."; §8 "To build: nothing that is not already recorded as future work" (labelled [Interpretation]). §10 says the five observations "are passed through the dispatcher … to the Saving Grace session". §1 says "No message was sent to its session". These are compatible only if the relay is via the dispatcher and pending; the tense is ambiguous | OK |

---

## 8. Internal consistency

| Count in prose | Table or list | Result |
|---|---|---|
| "fifteen tests" (§5, twice) | 15 rows; intent sheet H-01…H-15 | ✓ |
| "five scenarios" | 5 rows | ✓ |
| "twenty representations" / "nineteen other vocabularies" | B L1–L20 | ✓ (see check 3, item 14) |
| Q1–Q7 | 7 questions (A never says "seven questions") | ✓ |
| "four" disagreements with Keystone | 4 numbered | ✓ |
| "eight aspects" | 8 rows (commission §3 lists 8) | ✓ |
| "five things" passed on | 5 bullets | ✓ |
| "six topics" (§9) | 6 rows; commission §6 lists 6 | ✓ |
| "six distinctions" | 6 rows | ✓ |
| "five separability checks" | 5 rows | ✓ |
| "three relations" | 3 rows | ✓ |
| "three decisions" (§4) | acceptance, autonomy, "complete" | ✓ |
| "eight verbs" | B verb table row lists 8 | ✓ |
| "six of the fifteen tests" (§5) | Not marked in the table. Tests 1–6 fit, but test 9 (Events) could also count | Unverifiable as written; name the six |
| "five delegates' reports" (§12) | intent sheet + four source reports | ✓ |

**Short answer against body.** Every bullet is supported by §§3–9. The one overstatement it inherits is the Orchestrator's "autonomy flags" (true for 7 of 11 invokers, which is enough for the short answer's wording). "About 150,000 lines" is a rounding of 153,229.

---

## What I could not check, and why

- **Events 12.x at main**: no source available; I re-checked Events statements in 11.5 only, as both pages say.
- **Pull requests #8334 and #8373**: not available here; A says the same.
- **The built-in pack at open-packs `a79c3631`**: not in the local clone. The wheel-tree reading was not re-checked.
- **Behaviour**: nothing was run, so I could check only that the code reads as described. That covers refusals, exit codes, the `blocked` bypass, the doctor advice and `REVIEW_NOT_INDEPENDENT`.
- **Self-attested facts in A §§1–2**: the Op id, delegate independence, the two disclosures, and that the intent delegate read no source. These cannot be checked from the artefacts.
- **The coordinating session's two searches** (dependencies across Missions; fulfilment through a further Mission): not repeated exhaustively.
- **The tokeniser-assisted literal classification** (B l.384–396; approximate "~" counts): not recounted. The raw literal counts were not regrepped.
- **Which six of the fifteen tests** A §5 means: the text does not say.
- **The "about 1,100 lines" referent**: unestablished in the sources, as B says.
