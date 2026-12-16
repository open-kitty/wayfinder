---
title: "Operation Independent Lives: evidence register"
description: Lookup aid and honesty check for the dossier - baselines, sources, how each incident was verified, claims on one kind of evidence, gaps and dependence between reports.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 9
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The evidence
> register of Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

# Operation Independent Lives: evidence register

## Scope

This register answers item 2 of section 6 of the
[commission](https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md):
"An evidence register with source references and investigation baselines". It
is a lookup aid and an honesty check. It adds no finding and no
interpretation. Every row is compiled from the reports' own scope statements,
findings, limits and "Sources read" tables, and from the
[common brief](./researcher-common-brief.md) and the
[README](./README.md). The synthesis was not read.

How to read it.

- Reports are named WP1a, WP1b, WP2, WP3, WP4, WP5, WP6 and "the relay"
  ([relayed findings](./relayed-release-assurance-findings.md)). "WP1a 12"
  means finding 12 of WP1a. "CE" means that report's "Counterevidence and
  limits" section. "SR" means its "Sources read" table. "OQ" means its open
  questions.
- "Baseline" with no other word means Core at
  `831a32710f591b9620091d799cbade1046bcab43`.
- Core files are linked at that commit. A line number is given only where a
  report gives it. Where a report names a file with no line, the link has
  none. No path or line here was added by the compiler.
- "Not stated" means the reports are silent. It is not a judgement.
- Statuses of decision records are those the reports state. They were not
  checked again for this register.
- "Summarised page" means a public issue or pull-request page read on the web
  on 2026-12-07 through a tool that returns a summary and not the page text.
  The reports do not quote such pages and could not check the summaries.

## 1. Baselines

| Repository or record | Revision | Date and state, as stated | Stated by | Used for |
|---|---|---|---|---|
| `open-kitty/spec-kitty` (Core) | `831a32710f591b9620091d799cbade1046bcab43` (`831a3271`) | `origin/main`, 2026-12-05; checked out detached and clean; shallow history ("about 400 commits" in the brief; "400 commits, author dates 2026-11-20 to 2026-12-05" in WP5); no tags (WP1b) | Brief; README; WP1a, WP1b, WP5, WP6 scope; WP2, WP4 scope | Every observation of Core code, tests, decision records, guides and changelog fragments in WP1a, WP1b, WP2, WP4, WP5, WP6, and the re-reads of WP3. The two probes and the two test runs |
| Core, earlier commit | `11bfb62` | `main`; date not stated | WP1a 7 (summarised page) | The commit at which the #7881 page says the defect was reproduced. Not checked out by any researcher |
| Core, log range | `538f41c..831a3271` | Within the shallow history | Brief (starting point); WP1a SR | Order and dates of the fix commits (WP1a) |
| Core, as seen by the relayed investigation: report L0 | `d7daaf3f` | `main`; date not stated | Relay, "Baselines and limits" | Relayed observations of #7300 before its fix and of the first #7881 fix |
| Core, as seen by the relayed investigation: report L1 | `5b8f2318` | `main`; date not stated | Relay | Relayed observations of "D1", "D2", #7881 and #7931; the three guarantees G1, G2, G4 |
| Core, as seen by the relayed investigation: report L2, release-cut plan, checklist | `538f41cf` | `main`; the relay calls it "the 2026-12-01 baseline"; WP1a dates the commit 2026-11-30; WP1b and WP5 date the merge of its pull request 2026-12-01 | Relay; WP1a 23; WP1b 7; WP5 row 7 | Relayed section 4 (retained references and retirement), "D1", "D2", #7935, #7954 to #7956; the relayed counts cover 2026-10-06 to this baseline. The writer looked at nothing later |
| `spec-kitty/spec-kitty-planning` | `2bd1229` | 2026-12-01 | Brief | WP5 1: a search for "treadmill" in "the Core or planning checkouts". No other use is stated |
| `open-kitty/spec-kitty-events` | `14a1ec4` | Date not stated | Brief | No use stated in any report. WP3 34: no sibling report assessed the Events responsibility |
| `open-kitty/spec-kitty-charter` | `5999af1` | Date not stated | Brief | No use stated in any report. WP6 scope: "The Charter service was not assessed" |
| `open-kitty/wayfinder` | Working tree, branch `research/independent-lives` (brief; WP2, which adds "stacked on commit `2f7fa1e`"; WP4). Working tree, branch `cartography/domain-architecture` (WP3) | 2026-12-07 | Brief; WP2 scope; WP4 SR; WP3 scope and SR | The commission, the brief, the glossary, the candidate domain pages, the sibling reports. WP1a, WP5 and WP6 say "Wayfinder working tree" and name no branch |
| Public issue and pull-request pages of Core | Web | Read 2026-12-07, summarised | WP1a, WP1b, WP5 scope | Original reports, dates, states, rulings and attribution statements (section 2d) |
| Probe runs | Core `831a3271` source, bytecode writing off; throwaway pytest repositories, deleted afterwards | Run 2026-12-07 | WP1b 9, SR | "D1" and "D2" (section 2f) |
| Periods covered by Core's own retrospectives | Not a commit | H01 verdict: 2026-07-01 to 2026-09-05 (WP5 2). Friction research: draft, 2026-11-06 (WP6 CE). Recovery assessment: dated 2026-11-28, "draft, closed 2026-11-29" (WP6 CE) | WP5; WP6 | Periods the research checkout's history "cannot see" (WP5 2); known only through Core's documents |

## 2. Sources

The columns are the same throughout. The table is split by kind, (a) to (j),
so that each kind can be found.

### 2a. Core code modules

All at the baseline. Paths are under `src/specify_cli/` unless the link says
otherwise.

