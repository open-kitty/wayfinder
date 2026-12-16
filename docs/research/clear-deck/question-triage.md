---
title: Clear Deck question triage
description: Where every entry of the UK, DA, D and Q registers went when the one worklist replaced them, the operator's answers of 29 November verbatim, and the old-anchor maps.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, clear-deck, worklist, provenance, historical-record]
related:
  - research
  - plans/open-decisions
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-answers-2026-12-11-clear-deck
---

# Clear Deck question triage

> [!WARNING]
> **An undertaking record. Not a register, not architecture, not a
> decision.** This page says where each entry of the earlier question
> registers went when [Operation Clear Deck](./README.md) replaced them
> with the one [worklist](../../plans/open-decisions.md). It is kept so
> that no question was dropped silently. It is not maintained: an open
> matter is followed on the worklist, never here. The dispositions are the
> reconciliation's reading; nothing is ratified by appearing in a column.

Baseline: Wayfinder `173498b`. The registers as they stood are kept as
written: UK-01 to UK-70 in the
[reconciliation record](../untangled-kitty/untangled-kitty-reconciliation.md),
DA-01 to DA-33 in the
[domain questions](../cartography/questions.md), and D-01 to D-16 with
Q-01 to Q-14 in
[open decisions at `173498b`](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/open-decisions.md).
The glossary as it stood, with the examples and earlier wordings the
rewrite cut, is [kept beside this page](./glossary-as-at-173498b.md).

