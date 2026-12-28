---
okf_version: "0.2"
title: "Constraint-aware delivery: two dispatchers' accounts of 28 December 2026"
description: "The Custodian Lab's and Cloud Kitty's dispatchers on what limited delivery, as relayed. Testimony with known errors, kept as received; not findings."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, testimony, delivery, assurance, coordination]
related:
  - research/constraint-aware-delivery-2026-12
agent:
  priority: 0.1
---

# Constraint-aware delivery: two dispatchers' accounts of 28 December 2026

*Testimony, kept as received. Not findings, not guidance and not a decision.*

Two coordinating agent sessions answered a consultation about their own
practice. The Custodian Lab dispatcher relayed both answers as verbatim. Read
them with the [check at source](./README.md#what-the-check-at-source-found):
several figures below did not hold as stated.

In the first, `E` marks what its author calls evidence and `I` inference. In
the second, `[O]` is observed, `[I]` interpretation and `[H]` hypothesis; its
author adds that most of it was seen through other sessions' reports, with few
first-hand checks. "The drum" is the step that limits the whole flow. Pull
request numbers are Core's or Wayfinder's unless another component is named;
the repositories of #392, #453, #903 and #905 were not stated.

## The Custodian Lab dispatcher

SHA-256 `46518ac9904c23dabaadc7eb55ff860ee57c0386a1298723f81968735e80339b`
(UTF-8, one trailing newline).

```text
1. Current constraints. The binding constraint is the Operator's attention, not implementation. E: on almost every status check, the sessions that were blocked were blocked on the Operator: an open AskUserQuestion (Design 0.2.0, the site's reviewer choice, Open Forum, the research sessions), a direct landing confirmation, or a tag. E: the lander's queue was empty several times, and confirmed PRs merged within minutes of an answer; implementation sessions finished PRs faster than decisions came back. I: this holds while the Operator is present; when he's away, everything except implementation halts, and implementation keeps adding inventory.
Recurring friction from our own instruments and arrangements, not engineering need:
- relayed approvals don't count, so the Operator re-approves in each session (E: #903/#905 got conflicting rulings through two routes; several sessions refused relays; the rule is right, but its cost lands on the drum);
- cross-session messages arrive up to two hours late, causing crossings (E: Honest Departure pushed after a "stay off" it hadn't received; the dispatcher's release of #182 crossed with the lander's report; the Op record on #453 arrived after the merge);
- Wayfinder's required review is bypassed on every PR (E: #178, #181, #183, #187, #188), ritual cost with no protective effect;
- approval is tied to commit identity (E: #8626 loses its approval record when its history is cleaned, and a DCO sign-off is itself a rewrite);
- instrument blocks (E: the auto-mode classifier refused to stage a design archive on a branch, so the Operator had to hand it over).
Real engineering requirements held up: the curation reviewer overturned 15 of 71 sampled "ready" calls, finding two systematic defects; Open Door's review said "revise before undertaking" and the image defect proved wider than first reported; the #187 reviewer found the stray-file-after-refusal gap that the goldens had covered.
2. Admission and flow. Extra admission created rework, and the dispatcher caused some of it. E: the curation pass, Left Luggage and Open Forum ran on Wayfinder at the same time; Open Forum wrote its specimen before the research landed, which needed two re-approvals and a follow-up PR (#184); #181, #182 and #183 conflicted on the same hub rows and needed rebases. E: stacked PRs (#179 into #181; #183 then #182) needed rebasing after each landing. Contrary: the Doc Kitty slices, the six 0.10.0 adoption PRs and the four licence PRs ran in parallel across repositories with almost no interference. I: parallelism is cheap across repositories and boundaries, and expensive on one shared surface. Regulating admission would help, by the Operator's queue rather than a ceiling. What pushed against restraint: commissions arrive as "dispatch this", and prompt dispatch was treated as expected.
3. Assurance economics. Inherent: opposed review on consequential and shared material, and verification at source. Accidental (E): the Mission-create goldens, about 10,900 lines that caught none of four planted defects; the command inventory; analysis staleness (40 of 60 re-records not required by the rule); the dead-symbol gate; the quarantine marker; five stale nightly tests; recurring 180-character description failures. Congestion: the rebases, re-approvals and crossed messages. Point-of-failure discretion beats more standing instructions (E: permission to retire checks exists in Core's contributing.md and DIRECTIVE_056, yet a remediation subagent regenerated goldens without asking whether they were needed, because the text it met at the failure spoke only of preservation).
4. A modest experiment: treat the Operator's open questions as the drum; one author at a time on shared surfaces; prepare grouped, self-contained decisions; report the time from ready to merged and what each item waits on; settle Wayfinder's required review once; stop relaying approvals that can't be acted on; stay idle by choice. Limits: two days, one coordinator, with the Operator present nearly throughout.
```

## The Cloud Kitty dispatcher

SHA-256 `7cccd8895e8efcf984c2bd3f7fe8e1e2e10eceaae52cdd1e282b124c4f691ff1`
(UTF-8, one trailing newline).

```text
1. Delivery constraints. What persistently limits throughput: big batches that land one at a time, and the waiting around them. [O] #8626 held 356 commits; #8627–#8630 were stacked on it, so it blocked five PRs. [O] Once the Operator override-merged it, three PRs moved within minutes. [I] For most of today the constraint wasn't review effort or agent capacity: it was one large integration item that everything else queued behind. Agents chose the merge-the-lanes structure because of how approvals are recorded (stamps keyed to commit SHAs). [O] CI turnaround is 11–41 minutes per PR, driven by one slow module (consolidation, about 27 minutes a shard) and runner waits. [I] A real but secondary limit, worst when it repeats after every rebase. Temporary: macOS runner capacity (now dropped), the shard-timing recapture (being retired), stale tests after rulings (fixed by the Lab). Challenging the premise: [I] the rate at which trustworthy changes reach main can look fine while trustworthiness is borrowed. The override landed four known unfixed findings, one a real fail-open security path (R1, the planted json.py). [I] A reasonable trade, but it's debt, not throughput. Main's CI readback after #8626 was still pending.
2. Assurance economics. Inherent, and it paid off: [O] the opposed and correctness reviews on #8626 found R1; a reviewer reproduced it (a planted file shadows the standard library while the digest still matches). [O] Checking that the code is unchanged after each history rewrite caught nothing today, but each check is cheap and protects the review just paid for. Accidental: [O] the shard-timing recapture, about 3,100 lines plus a daily PR needing a personal token, failing daily since at least 19 Dec unnoticed, for at most 2.5 minutes of imbalance; [O] the per-PR timing tolerance, the macOS legs, the command inventory and Mission-create goldens (#8627, #8628). [I] The pattern: checks guarding a stand-in for the real guarantee keep running long after anyone remembers why. Congestion, the largest: [O] rebase cascades (#8629 after #8626; #8627, #8628 and #8630 each needing a rebase and CI rerun); [O] history rewrites with tree re-verification, and a hung runner cancelled; [O] on Events, duplicate release branches from crossed messages. [I] SHA-keyed approval stamps are review evidence that goes stale by design; the ruling to rely on review of the integrated result removes one source. [O] Relaying to the Lab by paste costs the Operator's time on every round trip.
3. Adaptability. It follows the stated critical path, starts new work only when commissioned, and sequences by file overlap (#8633 after #8628). [I] No harmful constraint from instructions; "finish the engines" and "no new research, speculative infrastructure or intermediate stages" prevented work that would only have added unfinished items. [I] Friction comes from outward actions needing confirmation in each acting session: right for releases and contract changes, but a round trip of the Operator's time for low-risk PRs.
4. The Operator's attention. Genuinely his: rulings on what a guarantee is; accepting deviations; overrides, releases and tags; scope and priority; anything that changes authority itself. Could responsibly disappear: (1) per-head SHA confirmation for a low-risk class of PRs (e.g. CI- or test-only changes with a clean opposed review, required checks green, no contract or security surface), as a standing authorisation the Operator defines and can revoke; (2) approval to mark a PR ready, which is already granted; (3) running commentary: a digest at milestones would cost less.
5. Its own contribution to congestion: [O] framing the shard-timing failure as needing the Operator's token permission; [O] briefing the lander on steps already done; [O] a wrong last-success date for the nightly, and listing #392 as open after it closed; [I] not flagging early that #8626's size and stacked PRs made it the drum. It would: flag oversized integration items early; ask a session for its state before instructing it; send digests; check whether a blocker is about assurance before escalating.
6. Drum-Buffer-Rope: [I] yes, lightly. The drum: Core main's landing lane (the lander's pass plus the Operator's confirmation). The buffer: one or two ready, green, reviewed PRs, never zero and never a stack. The rope: a new PR on the same contested files only when the one ahead lands. Adjustment: [I] for agents, the expensive part of work in progress is stale evidence (rebases, reruns, approvals that no longer apply), so limit only overlapping PRs; independent ones (e.g. R1 in #8637) run freely. Contrary: [O] the drum moves (#8626, then CI, then confirmation); [I] re-identifying the constraint at each milestone matters more than buffer mechanics.
7. Recommendations. Change: smaller integration units by default; a standing confirmation class for low-risk PRs that the Operator defines; a named purpose for every check, dropped when the purpose goes; milestone digests; a direct channel to the Lab, if possible. Preserve: opposed adversarial review on risky changes; checking that code is unchanged after a rewrite; recording rulings in Wayfinder and as Decision Moments; outward actions staying with the Operator; purpose before proxy; local debriefs. Leave capacity unused when the next action would only grow the queue in front of the drum.
```