| Source | Revision or date | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|
| [`acceptance/__init__.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2296) | Core `831a3271` | WP1a 6, 17 (2296-2306), 21 (2309-2320), 22 (2278-2280); WP1b 23 (2296-2306), 24 (1749-1758, 2198); WP4 scenario 2 and finding 14 (2260-2280; lines 2255-2330 read); WP5 link L4 (68, 2282-2283, 2311); WP6 M14 (2381-2427), 1.2 (2193), 3.5 (2394), 4.1 (2426-2427, 2260-2268, 2297-2299), 5.3 (2309-2320), 6.1 (2291-2306); WP3 24 (2297) | Pull-request-mode lane cleanup and the hold for a cancelled dependency lane; the source of the cancelled set; pr mode chosen by default with a remote; the gate before any write; imports from `consolidation` | Read (WP1a, WP1b, WP4, WP6); grep (WP5); re-read (WP3) |
| [`acceptance/summary_core.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/summary_core.py#L86) | Core `831a3271` | WP1a 11 (86-113) | At baseline no issue is raised for a cancelled work package with operator provenance (#7936) | Read |
| [`acceptance/matrix.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/matrix.py#L1), `acceptance/post_consolidation.py`, `cli/commands/accept.py` (outline) | Core `831a3271` | WP6 M14 (matrix 1-9), SR | Accept, pr-mode cleanup | Read |
| [`consolidation/reconciliation_kernel.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_kernel.py#L212) | Core `831a3271` | WP1a 17 (212-227), table F (215); WP6 M18, 5.1 (212-227); WP3 24, SR | The shared predicate `canceled_dependency_lane_ids`; its two call sites (WP3) | Read (WP1a, WP6); re-read (WP3) |
| [`consolidation/reconciliation_canceled.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_canceled.py#L721) | Core `831a3271` | WP1a 3 (721-723), 12 (723-726), 16 (777-781); WP1b 27 (780); WP6 4.2 (719-724), 4.3 (720-723, 1-8), 5.4 (766-783); WP3 SR | A lane dependency realised in history; the refusal for an unreadable cancelled dependency lane and its remedy text | Read (WP1a, WP1b, WP6); search only (WP3) |
| [`consolidation/forecast.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/forecast.py#L413) | Core `831a3271` | WP1a 9 (413-423) | The forecast applies the cancelled-lane predicate at baseline (#7881) | Read |
| [`consolidation/phase_advance.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_advance.py#L402) | Core `831a3271` | WP1a 9 (402-409) | The real run already skipped a fully cancelled lane | Read |
| [`consolidation/lane_cleanup.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L1) | Core `831a3271` | WP1a 17 (363-381); WP1b 34 (1-7, 558); WP4 scenarios 1, 11 and finding 14 (15-21, 96-107, 117-119, 367-373; lines 1-150 and 367-412 read, searched); WP5 SR; WP6 M16 (1-22, 215), M18 (364-381), 2.7 (1-22), 4.5 (11-14) | The one cleanup module, its outcomes, the kept cancelled-dependency lane, retention as an input, the callers that retire a lane | Read (WP1a, WP1b, WP4, WP6); grep (WP5) |
| [`consolidation/wp_attribution.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/wp_attribution.py#L278) | Core `831a3271` | WP1a 2 (278-280) | A lane branch is created only at a claim | Read |
| [`consolidation/done_bookkeeping.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/done_bookkeeping.py) | Core `831a3271` | WP1a SR. No finding cites it | Listed under "Predicate, refusal, forecast, real-run skip, cleanup module" | Read |
| [`consolidation/phase_teardown.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L1013) | Core `831a3271` | WP1b 3 (1016-1018), 4 (1013-1056), 10 (801-808, 773-781), 13 (1083-1086), 19 (684-691), 20 (1173-1184), 34 (1083-1093), table G (806); WP6 M15 (1-12) | The #7300 containment, the refusal and remedy text, the order of checks in teardown, the clearing of the landed-coordination reference | Read |
| [`consolidation/pre_landing_window.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/pre_landing_window.py#L82) | Core `831a3271` | WP1b 4 (82-89), 13 (157-165, 181-182); WP5 row 1 | The list of foreign pre-landing commits; when the containment passes a path | Read (WP1b); `git show` of the introducing commits (WP5) |
| [`consolidation/phase_gate.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_gate.py#L172) | Core `831a3271` | WP1b 4 (172-187, 143-157) | Where the late window starts after the #7300 fix | Read |
| [`consolidation/state.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/state.py#L489) | Core `831a3271` | WP1b 34 (489-491); WP6 SR | The consolidation record; the foreign-commit list dropped with the pass anchor | Read |
| [`consolidation/rollback.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/rollback.py#L13) | Core `831a3271` | WP1b 18 (13-19, 1040-1055, 66-70); WP6 M15 (1-14); WP3 SR, CE | The restore rule (tip equality); the documented residual; no occurrence of `pre_landing_foreign_commits` in the file | Read (WP1b, WP6); search only (WP3) |
| [`consolidation/landed_coordination.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/landed_coordination.py#L1) | Core `831a3271` | WP1b 20 (1-21); WP6 M20 (1-12), 6.2 (10-12) | What the landed-coordination reference records and who reads it | Read |
| [`consolidation/reconciliation_claim.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_claim.py#L465) | Core `831a3271` | WP1b 23 (465-471) | Consolidate's claim refuses a missing approved lane (#8009) | Read |
| [`consolidation/approved_bound.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/approved_bound.py#L1), [`consolidation/wp_evidence.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/wp_evidence.py#L1), [`consolidation/phase_claim.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_claim.py#L1) | Core `831a3271` | WP6 M10 (approved_bound 1-12), M11 (wp_evidence 1-12), M15 (phase_claim 1-9), 2.2, 3.3 (approved_bound 10-12) | Approval stamp, implementation evidence, the consolidate phases | Read: docstrings and selected functions |
| `consolidation/retention.py` (lines 1-80) | Core `831a3271` | WP4 SR | "Retention constraint" | Read |
| `cli/commands/consolidate.py`, `git/ref_advance.py` | Core `831a3271` | WP1b SR | `--abort`, the restore rule, documented residuals | Read |
| [`missions/archive_reclaim.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/missions/archive_reclaim.py#L8) | Core `831a3271` | WP1b 34 (8-20); WP5 SR; WP6 M20 (1-23) | When `archive reclaim` may release a kept coordination branch | Read (WP1b, WP6); grep (WP5) |
| [`lanes/models.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/models.py#L74) | Core `831a3271` | WP1a 1 (74-91); WP6 M1 (82-90) | What a lane is in the code | Read |
| [`lanes/compute.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/compute.py#L199) | Core `831a3271` | WP1a CE (199-211); WP6 M1 (1-12), M21 and 7.2 (199-211), 8.2 (10) | The cancelled-lane predicate and its history; dependency edges do not collapse lanes | Read |
| [`lanes/claim_base.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/claim_base.py#L133) | Core `831a3271` | WP1a 4 (133-134); WP1b 27 (133-134); WP6 SR | The lane-tip reference is cleared once every work package of the lane is terminal | Read |
| [`lanes/lane_tip.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/lane_tip.py#L1), [`policy/lane_tip_recorder.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/policy/lane_tip_recorder.py#L1) | Core `831a3271` | WP1b SR; WP6 M8 (1-12), 2.1, 4.4 (6-11), 6.2 (53) | The lane work-tip reference and why it is a reference | Read |
| [`lanes/worktree_allocator.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/worktree_allocator.py#L1084) | Core `831a3271` | WP6 M4 (1084-1095), M6 (1-20), M22 and 7.1 (433-468), 4.2 (1091-1094) | Dependency content merged from the upstream lane branch; a missing branch skipped with a warning; the destroyed-lane guard | Read |
| [`lanes/implement_support.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/implement_support.py#L915), [`lanes/lane_checkout.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/lane_checkout.py#L1), [`lanes/recovery.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/recovery.py#L1), [`lanes/frozen_membership.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/frozen_membership.py#L1), [`lanes/stale_check.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/stale_check.py#L1), [`lanes/incorporate.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/incorporate.py#L1), `lanes/checkout_occupancy.py` | Core `831a3271` | WP6 M4 (915-970), M6 and 6.3 (lane_checkout 1-12, 1-8), M22 (recovery 1-11), M24 (1-14, 1-10, 1-14), SR | Lane checkout creation, recovery, frozen membership, stale check, incorporate | Read |
| [`workspace/landed_worktrees.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/workspace/landed_worktrees.py#L485) | Core `831a3271` | WP1a CE; WP1b 27 (485-489); WP6 M19 (1-22), 5.5 (1-15); WP3 7, SR (485-489) | The prune's release rule; no reference to the held set (WP1a) | Read (WP1a, WP1b, WP6); re-read (WP3) |
| `cli/commands/_landed_worktree_doctor.py` | Core `831a3271` | WP1a CE | No reference to `canceled_dependency_lane_ids` or to cancellation | Read (search) |
| [`workspace/context.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/workspace/context.py#L242) | Core `831a3271` | WP6 M7, 4.4 (242-279) | The workspace context record and what it carries | Read |
| [`git/destructive_guard.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/git/destructive_guard.py#L84) | Core `831a3271` | WP1b 31 (84-103); WP6 M17 (1-12, 1163-1195), 2.1 (74-103), 3.1 (74-101), 5.2 (93), 5.4 (103-107), 6.2 (103) | The guard, the kept `discarded` tips, the order of obligations, "git-plumbing pure" | Read |
| [`coordination/teardown.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/coordination/teardown.py#L1) | Core `831a3271` | WP1b SR; WP6 M20 (1-20) | Persist-before-destroy teardown | Read |
| [`core/dependency_graph.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/core/dependency_graph.py#L35), [`core/dependency_parser.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/core/dependency_parser.py#L1), [`core/paths.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/core/paths.py#L1117) | Core `831a3271` | WP6 M2 (parser 1-14; graph 129), M3 and 3.2 (35-75), 2.3 (46-51), 4.3 (53-56), 5.1 (372), 2.7 (paths 1117-1133), 9.3 (paths 1117-1145) | Dependency declaration and readiness; the reverse-dependency query; retention resolution | Read |
| [`status/wp_state.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/wp_state.py#L432), [`status/work_package_lifecycle.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/work_package_lifecycle.py#L1), [`status/store.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/store.py#L1), [`status/reducer.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/reducer.py#L1), [`status/lane_head.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/lane_head.py#L1), [`status/dependency_verdict.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/dependency_verdict.py#L1), `status/landing_evidence.py` | Core `831a3271` | WP6 M3 (wp_state 432), M5 and 2.6 (lifecycle 1-6, 288), M9 and 2.2 (store 1-6, reducer 1-6), M10 (lane_head 1-10), 2.6 (dependency_verdict 1-15), SR | Status and event records, claim, dependency verdict | Read |
| [`status/models.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/models.py#L60) | Core `831a3271` | WP4 scenario 1 (60-68) | Work-package states | Searched |
| [`status/doctor.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/doctor.py#L329); [`cli/commands/doctor.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/cli/commands/doctor.py#L445) | Core `831a3271` | WP6 M19 (cli doctor 445-460), M23 (status doctor 329-374), 5.5 (329-343), 8.1 (370) | Two definitions of an environment no longer needed; the orphan check's raw removal advice | Read, not run |
| [`status_lanes.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status_lanes.py#L35) | Core `831a3271` | WP6 M13 (35-43, 52, 99), 2.4 (35-43), 9.2 (80) | The acceptable-ending rule; terminality, acceptability and provenance as three decisions | Read |
| [`policy/merge_gates.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/policy/merge_gates.py#L291) | Core `831a3271` | WP6 M3 | The merge gate's use of dependency readiness | Read |
| [`review/artifacts.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/review/artifacts.py#L1), [`review/baseline.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/review/baseline.py#L1), [`review/lock.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/review/lock.py#L1) | Core `831a3271` | WP6 M12 (1-10, 1-8, 1-15), 4.6 (lock 14-16) | Review artefacts; the review lock lives in the lane worktree | Read |
| [`cli/commands/mission_type.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/cli/commands/mission_type.py#L425), [`state/retention.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/state/retention.py#L1) | Core `831a3271` | WP1a 6 (`mission_type.py:1120`); WP6 M21 (425-449), 9.2 (440-449), M23 (retention 1-20) | `mission close --discard` as a caller of lane cleanup; confirmation on discard; local event-log retention | Read |
| [`cli/commands/agent/workflow_executor.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/cli/commands/agent/workflow_executor.py#L805), [`cli/commands/agent/tasks_dependency_graph.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/cli/commands/agent/tasks_dependency_graph.py#L60) | Core `831a3271` | WP6 3.2 (805-809), 5.1 (2196-2208; 60-77) | Pre-flight dependency checks; the dependents warning | Read |
| [`cli/commands/migrate_cmd.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/cli/commands/migrate_cmd.py#L658) | Core `831a3271` | WP1b 24 (658-659) | Code that shares the premise that a pr-mode Mission never passes through consolidate | Read |
| `orchestrator_api/consolidation.py:555`; imports between `acceptance`, `consolidation`, `orchestrator_api` | Core `831a3271` | WP1a 6; WP5 link L4, SR | A fifth caller of lane cleanup; cross-operation dependencies | Read (WP1a); grep (WP5) |
| [`src/runtime/next/runtime_bridge_io.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/runtime/next/runtime_bridge_io.py#L1007) (lines 1007 to 1021) | Core `831a3271` | WP2 7.8; WP3 B7, SR | The acceptance freshness rule | Read, not run (WP2); re-read (WP3) |
| Modules named only as consumers of `lane_fully_canceled`: `claim_inputs`, `wp_evidence`, `phase_advance`, `reconciliation_bound`, `reconciliation_claim`, `reconciliation_canceled`, `reconciliation_kernel`, `git/origin_freshness` | Core `831a3271` | WP1a 25 | The predicate is used elsewhere and was missing from the forecast | Read; how the list was made is not stated |
| [`test_accept_consolidate_canceled_lane_7881.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/tests/integration/test_accept_consolidate_canceled_lane_7881.py#L12) | Core `831a3271` | WP1a 15 (12-15), 16 (17-19), 18 (3-5), 19 (23); WP6 4.1 (presence) | The #7931 shape; the guarantee and the operator ruling of 2026-11-29 as recorded in the test header | Read only; not run |
| [`test_7300_pre_landing_foreign_commit.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/tests/terminus/test_7300_pre_landing_foreign_commit.py#L132) | Core `831a3271` | WP1b 2 (132), 3 (48-49), 13 (190-191), 14; SR | The guarantee the #7300 fix was built to; the fixture; no test drives a containment refusal to a clean exit | Read; one test run (section 2g); helpers imported by the probes |
| `tests/acceptance/test_pr_mode_lane_cleanup.py`, `tests/consolidation/test_canceled_dependency_lane_ids.py`, `tests/consolidation/test_forecast_canceled_lane_branch_7881.py` | Core `831a3271` | WP1a 10, 19, 21 (`:232`), SR; WP6 4.1 (presence of the first) | Status of #7881, #7931 and #7941 at baseline | Read and run (WP1a; section 2g); presence only (WP6) |
| Test-file presence: `find tests -name` counts (seven files name `lane_tip`; `destructive_guard` 2, `landed_worktrees` 4, `lane_cleanup` 6) | Core `831a3271` | WP6 2.1, 3.1, SR | That tests for a mechanism exist | Counted, not run |
| The `consolidation/` package (about 38,600 lines) and `coordination/` (about 15,000); the `cli/commands` layer | Core `831a3271` | WP6 CE | Inventory of mechanisms | Read by module docstring and selected functions, not in full; `cli/commands` sampled |

### 2b. Core decision records (ADRs)

All read at the baseline. "Status" is the status a report states.

| Source | Status, as the reports state it | Revision | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|---|
| [`2026-09-19-1-terminus-safety-invariant.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md#L59) | Accepted (WP1a CE: "Accepted, 2026-09-19"; WP1b 2; WP4 scenario 2; WP6 2.4). Amended: WP1b SR names a "rollback amendment", and WP1b 21 dates an ADR amendment 2026-09-29 without naming the record in that sentence | Core `831a3271` | WP1a table F, CE, SR ("to D7"); WP1b 2 (59-60, 625), 18 (239), SR; WP4 scenario 2 (85; lines 1-90 read); WP6 2.4 (81-98), 3.5 (96-98), 4.5 (128-132); WP3 B6, 19 | Gate-then-mutate-with-rollback; #7300 as a residual "named, not closed"; accept as "the canonical precedent"; one predicate per command; merge bakes `approved` to `done` | Read |
| [`2026-09-29-1-closed-world-refuse-on-mixed-lanes.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-09-29-1-closed-world-refuse-on-mixed-lanes.md#L217) | Accepted, amended 2026-10-03 (#5569), with a follow-up of 2026-10-16 (WP1a 12); WP1a SR calls the follow-up "#5937" | Core `831a3271` | WP1a 12 (126, 217-229); WP3 B3 | Consolidate must refuse when a fully cancelled dependency lane cannot be read | Read |
| [`2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md#L55) | Accepted (WP1a CE; WP6 2.5). A draft, unmerged pull request #8017 would add an "Amendment 2026-12-07" (WP1b 26, summarised page) | Core `831a3271` | WP1a CE, SR (255-275); WP1b 28 (55-66), 34; WP6 2.5 and 5.2 (55-64), 3.1, 8.1; WP3 B9, SR (53 to 66) | The eight proof obligations for removal; none asks about continued need; the lane-tip recovery rules | Read (WP1a, WP1b, WP6); re-read (WP3) |
| [`2026-10-04-5-approval-stamp-bounds-the-approved-claim.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-10-04-5-approval-stamp-bounds-the-approved-claim.md#L238) | Accepted, frontmatter `status: Accepted`, with Amendment 2026-10-31 (WP1b 25; WP6 3.3). The same draft pull request #8017 would add an "Amendment 2026-12-07", not merged (WP1b 26) | Core `831a3271` | WP1b 24 (238), 25; WP6 3.3 (4) | The premise that `accept --mode pr` never runs `consolidate`; what review approved | Read |
| [`2026-04-03-2-review-approval-and-integration-completion-are-distinct.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-04-03-2-review-approval-and-integration-completion-are-distinct.md#L4) | Header `status: Superseded`; its own note says the core decision "remains in force" with one section superseded (WP6 2.3; WP3 B8) | Core `831a3271` | WP6 2.3 (4-11); WP3 B8 | Approval and integration are distinct | Read |
| [`2026-04-03-1-execution-lanes-own-worktrees-and-mission-branches.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-04-03-1-execution-lanes-own-worktrees-and-mission-branches.md#L219) | Status of the record itself not stated in the reports as a status line; WP6 8.2 calls it "the accepted record". It carries an amendment with status "Proposed (2026-11-06)", citing operator ruling 5 of epic #7276 (WP6 6.3) | Core `831a3271` | WP6 4.6 (237), 6.3 (219-241), 8.2 (76-78), OQ 3 | A proposed move to short-lived checkouts and long-lived lane branches; the review lock's proposed move; a lane-computation contract that the code contradicts | Read |
| [`2026-11-06-2-one-status-read-contract.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-06-2-one-status-read-contract.md#L4) | Accepted (WP6 2.2, 3.4) | Core `831a3271` | WP6 2.2 (4), 3.4 | Every status read goes through one door | Read |
| [`2026-11-06-4-coordination-branch-written-by-commit.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-06-4-coordination-branch-written-by-commit.md#L4) | Proposed (WP6 3.4) | Core `831a3271` | WP6 3.4 (4) | A limit on the adequacy reading of the status record | Read |
| [`2026-06-05-1-merge-publish-layer-boundary.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-06-05-1-merge-publish-layer-boundary.md#L4) | Accepted (WP6 1.2: "an accepted ADR") | Core `831a3271` | WP6 1.2 (4) | Remote-state inspection is confined to a publish layer | Read |
| [`2026-11-01-1-pull-requests-touch-no-shared-generated-files-and-land-through-a-merge-queue.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-01-1-pull-requests-touch-no-shared-generated-files-and-land-through-a-merge-queue.md#L4) | Accepted (WP6 9.1: "an accepted ADR") | Core `831a3271` | WP6 9.1 (4) | Pull requests land through a merge queue, outside Core | Read |
| ADR 2026-06-25-1 (no path given) | Proposed (WP6 SR) | Core `831a3271` | WP6 SR. No finding cites it | "Documented design and decision status" | Read |
| ADRs 2026-04-03-3; 2026-07-23-2; 2026-11-06-5; 2026-11-06-6; 2026-11-08-2 (no paths given) | Status not stated in the reports | Core `831a3271` | WP6 SR. No finding cites them | "Documented design and decision status" | Read |

### 2c. Core guides, specifications, changelog fragments, retrospective reports and engineering notes

All read at the baseline.

| Source | Revision or date | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|
| [`troubleshoot-merge.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/recovery/troubleshoot-merge.md#L34) | Core `831a3271` | WP1a 18 (34, 212), table F (34) | A clean dry run is not a proof of the real run; where cancelled work is mentioned in guides | Read (grep) |
| [`merge-mission.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/merge-mission.md#L166) | Core `831a3271` | WP1a SR; WP4 scenarios 2, 7, 8 and finding 14 (65, 166-186, 219) | Default squash landing; cleanup and retention flags; `IMPLEMENTATION_MISSING` and attestation | Read in parts (WP4); grep (WP1a) |
| [`recover-from-interrupted-merge.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/recovery/recover-from-interrupted-merge.md#L238) | Core `831a3271` | WP1b 15 (238-241), 16 (285), table G | A refusal "names its own repair"; what `--abort` promises about another writer's commit | Read |
| [`accept-and-merge.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/accept-and-merge.md#L30) | Core `831a3271` | WP4 scenario 2 (30-32, 188-203, 229-250) | Accept before consolidate; the legitimate reversed order; deferred invariants | Read |
| [`handle-dependencies.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/handle-dependencies.md#L53); `docs/guides/how-to/collaboration/parallel-development.md` | Core `831a3271` | WP4 scenario 1 and finding 14 (53); SR | A dependant's workspace has the upstream change "already present"; the parallel workflow | Read |
| [`README.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/recovery/README.md#L15); [`recovery-index.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/operations/recovery-index.md#L30) | Core `831a3271` | WP6 5.4 (15-17; 30-35), 8.3 (15-17) | Recovery knowledge in two homes; entries described as for "Spec Kitty 3.2" | Read; content not checked line by line (WP6 8.3) |
| [`execution-lanes.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/execution-lanes.md#L19) | Core `831a3271` | WP4 scenarios 1, 9 and finding 14 (19-21, 29, 62, 125, 129; lines 1-140 read); WP6 2.2 (63), 4.5 (68), 8.2 (129), 9.2 (67) | One worktree and branch per lane; landing order; one checkout helper; cleanup as consolidation's last step; attestation | Read |
| [`git-worktrees.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/git-worktrees.md#L266) | Core `831a3271` | WP4 finding 14 (266) | Rollback wording | Searched |
| [`orchestration.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/context/orchestration.md#L174) (Core's glossary); headings of `docs/context/*.md` | Core `831a3271` | WP2 7.8 (752), 12.1 (174 to 179), 12.3 (595) | Two senses of "lane"; three senses of "merge"; the origin freshness check; no heading for retirement of a lane or worktree | Read; the last by a search of headings only |
| [`spec.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/kitty-specs/lane-worktree-model-hardening-01M6QY1M/spec.md#L267) | Core `831a3271` | WP1a 13 (267, 401), SR (FR-030 to FR-036, SC-006); WP1b 24 (through WP1a) | The specified requirement for pr-mode acceptance to remove absorbed lanes early | Read |
| `kitty-ops/01M8KZHH9F1T27S28N9XDV2GBJ.jsonl`, `kitty-ops/01M8MA07ZZB51NNDP0K56Y232V.jsonl` | Core `831a3271` | WP1a SR. No finding cites them | "The governed Op records for the two fixes" | Read |
| [`7881-forecast-skips-canceled-lane.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7881-forecast-skips-canceled-lane.fixed.md) | Core `831a3271` | WP1a 10; WP4 scenario 11; WP6 SR | #7881 fixed and unreleased; a missing branch of any other lane still refuses | Read |
| [`7931.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7931.fixed.md) | Core `831a3271` | WP1a 19; WP4 scenario 2; WP6 4.1 (line 1) | #7931 before and after; unreleased | Read |
| [`7936.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7936.fixed.md) | Core `831a3271` | WP1a 11; WP6 8.4 (line 1) | #7936: the printed repair failed; fixed | Read |
| [`7941-pr-mode-canceled-lane-wording.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7941-pr-mode-canceled-lane-wording.fixed.md) | Core `831a3271` | WP1a 21; WP4 SR; WP6 SR | Accept and consolidate read different cancelled sets | Read |
| `docs/changelog/unreleased/7956-retained-coordination-reclaim.fixed.md`; `7300-...fixed.md` (name abbreviated in WP1b) | Core `831a3271` | WP1a 23; WP1b 5, SR; WP4 SR; WP6 SR | #7956 and #7300 fixed and unreleased | Read |
| [`4041-archive-reclaim.added.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/4041-archive-reclaim.added.md) | Core `831a3271` | WP4 scenarios 2, 8; WP6 9.3 (line 1) | `archive reclaim` as a later, separate act | Read |
| [`7747-lane-cleanup-landing-proof.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7747-lane-cleanup-landing-proof.fixed.md#L1) | Core `831a3271` | WP6 3.1 (1-2) | The removal scope needed repeated correction before the baseline (#7747, #7325) | Read |
| [`7887.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7887.fixed.md), [`7929.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7929.fixed.md) | Core `831a3271` | WP6 8.4 (7929, line 1); WP3 B2, B6, row #7887, SR | Cross-Mission status changes fixed; the gate judges status files only. WP3 CE also names a fragment for #7930 as re-read; its SR lists only these two | Read (WP6); re-read (WP3) |
| Changelog fragments 7346, 7599, 7664, 7979, 7980 (no file names given) | Core `831a3271` | WP6 SR. No finding cites them | "Incident history and remediation status" | Read |
| `pyproject.toml` | Core `831a3271` | WP1a 10, CE; WP1b 5 | Version reads `4.0.0rc9`; with the fragments under `unreleased/`, the basis for "unreleased" | Read |
| [`rulings-2026-11-29e.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/direction/rulings-2026-11-29e.md#L15); the directory by grep | Core `831a3271` | WP1a CE, SR | #7881 appears there only as a ruling to fix it | Read (grep) |
| [`02-essential-vs-accidental-complexity.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/02-essential-vs-accidental-complexity.md) | Core `831a3271` | WP5 3, 12, 15, 16, 18 | "It compounds"; "Not all of the complexity is accidental"; older generations not removed | Read |
| [`mechanisms/M7.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M7.md) | Core `831a3271` | WP5 3 (lines 16, 101), 16, CE | The consolidation assessor's reading; seven things any solution must handle; a count of strict `xfail` residuals | Read |
| [`challenge/steelman.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/challenge/steelman.md) | Core `831a3271` | WP5 12, 15 | Seven removals that would bring a recorded failure back; distributed cases | Read |
| [`21-consolidated-writeup.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md); [`19-dialectic-record.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/19-dialectic-record.md) (headings) | Core `831a3271` | WP5 3 (section 5.1), 18 (section 2.5), CE | Grades of the assessors' statements; "Nothing was run"; what the dialectic record argues | Read |
| [`tracker/TR-core-landing-summary.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/tracker/TR-core-landing-summary.md); [`tracker/TR-core-landing-deepening.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/tracker/TR-core-landing-deepening.md) | Core `831a3271` | WP5 13, 14 | Tracker evidence by class | Read |
| [`06-capability-dispositions.csv`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/06-capability-dispositions.csv#L34); README; 01 conclusion | Core `831a3271` | WP6 CE (34-41), SR | Core's recovery assessment gives several mechanisms a `remove` or `replace` disposition; reported as a conflicting source | Read (README, 01 conclusion, CSV rows) |
| [`hypothesis-assessment.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/wayfinder-reconnaissance/2026-11-28/synthesis/hypothesis-assessment.md); [`verdict-ledger.csv`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/wayfinder-reconnaissance/2026-11-28/evaluation/verdict-ledger.csv); pre-registration (first reconnaissance) | Core `831a3271` | WP5 2 (33-54, 82), link L5 (118) | H01 "Local fixes eroded orthogonality" ended inconclusive; the "refix" measure | Read |
| [`tracer-friction-recon/2026-09-26/README.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/tracer-friction-recon/2026-09-26/README.md) | Core `831a3271` | WP5 12, 17 | Process, environment and test causes; a retired failure class | Read |
| `docs/reports/test-sanitation/assertive-test-suite-sanitation-01KZME3P/final-report.md` | Core `831a3271` | WP5 SR. "not used in a finding" | Test-suite state in August 2026 | Read |
| [`2026-11-06-lane-worktree-friction-research.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/plans/engineering-notes/2026-11-06-lane-worktree-friction-research.md#L285) | Core `831a3271` | WP5 9 (sections 2.2, 2.4), 12, 14, 15, 16, 17 (section 3.3); WP6 CE (285-296), SR (summary, sections 3.3 to 3.5) | Fix shares; named regression chains; "No step owns removal"; the statement that `accept --mode pr` "does not tear down" | Read |
| `docs/plans/engineering-notes/2026-09-21-full-mission-driving-tactical-workarounds-field-report.md` | Core `831a3271` | WP5 SR | Workarounds L1 to L6; "no fix chain found in it" | Read |
| `docs/archive/plans/engineering-notes/2026-06-12-coordination-topology-stabilization.md:34, 48` | Core `831a3271` | WP5 1 | The only use of "treadmill" found ("ff-merge treadmill"), which is a different thing | Read (search) |

### 2d. Public issue and pull-request pages

Every page in this table was read on the web on 2026-12-07 through a tool
that returns a summary, not the page text. No page is quoted. No researcher
could check a summary against the page. WP2, WP3, WP4 and WP6 read no page.
"State" is the state a report gives, as of 2026-12-07 unless a date is given.

| Number | What it is | State, as a report states it | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|---|
| #7881 | Issue | Opened 2026-11-26. Closed twice early (once by a documentation pull request's closing keyword, once by pull request #7921), reopened each time; finally closed 2026-12-05 (WP1a 7, 10) | WP1a 7, 8, 10 | The original report; reproduction on `main` at `11bfb62`; an operator ruling; a later comment of 2026-12-04 giving a different cause | Summarised page |
| #7931 | Issue | Opened 2026-11-29; closed 2026-12-05 (WP1a 14, 19) | WP1a 14, 19 | The original report; found while landing the #7881 fix and deferred | Summarised page |
| #7941 | Pull request, not an issue (WP1a 20) | Merged 2026-12-05; closed #7931 and #7881 (WP1a 20) | WP1a 20, CE | It carried the #7931 fix; names a follow-up pull request #7994; lists what was not established; records follow-up issues #8009 to #8012 | Summarised page |
| #7956 | Issue, bot-filed "nightly suite red" report | Filed 2026-11-30 (WP1a 23). WP5 12: reported one day after the merge and closed the next day. State on 2026-12-07 not stated otherwise | WP1a 23; WP1b SR; WP5 row 1, SR | Ten tests of `archive reclaim` failed; a bisect named the #7300 fix (`a1b7dd5` in WP5) as the first bad commit | Summarised page |
| #7300 | Issue | Opened 2026-11-06; closed 2026-11-29 by pull request #7932 (WP1b 1) | WP1b 1; WP5 link L2, SR | The original report; not established how often a real concurrent writer hits the window; a resume refused the same commit | Summarised page |
| #7932 | Pull request | Merged 2026-11-29 (WP1b 1, 4: merged as `44205daa`; WP5 row 1) | WP1b 2, 14; WP5 row 1 | The stated guarantee; what was listed as not tested, including clearing a containment refusal by hand | Summarised page |
| #7935 | Issue | Open, kept "as a record" (WP1b 6); open on 2026-12-07 (WP5) | WP1b 6; WP5 row 4 | The per-version late-window proof covers only the status event log; no case found that breaks the guarantee | Summarised page |
| #7944 | Issue | Open (WP1b 6); open on 2026-12-07 (WP5); an item added on 2026-12-01 | WP1b 6; WP5 rows 5, 7 | A resume re-baselines its window; a coverage gap; a crash-window residual; the page says neither item is a regression of #7932 (WP5) | Summarised page |
| #7940 | Issue | Closed by pull request #7949 (WP1b 6) | WP1b 6 | The #7300 defect on the second entry point | Summarised page (WP1b). WP5 used commit `acf03045` and the #7959 page, not this page |
| #7959 | Pull request | Merged 2026-12-01 as `538f41cf` (WP1b 7; WP5 row 7) | WP1b 7; WP5 rows 1, 3, 7 | Fix for #7954, #7955, #7956; lists itself as caused by #7932; names later reads of #7930 and #7940 as contributors to #7954 | Summarised page |
| #8009 | Issue | Opened 2026-12-06, after the baseline; open (WP1b 22). An analysis and an operator ruling on the page are dated 2026-12-07 (WP1b 26) | WP1b 22, 26; WP5 row 11 | The report; the documented default sequence; "option B"; the ruling. WP1b could not confirm from the page that an "option A" was rejected | Summarised page |
| #8010 | Issue | Open; linked pull request #8014, state not shown (WP1b 27) | WP1b 27; WP5 row 12 | The author calls it speculative, with no reproduction; the page says it was already so before #7941 (WP5) | Summarised page |
| #8011 | Issue | Open; linked pull request #8013, state not shown (WP1b 27) | WP1b 27; WP5 row 13, 17 | A fully cancelled lane loses its lane-tip reference at cancel time | Summarised page |
| #8017 | Pull request, draft | Not merged (WP1b 23, 26) | WP1b 23, 26 | Implements the ruling; reports its end-to-end test failing on `origin/main` before the change; notes that the stored topology cannot tell the two landing mechanisms apart | Summarised page; not read as a diff |
| #7936 | Issue | Not stated. "The #7936 issue page was not read" (WP1a 11) | WP1a 11, table F; WP6 8.4 | Known only from the changelog fragment and commit `214e8116` | Page not read |
| #7921, #7994, #7949, #8013, #8014 | Pull requests named on other pages | #7921 closed #7881 once (WP1a 10); the relay says it was the forecast-only fix. #7994: a follow-up named on the #7941 page. #7949 closed #7940. #8013, #8014: state not shown | WP1a 10, 20; WP1b 6, 27; relay section 3 | Named only | Pages not read. #8013 and #8014 "were not read as diffs" (WP1b CE) |
| #8012 | Follow-up issue, named with #8009 to #8011 on the #7941 page | Opened after the baseline (WP1a CE). Nothing else stated | WP1a CE | Named only | Page not read |
| #7954, #7955 | Issues (nightly failures) | Fixed by pull request #7959 (WP1b 7) | WP1b 7, 32; WP5 rows 2, 3; relay section 1 | Known from the message of `538f41cf`, the #7959 page and the relay | Own pages not stated as read |
| #7887, #7929, #7930 | Issues (cross-Mission isolation) | Not stated | WP5 row 14; WP6 8.4; WP3 row; relay section 6 | Known from commit messages, changelog fragments and the relay | Pages not read |
| #7886, #7897, #7899, #7981, #7978, #7747, #7325 | Issues named in WP5's table and findings | Not stated | WP5 rows 15, 16, findings 14, 17; WP6 3.1 | Known from commit messages and changelog fragments | Pages not read |
| #4941, #5666, #5345, #7173, #4041, #5569, #5937, epic #7276; chains #4981, #5570, #6871, #7121 | Issues named inside Core's own documents | Not stated | WP5 9, 14, 15, 17; WP1a 12; WP6 6.3, 9.3 | Cited through the Core document that names them | Pages not read; WP5 could not trace the chains in the shallow history |

### 2e. Commits

Core commits, read with `git show` or `git log` inside the shallow history at
the baseline, unless the row says otherwise. Reports give few commit
subjects; "subject" is given only where a report quotes or describes one.

| Short sha | Date and subject, as a report gives it | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|
| `4b203b0d` | 2026-11-29. Message quoted in part: the branch "may be absent: never created, or removed by accept's cleanup" | WP1a 8, 9, 10; WP5 row 9, finding 7 (+15/-8) | Fix for #7881: the forecast applies the cancelled-lane predicate | Diff and message read (WP1a); `git show --numstat` (WP5) |
| `4fa8b433` | Not stated | WP1a 10 | Pins the #7881 fix; an ancestor of the baseline | Read |
| `214e8116` | 2026-11-29 | WP1a 11, table F; WP5 SR | Fix for #7936 | Read |
| `705ae3c6` | 2026-12-01. Message quoted in part: consolidate "refuses when its branch is gone, with a restore remedy that no longer worked" | WP1a 14, 17; WP5 row 10, finding 7 (+58/-10); WP6 CE | Fix for #7931: shared predicate and the kept lane | Read |
| `49462066`, `803d0450`, `cba8a4b0`, `2bcbdb97` | All 2026-12-05; subjects cite "(#7941)" | WP1a 20, 21, table F (`803d0450`); WP5 row 10, finding 7 (`803d0450` +5/-1) | Accept and consolidate made to read one cancelled set. Which pull request carried them was not verified (WP1a 20) | Read |
| `538f41cf` | 2026-11-30 (WP1a 23); merge of pull request #7959 on 2026-12-01 (WP1b 7; WP5). Message quoted in part by WP1a 23 and WP5 rows 2, 3 | WP1a 23; WP1b 7, 20; WP5 rows 1 to 3, 7, 8, finding 7 (+127/-2); relay (as a baseline) | Fix for #7956, #7954, #7955; a containment refusal now clears the landed-coordination reference | Message read (WP1a, WP1b, WP5); the `phase_teardown.py` diff read (WP1b); numstat (WP5) |
| `a1b7dd51`, `c788f45c` | Both 2026-11-29 | WP1b 4, table G; WP5 row 1, finding 7 (+115/-19; +305/-15), arrow R6 (`a1b7dd51` diff) | Fix for #7300 | Messages read (WP1b); `git show` with numstat (WP5) |
| `44205daa` | Merge of pull request #7932, 2026-11-29 | WP1b 4; relay section 1 ("`44205daa` and three earlier commits") | The #7300 fix as merged | Named (WP1b); relayed (relay) |
| `acf03045` | Not dated. Message quoted in part: "#7300 on the API path"; "a call that answered success: true can now refuse" | WP1b 6; WP5 row 6, link L4, finding 7 (+136/-28) | Fix for #7940 on the `orchestrator-api` entry point | Presence only (WP1b); `git show` (WP5) |
| `a1f1a5a5` | Not stated | WP5 finding 7 (+205/-14), SR | One of the fix commits whose added and removed source lines were counted | `git show --numstat` |
| `2236eb12`, `a1163f93` | 2026-11-29 | WP5 row 14. `a1163f93` is in the table and not in WP5's SR list | Fix for #7887: the scope of a refresh narrowed to the own Mission | `git show` |
| `a425eb0b` | Not dated. Quoted: "One authority for the own set"; calls #7929 "the #7887 shape, reached through a conflict" | WP5 row 14, finding 7 | #7929 as a further route to the #7887 defect | `git show` |
| `7cefef09` | Not dated. Quoted: "Test-only; the product's fail-closed behaviour is unchanged" | WP5 row 15 | #7897 and #7899 were test files returning a made-up commit id | `git show` |
| `72fce0de` | Not dated. Quoted: "It was not a hang" | WP5 14 | #7981 was a slow runner image | `git show` |
| `fcbbed95` | Not dated. Quoted: "a misleading ancestry error" | WP5 17 | #7978 replaced a misleading error | `git show` |
| `48a19ccb`, `c9c5a138`, `8fbf3d69`, `191bb436` | All 2026-12-05 | WP5 14. Only `191bb436` is in WP5's SR list | Four commits that repair fixtures and fakes after one feature | Read; method not stated for the three not in SR |
| `9b55c6a6` | Not stated | WP5 17. Not in WP5's SR list | A kept lane once printed a remedy that did not run | Not stated |
| `fe028491`, `2b940a68`, `3fda70a4` | Not stated | WP1a SR. No finding cites them | "What each fix changed, dates, order" | Read |
| `0339f4ab`, `906e8e23`, `2e54a71d`, `fdb5495b`, `48f8c80f`, `06866398` | Not stated | WP5 SR. No finding cites them by sha | "Kinds of change, cited issues, sizes, counts of finding 8" | `git show` |
| 13 fix commits for #7747 and #7325 | 2026-11-23 to 24; subjects include "Tier R confirm" and "review cycle 1"; shas not given | WP5 row 16 | Lane cleanup after a squash landing, corrected in review before landing | `git log` |
| `git log --format=%s` over the 400 available commits | 2026-11-20 to 2026-12-05 | WP5 8 | Counts of commits whose subject begins `fix`, by directory | Read-only `git` |
| `git log -S` on `def pr_mode_lane_cleanup` (WP1a); on three identifiers (WP6) | Within the shallow history | WP1a 13; WP6 CE, SR | The pr-mode cleanup function was introduced on 2026-11-23 (WP1a); present by 2026-11-23 (WP6) | Read-only `git` |
| `d7daaf3f`, `5b8f2318` | Not stated | Relay | Baselines of the relayed investigation (section 1) | Relayed; not examined by any researcher |
| `11bfb62` | Not stated | WP1a 7 | The commit on `main` at which the #7881 page reports a reproduction | Named on a summarised page; not examined |
| Wayfinder `2f7fa1e` | Not stated | WP2 scope | The commit the research branch was stacked on | Named |

### 2f. Probes run

Both scripts are WP1b's. WP1b 9 gives their location as a scratch directory
on the research machine; the [README](./README.md) says the scripts and
outputs are kept under [`./probes/wp1b/`](./probes/wp1b/). They ran against
the baseline source on 2026-12-07, in throwaway pytest repositories that were
deleted. WP1b states one fixture and one file kind (`tasks/WP01-work.md`)
for all of them. The output file names are those in `./probes/wp1b/out/`;
their match to each sequence is taken from the header lines of those files.

| Script | What was run | Revision | Outcome, as WP1b states it | Fixtures | WP1b finding |
|---|---|---|---|---|---|
| [`probe_d1d2.py`](./probes/wp1b/probe_d1d2.py); also the first step of `probe_counterfactual.py` | First `consolidate` on the fixture of the baseline's own #7300 test: a planning file changed on the target and, by another writer, on the coordination branch during the run | Core `831a3271` | Containment refusal, exit 1, branch kept; reproduced six times. The original loss at exit 0 was not reproduced | One | 5, 9, CE |
| `probe_d1d2.py` (output `out/s1.txt`) | Hand merge on the target, committed; then `--resume` | Core `831a3271` | Exit 1 with `COORD_LATE_PROJECTION_REFUSED`, from the late window | One | 11 |
| `probe_d1d2.py` (output `out/s2.txt`) | `git revert` of the foreign commit in the coordination worktree; then `--resume` | Core `831a3271` | Exit 1 with the same code, from the late window | One | 11 |
| `probe_d1d2.py` (output `out/s3.txt`) | `--abort` straight after the refusal | Core `831a3271` | Exit 1, nothing changed | One | 11 |
| `probe_d1d2.py` (output `out/s5.txt`) | Target's copy made byte-identical to the coordination branch's copy and committed; then `--resume` | Core `831a3271` | Exit 0; the triple removed. A recovery the refusal text does not name | One | 12 |
| `probe_d1d2.py` (output `out/s4.txt`) | The change committed on the target by hand (the remedy's first step); then `--abort` | Core `831a3271` | Exit 1; target "NOT restored"; coordination branch "restored"; afterwards no reference contained the foreign commit; the object existed and the branch reflog showed it | One; one sequence | 17 |
| [`probe_counterfactual.py`](./probes/wp1b/probe_counterfactual.py) (outputs `out/s6.txt`, `out/s6_before.txt`) | The same sequence with only the deletion of the landed-coordination reference disabled in the first run, by patching one function | Core `831a3271`, patched in the probe; the commit before `538f41cf` was not run | After the abort the foreign commit was still contained in the landed-coordination reference | One | 20, CE |

### 2g. Tests run by researchers

| Test | Revision | Run by | Outcome | Used as evidence for |
|---|---|---|---|---|
| `tests/consolidation/test_forecast_canceled_lane_branch_7881.py` | Core `831a3271` | WP1a 10, with the repository's own virtual environment | Passed | #7881 not reachable at baseline for a fully cancelled lane |
| `tests/acceptance/test_pr_mode_lane_cleanup.py`, `tests/consolidation/test_canceled_dependency_lane_ids.py` | Core `831a3271` | WP1a 19, 21 | All passed; 22 tests in total with the file above. Includes `test_pr_mode_keeps_canceled_lane_a_live_lane_depends_on` and the test at `test_pr_mode_lane_cleanup.py:232` | #7931 not reachable through `accept --mode pr` at baseline; #7941: the two sides read one source |
| `test_a_resume_after_the_containment_refusal_still_refuses_with_the_branch_kept` in `tests/terminus/test_7300_pre_landing_foreign_commit.py` | Core `831a3271` | WP1b 5 | Passed | #7300's original behaviour not reachable at baseline in the tested shape |
| No test run | Not applicable | WP2, WP3, WP4, WP5, WP6 (each says nothing was run, or read and not run) | Not applicable | Their statements about status at baseline rest on reading, on commit ancestry, or on WP1a's and WP1b's runs |

### 2h. Relayed, unpublished material

None of this can be checked by a reader. The researchers did not read the
reports behind it. The relay's writer marked each item OBS (read or run by
them), INF (inferred) or HYP (hypothesis).

| Source | Revision or date | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|
| The relay as a whole: [relayed findings](./relayed-release-assurance-findings.md), a paraphrase of unpublished reports L0, L1, L2, a release-cut plan and a checklist | Relayed 2026-12-07; baselines `d7daaf3f`, `5b8f2318`, `538f41cf` | WP5 1, row 8, 11, 12, 13, CE, SR; WP3 throughout, marked "relayed" | See the rows below | Relayed |
| Guarantees G1, G2, G4, defined in L1 | `5b8f2318` | WP3 B2, row #7887, row "Relay-only cases" | G4 as the only statement of a cross-Mission guarantee | Relayed |
| Section 1: #7300 before its fix (OBS at `d7daaf3f`); the fix; seven tests that reproduced the loss on pre-fix code; #7935 (OBS, open at `538f41cf`) | `d7daaf3f`, `538f41cf` | WP3 row #7300 (the relay's view of the hypothesis) | A second account of #7300 | Relayed |
| Section 1: "D1" (OBS at `5b8f2318` and `538f41cf`) and "D2" (OBS); corrected text and a smallest fix only prototyped | `5b8f2318`, `538f41cf` | WP5 row 8, CE; WP3 22 | The definitions behind the labels; the link from the #7956 fix to "D2" | Relayed. WP1b verified two behaviours it labels D1 and D2 itself, and did not verify that they match these definitions |
| Section 1: #7954, #7955, #7956 (OBS): #7955 a fixture problem, #7954 no behaviour change | `538f41cf` | WP5 12, 13 (in general terms) | Classification of the three nightly failures | Relayed |
| Section 3: #7881, #7931, #7941 (OBS), including reproduction of #7931 at `5b8f2318` and `538f41cf` and residuals of #7941 | `d7daaf3f`, `5b8f2318`, `538f41cf`, "an earlier head and then a rebased draft" of #7941 | WP3 row #7931 second guarantee (relay section 6) | A second account of the cancelled-lane incidents | Relayed |
| Section 4: the destructive-operation guard asks one question; the table of deleters per artefact; five cases "retired while still needed"; six inferred cases; the upgrade command | `538f41cf` unless marked | WP3 B5, B7, B9, 19, 22, row "Relay-only cases" | Which deletions pass through the guard; bookkeeping references deleted unconditionally; relay-only cases | Relayed |
| Section 5: the writer's counts on the "repair treadmill" (28 chains, 22 in November; backlog 108 opened, 100 closed; source growth; amendment headings 3 to 25; severity intake 31, 14, 2; nightly failure classes; quality-assurance intake 119 to 38) | 2026-10-06 to the `538f41cf` baseline | WP5 1, 12, 13, CE, OQ 1, 4 | For and against the treadmill hypothesis; a confound the writer names | Relayed; "this dossier did not recount them" |
| Section 6: the writer's view of the lifetime hypothesis (INF throughout); #7887 as the strongest counterexample; a narrower formulation (HYP) | Not stated | WP5 11; WP3 20, 21, 25, 26, rows #7300, #7940, #7887 | Where the relay's evidence supports the hypothesis and where it does not | Relayed |
| The unpublished reports themselves ("Operation Legacy": L0, L1, L2, release-cut plan, release checklist) | Not in any repository | None | Nothing directly | Not read by any researcher |
| Leads and facts given by the coordinator to WP1b: the leads for "D1" and "D2"; the latest tag reported as `v4.0.0rc8`; that a ruling on #8009 was awaited | Not stated | WP1b 5, 15, 21, 26 | What to test; the release tag | Relayed by the coordinator; the tag was not verified (the clone has no tags) |

### 2i. Wayfinder pages

Wayfinder was read at its working tree on 2026-12-07 (branch names in
section 1). Sibling reports read by other reports are in section 6.

| Source | Revision or date | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|
| [The commission](https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md) | Working tree | WP1a SR (sections 3 to 5); WP2 SR (DA-08, DA-10, DA-12, DA-20); WP3 SR (section 2, DA-08, DA-10, DA-12, DA-14, DA-17, DA-18, DA-20, DA-21; sections 4, 5); WP4 SR (hypothesis, WP4, DA-10, DA-20); WP5 SR (sections 3 to 5, 7); WP6 SR (DA-21; sections 3 to 9). WP1b SR does not list it | Objective, hypothesis, work packages, the Architect's directions (each "a direction, not an accepted decision record") | Read |
| [Common brief](./researcher-common-brief.md) | Working tree | WP1a, WP2, WP3, WP4, WP5, WP6 SR. WP1b SR does not list it | Labels, constraints, format | Read |
| [The Architect's supporting material](https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-notes-2026-12-07-independent-lives-supporting-material.md) | Working tree | WP3 scope, B2, B6, B7, 3, 11, 23, 29 | The vertical; control flow and dependency structure; evidence applicability; the warning against a worktree manager | Read (WP3 only) |
| [Glossary](https://github.com/open-kitty/wayfinder/blob/main/docs/context/glossary.md) | Working tree | WP2 3.1, 5.4, 7.7, 8.4, 10.3, 11.2; WP3 B6, B7, SR | Evidence, Outcome, Fulfilment; exploratory Workspace, Contribution, Consolidation | Read |
| [Coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md) | Working tree | WP2 7.7 | "evidence validity" among open contract questions | Read |
| [Operational coordination](https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/operational-coordination.md) | Working tree | WP2 5.4, 11.3 | The safety example; "Dependencies between units of work" | Read |
| [Collaborative execution](https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/collaborative-execution.md) | Working tree | WP2 6.5, 8.4; WP4 CE | "Take it on, or decline explicitly"; the status of the term "contribution" | Read (WP2); searched, not read in full (WP4) |
| [Work context](https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/work-context.md) | Working tree | WP2 9.8, 11.2 | "Decisions it concerns: none identified"; responsibilities | Read |
| [Operational awareness](https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/operational-awareness.md) | Working tree | WP2 SR. No finding cites it | What the candidate domains say | Read |
| [Interaction semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/interaction-semantics.md) | Working tree | WP2 7.7; WP3 1, B1, B2, B8, B11, 33 | The eight interactions (candidates); what is "not stated in any source" | Read (WP3); in part by keyword search (WP2) |
| [Questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md), [organisational domain](https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/organisational-domain.md) (boundaries), [collaboration catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/collaboration-catalogue.md) (rows X-07, X-08, X-21, X-23) | Working tree | WP2 6.5, 9.8, SR | Standing of assignment, fulfilment and availability | Read in part by keyword search |

### 2j. External references and material with no source

| Source | Revision or date | Used by (report and finding) | Used as evidence for | How examined |
|---|---|---|---|---|
| The Architect's systems-thinking reference | Web, 2026-12-07 | WP5 scope, SR | The concepts it names; it defines no diagram notation | Summarised page |
| Illustrations from construction, publishing, laboratory research, procurement and clinical work | None | WP2 findings 3 to 11; relied on by WP3 where it says "unsourced illustrations" | The pair table, the relationships, the conditions of applicability | "drawn from general knowledge of those practices and not from cited sources"; no practitioner, standard or contract form consulted |
| Scenarios 3 to 11 of WP4 | None | WP4 findings 3 to 15; relied on by WP3 where it says "constructed" | Verdicts on the hypothesis; the table of Git-specific guarantees | Constructed by the researcher; "no source" |

## 3. How each incident was verified

One row per incident per report that speaks to it. Where reports differ on a
status or a cause, the rows stand side by side and nothing is resolved here.
"Baseline" is Core `831a3271`.

| Incident or defect | Report | Observed at (revision) | Status at the baseline, as that report states it | Verified how | Cause or classification, as that report states it |
|---|---|---|---|---|---|
| #7300 | WP1b 1 to 8 | Original: summarised page; revision not stated | Fixed on `main` (`a1b7dd51`, `c788f45c`; pull request #7932 merged as `44205daa`); unreleased; "not reachable at baseline in the tested shape" | Code read at baseline; one unit test run, passed; probe run in one fixture (containment refusal six times). Original loss not reproduced | Interaction-related: an unstated assumption of exclusive access; "a time-of-check to time-of-use gap"; mostly counterevidence to the hypothesis (WP1b 29) |
| #7300 | Relay section 1 | Code at `d7daaf3f` (OBS) | Not stated: the writer did not look at `main` after `538f41cf`. Fix: pull request #7932, merged 2026-11-29 ("`44205daa` and three earlier commits") | Relayed only. The writer reports seven tests that reproduced the loss on the pre-fix code | INF: it assumed no concurrent writer. Section 6 counts it, with "D2", as support for the lifetime hypothesis |
| #7300 | WP5 row 1, 15, link L2 | Summarised page; commits within the shallow history | Fixed on `main` at baseline by the commits named | By reading commits, not by running tests | A distributed-consistency case: "These failures need no entanglement" (WP5 15) |
| "D1" | WP1b 9 to 15 | Core `831a3271` | Open on `main` at baseline | Probe run in one fixture, one file kind; code read at baseline. Whether it matches the unpublished definition: not verified | Local: wrong help text over an untested path; two checks in one teardown disagree |
| "D1" | Relay section 1 | `5b8f2318` and `538f41cf` (OBS) | Unknown to the writer; a corrected text "was only prototyped" | Relayed only | The containment refusal "cannot be cleared by either recovery it prints" |
| "D2" | WP1b 16 to 21, 31 | Core `831a3271` | Open on `main` at baseline | Probe run in one fixture, one sequence; a second run with one function patched. The commit before `538f41cf` was not run. The automatic rollback of a failed first run was not probed | Interaction-related. The restore rule tests tip equality and "predates both" fixes; #7932 created the refusal that leads to the sequence; #7956 "removed the incidental safety net" |
| "D2" | Relay section 1 | `5b8f2318`; then `538f41cf` (OBS) | Unknown to the writer; a smallest fix "was prototyped" | Relayed only | At `5b8f2318` the commit survived under a bookkeeping reference; after the #7956 fix it is reachable from no reference. INF: the rollback assumes every move after its snapshot is the run's own or safe to overwrite |
| "D2" | WP5 row 8, CE | Not observed by WP5 | Not stated | Relayed only; "the consequence I did not verify". WP5 says the lead "appears only in the relayed findings" | Listed as a later issue attributable to the #7956 fix, attribution "R" (relayed only) |
| #7881 | WP1a 7 to 10, 25 | Summarised page: reproduced on `main` at `11bfb62` | Fixed by `4b203b0d`, pinned by `4fa8b433`; unreleased; "not reachable at baseline" for a fully cancelled lane | Code read at baseline; unit test file run, passed. No defect reproduced at a pre-fix commit | Local, with an interaction as its trigger. On the missing branch: the page attributes it to `accept`'s cleanup; a later comment says the lanes were never created; WP1a holds the likelier cause is that the branch never existed and calls the question unresolved |
| #7881 | Relay section 3 | `d7daaf3f`; `5b8f2318` (OBS) | Not stated | Relayed only | At `d7daaf3f` the fix was to the forecast only (pull request #7921) and the one real-run test faked `accept`; at `5b8f2318` a real `accept` then `consolidate` on that shape exits successfully |
| #7881 | WP3 row #7881 | Second-hand (WP1a) | "Fixed, unreleased; test run by WP1a passed" | Not verified by WP3 | "The absent branch was never created (WP1a 8)", stated without WP1a's "likelier" and "unresolved" |
| #7881 | WP5 row 9; WP4 scenario 11; WP6 SR | Commits (WP5); changelog fragment (WP4, WP6) | Fixed at baseline (WP5) | By reading commits (WP5); changelog read only (WP4, WP6) | An ordinary defect: one predicate missing from one of about ten consumers (WP5 13) |
| #7936 | WP1a 11, table F | Changelog fragment; commit `214e8116` | Fixed (`214e8116`), unreleased | Code read at baseline. Issue page not read; tests not run | A validation rule that did not consider one status |
| #7936 | WP6 8.4 | Changelog fragment | "Fixed at baseline per the changelog" | "not re-verified by running" | An ordinary implementation defect |
| #7931 | WP1a 12 to 19, 26 | Summarised page; fix commit `705ae3c6` | Fixed for `accept --mode pr` (`705ae3c6`), unreleased; "not reachable at baseline" for the statuses as they stand when `accept` runs. The refusal text is unchanged at baseline | Code read at baseline; unit tests run, passed; end-to-end test not run | Interaction-related. On the recovery reference: the page says `accept` deleted the lane-tip reference; WP1a 16 says it was normally already cleared by the terminal-transition hook |
| #7931 | Relay section 3 | `5b8f2318` and `538f41cf` (OBS, reproduced) | Not stated | Relayed only | Root cause: the lane-tip reference is already cleared when the lane's own work packages become terminal. Default `accept` behaves like pull-request mode whenever any remote exists |
| #7931 | WP6 4.1 | Changelog fragment | Historical defect; at baseline the lane is kept | "verified by reading" two lines and the presence of two test files. Nothing run | A disposition decision directly ending an environment and a branch a later operation reads. The changelog text it quotes says the cleanup was "deleting its branch and lane-tip ref" |
| #7931 | WP4 scenario 2, CE; WP5 row 10 | Changelog and docstring (WP4); commits (WP5) | Now keeps the lane (WP4); fixed at baseline (WP5) | "not verified by execution" (WP4); by reading commits (WP5) | An acceptance that also retired a resource a later incorporation needed (WP4); demonstrated instance of link L1 (WP5) |
| #7941 | WP1a 20 to 22, 27 | Summarised page; four commits of 2026-12-05 | Fixed (`803d0450`), unreleased | Code read at baseline; unit test run, passed. Which pull request carried the four commits: not verified | Local consequence of the #7931 fix: a shared rule with two inputs. WP1a notes it is a pull request, not an issue |
| #7941 | Relay section 3 | "an earlier head and then a rebased draft" (OBS) | Not stated | Relayed only | It keeps such a lane; four residuals listed by the writer |
| #7956 | WP1a 23, 24, 27 | Summarised page; commit `538f41cf` | Fixed (`538f41cf`), unreleased | "by reading the commit only"; tests not run | Interaction-related regression, resolved; a bisect named the #7300 fix |
| #7956 | WP1b 7, 20, 32 | Commit message of `538f41cf`; code at baseline | Fixed on `main`; unreleased | Commit message and one diff read; the effect of the fix on "D2" shown by the patched probe | Caused by #7932 "through shared state between operations" |
| #7956 | WP5 row 1; relay section 1 | Summarised pages and `538f41cf` (WP5); `538f41cf` (relay, OBS) | Fixed at baseline (WP5); not stated (relay) | By reading commits (WP5); relayed (relay) | The one product regression caused by a fix and proven by bisect (WP5 5). A behaviour fix with the "D2" side effect (relay) |
| #7954, #7955 | WP1b 7, 32; WP5 rows 2, 3; relay section 1 | Commit message of `538f41cf`; summarised #7959 page | Fixed with #7956 | Read only | Ordinary: a process-count ceiling and a test stub (WP1b). #7955 a test defect; #7954 a budget overrun, 506 against 500 (WP5). #7955 fixture-only, which the writer's earlier report had wrongly called a product regression; #7954 changed no behaviour (relay) |
| #8009 | WP1b 22 to 28, 33 | Summarised page (opened 2026-12-06, after the baseline); code at baseline | "open on `main` at `831a3271`"; fix in draft pull request #8017, not merged | Code read at baseline only; the sequence was not run. The draft pull request's page reports its end-to-end test failing on `origin/main` | Interaction-related, with an unreconciled contract behind it |
| #8009 | WP6 7.3 | Not found in the Core checkout | Cannot be judged from Core alone | "not verified at baseline" | Not stated |
| #8009 | WP5 row 11, section F; WP4 scenario 2; WP1a CE, OQ 1; relay | Summarised page (WP5); not read (WP4); named on the #7941 page (WP1a); not investigated (relay) | "not verified at baseline by me" (WP5) | Summarised page only (WP5); not verified (WP4, WP1a, relay) | A pre-existing gap found while landing #7941, not caused by it (WP5) |
| #8010 | WP1b 27, table G | Summarised page; code at baseline | Open; rule present in code; removal not reproduced | Code read at baseline; not run. The author calls it speculative | Prune treats pr-mode acceptance as release |
| #8010 | WP1a CE, OQ 2; relay section 3; WP5 row 12; WP3 7 | Code at baseline (WP1a, WP3); INF (relay); summarised page (WP5) | "not verified" whether prune can remove a held lane (WP1a) | Code read: prune does not read the held set (WP1a); rule re-read (WP3); relayed inference; summarised page (WP5) | The page says this was already so before #7941 (WP5) |
| #8011 | WP1b 27, table G | Summarised page; code at baseline | Open; clearing hook present in code | Code read at baseline; not run | The lane-tip reference is cleared when all the lane's work packages are terminal |
| #8011 | WP1a 4, 16; relay section 3; WP5 row 13 | Code and a test header at baseline (WP1a, which does not use the number); OBS (relay); summarised page (WP5) | The refusal text is the same at baseline (WP1a table F) | Code read (WP1a); relayed; summarised page | Existing behaviour of the cancel hook; it corrects a premise of #7931 (WP5) |
| #7935 | WP1b 6; WP5 row 4; relay section 1 | Summarised page; `538f41cf` (relay) | Open on 2026-12-07 (pages). Open at `538f41cf` (relay) | Summarised page only; relayed. Not verified at baseline | A recorded limit of the fix's scope; no failure reported |
| #7944 | WP1b 6; WP5 rows 5, 7 | Summarised page | Open on 2026-12-07 | Summarised page only. The relay did not investigate it | The page says neither item is a regression introduced by #7932 (WP5) |
| #7940 | WP1b 6 | Summarised page | Closed by pull request #7949 | "Not re-verified in code here beyond the presence of commit `acf03045`" | The same defect on the second entry point |
| #7940 | WP5 row 6; WP3 row #7940 | Commit `acf03045` | "Not verified at baseline" (WP3) | Commit read (WP5) | Not caused by the fix: a second implementation of landing that the fix did not cover (WP5) |
| #7887, #7929, #7930 (cross-Mission isolation) | WP5 row 14 | Commits `2236eb12`, `a1163f93`, `a425eb0b` | Fixed on `main` at baseline | By reading commits | One defect with several routes; further routes not caused by the fix |
| #7887, #7929, #7930 | WP6 8.4 | Changelog fragment `7929.fixed.md` | "Fixed at baseline per the changelog" | "not re-verified by running" | Ordinary implementation defects, local to one mechanism |
| #7887, #7929, #7930 | Relay section 6 | Residuals under G4 at `538f41cf` | Not stated | Relayed only | "a defect of scoping by ownership"; "not a lifetime problem"; the writer's strongest counterexample |
| #7887, #7929, #7930 | WP3 B2, B6, row | Changelog fragments re-read at baseline | "Fixed per changelog fragments"; the gate judges status files only | Re-read; "not run by anyone" | Reports the three classifications above |
| #7886, #7897, #7899 | WP5 row 15 | Commit `7cefef09` | Not stated | Commit read | Test-only |
| #7747, #7325 | WP5 row 16; WP6 3.1 | 13 fix commits, 2026-11-23 to 24; a changelog fragment | Not stated | `git log` (WP5); changelog read (WP6) | Corrected in review before landing; no later issue found that names it as cause |
| #7981, #7978 | WP5 14, 17 | Commits `72fce0de`, `fcbbed95` | Not stated | Commits read | A slow runner image; a misleading error replaced |
| Relay-only cases: the orchestrator interface deleting a branch without recording the landing; an abort clearing the consolidation record; the upgrade command committing on the checked-out branch | Relay section 4; WP3 row | `538f41cf` (OBS) | Not stated | Relayed only; "not verified by any researcher" (WP3) | "Retired while still needed" (relay) |
| Status doctor's orphan advice (a raw `git worktree remove`) | WP6 8.1 | Core `831a3271` | Present at baseline | Code read; not run | A guidance defect |
| Lane ADR contract contradicted by the code | WP6 8.2 | Core `831a3271` | Present at baseline | Record and code read | A documentation defect; conflicting sources |
| Recovery hub entries described as for "Spec Kitty 3.2" | WP6 8.3 | Core `831a3271` | Not stated | "Not verified"; content not checked line by line | Possibly stale guidance |
| #4941, #5666, #5345, #7173; chains #4981, #5570, #6871, #7121 | WP5 9, 14, 15, 17 | Core's own documents; they predate the checkout's history | Not stated | Not verified; cited through Core documents | As those documents state |

## 4. Claims that rest on a single kind of evidence

Taken from the reports' own limits and labels. The claims are not judged
here.

### 4a. Resting only on the relayed findings

| Claim | Where it appears | What the reports say about its basis |
|---|---|---|
| The three guarantees G1, G2 and G4 | Relay; WP3 B2, row #7887 | "that investigation's working guarantees"; not Wayfinder expectations. G4 was "not stated in Core before the incident so far as any report found" |
| Which deletions pass through the destructive-operation guard (the table of deleters), and that bookkeeping references are deleted unconditionally | Relay section 4; WP3 B9, 19 | OBS at `538f41cf` by the relay's writer; marked "relayed" in WP3 |
| The three relay-only "retired while still needed" cases and the six inferred cases | Relay section 4; WP3 row "Relay-only cases", B5, B7 | "not verified by any researcher"; two of the cited items are INF in the relay |
| The counts on the treadmill: 28 chains (22 in November), backlog, source growth, amendment headings 3 to 25, severity intake, the nightly failure classes, the quality-assurance intake | Relay section 5; WP5 12, 13, CE | "this dossier did not recount them"; "I could not recount it" (WP5). The writer calls the chain count an upper bound |
| That extending the guard to bookkeeping references would fix neither #7931 nor "D2" | Relay section 4; WP3 22 | INF by the relay's writer |
| That #7887 with its follow-ups is "not a lifetime problem" but a defect of scoping by ownership | Relay section 6; WP3 20, 26, row #7887 | INF by the relay's writer; WP3: "no report disputes that". WP5 and WP6 classify the case from commits and a changelog fragment, in different words |
| "D1" and "D2" as observed at `5b8f2318` and `538f41cf`, and the state of "D2" before the #7956 fix (commit kept under a bookkeeping reference) | Relay section 1 | WP1b verified behaviours at the baseline only, and by a patch for the earlier state |
| That the #7956 fix worsened a `consolidate --abort` problem, as WP5 holds it | WP5 row 8, CE | "appears only in the relayed findings"; attribution "R". WP1b 20 reports a patched probe on the same point; WP5 does not list WP1b among its sources |
| Behaviour before the fixes: #7300 reproduced by seven tests on pre-fix code; #7931 reproduced at `5b8f2318` and `538f41cf`; #7881's first fix being forecast-only at `d7daaf3f` | Relay sections 1, 3 | No researcher reproduced a defect at a pre-fix commit (WP1a CE; WP5 scope) |
| The residuals of #7941 the writer lists, and that upgrade commits are attributed to a contribution's reviewed content | Relay sections 3, 4, 6; WP3 B5 | Relayed; one residual is marked INF |

### 4b. Resting only on a summarised issue or pull-request page

| Claim | Where it appears | What the reports say about its basis |
|---|---|---|
| The original accounts, opening and closing dates and reopening history of #7881, #7931, #7300 and #7956 | WP1a 7, 10, 14, 19, 23; WP1b 1 | "I could not quote them and could not check the summaries against the page text" |
| That #7881 was reproduced on `main` at `11bfb62`, and the later comment of 2026-12-04 that the lanes were never created | WP1a 7, 8 | Summarised page; the consuming repository was not available |
| That a bisect named the #7300 fix as the first bad commit for #7956 | WP1a 23; WP5 row 1 | Summarised page; the commit message of `538f41cf` describes the mechanism |
| That #7941 merged on 2026-12-05, closed #7931 and #7881, named follow-up #7994 and recorded #8009 to #8012 | WP1a 20, CE | Summarised page |
| That #8009 exists, is open, and carries an analysis and an operator ruling of 2026-12-07 ("option B") | WP1b 22, 26, 28; WP3 B4, B8, 8 | Summarised page. #8009 was not found in the Core checkout (WP4, WP6) |
| That draft pull request #8017's end-to-end test fails on `origin/main`, and that it adds amendments to two ADRs | WP1b 23, 26 | Summarised page; not merged; not read as a diff |
| That #8010 is speculative with no reproduction and predates #7941; that #8011 is open | WP1b 27; WP5 rows 12, 13 | Summarised pages; the related code was read |
| That #7935 and #7944 are open, what they record, and that #7944 says it is not a regression of #7932 | WP1b 6; WP5 rows 4, 5 | Summarised pages; not verified at baseline |
| That #7940 was closed by pull request #7949 | WP1b 6 | Summarised page; presence of `acf03045` only |
| That clearing a containment refusal by hand was listed as not tested on the #7932 page | WP1b 14 | Summarised page; WP1b also found no such test at baseline |
| That pull request #7959 lists itself as caused by #7932 and names later reads of #7930 and #7940 | WP5 rows 1, 3 | Summarised page |
| The "against attribution" readings: that #7931, #8009, #8010 and #8011 were found during fix work and existed before | WP5 rows 9, 11 to 13, finding 5; WP1b 32 | Pages, summarised; for #7931 also WP1a 14, itself from a summarised page |

### 4c. Resting on a single probe fixture

| Claim | Where it appears | What the reports say about its basis |
|---|---|---|
| "D1": neither recovery the containment refusal names clears it; a recovery it does not name does | WP1b 11, 12, 15; WP3 B10, row "D1" | "each shown in one fixture, with one file kind and one sequence". Not tested: a `meta.json` change, a status event, a hand merge that makes both copies equal on the coordination side |
| "D2": `consolidate --abort` can leave another writer's coordination commit reachable only from the reflog | WP1b 17, 21; WP3 B6, row "D2" | "verified by running, in one sequence that starts from the containment refusal". The automatic rollback of a failed first run was not probed |
| That the #7956 fix removed the reference that had kept the commit reachable | WP1b 20, 21, 31, 32 | "made by patching one function in the first run at baseline. I did not run the commit before `538f41cf`" |
| That the original #7300 loss is not reachable at baseline | WP1b 5, CE | "in the tested shape": one unit test and the same fixture |

### 4d. Resting on a document of Core's that was not checked against code

| Claim | Where it appears | What the reports say about its basis |
|---|---|---|
| That the fixes are unreleased | WP1a 10, 19, 23; WP1b 5 | Rests on fragments being under `docs/changelog/unreleased/` and on `pyproject.toml`; "the shallow clone has no tags to check against" |
| The operator ruling of 2026-11-29 and the guarantee it states for #7931 | WP1a 18; WP3 B4 | Read in a test header; the end-to-end test was not run |
| #7936: what failed and that it is fixed | WP1a 11; WP6 8.4 | Changelog fragment and one commit; page not read; tests not run |
| Incident descriptions in WP6 and WP4 (#7931, #7881, #7887, #7929, #7747, #7325) | WP6 3.1, 4.1, 8.4; WP4 scenarios 2, 11 | "incident descriptions come from changelog fragments" (WP6 CE); nothing run (WP4 CE) |
| The intended workflow of scenarios 1 and 2 | WP4 findings 1, 2 | Read in guides, one ADR, changelog fragments and two source modules; "may not be the workflow the commission meant" |
| H01 ended inconclusive; "corrective commits touch fewer components" | WP5 2, 4 | Core's reconnaissance reports; a period "this checkout cannot see" |
| "It compounds"; five landing ADRs carry 41 amendment headings; "Each fix added a rule and named a new residual" | WP5 3 | Core's recovery assessment; graded *relayed* or *estimate* there; "Nothing was run" |
| Seven removals would bring a recorded failure back; distributed cases survive any design that shares the record through Git | WP5 12, 15 | Core's steelman and assessment documents |
| Fix shares (67.8% against a 65.3% baseline); the regression chains #4981, #5570, #6871, #7121; the lane family as a quarter to a third of friction | WP5 9, 16 | Core's friction research; "I rely on Core's documents for them and did not verify their counts" |
| Review squads caught defects per-work-package review missed; a failure family went away with a retirement; the ten biggest clusters are process- or environment-shaped | WP5 12, 17 | Core's tracer friction recon |
| M7's count of 18 strict `xfail` residuals | WP5 CE | "a one-line `grep` at baseline finds 5, and I did not reconcile the two methods" |
| That several mechanisms carry a `remove` or `replace` disposition in Core's recovery assessment | WP6 CE; WP3 CE | Reported as a conflicting source, on a different premise; not adopted |
| Statuses and contents of the decision records in section 2b | WP1a, WP1b, WP4, WP6 | Read as records. WP6 8.2 records one case where a record and the code disagree |
| That a mechanism is "adequate within a scope" | WP6 3.1 to 3.5 | An accepted ADR, the presence of test files ("counted, not run") and the unreleased changelog |
| Core's vocabulary already separates two senses of lane and three of merge | WP2 12.1 to 12.4 | Core's glossary; "Whether operations honour the split is outside this report" |

Two further bases recur in the reports' limits and are not among the four
kinds above: WP2's illustrations from general knowledge and WP4's constructed
scenarios (section 2j). WP3 marks each cell that rests on them.

## 5. What was not available or not examined

| Item | Kind | Stated by |
|---|---|---|
| Records named "Operation Legacy", "L0-L2", "D1/D2" and "repair treadmill" | Named in the commission; not found in the sources available. The relay says the reports are unpublished and in no repository | Brief; WP1a CE; WP1b CE; WP5 1; WP6 CE; WP4 CE ("Operation Legacy" and "the relevant Legacy workflow") |
| The unpublished release-assurance reports | Not read by any researcher; a paraphrase was relayed | README; relay; WP1b scope and CE |
| Issue #8009 in the Core checkout | Not found by search | WP4 scenario 2, CE; WP6 7.3 |
| Any issue or pull-request page | Not read by WP2, WP3, WP4, WP6 | WP2 CE; WP3 CE; WP4 CE; WP6 CE |
| The #7936 issue page | Not read | WP1a 11, CE |
| The text of the pages that were read | Summaries only; could not be quoted or checked | WP1a CE; WP1b CE; WP5 CE |
| Pull-request diffs as reviewed; comments beyond the summaries | Not read | WP1a CE; WP5 CE |
| Pull requests #8013, #8014 and #8017 as diffs | Not read | WP1b CE |
| Which pull request carried the four commits citing #7941 | Not verified | WP1a 20 |
| The consuming repository and its Mission (#7881) | Not available | WP1a 8, CE; WP5 CE |
| Core history before the shallow window (400 commits, 2026-11-20 to 2026-12-05) | Not available. The chains #4981 to #7121, the growth in amendments and the H01 period lie outside it | Brief; WP5 scope, 2, 9, CE |
| Release tags | Not available; the clone has no tags. The coordinator's report of `v4.0.0rc8` was not verified | WP1a CE; WP1b 5, CE |
| The commit that introduced the pr-mode cleanup | Not verified in the shallow history | WP6 CE |
| `gh` access to the Core repository | Not available | Brief |
| The nightly end-to-end test `tests/integration/test_accept_consolidate_canceled_lane_7881.py` | Not run | WP1a 19, CE |
| The #7936 tests and the #7956 tests | Not run | WP1a 11, 23, CE |
| Any defect at a pre-fix commit | Not reproduced | WP1a CE; WP5 scope |
| The commit before `538f41cf` | Not run | WP1b CE |
| The #8009, #8010 and #8011 sequences | Not run; verified by reading code | WP1b 23, 27, CE |
| Whether prune can remove a held lane at baseline | Not verified | WP1a CE; WP3 10 |
| The automatic rollback of a failed first run; whether any path reads `pre_landing_foreign_commits` before a restore | Not probed | WP1b 21, OQ 2 |
| Other file kinds in the probe (a `meta.json` change, a status event, a coordination-side equalising merge) | Not tested | WP1b CE |
| Whether WP1b's "D1" and "D2" match the unpublished definitions | Not verified | WP1b scope, CE, OQ 1 |
| Whether an "option A" was rejected for 4.0 on the #8009 page | Could not be confirmed | WP1b 26 |
| The path where a kept cancelled dependency lane's dependant is later cancelled or re-opened | Not traced | WP1a OQ 4 |
| `refs/spec-kitty/discarded/...`: what retires it | "Not established here"; "Not examined" | WP1b 34 |
| Any test, any command against a project | Not run by WP2, WP3, WP4, WP5, WP6 | WP2 CE; WP3 scope; WP4 CE; WP5 scope; WP6 scope, CE |
| The `consolidation/` and `coordination/` packages in full; the `cli/commands` layer | Read by docstring and selected functions; sampled | WP6 CE |
| The recovery guides line by line | Not checked | WP6 8.3 |
| Whether consolidate reads a non-cancelled lane that pr-mode cleanup may have removed | "not verified at baseline" | WP6 7.3, OQ 1 |
| What a dependant lacks after a skipped upstream branch | Not verified in any report | WP3 B3 |
| The Charter service; harness adaptation; the Events responsibility | Not assessed | WP6 scope; WP3 34 |
| `spec-kitty-events` and `spec-kitty-charter` checkouts | Listed in the brief; no use stated in any report | Brief; no report |
| Wayfinder pages other than those listed | Searched by keyword only (WP2); candidate domain pages not used to sort findings (WP6) | WP2 CE; WP6 CE |
| Wayfinder's glossary sense of "contribution" | Not tested; the commission's sense was used | WP4 CE |
| The incidents #7931, #7881, #8009, #7300 | Not read for WP2 | WP2 CE |
| Practitioners, standards or contract forms for the illustrations | Not consulted | WP2 CE |
| Real cases for scenarios 3 to 11 | None; constructed | WP4 CE |
| `main` after `538f41cf`; #8009, #8010, #8011, #7944 | Not looked at or investigated by the relay's writer | Relay |
| The relayed counts; M7's `xfail` count; the friction research's counts | Not recounted or reconciled | Relay section 5; WP5 CE |
| Fulfilment in this vertical | No incident in any report; not assessed by any sibling report | WP3 B11, OQ 4 |
| Interactions 1 to 3, 5 and 7 of Wayfinder; selection, synthesis, supersession and transfer of custody as capabilities | Left out for want of evidence in the sibling reports | WP3 34 |
| The relayed findings, the draft change for #8009, any issue page, any behaviour by running | Not verified by WP3 | WP3 CE |

## 6. Dependence between the reports

Agreement between reports that read each other is not independent
confirmation. The table records what each report says it read. "Not listed"
means the report's "Sources read" table and text do not name it.

| Report | Read before writing (sibling reports, the relay, leads) | Wrote independently of, as far as the report states | Shared inputs to note |
|---|---|---|---|
| WP1a | No sibling report and not the relay are listed. It knows #8009 only as "assigned to another work package" | WP1b, WP2, WP3, WP4, WP5, WP6 and the relay (none listed) | Core at the baseline; summarised pages #7931, #7881, #7956, #7941; commission and brief |
| WP1b | WP1a ("Avoiding repetition; FR-036; #7956 origin"). Leads from the coordinator for "D1" and "D2" and on #8009. The unpublished report was not read; the relay is not listed | WP2, WP3, WP4, WP5, WP6 (none listed) | Core at the baseline, including modules WP1a also read; summarised pages, #7956 among them. WP1b 35 says "WP1a reached the same view independently"; WP1b had read WP1a |
| WP2 | No sibling report and not the relay are listed. "The incidents the commission names ... were not read for this report" | All sibling reports and the relay | The commission, the brief, Wayfinder pages; Core read "only for how it names things" |
| WP3 | WP1a, WP1b, WP2, WP4, WP5, WP6 and the relay, "all read in full". "It did not redo their work" | None. It is a second-phase report built on the others | Its observations are "read in the cited sibling finding"; a few items were re-read in Core at the baseline |
| WP4 | No sibling report and not the relay are listed. "It was written without reading the WP2 report" | WP2 (stated); WP1a, WP1b, WP3, WP5, WP6 and the relay (none listed) | The commission and the brief; Core guides, one ADR, changelog fragments and two modules. No issue page fetched |
| WP5 | WP1a; WP6 ("headings and finding 7.3"); the relay | WP1b, WP2, WP3, WP4 (none listed) | Summarised pages also read by WP1b (#7300, #7935, #7944, #7956, #8009, #8010, #8011, #7932, #7959). "Fixed at baseline" rests on commit ancestry "and on WP1a's runs". WP5 11 says WP1a and the relay "reach a similar formulation independently"; WP5 had read both |
| WP6 | No sibling report and not the relay are listed. Issue pages were not read | WP1a, WP1b, WP2, WP3, WP4, WP5 and the relay (none listed) | Core at the baseline, including modules WP1a and WP1b also read |
| The relay | Its writer's own unpublished reports. The writer was given a commission that asked for counterexamples to a "repair-treadmill hypothesis" | Every work-package report. "The researchers of this dossier did not read the reports" | Core at earlier baselines (`d7daaf3f`, `5b8f2318`, `538f41cf`); nothing after `538f41cf` |

WP3 25 makes the same point about one hypothesis that appears in five
places: "WP1b and WP5 had read WP1a. WP5 had read the relayed findings. WP1a,
WP1b and WP6 read the same code. The relayed formulation cannot be checked."

## 7. Differences between reports noticed while compiling

Both sides are given as the reports state them. Nothing is resolved here.

| Subject | One report says | Another says |
|---|---|---|
| Wayfinder branch read | `research/independent-lives` (brief; WP2, "stacked on commit `2f7fa1e`"; WP4) | `cartography/domain-architecture` (WP3 scope and SR) |
| Date of `538f41cf` | Commit of 2026-11-30 (WP1a 23) | Pull request #7959 merged 2026-12-01 as `538f41cf` (WP1b 7; WP5 row 7); "the 2026-12-01 baseline" (relay) |
| Commits of the #7300 fix | `a1b7dd51` and `c788f45c`, merged as `44205daa` (WP1b 4; WP5 row 1) | "`44205daa` and three earlier commits" (relay section 1) |
| Tests for #7300 | "the four tests in the #7300 file" at baseline (WP1b 14) | "Seven tests with real Git and the real command line" (relay section 1) |
| Why the lane branch was missing in #7881 | The issue attributes it to `accept`'s cleanup (summarised page, WP1a 7). The likelier cause is that the branch never existed; "unresolved" (WP1a 8) | "The absent branch was never created" (WP3 row #7881) |
| What fixed #7881, and when | `4b203b0d` (2026-11-29), pinned by `4fa8b433`; the issue was closed by pull request #7921, reopened, and finally closed 2026-12-05 (WP1a 10) | At `d7daaf3f` the fix was to the forecast only (pull request #7921); at `5b8f2318` the real sequence exits successfully (relay section 3) |
| Who removed the lane-tip reference in #7931 | `accept` deleted it (summarised page, WP1a 14); the cleanup was "deleting its branch and lane-tip ref" (changelog, WP6 4.1) | It is normally already cleared by the terminal-transition hook (WP1a 16; relay section 3; #8011 per WP1b 27 and WP5 row 13) |
| Status of #8009 at the baseline | "open on `main` at `831a3271`", by reading (WP1b 23) | "not verified at baseline" (WP6 7.3; WP5 section F); not found in the Core checkout (WP4, WP6) |
| Whether "D2" has been verified | Reproduced by probe at baseline (WP1b 17, 21) | "appears only in the relayed findings"; consequence not verified (WP5 row 8, CE). WP5 does not list WP1b as read |
| What led into "D2" | The operator commits the change on the target, following the remedy's first step, then aborts (WP1b 17) | "an unrelated commit lands on the target, then a plain abort" (relay section 1) |
| Cause of #7300 against the hypothesis | "Mostly counterevidence": a race (WP1b 29); needs no entanglement (WP5 15) | Counted, with "D2", where the evidence supports the hypothesis (relay section 6) |
| Classification of #7887 and its follow-ups | One defect with several routes (WP5 row 14); ordinary implementation defects (WP6 8.4) | A defect of scoping by ownership (relay section 6) |
| Where the cancelled-dependency hold is wired | "wired into two of the five callers" (WP1b 35); two call sites, accept's pr-mode cleanup and consolidate's refusal (WP3 24) | "Only accept's pr-mode caller supplies it, for one case" (WP6 5.2) |
| What the prune judges by | "judged on landing proof, not on Mission status" (WP6 M19) | A Mission counts as released when it is "Consolidated (``merged_at``) or accepted in pr mode" (WP1b 27; WP3 7) |
| Consumers of the cancelled-lane predicate | "One consumer of `lanes.json` out of about ten"; eight modules named (WP1a 25); "one of about ten" (WP5 13) | "used by about eight consumers and missing from a ninth" (WP3 20) |
| Lines of the eight obligations in ADR 2026-11-06-1 | 55-66 (WP1b 28); 53 to 66 (WP3 SR) | 55-64 (WP6 2.5, 5.2) |
| Amendment headings in the landing ADRs | "five landing ADRs carry 41 amendment headings" (Core's assessment, WP5 3) | "grew from 3 to 25" in "the core landing ADRs" (relay section 5) |
| Strict `xfail` residuals in the consolidation tests | 18 (Core's M7, WP5 CE) | 5 by a one-line `grep` at baseline (WP5 CE) |
| Whether `accept --mode pr` tears lanes down | It "does not tear down" (Core's friction research of 2026-11-06, quoted in WP6 CE) | At the baseline it does (WP6 4.1, CE; WP1a 13) |
| Whether two work packages with a dependency share a lane | They MUST (ADR 2026-04-03-1, WP6 8.2) | "Dependency edges do not collapse lanes by themselves" (code and architecture page, WP6 8.2) |
| Which cases did not fail closed | "All but #7300 failed closed" (WP5 link L2) | "In every case here except "D2" the outcome of a defect was a refusal" (WP1b CE); every reported case except the original #7300 and "D2" (WP3 B6) |
| Core's retrospectives on whether fixes compound | H01 "inconclusive", "close to contradicted" (WP5 2) | "It compounds" (WP5 3). WP5 4 reports both |
| Contribution and evidence | Two things (WP2) | Two roles of one thing in some cases (WP4 scenario 5). WP3 B5: "The disagreement stands" |
| Selection among valid contributions | A disposition of each contribution (WP2 8.1) | A decision about a set, not on the accept or refuse axis (WP4 scenario 4). WP3 B8: "The disagreement stands" |
| The label "D2" | The second recovery defect (commission, WP1b, relay) | Also a numbered decision inside Core's terminus-safety ADR ("ADR terminus-safety D2", WP1a table F). A clash of labels, not of facts |