Four entries were settled during the reconciliation by the
[Architect's answers of 11 December 2026](../../context/architect-answers-2026-12-11-clear-deck.md):
ADR-0005 recorded as accepted with ADR-0002 withdrawn; the qualification
of ADR-0004 for Events only; "Governed Operation" kept as a name; and
custody seated in work context as Candidate.

## Triage of the registers

Categories, from the commission (section 10): **A** answered by established
direction; **B** duplicate or consequence of another decision; **C**
editorial or explanatory; **D** solution design, deferrable; **E** delegated
engineering discretion; **F** consequential and unresolved.

"Dec 1–4" and "3.1–3.4" are the disposition; "U" is the decision on
Undertaking; "UKdir" is the direction of the reconciliation commission of
11 December 2026. The last column names the worklist heading, by this key:

| Short name | Heading on the worklist | Anchor |
|---|---|---|
| Who answers | Who answers for an Undertaking and who accepts a result | `#who-answers-for-an-undertaking-and-who-accepts-a-result` |
| Custody home | A home for custody of results and the operational record | `#a-home-for-custody-of-results-and-the-operational-record` |
| Dependencies | Who keeps an established dependency available | `#who-keeps-an-established-dependency-available` |
| Expectations | How expectations from several contexts combine | `#how-expectations-from-several-contexts-combine` |
| History | What operational history is authoritative for | `#what-operational-history-is-authoritative-for` |
| Refusal | Refusal, lapse and concurrent attempts | `#refusal-lapse-and-concurrent-attempts` |
| Recipes | Recipes and binding governance in Charter | `#recipes-and-binding-governance-in-charter` |
| Default placement | The default placement of coordination records | `#the-default-placement-of-coordination-records` |
| Assurance | What an assurance claim establishes | `#what-an-assurance-claim-establishes` |
| Supported guarantees | Which existing guarantees are supported | `#which-existing-guarantees-are-supported` |
| Core contracts | The contracts Core adapts to | `#the-contracts-core-adapts-to` |
| Approval | Approval in Wayfinder beyond ADR-0001 | `#approval-in-wayfinder-beyond-adr-0001` |
| Left to solution design | (one line in that list) | `#left-to-solution-design` |
| Settled earlier | (one line in that table) | `#settled-earlier` |

### UK-01 to UK-70

| Id | Cat | Disposition | Worklist |
|---|---|---|---|
| UK-01 | A | Names, not a partition (UKdir, Dec 1). "Governed Operation" kept as the name of the arrangement, meaning direct governed invocation (Architect, 11 December). Residue: governance never keys on the name | Settled earlier; Expectations (one line) |
| UK-02 | A | As UK-01; the work is a Work Package (Dec 3). The existing tool's "Op" is an implementation term, not the definition | Settled earlier; Expectations (one line) |
| UK-03 | B | Consequence of Dec 1, recorded by ADR-0005 (Accepted); engine and canvas are candidate realisations; ADR-0002 withdrawn | Settled earlier |
| UK-04 | B | Establishing act attaches to the Undertaking (U); who may establish is the accountability decision; names are glossary | Who answers |
| UK-05 | F | Not prerequisites (Dec 1) is answered; relation of Mission Type, definition and Charter revisions is open | Recipes |
| UK-06 | D | Delegated fulfilment: Undertaking, nested arrangement or attempt; follows accountability | Left to solution design |
| UK-07 | C | Project and repository are separate contexts (UKdir); Goal and Project are glossary entries | – |
| UK-08 | A | Dec 3 names Contribution and disposition; Result/Outcome readings are glossary | – |
| UK-09 | B | Duplicate of UK-55 and D-06; answered with them by Dec 3 | Left to solution design |
| UK-10 | F | 3.2 gives direction (expected evidence, witnesses, no self-detected truncation); sense of "authoritative" open | History |
| UK-11 | B | Intended guarantee decided (3.2, "established" dependencies); who owes it is the dependencies decision | Dependencies |
| UK-12 | A | Material supplied 11 December | – |
| UK-13 | B | How a dependency is established and who permits substitution | Dependencies |
| UK-14 | B | Same as DA-10; fulfilment belongs to the Undertaking (U); who establishes it | Who answers |
| UK-15 | B | Incorporation is a disposition decision (Dec 3); whose act and what it may touch | Custody home |
| UK-16 | D | Semantic contracts per collaboration; not every exchange is an event (Dec 1, Dec 2); lightest record per Dec 3 | Left to solution design |
| UK-17 | D | Contribution identity and external references | Left to solution design |
| UK-18 | B | Existing guarantees stand (3.2); which they are; recovery owner | Supported guarantees; Custody home |
| UK-19 | B | With UK-10 | History |
| UK-20 | B | No mandatory artefact set (UKdir); any floor is with UK-10 | History |
| UK-21 | A | Independent of arrangement, heavier or lighter (U, Dec 1); re-verification under stricter governance is with Expectations | – |
| UK-22 | A | One Objective, several Undertakings: ruling of 7 December read under U | – |
| UK-23 | F | 3.2: semantics to be established, conflicts surfaced; the rule itself open | Expectations |
| UK-24 | B | Undertaking is a listed context (UKdir); whether its terms bind or select | Expectations |
| UK-25 | A | Not all governance is Charter content (response of 7 December to DA-17; UKdir) | – |
| UK-26 | D | How expectations reach a directly invoked actor | Left to solution design |
| UK-27 | B | Standing of a result under an unpermitted arrangement | Expectations |
| UK-28 | C | Authority = standing to decide; authorisation = one exercise. Working vocabulary | – |
| UK-29 | A | No universal cardinality; package survives reassignment (Dec 3); nested dispatcher is with Who answers | – |
| UK-30 | B | Attempt is an occurrence of performing (Dec 3); its place follows the custody decision | Custody home |
| UK-31 | B | Endings distinct (UKdir); who establishes each; "not accepted" is with Refusal | Who answers |
| UK-32 | B | Reliance on partial results after interruption | Refusal |
| UK-33 | A | Work Package is intended work, may exist before allocation (Dec 3); earlier entry is history | – |
| UK-34 | C | Candidate test for a significant decision; restraint: not every decision needs a record | – |
| UK-35 | B | Proportion judged under contextual governance (U); whose judgement prevails | Who answers |
| UK-36 | F | Pending is not approval (AC-10.4); lapse open | Refusal |
| UK-37 | C | Whether awareness shows decisions; a page matter | – |
| UK-38 | C | Standing given by the Architect; one home (source record); relation to INV/QA is editorial | Supported guarantees (depends) |
| UK-39 | A | Three logical roles, no fourth (Dec 4) | – |
| UK-40 | C | Methodology, not architecture; stays with the methodology page's own limits | – |
| UK-41 | C | OCDD as philosophy, ways of working as local practice: reading kept | – |
| UK-42 | C | Commission's wording, debrief's as practical meaning | – |
| UK-43 | C | Motto about architecture, guiding principle about conduct | – |
| UK-44 | C | Methodology page already lists evidence for and against | – |
| UK-45 | C | No instrument universally mandatory (UKdir); further exclusions not architectural | – |
| UK-46 | C | Methodology; the refusal part is Refusal | – |
| UK-47 | C | Methodology | – |
| UK-48 | C | Methodology; commission §16 imposes no fixed arrangement | – |
| UK-49 | C | Methodology; no new record-keeping is authorised | – |
| UK-50 | C | Aligned, neither derived from the other | – |
| UK-51 | C | Methodology; recorded as a limitation there | – |
| UK-52 | A | Extent of approval: stated by UKdir, then Dec 1–4 | – |
| UK-53 | A | U decides. Domain home stated as candidate (response of 7 December to DA-03) | – |
| UK-54 | A | U: identifiable and referenceable, no record prescribed | – |
| UK-55 | A | Dec 3 states the shared semantics and what is not universal; least record is design | Left to solution design |
| UK-56 | B | Boundary of coordination and performance | Custody home |
| UK-57 | F | Named open by UKdir; 3.3 gives distinctions, no answer | Who answers |
| UK-58 | B | What an Undertaking is: U. Establishing act is with Who answers; no record required, so not every request need be counted | Who answers |
| UK-59 | C | A deadline may sit in the Objective, an expectation or a condition; left to actors | – |
| UK-60 | F | Gathers the failure paths; split between combination and lapse | Expectations; Refusal |
| UK-61 | B | External sources as contexts; "repository" is a term of one realisation | Expectations |
| UK-62 | D | Who consults and who reports; asked or read | Left to solution design; Assurance |
| UK-63 | F | 3.2 protects within supported operations; exclusion and irreversible work open | Refusal |
| UK-64 | A | No universal cardinality; package may exist before allocation (Dec 3); answering for joint work is with Who answers | – |
| UK-65 | F | No mandatory review (Dec 3, 3.3); who holds acceptance by default open | Who answers |
| UK-66 | F | 3.1 asks for explicit consideration of refusal | Refusal |
| UK-67 | F | 3.1: determine domain relationships. Custody seated in work context as the current Candidate (Architect, 11 December); separate concerns remain the open alternative | Custody home |
| UK-68 | F | Form answered (analytical concerns, no schema; 3.2); who owes each is open | Dependencies |
| UK-69 | B | Lifetimes of arrangement, package, attempt: package outlives attempts (Dec 3); what a heavier arrangement kept | Custody home |
| UK-70 | C | Compounds read in the current sense; homonyms are glossary entries | – |

### DA-01 to DA-33

| Id | Cat | Disposition | Worklist |
|---|---|---|---|
| DA-01 | A | Response of 7 December: keep domain and subdomain | – |
| DA-02 | C | They cover and extend Work coordination (7 December); earlier decomposition page becomes history | – |
| DA-03 | A | Objective with strategic intent; coordination consumes it (7 December). Persistence is design | – |
| DA-04 | A | Charter: ways of working; organisation: who may decide (7, 9 December). Technical permissions | Left to solution design |
| DA-05 | A | Debrief of 9 December: no organisational service; proportionate | – |
| DA-06 | D | Deferred by the Architect; organisational domain is supporting | Left to solution design |
| DA-07 | C | Measurable against verifiable: glossary wording | – |
| DA-08 | B | Point 2 answered (U, 7 December); who commits and who assigns | Who answers |
| DA-09 | B | Founding wording superseded (U, Dec 1); relation of Type, definition, revisions | Recipes |
| DA-10 | B | Same as UK-14 | Who answers |
| DA-11 | A | No Value Realisation domain (7 December) | – |
| DA-12 | D | Three acts distinct (7 December, Dec 3); binding a role to a holder | Left to solution design |
| DA-13 | A | No semantics from dashed lines (7 December) | – |
| DA-14 | A | Requests for information are legitimate interactions (7 December) | Left to solution design (contracts) |
| DA-15 | C | Relocation is within the commission's editorial authority (§8) | – |
| DA-16 | B | Consequence of Dec 1, recorded by ADR-0005; same as UK-03. Awareness shows, does not intervene (7 December) | Settled earlier; Core contracts (source) |
| DA-17 | A | Transition guard is a special case; Charter need not own every guard (7 December) | – |
| DA-18 | A | Signposts, signals, facts, evidence not interchangeable (7 December) | – |
| DA-19 | A | Overtaken; response of 7 December | – |
| DA-20 | B | Priorities given 7 December; 3.1 | Refusal; Left to solution design |
| DA-21 | A | Adequacy relative to contribution and context (7 December); grain is delegated | – |
| DA-22 | D | Selection and activation of a Charter | Left to solution design |
| DA-23 | B | Live governance; revision chosen by governance (1, 8 December); same as D-07 | Recipes |
| DA-24 | B | Charter expresses, others observe and enforce: candidate; who chooses a response | Expectations |
| DA-25 | D | Values and scores; "no number decides" kept as candidate | Left to solution design |
| DA-26 | B | Preference never displaces an obligation; exclusivity is design | Expectations; Left to solution design |
| DA-27 | B | Who may waive, and recording a deviation | Expectations |
| DA-28 | B | What an authorisation attaches to; existing policy stands until changed; 3.4 | Assurance |
| DA-29 | D | Guarantees met outside Charter | Left to solution design |
| DA-30 | C | The perspectives: a matter of how the architecture work is done | – |
| DA-31 | C | Handbook practice; no target topology presumed (commission §14) | – |
| DA-32 | E | Urgency is the operator's, through remediation triage; term merge is glossary | – |
| DA-33 | C | Illustrative examples kept, marked | – |

### D-01 to D-16 (open decisions)

| Id | Cat | Disposition | Worklist |
|---|---|---|---|
| D-01 | A | ADR-0001 | Settled earlier |
| D-02 | B | Founding sources bind as direction, subject to current direction (Dec 1). ADR-0002 withdrawn in favour of ADR-0005 | Settled earlier; Core contracts (source) |
| D-03 | A | ADR-0003; residue (marking material elsewhere historical) is outside Wayfinder | Settled earlier |
| D-04 | F | Who ratifies a guarantee; the unnamed set. Approving single register entries is with D-12 | Supported guarantees; Approval |
| D-05 | D | Allocation and verification bindings | Left to solution design; Supported guarantees (depends) |
| D-06 | D | Engine floor is a candidate mechanism's design (Dec 1); shared floor answered by Dec 3; recursion as UK-06 | Left to solution design |
| D-07 | F | Governance live (1 December); definition of work in flight open | Recipes |
| D-08 | D | Technical contract (Dec 2 keeps it apart from the semantic one) | Left to solution design; Assurance |
| D-09 | B | Placement of records is the default-placement decision; record authority is the history decision | Default placement; History |
| D-10 | D | Readout content; what it may claim is the history decision | Left to solution design |
| D-11 | D | Packaging and deployment | Left to solution design |
| D-12 | F | The Architect's own practice; unchanged | Approval |
| D-13 | A | Charter service authoritative (1 December); local copies are design; Charter-side supersession is the Charter team's; standing of the service as the contract Core adapts to is open | Settled earlier; Left to solution design; Core contracts |
| D-14 | D | Assess, do not assume (1 December) | Left to solution design; Core contracts (depends) |
| D-15 | D | Retained by the Architect for discussion; provider abstraction now a candidate mechanism | Left to solution design |
| D-16 | B | Messaging within Events is part of the custody decision | Custody home |

### Q-01 to Q-14

| Id | Cat | Disposition |
|---|---|---|
| Q-01 to Q-08, Q-14 | A | Answered by the operator, 29 November 2026; how the repository is run. The table is kept verbatim [below](#the-operators-answers-of-29-november-2026) |
| Q-09 to Q-13 | A | Rulings of the Architect, 29 November 2026; each already applied on the page it names (vision, ADR-0001, coordination semantics) |

### Other lists checked for duplicates (not registers to triage)

| Item | Goes with |
|---|---|
| Agenda C1 (a Mission's lifecycle), C5 (governance over time) | Recipes; C5.2–3 (citing the governance that applied) with History |
| Agenda C4 (composing governance), C8.2 (preference against obligation) | Expectations |
| Agenda C6 (participation and authority) | Who answers; Assurance |
| Agenda C2, C3, C7, C8.1, C8.3 | Charter solution design (Left to solution design) |
| Conflict C-08 | Recipes |
| Conflict C-09 (canvas against engine; INV-03) | Dec 1 (ADR-0005); Custody home; History |
| Conflict C-10 | Supported guarantees |
| Conflicts C-11, C-12, C-20, C-21, C-23, C-24 | Glossary and history (C); C-12 answered by U |
| Hidden Treasure "which layer leads" | Answered: Dec 1 |
| Hidden Treasure "atomicity or separation" | Answered in principle: Dec 4; the default is the Default placement decision |
| Hidden Treasure "the floor for work" | Answered: Dec 3 |
| Hidden Treasure "direct work to carry review or acceptance" | Answered: Dec 3, 3.3 (none by default) |
| Hidden Treasure "who answers", "decision authority represented at all" | Who answers; Assurance |
| Hidden Treasure "which copy is the record", "standing of the Charter service" | Dec 2; Core contracts; Left to solution design |
| Hidden Treasure "UJ-14 requirement or counter-probe" | Left to solution design |

### Counts

| Register | A | B | C | D | E | F | Total |
|---|---|---|---|---|---|---|---|
| UK | 15 | 20 | 19 | 5 | 0 | 11 | 70 |
| DA | 11 | 10 | 6 | 5 | 1 | 0 | 33 |
| D | 3 | 3 | 0 | 7 | 0 | 3 | 16 |
| Q | 14 | 0 | 0 | 0 | 0 | 0 | 14 |
| All | 43 | 33 | 25 | 17 | 1 | 14 | 133 |

The 14 entries in F, with the B entries that point at them, consolidate
into eleven open decisions. A twelfth heading, "The contracts Core adapts
to", holds what ADR-0005 and the Architect's answer on ADR-0004 leave open.
Of Hidden Treasure's nine "consequential" UK groups, all nine are carried
(UK-55 and UK-09 as answered by Decision 3). Of its "candidates for
removal", none is kept as a decision; UK-01 and UK-02 leave one line under
Expectations, and D-16 is folded into Custody home.

Judgements a reader may want to revisit: UK-06 (recursive or delegated
fulfilment) is treated as a consequence of "Who answers" and a design
line; D-15 was retained by the Architect for discussion and is listed
under "Left to solution design" with that note, not resolved; and the
methodology questions below.

### The methodology questions UK-40 to UK-51

UK-40 to UK-51 are real questions about the OCDD methodology, not about
the architecture. They are not on the architectural worklist and were not
answered. They are kept here for the methodology's maintainers: the full
entries, with their reasoning, are in the
[reconciliation record](../untangled-kitty/untangled-kitty-reconciliation.md),
and the methodology's own stated limits are on the
[methodology page](../../context/methodology.md).

## The operator's answers of 29 November 2026

Verbatim from `docs/plans/open-decisions.md` as at `173498b`, section
"Questions for the operator". Only the link targets were changed, so that
they resolve from this folder; Q-13 now points to the page in the
historical record.

These are not decisions about the system. Most concern how this repository
is run (labels, continuous validation, the branch ruleset); they were
raised by the inception where the founding direction was silent or two
sources differed. The operator answered Q-01 to Q-08 on 2026-11-29 during
the inception, and Q-09 to Q-14 the same day after the alignment review.
Q-01 to Q-08 and Q-14 settle how this repository is run. Q-09 to Q-13 are
rulings of the Architect on the knowledge base.

| # | Question | Operator's answer |
|---|---|---|
| Q-01 | Commit the inception dossier to Wayfinder? | Yes, as Markdown: [inception dossier](../../context/inception-dossier.md). |
| Q-02 | Who holds approval authority, under which actor id? | A role, not a person: the **Architect**, with its holder listed in `.github/CODEOWNERS`. Decided in [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md), accepted 2026-11-29. |
| Q-03 | Label colours: one per family, or the dossier's split colours? | The dossier's split colours for `needs:` and `impact:` ([`.github/labels.yml`](https://github.com/open-kitty/wayfinder/blob/main/.github/labels.yml)). |
| Q-04 | How to hold the six operator-experience principles? | As refinements of QA-11 to QA-13, and on the [principles](../../context/principles.md#operator-experience) page, cross-referenced through `related`. |
| Q-05 | Keep or retire GitHub's default labels? | Retire them; the apply script removes them only with `--prune`, and only when unused. |
| Q-06 | Keep the dossier's two extra acceptance scenarios? | Keep AS-09; leave out the release-qualification scenario. |
| Q-07 | Run the Doc Kitty validators in CI? | Yes ([repository governance](../../operations/repository-governance.md#continuous-validation)). |
| Q-08 | Apply a `main` ruleset? | Already applied as `main_protected`; documented in [repository governance](../../operations/repository-governance.md#branch-ruleset). |
| Q-09 | Must other domains be expressible, or should they be? The brief says "must", the dossier and README "should". | **Must.** Given 2026-11-29, after the alignment review ([vision](../../context/vision.md)). |
| Q-10 | ADR-0001's Context and Consequences say "four perspectives"; §4 defines three and an approval state. Editorial correction or superseding ADR? | Editorial. Corrected and recorded in [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)'s corrections table. |
| Q-11 | Operations, changelog and source-record pages fit none of ADR-0001's perspectives. May they say "not architectural knowledge"? | Yes. |
| Q-12 | Sentences recorded only in a steer filed with the investigation, used under QA-11, QA-12 and AS-07: ratify or drop? | "Ratify." The sentences are retained as intended direction; this does not approve their pages, which stay `draft` until approved under ADR-0001. There are two steer sentences, not three: QA-11 and AS-07 had paraphrased the same one, and both now quote it. |
| Q-13 | May restrictions on hierarchy, as policy, name Charter as their holder? | Yes ([coordination semantics](../founding-solution-architecture/coordination-semantics.md)). |
| Q-14 | Doc Kitty's convention says to split files over about 300 lines. Is that a limit here? | No. It is loosened to advice, not a restriction (2026-11-29). A page may be longer when splitting it would cost coherence. |

## Old anchors with inbound links, and their new targets

Counted over `docs/`, `README.md` and `site/src` at the baseline `173498b`,
excluding links a page makes to itself. Pages under `docs/research` are
kept as written, so their links are repointed only where they would
otherwise break. Paths are from the repository root; bare `#anchors` are on
`docs/plans/open-decisions.md`.

### `docs/plans/open-decisions.md` (197 inbound links)

| Old anchor | Inbound | Of which in docs/research | New target |
|---|---|---|---|
| (no anchor) | 49 | 3 | docs/plans/open-decisions.md (the page) |
| `#d-07-definition-revision-binding` | 18 | 0 | #recipes-and-binding-governance-in-charter |
| `#d-06-semantic-floor-and-recursive-fulfilment` | 17 | 0 | #left-to-solution-design |
| `#d-08-transition-request-and-outcome-contract` | 16 | 0 | #left-to-solution-design |
| `#d-13-authority-over-the-active-charter` | 16 | 0 | #settled-earlier (local copies: #left-to-solution-design; standing of the service: #the-contracts-core-adapts-to) |
| `#d-09-ledger-and-artefact-storage` | 13 | 0 | #the-default-placement-of-coordination-records (where records are kept); #what-operational-history-is-authoritative-for (record authority) |
| `#questions-for-the-operator` | 13 | 0 | #settled-earlier (the verbatim table: [above](#the-operators-answers-of-29-november-2026)) |
| `#d-05-allocation-and-verification-bindings` | 11 | 0 | #left-to-solution-design |
| `#d-04-ratification-of-expectations` | 8 | 0 | #which-existing-guarantees-are-supported |
| `#d-10-neutral-state-readout` | 6 | 0 | #left-to-solution-design (what a readout may claim: #what-operational-history-is-authoritative-for) |
| `#d-12-approval-granularity-delegation-and-page-status` | 6 | 0 | #approval-in-wayfinder-beyond-adr-0001 |
| `#d-15-human-participants-and-execution-providers` | 6 | 0 | #left-to-solution-design |
| `#d-16-what-messaging-means-within-events` | 6 | 0 | #a-home-for-custody-of-results-and-the-operational-record |
| `#d-11-packaging-and-deployment` | 4 | 0 | #left-to-solution-design |
| `#d-14-which-consumer-integrates-first` | 4 | 0 | #left-to-solution-design (or #the-contracts-core-adapts-to) |
| `#d-03-scope-of-approved-current-architecture` | 3 | 0 | #settled-earlier |
| `#d-01-approval-act-and-accountable-role` | 1 | 0 | #settled-earlier |

Old anchors with no inbound link: `#d-02-ratifying-the-founding-baseline`,
`#decisions-about-the-system`, `#decisions-about-wayfinder`, `#decided`.
The page linked itself twice at
`#d-12-approval-granularity-delegation-and-page-status`.

Accepted records that link here, to be repointed as link repair only:
ADR-0001 (D-01 to `#settled-earlier`; D-12, five links, to
`#approval-in-wayfinder-beyond-adr-0001`), ADR-0003 (D-03 to
`#settled-earlier`), ADR-0004 (D-05 to `#left-to-solution-design`).
ADR-0002 links D-04 and D-06.

### `docs/architecture/domain/questions.md` (211 inbound links)

The page is retired to `docs/research/cartography/questions.md`. A link
that cited an entry for what is now stated goes to the architecture page; a
link that cited an open question goes to the worklist; a link kept only for
provenance goes to the retired page by full URL
(`https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md`).

| Old anchor | Inbound | Of which in docs/research | New target |
|---|---|---|---|
| (no anchor) | 46 | 5 | docs/plans/open-decisions.md (the page); for provenance only, the retired page in docs/research/cartography/questions.md |
| `#da-08-commissioning-assignment-and-who-commits` | 21 | 0 | docs/plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result |
| `#da-10-who-assesses-fulfilment` | 17 | 0 | docs/plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result |
| `#da-11-value-realisation` | 10 | 0 | docs/architecture/domain/strategic-coordination.md#boundaries |
| `#da-17-the-two-meanings-of-guard` | 10 | 0 | docs/architecture/domain/contextual-governance.md#kinds-of-influence |
| `#da-16-the-canvas-and-operational-coordination` | 9 | 0 | docs/plans/open-decisions.md#settled-earlier |
| `#da-03-where-objective-sits` | 8 | 0 | docs/architecture/domain/strategic-coordination.md#purpose-and-scope |
| `#da-12-binding-roles-to-role-holders` | 8 | 0 | docs/plans/open-decisions.md#left-to-solution-design |
| `#da-04-the-charter-domain-work-definition-and-governance` | 7 | 0 | docs/architecture/domain/charter-domain.md#boundaries |
| `#da-09-mission-type-mission-definition-and-the-founding-wording` | 7 | 0 | docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter |
| `#da-14-requests-for-information` | 7 | 0 | docs/architecture/domain/collaboration-catalogue.md#kinds-of-exchange |
| `#da-20-failure-and-uncertainty-in-the-interactions` | 6 | 0 | docs/plans/open-decisions.md#refusal-lapse-and-concurrent-attempts |
| `#da-07-what-measurable-means` | 5 | 0 | docs/context/glossary.md |
| `#da-18-where-signposts-and-signals-belong` | 5 | 0 | docs/architecture/domain/contextual-governance.md#kinds-of-influence |
| `#da-22-selection-activation-and-their-cardinality` | 5 | 0 | docs/plans/open-decisions.md#left-to-solution-design |
| `#da-27-waiving-obligations-and-recording-deviations` | 5 | 0 | docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine |
| `#da-28-continuity-of-authorisation` | 5 | 0 | docs/plans/open-decisions.md#what-an-assurance-claim-establishes |
| `#da-29-guarantees-provided-outside-charter` | 4 | 0 | docs/plans/open-decisions.md#left-to-solution-design |
| `#da-05-the-organisational-domain-and-the-deferred-capability` | 3 | 0 | docs/architecture/domain/organisational-domain.md#realisation |
| `#da-06-classifying-the-domains` | 3 | 0 | docs/plans/open-decisions.md#left-to-solution-design |
| `#da-21-assessing-realisations` | 3 | 0 | docs/architecture/domain/capabilities-and-realisations.md#relation-to-existing-realisations |
| `#da-26-exclusivity-and-values-against-obligations` | 3 | 0 | docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine |
| `#da-19-which-perspective-first` | 2 | 0 | none (overtaken); the retired page for provenance |
| `#da-23-revision-applicability-under-work-in-flight` | 2 | 0 | docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter |
| `#da-24-does-charter-determine-enforcement` | 2 | 0 | docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine |
| `#da-01-domain-or-subdomain` | 1 | 0 | docs/architecture/domain/README.md#the-domains |
| `#da-02-strategic-and-operational-coordination-and-work-coordination` | 1 | 0 | docs/architecture/domain/README.md#the-domains |
| `#da-13-what-the-dashed-lines-mean` | 1 | 0 | docs/architecture/domain/README.md#the-structural-view |
| `#da-15-relocating-the-existing-pages` | 1 | 0 | none (done by this reconciliation); the retired page for provenance |
| `#da-31-evolutionary-assessment-in-practice` | 1 | 0 | docs/handbook (practice); the retired page for provenance |
| `#da-32-research-evidence-to-settle` | 1 | 0 | none (the operator's remediation triage); the retired page for provenance |
| `#raised-by-the-commission-of-11-december-2026` | 1 | 0 | docs/plans/open-decisions.md |
| `#raised-by-the-commission-of-8-december-2026` | 1 | 0 | docs/plans/open-decisions.md |

Any DA anchor not listed had no inbound link.
