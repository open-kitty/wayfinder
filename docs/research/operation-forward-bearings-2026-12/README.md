---
okf_version: "0.2"
title: Operation Forward Bearings
description: "Six repositories' returns on the next steps after 19 December 2026: the consolidated recommendation, dissent and limits, and where the dispositions answered."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, forward-bearings, recommendations, release, review-independence]
related:
  - research
  - context/architect-disposition-2026-12-20-forward-bearings
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - plans/open-decisions
---

# Operation Forward Bearings

*Research record, 20 December 2026. Candidate recommendations, evidence
and limits. Nothing here is an accepted architectural decision.*

## What this record is

Forward Bearings asked each repository of the ecosystem the same
question: which few next steps matter most, which open decisions,
records and research most need resolving or retiring, and which
capabilities must not be lost during remediation. The Custodian Lab
dispatcher (Op `01MA96N88CATPBWYS4QZTM3R8W`) commissioned one return per
repository and then consolidated them.

The Operator answered on 20 December 2026, in the
[dispositions](../../context/architect-disposition-2026-12-20-forward-bearings.md)
given under the heading "Authority: Operator / Architect". Section 2 of that record asks
for this one:

> Open the draft Wayfinder PR containing the consolidated recommendation
> and Charter addendum.
>
> Preserve the findings, dissent, evidence and limitations. Do not present
> candidate recommendations as accepted architectural decisions.

This record holds:

- **[The consolidated recommendation](./consolidated.md)**, kept as
  written: v1 after opposed review, with the Charter addendum folded in
  (Wayfinder branch `ops/forward-bearings-dispatch`, `3fc9512`).
- **[The Charter addendum](./charter-addendum.md)**, kept as written: on
  mutation testing and the nine "Core:" issues in Charter's tracker.
- This overview: the returns, the dissent, the limits, a corrected
  statement on review independence, and where the dispositions answered.

The dispositions are kept as a separate
[source record](../../context/architect-disposition-2026-12-20-forward-bearings.md).
They are not folded into the findings.

## The returns

Each is evidence from its repository, at the commit named. None is
intended architecture.

| Repository | Branch | File | Commit | Op |
|---|---|---|---|---|
| `open-kitty/spec-kitty` (Core) | `ops/forward-bearings-core` | `kitty-ops/research/01MA96TGHGQ11Q5DGT9D61MCE0/forward-bearings-core.md` | findings `d28cff19`, Op record `6270a345` | `01MA96TGHGQ11Q5DGT9D61MCE0` |
| `open-kitty/spec-kitty-charter` | `ops/forward-bearings-charter` | `.kittify/evidence/01MA96SN1XXXD6PHQYGKEXKQN0/forward-bearings-charter.md` | return `aaa25468` | `01MA96SN1XXXD6PHQYGKEXKQN0` |
| `open-kitty/spec-kitty-charter`, addendum | `ops/forward-bearings-charter` | `.kittify/evidence/01MA97GP5Y1HSD4AGMN9RSE91Z/forward-bearings-charter-addendum.md` ([copy](./charter-addendum.md)) | `2a46fb94` | `01MA97GP5Y1HSD4AGMN9RSE91Z` |
| `open-kitty/spec-kitty-events` | `ops/forward-bearings-events` | `kitty-ops/research/2026-12-20-forward-bearings-events.md` | findings `44f380ca`, Op record `4487a0d8` | `01MA96SWF9561WNK63X0GS9ZEP` |
| `open-kitty/open-packs` | `ops/forward-bearings-packs` | `kitty-ops/forward-bearings/forward-bearings-open-packs-findings.md` | `d729b41f` | None. RC9 refuses the repository (last upgraded by 3.2.5); disclosed in the return |
| `open-kitty/doc-kitty`, with `.github` | `ops/forward-bearings-dockitty` | `research/2026-12-20-forward-bearings/README.md` | findings `19ca0a9b`, Op record `1193332d` | `01MA96SW1F1S3Q3BNV8NQGWQF5` |
| `open-kitty/wayfinder` | `ops/forward-bearings-wayfinder` | `kitty-ops/forward-bearings-2026-12-20-findings.md` | findings `e65a31b`, Op record `e4ba878` | `01MA96SSTBXBTHAKNMMFW3N211` |
| Consolidated | `ops/forward-bearings-dispatch` (Wayfinder) | `kitty-ops/forward-bearings/forward-bearings-consolidated.md` ([copy](./consolidated.md)) | v1 `cdd1d51`; with the addendum `3fc9512`; Op closed at `5a6fd35` | `01MA96N88CATPBWYS4QZTM3R8W` |

**Checking.** Each commit and path above was fetched and read by the
session that prepared this record.

