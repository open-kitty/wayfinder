---
title: "Operation Independent Lives: synthesis"
description: The synthesis of Operation Independent Lives - what the incident, semantic, scenario, causal and realisation reports support, what stays hypothesis and what stays open.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 0
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The synthesis of
> Operation Independent Lives, as revised after the independent adversarial
> review. It has not yet been reviewed by the Architect. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Revised after independent review.** The first draft of this page was
> checked against its sources by an independent adversarial reviewer, as the
> commission requires. The reviewer found three statements wrong or unconfirmed
> at the baseline and several labels too strong. This page has been corrected.
> The review is in [adversarial review](./adversarial-review.md); its line
> numbers refer to the first draft, not to this page. What was done about each
> finding is in [corrections](./corrections.md).

# Operation Independent Lives: synthesis

This page answers section 6 of the [commission][commission]. It stands on the sibling reports. Every substantive statement carries one label from the [common brief](./researcher-common-brief.md) and cites the report and finding it rests on, for example "WP1a 15". Here **[OBSERVATION]** means "read in the cited sibling finding", which gives its own baseline: Core `open-kitty/spec-kitty@831a3271` unless it says otherwise. The source references and baselines are in the [evidence register](./evidence-register.md).

Three conventions were added in the revision.

- **Re-read for this revision.** Where the [review][rev] corrected a statement about Core, the lines it names were read again in Core at `831a3271` before the corrected statement was written. Those statements say "re-read for this revision" and link to the lines. Nothing was run for this page, in the first draft or in the revision.
- **[RELAYED]** stands in place of a brief label where a statement rests only on the [relayed findings][R]. Those are one writer's paraphrase of unpublished reports. No researcher observed what they describe and no reader can check it.
- **"Review"** with a finding name, for example "review M1" or "review (c)", cites the [adversarial review][rev].

