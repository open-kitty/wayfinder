---
title: "Stream A - Historical correlation"
description: Research stream A - sequences of corrective decisions in earlier investigations of Spec Kitty, with each link marked demonstrated or inferred.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 2
  label: "A Historical correlation"
related:
  - research/architectural-coherence
---

> [!WARNING]
> **Research evidence on a working hypothesis. Not guidance, not architecture,
> not a decision.** It tests a candidate explanation; it establishes no cause
> and proposes no process. Statements are tagged by kind of evidence. It was
> checked for public suitability before it was added. Read the
> [problem statement and its limits](./README.md) first. "Draft" above means
> unapproved.

# Stream A - Historical correlation

Research evidence only. Not architecture, not a remediation plan, not a process proposal.
The feedback loop is treated throughout as a candidate model, not a finding.

Tags: [OBSERVED] I read the record myself. [REPORTED] someone else's summary (named). [CONSEQUENCE] an established architectural consequence. [INFERRED] an inferred causal relationship (mine unless a source is named). [CANDIDATE] a candidate explanation. [OPEN] unresolved.

## 1. Scope and sources actually read

Read in full or in the cited sections:

- The architecture recovery investigation in the core repository, `docs/reports/architecture-recovery-assessment/2026-11-28/`: `21-consolidated-writeup.md` (sections 2 and 5), `02-essential-vs-accidental-complexity.md` (all), `03-duplication-and-competing-mechanisms.md` (conclusion, patterns 1 and 2), `10-test-suite-obstruction-map.md` (section 10), `mechanisms/M7.md` (sections 1 to 7), and targeted passages of `mechanisms/M4.md`, `M8.md`, `challenge/steelman.md`, `19-dialectic-record.md`, `20-closure.md`.
- The first reconnaissance, `docs/reports/wayfinder-reconnaissance/2026-11-28/`: `synthesis/hypothesis-assessment.md` (summary, H01, H06), `synthesis/decision-timeline.md` (all), `evaluation/verdict-ledger.csv` (H01 row), `05-status.md` (one passage).
- Operation Rosetta in Wayfinder, `docs/research/operation-rosetta/`: `README.md` (head), `00-synthesis.md` (sections 4.2 and 6.3 and index), `r5-ecosystem-boundaries.md` (F1 to F4, F6, F7).
- Core's own records: `CLAUDE.md` (all); ADRs `2026-10-04-5` (approval stamp: context, decision, reversed decisions, residuals, follow-up 2026-10-07, all amendment headings), `2026-09-29-1` closed world and `2026-09-19-1` terminus safety (amendment headings), `2026-11-08-2` (amendment headings), `2026-10-17-1` migration ledger (context, opening lines of each amendment), `2026-02-09-3` event-log merge semantics (decision, the 2026-09 note, Amendment 2026-10-22); the 50 available commits of git history (subjects only).
- Public GitHub records of `open-kitty/spec-kitty`, by REST: title, dates and state of 26 issues or pull requests; the opening of the body of nine (#4941, #5046, #5604, #5720, #6233, #6770, #7802, #7881, #7954).

"Operation Dung Heap": no record with that name was found in the core repository or in Wayfinder (a name search of both). `docs/reports/` in core also holds `dead-code-review/2026-09-30`, `test-sanitation/` and `tracer-friction-recon/2026-09-26`. I did not establish that any of them is what the brief means, and I did not read them. [OPEN]

Two limits on everything below. First, the investigation states that its counts "are pointers, not measurements", that nothing was run, and that most rows are relayed from assessors. Second, the historical records show what was decided and what followed. They rarely show what the contributor was told, what context was available, or who chose the scope. So they can demonstrate a sequence of corrections. They can seldom demonstrate the behaviour that the five tendencies describe.

## 2. Findings

### 2.1 Sequences of decisions

Eight sequences, ordered by the quality of their evidence. Each link is marked D (demonstrated, with its record) or I (inferred).

**Sequence 1. The landing gate: a false refusal, its fix, and the data-loss path the fix opened.**

1. D. September 2026: an epic (#5001) hardens the "terminus" reconciliation gate. Issue #5013 (opened and closed 2026-09-24) makes the content axis sound under the default squash strategy. [OBSERVED] issue record; `CLAUDE.md`, "The DEFAULT squash merge now runs a content axis".
2. D. Issue #5018 (2026-09-24): the gate falsely fails a legitimate landing of a lane that mixes an approved and a canceled work package. [OBSERVED] issue title.
3. D. The fix (pull request #5040) changes exclusion from lane granularity to commit granularity. Issue #5046 (2026-09-26) states that this fix "is precisely the mechanism that makes this reachable": a canceled work package's committed content can land at exit 0. The same issue records that #5018's own text had warned of this ("A careless 'approved wins over excluded' fix could reopen that data-loss class ... its own mission, not a landing fold"). [OBSERVED] #5046 body. The issue says the path was not reproduced; it was confirmed by code reading.
4. D. The correction for #5046 adds per-work-package attribution from `lane_head` stamps, a closed-world check on mixed lanes, and an operator attestation flag. [OBSERVED] `CLAUDE.md`, "Mixed lanes are attributed per WP"; ADR `2026-09-29-1`.
5. D. Issue #5668 (2026-10-04): the closed-world check "runs only on a lane that mixes an approved and a canceled work package, and it returns early for every other lane", so commits made after approval land on any other lane. The answering ADR `2026-10-04-5` reverses two earlier decisions by name, one of them Decision 1 of the ADR written five days before. [OBSERVED] ADR `2026-10-04-5`, Context and "Reversed decisions".
6. D. Issue #5720 (2026-10-05, the next day): the attestation added at link 4 also accepts commits that the bound added at link 5 was meant to refuse. Two corrections interact. It is settled by an operator ruling, and the ADR records that "three exemption designs ... each let a commit land unreviewed". [OBSERVED] #5720 body; `CLAUDE.md`, "Approved claim is bounded by the approval stamp".
7. D. Issue #5721 (2026-10-05) is opened to hold the residuals of the bound and is still open. The ADR's residual list has thirteen entries. Between 2026-10-07 and 2026-11-26 the ADR gains thirteen dated amendments or follow-ups, each tied to an issue number. [OBSERVED] ADR headings; issue state.
8. D. Later links caused by the mechanism itself. Issue #7802 (2026-11-21): the review command stamps the approval on its own unpushed local merge, so a reviewer in a short-lived checkout leaves `consolidate` refusing; "every later reviewer brief in that batch had to carry" a manual push step. Issue #7881 (2026-11-26, open): `accept` deletes a canceled work package's lane branch and the closed-world window then cannot be read. [OBSERVED] both issue bodies.
9. I. That the narrow scope of each fix caused the next defect. Link 3 is the only one where a record says so in terms. For the others the records show succession and shared machinery, not cause.

[REPORTED, investigation M7 section 5] The assessor reads the same history as three "exceptions on exceptions" chains and counts five landing ADRs with 41 amendment or follow-up headings and 18 strict expected-failure tests that pin known holes. [REPORTED, `02` conclusion 5] "It compounds. Each fix adds a rule and names a new residual."

**Sequence 2. Rollback: one authority, then the corrections its record required.**

1. D. 2026-09-29: a claim-time refusal acted only after mutation (#5338). The answer is one pre-mutation snapshot and one rollback authority. [OBSERVED] ADR `2026-09-19-1`, Amendment 2026-09-29.
2. D. 2026-09-30: exits after the first mutation still bypassed that authority (#5385). 2026-10-05: the record becomes "the only rollback anchor"; unsettled refs, advance intents and a new refusal code with a release flag are added (#5666, #5686). [OBSERVED] ADR follow-up headings; `CLAUDE.md`, "Refusals and failures roll back through one authority".
3. D. 2026-10-29: issue #6770. Because the record persists, a fresh run after a failed attempt reuses attempt 1's target tip, flags the operator's own fix as un-attributable, and a plain `--abort` refuses. The issue calls itself "the symptom of closed #5667 on a newer build". A re-baseline rule is added. [OBSERVED] #6770 body; ADR follow-up 2026-10-31.
4. D. 2026-11-26: the rollback is extended to restore the run's own auto-rebase lane moves (#7767), with a further code for a lane that moved again. [OBSERVED] ADR Amendment 2026-11-26.
5. D. Simplification also happened in this sequence: the executor's revert-based helpers and the gate's own restore path were retired, with a structural test forbidding their return. [OBSERVED] `CLAUDE.md`, same section. `CLAUDE.md` still lists two remaining second restore paths.
6. I. That links 3 and 4 were consequences of the design chosen at link 1 and not of the underlying need. [REPORTED] M7 attributes the need for this machinery to "fifteen phases that move up to three branches" and says a one-ref landing needs one expected value.

**Sequence 3. The migration record: a workaround, a redesign that replaced it, then eight amendments.**

1. D. A migration (#5434) writes a clone-local file but records "applied" in a tracked file, so every other clone skips it forever (#6233, 2026-10-14). [OBSERVED] #6233 body.
2. D. Pull request #6350 patches this with a flag, a reselection branch and a skip-gate override. [OBSERVED] ADR `2026-10-17-1`, Context.
3. D. Days later the ADR calls that patch "a workaround for the authority being in the wrong file" and replaces the version window with an explicit two-part ledger. `CLAUDE.md` records the #6233 machinery as retired. This link is a counterexample to corrective accumulation: the source was reconsidered and the compensating mechanism removed. [OBSERVED]
4. D. The redesign then gathers eight dated amendments in six weeks. One follows the nightly finding "the first ledger-era upgrade replaying older migrations" (#6431) and "reverses the 2026-10-18 metadata-only ruling". Others add a lead block, a supersession table, residue-aware successors, a lock, and corrections where "two statements in this ADR did not match the code". [OBSERVED] ADR amendment openings. [REPORTED, M8 5.3] the same count, read as "most of them defects of keeping 0.x content runnable".
5. I. That the amendments follow from keeping old migrations runnable (no upgrade floor) and not from the ledger design. This is the assessor's reading (root cause RC6), not a demonstrated link.

**Sequence 4. Status ordering: a decided rule, a different implemented rule, and a record amended to the code.**

1. D. 2026-02-09: an ADR decides Lamport-primary ordering and rejects "last-writer-wins by timestamp". [OBSERVED] ADR `2026-02-09-3`.
2. D. The CLI's status path reduces by writer wall clock. A note added in September 2026 says the landing gate reads through "the Lamport reduction wrapper" and that a second, non-conformant reducer "still ships". [OBSERVED] the note. `CLAUDE.md` now states there was no such wrapper: the gate read the same wall-clock fold.
3. D. Issues #4941 and #4990 (2026-09-22 and -23): with clock skew or two checkouts, a rejection is ignored and the rejected implementation lands on `main`. [OBSERVED] #4941 body.
4. D. Two rules are added in the shared library (from-lane continuity; the approved-departure lift). Issue #6213 corrects documents that still called the fold the Lamport reducer. [OBSERVED] issue titles; ADR amendment.
5. D. 2026-10-22: by operator ruling the ADR is amended "to what the code does"; Lamport-primary becomes a post-GA direction (#6609, open); one residual is named. The events repository keeps Lamport as its decided target and "says it does not mirror core's amendment". [OBSERVED] ADR amendment. [REPORTED, reconnaissance decision timeline, chain CH6] the cross-repository statement.
6. D as a state, I as a sequence. [REPORTED, M4 5.2 and 5.4] the fold exists four times in two languages and the ordering rules are being ported to Java twice, although the assessor judges that the planned single writer removes their cause. [REPORTED, steelman S1] the counter-review holds that the two-clone scenario is real and that the rules are essential while state is shared through git.

**Sequence 5. Charter: five plans for one move, two implementations, and no bound on their drift.**

1. D. Chain of records from 2026-08-02 to 2026-11-25: extractable in principle; external package (superseded after seven days); Java service; offering first; rewrite and replace with Python kept as oracle; one activation ledger; "service wins"; "local wins"; an operator ruling recorded only in another repository. [REPORTED, decision timeline chains CH2 and CH3, from records the reconnaissance read] The timeline states that the last three positions on activation are "incompatible as written".
2. D. Present state: the Java service is not in core's run-time path; no client, pin or proxy exists in core. [REPORTED, Rosetta R5 F1, independently re-checked by its verifier]
3. D. Thirteen duplicated semantic authorities (kind vocabulary, node kinds, relations, schemas, activation rules and more); for five of them the copies do not agree today. [REPORTED, R5 F6]
4. D. The conformance corpus that held the two sides together was removed as the acceptance oracle (charter ADR-0055 D3), so "nothing mechanical bounds their drift except the pins". The first half is a recorded decision; the quoted consequence is R5's inference. [REPORTED, R5 F6]
5. I. That each plan was a local correction of the previous one. The records show supersession, not the reasoning. Several steps carry operator rulings, so this sequence is at least partly a history of changing direction by the human authority, which is one of stream C's alternative explanations.

**Sequence 6. A recent short loop (2026-11-06 to 2026-12-01).**

1. D. Issue #7300 (2026-11-06): a first `consolidate` can delete a coordination branch holding a commit made during the merge. [OBSERVED] issue title.
2. D. Pull request #7932 (2026-11-29) changes the run to judge those commits. [OBSERVED]
3. D. The next nightly is red (#7954): the run now spawns 506 git processes against a ceiling of 500. The ceiling is itself a guard added for an earlier issue (#7689). [OBSERVED] #7954 body.
4. D. A further commit repairs "the #7932 nightly regressions (#7954, #7955, #7956)". In the same three days, #7930 (another Mission's status files changed by a landing at exit 0) is fixed twice, once per entry point. [OBSERVED] commit subjects. Of the 50 available commits, 17 begin with `fix`.
5. I. Nothing beyond succession. This shows a correction meeting a neighbouring guard within a day. It does not show an architectural compromise.

**Sequence 7. Entry points that drift: the second landing implementation.**

1. D as a state. The programmatic landing door "merges lanes with no claim and no gate behind it (and no rollback)" and re-adds selected checks as nine separate refusal functions. [REPORTED, investigation `03` conclusion 3 and M7 section 6, marked read by the consolidator]
2. D. Core's own record confirms the pattern from the other side: each landing fix is recorded twice, with a note of what the programmatic path still lacks ("has only the up-front check", "has no rollback door", "has no attestation flag"). [OBSERVED] `CLAUDE.md`; ADR `2026-10-04-5` residuals.
3. I. How the second implementation arose. No record read here says.

**Sequence 8. Rules given to contributors that favour adding over removing.**

1. D. Core's `CLAUDE.md` requires tests for every new helper in the same pull request, a 90% diff-coverage gate applies, and only failures "red on your branch and green on the base" are the contributor's to fix. [OBSERVED] `CLAUDE.md`.
2. D as a reading. [REPORTED, investigation `10` section 10] the test assessors read ten such rules as pricing "removal above addition": a deletion scores nothing, and every failure a removal causes is the remover's to fix. They trace the 27% of tests that reference a private symbol to the first rule.
3. I. That these rules changed what contributors did. No record correlates a rule with a decision. [CANDIDATE]

### 2.2 The two counts

- The "74" are 74 cases of duplicated or competing mechanisms in ten patterns. The "77" are 58 present arrangements that obstruct a candidate architecture plus 19 added in revision. [REPORTED, `21` sections 2.4 and 2.5] Both are inventories of the present state, relayed and unmeasured. Neither is a count of incidents, and neither records how a case arose. They support [CONSEQUENCE] statements (the state exists). They do not by themselves support any of the five tendencies as behaviour.
- The strongest structural statements for this stream: every mechanism assessed "runs several generations of its own solution at once", three to six, and "in no case was the older generation removed when the newer arrived"; seven transitional arrangements have no stated end. [REPORTED, `02` conclusion 3 and section 3]
- The investigation attributes most of the compensation to a few upstream design choices, chiefly "status and planning artefacts are tracked files on branches that also carry code", named independently by four assessors. [REPORTED, `02` section 4] This is an architectural root cause in the source's reading. It is a different kind of explanation from a behavioural tendency, and the two are not exclusive.

### 2.3 Strength of the historical evidence, per tendency

| Tendency | Strength | Basis |
|---|---|---|
| Corrective accumulation | Several demonstrated instances | Sequences 1, 2 and 4, and the amendment phase of 3. Each shows a mechanism added to compensate, then further mechanisms for its residuals. One demonstrated instance of the opposite (sequence 3, link 3) and one partial (sequence 2, link 5). |
| Local optimisation | One or two demonstrated; the rest inferred | Sequence 1 link 3 is the one place where a record says a scoped fix opened a wider hole that had been foreseen. Sequence 7 shows the consequence (a weaker second door) without the decision. Elsewhere the records show outcomes, not that wider coherence was traded away. |
| Implementation anchoring | One or two demonstrated as states; sequences inferred | Sequence 4 link 5 (a decision record amended to match the code; but by operator ruling). [REPORTED, `03` pattern 3; Rosetta `00-synthesis` 6.3] built-in types decided in code beside the declared mechanism, and software-specific names in generic paths. Charter ADR-0055 D3 is a recorded move the other way ("the design, not Python's answers, is the acceptance oracle"). |
| Proceduralisation | Only inferred | The records show many gates, ratchets, attestations and refusal codes, and rules that favour addition (sequence 8). I found no historical record of an open question or piece of advice being converted into a mandatory step by a contributor. The landing gates answer recorded data-loss defects, which is a different thing. |
| Authority substitution | None demonstrated; two reported candidates | Most consequential decisions read here cite an operator ruling. Candidates, both [REPORTED] by the reconnaissance: a Proposed ADR that is executed and carries six amendments recording its execution; and decisions in one repository changing a decision recorded in another, twice with "no core record". The mandate in each case is unknown. |

### 2.4 The feedback loop, link by link, on historical evidence only

- Narrow objective to local optimisation: [INFERRED]. Issue and pull-request scoping is one issue at a time by convention, and sequence 1 link 3 shows a deliberate deferral. Assignment texts were not read.
- Local optimisation to architectural compromise: one demonstrated instance (sequence 1 link 3). Otherwise [INFERRED].
- Compromise to coordination complexity: [CONSEQUENCE], well supported as a state (sections 2.2; sequences 5 and 7), on relayed evidence.
- Complexity to corrective work: demonstrated in sequences 1, 2, 3 and 6.
- Corrective work to further narrow assignments: [INFERRED]. The residual lists and the open residual issue (#5721) show work being parcelled out. Whether the parcels were narrower, or lacked context, is not in the records read.
- The loop as a whole: not demonstrated. [CANDIDATE]

## 3. What the evidence does NOT support

- **The pre-registered test of the nearest hypothesis was inconclusive.** The reconnaissance tested "local fixes eroded orthogonality" (H01) with measures fixed in advance. Verdict: inconclusive, "close to contradicted" in the reviewer's words. Import-edge density rose 14 to 15% in the window, but the share of commits touching two or more components fell by more than 17 points. [REPORTED, hypothesis assessment H01; verdict ledger]
- **Corrective commits were not the wide ones.** "Corrective commits touch fewer components than capability-growth commits in every period, in both runs." The source marks this "not consistent with 'corrective changes spread wider'". Corrective maintenance is nevertheless the largest class of code commits in every period (47 to 62%). [REPORTED, same file, "Cause, reported apart"; the source says these sub-measures are at most "consistent with" a reading]
- **Not all the accumulated machinery is accidental.** Of 36 proposed removals, the counter-review found 7 where a recorded failure would return and 15 more that survive on a condition. Mixed-lane protection and the ordering rules are among them. [REPORTED, `02` section 5] Part of sequences 1 and 4 may therefore be genuine domain complexity met late, not compensation.
- **Many links are human rulings.** The reversal in sequence 1 link 5, the choice in link 6, the amendment in sequence 4 link 5 and several steps of sequence 5 are recorded as operator rulings. The sequences are not evidence about agent behaviour alone.
- **The records do not show contributor context.** The reconnaissance found architectural knowledge fragmented (H06 supported: 2 of 20 questions answerable from one authoritative, correct, uncontradicted source). That is consistent with the working hypothesis's premise. No record read here links that fragmentation to any specific decision in the sequences. [REPORTED; link INFERRED]
- **Simplification does occur.** Besides sequence 3 link 3 and sequence 2 link 5: the hosted surfaces and their clients were removed from core (#6164), the bundled dashboard was removed (#5530), and a retired reselection mechanism is recorded as gone. [OBSERVED] `CLAUDE.md`. Against this, the investigation's "in no case was the older generation removed" is a statement about the eight mechanisms it assessed.
- **The counts are not incident counts** (section 2.2).
- **Rosetta R5 reports duplicated authorities, not how they arose.** Its own inference is that most are "the expected state of a rewrite-and-replace in mid-flight". That is a migration-constraint explanation, not a behavioural one.

## 4. Open questions

1. For sequence 1, what did the assignments for #5018, #5046 and #5668 say about scope, and who set it? The issue text suggests a deliberate deferral at #5018. Was the deferral the contributor's or the operator's? [OPEN]
2. Would the residual lists look different if the upstream choices the investigation names (several work packages per lane, squash by default, status on code branches) had been open to change in those assignments? The investigation says the complexity is "interaction". The records do not say whether any fix was permitted to touch the source. [OPEN]
3. Is the amendment of a decision record to match the code (sequence 4) better read as implementation anchoring or as a schedule decision under release pressure? The record supports either. [OPEN]
4. Sequence 3 contains both a reconsideration of the source and a fast accumulation of amendments afterwards. Which conditions produced the first and which the second? [OPEN]
5. Do the incentive rules of sequence 8 measurably change contributor decisions? No record tests this. [OPEN]
6. What "Operation Dung Heap" names, and where its record is. [OPEN]

## 5. Not examined

- Sequences looked for and not found: any historical record of a contributor converting advice or an open question into a gate (proceduralisation as behaviour); any record of a contributor deciding outside a stated mandate with the mandate on file (authority substitution); the origin of the second landing implementation; the origin of the built-in types' code paths; the decision chains for core's internal mechanics in the reconnaissance timeline (it states these were "not reconstructed").
- Not read: the investigation's mechanism papers M1, M2, M3, M5, M6 beyond their summaries in `02`; `05`, `12`, `13` beyond their summaries in `21`; `report/wtf-did-we-learn-about-spec-kitty.md` beyond its outline; Rosetta R1 to R4 and R6 to R9; the three other report folders under `docs/reports/`; the bodies of most issues named in `CLAUDE.md`; any pull-request diff or review thread; the missions' own spec, plan and task files, which would hold the assignments.
- Not used: the sessions of the current programme (streams B and C cover recent behaviour); Wayfinder's own history.
- Nothing was run, and no code was read beyond what the cited records quote. Core's history was limited to the 50 commits available.
