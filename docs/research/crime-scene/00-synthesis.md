---
title: "Operation Crime Scene: synthesis"
description: The consolidated write-up of Operation Crime Scene - what two research streams found about proxy-serving practice in core and charter, where they differ and what stays open.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 0
audience:
  - profile: architect
    guidance_text: The reconciled findings, their evidence levels and limits, and the decisions that remain open. Nothing here is a decision.
  - profile: kitty-maintainer
    guidance_text: What was observed in your component's checks, tests and landing practice, and which options were raised. No change is authorised by this page.
related:
  - research/crime-scene
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** This page aggregates two research streams about existing implementations. It is not a decision, it authorises no corrective work and no governance change, and it has not been reviewed by the Architect. Read the [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Revised twice.** A reviewer with a fresh brief checked the first draft of this page against the reports beneath it. The review is in [adversarial review](./adversarial-review.md); what it changed is in the [corrections register](./corrections.md), section 3. After that, the operator released the reports of Operation Legacy, an earlier release-qualification effort for core. They are read against the findings on the [Legacy pages](./legacy/README.md), and what they changed here is in the register, section 4. Legacy is earlier understanding, not a source of truth. The researchers' own reports are kept as written. The Legacy revision has not had an independent review.

# Operation Crime Scene: synthesis

Written for the operator and the Architect, and for the maintainers of the two components examined. Section 1 can be read on its own.

**How to read the labels.** Every substantive statement carries one of four labels.

- **[OBSERVATION]** means "reported in the cited research file". The aggregation ran nothing and read no repository except this one. A count is the researcher's count.
- **[INTERPRETATION]** is a reading of observations, by a researcher or by this page. Where it is this page's own reading, it says "this page".
- **[HYPOTHESIS]** is a statement that the evidence does not establish.
- **[PARTICIPANT]** is a statement from the [participant's analysis](./participant-analysis.md). It is a view from inside the work, not a research finding.

**How sources are cited.** "Core report E-3" is a row or section of the [core report](./core-report.md). "Core addendum R2-2" is a row of the [core addendum](./core-addendum.md). "Charter report I-04" and "charter addendum N-2" refer to the [charter report](./charter-report.md) and the [charter addendum](./charter-addendum.md). CS2 to CS5 are the charter working files ([tests](./charter-cs2-tests.md), [churn](./charter-cs3-churn.md), [incidents](./charter-cs4-incidents.md), [mechanisms](./charter-cs5-mechanisms.md)). "L2 line 102", "STATUS", "ADD", "PLAN" and "RC9" cite the Operation Legacy reports by line, as listed on the [Legacy hub](./legacy/README.md#the-seven-reports). "Core #8003" is an issue or pull request in `open-kitty/spec-kitty`; "charter #694" is one in `open-kitty/spec-kitty-charter`. All of them are evidence about those repositories at the baselines in section 2, and none is intended architecture.

**Terms.** *Core* is the existing Spec Kitty CLI implementation, `open-kitty/spec-kitty`. *Charter* is the Charter service repository, `open-kitty/spec-kitty-charter`. A *proxy* is something observable that stands in for an intended benefit: a green check, a count, a commit order, the absence of a string. In this dossier the word describes how an artefact relates to its purpose. It never describes what anyone intended. A *gate* is a check that blocks a change. A *landing* is the act of putting a pull request's commits on `main`.

## 1. Executive assessment

**The question.** The commission asks two things. Does the Spec Kitty codebase and its history show engineering practice optimised for observable proxies instead of their intended benefits? And did that materially cause accidental complexity, low-value verification, maintenance burden, disproportionate enforcement, change friction, misleading assurance, reduced utility or architectural deterioration?

**The answer in brief.** [INTERPRETATION, this page] Partly, in both repositories, and through different mechanisms. Neither research stream found that proxy pressure describes its codebase or its test suite as a whole. Both found bounded mechanisms where a proxy was satisfied and the benefit was not, or was bought at a recurring cost. The charter stream found most assurance real; the core stream warns against reading its exposure figures as low value. Material consequences are shown for a handful of mechanisms, not for the system.

**No U0 finding stands.** [OBSERVATION] The charter stream first raised two items at U0 and withdrew both after its independent review (charter report section 10, R1 and R2). The core stream raised none: it had one "U0-watch" item, recommended at U1, and its review confirms "No U0" (core report sections A and 11). The most urgent items that remain are below. Their urgency levels are the researchers'. The two researchers shared no definition of the horizons, so the order across the two repositories is this page's own.

| Most urgent items | Where | Level | State when examined |
|---|---|---|---|
| The user guide says an abort "never overwrites a commit that someone else added"; the agent-facing text and the code's own comment record the case where a rollback can. The same residual affects automatic rollbacks after a gate failure or refusal, not only an abort. The two texts have differed for two months | Core addendum E-13, N1, R2-4 | E2, or E3 if the earlier probe is accepted; **U1, "at its high edge"** | Not reproduced by the Crime Scene research. Observed through the real CLI by Operation Independent Lives once and by Operation Legacy at three baselines, each time with one lane and one work package; Legacy saw the commit survive "only in the reflog". The core review calls the window narrow; Legacy describes a wider one (section 9). The core researcher's two bounded actions are to be done "before 4.0.0"; Legacy rates the defect "a breach of the charter's GA gate (a)" and a blocker of the release candidate, and its fix had not landed by 17:40 UTC on 7 December. "The release decision belongs to the operator." No open issue tracked it at the baseline; Legacy tracked it as a batch item. |
| The git-spawn ceiling test is red at head; its remedy is an open pull request; the release waits on a green nightly | Core report E-3 and R2, R3 | E4, **U1** | Core #8003 open and core #8024 open and unmerged, at `f8affddd` (7 December). 834 spawns against a ceiling of 500. The figure of 497 is what the open pull request would produce: a forecast. The core data also lists a second nightly-red issue open on 8 December, core #8027 (acceptance tests), which no report examines. Legacy's status of 7 December lists further blockers of a green nightly that are not Crime Scene findings (section 9). |
| New tests keep importing private helpers, so a harmless rename breaks many tests | Core report E-7 | E4, **U1** to stop new ones, U3 for the stock | A targeted probe: a rename broke 59 of 215 tests, a real mutation broke 5. Not a suite-wide rate. |
| Charter's `main` has been red since 4 December; the docs site does not deploy; a red `main` can hide other failures | Charter report I-04, I-07, R10 | E4, **U2** | Charter #694 and #696 open at `174a0729` (8 December). |
| The account that merges every pull request can always bypass charter's one required check | Charter report I-06, R1 | E4, **U2** | 14 of about 243 merges bypassed it; 2 ended red, both on spellcheck; none since 13 November (90 merges). Legacy records the same arrangement in core, with one merge past a failing required check (STATUS line 52); the core stream did not look. |
| An accepted decision record's landing checklist was not carried out, and the landing did not say so | Charter addendum N-2 | E3, **U2** | ADR-0085 decision 7; charter #697. |

**What the hypotheses look like after both reviews.** The commission's six hypotheses are H1 procedural proxy, H2 quantitative proxy, H3 verification-induced ossification, H4 assurance proliferation, H5 disproportionate enforcement and H6 reinforcing deterioration.

| | Core | Charter |
|---|---|---|
| **H1** procedural proxy | Weak to moderate. Commit order as evidence of test-first is mostly rebuilt at history compaction; 2 of 122 paired commits were authored after their fix (E3). Signing and commit-message rework: not corroborated in the repository (E0). One small instance of a proxy kept for a dead gate: tests keep template commit subjects compliant with a linter configuration that no workflow runs (R7). | Corroborated for signing and attribution rework (E4/E5), which the landing method then voided. Red-first claims cannot be read from `main`; no sign of fabrication (E2). |
| **H2** quantitative proxy | Low for tests. One strong threshold case, the spawn ceiling, reclassified by review as "a deliberate proxy whose margin is being eroded by genuine new guard reads" (E3/E4). | Weak. One case: mutation scores used as acceptance criteria in mission work, stopped by the operator on 20 November (E4/E5). No coverage thresholds. |
| **H3** ossification | Corroborated, moderate. 10.8% of 52,100 test functions use a private name imported from source; the rename probe above (E4). | Supported for a small family, about 15 to 20 of 741 test files, a lower bound. Not supported for the suite. |
| **H4** proliferation | Corroborated. Architectural gate files grew from 13 to 311 in seven months; 109 of 310 inspect tests, CI or docs, not source (E3). | Not corroborated as growth: guards per 10,000 lines halved. Present as duplication held equal by tests. |
| **H5** disproportionate enforcement | Partly. Text-matching gates cannot see context; every gate blocks; the authority to accept a deviation is a baseline file the implementing agent edits (E3). | Corroborated in doctrine: no severity scale, and no deviation authority named for most rules (E3). The report also reads graded upstream guidance as hardened into obligation; its reviewer reads that as the operator's discretion (section 9). |
| **H6** reinforcing loop | Consolidation only: E4 after both reviews (round 1 said E3/E4), one clean fix-to-red-to-repair loop, recurrence partial. Not shown repository-wide. Legacy lists four fix-then-red sequences of unequal kinds and finds the pattern holds for recovery and operability, "not… for data loss" (section 9). | Three local loops, each bounded, two ended by operator rulings. Not a system-wide loop. |

**Where the two streams agree.** [INTERPRETATION, this page]

1. Most verification protects something real. The charter report says so and lists what must not be weakened. The core report says its figures must not be read "as low-value prevalence" and that its hand samples were mostly behavioural; it has no such list, and reading it as agreement is this page's.
2. A landing or compaction that rewrites history removes evidence that lives on individual commits. In core this is shown for commit order. In charter it is shown for order, signatures and authorship.
3. A check that matches text has made someone reword prose, in both. In core the reworded help text was not wrong. In charter the reviewer's reading is that the scan "did its job" on a live page, and the report's is that it hit dated prose.
4. Checks that do not run on the pull request that causes a failure let it reach `main`, where it then blocks more than its cause. In core the checks ran only in the nightly. In charter a path filter skipped them.
5. Each project changed course on a proxy at least once. Charter stopped two loops by ruling. Core amended its gate rule; an effect of that amendment is not shown.

One further point is not an agreement between the streams. Reviews called "independent" are run by subagents of the session whose work is reviewed. The charter reviewer found this in charter's own practice and calls it "a legitimate choice". It is also true of every review in this operation. The core stream found nothing about core's own reviews. Legacy does: core's rulesets require no approvals, and two merged pull requests it examined had no review (STATUS lines 903, 925).

**Where they differ.** Signing rework is the clearest case; section 7.1 keeps both readings. The degree of test coupling differs by a large factor, but the two figures were measured differently and cannot be compared directly (section 7.3).

**What this page cannot say.** Why anyone did anything: there are no session transcripts. How often the mechanisms occur outside the samples. Whether any mechanism caused a defect, as opposed to accompanying one. Section 13 lists the limits.

## 2. How the question was investigated

**Two streams, two rounds each.** [OBSERVATION]

| | Core stream | Charter stream |
|---|---|---|
| Repository and baseline | `open-kitty/spec-kitty` at `f8affddd25eec14a0a1be8306854dcc25b30a5c1` (`main`, 7 December 2026) | `open-kitty/spec-kitty-charter` at `174a07290fb0c8ec7ea5aef2b8abbc6257376431` (`main`, 8 December 2026) |
| History read | Full: 21,970 commits, August 2025 to December 2026 | Full: 2,477 commits, 13 October to 8 December 2026 |
| Round 1 | Static scan of 52,100 test functions; 25 tests read by hand; two probes on 5 test files and one on 2 historical commits; churn; twelve named leads | Lexical screen of 741 test files; 48 randomly drawn files and about 25 top hits read by hand; six probes in one module; churn; 279 pull requests, check runs and the ruleset through the API; a stratified sample of 11 pull requests |
| Round 2 | Three earlier write-ups checked against core; fix tests run (115 passed); one reversal probe | The same three write-ups checked against charter, statically |
| Independent review | One per round, by a separate reviewer with a fresh brief | One per round, the same way |
| What changed nothing | Read-only. Probes ran in scratch copies. | Read-only. Probes ran in an isolated clone. |

**A third input: a participant's view.** The session that dispatched the engineering work wrote its own analysis of friction from strict guard adherence. It was not given to the researchers. It is kept as [participant analysis](./participant-analysis.md) and summarised in section 8, apart from the findings.

**Earlier write-ups.** Three earlier documents were supplied to both researchers in round 2: the write-up of Operation Independent Lives, the Wayfinder Cartography closeout handover and the Operation First Light delivery mapping (version 2). They record earlier hypotheses. They were used to corroborate, to contrast and to point at further checks, never as a source of truth. The Independent Lives dossier itself is in this repository under [independent-lives](../independent-lives/README.md); neither researcher could read it (section 13).

**Operation Legacy, added afterwards.** Seven reports of the release-qualification effort for core 4.0, dated 29 November to 7 December, were released to this dossier after the streams and the review were finished. Neither researcher saw them. Three readers compared them with the findings; the result is on the [Legacy pages](./legacy/README.md). The reports themselves are not kept in this repository, for the reasons given there.

**Precedence.** Within each stream, the review section of a file takes precedence over its body, and the addendum over the report. This page uses the corrected findings throughout. Section 12 shows where a reviewer changed a finding.

**Scales.** The commission supplied the evidence levels and the urgency horizons. The researchers used the evidence levels as follows: E0 reported only; E1 a suspicious artefact; E2 a purpose mismatch in context; E3 history links the artefact to proxy behaviour; E4 a material consequence is shown; E5 recurrence across independent cases. The urgency horizons U0 to U4 are not defined in the research files. [INTERPRETATION, this page] From their use: U0 is an integrity or qualification concern to act on at once; U1 is to be settled before the next release or to stop new instances; U2 is a targeted fix; U3 is an input to design or to doctrine semantics; U4 is to watch, with no action. A horizon is the researcher's proposal. The decision is the operator's.

**Classifications.** The commission's vocabulary is used as given: necessary domain or technical complexity, legitimate assurance, trade-off, transitional, compensatory, proxy-induced, redundant, disproportionate, vestigial, ordinary defect, insufficient evidence.

## 3. Governance-to-behaviour matrix

This is a condensed, combined matrix. The full ones are in core report section B and in [CS5](./charter-cs5-mechanisms.md) section 3. "Discretion" is who may accept a deviation, as the governance text says.

| Expectation | Purpose | Observable proxy | What enforces it | Discretion | What was observed | Class |
|---|---|---|---|---|---|---|
| **Test first** (core C-011; charter DIRECTIVE_034) | Tests define the behaviour before the code | Commit order; a "red first" line in the pull request | Review only, in both | Reviewer (core); none named (charter) | Core: 65 of 122 pairs were authored within two minutes, which "fits history compaction" (an inference, and author dates can be reset). Charter: landing regroups move the red commits off `main`; 8 of 9 cited red commits survive on branches. A probed core test was red before its fix and green after. | Core: proxy-induced as a ritual, legitimate as to purpose. Charter: a trade-off with an assurance cost; "retro-TDD" is insufficient evidence |
| **New code is exercised** (core diff coverage at least 90%, "every helper needs tests") | New behaviour is checked | Diff-coverage percentage | A blocking CI gate (core). Charter has no coverage threshold. | None recorded | Core: tests enter at private helpers; six files say they exist for coverage. Charter: accessor tests are essentially absent and review retires them. | Core: implementation-sensitive verification with recurring cost. Charter: counter-evidence |
| **Readable functions** (core complexity ceiling 15; charter ADR-0058, the same number) | Changeable code | A per-method count | A blocking lint, in both | None | Core: many small private helpers, each of which then "needs tests". Charter: about 13 commits, more than half splitting test methods; 14 suppressions parked once and removed at landing; 7 classes grew past 1,000 lines with no class-level signal. | Mostly legitimate, with proxy-induced parts |
| **Close defect classes by construction** (core Standing Order 5; charter ArchUnit, ADR-0006) | Structural rules that cannot rot | A gate exists and is green | Core: 311 gate files with shrink-only baselines. Charter: 66 rules, each of the 58 in the main class with a deliberately broken control. | Core: a baseline file the implementing agent edits, with a justification comment, under a meta-gate. Charter: not stated. | Core: gate additions peaked at 101 in September and fell to 22 in November. Charter: rules per 10,000 lines halved; the suppression register reads 0 while 6 inline suppressions exist. | Core: legitimate, with proliferation. Charter: legitimate |
| **No retired names or shapes** (core terminology gates; charter "no legacy reader") | No compatibility debt; precise language | A string or a class name is absent | Text and source scans, blocking, in both | None (core); operator (charter) | Core: product help text reworded and a test literal split to pass a scanner (core #5708), disclosed, with a structural fix filed. Charter: about 7 scans; a repository-wide name ban reached `main` through a routing gap and turned it red (charter #694). | Legitimate guards; disproportionate in scope in single cases |
| **Gates before merge** (charter DIRECTIVE_030, ADR-0023) | Nothing merges red | `gate` is green | One required check; the merging account can always bypass | Not stated | 14 of about 243 merges bypassed; the merge queue that ADR-0047 prescribes is not in the ruleset. Doctrine also says `verifyAll` includes the whole-pack round trip (it does not) and lists markdownlint as a gate (it is advisory). | Ordinary discretion; a qualification gap in the text |
| **Red main blocks the release** (core, ruling R4) | An honest release signal | A green nightly | A nightly job that opens an issue | Operator | Any nightly red blocks, including a misaligned test double (core #8000, #8002). Targeted runs in missions move the blast radius to the nightly. Legacy: R4 dates from 29 November; every earlier candidate was published with the nightly check skipped, and the gate on a tag push "has never passed for any 4.0 rc" (RC9 line 31). | Legitimate assurance; a rule conflict (below); a rule not yet practised |
| **Fold review findings below MEDIUM** (charter Rule 1, 22 November) | Fewer deferred minors | A "Not done" section; no follow-up issue | Review narrative only | None named in the text; agent reviewers accept in practice | MEDIUM is not defined. Two rulings three days apart overlap ("is folded … before it merges", then "folds every finding") and were not reconciled. The reviewer reads the strengths as compatible and the deviation authority as implicit: the operator. | Disproportionate at the margin |
| **Review squads** (charter PROJECT_001) | Catch costly misses | An "independent adversarial review" comment | Review narrative only | Operator | The charter makes squads obligatory; the upstream procedure calls them "Optional… never a mission gate". Since 25 November the reviews run as subagents of the working session. | Legitimate; "independent" needs qualifying |
| **Non-negotiables** (charter PROJECT_002: model fidelity, contract, round trip, verified dependencies) | A correct, compatible service | Gates green | CI: contract compatibility check, whole-pack round trip, strict SHA-256 verification | Operator only; "no exception" for the first two | Precise at every step: named failures, named approver, gate enforcement. | Legitimate assurance; the model case |
| **Commit signing and trailers** | Provenance; honest attribution | A "Verified" badge on the branch; trailer text | Nothing in either repository | — | See section 7.1. | Core: insufficient evidence. Charter: proxy-induced, then vestigial |

**Conflicts that are in the rules themselves.** [OBSERVATION] Both researchers separated ambiguity in a rule from misreading by an actor, and both found most of the conflicts in the rules.

- Core: a separate red-first commit before implementation (C-011) against compacting the history afterwards (directive 046). "Every helper needs tests" against "assert the observable contract, not internals". "Red main blocks the release" against "run only targeted suites in missions". The core charter acknowledges change-scope tensions and does not acknowledge these three (core report section B).
- Charter: the fold rule's overlapping rulings; MEDIUM undefined; squads obligatory in one text and optional in another; "no legacy reader" for persisted state; the stated scope of `verifyAll`; two issues past their 21-day expiry that the charter itself names as exceptions (CS5 section 4.4).

## 4. Test-suite assessment

**Core.** [OBSERVATION] 4,417 test files and 52,100 test functions; 1.39 million lines of test code against 0.53 million of source (core report C.1).

| Family | Size | What the evidence shows | Class |
|---|---|---|---|
| Tests that import a private name from source | 5,633 functions, 10.8%. By subsystem, imports alone: next 30.3%, coordination 21.2%, consolidation 13.8%, runtime 12.3%, kernel 1.4% (core report R1) | Exposure to behaviour-preserving change. Probe P1: renaming two private helpers broke 59 of 215 targeted tests. Probe P2: silencing the guard those helpers implement broke 5. The files were chosen because they use the helpers, so this is not a rate. | Implementation-sensitive verification; recurring cost. "A private-name test can be the right test for a git edge case." |
| Source-text and syntax-tree gates | About 1,000 functions, concentrated in the architectural tests | Legitimate where they encode an intended boundary. Two disclosed cases of rewording to pass a scanner (core report E-5, retitled by R9 as a "documented false-positive workaround"). | Legitimate; disproportionate in single cases |
| Ledgers keyed to the present tree | Pinning inventory (52 commits, about 7 of them pure line-number refreshes, R5); `_baselines.yaml` (52); dead-symbol allowlist (50 and 37) | Re-derivation on unrelated pull requests. Whether the pinning inventory is vestigial "needs a row-by-row disposition first". | Transitional, possibly vestigial |
| Coverage-labelled tests | 6 files say so | Rare. | Low value, low cost |
| Test doubles that encode git internals | Core #8000, #8002, #8004 | A merged change broke global subprocess doubles; the nightly went red and blocked the release. Review R4: #8004 partly caught a real product defect. | Active obstruction for two; legitimate assurance for part of the third |
| Gates that caught real defects | Core #7887; the tests that detect probe P2 | An archive-freeze gate caught a landing that rewrote four other Missions' records. | Legitimate assurance (counterexample) |

The scanner's other categories are not usable for prevalence: the review found low precision for "getter-like", "absence check" and "no assertion" (core report C.2, R8).

**Charter.** [OBSERVATION] 741 test files with 7,202 test methods, 94 feature files with about 1,040 scenarios ([CS2](./charter-cs2-tests.md)).

| Family | Size | What the evidence shows | Class |
|---|---|---|---|
| Behavioural unit tests and contract scenarios | Most of the suite | Four of five behavioural mutants in one module were caught; the survivor is probably masked upstream (inferred, not run). 197 files carry explicit controls. | Legitimate assurance |
| Architecture rules with broken controls | 58 rules in the main class, 66 in all | Each of the 58 fails on a deliberately broken class. | Legitimate |
| Retired-name and source-text scans | About 7 files | Guards for the no-legacy rule; one implements an explicit requirement and has no behavioural twin. Obstructive in one case, through scope and routing (section 6, I-04). | Mostly legitimate; partly overlapping |
| Shape pins by reflection | 1 to 3 | Adding a harmless public method failed one (probe R1). One red-first claim for a refactor rested only on such a pin. Review: the pin is a design guard; the claim is what misleads. | Legitimate guard with incidental cost |
| Wording pins | 488 message assertions; 78 whole-body scenario steps; 4 golden files | The project treats some wording as contract. One rewording touched 52 files. | Deliberate trade-off; layered, with ripple cost |
| Accessor and coverage tests | About none | Review retires them. | Counter-evidence |

**Both.** [INTERPRETATION, this page] Neither suite is described as mostly low-value. In both, the cost that was shown comes from tests and gates that are sensitive to form (a name, a string, a layout) more than to behaviour. In core this is a large measured exposure. In charter it is a small identified family.

## 5. Churn and evolution

**Core.** [OBSERVATION]

- Test churn per unit of source churn rose from about 1 to between 2.3 and 3.9 after July 2026. The researcher calls this "an association only": the same months hold a convergence effort, the 4.0 push and a test clean-up (core report D.1).
- Architectural gate additions per month: 13, 25, 35, 69, 82, 101 in September, 62 in October, 22 in November. An amendment of 1 October says "add a gate only when it can start empty". The fall in November coincides with the release-candidate freeze, so attributing it to the amendment is "correlation only" (R6). Gate files were also deleted in August (65 or 81, by counting method), which shows removal is possible.
- The agent-facing governance file grew from 31 KB to 136 KB between July and December. It now carries a paragraph of residual narrative for each fix in some sections (E-10).
- In consolidation, source grew from 23.7 to 38.6 thousand lines in under two months, and its tests from 49.8 to 83.7 thousand.
- Cause attribution in core's records is "optional and inconsistent", so fix-then-defect chains are hard to count. 14 commit messages in 21,970 name a causing change in a strict form. Nightly-red issues close automatically on the next green run; a cause is recorded in manual comments in about 3 of 10 sampled. The 141 nightly-red issues are per-suite issues, not distinct red nights (core addendum N2, R2-3).

**Charter.** [OBSERVATION]

- Fold commits made at landing are 23.5% of commits and 2.7% of churned lines; 81% re-edit files the same pull request had already changed. The researcher reads this as ordinary pre-merge polish ([CS3](./charter-cs3-churn.md) section 1).
- Coupling is proportionate: a commit that touches production code touches a median of 2 test files and no docs. Each production pull request carries a fixed overhead of about one changelog entry and two decision records, by policy.
- Guards grew more slowly than code. The repeat-edit share of test and fixture edits that only reword or restructure is 5%.
- Three hotspots. The mutation-floor apparatus: 60 commits and 12 amendments to one decision record in 15 days (proxy-induced, E4). The complexity gate: about 13 commits (mostly legitimate, E3 and E5). Shared index files and decision-record renumbering: 128 index edits and 8 renumbers with no change in behaviour. Generating the indexes ended the index edits; a numbering rule answered the renumbers, and there have been none since 6 November (compensatory, then transitional, E4 and E5).
- Mission artefacts are as large as the production code (about 300,000 churned lines) and are mostly written once. Whether they are read again was not measured.

**Competing explanations the researchers kept.** [OBSERVATION] Core: consolidation's complexity is largely essential, because it mutates git concurrently and must not lose data; fast churn tracks a release push; agent authorship explains volume independently of incentives; a private-name test can be the cheapest way to pin a hard edge case. Charter: the repository is eight weeks old and ran parallel sessions on a rewrite; much churn is ordinary domain growth; several proxy behaviours trace to environment and tooling defaults, not to conduct; the fall in activity after mid-November coincides with release candidates and a planning phase.

## 6. Incident register

The identifiers are the researchers'. The full registers are in core report section E and charter report section E. Levels and horizons are after review.

| Id | What | Proxy | Consequence shown | Level | Class | Horizon |
|---|---|---|---|---|---|---|
| Core E-1, E-2 | Red-first commit order: 2 of 122 retro-ordered; order mostly rebuilt | Commit order | None harmful; the one probed test discriminates | E3, E2 | E-1: proxy-induced (ritual), legitimate assurance (purpose). E-2: deliberate trade-off | U4; U2 to clarify the rule |
| Core E-3 | Git-spawn ceiling of 500, breached at 834 | Linux process count, standing in for a Windows cost | Release-blocking red; a cache proposed in guard-adjacent reads. The ceiling was never raised; each breach met real optimisation. | E4 | Legitimate assurance with compensatory pressure | **U1** |
| Core E-4 | Global subprocess doubles broke on an unrelated change | A green targeted run | Nightly red; release blocked. One of three issues partly found a real defect. The repair, core #8021, merged on 8 December, after the head examined. | E4 | Obstruction (two); legitimate (part of one) | U2 |
| Core E-5 | Help text reworded, a literal split, to pass a scanner | A string is absent | Small. Disclosed; a structural fix was filed. | E3 | Disproportionate (false positive) | U2 |
| Core E-6 | A one-off inventory kept as a permanent freshness gate | Derived file equals tree | Recurring refreshes on unrelated changes | E3 | Transitional; "vestigial" needs a row-by-row check | U2 |
| Core E-7 | Private-name test coupling | Helper is tested; coverage | Rename breaks 59 of 215 targeted tests | E4 | Implementation-sensitive verification | U1 new, U3 stock |
| Core E-8 | Coverage-labelled getter tests | Diff-coverage percentage | Negligible | E2 | Low value, low cost | U4 |
| Core E-9 | The data-loss fix chain in consolidation (core #7300 and after) | — | Release work; a ceiling breach in the chain. Two residuals, core #7935 and #7944, were still open, and the two remaining data-loss fixes "may add git reads" | E4 after review | Necessary domain complexity with compensatory parts | U3 design; U1 to stop the ceiling loop |
| Core E-10 | Residual narratives in the agent-facing governance file | Instruction completeness | Context cost every session (not measured) | E2 | Compensatory documentation | U2 |
| Core E-11 | Archive-freeze gate caught a cross-Mission write | — | A real defect found | E4, positive | Legitimate assurance | — |
| Core E-12 | Signing and commit-message rework | — | — | E0 | Insufficient evidence | — |
| Core E-13 | The user guide's abort guarantee against the documented residual | A stated guarantee | Possible loss of another writer's commit in a narrow window | E2 or E3 | Misleading assurance | **U1** |
| Charter I-01 | Signing rework across about 10 pull requests | Branch "Verified" badge | A duplicate pull request, forced lane moves; 2,468 of 2,477 commits on `main` unsigned | E4/E5 | Proxy-induced, then vestigial | U4; U3 policy |
| Charter I-02 | Trailer and authorship conventions flipped three times | Metadata matching the convention of the day | Authorship on `main` unreliable for 10 to 13 November | E3/E5 | Disproportionate, transitional | U2, U3 |
| Charter I-03 | Mutation scores as acceptance criteria | Surviving-mutant counts | Runs of 5 to 85 minutes; production visibility changed in the same commit | E4/E5 | Proxy-induced, stopped | U4 |
| Charter I-04 | Retired-name scans | A name is absent | `main` red; docs deploy blocked; a mutation report suppressed | E4 | Legitimate guard; obstructive by scope and routing | **U2** |
| Charter I-05 | Red-first claims against the landing regroup | A claim in the pull request | Checkable only off `main` | E2 | Trade-off | U3 |
| Charter I-06 | Gate bypass at merge | `gate` required | 14 of about 243; 2 red | E4 | Ordinary discretion; qualification gap | **U2** |
| Charter I-07 | Gate went green with a group skipped (charter #579) | `gate` success | Found by the project, fixed in two days with a test that failed on the old code | E3 after review | Ordinary defect; known gap | U3/U4 |
| Charter I-08 | The pre-review gate never ran in 642 transitions | Lane state | Lane status reads as review evidence and is not; the records say "unverified" honestly | E3 | Compensatory, vestigial | U2, U3 (report); U3 only (its reviewer) |
| Charter I-09 | A review fold introduced a factual error | "All folded, confirmed" | Two corrective pull requests; a false claim kept in the record | E3/E4 | Ordinary defect amplified by orchestration; misleading assurance | U3 |
| Charter I-10 | Claims written ahead of their evidence | Claim text | Caught by review every time; some evidence not retained | E5 pattern, E2 harm | Legitimate assurance working | U4; U3 retention |
| Charter I-11 | The fold regime on docs-only pull requests: 2 to 4 rounds each | Findings folded | Review cost; mostly substantive findings. From one planning burst in one week | E2 | Mostly legitimate; disproportionate at the margin | U4, U3 |
| Charter I-12 | Refusal statuses kept in two hand-made tables | Parity where a scenario provokes it | Unprovoked pairs unchecked; decision text stale | E2 | Compensation by proxy | U2 |
| Charter I-13 | A conformance mechanism decided, never built, not retired from the docs | Register entries | Docs contradict the charter | E2 | Vestigial | U2 |
| Charter I-14 | Complexity gate against class growth | Per-method count | Weight moved to the class level | E3/E5 | Legitimate with proxy parts | U3 |
| Charter N-1 | A `required` directive the project never selected is named by 15 of 18 built-in step contracts | — | The CLI's unsigned commits collided with session signing | E1 for "conduct ran against it"; E3 for the collision | A lead, not established | U3 |
| Charter N-2 | An accepted record's landing checklist not carried out, and the omission not disclosed in the landing | — | A contract description without the note that the pin is not yet honoured | E3 | Living-documentation miss in a contract artefact; misleading assurance; touches a non-negotiable at description level | **U2** |
| Charter N-4 | A suggested link becomes a selection without a trace; enforcement levels are stored and never consulted | — | Shown only in an unverified consumer specimen | E3 | Deliberate trade-off with an unstated consequence | U3 |

## 7. The two streams, reconciled

### 7.1 Signing: both readings, and why they differ

- **Core reading.** [OBSERVATION] "Commit-convention and signing rework is not corroborated in core: no workflow runs commitlint today, 98% of commits since September are unsigned, and no signing gate exists." E0, insufficient evidence (core report H1, E-12).
- **Charter reading.** [OBSERVATION] Branch histories were re-signed and rebuilt across about 10 pull requests, and one pull request was superseded by another only to re-sign. No repository rule required signing. The maintainer's rebase at landing strips every signature, so 2,468 of 2,477 commits on `main` are unsigned. E4/E5. It stopped around 21 November (charter report I-01).
- **Participant's reading.** [PARTICIPANT] Signing is the strongest friction case seen while dispatching: the CLI makes its own closing commits unsigned, the session's permission rules block a force-push, runners re-sign, and merges still land unsigned commits.

[HYPOTHESIS, this page] The readings may look at different layers. If so, they are compatible. This is a reading and was not tested.

1. The core researcher checked workflows, gates and signature status ("10,695 N, 227 E since 2026-09") and found no rule and no signing gate. The report records the lead as "lead only" and says it "may concern another repo or a pre-fork period". It records no search of pull-request bodies for re-signing. So E0 there means "not found by this method". It does not show the rework absent.
2. The charter researcher searched pull-request bodies and decision records as well as signature status, and found the rework there.
3. In charter the pressure to sign came from outside the repository's rules: the environment's git configuration "forced signing", and a brief said "sign them if signing works". [PARTICIPANT] For core, only the participant says the same: the friction is "in session rules, not in the repository". No core research finding supports or contradicts that.
4. The charter addendum adds a mechanical link in charter's records: the CLI commits unsigned, sessions sign, and the two collide (N-1, E3 for the collision). [PARTICIPANT] The participant reports the same collision in core. The two are not shown to be independent, and the charter lead was itself prompted by a supplied write-up.

What stays open:

- Whether the rework happened in core at any scale. The participant names one re-sign case in core and one in a third repository, and two core merges that landed unsigned commits. The research verified none. Legacy adds three facts and no rework: no ruleset requires signatures, the commits of three core pull requests were unsigned before and after landing, and "CLI commits force `commit.gpgsign=false` on some paths and honour it on others" (STATUS lines 180, 929 to 941). The last is the collision mechanism of item 4, read in core's code.
- Who asked for re-signing in charter. The charter report and its first reviewer cite "a recorded operator ruling". The second reviewer found that the two decision records were resolved by the runner within seconds and "are not operator rulings"; the operator-side text seen is the conditional brief wording. The first reviewer also notes that the landing environment's signing key file was empty.

### 7.2 Commit order as evidence of test-first

[OBSERVATION] Core: a rule asks for a failing test committed before the implementation; a later directive asks for the history to be compacted into readable commits. Order then "carries little evidential weight" (E-2). Charter: the landing regroups commits; 9 cited red commits are not on `main`, and 8 survive on mission branches. [INTERPRETATION, this page] The same thing happens in both: a property recorded on commits does not survive the landing method. Both researchers reach the same option independently, which is to verify red and green by state and not by order (core report section G; charter report G8). The core probe showed that this is cheap in one case.

### 7.3 Why core and charter report different degrees of proxy pressure

The commission's follow-up asks why the two differ, and whether governance, architecture, test design, scope, history or operational exposure explains it. [INTERPRETATION, this page] The evidence supports several partial explanations. It does not let one be chosen, and the comparison itself is weak.

**First, the figures are not commensurable.** Core's 10.8% is a static scan of every test function for one property. Charter's "2 to 3%" is a lower bound from a text screen followed by reading, for a different property; its recall is unknown, and wording pins are counted separately. Different researchers used different methods. A reader should not conclude that core is four times worse.

**Differences that the reports do support:**

| Dimension | Core | Charter | Bearing |
|---|---|---|---|
| History | 15 months, 21,970 commits | 8 weeks, 2,477 commits | Accumulated ledgers and gates need time to accumulate. The charter researcher sets aside its youngest modules as comparators because their low churn "comes from their age". |
| Quantitative gates | Diff coverage at least 90%, blocking | No coverage threshold | The core researcher links the coverage gate and "every helper needs tests" to private-helper tests. Charter has neither and has almost no accessor tests. An association in each case. |
| The same complexity limit | 15 per function | 15 per method | Both report helper extraction or method splitting to meet it. A common finding, not a difference. |
| How structure is checked | Source-text and syntax-tree gates, with baselines and allowlists | Dependency rules over compiled classes, each with a broken control; a suppression register at 0, with 6 inline suppressions beside it | [HYPOTHESIS] The language and its tooling make a dependency rule cheap in one and a text scan the available tool in the other. Neither researcher tested this. |
| Domain | Concurrent mutation of git state with no-data-loss requirements | A service that stores a document and answers reads | The core researcher calls consolidation's complexity "largely essential". |
| Operational exposure | Released versions; a nightly whose red blocks the release | Release candidates only; core is "not a consumer" yet | In core a misaligned test double becomes a release blocker. In charter a red `main` stops a docs deployment. |
| Contract-first design | A CLI with a versioned orchestrator contract | An API contract with scenarios, a compatibility check and a round trip | Charter has about 1,040 contract scenarios beside 7,202 unit test methods, and its researcher finds the bulk behavioural. The core researcher's option for new tests is to enter "at the owning public boundary". |
| Governance text | An 800-line charter and a 136 KB agent file | A 159-line charter, 85 decision records in 8 weeks, restated tactics | Both grow governance text by accretion: core by residual narrative, charter by amendment in place and restated copies. |
| Speed of correction | A proportionality amendment three months after the standing order | A ban 15 days after the mutation floor; index generation 18 days after the collisions began | Charter's loops were cut early. With one operator and an eight-week history this is weak evidence. |

**What the reports do not say.** Neither report attributes the difference to the care of the people or agents involved. Both record disclosed conduct, and the charter stream also records cases that were not disclosed where a reader would look: metadata rewrites disclosed only in pull-request text, an undocumented removal of the merge queue, and the omission in N-2.

### 7.4 Does charter's mutation ban give a before-and-after comparison?

[OBSERVATION] Commits written to kill named mutants: 93 before 20 November, about 1 after. Total commits fell from 2,235 to 242 over the same boundary, and the later work is mostly documentation and planning. At the earlier rate about 10 would be expected (charter report R8).

[INTERPRETATION, this page] As a measurement it is weak. The drop is in the expected direction and larger than the fall in activity alone predicts, but the period after is short, small and of a different kind of work. One later pull request ran a narrowed local mutation run under the tuning exception, disclosed as such (CS4-13). It is consistent with the ban and does not prove it.

As a worked example of an intervention it is more useful. The ban kept the weekly floor, removed the score from briefs and acceptance criteria, named two exceptions and one approver, and is backed by a build guard that stops the gates from reaching the mutation tool. To turn it into a comparison someone would need to count mutant-driven commits per code pull request once code work resumes, and check that the weekly margins did not fall. Neither was done.

### 7.5 Which mechanisms prevent liabilities, and which only detect or correct them?

[INTERPRETATION, this page] A liability here is something that will cost work later: a duplicate to keep equal, a ledger to re-derive, a residual to remember. The reports contain examples of both kinds. The sorting is this page's.

**Prevent the liability from being produced:**

- Generating a shared file instead of hand-editing it. Charter's index files had 128 edits and constant conflicts; after generation, none (CS3, hotspot C).
- Making a guard read the source of truth. After charter #293 a new refusal code needs no test edit.
- An allowlist that expires by construction. Charter's expected-red list failed on an unexpected red and on a stale entry, and was deleted when empty.
- A rule that limits new gates: "add a gate only when it can start empty" (core). Its effect is not separable from the release freeze.
- A no-suppression policy held at landing: 14 parked suppressions were removed before they reached `main` (charter). Six inline suppressions sit outside the register, and nothing detects them.
- Test vetting that retires low-value tests before they merge (charter: 27 pull requests with RETIRE verdicts).
- Decision records that decline to fix representation (charter ADR-0030, 0031, 0084, 0085).
- Checks that run over the whole tree. A later run re-checks whatever an earlier skipped run missed, so no backlog of unchecked changes builds up (charter review, on #579).

**Detect or correct after the liability exists:**

- Parity tests between two hand-kept copies. They detect drift and add a test to maintain.
- Shrink-only baselines and ratchets. They stop growth and leave the stock.
- Freshness checks by date, nightly escalation issues, realignment pull requests, review folds, residual narratives.
- Report-only checks. Two of charter's (a code-quality scan and timing budgets) were red or dead for days with nobody told (CS5 section 6).
- Meta-gates that check other gates.

**In between.** A fail-closed gate prevents a defect from landing. It can also produce its own liability, as the consolidation chain shows.

[HYPOTHESIS] The charter researcher's Hy1: "Duplicated facts held equal by tests are cheaper to remove by generation than to keep guarded." Two cases point that way. Nobody measured the cost.

### 7.6 What independence do adversarial subagent reviews provide?

[OBSERVATION] Every review in this operation was run by a subagent of the session whose work it reviewed: both rounds in both streams, and the review of this page. The charter reviewer found the same arrangement in charter's own pull requests since 25 November; the report adds that there "independence is nominal", and the reviewer calls it "a legitimate choice" and "not a violation". The participant notes it for the runners it dispatched.

[INTERPRETATION, this page] The reviews provide some kinds of independence and not others.

| Dimension | Provided? | Evidence |
|---|---|---|
| A fresh context: the reviewer does not carry the author's chain of reasoning | Yes, as far as the brief allows | Reviewers overturned headline claims: charter's two U0 flags; core's E5 for the consolidation loop; a double count in the core addendum |
| Return to primary sources | Yes, where the reviewer had access | The charter reviewer recomputed gate timing for all 271 merged pull requests and found a bypass the report missed |
| A different lens | Partly | Motive-laden words were found and removed. In charter's own project reviews (not this operation's), one lens checked fidelity to a relayed source instead of the fact, and pushed a document towards the source's error (I-09) |
| A different model, with different blind spots | No | Not stated in any research file. The aggregating session knows that this operation's sessions and their subagents ran on models of one family |
| A different principal | No | The author's session writes the brief, picks the reviewer and decides which corrections to apply |
| Different access or data | No | Same environment, same permissions, same missing transcripts |
| Review by the accountable human | Not yet | Nothing in this dossier has been reviewed by the Architect |

One more caution. Most corrections in the four research reviews lowered a severity, an evidence level or an urgency. Not all: the charter reviewer raised the bypass count from 5 to 14 and its level from E3 to E4, and raised N-2 from E2 to E3; the core reviewer found that head was red. The lowering may be because the drafts overstated. It may also be because the briefs asked reviewers to look for overstatement. A review brief that asks only for overstatement will not find understatement. The review of this page was asked to look for both, and most of what it found was understatement on the core side (see [adversarial review](./adversarial-review.md)).

### 7.7 Can enforcement and verification costs be reduced without weakening guarantees?

[INTERPRETATION, this page] The evidence says yes in particular cases, and it warns against doing it in general.

**Cases where the cost comes from the form of the check, and the reports name a route that keeps the guarantee:**

- Fix the routing so a scan runs where its failures originate (charter #696). Narrow a scan only through its existing allowlist.
- Generate the second copy instead of testing that two copies agree (charter refusal tables).
- Verify red and green by state instead of by commit order (both).
- Give the spawn ceiling documented headroom by an owner's ruling, keeping the ratchet (core). The researcher names the risk: "a looser ceiling hides real regressions".
- Review new private-name imports instead of adding a gate against them (core).
- Retire a transitional ledger only after each row is dispositioned (core).
- Match the signing policy to the landing method; align the harness's default trailer with the repository rule (charter).

**Cases where a cost-cutting proposal was withdrawn because it would weaken a guarantee.** The reviews caught four:

- Accepting a pull-request diff as closure evidence for a deletion. A diff proves a deletion once; a scan keeps proving it while parallel sessions rebase stale branches (charter report R6).
- Re-anchoring the spawn ceiling on wall-clock time. It would add timing flakiness (core report R3).
- Removing the gate bypass outright. Under single-account operation it would block every merge during a CI stall (charter review, section 8).
- Retiring a report-only timing probe that had been misread as asserting nothing. It would lose a trend (charter review, section 8).

The same review flags one option that stays on the list, restoring "when we can" to the fold rule, as "a softening".

**What must not be weakened.** The charter report lists: the contract compatibility check, the whole-pack round trip, the architecture rules with their controls, dependency verification, the fail-closed gate job, the behavioural twins of the name scans; and "Do not delete wording pins wholesale". The core report has no such list. [INTERPRETATION, this page] From its risk notes: the guards on data loss in consolidation, the archive-freeze gate, and the stock of private-name tests until each guarantee they hold is retired with its mechanism.

**A limit.** No cost was measured in time. "Reduce" is therefore unquantified. Every option in section 10 needs a named guarantee and a named owner before it is more than a candidate.

## 8. A participant's view

> [!NOTE]
> This section summarises the [participant analysis](./participant-analysis.md). Its author dispatched the engineering work and enforced several of the rules it discusses. By its own account it is biased towards noticing cost, mostly E1 to E2 with "a few cases" at E4, drawn from the pull requests that author dispatched, and has no frequency data. It was not given to the researchers.

[PARTICIPANT] Five claims:

1. Friction comes mostly from several guards defending one guarantee at different layers, each failing closed on its own terms.
2. Guards bind to a commit identifier, while authorisation is about content. Any rewrite that a guard asks for changes the identifier and voids a landing authorisation.
3. Agents read "preferred" as "blocking". The governance text rarely states severity or who may waive.
4. Thresholds attract work that stops just under the line.
5. The size of the governance text is itself an enforcement cost.

**What the research did with it.** [INTERPRETATION, this page]

| Participant claim | Research | Standing |
|---|---|---|
| Signing rework is the strongest case | Core: not corroborated in the repository. Charter: corroborated, and voided by the landing | Kept as two readings (section 7.1) |
| Commit-message rework | Core: no workflow runs the message linter; one test still keeps template subjects compliant with it (R7). One trailer rewrite is named by the participant only | Uncorroborated |
| "Preferred" read as "blocking"; no severity or waiver authority | Charter H5 at E3; core report section F says the same of deviation authority | Corroborated as a property of the text. Not as a property of how agents read: there are no transcripts |
| Thresholds attract work just under the line | The figures match the core report's (498, then a forecast of 497). Core review R3 does not support the reading: the ceiling was never raised and each breach met real optimisation | The interpretation is not supported; the figure of 497 is a forecast |
| Governance text size as a cost | Core E-10, E2 | Corroborated as an artefact; cost not measured |
| The consolidation reconciliation axes as the strongest loop candidate | The research did not examine the axes. It examined loops in consolidation as a whole: core H6 at E4, one clean loop | Not examined as stated |
| Checks placed only in the nightly let defects reach `main` | Core E-4. Charter's case is a path-routing gap, not a nightly-only check (I-07, #696) | Corroborated in core; a neighbouring mechanism in charter |
| The lexical gates and private-name coupling | The core research "weighted the lexical gates and private-name test coupling more heavily than I did" (the participant's own correction) | The research adds weight the participant did not give |

Most of the participant's individual items have no counterpart in the research and stay unverified. Among them: authorisation bound to a commit identifier; the approval-stamp, origin-freshness and topology refusals; the discovery-interview refusal; test-evidence sections; one adversarial review per pull request; changelog-fragment triggers; and the state of a third repository that neither stream examined.

## 9. Relationship to existing research

**Operation Independent Lives.** [OBSERVATION] The core addendum checked the write-up's claims against core at `f8affddd`; the charter addendum checked them against charter.

- *Reachability of core #8009.* Independent Lives had it "read, not run", reachable "only under a condition nobody verified". Core's own finding calls the sequence "the documented default". A reversal probe failed 2 of 2 with the fix removed. It was reachable, and it is fixed at head. **Contradicted and settled.**
- *The fix tests nobody had run.* The tests of six named fixes pass at head (115 of 115). The core researcher adds that a green fix test is not proof that the incident is fixed.
- *The abort defect ("D2").* Not reproduced. The documentary contradiction behind it is confirmed (core E-13). **Refined.**
- *The repair treadmill.* Independent Lives saw the full loop once in sixteen days. Over full history the core addendum first claimed three complete loops in consolidation and, after review, one clean loop. The review says this "favours" the earlier reading that fix work exposes old gaps. **Refined; both mechanisms operate.**
- *Removal decides alone, from proof that content is safe.* Corroborated for core's destructive guard. Continued need is handled by exceptions added one incident at a time: two, after review.
- *A refusal whose named repairs do not clear it ("D1").* Unverifiable as stated. The class is corroborated by other core issues, two of them open: core #7791 (a waiver offered that cannot be applied) and core #4937 (refusals that exit 0).
- *Most broken guarantees had never been written down.* Refined for core: one stated guarantee is contradicted by core's own residual list. **Contradicted for charter's sample**: charter's broken promises were mostly stated in advance or stated as non-guarantees. What goes unstated there is consequences, interactions and the bypass. Whether the difference is real or comes from different samples is unresolved.
- *The count of 28 relayed fix-then-defect chains.* **Unverifiable** from core's records.
- *The lifetime hypothesis and this operation's proxy framing.* The core researcher calls them "complementary, not competing": one explains which responsibility is missing, the other why mechanisms multiply.

**Operation Legacy.** [OBSERVATION] Seven reports, read at second hand after the streams finished; the detail and every verdict are on [Legacy read against the findings](./legacy/legacy-correlation.md). Legacy is earlier understanding at earlier commits. What it changes here:

- *The abort defect (core E-13).* Legacy observed it through the real CLI at three baselines and saw the stranded commit "on no branch", surviving "only in the reflog" (L2 lines 293 to 300). It rates it a breach of a release gate and a blocker of the release candidate. Its scenario is wider than the window the core review describes. **Refines the evidence; the two ratings and the two mechanisms are kept side by side.**
- *The count of 28.* It is at L2 line 102, from a table of 28 rows that mix "caused", "exposed" and "residual" relations over 15 distinct fixes. **Traceable; it does not mean 28 defects caused by fixes.**
- *The repair treadmill.* Legacy lists "4 of 4" large landings followed by a nightly red, of unequal kinds, and concludes the pattern "holds for one class", recovery after a new refusal, and "does not hold for data loss" (L2 line 557). On 7 December: "the remediations themselves are converging; the scope-adding merges are not" (STATUS line 160). **Corroborates the core review's direction and names the class.**
- *Removal decides alone.* The shared guard "never considers live consumers" (L2 line 30); Legacy counts 11 retire-while-required cases, 5 confirmed. **Corroborates.**
- *Merge authority and review in core.* No required approvals, no reviews on the pull requests examined, one merge past a failing required check, four merges after a statement that authorised none. **Not covered by the core stream; the same gap the charter stream found.**
- *A green check that carries nothing.* One suite "selected 0 tests in the latest nightly, so its green carries no information" (L1 line 152). **A core instance of the commission's question that the core stream did not have.**
- *Legacy's own standard.* "Not sufficient on its own: an issue closure, a mocked test… or a green PR check" (L1 line 14); "A green nightly alone does not show fitness" (L0 line 288). [INTERPRETATION, this page] Legacy is a counterexample inside core to a blanket reading of the hypothesis: an effort that closed its integrity items on observed state.
- *The predecessor.* The core report took the architecture recovery assessment to be "possibly" Legacy. Legacy cites that assessment as prior evidence. They are separate.

Legacy is silent on private-name prevalence, gate counts, baselines, lexical gates as a class, red-first order and trailers. Those findings stand as reported.

**The Excavation report.** Still unpublished and unavailable to this dossier. This page quotes nothing from it.

**Charter's distinction between what is desirable, what is obligatory and what is enforced.** [OBSERVATION] This is the commission's emphasis, and both streams bear on it.

- In charter's doctrine, the non-negotiables are precise. Below them there is no severity scale, severity and remedy are not separated, and nobody is named to accept a deviation. Upstream guidance that grades itself ("default stance", "optional") is written into the charter as obligation, with an explicit override only for the mutation rule (charter report sections A.5 and F). **A second reading is kept.** The round-1 reviewer objects: a project charter tightening an upstream default "is operator discretion", the charter is canonical, and this is "a documentation gap at most"; the fold rule's strengths are "compatible", and the deviation authority is "implicit (operator)". The report did not adopt these points, and the addendum's later finding is "two unreconciled rulings". Both readings stand.
- In charter's *model*, the same collapse exists in data. A cascade turns a suggestion into a selection with no record of how it got there, by a stated ruling. Enforcement levels, scope and allowances are stored and served and never consulted. So there is almost nowhere in the representation to put severity, remedy or authority, and they live in prose (charter addendum, L6 and L7a, N-4).
- In core, some expectations are marked advisory in the charter. "In practice most technical expectations become blocking gates with no recorded proportionality step", and the authority to accept a deviation is a baseline file "that the implementing agent edits under a meta-gate" (core report section F).

**The proposed Compensatory Complexity Accumulation anti-pattern.** The proposed shape is: a limitation or a duplication is offset by another mechanism, which then carries its own upkeep, instead of the original choice being revisited. [OBSERVATION]

- Core: consolidation fits it, with two per-incident exceptions in the removal path (E3, n = 2 after review). The researcher does "not force it as the only model": essential complexity and release-push churn explain part of the growth.
- Charter: three instances in code (hand-kept refusal tables with a parity test; CI path expressions that mirror workflow paths, with a guard test; a divergence register in two forms with a test that they agree) and one in doctrine (restated copies that drift). It was **reversed once**, by generation.

[INTERPRETATION, this page] The pattern is supported as a description of particular places. It is a candidate, not an established anti-pattern: the instances are few, the classifications are the researchers', and no instance was shown to cause a failure.

**First Light delivery mapping.** The charter addendum checked its claims. Two are deliberate, stated decisions whose consequences are unstated (edge reasons dropped from the effective graph; cascade without provenance). One is a stated gap beside a stated promise the code does not keep (the pin). One is corroborated and unstated: applicability, scope and enforcement levels are stored and not used in resolution. One is corroborated in charter's own governance: guidance is restated locally because nothing can refer to it (16 restating tactics). One is contradicted: `overrides` is resolved on `main`.

**Other research in this repository.** The [architectural coherence](../architectural-coherence/README.md) research asks a neighbouring question. Neither researcher read it, and this page draws nothing from it.

## 10. Intervention options

**None is authorised.** The commission authorises no corrective implementation and no governance change. These are inputs to decisions, in the researchers' words where possible. "Preserve the purpose, not the ritual" is the commission's test for each.

| # | Option | Benefit claimed | Evidence | Risk the researchers name | Horizon |
|---|---|---|---|---|---|
| 0 | **No intervention** | No disruption; no new rules. In charter the three strongest loops are already stopped and the suite is mostly sound. In core, gate additions have fallen (a fall that coincides with the release freeze) and the loop is slow outside consolidation. | Charter report G0; core report section G | Charter: the bypass stays unqualified, the red `main` persists and can hide other failures, the name-scan loop stays live, the doctrine ambiguity stays. Core: head is red on the ceiling now and the release waits on it; the misleading sentence stays in the user guide; two data-loss residuals stay open; ledger and coupling costs keep charging. | — |
| 1 | Core: documented headroom for the spawn ceiling by an owner's ruling, before the next data-loss fix | Guards stop paying a proxy cost inside data-loss paths | E-3 | A looser ceiling hides real regressions; keep the ratchet | U1 |
| 2 | Core: correct the abort sentence in the user guide or close the window; check the earlier probe with a second fixture | Removes a misleading assurance | E-13 | — | U1 |
| 3 | Core: new tests enter at the owning public boundary; private-name imports in new tests are reviewed, not gated | Stops new exposure | E-7 | Another gate would repeat H4 | U1 |
| 4 | Core: red-first is verified by state, not by commit order (a charter text change) | Removes the reason to rebuild order | E-1, E-2 | None to assurance, per the researcher | U2 |
| 5 | Core: a context escape for text-matching gates, or semantic checks | Ends rewording to pass a scanner | E-5 | Gate weakening if done carelessly | U2 |
| 6 | Core: a sunset for transitional ledgers, after a row-by-row disposition | Removes recurring re-derivation | E-6 | Losing a live pin | U2 |
| 7 | Core: move residual narratives out of the agent file into decision records, keeping pointers | Smaller session context | E-10 | Losing warnings agents rely on | U2 |
| 8 | Core: a cause field when a nightly-red issue is closed by hand | Makes the treadmill question answerable | Addendum N2 | — | U2 |
| 9 | Core successor design: avoid the destructive window instead of proving around it | Collapses several proofs over one guarantee | E-9 | Large | U3 |
| 10 | Charter: fix the red `main` and the routing gap | Removes the obstruction; keeps the guarantee | I-04, I-07 | Low | U2 |
| 11 | Charter: state what the gate guarantees, including its interactions and the bypass exception. Reconcile the merge queue with the ruleset, in one of two directions: restore the queue the decision record prescribes, which the reviewer says "makes 'merge before the gate completes' impossible", or amend the text to match the ruleset. Keep the bypass for outages; export the bypass log, which is retained for about a month | Honest qualification; with the queue, a stronger guarantee | I-06, review section 8, addendum | Removing the bypass can block emergency fixes. Amending the text alone leaves the enabling condition of the bypasses in place | U2 |
| 12 | Charter: generate the refusal status tables from the contract, or amend the decision record to say they are held by coverage-dependent parity | Turns a proxy into a guarantee, or an honest claim | I-12 | Touches a non-negotiable; needs care | U2 |
| 13 | Charter: carry out the ADR-0085 landing checklist | Closes N-2 | N-2 | — | U2 |
| 14 | Charter: retire stale assurances in the docs | Removes misleading assurance | I-13, section 3 | None | U2 |
| 15 | Charter: align the harness's default attribution with the trailer rule | Stops recurring violations without rework | I-02 | None | U2 |
| 16 | Charter: make the pre-review gate resolvable, or stop treating lane status as review evidence | Removes misleading lifecycle assurance | I-08 | — | U2/U3 (report); U3 (reviewer) |
| 17 | Charter semantics: a severity scale; severity, remedy and deviation authority kept apart; the two fold rulings reconciled; squad optionality stated; which layer wins between a step contract and a ruling | Proportionate review | H5, G7 | Under-correction lets minors accumulate, the operator's stated concern; the reviewer calls restoring "when we can" "a softening". A prose fix alone can drift again: the gap is also in the model | U3 |
| 18 | Charter: a signing policy that matches the landing method. If DIRECTIVE_029 is revisited, narrow it to unattended work; do not drop it, because the CLI's unsigned automation relies on it | Ends a vestigial practice | I-01, N-1 | — | U3 |
| 19 | Charter: retain lane branches, or cite a retained red commit or CI link, so red-first claims can be checked | Checkable claims | I-05 | Slightly noisier history | U3 |
| 20 | Charter: a class-size signal beside the method-level limits, report-only | Shows where the weight moved | I-14 | "New gate = new proxy" | U3/U4 |
| 21 | **Deferred by the researcher:** retire core's stock of private-name tests | Lower obstruction | E-7 | "Very large; high risk of losing guarantees". Only alongside mechanism retirement, guarantee by guarantee | U3/U4 |

Withdrawn after review, and not offered: a pull-request diff as closure evidence; a wall-clock ceiling; removing the bypass; retiring the timing probe (section 7.7). No option above reintroduces one of them.

### 10.1 The core options beside the Legacy release plan

[INTERPRETATION, this page] Core has a documented plan for its release candidate and its stable release. It is summarised, with its rulings, milestones, gates and caveats, on [the Legacy release plan, read with the findings](./legacy/legacy-release-plan.md). Read beside the options above:

| Option | What the plan gives it | What follows |
|---|---|---|
| 1, spawn-ceiling headroom | No milestone. Legacy's status of 7 December recommends the opposite direction: "Do not raise the ceiling: under the earlier policy, budget regressions are fixed, not waived" (STATUS line 325) | Two directions are on the table. The plan's two pending data-loss fixes add git reads and must pass a nightly that enforces the ceiling. Nobody has measured the headroom they need |
| 2, the abort guarantee | Closing the window is a blocker of the release candidate in the plan (item B1), not landed by 7 December. The user-guide sentence is not in the plan | Legacy's bar, before the candidate, is earlier than the core addendum's, before the stable release. The second-fixture check the option asks for is partly met: Legacy observed the defect at three baselines, though always with one lane |
| 3 to 7, tests at the boundary, red-first by state, lexical gates, ledgers, the agent file | Nothing. They are outside a release-qualification plan | No release milestone attaches to them. Legacy's own evidence is by state, which supports option 4 by example |
| 8, a cause at nightly-red closure | A neighbouring rule: "Issues are closed only with this run's links" (RC9 line 116) | A run link shows a fix was qualified. It does not record the cause |
| 9, the successor design | The successor line is named and approved, with no content | L2 offers a diagnosis that fits the option, "not as a design" |
| 0, no intervention | — | Its core risks are understated above if read alone. On 7 December the candidate was "not cut and not qualifiable", with blockers beyond the Crime Scene findings |

The plan's own qualification checklist is sorted into proxies and verified states on the same page. Its closing evidence for the integrity items is observed state.

## 11. Pattern and education candidates

These are kept in three groups, as the commission asks. An item moves up a group only when evidence moves it.

**Observations** (seen, with a source):

- O1. A landing that rewrites history voids properties recorded on commits: signatures, red-first order, authorship. Seen in charter (I-01, I-02, I-05) and in core (E-1, E-2). Reported for Wayfinder's own landing in the Cartography handover; not verified by the researchers.
- O2. A "no legacy" rule together with a rule that closure needs "the file or scenario that shows the behavior" produces name-absence tests for deletions (charter I-04).
- O3. A metric adopted as a backstop became an acceptance criterion within days (charter I-03).
- O4. Upstream guidance grades itself ("default stance", "optional"), and the charter states the same practices as obligations, with a stated override for one of them (CS5 section 4.1). Whether that is hardening or the operator's discretion is an interpretation, and the report and its reviewer differ (section 9).
- O5. A review lens that checks fidelity to a source can push a document towards the source's error (charter I-09).
- O6. Assurance statements in pull-request bodies ("signed", "all folded", "red first") are self-graded and not checked against `main` (charter).
- O7. A rename-against-mutation probe pair is a cheap measure of how much a test set reacts to form compared with behaviour (core, probes P1 and P2).
- O8. A text-matching gate made authors reword prose in both repositories (core E-5; charter I-04). In core the prose was correct. In charter that is contested.
- O9. A stated guarantee and its documented exception can sit in different documents for different readers (core E-13).
- O10. A release rule can postdate the practice it forbids: "no waiver" was ruled after every earlier candidate had been published with the check skipped (Legacy; not checked by the Crime Scene streams).
- O11. A green check can be green because it selected nothing (Legacy, one core suite).
- O12. A fix for one liability was recorded creating another through a text check: references with "no deleter" and no printed way to remove them (Legacy, a prototype).

**Hypotheses** (not established):

- Hy1. Duplicated facts held equal by tests cost more over time than generating one from the other (charter). Two supporting cases; cost not measured.
- Hy2. An undefined severity scale with one uniform remedy below a threshold draws review effort to the cheapest findings (charter).
- Hy3. Parallel autonomous sessions spread a proxy by precedent: "the precedent had one" (charter).
- Hy4. A rise in the ratio of test churn to source churn at a governance change reflects instruction-driven test production (core; untested, with a proposed comparison).
- Hy5. Text-matching gates lead to gates that police other gates (core; 109 of 310 gate files inspect verification, not source).
- Hy6. Compensatory Complexity Accumulation is a general pattern and not a description of a few places (section 9).
- Hy7. The friction loop the participant describes, from incident through guard, residual, escape hatch and document growth back to incident. The participant marks it "not established"; the link back to new incidents was not shown.
- Hy8. Core and charter differ because of language tooling, age or exposure (section 7.3). None was tested.
- Hy9. In core, commit order is mostly rebuilt by compaction. It "fits" 65 of 122 pairs authored within two minutes; the core review calls that an inference, and author dates can be reset.
- Hy10. The three signing readings look at different layers and are compatible (section 7.1).

**Established insights** (in these repositories, at these baselines, and no wider):

- Retro-ordered red-first commits exist in core and are rare: 2 of 122.
- In charter, the landing regroups commits, so commit order on `main` is not evidence of test-first; 8 of 9 cited red commits survive off `main`.
- In charter, the landing method strips signatures: 9 signed commits of 2,477, all early web merges.
- In one probed core case, checking red and green by state was cheap and worked. One case. Legacy did the same for its own fixes, and found one fix whose tests were red at the earlier commit only because an import failed.

**Candidate teaching material:**

- Core #5708: an honest commit that rewords user-facing help to satisfy a scanner, and files the structural fix. In the core researcher's words, "'Preserve the purpose, not the ritual' in one diff."
- Charter's mutation ban of 20 November: a metric's role kept and its use removed, with named exceptions and a named approver.
- Charter's expected-red list: a transitional allowlist that retired itself.
- Four questions drawn from the reports. Does this per-commit or per-pull-request property survive the landing method? Does this guard against reintroduction have a named behavioural twin? Is the metric's role (backstop) kept apart from its use (criterion), and who may change that? Can the check an assurance cites be read again after landing?

## 12. Corrections register, in brief

The full register is in [corrections](./corrections.md). These are the changes that altered a headline.

| Stream | Original finding | After review |
|---|---|---|
| Charter | Gate bypass: U0, E3, 5 cases | U2, E4. 14 of about 243 merges; 2 ended red; none since 13 November; a merge queue prescribed and absent |
| Charter | Gate fail-open (#579): U0 | U3/U4. Found and fixed by the project; later whole-tree runs retire the residual risk |
| Charter | "False" signing claims in two pull requests | True when written; invalidated by the landing |
| Charter | Retired-name scans: redundant, E5; accept a diff as closure evidence | Legitimate guards; E4; the root cause of the red `main` is routing; the diff proposal withdrawn |
| Charter | Words such as "gamed" and "chasing" | Removed as motive language |
| Charter addendum | A `required` directive "ran against" the signing rework; reclassify the incident | E1 for that claim; classification unchanged; a contributing cause only |
| Charter addendum | The fold rule's three strengths are copies that drifted | Two unreconciled rulings, each written to all its copies at once |
| Core | Consolidation loop: E5 | E3/E4 in round 1, because the last links rest on an unmerged pull request and on an episode that partly found a real bug; E4 after round 2 |
| Core | Spawn ceiling "hugged", "wrong platform"; margin of 3 | A deliberate proxy never raised; head is red; the margin is a forecast; the wall-clock option withdrawn |
| Core | Private-name shares of 35 to 40% by subsystem | Unions of two categories; imports alone are 12 to 30% |
| Core addendum | Three per-incident exceptions; three complete loops | Two exceptions (E3); one clean loop (E4) |
| Participant | Commit-message and signing rework in core; "thresholds attract work that stops just below the line" | Not corroborated in core's repository; the reading of the ceiling is not supported by core review R3 ("hugged" was the core draft's own word) |

## 13. Limits

These apply to everything above.

- **No session transcripts and no briefs.** Motive cannot be known and is not stated. Conduct is read from commits, pull-request bodies, records and timestamps only.
- **Association is not causation.** No mechanism was shown to cause a defect. Before-and-after readings are confounded by release freezes, activity changes and changes in the kind of work.
- **Targeted samples are not prevalence.** The probes used files chosen because they show the mechanism. The pull-request samples are small. Only the counts that the reports call full-population counts describe a population, and those are counts of a property, not of low value.
- **The Wayfinder dossier was not read by the researchers.** Both were refused read access to this repository by their session's permission policy. Claims that exist only in the Independent Lives dossier are marked unverifiable in the addenda.
- **The Legacy reports were not available to the researchers or to the review.** They were read afterwards, at second hand, by three readers; the aggregating session checked quotations by search and did not read them end to end. Nothing in them was checked against core. They speak of earlier commits. **The Excavation report is still unavailable.**
- **The Legacy revision of this page was not independently reviewed.**
- **Read, mostly not run.** Core: 5 test files and 2 historical commits in round 1; 13 fix-test files and one reversal probe in round 2. Charter: six probes in one module; one further probe timed out; round 2 ran nothing.
- **Two researchers, two methods.** Figures from the two streams are not comparable without care (section 7.3).
- **Reviewers were subagents of the sessions they reviewed** (section 7.6). That includes the review of this page.
- **The aggregation verified nothing in core or charter.** This page checked each statement against the research files and nothing else. One exception is marked where it occurs: the list of decisions in section 14 comes from the dispatch brief for this page. The files' integrity was checked by hash on receipt; the [hub](./README.md#provenance-of-the-files) has the detail.
- **Dated.** States of issues, pull requests and builds are as of 7 and 8 December 2026 and were not re-checked.
- **Not reviewed by the Architect.**

## 14. Open decisions for the operator

These are kept apart from the findings. A finding says what was observed. A decision belongs to the person with authority to make it. This page recommends none of them.

**Decisions named in the dispatch brief for this page:**

| Decision | What the research adds | Source |
|---|---|---|
| The spawn-ceiling headroom in core | The ceiling is a deliberate early warning and was never raised. Head was red when examined. The option to change what is measured was withdrawn at review; the remaining option is in section 10, row 1, with its risk. Legacy's status report recommends keeping 500 and fixing in product code (proposed, not ruled). The plan's pending data-loss fixes add reads. | Core E-3, R2, R3; STATUS line 325; ADD line 213 |
| Core #8028, the rollback guarantee mismatch | The dispatch brief names this issue and says it is already ruled. No research file mentions it, and the core review confirmed that no open issue tracked the matter at the baseline. This page saw neither the issue nor the ruling. The research confirms the documentary contradiction, widens it to automatic rollbacks and tightens the mechanism. Legacy observed the defect at three baselines, describes a wider window and makes its fix a blocker of the release candidate. No file shows the defect or its fix at the Crime Scene head. | Core E-13, R2-4, R2-5; L1 lines 306 to 313; L2 line 178 |
| The charter gate bypass and the merge queue | The bypass is the operating model under one account. A queue is prescribed by a decision record and absent from the ruleset since 1 November. The bypass log is retained for about a month. | Charter I-06, R10 |
| The charter red `main` (charter #694, #696) | The issue itself names routing as the proximate cause; the scan's scope over dated plans is the second factor. | Charter I-04, I-07, R6 |
| ADR-0085 decision 7 follow-through | The checklist asks for a citation in two schema files and a rewording of one journey; none was done, and the landing did not record that. | Charter N-2 |
| The scope of DIRECTIVE_029 | Named by 15 of 18 built-in step contracts, never selected by charter, surfaced to sessions only as an unresolved identifier. Whether it covers these cloud sessions is contested. The CLI's unsigned automation relies on it (section 10, row 18). | Charter N-1, R2-1, R2-8 |
| A vocabulary for severity, remediation and deviation authority | Missing in charter's doctrine and, in part, in its model. Core has the same gap for deviation authority. | Charter H5, N-4; core report section F |

**Decisions the Legacy plan already asks of the operator**, and that the findings bear on. Legacy lists eight product decisions and eight batch decisions; "None explicitly ruled" by 7 December (STATUS line 129). Three meet a Crime Scene finding:

- The nightly gate against the waiver history: restore the gate on a tag push, or record an exception to "no waiver" (Legacy's OD-3).
- Merge authority, and whether four merges made after a statement that authorised none are ratified (Legacy's P-5 and OD-6).
- Which residuals are acknowledged as known limitations, the two open data-loss residuals among them (Legacy's OD-4).

**Further decisions the research raises:**

- Whether red-first is to be verified by state, and how the two core rules that conflict are reconciled (core).
- Whether a signing policy exists at all, and at which point it applies: per commit, or at the landed result (charter; also the participant, for core).
- Whether the two charter fold rulings of 22 and 25 November are one rule or two.
- Whether lane status may be presented as review evidence while the pre-review gate cannot run (charter).
- Whether cascade-as-selection is a defect or a choice: "a values question for the Architect, not resolvable by evidence" (charter addendum).
- Whether amending an accepted decision record in place counts as editing it (charter addendum, open contradiction 5).
- Whether cause is to be recorded when a nightly-red issue is closed (core).
- What the open nightly-red issue core #8027 is. It is in the core data and in no report.
- Whether "independent" may describe a review by a subagent of the working session, and what review the accountable human does (both; section 7.6).
- Whether this dossier is suitable to stay in a public repository as it stands. The [hub](./README.md#public-suitability) says what was checked and what was changed.