The reports cited: [WP1a][1a] (incidents #7931 and #7881), [WP1b][1b] (incidents #8009 and #7300), [WP2][2] (semantic distinctions), [WP3][3] (capabilities and guarantees), [WP4][4] (scenarios and counterexamples), [WP5][5] (causal investigation), [WP6][6] (existing realisations) and the [relayed findings][R]. The candidate pages discussed: [operational coordination][oc], [collaborative execution][ce], [work context][wc], [operational awareness][oa], [interaction semantics][ix], [behavioural influence][bi], the [collaboration catalogue][cat] and the [questions][q].

Terms used: a *Mission* is one coordinated piece of work in Spec Kitty Core. A *work package* is a unit of it. A *lane* is a branch and checkout in which work packages are done. `accept` validates a Mission. `consolidate` lands it on the target branch. The *coordination branch* holds a Mission's status records while it runs.

## 1. Executive synthesis

**The question.** [DECISION] The commission asks whether the operational difficulties of the existing execution layer reveal "missing or conflated responsibilities, inadequate collaboration contracts, implementation defects, or combinations thereof" ([commission][commission], section 3; a direction and a commission, not an accepted decision record).

**The answer, part by part.** Each part is a reading of evidence about one implementation on one workspace provider. None says what the domain should contain.

**Missing responsibilities: four candidates, none settled.** [INTERPRETATION] The reports name four things that no step, check or record in Core answers for. They are listed in the order the reports raise them, not ranked.

1. *Whether a dependant or a pending operation still needs a thing that is about to be retired.* [OBSERVATION] Read at the baseline, not run: no check before a removal asks whether a dependent lane or a pending operation still needs the thing, with one exception. One predicate names the fully cancelled lanes that a live lane depends on. It is called from `accept`'s cleanup, which then keeps such a lane, and from `consolidate`'s refusal (WP3 24; WP6 5.2; review M1 and check 2; re-read for this revision at [`reconciliation_kernel.py:212-227`][c-kernel]). [OBSERVATION] Core does have other holds that are about current need or use, also read and not run: `consolidate` keeps every lane after a coordination teardown refusal, "left in place as evidence"; the prune keeps a Mission-owned lane unless the Mission is released, and keeps it while a consolidation record is active; obligation O2, "No live process", is a check of current use (review M1; re-read at [`lane_cleanup.py:340-358`][c-kept], [`landed_worktrees.py:451-452`][c-prune] and [`485-510`][c-released], and [ADR 2026-11-06-1, lines 55-64][c-oblig]). [INTERPRETATION] So the statement that fits the code is narrower than a claim that no check asks about need at all. Its source labels even the general form an interpretation (WP1b 35), and so does this page. [INTERPRETATION] #7931 passed through that gap and is closed for one caller (WP1a 19, 26). #8009 is read as passing through it; the sequence was not run (WP1b 23). Whether this is a missing capability or an unexposed use of data Core already holds is unresolved (WP6 7.1).
2. *A boundary that says which Mission owns which path.* [INTERPRETATION] In #7887, #7929 and #7930, landing one Mission changed another Mission's records. The reports class it as one defect with several routes, or as ordinary (WP5 row 14; WP6 8.4; WP3 26). [RELAYED] The writer of the relayed findings calls it the strongest counterexample to the lifetime hypothesis that they know, and names the cause as the absence of a per-Mission ownership boundary on paths (relayed, section 6). [OBSERVATION] Core's fix carries a stated limit: "Another Mission's other planning files are not judged" ([`7929.fixed.md`][c-7929], re-read for this revision).
3. *Who owns a file that two branches both author.* [INTERPRETATION] In "D1" two checks disagree about a file that both the target and the coordination branch write. WP1b calls that "a question of who owns a document, not of lifetimes" (WP1b 30).
4. *Who owns removal.* [OBSERVATION] A draft research note in Core, dated 2026-11-06, records that "No step owns removal". At the baseline `accept` in pull-request mode does remove lanes (WP6, counterevidence). [INTERPRETATION] WP6 reads the cleanup in `accept` as an answer to that missing owner. Its introducing commit was not verified.

**Conflated responsibilities: five candidate sites, beside six pairs that are kept apart.** [INTERPRETATION] Each of the five is a reading of what one record, branch or reference is used for. What is observed at the baseline is the content of the file or the code that reads the reference. That it is a conflation is the reporter's interpretation in every case.

1. *The lane branch.* One branch stands for a group of work, a dependency node, an environment, a carrier of contribution and evidence (WP1a 5). The availability of an upstream lane branch to later readers is where WP6 finds most of its cases (WP6 4.1 to 4.3 and counterevidence).
2. *The workspace context record.* [OBSERVATION] One file per lane holds the work-package id, the branch, the base commit, the declared dependencies and the active work package (WP6 4.4). [INTERPRETATION] Core's maintainers already moved one fact out of it because the record's life was wrong for that fact (WP6 4.4).
3. *The review lock.* [OBSERVATION] It lives in the lane's checkout. A proposed, not accepted, amendment in Core says it "moves to a location that survives a release" (WP6 4.6). [INTERPRETATION] A fact about review activity is bound to the environment (WP6 4.6).
4. *The landed-coordination reference.* [INTERPRETATION] It is evidence of what a landing covered, read by a later command. In Git it also keeps those commits reachable. Withdrawing the evidence withdrew the reachability (WP1b 31, 32). This one is Git-specific as worded (WP1b 36).
5. *The coordination branch.* [INTERPRETATION] It is the place other operations record status while work continues, and a thing `consolidate` deletes when it finishes (WP1b 29). [RELAYED] The relayed findings put it as the coordination branch being "treated as owned by one consolidation attempt" (relayed, section 6).

[INTERPRETATION] Against these, WP6 reads Core as already keeping six pairs of lifetimes apart: contribution from environment, evidence from environment, approval from integration, terminality from acceptability, claiming from workspace creation, and retention from removal (WP6 2.1 to 2.7). That reading is by reading only; nothing was run (WP6, limits). [OBSERVATION] One of the decision records it rests on, ADR 2026-04-03-2 on approval and integration, has a `status: Superseded` header, with a note that its core decision "remains in force" (review, minor 1 and check 5; re-read at [the record][c-adr0403]).

**Inadequate collaboration contracts: yes, in three different ways.** [INTERPRETATION] The violated guarantees fall into three kinds, and the difference matters (WP3 33; review, minor 2).

- *Stated guarantees.* Three were stated before their incident, and all three are statements about recovery: the repair that the "D1" refusal names, the abort wording behind "D2", and the recovery source that the #7931 refusal names (WP3 33). The "D2" case is arguable: see section 3.
- *Stated non-guarantees.* #7300 was a named open residual of an accepted Core decision. The guide disclaims in general what #7881 broke (WP1b 2; WP1a, table F; review check 19). In these cases Core had said that it did not promise the thing.
- *Implied guarantees.* The rest were implied, or were first written down by a fix or an operator ruling (WP3 33).

[INTERPRETATION] Behind #8009 are two documented workflows that were never reconciled (WP1b 24, 28). The pages behind this were read through a summarising tool.

**Implementation defects: yes.** [INTERPRETATION] The reporting researchers class the incident rows as follows. This is their classification, row by row, and no share or majority is claimed for any class.

- *Ordinary or local defects:* #7881 (local, with an interaction as its trigger), #7936, "D1", #7954 and #7955, and #7941 as a local consequence of a fix (WP1a 25, 27; WP1b 15, 32; WP6 8.4).
- *Interaction-related:* #7300, "D2", #7931, #7956 and #8009 (WP1b 8, 21, 28; WP1a 26, 27).
- *Boundary or ownership:* #7887 with #7929 and #7930 (relayed, section 6; WP5 and WP6 class it as ordinary), and the structural part of "D1" (WP1b 30).
- *Races between writers:* #7300 and #7940, which need a second writer during a landing (WP5 15; WP1b 8). #7940 is also a second implementation of one decision that a fix did not cover (WP5 row 6).
- *Not classified or unresolved:* #7935, #7944, #8010, #8011 and the relay-only cases.

[INTERPRETATION] That the lifetime hypothesis does not explain a row does not make the row an implementation defect. The rows the hypothesis does not explain include an ownership boundary, a shared rule with an unowned input, and two implementations of one decision (review M3). [OBSERVATION] Two defects are open at the baseline and were reproduced by probe, each in one fixture: "D1" and "D2" (WP1b 11, 17).

**Combinations: yes.** [INTERPRETATION] #8009 joins an unreconciled contract, a guard that proves preservation only, and a judgement about how the Mission lands that the cleanup does not use (WP1b 28, 33; review M5; section 5). "D2" joins a restore rule that compares a tip and not ancestry with one reference doing two jobs (WP1b 31).

**The adviser's lifetime hypothesis.** [DECISION] The commission says the hypothesis "is supported by historical incidents but is not established as the universal cause of execution-layer defects" ([commission][commission], section 4). [INTERPRETATION] The reports agree with that, at the level of families of incidents. The hypothesis explains one family: the lane branch and its recovery reference as read by later operations (#7931, its recovery reference with #8011, and #8009 as read). It partly explains another: the coordination branch and the landed-coordination reference (#7300, "D2", #7956). It does not explain the rest: the ownership-boundary case, the second entry point, the missed cases and the test and budget defects (WP3 26, 32). [INTERPRETATION] No ratio is given. WP3 counts sixteen rows in its own table and calls that "a count of rows in one table, not a rate" (WP3 32). The count depends on how the rows are cut; section 3 says how. [HYPOTHESIS] Several reports reached a narrower statement: operations that retire a thing decide alone, from a proof about preserved content, and nothing says who else still needs it (WP1a 28; WP1b 35; WP5 11; WP6 7.1; and, [RELAYED], section 6 of the relayed findings). [INTERPRETATION] That convergence is weaker than it looks, and the reports did not arrive at it independently. WP1b and WP5 had read WP1a. WP5 had read the relayed findings. WP1a, WP1b and WP6 read the same code. The relayed version cannot be checked. WP1a says of its own version "Four records are too few to establish this" (WP3 25; review (a)). [INTERPRETATION] As a general account the narrower statement also fails: it explains a family, not the field (WP3 26). As a universal statement about Core's checks it is wrong at the baseline (review M1).

**The Architect's expectation.** [INTERPRETATION] It is supported, within Core at the baseline and for Git-hosted Missions, by reading and not by running. WP6 reads six pairs of lifetimes as kept apart, with the Superseded header noted above (WP6 2.1 to 2.7; WP1a and WP1b, counterevidence; WP4 scenario 8). [INTERPRETATION] One source needs a caveat. WP4 says "The conflation observed was in one cleanup path, now changed" (WP4, finding 2). That holds for a cancelled lane that a live lane depends on. For approved lanes the coupling of acceptance to lane removal is current at the baseline, by reading (review (g) and check 4; WP6 4.1). [OBSERVATION] A conflicting source remains: Core's own recovery assessment gives several of these mechanisms a remove or replace disposition, on a different premise (WP6, counterevidence).

**The repair-treadmill hypothesis.** [INTERPRETATION] Each link of the loop has at least one instance. The whole loop was seen once, and severity fell at each turn (WP5, section C and finding 10). [INTERPRETATION] In the sixteen days of history available, the dominant pattern was not a fix causing the next defect but fix work exposing a gap that was already there (WP5 5, 6). [OBSERVATION] Balancing effects are demonstrated (WP5 12). [RELAYED] The relayed investigation calls its own finding "mixed" (relayed, section 5). [INTERPRETATION] The loop is neither shown to drive the layer's defects nor shown to be absent (WP5, section F).

**Unresolved questions that matter most.** [INTERPRETATION] Whether continued need is a concern of the domain at all, or an artefact of how one Git-hosted realisation stores its evidence (WP2 4.2; WP3 29). Whether an ownership boundary between undertakings, and concurrent writers to a shared record, are concerns of the domain or properties of one realisation (WP3 26; WP5 15). Whether the five named things are things or roles (WP4, open question 1). What "dependency" means on Wayfinder's pages (WP2, open question 2). Which implied guarantees are intended (WP3, open question 1). Whether the loop's last link recurs over the full history (WP5, open question 1). Fulfilment was not tested by any incident (WP3 B11).

## 2. What is supported, what is hypothesis

[INTERPRETATION] The table sorts the main statements by standing. "Observed" means observed by a researcher at `831a3271`, by reading unless a run is named. "Decided in Core" means an accepted decision record of Core: it is evidence about the existing implementation and not Wayfinder architecture. The word "established" is not used for anything that rests on reading alone.

| Statement | Standing | Rests on |
|---|---|---|
| No check before a removal asks whether a dependent lane or a pending operation still needs the thing, except one predicate for a cancelled lane that a live lane depends on. Core has other holds about current need or use. | Observed at the baseline by reading; not run. The general form is an interpretation in its source | WP3 24; WP6 5.2; WP1b 35; review M1 |
| #7931's behaviour is not reachable at the baseline through pull-request-mode `accept`. | Observed: reading and unit tests run; the nightly end-to-end test was not run | WP1a 19 |
| #8009's behaviour is open at the baseline. | Interpretation from two code sites and a summarised page. Sequence not run. Reachability depends on a condition nobody verified | WP1b 23; WP6 7.3; review, minor 3 |
| "D1" and "D2" are open at the baseline. | Observed by probe, one fixture each | WP1b 11, 12, 17 |
| Core keeps six pairs of lifetimes apart (listed in section 1). | Interpretation of what was read; not run; one record has a Superseded header | WP6 2.1 to 2.7; review, minor 1 |
| Removal of a lane discharges eight named proof obligations; consolidation refuses when a fully cancelled dependency lane cannot be read; completion commands gate before they mutate. | Decided in Core, by accepted records | WP6 2.5; WP1a 12; WP1b 2; review check 5 |
| A Mission begins by commitment; termination, fulfilment and objective achievement are distinct; allocation and taking-on are candidate distinct acts. | Direction of the Architect, not an accepted decision record | Commission, DA-08, DA-10, DA-12 |
| Most violated guarantees were not stated before the incident; two were stated non-guarantees. | Interpretation | WP3 33; review, minor 2 |
| Every pair among completion, acceptance, incorporation, fulfilment and retirement comes apart somewhere. | Interpretation, from unsourced illustrations and constructed scenarios | WP2 5.2; WP4 13 |
| The same decisions legitimately collapse into one act in some kinds of work. | Interpretation, same basis | WP2 5.5; WP4 13 |
| The lifetime hypothesis explains one family of incidents, partly explains another and does not explain the rest. | Interpretation | WP3 26, 32 |
| The cross-Mission case is a missing ownership boundary and not a lifetime problem. | Relayed interpretation; consistent with two reports and with Core's changelog | Relayed, section 6; WP5 row 14; WP6 8.4 |
| #7300 and #7940 need a second writer during a landing and no entanglement. | Interpretation | WP5 15; WP1b 8, 29 |
| Deliberate retirement is one of several ways a required thing stops being available. | Interpretation by reasoning; thin observed support | WP2 9.3; WP3 27, 28 |
| Retirement decisions in general lack a question about need, and that is the cause of the retirement defects. | Hypothesis | WP1a 28; WP5 11; WP3 25, 30 |
| Continuity of required availability is a concern of the domain, with someone who owes it. | Hypothesis | WP3 29 |
| Each link of the treadmill loop has at least one instance; the full loop was seen once. | Interpretation of observed commits and summarised pages | WP5, section C |
| The loop is a standing reinforcing cause. | Hypothesis; WP5 grades it no higher than plausible | WP5, links L4 and L5 |
| The counts of fix chains, deleters, source growth and severity. | Relayed only | Relayed, sections 4 and 5 |
| Whether "D1" and "D2" as probed are the defects the unpublished report defines. | Unresolved | WP1b, scope and open question 1 |
| Whether "D2" breaks a stated guarantee or falls under a residual Core documents. | Unresolved | WP1b 18; review, minor 2 |
| Whether the missing question about dependants is a capability gap or an exposure deficiency. | Unresolved | WP6 7.1 |
| Whether the five are things or roles; whether selection is a disposition; whether "consolidation" has a domain-independent core. | Unresolved between WP2 and WP4 | WP3, open question 8 |
| Whether the original #7881 branch was never created or was deleted by `accept`. | Unresolved; the public record conflicts | WP1a 8 |

### Contradictions between the reports

[INTERPRETATION] The [evidence register](./evidence-register.md), section 7, lists the differences between the reports. The review checked eight of them. Each is given here with the side the code supports where the review settled it. The reports themselves are kept as written, with correction notes; see [corrections](./corrections.md).

- **(a) Whether the reports reached the narrower hypothesis independently.** WP1b says "WP1a reached the same view independently" (WP1b 35), and WP5 uses the same word. [INTERPRETATION] They did not: WP1b and WP5 had read WP1a, and WP5 had read the relayed findings (WP3 25; review (a)). This page treats the agreement as one line of reasoning seen several times.
- **(b) #7300 against the lifetime hypothesis.** WP1b reads it as "Mostly counterevidence", a race (WP1b 29). [RELAYED] The relayed findings count it as support (relayed, section 6). [INTERPRETATION] Not settled. This page reports it as partly explained and disputed (review (b)).
- **(c) Who cleared the lane-tip reference in #7931.** Core's changelog says the cleanup in `accept` was "deleting its branch and lane-tip ref", and WP6 4.1 quotes it as an observation. WP1a 16, WP5 row 13 and the relayed findings say the reference is normally already gone. [OBSERVATION] The code supports the second reading. The terminal hook clears the reference once every work package of the lane is terminal. The cleanup in `accept` clears it only after it has deleted the branch, as a residual path. Core's own test header says the reference is "normally already cleared" (review (c); re-read for this revision at [`claim_base.py:132-180`][c-hook], [`lane_cleanup.py:558`][c-tipclear] and [the test header][c-test]). [INTERPRETATION] The changelog wording overstates the part `accept` played.
- **(d) Why the #7881 branch was missing.** WP1a 8 calls "never created" the likelier cause and the matter unresolved. WP3's table states flatly that it was never created. [INTERPRETATION] Unresolved. This page treats it as unresolved everywhere (review (d) and minor 4).
- **(e) What the prune judges by.** WP6 says a released lane is "judged on landing proof, not on Mission status" (WP6 M19), and repeats it at 5.5. WP1b 27 says a Mission counts as released when it is "Consolidated (``merged_at``) or accepted in pr mode". [OBSERVATION] The code supports WP1b, and WP6's statement is incomplete. The rule has two stages. The Mission's status gates eligibility: a lane of a Mission that is not released stays reported as Mission-owned. Then the landing proof applies (review (e) and check 11; re-read at [`landed_worktrees.py:451-452`][c-prune] and [`485-510`][c-released]).
- **(f) Where the cancelled-dependency hold is wired.** WP1b says it is "wired into two of the five callers" (WP1b 35). WP3 24 and WP6 5.2 say otherwise. [OBSERVATION] The code supports WP3 and WP6: one caller that removes, `accept`, uses the predicate to keep a lane, and `consolidate` uses it in a refusal. The predicate's own docstring calls it "The one rule both sides read" (review (f) and check 2; re-read at [`reconciliation_kernel.py:212-227`][c-kernel]). WP1b 35 is cited on this page for the pattern it describes, not for that count.
- **(g) Whether the coupling of acceptance to lane removal is past.** WP4 says "The conflation observed was in one cleanup path, now changed" (WP4, finding 2). [OBSERVATION] By reading, the change covers only a cancelled lane that a live lane depends on. Every other lane, approved lanes included, still goes to the guarded remover after the acceptance record is committed (review (g) and check 4; WP6 4.1; re-read at [`acceptance/__init__.py:2296-2306`][c-accclean]). Not run.
- **(h) One regression proven by bisect against 28 chains.** WP5 found one product regression caused by a fix in sixteen days of history. [RELAYED] The unpublished investigation counted 28 chains over a longer window. [INTERPRETATION] They do not contradict each other and are not reconciled: one attributes each follow-up, the other counts citations (WP5, counterevidence; review (h)).

## 3. Incident-to-guarantee correlation

[INTERPRETATION] This is a compact form of WP3's table, row for row. The full table, with the capability each row bears on, is in [WP3, section E][3].

> [!IMPORTANT]
> **Every fix named below is unreleased.** "Fixed" means fixed on `main` at `831a3271` and nothing more. The changelog fragments are all under `docs/changelog/unreleased/`, the version file reads a release candidate, and the clone the researchers used has no tags (review, minor 6 and check 10; WP1a 10; the [version file][c-pyproject] was re-read for this revision). No statement on this page says that a released version of Core behaves as fixed.

**How the rows are cut.** [INTERPRETATION] The table has sixteen rows because WP3 cut it that way. #7931 is two rows, one for each guarantee. #7954 and #7955 share a row, and so do #7887, #7929 and #7930. Cut by issue number, or by guarantee, the table would have a different number of rows and a different split. That is why this page gives no ratio (review M3).

**The columns.** "Stated beforehand?" separates a stated guarantee, a stated non-guarantee and an implied one. "Class" is the reporting researcher's classification: local, interaction-related, systemic or unresolved, with "ordinary" where the reporter used that word. No reporter classed a single row as systemic; WP1a offers "systemic" only as a hypothesis about several rows together (WP1a 28). The last column gives the reporters' own assessments as WP3 gathered them.

| Incident | Guarantee violated | Stated beforehand? | Class, by the reporter | Status at `831a3271`, and how verified | Explained by the lifetime hypothesis? |
|---|---|---|---|---|---|
| #7300 | A consolidation never loses a committed coordination-branch commit while reporting success | Stated non-guarantee: a named open residual of an accepted Core decision. The guarantee was first stated by the fix's test (WP1b 2) | Interaction-related; a race (WP1b 8) | Fixed. One test and a probe run; the original loss was not reproduced (WP1b 5) | Partly, and disputed (WP1b 29; relayed, section 6) |
| #7940 | The same, through a second entry point | Implied | Not classified. A second implementation the fix did not cover (WP5 row 6) | Fixed, by commit presence only. Not verified at the baseline (WP1b 6) | No (WP5 row 6) |
| #7935, #7944 | None reported broken; recorded limits of the #7300 proof | Not applicable | Unresolved (WP1b 6; WP5 row 5) | Open on 2026-12-07, pages summarised. Not verified at the baseline | Unresolved |
| "D1" | A refusal names a repair that clears it | Stated: refusal text and guide (WP1b 15) | Local (WP1b 15) | **Open.** Reproduced by probe, one fixture (WP1b 11) | No (WP1b 30) |
| "D2" | An abort never overwrites a commit someone else added | Stated in the guide; arguable, because Core also documents a neighbouring residual (WP1b 16, 18; see below) | Interaction-related (WP1b 21) | **Open.** Reproduced by probe, one sequence (WP1b 17) | Partly (WP1b 31) |
| #7956 | `archive reclaim` works on a Mission consolidated with its coordination branch kept | Implied by a test fixture (WP1a, table F) | Interaction-related regression, resolved (WP1a 27) | Fixed. Read only; tests not run (WP1a 23) | Partly (WP1b 32) |
| #7954, #7955 | None of the vertical's guarantees | Not applicable | Ordinary (WP1b 32) | Fixed. Read only | No (WP1b 32) |
| #7881 | A dry run does not refuse a landing the real run makes, for a fully cancelled lane | Stated non-guarantee: the guide disclaims it in general (WP1a, table F) | Local, with an interaction as its trigger (WP1a 25). Why the branch was missing is unresolved (WP1a 8) | Fixed. Test run and passed (WP1a 10) | No (WP1a, counterevidence) |
| #7936 | An operator-cancelled, never-claimed work package can be accepted without leniency | Implied | Ordinary (WP1a, counterevidence; WP6 8.4) | Fixed. Read only (WP1a 11) | No |
| #7931 | No cleanup step destroys a lane that a live lane depends on | Implied. Stated after the incident, by an operator ruling (WP1a 18) | Interaction-related (WP1a 26) | Fixed for pull-request-mode `accept`. Unit tests run; the nightly end-to-end test not run (WP1a 19) | Yes, for its core (WP1a, in favour; WP5 link L1) |
| #7931, second guarantee; #8011 | A refusal names a recovery whose source exists | Stated: the refusal text, which is conditional (WP1b, table G; WP1a 16) | #7931 as above. #8011 not classified (WP5 row 13) | Text unchanged at the baseline; the path to it through `accept` is closed (WP1a, table F). #8011 **open** as a rule in code; not run (WP1b 27) | Yes (WP1a 16; relayed, section 6). The terminal hook, not `accept`, normally clears the reference: contradiction (c) in section 2 |
| #7941 | `accept` and `consolidate` judge the same lanes | Implied. Stated in the fix (WP1a 21) | Local consequence of the #7931 fix (WP1a 27) | Fixed. Test run and passed (WP1a 21) | No (WP1a, counterevidence) |
| #8009 | An accepted Mission can still be consolidated | Implied. First stated by an operator ruling of 2026-12-07, page summarised (WP1b 28) | Interaction-related, with an unreconciled contract behind it (WP1b 28) | **Open by reading only**; sequence not run (WP1b 23). WP6 7.3 could not judge it | Yes, with a counter-reading (WP1b 33; section 5) |
| #8010 | A lane held for consolidation stays until consolidation has run | Implied | Not classified; its author calls it speculative (WP1b 27) | **Open** as a rule in code; removal not reproduced (WP1b 27) | Unresolved |
| #7887, #7929, #7930 | Landing one Mission never changes another Mission's records | Relayed as that investigation's own guarantee; in Core, by the fix's changelog only (WP3 31) | One defect with several routes (WP5 row 14); ordinary (WP6 8.4); relayed: a defect of scoping by ownership | Fixed for the status record, per changelog fragments; not run by anyone. A stated limit is current: "Another Mission's other planning files are not judged". Relayed residuals not checkable (WP3 31; review, minor 5) | No (relayed, section 6; WP5 row 14) |
| Relay-only cases | Parts of the relayed guarantee on consolidation | Relayed only | Relayed as "retired while still needed" (WP3 31) | Not verified by any researcher (WP3 31) | Relayed: yes for two. Not checkable |

**Read by its last column.** [INTERPRETATION] By WP3's count of these sixteen rows the reporters give "yes" for three, "partly" for three, "no" for seven, and three are unresolved or uncheckable (WP3 32). The three "yes" rows are one family: the lane branch and its recovery reference as read by later operations. Two of the three are the two guarantees of #7931. The three "partly" rows are a second family: the coordination branch and the landed-coordination reference. The "no" rows are not one family: they hold the ownership-boundary case, a second entry point, a shared rule with two inputs, missed cases, and a test and a budget defect.

**Which incidents failed closed.** [INTERPRETATION] The reports differ on this, and two of them are wrong as worded (WP1b, counterevidence; WP3 B6; review M4).

- *Refused, and lost nothing that the reports found:* #7931 (`consolidate` refused), #7881 (the dry run refused), #7936 (`accept` refused), #7956 (`archive reclaim` refused), "D1" (a refusal, by probe) and #8009 as read (`consolidate`'s claim refuses once the lane is gone; not run) (WP1a 9, 11, 14, 24; WP1b 11, 23). In several of these the refusal named a recovery that did not work.
- *Did not fail closed:* the original #7300 lost a commit at exit 0 (WP1b, counterevidence). [OBSERVATION] In #7887 "a squash that rewrote another Mission's `status.json` landed at exit 0". In #7940 a commit "was deleted unjudged and the envelope reported success" (review M4; re-read for this revision in [`7929.fixed.md`][c-7929] and [the #7940 fragment][c-7940]).
- *Neither:* in "D2" the abort exits 1 and keeps its record, and prints "Kept the consolidation record so nothing is lost" while another writer's commit is left on no reference (WP1b 17; review, probes).
- *Not known:* #8010 and #8011 were not run. The relay-only cases cannot be checked.

**"D2" and the residual Core documents.** [OBSERVATION] The guide says of an abort: "A commit that someone else added since then is never overwritten" (WP1b 16). Re-read for this revision: Core's rollback module lists, under "Residuals (documented, not closed)", a foreign commit that lands on a branch inside the same phase and is restored over by a later rollback. An accepted Core decision repeats it ([`rollback.py:66-70`][c-rollback]; [ADR 2026-09-19-1, lines 239-242][c-adrterm]). [INTERPRETATION] The guide protects a commit added after the recorded tip. In the probe the foreign commit lay beneath that tip (review, minor 2). WP1b calls the documented residual a "neighbouring case" and does not show how the probed case differs from it (WP1b 18). Whether "D2" breaks a stated guarantee, is the documented residual, or is a third case is unresolved.

**What is current.** [INTERPRETATION] Two defects are current at the baseline by probe: "D1" and "D2". #8009 is read as current from two code sites and a summarised page. It was not run, and it is reachable only if the pushed pull-request head carries the tips of the approved lanes; WP6 raised that condition and nobody verified it (WP1b 23; WP6 7.3; review, minor 3). #8010 and #8011 are rules present in code whose harmful effect was not reproduced. The other rows are fixed on `main` and unreleased (WP3 31; WP5, section F).

## 4. Candidate semantic distinctions and independent-lifetime relationships

### What WP2 proposed

- [INTERPRETATION] Two things have independent lives when at least one legitimate ending of each is neither caused nor implied by any ending of the other. Independence is not absence of relationship; the finding of interest is the constraint, who holds it and who may waive it (WP2 1.1, 1.2).
- [INTERPRETATION] An ending is a decision or an occurrence. A study of decisions only would miss expiry, failure and lapse (WP2 1.3).
- [INTERPRETATION] The five named things do have independent lives. Three more keep appearing: the ask and its taking-on, the decision about a contribution, and the resource as distinct from the environment (WP2 2.1, 2.3).
- [INTERPRETATION] A contribution's independence from its environment is achieved by publication, not given. Hence "an environment may be ended without loss only once everything in it that anyone still needs exists somewhere else" (WP2 3.2, 3.4).
- [INTERPRETATION] The four candidate relationships are useful and insufficient. Dependency and retention describe two sides of one need and neither says who owes the availability. "Dependency" bundles ordering, need for availability and need for validity. Disposition covers three subjects. Missing are asking and taking on, applicability, and supersession (WP2 4.2, 4.4, 4.6, 4.7).
- [INTERPRETATION] Evidence applies to a decision under seven conditions, four of which can lapse with nobody acting. Applicability is judged at the time of the decision (WP2 7.2, 7.3). "This was accepted" is itself evidence with the same limits (WP2 7.5).
- [INTERPRETATION] Integration, selection, reconciliation and synthesis differ most in what they oblige someone to keep afterwards (WP2 10.1, 10.3).

### How WP4 tested it

[INTERPRETATION] WP4 was written without reading WP2 (WP4, scope). It tested the commission's model of five things, five decisions and four relationships, so its verdicts bear on WP2's refinements only where the two overlap.

| Distinction | Outcome under WP4's scenarios | Rests on |
|---|---|---|
| The undertaking as a thing with its own life | Survived. Present and doing work in all eleven | WP4 12 |
| The five endings as separable decisions | Survived as a possibility: every one of the ten pairs separated in at least one scenario. Collapsed legitimately in scenarios 6, 7 and 10 | WP4 13; agrees with WP2 5.2, 5.5 |
| Environment as a separate thing | Did work in five scenarios and partly in a sixth. Absent or a role of the result elsewhere | WP4 12 |
| Contribution as a separable, attributable thing | Failed in scenario 6 (not individuated), scenario 3 (ends as a separable thing at incorporation), scenario 7 (the outcome is a decision) | WP4, findings 3, 6, 7 |
| Contribution and evidence as two things | Failed in scenarios 5 and 7: one object in two roles | WP4, findings 5, 7 |
| Acceptance as the disposition | Failed in scenario 4 (selection), scenario 2 (two grains; "decided, subject to") and scenario 5 (soundness or truth) | WP4, findings 2, 4, 5 |
| Retirement as the way availability ends | Failed in scenario 11: an occurrence with no decider, no date and no certainty | WP4, finding 11; agrees with WP2 9.1 to 9.4 |
| The five decisions as decisions taken at the instance | Failed in scenario 10: the judgement was made once, in advance, for a class | WP4, finding 10 |

### Disagreements left unsettled

- [INTERPRETATION] **Things or roles.** WP2 treats contribution and evidence as two things. WP4 says they may be two roles of one thing, and that the same holds for environment and result (WP3 B5; WP4, counterexample 2). WP4 notes the objection may dissolve if the hypothesis always meant roles (WP4, counterevidence).
- [INTERPRETATION] **Selection.** WP2 lists it as a disposition of each contribution. WP4 says it is a decision about a set and not on the accept or refuse axis (WP2 8.1, 8.2; WP4, finding 4; WP3 B8).
- [INTERPRETATION] **A common core of consolidation.** WP2 offers one: several contributions in, one attributable result out, a disposition for each input. WP4's scenarios 6 and 7 do not fit it (WP2 10.3; WP3 B6).
- [INTERPRETATION] **Confidence on the wider availability concern.** WP2 answers yes by reasoning. WP4's scenario is constructed. They agree in substance and differ in confidence (WP3 27).

```mermaid
flowchart LR
    U["Undertaking"]
    A["Ask and its taking on"]
    R["Resources"]
    E["Environment"]
    C["Contribution"]
    W["Result made from contributions"]
    V["Evidence"]
    D["Decision by someone entitled"]
    X["Occurrence nobody decided: expiry, loss, lapse"]

    U -- "asks for work" --> A
    A -- "production: work answers the ask" --> C
    R -- "arranged as" --> E
    E -- "production: made in" --> C
    C -- "production: made from" --> W
    A -. "dependency: needs availability of" .-> C
    A -. "dependency: needs availability of" .-> R
    W -. "dependency: needs validity of" .-> C
    E -. "retention: kept while a reason remains" .-> C
    V -- "observes, in a given state" --> C
    V -. "applicability: judged when the decision is made" .-> D
    D -- "disposition of" --> C
    D -- "retire or preserve" --> E
    D -- "stop, judge fulfilled" --> U
    X -. "also ends availability of" .-> R
    X -. "also ends" .-> E
    C -. "may be one thing in two roles (unsettled)" .- V
```

*Exploratory. Not a design.* Redrawn from WP2 4.8, with the occurrence of WP4 scenario 11 and the role question of WP4 scenarios 5 and 7 added. Boxes are things people in the work would name, not entities. Solid arrows are acts or facts. Dotted arrows are standing relationships that can lapse. It rests on unsourced illustrations and constructed scenarios.

## 5. Capability and collaboration-guarantee inventory

### The eleven items

[INTERPRETATION] WP3 admitted a capability only where an incident, a scenario or an existing mechanism shows that it matters in this vertical (WP3 1). The "adequacy as read" column is the researchers' interpretation. The judgement is the Architect's (commission, DA-21). Full tables are in [WP3, section B][3].

| # | Capability or interaction | Why it is in | Adequacy as read, with its scope | Main thing not stated in any source |
|---|---|---|---|---|
| B1 | Allocating work and taking it on | #7881, #7936; DA-08, DA-12 | Adequate for recording who has started; the withdrawn-before-start case needed two ordinary fixes | Whether a participant may decline; who "the operator" is in organisational terms |
| B2 | Providing an execution context | WP6 M6, M7; #7887 | Adequate for creating and recreating a Git checkout | Who provides a resource; what follows when it is unavailable |
| B3 | Declaring and settling dependencies | WP6 M2 to M4; WP2 4.4 | The ordering sense appears adequate within Core: no incident against it | Who may call a dependency settled or waive one |
| B4 | Keeping required things available | #7931, #8009, #8010 | One special case plus detection after the fact | Who owes continued availability; any general guarantee |
| B5 | Publishing a contribution | WP2 3; WP6 2.1 | Within Git, realised three times over | None recorded; it collapses for work done in place |
| B6 | Integrating contributions | #7300, #7940, #7887 | Did not fail closed in the three incidents named here: the original #7300 lost a commit at exit 0, #7940 deleted a commit and reported success, and #7887 landed at exit 0. Each fix turns the case into a refusal; the fixes for #7940 and #7887 were not run (section 3) | Who answers for a reconciled result as its author |
| B7 | Establishing evidence and judging whether it applies | #7956; WP2 7 | "Knowing what review approved" appears adequate for Git-hosted Missions; applicability across operations rests on each reader's convention | Who assesses applicability; what a decider does with "uncertain" |
| B8 | Disposing of a contribution | #8009, #7936, #7941 | The gate appears adequate for its consumer; what `accept` does after its record is committed is a current coupling | Revocation after acceptance has no realisation named |
| B9 | Retiring or preserving an environment or resource | WP6 M16 to M20; "D2" | Appears adequate for not losing content. Some holds concern current use; none asks about dependants or pending operations, save one case (section 1) | Who decides, in the domain |
| B10 | Forecast, refusal and recovery guidance | "D1", "D2", #8011, #7881, #7936 | Refusal is the failure direction in the incidents that refused, which are not all of them (section 3); the statements about recovery are the weak part | Who answers for a recovery statement being true |
| B11 | Assessing outcome and fulfilment | DA-10; WP4 scenarios; no incident | Not assessed by any report | Who judges; almost everything |

[INTERPRETATION] Every observed guarantee in the inventory is either Git-specific as worded or has a non-Git meaning supplied by interpretation (WP3, counterevidence and limits).

### The five distinctions the commission singled out

**Control-flow ordering and dependency structure.** [OBSERVATION] Core realises a dependency twice: readiness reads status only, and content reaches the dependant through the upstream lane's branch (WP6 4.2). [INTERPRETATION] The two came apart in #7931, where a cancelled lane was settled for ordering yet still had to be read, and in #8009 as read, where "may be removed" was inferred from a position in the flow (WP3 4). [INTERPRETATION] They did not come apart for the ordering rule itself, which has no reported incident (WP6 3.2). What #7931 still needed from the original was its role as evidence, not its content, which makes the incident Git-specific in form (WP3 5).

**Contribution acceptance and resource retirement.** [OBSERVATION] In pull-request mode, `accept` commits its record and then removes lanes. That coupling is current at the baseline for every lane except a cancelled lane that a live lane depends on, and it was a specified requirement (WP6 4.1; WP1a 13; review (g)). [INTERPRETATION] #8009 is the strongest case of the two coming apart; WP1b calls it "The strongest support in this report" (WP1b 33). It was read, not run, and it is reachable only if the pushed pull-request head carries the tips of the approved lanes, which nobody verified (WP1b 23; WP6 7.3; review, minor 3). [OBSERVATION] On the consolidate path retirement is already separate: keep flags, a retention policy and a later reclaim (WP6 2.7, 9.3).

[INTERPRETATION] What was missing in #8009 has two readings. Neither is established.

- *A missing fact.* The cleanup acted on a recorded premise that the pull request was the landing, and "What was missing is a recorded fact (how this Mission lands)" (WP1b 33). The draft change for #8009 is reported to note that the stored topology cannot tell a Mission that lands by pull request from one that lands by consolidation (WP1b 26; page summarised).
- *A judgement that exists and is not exposed to the cleanup.* [OBSERVATION] Re-read for this revision at `831a3271`, not run. Acceptance already computes two judgements about landing. One answers whether the Mission's topology lands through `consolidate`. The other answers, in its docstring's words, whether "the Mission still has lanes for ``spec-kitty consolidate`` to land" ([`acceptance/__init__.py:2323-2365`][c-acclands]). Both are computed when acceptance is performed and are passed to the builder of the operator's instructions, and to nothing else. The cleanup runs a few lines later. Its only conditions are pull-request mode and a commit having been made; it does not read either judgement ([`acceptance/__init__.py:2411-2426`][c-acccall]; review M5). No report read these lines.

[INTERPRETATION] The second reading is the better supported by the code that was read. It fits "exposure deficiency" more closely than "missing fact" (review M5; WP6 7.1). It is not established either: whether the judgement acceptance computes is the one the cleanup would need was not examined, and the draft change's note about stored topology points the other way.

**Historical evidence and its applicability.** [INTERPRETATION] In #7956, #7300, #7931, "D2" and #8010 a record stayed true and stopped applying, or was applied to a question it did not answer (WP3 12). [OBSERVATION] Core has two explicit freshness rules, so it is not without a notion of applicability (WP2 7.8). [OBSERVATION] Wayfinder does not yet say what makes evidence apply (WP2 7.7). [INTERPRETATION] Of the three kinds of assessment the Architect names, Core shows the mechanical kind and the authorised exception; no report found a discretionary judgement with a named judge (WP3 14).

**Mechanical enforcement and authorised judgement.** [OBSERVATION] Core tells the two apart in three places: operator provenance on a cancel, an attestation flag, a confirmation on discard (WP6 9.2). [INTERPRETATION] In #7931, and in #8009 as read, the guard discharged every obligation it has and the removal was still wrong. No check asked whether a dependant or a pending operation still needed the lane (WP3 16; review M1). [OBSERVATION] In two incidents the guarantee was first stated by an operator ruling after the fact (WP1a 18; WP1b 26). [INTERPRETATION] Whether an override such as lenient acceptance is an authorised exception or a workaround is not stated in any source (WP3 18).

**A shared enforcement mechanism and semantic ownership.** [OBSERVATION] The removal guard is one shared mechanism; any question about dependants has to come from a caller. One removing caller, `accept`, supplies it for one case, and `consolidate` uses the same predicate in a refusal (WP6 5.2; WP3 24; review (f)). [INTERPRETATION] In #7931, and in #8009 and #8010 as read, a shared mechanism existed and nobody held the meaning. In the #7887 family the checks listed file names and none asked which Mission owned a path (relayed, section 6). In #7941 the rule was shared and its input was not. In #7956 one reference had two readers and two meanings (WP3 20). [INTERPRETATION] The reverse also occurred: one meaning with two mechanisms, in the forecast and the real run, and in the two entry points to landing (WP3 21). [INTERPRETATION] Where one authority holds one stated meaning, no divergence is reported (WP3 22).

### Is safe retirement a special case of continuity of required availability?

- [OBSERVATION] **Read at the baseline, not run.** No check before a removal asks whether a dependent lane or a pending operation still needs the thing, except one predicate for a cancelled lane that a live lane depends on, called from `accept`'s cleanup and from `consolidate`'s refusal. Core has other holds about current need or use: every lane is kept after a coordination teardown refusal, the prune keeps a Mission-owned lane until the Mission is released and while a consolidation record is active, and one removal obligation checks for a live process (WP3 24; WP6 5.2; review M1; section 1). [INTERPRETATION] WP3 states the general form, "Core asks about preservation and, save one case, not about need", as established. That is too wide: its own source labels it an interpretation (WP3 30; WP1b 35; review M1).
- [INTERPRETATION] **One incident followed, and a second is read as following.** #7931 passed through the gap (WP1a 26). #8009 is read as doing so and was not run (WP1b 23).
- [INTERPRETATION] **Supported by reasoning and a few cases.** Deliberate retirement is one of at least eight ways a required thing stops being available, and the only one with a decider who can be asked first (WP2 9.1 to 9.4). Observed support is thin. In "D2" a commit is left on no reference; WP1b reports that a reflog still reached it, which the saved probe outputs do not show (WP1b 17; review, probes). In #8011 a reference is cleared by a rule fixed in advance; that was read, not run (WP1b 27). If the #7881 branch was never created, that would be a third case, but its cause is unresolved (WP1a 8; WP3 28).
- [HYPOTHESIS] **Not established.** That the missing question is the general cause of retirement defects, and that the wider concern has a home in the domain with someone who owes the availability (WP3 29, 30).
- [INTERPRETATION] **Cautions.** In the incidents the "live consumers" are operations of one tool reading references, and what #7931 needed was a branch in its role as evidence. Keeping is not always safe, so "do not retire too soon" covers one of two errors; #7956 was the other (WP3 5, 29; WP2 9.6). Retirement is also not the whole field: the ownership-boundary case and the writer races are not retirement defects at all (WP3 26). [OBSERVATION] The Architect's material warns: "We must not accidentally design a distributed worktree manager and call it a domain architecture" ([supporting material][notes]).

## 6. Cross-domain scenarios and counterexamples

[INTERPRETATION] WP4's verdicts on the model as the commission states it. EXPLAINS means the distinctions do work. UNNECESSARY means they add nothing. FAILS means a legitimate thing, decision or relationship has no place in the model (WP4, reading rules and finding 12). Scenarios 1 and 2 describe Core's documented workflow. The other nine are constructed, with no source behind them.

| # | Scenario | Verdict | What the model could not express |
|---|---|---|---|
| 1 | Parallel software lanes with dependencies | EXPLAINS | Nothing; but the lane branch is three of the five things at once |
| 2 | Acceptance, then consolidation | EXPLAINS; FAILS in part | Two grains of acceptance and incorporation; an acceptance "decided, subject to" later evidence |
| 3 | Integration before verification | EXPLAINS the order; FAILS | A relationship for "is now part of": incorporation ends the contribution as a separable thing |
| 4 | Procurement, one proposal selected | FAILS | Selection; "Valid, not selected"; evidence about a set; contributions the undertaking does not own |
| 5 | Contradictory findings kept in a synthesis | FAILS | Contribution and evidence as one thing; incorporation without reconciliation |
| 6 | Shared editing with no isolation | UNNECESSARY; FAILS | Contributions that cannot be told apart |
| 7 | Investigation ending in a decision | FAILS in part; UNNECESSARY in part | The decision an undertaking exists to reach |
| 8 | Environment outlives the undertaking | EXPLAINS | Who now answers for the resource |
| 9 | Undertaking outlives its environment | EXPLAINS | Evidence tied to an environment that is gone; fulfilment that is periodic |
| 10 | Deterministic integration | UNNECESSARY; FAILS | A judgement made once, in advance, for a class |
| 11 | Unavailability nobody decided | EXPLAINS the effect; FAILS on the cause | An ending that was not decided, not dated and not certain |

**What this means for anyone tempted to adopt the five-thing model.**

- [INTERPRETATION] The model fits the case it was drawn from and the cases about environments outliving or being outlived (WP4, findings 1, 8, 9). Nothing in WP4 offers a better explanation of #7931 (WP4, counterevidence).
- [INTERPRETATION] Its weak claim holds: no pair of the five decisions never came apart, so the list is not over-split (WP4 13).
- [INTERPRETATION] Its lists are incomplete. Missing are selection, non-selection and withdrawal, cancellation, provisional acceptance, authorising a rule in advance, transfer of custody, the substantive decision that is the outcome, and loss of availability as an event (WP4 13). WP2 reached an overlapping list from the other direction (WP2 2.3, 4.7, 8.1).
- [INTERPRETATION] Each of the five words was ambiguous as to its object in at least one scenario (WP4 13). "Acceptance" also names two acts in opposite directions (WP2 6.6).
- [INTERPRETATION] If the five are things, several scenarios need one lifetime counted twice. If they are roles, the hypothesis has to be restated, and WP4 says that restatement is not its to make (WP4, counterexample 2).
- [INTERPRETATION] Most failures are failures of completeness of two short lists, not refutations of independence. The commission itself calls the relationships "analytical starting points" (WP4, counterevidence).

**Git-specific guarantees not to generalise.** [INTERPRETATION] WP4 lists ten guarantees that scenarios 1 and 2 lean on and that fail outside Git (WP4 14):

1. An incorporated contribution remains retrievable after its branch is deleted. Not even all of Core: the default landing is a squash.
2. An environment can be recreated at will from a reference.
3. Incorporation can be undone.
4. A contribution has a fixed, checkable identity.
5. "Is it incorporated?" has a mechanical answer.
6. A dependency is satisfied by copying.
7. A cancelled contribution can be subtracted from what was built on it.
8. Isolation is cheap and complete.
9. Conflict between contributions is detectable and must be resolved.
10. Absence is a definite, testable fact.

[INTERPRETATION] WP1b adds further Git-specific points from the incidents: a reference both names something and keeps commits alive, so deleting evidence deletes retention; a restore compares a tip and says nothing about ancestry (WP1b 36).

## 7. Candidate causal relationships and competing explanations

### Link by link

[INTERPRETATION] WP5's verdicts. "Demonstrated" means at least one named instance; it says nothing of how often or how strongly (WP5, sections C and E).

| Link of the hypothesised loop | WP5's verdict | Instance |
|---|---|---|
| L1. Entanglement leads to inconsistent assumptions | WP5: demonstrated in two instances; not as a general rule. This page counts one, since the second was not run (review, minor 1) | #7931; #8009 by reading and a summarised page |
| L2. Inconsistent assumptions lead to operational failure | Demonstrated | #7931, #7881, #7956, #7300; of these four, all but #7300 failed closed. Section 3 lists the other incidents that did not |
| L3. Failure leads to a corrective mechanism | Demonstrated | Every fix commit cites its issue |
| L4. A corrective mechanism adds complexity and coupling | Demonstrated per fix; plausible for the system | Every fix added more source lines than it removed; Core's measured study was inconclusive and its reading study says yes (WP5 2, 3, 7) |
| L5. More complexity reinforces the original problem | Demonstrated once; otherwise not supported by the follow-ups examined | The #7300 fix led to #7956, by bisect |
| The whole loop, once round | Demonstrated once, as a sequence | #7300, its fix, #7956, its fix, a new recorded residual |

[INTERPRETATION] Reading its own table of follow-ups, WP5 finds one product regression caused by a fix and proven by bisect, two consequences that are not product defects, two new residuals with no failure reported, one relayed and unverified, and seven gaps that were already present and were found by fix work (WP5 5). [HYPOTHESIS] WP5 offers a narrower loop: a fix adds the missing condition to one caller, and the next report comes from another caller that still lacks it. That is repetition across callers, not growth caused by the fix (WP5 11).

### Competing explanations

[INTERPRETATION] Each row summarises the best evidence WP5 found. All the causes in the table are marked demonstrated in WP5's diagram except the last, which is hypothesised (WP5, section E).

| Explanation | Evidence | Rests on |
|---|---|---|
| Corrective mechanisms that reduce failures | Fixes held; guards failed closed and lost nothing in #7931 and #7956; #7956 was caught by the nightly run a day after the merge; a retired mechanism removed a failure class. WP5 calls this the strongest balancing effect | WP5 12 |
| Ordinary implementation defects | #7881 is one predicate missing from one consumer; #7936 a rule that ignored one status | WP5 13; WP1a 25; WP6 8.4 |
| Infrastructure and test failures | Test doubles that skipped real behaviour; a slow runner image. A second loop that looks like the first: a new guard breaks tests that faked the guarded behaviour | WP5 14 |
| Distributed-system consistency limits | #7300 and #7940 need a second writer during a landing. "These failures need no entanglement." | WP5 15; WP1b 8 |
| Complexity inherent to the undertaking | Core's own assessor lists things any honest solution must handle | WP5 16 |
| Deficient observability or recovery guidance | A safe refusal left the operator with no working next step in #7931, #7936 and others | WP5 17; WP1b 15, 35 |
| Accumulation without repair | Older generations kept when newer ones arrived. The source's own reading, not tested | WP5 18 |

### What a reader must not conclude

[INTERPRETATION] From WP5, section F. Not that the loop is the cause of the execution layer's defects. Not that it is absent. Not that a run of issue numbers after a fix shows the fix caused them. Not that corrective mechanisms are net harmful. Not that anything here is a rate, a trend or a strength. Not that the historical defects are current. Not that separating lifetimes would have prevented the distributed cases or the isolation case. Not that these Git-specific findings generalise.

### WP5 beside the relayed counts

- [RELAYED] For the loop: the unpublished investigation counted 28 chains in which a fix is followed by a defect, 22 of them in November; growth of the consolidation source from about 22,500 to about 38,600 lines; amendment headings in "the core landing ADRs" growing from 3 to 25. Its writer calls the chain count an upper bound of citations, not causation, and names a confound in the falling severity figures (relayed, section 5). No researcher recounted any of these.
- [RELAYED] Against the loop: highest-severity consolidation intake fell from 31 in September to 14 in October and 2 in November; of ten nightly failure classes, four needed a product fix (relayed, section 5).
- [OBSERVATION] A figure that is not reconciled with the relayed one. Core's own recovery assessment says "five landing ADRs carry 41 amendment headings" (WP5 3). The relayed figure is 25. The two may count different records or different dates. Nobody recounted either, so they stand side by side (review, minor 10).
- [INTERPRETATION] The two do not contradict each other. WP5 examined a sixteen-day window and attributed each follow-up by what the record says. The relayed count covers a longer window and counts citations. WP5 could not recount it, and says that if most of those chains were bisect-proven regressions, link L5 would move from "once" to "often" (WP5, counterevidence).
- [RECOMMENDATION] What would settle it: over the full history, classify each fix chain in the landing packages as bisect-proven regression, gap found during fix work, test or infrastructure, or residual with no failure, taking the relayed list as a starting point (WP5, open question 1). The checkout the researchers had cannot do this: its history is shallow.

## 8. Existing-realisation assessment

[INTERPRETATION] WP6 under the commission's seven headings. Scope for every line: Core at `831a3271`, for a Git-hosted Mission, read and not run. WP6 called a mechanism adequate only where an accepted decision states the guarantee, test files exist and the unreleased changelog shows no open defect of that kind. Test files were counted, not run. Adequacy is the researchers' reading and the Architect's to judge (WP6, biases; commission, DA-21). The Charter service was not assessed.

| Heading | What WP6 found | Rests on |
|---|---|---|
| Capabilities to preserve | A contribution's identity survives its environment. Evidence is recorded apart from the checkout and names commits. Approval and integration are distinct. Terminality, acceptability and provenance are three decisions. Removal discharges named obligations. Claiming is separate from workspace creation. Retention is an explicit input to cleanup. These are WP6's interpretations, by reading. The record behind approval and integration has a Superseded header, with a note that its core decision remains in force (review, minor 1) | WP6 2.1 to 2.7 |
| Adequate within a defined scope | Not losing work when an environment is removed, for the operator; needed repeated correction shortly before the baseline. Ordering dependants after their dependencies, for the claiming agent and the scheduler. Knowing what review approved, for `consolidate` and `accept`. Recording state durably and replayably. Gating before mutating at `accept` | WP6 3.1 to 3.5 |
| Possibly misplaced or conflated | Pull-request-mode `accept` retires environments and branches after committing its record. A dependency is realised twice, on two carriers. A cancelled dependency counts as satisfied while its commits may sit on the dependant. One record per lane carries four of the five things. The review lock lives in the lane checkout | WP6 4.1 to 4.4, 4.6 |
| Interface or exposure deficiencies | A reverse-dependency helper exists and feeds warnings and one listing only; it has three call sites (review check 6 and nits). The eight removal obligations "concern loss of content, a live process, and races", and none asks about dependants or pending operations. Names hide effects. Recovery knowledge is split across two homes. Two definitions of "no longer needed" are exposed to operators; WP6's account of the first is incomplete, see below | WP6 5.1 to 5.5 |
| Opportunities for recomposition | Three pieces that each answer part of "may this be retired" already meet in one call site. The retained-reference pattern was built three times. A proposed, not accepted, amendment would separate the checkout's life from the branch's | WP6 6.1 to 6.3 |
| Genuine capability gaps | No mechanism states the live consumers of a contribution or environment. Whether that is a gap or an exposure deficiency is unresolved; WP6's reading supports the second at least as well as the first | WP6 7.1 |
| Defects that remain irrespective of architecture | A doctor that advises a raw removal outside the guard. An accepted record that is stale on lane computation. Possibly stale recovery guides, not verified. Local defects fixed with no change to who owns what | WP6 8.1 to 8.4 |

[INTERPRETATION] Three of WP6's statements are corrected or completed by the code, as the review found. The details are with the contradictions in section 2.

- [OBSERVATION] **The prune is two-stage.** WP6 says a released lane is judged on landing proof and not on Mission status. The Mission's status gates eligibility first; the landing proof then applies (review (e)).
- [OBSERVATION] **The terminal hook normally clears the lane-tip reference.** The changelog wording that WP6 4.1 quotes gives that part to `accept`, whose cleanup clears the reference only as a residual path (review (c)).
- [OBSERVATION] **The cancelled-dependency predicate has one removing caller and one refusal.** WP6 5.2 is right on this, and it should be read with WP3 24: `consolidate` uses the predicate too, to refuse (review (f)).

[OBSERVATION] WP6 also records a conflicting source on who owns removal. A draft research note in Core of 2026-11-06 states that "No step owns removal" and that pull-request-mode `accept` does not tear down. At the baseline it does (WP6, counterevidence).

[INTERPRETATION] WP1b adds two defects that are open at the baseline by probe, each in one fixture: "D1", a refusal whose named recoveries do not clear it, and "D2", a restore that goes below another writer's commit (WP1b 15, 21). WP1b classes "D1" as local and "D2" as interaction-related, so only the first is plainly of this last kind; "D2" sits beside a residual Core documents (section 3). [INTERPRETATION] Whether consolidation's running of landing, bookkeeping and retirement in one run is a conflation is not established (WP6 4.5).

## 9. Implications for the Cartography domain descriptions and outstanding questions

[INTERPRETATION] The candidate pages are candidates. Nothing below has been changed on them, and nothing below should be read as a proposed edit. Each line says what the evidence supports, strains or leaves untouched, as something to consider. Where a line says something was "not found", that is an observation of absence in what was read. It is not a proposal to add it. Page sections are named in italics.

**A caveat that applies to every line in this section.** [INTERPRETATION] All the observed evidence comes from one implementation on Git. In the incidents the "live consumers" are operations of one tool reading references, and what #7931 still needed from the removed branch was its role as evidence, not its content (WP3 5, 29). [DECISION] The commission directs: "Do not generalise Git-specific guarantees into universal domain invariants" ([commission][commission], section 5). [OBSERVATION] The Architect's supporting material warns: "We must not accidentally design a distributed worktree manager and call it a domain architecture" ([supporting material][notes]). [INTERPRETATION] So no line below shows that a page is wrong. A strain may mean that the page is silent on something the domain needs, or that one Git-hosted realisation has a problem the domain need not name.

### Operational coordination

Page: [operational coordination][oc].

- [INTERPRETATION] **Supports.** The page's separation of termination from fulfilment (*Responsibilities*; *Examples and scenarios*) matches WP2 5.4 and WP4 13. Its rule that an outcome is evidence and not authority matches Core's separation of approval from integration (WP6 2.3; the Core record behind that has a Superseded header, see section 1).
- [INTERPRETATION] **Strains.** "Dependencies between units of work" (*Purpose and scope*) covers the ordering sense only; the commission's incidents concern availability (WP2 11.3; WP3 4). The incoming row for resource availability treats it as something that may unblock or impede progression (*Incoming events and notifications*); the incidents concern a thing that was available and then was not (WP3 B4). Whether that is a matter for this page depends on the question in the caveat above.
- [INTERPRETATION] **Gives cases for an open boundary.** The *Boundaries* section leaves the line at assignment undrawn. #7881 and #7936 are concrete cases of work withdrawn before it was taken on (WP1a 11; WP3 B1).
- [INTERPRETATION] **Untouched.** Commissioning, recursion and child Missions, and change under a Mission in flight. No incident or mechanism in the reports bears on them (WP3 34).

### Collaborative execution

Page: [collaborative execution][ce].

- [INTERPRETATION] **Supports.** "Take it on, or decline explicitly" (*Incoming events and notifications*) agrees with WP2 6.4 and 6.5. That a participant does not decide the work is accepted (*Responsibilities*) agrees with WP2 8.4.
- [INTERPRETATION] **Strains.** The [glossary][glossary]'s exploratory term Contribution is defined as "independent of the environment that produced it". That describes a result of publication, not a given, and does not describe work done in place (WP2 3.2, 3.5). It also presumes contributions that can be told apart and are artefacts (WP4, findings 6, 7).
- [INTERPRETATION] **Not found.** No report found a Core mechanism by which a participant declines assigned work, and no researcher was tasked to look for one (WP3 B1; review, gaps). The pages read have no word for the family of dispositions other than acceptance (WP2 8.4).
- [INTERPRETATION] **Untouched.** Harness adaptation and the standing of human participants. No report assessed them (WP3 34).

### Work context

Page: [work context][wc].

- [INTERPRETATION] **Supports.** "Keep what the work produces, so that later work and later judgement can rely on it" and "Say whether a needed thing is available" (*Responsibilities*) agree with WP2 9.3. The page's separation of what an artefact means, where it is stored and how it is isolated (*Boundaries*) fits WP2 11.2 and is realised in Core for Git (WP6 2.1).
- [INTERPRETATION] **Strains.** "Decisions it concerns: none identified." Preserving and retiring are decisions, and on the pages read they have no stated home (WP2 9.8). Availability catalogued as a present fact says nothing about whether it will continue (WP2 9.8). The exploratory Workspace wording puts access, isolation and collaboration in one phrase, and they come apart (WP2 11.2).
- [INTERPRETATION] **A case for an unnamed row.** The page lists a contextual change with no producer (*Incoming events and notifications*). Unavailability by occurrence is one such change (WP2 9.1; WP4, finding 11).
- [OBSERVATION] **A caution from the Architect.** The supporting material says it "would not yet conclude ... that work context owns every retention decision" ([supporting material][notes]). [INTERPRETATION] WP2 adds that the holder of a resource is often under another authority (WP2 9.7).

### Operational awareness

Page: [operational awareness][oa].

- [INTERPRETATION] **Supports.** The page says awareness makes evidence intelligible and does not weigh it, and that notifications confer no authority (*Boundaries*; *Responsibilities*). The incident pattern "A record of a decision is read as permission to retire" (WP1b 35) is a case of a fact being treated as an authority.
- [INTERPRETATION] **Strains.** Neither this page nor the glossary says what makes evidence apply to a current decision (WP2 7.7). The open question on trusting a readout ([interaction semantics][ix], *Open questions*) has a concrete case: a forecast that refused what the real run would land (WP1a 9).
- [INTERPRETATION] **Not found.** No source read says who answers for a recovery statement being true. All three guarantees stated before their incident are statements about recovery (WP3 33 and open question 7). WP3 reads forecast and refusal as Signals and a recovery as a Signpost. That reading is WP3's own, and this page does not adopt it or presume from it which domain a recovery statement belongs to (WP3 B10; review, minor 8). Recovery semantics as a whole are thin in the reports (review, gaps).
- [INTERPRETATION] **Untouched.** Readouts and notifications beyond forecast and refusal (WP3 34).

### Interactions with Charter and organisational authority

Pages: [behavioural influence][bi], [interaction semantics][ix] and the [questions][q].

- [INTERPRETATION] **Charter.** No report assessed it, and the Charter repository named in the brief was not used (WP6, scope; WP3 34). One link: a governance change under work in flight is a case of a changed criterion for evidence (WP2 7.7). WP3 reads Core's removal guard as a Guard evaluated against Signals; it acts on the removal of an environment, not on a lifecycle transition (WP3 17; WP6 2.5).
- [INTERPRETATION] **Organisational authority.** Operator rulings appear in three incidents, and in two they are the first statement of the guarantee (WP3 15). Who holds the authority the "operator" exercises is not stated in any source (WP3 18). The five endings may have up to five deciders (WP2 5.3). A constraint on releasing a resource held under another authority is a request that can be refused (WP2 9.7). No report studied how a referral is made or fails (WP3 34).

### The counterevidence: an ownership boundary and races between writers

[INTERPRETATION] Two families of incident are not about lifetimes or retirement at all. They bear on the candidate pages as much as the retirement question does, and the same caveat applies to them.

- [INTERPRETATION] **An ownership boundary between undertakings.** In #7887 and its follow-ups, work on one Mission changed the records of another (WP3 26; WP5 row 14). [RELAYED] "Nothing outlived or outran anything" (relayed, section 6). [INTERPRETATION] The candidate pages read by the researchers describe one undertaking at a time. No report examined what they say about two undertakings that share a place where records are kept, so nothing here is "supports" or "strains": it is a case the pages have not been read against. Whether "which undertaking owns this record" is a concern of the domain, or a property of several Missions sharing one Git repository, is open. The case is Git-specific in form: the records are files on shared branches, and the damage travelled through a merge (WP5 row 14).
- [INTERPRETATION] **Two writers and a shared record during integration.** #7300 and #7940 need a second writer while a landing runs. WP5 says "These failures need no entanglement" (WP5 15; WP1b 8). In "D1" two checks disagree about a file that two branches both author (WP1b 30). [INTERPRETATION] These are cases for the *Boundaries* of whoever integrates, and for the open failure rows of the candidate interactions. They are also the kind of thing a distributed-consistency limit explains without any domain concept (WP5 15). No candidate interaction covers integration (WP3 1, item 6).
- [INTERPRETATION] **What the two families caution against.** Separating lifetimes would not have prevented either (WP5, section F). A domain elaboration tested only against the retirement incidents would be tested against one family of three.

### Across the pages

- [INTERPRETATION] **No interaction covers integration.** None of the eight candidate interactions does, and the [catalogue][cat] sends a contribution to work context and operational coordination without saying who integrates it (WP3 1, item 6, and open question 6).
- [INTERPRETATION] **No statement of who keeps required things available was found.** None of the four candidate relationships names that commitment, and no source read states one (WP2 4.2; WP3 29). That it should be stated is a hypothesis (WP3 29).
- [INTERPRETATION] **Guarantees.** WP3's finding that most violated guarantees were unstated agrees with the page's own finding that for its interactions "Guarantees are borrowed, not specific" ([interaction semantics][ix], *What recurs across the eight*; WP3 33). Two of the incidents broke stated non-guarantees, which no candidate page has a place for (review, minor 2).
- [INTERPRETATION] **Distinctions that WP6 and WP3 read as already present in Core.** By reading, not running. Outcome as evidence, not authority: approval and integration are distinct (WP6 2.3; Superseded header, core decision in force). Performers do not advance state: a reviewer approves and an operator accepts (WP3 B8). Assignment apart from context: claiming is separate from workspace creation (WP6 2.6). Mechanical enforcement apart from authorised judgement, in three places (WP6 9.2). In vocabulary, two senses of lane and three of merge (WP2 12.1, 12.3).

### The questions the commission sent to research

[INTERPRETATION] Each row summarises the reports. The responses themselves are directions of 2026-12-07, not accepted decision records.

| Question | What the research now says | What stays open |
|---|---|---|
| DA-08 Commissioning, allocation, acceptance of work | Allocation and taking-on have different beginnings, endings and deciders; they collapse for a sole author, a volunteer or a participant under a duty (WP2 6.2, 6.7). Core records claim and start, and treats a cancellation with operator provenance as acceptable (WP3 B1) | Commissioning: no evidence in any report. Who the "operator" is. Whether a participant may decline: unsourced illustrations only, and nobody looked for a declining mechanism in Core |
| DA-10 Termination, fulfilment, achievement | The three are separable and "completion" is itself three words (WP2 5.7). In Core the done state of a work package is a by-product of the merge, and an acceptance can stand while an invariant is deferred (WP4, finding 2) | No incident concerns fulfilment. Who judges. Periodic fulfilment (WP3 B11) |
| DA-12 Standing responsibility, allocation, taking on | Three acts, illustrated in three fields; obligations can outlive the undertaking (WP2 6.3, 6.8). The illustrations are unsourced | How the three cooperate in practice. No Core mechanism for declining was found |
| DA-14 Queries, commands, events, notifications, responses | No report studied kinds of exchange. Cases exist: a reverse-dependency helper in Core that feeds warnings and a listing and is not called by removal paths (WP6 5.1; review check 6); availability reported as a present fact (WP2 9.8); a forecast that is explicitly not guaranteed (WP1a, table F) | The whole classification. Whether any of these Core helpers corresponds to an exchange of the domain |
| DA-16 Observation, signalling, intervention authority, execution of interventions | Refusal and recovery guidance is a capability of its own in the vertical (WP3 B10). Operator rulings acted as interventions (WP3 15) | The canvas was not assessed. How an intervention is asked for or made |
| DA-17 Governance, signal evaluation, enforcement, execution | Core's removal guard, which WP3 reads as a Guard, acts on removal and not on a lifecycle transition, and enforces mechanically. No check asked about dependants or pending operations, save one case (WP3 16, 17, 20; WP6 2.5; review M1) | Whether an override is an authorised exception. Who owns the meaning a shared guard enforces |
| DA-18 Signposts, signals, facts, observations, evidence | Cases where treating them as one thing did harm: a reference serving as evidence and as retention (WP1b 31); a decision record read as permission (WP1b 35). A case where two are one object: a review that is contribution and evidence (WP4, finding 5) | Where signposts belong. Things or roles |
| DA-20 Failure and uncertainty semantics | Each of the six named areas has observed cases, gathered in WP3's failure rows: unavailable resources (B2, B4), work acceptance (B1, B8), dependency settlement (B3), integration (B6), evidence applicability (B7), recovery (B9, B10). Three incidents did not fail closed (section 3) | What follows in each case, as a rule of the domain. Uncertain or undated unavailability has no realisation in any report. Recovery semantics are thin |
| DA-21 Adequacy of realisations | WP6 judged adequacy per consumer and scope, and found five capabilities that appear adequate within a scope (WP6 3.1 to 3.5) | The judgement itself. B11 was not assessed. Nothing was run by WP6 |

## 10. Recommendations for subsequent architectural elaboration

Each is a thing to examine or decide next. None is a design.

[DECISION] The commission sets the order: "Research first. Architectural formalisation follows review of the findings" ([commission][commission], section 3). [INTERPRETATION] The recommendations follow it. Group A is verification that needs no architectural judgement and would change what the other groups rest on, so it comes first. Group B is questions the evidence raises and cannot answer. Group C is candidates for the reserved elaboration, and depends on the answers to B. Within a group the order is not a ranking.

[OBSERVATION] The caveat of section 9 applies to all of it: the evidence is one implementation on Git, and the Architect's material warns "We must not accidentally design a distributed worktree manager and call it a domain architecture" ([supporting material][notes]).

### A. Verification that would settle open facts

1. [RECOMMENDATION] Run the #8009 sequence at `831a3271`. Check first whether the pushed pull-request head carries the tips of the approved lanes, since the behaviour is reachable only if it does (WP1b 23; WP6 7.3 and open question 1; review, minor 3). Until this is done, #8009 is a reading and not an observed defect.
2. [RECOMMENDATION] Recount the relayed fix chains over the full history, and classify each as a regression proven by bisect, a gap found during fix work, a test or infrastructure failure, or a residual with no failure. Reconcile the two counts of amendment headings while doing so (WP5, open question 1; section 7). The checkout the researchers had cannot do this: its history is shallow.
3. [RECOMMENDATION] Give "D1" and "D2" a second fixture each: another kind of file, and the automatic rollback of a failed first run. Establish with `git fsck` and the reflog whether the stranded commit of "D2" is still reachable from anywhere; the saved probe outputs do not show it (WP1b, limits and open question 2; review, probes). Compare the probed "D2" with the same-phase residual Core documents, and both with the unpublished definitions (review, minor 2; WP1b, open question 1).
4. [RECOMMENDATION] Reproduce #8010 and #8011, or show that they cannot be reached. Both are rules read in code; the author of #8010 calls it speculative (WP1a, open question 2; WP1b 27).
5. [RECOMMENDATION] For the ownership-boundary case, establish at the baseline whether landing one Mission can still change another Mission's planning files other than its status record. The fix says those files "are not judged", and the relayed residuals could not be checked (WP3 31; review, minor 5). Run the tests of the #7887, #7929 and #7930 fixes; nobody has.
6. [RECOMMENDATION] For the writer races, run the tests of the #7940 fix, which is known by commit presence only, and establish what the open residuals #7935 and #7944 leave unproven (WP1b 6; WP5 row 5).
7. [RECOMMENDATION] Run what was only read: the nightly end-to-end test for #7931, and a sample of the test files WP6 counted and did not run (WP1a 19; WP6, limits).
8. [RECOMMENDATION] Check the non-software scenarios and illustrations against a real case each, with a practitioner or a published standard. No external source was consulted by any report (WP2 and WP4, limits; WP3, open question 5).

### B. Questions for the Architect that the evidence raises

1. [RECOMMENDATION] **Is continued need a concern of the domain, or an artefact of how one Git-hosted realisation stores its evidence?** The evidence raises this question and cannot answer it. In Core, no removal check asks about dependants or pending operations, save one case, and one incident passed through that gap, with a second read but not run (section 1). But what was needed was a Git reference in its role as evidence, and the consumers were operations of one tool (WP3 5, 29). This has to be answered before anything about need, availability or retirement is catalogued. If the answer is "a concern of the domain", further questions follow: who owes continued availability to whom, and whether keeping is always the safe side, which #7956 suggests it is not (WP2 4.2, 9.6; WP3 29).
2. [RECOMMENDATION] **Is a boundary of ownership between undertakings a concern of the domain?** The #7887 family shows one undertaking's work changing another's records, with a limit that is current (section 3). Whether that is a responsibility someone in the domain holds, or a property of several Missions sharing one repository, is for the Architect.
3. [RECOMMENDATION] **Are concurrent writers to a shared record during integration a concern of the domain?** #7300, #7940 and the structural part of "D1" need no lifetime to explain them (WP5 15; WP1b 30). The question is whether the domain says anything about who may write a shared record while an integration runs, or whether that belongs wholly to a realisation.
4. [RECOMMENDATION] **Which implied guarantees are intended, and which stated non-guarantees are acceptable?** Four guarantees were first written down by a fix or a ruling. Two incidents broke things Core had said it did not promise (WP3, open question 1; review, minor 2).
5. [RECOMMENDATION] **What does "dependency" mean on Wayfinder's pages:** ordering, need for availability, need for validity, or all three? The answer changes when a dependency can be called settled (WP2, open question 2; WP3 6).
6. [RECOMMENDATION] **Are the five things, or roles; and what is selection?** To be settled before any of the five-thing model is written into a domain page (WP4, open questions 1 and 2).
7. [RECOMMENDATION] **Is a recovery statement a guarantee that someone answers for?** "D1" and "D2" are open at the baseline by probe, and the refusal texts WP1b examined point at a source that an earlier step may have removed or that does not work as described (WP1b 35 and open question 5; WP3, open question 7). Which domain, if any, is not presumed here.
8. [RECOMMENDATION] **Is integration an interaction between domains at all?** No candidate interaction covers it (WP3, open question 6).
9. [RECOMMENDATION] **Is Core's proposed amendment of 2026-11-06, on short-lived checkouts and long-lived lane branches, to be treated as direction?** It is the nearest existing statement on environment and contribution lifetimes and is not accepted (WP6, open question 3).
10. [RECOMMENDATION] **What did the commission mean by two of its phrases?** WP1a read "subsequent operational qualification" as covering #7936; that is the researcher's guess (WP1a 11; review, gaps). The workflow meant by "the relevant Legacy workflow" was not identified (WP4, open question 8).
11. [RECOMMENDATION] **Should "acceptance" be kept for one of its two directions in Wayfinder's language?** (WP2, open question 3; WP2 8.4).

### C. Candidates for the reserved next commission

[INTERPRETATION] These depend on the answers to group B. They name evidence an elaboration could be tested against. They do not name exchanges, participants or responsibilities to adopt.

- [RECOMMENDATION] **Sequence diagrams.** Five scenarios have observed or read behaviour on both sides and a failure path. They are given equal weight. Acceptance followed by consolidation with a cancelled dependency (#7931) (WP1a, section C). The same with approved work (#8009), once it has been run (WP1b, section D). Work withdrawn before it is taken on (#7881, #7936) (WP1a, section B). Integration while a second party writes, with its refusal and recovery path (#7300, #7940, "D1", "D2") (WP1b, sections A to C). One undertaking's integration changing another undertaking's records (#7887, #7929, #7930) (WP5 row 14; WP3 31). WP4's legitimate reversed order, consolidation before acceptance, is a ready alternative path (WP4, finding 2).
- [RECOMMENDATION] **Systems interaction depiction.** Three structural dependencies have evidence behind them: the availability of an upstream contribution riding on the cleanup of the upstream environment (WP6 4.2); several undertakings' records held in one shared place (WP5 row 14); and one shared record with more than one writer during integration (WP5 15). All three are Git-specific in form and would need restating or setting aside. For a causal diagram, WP5's is the supported starting point, kept with its demonstrated and hypothesised arrows marked apart and its balancing and competing arrows included. It exists in WP5 only (WP5, section E).
- [RECOMMENDATION] **Collaboration catalogue.** No exchange about continued need, retirement or preservation is proposed: question B1 comes first, and Core's reverse-dependency helper is a warning aid in one implementation, not evidence of a domain exchange (WP6 5.1; review M6). The reports do give cases that existing or future catalogue rows could be checked against: a forecast and its standing (WP1a, table F); a refusal with its named recovery (WP3 B10); an acceptance followed by a later step that still needs what the acceptance released (WP1b 26, 28); integration with a second writer (WP1b, section A); and a change that crosses from one undertaking's records to another's (WP3 31).

### What should not be formalised yet

- [RECOMMENDATION] The five-thing, five-decision, four-relationship model as it stands. Two reports written without sight of each other found it incomplete (WP2 4.8; WP4 13).
- [RECOMMENDATION] Continuity of required availability as a concern of the domain with an owner, and with it any query, command or request about need, retirement or preservation. It is a hypothesis (WP3 29).
- [RECOMMENDATION] A boundary of ownership between undertakings, or a rule about concurrent writers, as a rule of the domain. Each rests on one family of incidents in one implementation (WP3 26; WP5 15).
- [RECOMMENDATION] Selection, synthesis, supersession and transfer of custody as capabilities. They rest on constructed scenarios and unsourced illustrations only (WP3 34).
- [RECOMMENDATION] The seven conditions of applicability as a rule. They rest on unsourced illustrations, and whether they are one concern or several is open (WP2, open question 5).
- [RECOMMENDATION] The validity sense of dependency. No incident or mechanism in the reports shows it (WP3 6).
- [RECOMMENDATION] Fulfilment semantics. No evidence in this vertical (WP3 B11).
- [RECOMMENDATION] The treadmill as a causal model of the execution layer. One traversal is demonstrated (WP5 10).
- [RECOMMENDATION] Any guarantee that is Git-specific as worded (WP4 14; WP3, limits).

## 11. Unresolved questions

[RECOMMENDATION] Each entry is a question the reports leave open, with the evidence that would resolve it. None is answered here.

1. Is continued need a concern of the domain, or an artefact of how one Git-hosted realisation stores its evidence; and if of the domain, who owes continued availability to whom? *Would resolve it:* a decision of the Architect, informed by a real case outside software where a holder and a party in need answer to different authorities (WP2 4.2, 9.7; WP3 29).
2. Is the missing question about dependants and pending operations in Core a capability gap or an exposure deficiency? *Would resolve it:* for one shared artefact, a list of every operation that removes or reads it and the condition each applies; and evidence on whether the existing reverse-dependency helper is suitable for removal paths (WP5, open question 2; WP6 7.1 and "what would weaken").
3. Is a boundary of ownership between undertakings a concern of the domain, and can landing one Mission still change another's planning files at the baseline? *Would resolve it:* a decision on the first; on the second, a probe at `831a3271` (WP3 31; review M2 and minor 5).
4. Are concurrent writers to a shared record during integration a concern of the domain or a limit of the realisation? *Would resolve it:* a decision, informed by what #7935 and #7944 leave unproven (WP5 15; WP1b 6).
5. Are the five things or roles? *Would resolve it:* a statement by the Architect of what the hypothesis meant, then WP4's scenarios 5 to 8 re-run under that reading (WP4, open question 1).
6. Is selection a disposition of each contribution or a decision about a set? *Would resolve it:* a real procurement or review case checked by someone who works in that field (WP4, open question 2 and limits).
7. Does "consolidation" have any domain-independent content? *Would resolve it:* testing WP2's common core against real cases of shared editing and of an investigation ending in a decision (WP2 10.3; WP3 B6).
8. What does "dependency" mean on Wayfinder's pages, and is a lane dependency a statement about work or about history? *Would resolve it:* a decision on the first; on the second, a reading of who in Core reads an upstream branch after approval (WP1a, open question 6; WP6, open question 2).
9. Which implied guarantees are intended? *Would resolve it:* the Architect's answer, guarantee by guarantee (WP3, open question 1).
10. Can pull-request-mode `accept` at the baseline remove an approved lane that `consolidate` then needs, and does the pushed pull-request head carry the approved lanes' tips? *Would resolve it:* running the sequence at `831a3271`; the draft change for it is not merged (WP1b 23, 26; WP6 7.3).
11. In #8009, was a fact about how the Mission lands missing, or was an existing judgement not exposed to the cleanup? *Would resolve it:* a reading of whether the judgement acceptance already computes can tell a Mission that lands by pull request from one that lands by consolidation (section 5; review M5; WP1b 26).
12. Can the prune remove a lane held for consolidation? *Would resolve it:* a probe; the rule is in code and the removal was not reproduced (WP1a, open question 2; WP1b 27).
13. Are "D1" and "D2" as probed the defects the unpublished report defines, do they occur outside the one fixture, and is "D2" the same-phase residual Core documents? *Would resolve it:* a comparison by someone with access to that report; probes with other file kinds and through the automatic rollback; a reading of the residual against the probe (WP1b, limits and open question 2; review, minor 2).
14. Was the original #7881 branch never created, or deleted by `accept`? *Would resolve it:* the consuming repository's Mission, which was not available (WP1a 8).
15. Does the treadmill's last link recur? *Would resolve it:* attribution of every fix chain over the full history, separating regressions proven by bisect from gaps found during fix work (WP5, open question 1).
16. Is the fall in highest-severity intake real, or less searching? *Would resolve it:* no source resolves it; a regression sweep comparable to the earlier ones would (WP5, open question 4; relayed, section 5).
17. Who judges fulfilment, and can it be periodic? *Would resolve it:* a real undertaking followed to that judgement (WP3 B11; WP4, finding 9).
18. Can evidence depend on an environment, and what becomes of it when the environment goes? *Would resolve it:* a real long-running study or audit case (WP4, open question 6).
19. Is an override such as lenient acceptance an authorised exception or a workaround, and who holds the authority the "operator" exercises? *Would resolve it:* a statement of intent; no source says (WP3 18).
20. May a participant decline assigned work, and does Core have a mechanism for it? *Would resolve it:* a search of Core that nobody was tasked to make, and a real case from another field (WP3 B1; review, gaps).
21. What begins an undertaking in practice? Commissioning has no evidence in any report. *Would resolve it:* a real case; no incident or Core mechanism in the reports bears on it (WP3 34; review, gaps).
22. What does recovery mean as a matter of the domain: who states it, who answers for it, and what follows when it fails? *Would resolve it:* a decision on question B7 of section 10, then cases beyond the two recovery defects (WP3 B10; review, gaps).
23. What did the commission mean by "subsequent operational qualification", and by "the relevant Legacy workflow"? *Would resolve it:* the Architect. WP1a's reading of the first as #7936 is a guess; the records named for the second were not found (WP1a 11; WP4, open question 8; review, gaps).
24. How many amendment headings do the landing decision records carry, and over which records? *Would resolve it:* a recount at a stated commit; the two figures in section 7 are not reconciled (WP5 3; relayed, section 5; review, minor 10).

## 12. Limits of this synthesis

- [INTERPRETATION] **Second-hand, and revised once.** This page read reports, not sources, and inherits every limit below. Its first draft was written before the independent adversarial review. The review found three of its statements wrong or unconfirmed at the baseline, and they were corrected (review M1, M3, M4; [corrections](./corrections.md)). For the revision, the Core lines the review names were re-read at `831a3271`; nothing was run. The reviewer read the probe outputs and did not re-run the probes (review, probes). The page is still unreviewed by the Architect.
- [OBSERVATION] **Summarised issue pages.** Issue and pull-request pages were read through a tool that returns a summary. No researcher could quote them or check the summary against the page (WP1a, WP1b and WP5, limits).
- [OBSERVATION] **Shallow history.** The Core checkout held 400 commits over sixteen days, during a release push. Anything older is known only through Core's own documents (WP5, scope and limits).
- [OBSERVATION] **Nothing is released.** Every fix on this page is on `main` and unreleased (section 3).
- [OBSERVATION] **One-fixture probes.** "D1" and "D2" were each shown in one fixture, with one file kind and one sequence (WP1b, limits). The saved probe outputs do not show the reflog or `git fsck` results that WP1b reports (review, probes).
- [OBSERVATION] **Read, mostly not run.** WP1a ran three test files. WP1b ran one test and two probes. WP2, WP3, WP4, WP5 and WP6 ran nothing; WP6 counted test files and did not run them. #8009, #8010 and #8011 were verified by reading only (each report's limits).
- [OBSERVATION] **Leads given to researchers.** The coordinator supplied leads for the two recovery defects and for #8009, from a check of GitHub made in the coordinating session. WP1b's text shows it: its probe results are said to match "the lead given", and it mentions "The coordinator's lead" on #8009 (WP1b 15, 21, 26). So "D1" and "D2" are labels for behaviour a researcher verified by probe after being told where to look. They were not found unprompted. The researchers' individual assignments are not in the dossier (review, minor 7).
- [OBSERVATION] **Repositories named in the brief and not used.** The brief names the planning, events and charter repositories as sources. Only WP5 searched the planning checkout, for one term. No report shows the events or charter repositories as read (review, minor 9; WP5 1).
- [OBSERVATION] **Relayed material.** The release-assurance reports are unpublished. Their writer's paraphrase cannot be checked, and its counts were not recounted. The writer did not look at `main` after `538f41cf` (relayed, baselines and limits).
- [INTERPRETATION] **Researchers not independent of each other.** WP1b and WP5 read WP1a. WP5 read the relayed findings. WP3 was built on all the others. Three reports read the same code. Agreement among them is weaker evidence than agreement among strangers (WP3 25). WP4 and WP2 were written without sight of each other (WP4, scope).
- [INTERPRETATION] **Constructed scenarios and no external source.** Nine of WP4's eleven scenarios are constructed, and WP2's illustrations come from general knowledge. No practitioner, standard, contract form or other external source was consulted by any report (WP4 and WP2, limits; review, gaps).
- [INTERPRETATION] **Gaps against the commission.** Commissioning: nothing. Refusal of assigned work: unsourced illustrations only, and nobody was tasked to look for a declining mechanism in Core. Recovery semantics: thin. Fulfilment: no evidence. The "intended operational workflow" for #7881 is thin. The causal diagram the commission asks for is in WP5 only. The release-assurance records the commission names were not available; only the relay was (review, gaps; WP3 34).
- [INTERPRETATION] **A reading of the commission that is a guess.** WP1a read "subsequent operational qualification" as covering #7936 (WP1a 11). The commission does not say so.
- [INTERPRETATION] **One implementation, one provider.** Every observed guarantee comes from Core on Git (WP3, limits).
- [OBSERVATION] **Records not found.** Records named "Operation Legacy", "L0–L2" and "repair treadmill" were not found in the checkouts (WP1b, scope; WP5 1).
- [OBSERVATION] **A branch name.** The brief, WP2 and WP4 name an earlier working branch of Wayfinder; WP3 names the current one (evidence register, section 7; review, nits).
- [INTERPRETATION] **Counts are not rates.** Every count on this page is a count its report made of its own table or window. None measures frequency, strength or effort, and the row count of section 3 depends on how the rows were cut (WP3 32; WP5, section F).

[DECISION] The commission's own completion criterion applies to all of the above: "An explicitly documented uncertainty is preferable to an unsupported architectural decision" ([commission][commission], section 9).

[commission]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md
[notes]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-notes-2026-12-07-independent-lives-supporting-material.md
[glossary]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/glossary.md
[oc]: https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/operational-coordination.md
[ce]: https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/collaborative-execution.md
[wc]: https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/work-context.md
[oa]: https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/operational-awareness.md
[bi]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/behavioural-influence.md
[cat]: https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/collaboration-catalogue.md
[q]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md
[ix]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/interaction-semantics.md
[1a]: ./wp1a-incidents-7931-7881.md
[1b]: ./wp1b-incidents-8009-7300.md
[2]: ./wp2-semantic-distinctions.md
[3]: ./wp3-capabilities-and-guarantees.md
[4]: ./wp4-scenarios-and-counterexamples.md
[5]: ./wp5-causal-investigation.md
[6]: ./wp6-existing-realisations.md
[R]: ./relayed-release-assurance-findings.md
[rev]: ./adversarial-review.md
[c-kernel]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_kernel.py#L212-L227
[c-kept]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L340-L358
[c-tipclear]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L558
[c-prune]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/workspace/landed_worktrees.py#L451-L452
[c-released]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/workspace/landed_worktrees.py#L485-L510
[c-oblig]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md#L55-L64
[c-adr0403]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-04-03-2-review-approval-and-integration-completion-are-distinct.md#L4-L11
[c-acclands]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2323-L2365
[c-acccall]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2411-L2426
[c-accclean]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2296-L2306
[c-hook]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/claim_base.py#L132-L180
[c-test]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/tests/integration/test_accept_consolidate_canceled_lane_7881.py#L17-L19
[c-rollback]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/rollback.py#L66-L70
[c-adrterm]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md#L239-L242
[c-7929]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7929.fixed.md#L2
[c-7940]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7940-orchestrator-consolidate-moved-mission-branch.fixed.md
[c-pyproject]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/pyproject.toml#L3
