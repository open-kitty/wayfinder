---
title: "Operation Crime Scene: core addendum (round 2)"
description: The core researcher's round-2 addendum, which checks three earlier write-ups against core, with its independent review in section 6.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 21
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The round-2 addendum of the core research stream. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `addendum.md` (sha256 `69d0ef746c90` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# Addendum 1 to Operation Crime Scene: core CLI

Round 2. Read-only, with the same boundaries as round 1. The original `report.md` is not rewritten. Where this addendum and the report differ, this addendum takes precedence; where the addendum's own Section 6 and its body differ, Section 6 takes precedence.

**Inputs.** Three earlier write-ups were supplied through a private Artifact:

| Input | Date | Baseline | Character |
|---|---|---|---|
| **IL**, Operation Independent Lives write-up | 7 Dec | core `831a3271`, 400 commits | draft, not reviewed by the Architect |
| **CC**, Wayfinder Cartography closeout handover | 7 Dec | — | handover |
| **FL**, Operation First Light delivery mapping v2 | 6 Dec | — | Charter-focused |

They were used as pointers and corroboration, never as a source of truth. Every claim relied on was checked against core at `f8affddd`.

**Limit.** Attaching `open-kitty/wayfinder` read-only was refused by this session's permission policy. The IL dossier (`docs/research/independent-lives/`, including its probes and `relayed-release-assurance-findings.md`) was therefore **not read**. Claims that exist only in that dossier are marked unverifiable.

**Probes this round.** All ran in a separate clone under the session scratchpad, which was removed afterwards.

- **Fix tests:** the test files of the #8009, #7887, #7929, #7930, #7940 and #7931 fixes, run at head. 13 files, **115 passed**.
- **#8009 reversal probe:** the `src` changes of `dc7ae4437c..3c6bed45de` (the #8009 fix series) applied in reverse, then `tests/integration/test_accept_pr_then_consolidate_8009.py` run. **Result: 2 of 2 failed**, then green again after restoring the source.

---

## (a) What each input corroborates, contradicts or refines

| # | Input claim | Verdict | Evidence in core |
|---|---|---|---|
| 1 | IL / CC: "28 relayed fix-then-defect chains" | **Unverifiable**; a lower bound is refined | The relayed source was not readable. Mining full history (21,970 commits): only **14** first-parent messages name a causing change in a strict form ("introduced by #N", "#N broke", "repair the #N …"); about 10 are genuine (`data/fix_then_defect_strict.tsv`). A loose pattern gives 92 hits of low precision (`data/fix_then_defect_chains.tsv`; ~2 of 16 sampled were genuine). Nightly red→P0 escalation issues: **141** since 2026-09-30 (Sep 1, Oct 39, Nov 51, Dec 9 in the first 100 returned). In a sample of 10 closed ones, only 3 record a cause. Core does not record cause consistently, so a count of 28 can be neither confirmed nor refuted from core. |
| 2 | IL: #8009 "read, not run; reachable only under a condition nobody verified" | **Contradicted / refined**: reachable | Core's own Phase 1 finding on #8009 (issue comment of 2026-12-07) calls `accept --mode pr` followed by `consolidate` "the documented default sequence". Probe: with the fix reversed, both stated paths fail through the real CLI (an approved lane with no unique commits, and an approved lane carried by the PR head). It is fixed at `f8affddd` (`8861d9e581` … `3c6bed45de`) under the Architect's ruling (option B). |
| 3 | IL "D2": abort leaves a foreign commit unreachable and prints "nothing is lost" | **Refined**; not reproduced here | Core's user guide (`docs/guides/how-to/recovery/troubleshoot-merge.md:58`) says `--abort` "never overwrites a commit that someone else added". The agent-facing `AGENTS.md:596` lists the residual "a foreign commit landing on a run-movable branch inside the same phase after our own advance is recorded as ours". **The two statements contradict each other.** IL's mechanism fits the documented residual. No open issue tracking it was found by search. |
| 4 | IL "D1": a refusal whose named repairs do not clear it | **Unverifiable as stated** (dossier not read); the class is **corroborated** | Same class, independently present in core: #7931 (remedy names a ref already deleted, fixed), #7791 (open: `accept` offers a waiver it cannot apply), #4937 (open: refusals exit 0). |
| 5 | IL: repair treadmill, "full loop seen once" in 16 days | **Refined**: recurring in consolidation over full history | Complete loops (fix → nightly red → repair) with each link in core: **#5354 → #6071/#6073** (Oct, consolidation); **#7932 (#7300 fix) → #7954–#7956 → #7959** (Nov–Dec, consolidation); **#7989 → #8000/#8002/#8003/#8004 → #8021 (merged 2026-12-08) and #8024 (open)** (Dec). Outside consolidation: #3707 → #3690, #4908, #6340, #6488. The loop recurs but is **not dominant**: most of the 141 nightly reds have no recorded cause. IL's "fix work exposing a gap already there" also fits #8004, whose product half was a real pre-existing contract bug. |
| 6 | IL: removal "decides alone, from proof that content is safe" | **Corroborated** for core's removal guards, with refinement | The destructive guard in `src/specify_cli/asset_preservation/guard.py` asserts content safety (`assert_worktree_clean`, `assert_checkout_on_target`, `guarded_worktree_remove`) and has no dependency query. `consolidation/lane_cleanup.py` handles continued need through **special cases added one incident at a time**: `kept_for_consolidate`, `kept_after_coordination_refusal`, `kept_canceled_dependency_lane` (#7931), and the #8009 deferral (23 commits on the file). That is the round-1 "compensatory accumulation" shape: an exception per incident, with no general "who still needs it" check. |
| 7 | IL / CC: #7887, #7300, #7940 are families not explained by lifetimes (ownership boundary; races between writers) | **Corroborated** | #7887: a landing rewrote four other Missions' `status.json` (issue body). #7300 / #7940: both require a second writer during the run ("needs a commit on the coordination branch during the merge", #7300 body). Their fix tests pass at head (115/115 above), which settles IL's "nobody ran the tests of these fixes" for this head. |
| 8 | IL: the guarantees that broke had mostly never been written down | **Refined** | One stated guarantee is **contradicted by core's own residual list** (row 3). That is worse than an unstated guarantee: it is **misleading assurance** in user-facing documentation. |
| 9 | IL: existing capabilities are closer to the intended architecture than they appear (#8009 `accept` already computes "lanes remain to consolidate") | **Corroborated** | The fix reuses that judgement ("share the landing route", `f8978ef101`). |
| 10 | FL: Charter-focused delivery mapping | **Out of scope** for core | Its one core-relevant line (D7, "core consumers see stale content through core's pin") was not checked. |
| 11 | CC: core history in the research checkout ran 20 Nov to 5 Dec only | **Corroborated** as a limit | Round 1 used full history. Where IL and round 1 differ on frequency, round 1's population is wider. |

## (b) Changes to evidence levels, classifications and urgency

| Item | Round 1 (after its review) | Now | Reason |
|---|---|---|---|
| H6, reinforcing loop in consolidation | E3/E4, plausible, partly observed | **E5 for recurrence**; still **not shown to drive** defect production overall | Three independent, complete fix → red → repair loops in consolidation over two months (row 5). Whether the loop *causes* most defects stays unestablished, because causes are mostly unrecorded. |
| "Compensatory complexity accumulation" in removal | asserted for consolidation guards (E3) | **E4** | Row 6: three per-incident `kept_*` exceptions plus the #8009 deferral; the #7931 and #8009 incidents each had operational consequence (an unworkable remedy, or a lane landing refused). |
| E-9, #7300 chain | U3 for design, U1 for the ceiling | unchanged | The fix tests pass; the residuals #7935 and #7944 are still open. |
| **New E-13**: D2 / the user guide's guarantee contradicting the documented residual | — | **E2 (documentary); E3 if IL's probe is accepted**. Classified as **misleading assurance**. **U1** | It concerns possible loss of another writer's commit (the #7300 class, which ruling R2 treats as release-blocking). It is not escalated as U0 because reachability needs a concurrent writer inside one phase, it was reproduced only in IL's single fixture (not checked here), and the commit may survive in the reflog (not shown). **The release decision belongs to the operator.** Two bounded actions: verify D2 with a second fixture, and either fix it or correct the guide before 4.0.0. |
| Spawn ceiling (E-3) | U1; head red; #8024 open | unchanged | IL is silent on it. |
| #8009 | outside round-1 scope | **Fixed at head**; reachability **E4** (probe) | Row 2. |

The verifications IL recommends do not raise any rating to U0. Their #5 and #6 (run the tests of the #7887, #7929, #7930 and #7940 fixes) are now done and green. Their #1 (#8009) is now done: the issue was reachable and is fixed.

## (c) New findings

1. **N1, user guarantee against agent residual (misleading assurance).** `troubleshoot-merge.md:58` states an unconditional guarantee; `AGENTS.md:596` lists the exception. This is a governance-to-behaviour gap of a new kind: the agent-facing context carries the honest residual and the operator-facing guide does not. It matches round 1's finding that residual narratives accumulate in `AGENTS.md` (E-10).
2. **N2, cause attribution is not a recorded fact.** Nightly escalation issues (141) are closed automatically by the next green run (`scripts/ci/nightly_escalation.py`) without naming a cause. Commit messages name a causing change in about 14 of 21,970 cases. Neither the treadmill hypothesis nor a "28 chains" count can be settled from core's records. **This is an assurance gap for the research itself**, not only a product defect. U2: a cause field on manual closure.
3. **N3, "fix-test green" is not "incident fixed".** The 115 passing fix tests confirm the fixes' own pins. The reversal probe shows that the #8009 pins discriminate. The other fix tests were not mutation-probed, so their discrimination is unverified (E1).

## (d) Open contradictions

1. **D2 reachability and reachability via the reflog.** IL reproduced it with one fixture; it was not reproduced here (cost: a concurrent writer inside one consolidate phase). Unresolved.
2. **28 chains against 14 explicitly attributed.** These are different populations and methods. Unresolved without the relayed source.
3. **Treadmill as driver against "fix exposes an old gap".** #8004 supports both readings at once: the regression came from #7989, and it exposed a pre-existing contract bug. Unresolved by design; both mechanisms operate.
4. **Lifetime hypothesis against round 1's proxy framing.** They are complementary, not competing. Round 1 explains *why the mechanisms multiply* (per-incident exceptions under fail-closed gates); IL explains *which responsibility is missing* (continued need). Not forced into one model.

---

## 5. Method and data (this round)

- **History mining** (`data/fix_then_defect_*.tsv`): first-parent messages over the full history. A strict and a loose regex, with precision sampled.
- **Issue search** (`data/nightly_red.tsv`, `iss_regr_title.tsv`, `pr_*.tsv`): GitHub search, first 100 results per query (the total for nightly-red is 141).
- **Probes:** in a separate clone with the packs copied in, `-n 4 --dist loadfile`.
- **IL / CC / FL:** read in full from the supplied Artifact. The Wayfinder dossier was not read.

## 6. Independent review of this addendum

A separate reviewer with a fresh brief checked this addendum against core. The original text above is kept; these corrections **take precedence** over it. I spot-checked R2-1 and R2-4 myself with `git log -S` and `rollback.py:66-73`.

| # | Claim | Correction | Severity |
|---|---|---|---|
| R2-1 | "Three per-incident `kept_*` exceptions plus the #8009 deferral" (row 6). Compensatory accumulation raised to **E4** | The count was wrong. `kept_for_consolidate` *is* the #8009 deferral, so it was counted twice. `kept_after_coordination_refusal` came with the original design (#7280, 2026-11-07), not with an incident. There are **two** per-incident exceptions: #7931 (`705ae3c660`, 12-05) and #8009 (`8861d9e581`, 12-07). Both sit in the PR-mode `accept` prune path and were added within a month of the design. **The evidence level stays E3 (n=2).** | material |
| R2-2 | "Three complete loops in consolidation". H6 raised to **E5** | Only **loop 2 holds cleanly**: #7932 (the #7300 fix) → #7954–#7956 → #7959. **Loop 1** (#5354 → #6071/#6073) is **multi-cause**: repair PR #6107 finds four causes, only one traced to #5354's fix (PR #6047), two to #5965/#5966, and several self-healed under spec-kitty-events 10.4.4. **Loop 3** started outside consolidation (#7989 is mission-creation/topology work). The operator's triage on #8003 classes #8000, #8002 and #8004 as **misaligned test doubles and a gate configuration**. The one real regression, #8003, is open, and its fix, #8024, is open. **H6 recurrence goes back to E4.** This favours IL's reading ("fix work exposes old gaps / misaligned tests") more than the body admitted. | material |
| R2-3 | N2: nightly reds are "closed automatically without naming a cause"; 141 | Auto-close on the next green run is accurate (`nightly_escalation.py` ~l.427). But causes **are often recorded in manual triage comments** (for example the #8003 comment; #6071 and #6073 name #5965/#5966), inconsistently (3 of 10 sampled). **141 is per-suite issues, not distinct red nights**: one run produced #8000, #8002, #8003 and #8004 together. The monthly split covers the first 100 results only. N2 stands as "cause attribution is optional and inconsistent", not "cannot be settled from core". | minor to material |
| R2-4 | N1: the user guide contradicts the `AGENTS.md` residual | **The contradiction is real.** Both statements concern `rollback_to_snapshot`. The `rollback.py:66-73` docstring confirms that a foreign commit landing after this run's CAS and before the phase recorder "IS recorded, so a later rollback restores over it". Refinements: the residual also affects automatic gate FAIL/REFUSE rollbacks, not only `--abort`. The guide line dates from `cfcd6ef1ae` (10-04) and the residual was documented on 10-05, so the drift is two months old. "Nothing is lost" (`consolidate.py:451`) prints only on the *kept-record* path, so IL's description of D2's message does not fit this path without a second, kept branch. The restore is a CAS `update-ref`, so the commit **most likely survives in the branch reflog until gc**. | minor (the finding holds; the mechanism is tightened) |
| R2-5 | No open issue tracks D2 | **Confirmed.** Context: #5666 (closed) fixed the variant between phases; #5784 (open) covers the opposite case, moves that cannot be proven. | — |

**Revised headline for round 2:**
- **No U0.**
- **E-13 stays at U1, at its high edge.**
  - It needs: a correction of the guide sentence, or closing the window; and a second-fixture check.
  - It is not U0 because the window is narrow, the residual is documented in code and in the ADR follow-up of 2026-10-05, and the commit is likely recoverable from the reflog.
- **#8009 was reachable and is fixed at head.** This rests on a reversal probe.
- **Fix tests:** those of #7887, #7929, #7930, #7940 and #7931 pass at head (115/115).
- **H6 stays at E4.** One clean consolidation loop; recurrence is partial.
- **Compensatory accumulation in removal stays at E3.** Two per-incident exceptions.
- **The "decide from content safety" pattern is corroborated.** The destructive guard has no query for continued need; continued need is handled by exceptions added one incident at a time.
- **The 28-chain count stays unverifiable.**