**Landed later.** Core's follow-up assessment of the six candidates for
silent loss of work landed on the same branch after the dispositions:
`kitty-ops/research/01MA9CKZ9B9G45TCQ1YCH0REPD/six-candidates-assessment.md`
at `ccdfffe5`, with its evidence recorded at `dfec8ae3` (Op
`01MA9CKZ9B9G45TCQ1YCH0REPD`). It is cited here and not summarised: it
answers section 3 of the dispositions, and is not part of the
consolidated recommendation.

## Where the dispositions answered

*Interpretation.* This is a reader's map of which candidate the
dispositions of 20 December took up. It does not restate them, and it is
not an acceptance of any recommendation. The dispositions' own words are
on the [source record](../../context/architect-disposition-2026-12-20-forward-bearings.md).

| Consolidated item | Dispositions, section |
|---|---|
| Section 0: no new large undertaking; finish what is in flight | 2: "No large new implementation programme is required." 10, last line |
| C1: land #8334 then #8373 | 1 departs from it: #8334 is returned to the A2 session to remediate four confirmed findings; "Do not merge #8334 as it stands merely to unblock #8373"; the separation between the two is kept |
| Section 2.1: qualify artefacts as consumers receive them, each repository its own | 8, second paragraph: "The proposed fixes to shipped-artefact qualification should be undertaken by their respective component owners. No shared qualification framework is implied." |
| Decision 1: the 4.0.0 integrity bar for silent loss of work | 3, *Silent loss of work*: "A confirmed defect that silently loses user work or authored intellectual material in a supported 4.0.0 consumer journey is a consequential release defect." Core's owners assess the candidates individually, in five classes |
| Decision 2: D-6, the interview's successor | 4: the retirement may proceed. The successor is "a candidate evolutionary direction, not a commission for a new service or a 4.0.0 prerequisite" |
| Decision 3: ADR-0007 conditions 1 and 4 | 3, *Charter qualification*: recover the conditions and reconcile with Charter #804; "Do not infer an additional release commitment from an outdated or ambiguous decision record." See [the research on conditions 1 and 4](https://github.com/open-kitty/wayfinder/pull/101) (pull request 101) |
| Decision 4: B5 against Charter ADR-0065 D3, as a gate | 3: "Foundation-pack provisioning automation is not a release prerequisite. A documented, qualified manual registration journey is sufficient." |
| Decision 5: the Events line | 3, *Events*: 12.x may stay; no separate maintenance branch without a demonstrated need |
| Decision 6: does A2 admit a pinned rc | 3: "A pinned, published Charter release candidate is acceptable for qualifying Core 4.0.0" |
| Decision 7: governance tooling for Open Packs and Wayfinder | 9: an operational choice, distinct from release readiness; no compulsory Charter activation |
| H4 and the addendum, R5: mutation testing | 6 |
| The nine "Core:" issues | 7 |
| C2 and the RC9 integrity findings | 5: inputs to Saving Grace, "not unconditional additional Work Packages" |
| D1, H2 (the installation guidance only), H3 (the defect: protect read-only built-in packs), W1 | 8 |
| Review independence (section 7) | 9 (see [below](#review-independence-assessed-by-relationship)) |

**Not taken up by name.** Decision 8 (lower-priority items), and the
recommendations listed in section 4 of the consolidated record as able to
proceed independently, other than C1 (section 1) and those named in
section 8 of the dispositions. Their standing is unchanged: candidates.

## Dissent and competing recommendations

Preserved as the returns recorded them. The consolidated record's
section 7 lists most of them.

- **B5 against Charter ADR-0065 D3.** Wayfinder's evidence read it as
  blocking Charter's standard install journey, and through that A2.
  Charter's return said it is not a gate. The dispositions, section 3,
  later made manual registration sufficient.
- **ADR-0007 condition 1.** Wayfinder records "Not met"; Charter #804
  recorded it met on rc.6 with Open Packs v0.2.1. Taken up in
  [separate research](https://github.com/open-kitty/wayfinder/pull/101) (pull request 101).
- **ADR-0089's status.** The Open Packs return reads it as Accepted on 18
  December; the Saving Grace spec reads it as Proposed. Not resolved
  here.
- **The nine "Core:" issues.** Charter's first return said "relocate per
  #361". Its addendum and Core's analysis then agreed on re-authoring,
  not transplanting.
- **The contract before Core's pin.** Charter said "settle the contract
  before Core pins"; Core said "land #8373 now". The consolidation
  reconciled the two: the pin is safe because the generic read is not
  called. That rests on a check the consolidation asks for and that has not
yet been made (H1).
- **Recommendations the opposed lenses cut or narrowed.**
  - Wayfinder's return was cut from four larger undertakings to four small
    asks.
  - Events' return lost two recommendations whose premises were stale.
  - In Doc Kitty's return, three proposals were cut and three claims
    corrected.
  - In Open Packs' return, four of five recommendations changed.
  - In the consolidation: lifecycle sequencing was reframed as a standing
    rule, P3 was made conditional, H1 was moved off the 4.0.0 path, and
    the impositions on Saving Grace were removed.

  The dispositions, section 9: "The substantive changes resulting from the
  opposed reviews are useful evidence."

## Review independence, assessed by relationship

The returns and the consolidation call their reviews "not independent".
The reasons they give:

- the shared model family and commissioning session;
- briefs written by the coordinating session ("same brief author", Core;
  "I wrote their briefs", Events; "profiles chosen by me", Doc Kitty);
- opposed lenses that read the coordinating session's draft.

The dispositions of 20 December, section 9, set the test:

> On review independence: the shared model family and commissioning
> session do not by themselves establish that a review is
> non-independent. Assess the actual relationship of the reviewer to the
> work, its framing, evidence and conclusions.

The original statements in the returns and in the copies kept here stand
as written. This section is this record's assessment under section 9.
It draws only on what each return says about how its review was
arranged. The session that prepared this record did not observe the
other sessions. It wrote Wayfinder's return, so its assessment of that
return is not independent of it.

| Review | Relationship to the framing | To the evidence | To the conclusions | Assessment |
|---|---|---|---|---|
| Evidence-gathering delegates (Core 3, Charter 3, Events 3, Doc Kitty 3, Open Packs 3, Wayfinder 2) | Briefed by the coordinating session. Open Packs: "briefed with my questions". Doc Kitty's three discovery agents had neutral briefs | Each read its sources for the coordinating session. Some readings were not re-checked; Open Packs, for one, says its Core pin is "a subagent reading … I did not re-check" | Core: the divergence "comes from the lens each was given, not independent judgement" | Framed by the coordinating session's questions. The returns do not establish independent judgement for them |
| The opposed lens in each main return | Received the coordinating session's draft, and was anchored on it (stated by Doc Kitty and Open Packs) | Core's and Charter's say they checked claims against the sources. Events' corrections were verified by the coordinating session | Changed conclusions in each main return: Events overturned two recommendations, Doc Kitty cut three proposals and corrected three claims, Open Packs changed four of five, Wayfinder cut four to four small asks. Not every item was challenged: Doc Kitty's DK-2 was added after the pass | Not independent of the framing. On the returns' own accounts, independent enough in judgement to overturn conclusions |
| The Charter addendum | — | — | It states that it had no opposed-lens pass | Unreviewed by an opposed lens |
| Charter's journey run | — | Ran the rc.6 jar again, separately from #804, and got the same reads and the same D3 refusal | — | Behavioural corroboration. Charter's return calls it the strongest in that return |
| The opposed review of the consolidation | Read the consolidated draft | A low-effort pass that did not load the charter review context (consolidated record, section 7) | Changed several items | Anchored on the draft, and lightly done |
| Review from outside the operation | — | — | — | None. Nobody outside the commissioning arrangement has reviewed the set. That is a limit of coverage, not a finding about any one review |

**What stays a limit.** Reviewers of one model family can share blind
spots, so their agreement is weaker corroboration than agreement across
different methods, such as Charter's rerun. That is a limit on the
evidence. It is not, by itself, a verdict that a review was not
independent.

## Limits

- **API access.** Several sessions could not read the GitHub API of
  repositories not attached to them. Some facts across repositories are
  relayed; each return names its own.
- **Clear Bearings** left no consolidated report. Its conclusions were
  rebuilt from issue comments. The records "G1" and "Second Nature" were
  not found.
- **One journey run.** Other than Charter's rc.6 run, no consumer journey
  was executed in the operation.
- **Relayed records.** The dispositions of 20 December and the answers of
  19 December reached the recording sessions by relay. Neither is
  confirmed in a public record.
- **This record.** It was prepared by the session that wrote Wayfinder's
  return. That session copied the consolidated record and the addendum
  without change, and wrote the overview. One reviewer subagent
  (reviewer-renata profile) of the same session read the overview against
  the returns and the dispositions. Its findings were folded in before the
  pull request was opened: section 1 was added to the map, and the
  independence table was cut back to what the returns state. It had no
  part in writing the overview.

## Since, in Wayfinder

- Commit
  [`ec736c7`](https://github.com/open-kitty/wayfinder/commit/ec736c7) on
  `main`: the roadmap's superseded release statements marked, by another
  session working from the RC9 debrief, at 07:59 UTC, before the
  dispositions were given. It is the correction section 8 asks for, made
  earlier and for another reason. It overtook
  [pull request 100](https://github.com/open-kitty/wayfinder/pull/100),
  which made the same correction in answer to section 8.
- [Pull request 101](https://github.com/open-kitty/wayfinder/pull/101):
  ADR-0007 conditions 1 and 4, recovered (dispositions, section 3).
