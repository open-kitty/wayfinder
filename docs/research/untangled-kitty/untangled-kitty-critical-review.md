---
title: Critical review of the design of 11 December
description: Four reviewers challenge the Untangled Kitty design on the thirteen points the commission names. Their verdicts, counterexamples and disagreements are reported unreconciled.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, untangled-kitty, domain-architecture, critical-review, challenge, validation]
audience:
  - profile: architect
    guidance_text: Nothing here is your direction and nothing is decided. Read the disagreements preserved and the proposed questions first. Reviewer proposals are challenges, not design.
  - profile: kitty-maintainer
    guidance_text: The reviews are of the design, not of any existing code. No finding here says what an implementation does or should do.
  - profile: software-engineer
    guidance_text: The guarantees the reviewers ask to have stated are questions for the Architect. None is a requirement, a record, a state or a component.
  - profile: innocent-bystander
    guidance_text: Four readers were asked to find what is wrong with the design. This page reports what each said and where they did not agree.
related:
  - research
  - research/untangled-kitty/untangled-kitty-reconciliation
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - research/untangled-kitty/coordination-scenarios
  - research/untangled-kitty/capability-and-collaboration-views
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The commission, section 17, which asks for this challenge.
---

# Critical review of the design of 11 December

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the findings that were taken up are applied in the topic pages, and what
> stayed open is in the [worklist](../../plans/open-decisions.md). Only this
> note, the frontmatter and link targets have changed, and the pages it links
> to have been rewritten since.

The commission asks for the design to be challenged by specialised reviewers,
on thirteen named points, with disagreement preserved. This page is that
challenge. It reports what four reviewers said. It does not reconcile them
and it adds no verdict of its own.

*View: domain decomposition.*

> [!IMPORTANT]
> **Nothing on this page is the Architect's direction.** Every verdict,
> counterexample, alternative model and proposed statement below is a
> reviewer's challenge. None is adopted, none is design, and none changes
> what the other pages of the undertaking say. "The Architect approves the
> conceptual direction, not every inferred consequence or potential
> implementation." (commission, section 17)

> [!NOTE]
> **How the reconciliation of 11 December treated these findings.** The
> Architect's
> [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
> stated the established direction after these reviews were made, and said
> that challenges do not by themselves supersede it (section 8). The
> findings below are unchanged. Their effect is recorded on the
> [reconciliation page](./untangled-kitty-reconciliation.md#questions-for-the-architect),
> topic by topic:
>
> - **Challenges to established direction are retained, with what would
>   follow if they were accepted.** For example, that the undertaking is
>   governed rather than a source of governance, and that "repository" is a
>   term of one realisation
>   ([governance contexts](./untangled-kitty-reconciliation.md#governance-contexts));
>   and that continuity of required availability has no obligor
>   ([guarantees](./untangled-kitty-reconciliation.md#guarantees-and-independent-lifetimes)).
> - **Inconsistencies caused by historical terminology are corrected on the
>   current pages.** The direction makes Mission and Governed Operation
>   names for recognisable arrangements, not a partition, which meets the
>   *domain* and *practice* objection at point 2 and supersedes the first
>   pass's option (b) for UK-01
>   ([arrangement semantics](./untangled-kitty-reconciliation.md#arrangement-semantics-mission-and-governed-operation)).
>   "One responsible actor per allocation" is no longer read as universal
>   ([allocation and participation](./untangled-kitty-reconciliation.md#allocation-and-participation)).
>   The compounds of Mission are read in the current sense
>   ([vocabulary](./untangled-kitty-reconciliation.md#vocabulary)).
> - **Unresolved concerns are retained as open questions.** Undertaking
>   identity ([topic](./untangled-kitty-reconciliation.md#undertaking-identity)),
>   accountability above the Work Package
>   ([topic](./untangled-kitty-reconciliation.md#accountability-and-authority)),
>   shared Work Package properties
>   ([topic](./untangled-kitty-reconciliation.md#shared-work-package-properties-and-lifecycle)),
>   the authority of history
>   ([topic](./untangled-kitty-reconciliation.md#history-authority-and-proportionate-traceability))
>   and governance failure paths
>   ([topic](./untangled-kitty-reconciliation.md#governance-failure-and-exceptions)).
>
> Where this page says the design pages "have not been changed", it
> describes the first pass. The pages have since been revised to the
> direction, not to adopt any reviewer's proposal.
>
> Where a reviewer says that the Switchyard material, the journeys, the
> desiderata or the full invariants "are not held", or asks for them to be
> supplied, that is now answered by the recovered sources: the
> [acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md)
> and [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md), as recorded under
> [UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received);
> the reviewers did not read them, their findings are unchanged, and the
> reviews write the identifiers as I01 and UJ10 where the source has I-01
> and UJ-10.
>
> **Since decided.** The reviews ask what makes an Undertaking the same
> Undertaking (UK-53, UK-54). The Architect decided this on 11 December 2026
> ([baseline acceptance](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md),
> section 1): an Undertaking is identifiable and referenceable, and authorised
> actors determine whether to amend one or establish another, with no formal
> identity calculus. The reviewers' text below is kept as written; the
> operational questions that remain are on the
> [worklist](./untangled-kitty-reconciliation.md#architectural-worklist).

## Standing of this review

### What was asked

"Do not treat the attached design as an unquestionable specification."
"Use appropriately specialised reviewers to challenge the design." "Use
counterexamples and alternative interpretations." "Distinguish genuine
conceptual deficiencies from differences in naming preference or
implementation convenience." "Where reviewers disagree, preserve the
disagreement and its rationale." "Do not manufacture consensus."
([commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#17-critical-challenge-and-independent-review),
section 17)

### Who the reviewers were

Four agent sessions. Each was given one lens and the same sources, and none
of them wrote the pages under review. This page names them by lens.

| Lens | What it looked for |
|---|---|
| *Domain* | Ubiquitous language, what makes a thing the same thing over time, boundaries between concerns, accidental entities, homonyms. |
| *Governance* | Authority, delegation, accountability, audit and assurance, with regulated settings in mind. |
| *Practice* | Whether a working coordinator outside software, with no patience for ceremony, could use the vocabulary. It walked three cases of its own: six typos in a printed programme, a commissioned research report with two researchers who disagree, and a volunteer-run conference. |
| *Guarantees* | What must stay true when work is interrupted, retried, reassigned, run concurrently or partly lost, and what the Independent Lives evidence does and does not show. |

### Limits of their independence

- All four were started by the same coordinating session and are the same
  kind of agent. Their independence from one another, and from the writers
  of the pages, is limited to that.
- No person is among them. The challenge from outside that
  UK-51 asks about has not happened.
- This page was compiled by a fifth session acting as editor. It reports and
  does not review.

### What each reviewer did not read

The reviews were made read-only. The *practice* and *guarantees* reviewers
state the commit they read, `7b2a4e4`. Each reviewer declared its coverage:

| Lens | Read | Declared as not read, or read only in part |
|---|---|---|
| *Domain* | The commission in full, the debrief, the six design pages, the glossary, operational coordination, strategic coordination, coordination semantics, the Mission Coordination canvas. | The Independent Lives reports; the Switchyard material, which Wayfinder does not hold; any code. |
| *Governance* | The commission in full; five design pages; the organisational domain, chain of accountability, behavioural influence, invariants, Purpose before proxy; the enforcement and waiver passages of the Charter domain. | The debrief was searched for the passages the pages quote, not read end to end. Of the reconciliation page only the questions, scenario and criteria sections. The journeys, desiderata and full invariants are not held. The reviewer also says its lens is biased towards the regulated case. |
| *Practice* | The commission in full, the debrief, four design pages in full, the scenarios and principles of the two methodology pages, the Innocent Bystander persona. | Placement and lifetimes and the reconciliation page only in the parts that bear on the thirteen points. No research report is listed. |
| *Guarantees* | The commission in full; placement and lifetimes, work packages and execution, decisions and operational history in full; the Independent Lives synthesis and its reports on scenarios and on capabilities and guarantees in full; invariants; coordination semantics. | Contextual governance was not read, so the reviewer gives no verdict on point 7. Undertakings and coordination and the reconciliation page in part. The debrief, the research write-up and its corrections by search. Nothing was run. |

Two further limits follow from the timing.

- The pages have moved since the commit the reviewers read, for reasons other
  than these reviews. Placement and lifetimes has been rebased on section 14
  of the commission; UK-11 has been rewritten around section 14; UK-56 has
  been added for the ninth area of section 18; and the
  [coordination scenarios](./coordination-scenarios.md) page, with scenarios
  outside software, did not exist. Where a finding below describes a page as
  it then stood, this page says so.
- The reviews are of the **design**, not of the prose. Remarks on wording are
  reported only where a reviewer said the wording carries a conceptual
  consequence.

### Conventions on this page

- Verdict words are the reviewers' own. Quotation marks mark verbatim text,
  from the commission, the pages or a report. Everything else is summary
  kept close to the reviewer's words.
- *Genuine* means the reviewer called the weakness a conceptual deficiency.
  *Naming* means the reviewer called it a preference.
- Issue numbers such as #7931 are those of the
  [Independent Lives dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md)
  and are kept only where a reviewer argued from them.
- UK ids link to the questions on the
  [reconciliation page](./untangled-kitty-reconciliation.md#questions-for-the-architect).
  UK-13 to UK-20 are rows of its
  [retained-open table](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).

## Summary matrix

The thirteen points are the commission's, in its order and wording. Each
cell is the reviewer's verdict in the reviewer's words. The last column says
only whether the verdicts agree. It does not average them.

| # | The commission asks whether | *Domain* | *Governance* | *Practice* | *Guarantees* | Agreement |
|---|---|---|---|---|---|---|
| 1 | "Undertaking and operational coordination are meaningfully distinct." | Holds with qualification | Holds, with qualification | Holds | Holds with qualification | Agree that it holds; three qualify the verdict |
| 2 | "The distinction between Mission and Governed Operation remains useful." | Does not hold as drawn | Holds with qualification; partly cannot be judged | Does not hold | Holds with qualification, weakly | Differ |
| 3 | "Shared Work Package semantics introduce ambiguities or inappropriate constraints." | Holds with qualification | Holds with qualification | Yes, they do; the proposition holds with qualification | Yes, three of each; the proposition holds only with qualification | Agree |
| 4 | "Single-actor responsibility is compatible with legitimate delegation." | Holds with qualification | Holds with qualification; the qualification is substantive | Holds with qualification | Holds with qualification | Agree on the verdict; differ on what the qualification is |
| 5 | "The abstraction supports simple work without unnecessary ceremony." | Holds with qualification | Holds | Holds with qualification, and the qualification is serious | Holds with qualification | Differ |
| 6 | "The abstraction supports substantial collaborative undertakings without losing accountability." | Cannot be judged from the sources | Does not hold as written; cannot be fully judged without the journeys | Holds with qualification | Does not hold at integration; cannot be judged elsewhere | Differ |
| 7 | "Contextual governance is represented at appropriate scopes." | Holds with qualification | Holds with qualification | Holds with qualification | Cannot be judged from the sources I was given | Three agree; one gave no verdict, not having read the page |
| 8 | "Decision authority is correctly separated from guidance and technical permission." | Holds | Holds as a separation; holds with qualification as a design | Holds | Holds | Agree on the separation; one qualifies the design |
| 9 | "Progressive elaboration preserves work identity and relevant history." | Holds for the Work Package; not shown for the Undertaking | Holds for identity; holds with qualification for history | Holds with qualification; partly cannot be judged | Cannot be judged; as stated it is an intention, not a guarantee | Differ |
| 10 | "Mission Types remain useful without becoming mandatory." | Holds with qualification | Holds with qualification | Holds with qualification | Holds with qualification | Agree |
| 11 | "The design accommodates non-software undertakings." | Holds with qualification | Holds with qualification; partly cannot be judged | Holds with qualification | Holds for writing; not shown beyond it; three constraints are software-shaped | Differ on how far it is shown |
| 12 | "Existing Independent Lives guarantees remain intact." | Holds with qualification; partly cannot be judged | Holds with qualification | Cannot be fully judged from the sources; nothing I read weakens them | The premise does not hold; the pages mostly avoid the error; three leaks | Differ |
| 13 | "The proposed terminology introduces conflicts with established concepts." | Conflicts are introduced | It does. Most are naming; two are substantive | Yes, several | Yes, four that affect guarantees | Agree that it does; differ on which conflicts are genuine |

## Point by point

### 1. Undertaking and operational coordination

**Domain.** Distinctness has a clean witness: an Undertaking that exists
between commitment and commencement with no arrangement at all. Undertaking
does not collapse into Objective, since the difference is commitment. It
does collapse into the Mission of 7 December exactly, so Undertaking is the
old concept under a new name and the untested concept is the Mission of 11
December. The two sides are not the same category: an Undertaking is an
entity, while an arrangement that varies along six concerns and changes in
place is a description of how an Undertaking is conducted. Counterexample:
one dispatcher, one board and one working session coordinate work for two
Objectives committed separately; the design does not say whether that is one
arrangement serving two Undertakings.

**Governance.** The distinction is necessary and not only useful, because
the Undertaking is where commitment sits and commitment is where
accountability attaches. The design gives the Undertaking no accountable
party: the phrase about commitment names an act and not who performed it or
under what authority. Counterexample offered as a test: two operators
independently commit to the same Objective; on the reviewer's reading there
are two Undertakings and two accountable parties.

**Practice.** The strongest point of the design. A report changes lead
author and method and is still the report; a conference changes its whole
crew. Counterexample: work whose identity is its arrangement, such as a
weekly editorial meeting, a standing rota or an on-call shift, where no
objective is pursued to completion. The model has no place for standing
work.

**Guarantees.** The separation does real work under failure, since the
pursuit should survive the loss of its arrangement, and that is where it is
untestable. An identity that survives its arrangement must be carried by
something outside the arrangement. Counterexample: a human-led arrangement
keeps its coordination notes in one place and that place becomes
inaccessible; nothing says what identifies the Undertaking, who can say
which Work Packages belonged to it, or whether a fresh start is the same
Undertaking restarted or a new one.

**Where they agree.** All four say the distinction holds and all four say
the Undertaking has no stated identity criterion. Three of the four offer a
reading of it built on the commitment (see
[alternative models](#alternative-models-and-vocabularies-proposed)).

**Where they disagree.** On whether an arrangement is a countable thing at
all. *Domain* reads it as adjectival, a description of an Undertaking, and
says UK-21 dissolves on that reading; the same reviewer says its own
two-Objectives counterexample would refute that reading if answered one way.
*Practice* says some work has no identity apart from its arrangement.
*Guarantees* ranks the missing identity criterion higher than the pages do.

**Genuine or naming.** *Domain*, *governance* and *guarantees*: genuine.
*Practice*: genuine and already logged; the word Undertaking is good.
*Domain* adds one naming item it thinks worth fixing: *operational
coordination* names both the domain and the arrangement of one Undertaking.

**Bears on.** [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity), [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements), [UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings).

### 2. Mission and Governed Operation

**Domain.** Does not hold as drawn. The two are not co-ordinate kinds: the
commission's arrangement B has an operator who manually invokes several Work
Packages, so direct invocation is an act that occurs inside human-led
coordination, and an act and a structure are not alternatives.
Counterexample: on Monday an operator asks an editor for a pass on chapter
3, on Tuesday for a pass on chapter 4 using the style decisions from the day
before; nothing observable says whether that is a Governed Operation twice
or a human-led Mission. Take away what the debrief says a Mission need not
have, what the Undertaking now carries and what the Work Package carries,
and what is left is coordination of more than one package.

**Governance.** Holds with qualification; partly cannot be judged. The
distinction is useful only if something is decided by it, and something is,
because the commission lets governance say which arrangements are
appropriate or permitted. Counterexample: governance says releases require a
Mission; an operator performs the release as six direct invocations in a
row, coordinating in their head; nothing observable differs from six
Governed Operations, so the rule cannot be applied. The reviewer's
alternative is that governance should attach to properties of the work
(stakes, reversibility, whether the performer may accept their own result)
and not to the arrangement's name.

**Practice.** Does not hold. A human-led, single-package Mission without a
recipe and a Governed Operation differ in nothing anyone could point at.
The distinction is drawn at the wrong joint: the commission's six
independently varying concerns are the model, and two regions of that space
have been given proper nouns. Something does turn on it, since governance
may require a Mission Type and a direct invocation may grow.

**Guarantees.** Holds with qualification, weakly. If Work Package semantics
are shared, the distinction is useful only if some guarantee differs between
the two, and the pages name none. Counterexample: a directly invoked package
is interrupted and handed to another actor; from then on someone holds an
allocation, a history of two attempts and a partial result, which is
coordination. A Governed Operation therefore recovers only by becoming
coordinated, at the worst moment to change arrangement.

**Where they agree.** Nothing observable separates a single-package,
human-led Mission from a Governed Operation, and something may nonetheless
depend on the difference. *Domain* and *practice* independently say the six
concerns of the commission are dimensions on which two kinds have been laid.

**Where they disagree.** On the verdict, and on the recommendation under
UK-01. See [disagreements preserved](#disagreements-preserved), items 1 and
2.

**Genuine or naming.** *Domain*: genuine, with a separate naming problem in
"Governed" and "Operation". *Practice*: genuine, with a naming problem on
top. *Governance*: the name is a naming matter with a real risk, since in
assurance terms "governed" is a claim that needs evidence. *Guarantees*:
UK-02 is naming; which guarantees attach to which arrangement is a
deficiency.

**Bears on.** [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission), [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation), [UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas), [UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit), [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements).

### 3. Shared Work Package semantics

**Domain.** The kernel is sound; the definition and the claim are both wider
than the kernel. The definition puts a phase into the identity: work is
"allocated to a responsible actor", yet identity survives reassignment and
packages are outlined before anyone is allocated. The reviewer fills the
table the pages leave mostly "not stated": intent, scope, identity, attempts,
completion, result and who answers are intrinsic; dependencies, ordering,
lane, who may accept the result and the named progression lifecycle are
relational. Shared semantics should be stated for the intrinsic column only.
Identity of intended work is conferred by a holder, so a holder and a name
are implied.

**Governance.** The cell that matters most is acceptance. In the commission's
typo example the actor performs, incorporates and reports, and acceptance is
absent. Either silence accepted, which makes silence an authorising act, or
acceptance is not part of the semantics under direct invocation, which means
the semantics are not shared. The reviewer's way out names an owner and adds
no step: acceptance is always someone's, and under direct invocation the
requester holds it unless governance places it elsewhere.

**Practice.** True at the level a practitioner cares about: an edit is an
edit whoever asked. The inappropriate constraints are in the Work Package
definition and not in the sharing: allocation to a responsible actor fails
pull-based and volunteer work, and one responsible actor per allocation
fails co-authorship. Counterexample to sharing: in the printed-programme
case the requester is also the acceptor, while in a recipe-driven regulated
release the acceptor must not be the requester.

**Guarantees.** Three ambiguities and three inappropriate constraints.
Nothing says attempts on one package are one at a time; an interruption
cannot always be told from slowness, so reassignment on suspicion can leave
two writers to one result, which the reviewer calls the #7300 and #7940
family re-created one level down. A directly invoked package has no Mission
Type, so either a floor exists or direct work has no test of a legitimate
transition. INV-09 applied to the typo case would force a second party into
an act the reviewer reads as legitimately one actor's. One meaning realised
under several arrangements is a shape the research records as failure-prone,
and no holder of the shared meaning is named.

**Where they agree.** The proposition holds only with qualification; the
table on the pages is mostly "not stated"; acceptance is the property that
differs or is unclear under direct invocation. *Domain* and *practice*
independently object to "allocated" in the definition.

**Where they disagree.** On what the typo example shows about acceptance
(*governance* and *practice* read it as absent; *guarantees* reads
production, acceptance and incorporation as one act), and on UK-54. See
[disagreements preserved](#disagreements-preserved), items 5 and 6.

**Genuine or naming.** All four: genuine. *Domain*: genuine but small for
the wording, where it proposes "allocable". *Practice*: genuine, modest.

**Bears on.** [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property), [UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity), [UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance), [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe),
[UK-33](./untangled-kitty-reconciliation.md#uk-33-the-earlier-work-package-entry).

### 4. Single-actor responsibility and delegation

**Domain.** It holds if "responsible" means *answers for* and performance is
carried by attempts; the reviewer agrees with the recommendation under
UK-29. Counterexample: jointly held work, such as two authors of one
section, a review panel or a surgical team. The rule forces a nominal lead
or an artificial split, and the fix is to say whether an actor may be a
group.

**Governance.** The puzzle under UK-29 is partly mis-framed: at the top
level a dispatcher allocates packages and is not the allocatee of one, so
the puzzle is real only in the nested case. Three statements are missing
that any delegation scheme needs: delegating does not transfer
answerability; authority to decide does not travel with an attempt unless
the one passing it was entitled to pass it on; the chain of answerability
ends at a human authority holder. Counterexample: an operator delegates to a
dispatcher, which allocates to a specialist, which spawns a helper, which
drops a required check; the design says the helper's capability confers
nothing and does not say who answers. A second counterexample: by choosing
who plays reviewer under a recipe, a dispatcher chooses the holder of an
acceptance right.

**Practice.** Holds if "responsible" means the one who answers; then an
editor who hands the index to a freelancer is still responsible, as in
subcontracting everywhere. It does not hold if it means the one doing the
work, and the sources use the word both ways. Counterexample: deliberate
two-actor responsibility as a control, such as a two-signature rule on cash.
One responsible actor is a sound default and a false universal.

**Guarantees.** "One responsible actor per allocation" states neither at
most one at any time nor at least one at all times, and recovery needs both.
Counterexample: the responsible actor is the one that was interrupted and
cannot be reached. Until reallocation nobody is stated to answer for the
partial result and the side effects already made. The recommendation under
UK-29 is sound for delegation and does not cover the gap between
allocations.

**Where they agree.** All four reach the same verdict. *Domain*,
*governance* and *practice* independently say the word "responsible" points
at what the organisational domain calls accountable. *Domain* and *practice*
independently raise jointly held work.

**Where they disagree.** On the recommendation under UK-06, which *domain*
rejects, and on whether the puzzle under UK-29 is correctly framed, which
*governance* disputes while the other three accept the recommendation as it
stands. See [disagreements preserved](#disagreements-preserved), item 7.

**Genuine or naming.** *Domain*: part genuine (joint responsibility), part
naming ("responsible"). *Governance*: genuine. *Practice*: a naming issue
that becomes conceptual if left. *Guarantees*: genuine, a missing statement
of who holds the work between attempts.

**Bears on.** [UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment), [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion), [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work), [UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results).

### 5. Simple work without unnecessary ceremony

**Domain.** Conceptually it holds: for the typo case Objective, Undertaking,
direct invocation and Work Package are four descriptions of one act. There
is no lower bound. Counterexamples: a request to explain a function; a
spoken request to fix a typo on a whiteboard. If these are Undertakings
every request anywhere is one; if not, an exclusion criterion is needed and
there is none. Eleven named levels for one act invite a handle for each.

**Governance.** Holds. The typo case is convincing and the pages tie the
difference to stakes and governance, not arrangement. Counterexample that
tests the boundary: one character corrected in a dosage line or a contract
clause. The design handles it only if someone judges proportion before work
starts, and who judges is open; with no named judge, cautious actors
re-create ceremony and bold ones skip it.

**Practice.** Holds in intent; in structure the defence is a guardrail
sentence repeated on every page, which is a promise. The reviewer counts
seven named things for a one-line request. A proportionate model would
collapse to one thing in the small case by construction and become more only
when something forces it. The reference example is simple because it is
reversible: six typos in Markdown and six typos going to plate are the same
size and need different handling.

**Guarantees.** It holds for idempotent work. Counterexample: add a dated
notice to six files, interrupted after three. The second attempt must learn
what the first did, and if the only trace is in a lost session the work
either duplicates or needs a trace written before the effect. Proportion
should be stated against what a retry needs to know.

**Where they agree.** Size is not what decides how much is needed. Each of
*governance*, *practice* and *guarantees* names a different thing that does:
stakes, reversibility and who bears the cost, and non-idempotence.

**Where they disagree.** *Governance* gives an unqualified "holds" and says
the gap is a missing owner, not a deficiency of the abstraction. *Practice*
says proportionality is asserted and not achieved by construction, and
*domain* says the vocabulary is a structure that will outweigh the
guardrail. See [disagreements preserved](#disagreements-preserved), item 8.

**Genuine or naming.** *Domain*: genuine. *Practice*: genuine, not naming.
*Guarantees*: genuine, partly recorded already. *Governance*: not a
deficiency of the abstraction.

**Bears on.** [UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity), [UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking).

### 6. Substantial collaborative undertakings and accountability

**Domain.** Cannot be judged from the sources. Accountability within a
package is covered; at the level of the whole there is no named party.
Counterexample: an Undertaking under autonomous coordination whose
dispatcher spawns sub-coordinators while the operator directly invokes a fix
for the same thing. If packages are known only through an arrangement, the
directly invoked one is unaccounted for at Undertaking level.

**Governance.** Does not hold as written. Accountability is anchored at the
package and nowhere above it, while an auditor's questions are above the
package: who committed, who chose the arrangement, who decided the
decomposition, who accepted each result, who declared fulfilment.
Counterexample: the coordinating actor is replaced mid-undertaking and its
allocation decisions and pending referrals existed only in its context;
coordination has no counterpart to "attempt". A second: twelve packages each
reported done, a wrong synthesis, every actor within remit, and no one
answering for the whole.

**Practice.** Holds with qualification. The decision split and the chain
from completion to acceptance to incorporation are what large collaborative
work needs. Weaknesses: joint responsibility; no test for an operationally
significant decision, when the decisions that matter later are the ones
nobody thought significant; the unanswered referral, which the reviewer
calls the commonest real stall.

**Guarantees.** Does not hold at integration; cannot be judged elsewhere.
Integration is where the research found accountability missing, and the
reviewer says all three incidents that did not fail closed (#7300, #7940,
#7887) were integration incidents. Counterexample: two Undertakings in one
Project share one coordination destination; one incorporates and the other's
records change. No concept says whose records those are.

**Where they agree.** *Domain* and *governance* independently find no
accountable party above the Work Package. *Governance* and *practice*
independently point to a dispatcher synthesising from reports it cannot
check.

**Where they disagree.** On the verdict: four different ones. See
[disagreements preserved](#disagreements-preserved), item 3.

**Genuine or naming.** *Domain*: a genuine gap. *Governance*: a genuine
conceptual deficiency whose fix is statements, not machinery. *Guarantees*:
a deficiency. *Practice* lists weaknesses and does not classify them.

**Bears on.** [UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work), [UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant), [UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral),
[UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property).

### 7. Contextual governance at appropriate scopes

**Domain.** The principle is sound; the scope list is the weakness. It mixes
five kinds: an organisational unit, a container of work, a storage
mechanism, a single pursuit and a function. Repository is a solution
mechanism in a domain position: what is the repository scope of a safety
programme? The Undertaking is what governance applies to and is not a scope.

**Governance.** Figure 2 mixes three kinds: standing jurisdictions, a
mandate and addressees. A mandate does not compose with a jurisdiction; it
is valid within it or it is not. Scopes are absent above the organisation
(law, regulation, contract), beside it (two organisations at once) and in
time (which governance was in force when the work was done). Counterexample:
the organisation requires independent review before publication, the
operator says to ship today and skip review, and a profile says to avoid
unnecessary process; the page as written gives the actor three contributions
and no rule.

**Practice.** The composition described matches how house style, a client's
style sheet, a brief and craft norms combine: a person reads them all and
uses judgement. The undertaking scope is really the brief, the thing
governed, and a brief cannot waive house rules. The missing scope is the
external party: the printer's deadline, the venue's rules, the funder's
terms. Repository as a scope is software leaking in.

**Guarantees.** No verdict; the page was not read. One gap is visible from
the other pages: which governance binds a second attempt after a
reassignment, that in force at allocation or at the new attempt.

**Where they agree.** *Domain*, *governance* and *practice* independently
say the undertaking scope is not a governor but the thing governed, and that
the scope list mixes kinds. *Governance* and *practice* independently find
the external party missing. *Domain* and *practice* independently object to
repository as a scope.

**Where they disagree.** On UK-23: *governance* rejects the recommendation
of no rule now; *practice* says having no answer to conflicts is acceptable
for now, because people resolve them by asking. See
[disagreements preserved](#disagreements-preserved), item 9.

**Genuine or naming.** *Domain*: genuine. *Governance* and *practice* do not
classify the mixed list; *governance* treats the missing derogation
principle as substantive.

**Bears on.** [UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes), [UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance), [UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance), [UK-07](./untangled-kitty-reconciliation.md#uk-07-goal-and-project), [UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor).

### 8. Decision authority, guidance and technical permission

**Domain.** Holds; the best-founded part of the design. It depends on two
unsolved points only: knowing when an Objective has changed, and the
boundary of an Undertaking.

**Governance.** Correct as a separation, with three weaknesses as a design.
The actor asks itself whether it is within delegated authority, and on the
yes branch for a decision it also judges not significant nothing need be
recorded, so excess of authority on that path is undetectable by
construction. The grant of delegated authority is never evidenced. Technical
permissions are placed nowhere, so the space in which violations happen has
no steward. Counterexample: an agent holds publishing credentials and
release authority was never written down; nothing would notice if it
proceeded.

**Practice.** Holds; the cleanest part, confirmed outside software by the
helper with the venue key. Uncertainty about authority is the normal state
in volunteer and small organisations. The design treats it as an exception
to refer, and the working rule there is that whoever is present decides and
tells the core group.

**Guarantees.** Holds. The separation is a safety property only and nothing
gives liveness: a referral nobody answers leaves dependent work running on
the old objective. Counterexample: in two incidents of the research the
guarantee was first stated by an operator ruling after the failure.

**Where they agree.** All four say the separation holds, and three call it
the best part of the design. *Governance*, *practice* and *guarantees*
independently raise the unanswered or unanswerable referral.

**Where they disagree.** Only *governance* qualifies the verdict, on the
ground that the constrained actor is its own judge at the boundary. The
others record the related gaps as open items and not as defects of the
separation.

**Genuine or naming.** *Domain*: no defect in the separation. *Practice*:
not a deficiency in the separation; a gap in how it degrades. *Guarantees*:
an open item correctly recorded. *Governance*: conceptual, under its second
objection.

**Bears on.** [UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation), [UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant), [UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion), [UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral), [UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness).

### 9. Progressive elaboration, identity and history

**Domain.** It holds for the Work Package, provided the usage in which a
Governed Operation is the directly invoked work is dropped. For the
Undertaking the pages' own illustration assumes the conclusion: an editorial
pass grows into research and redrafting and the page says the Undertaking is
the same throughout, though the Objective widened and a further commitment
was made. Five counterexamples a criterion must handle: an emergent pursuit
with no act of commitment, a fork, a merge, a revised Objective, and
de-elaboration.

**Governance.** Elaboration can add coordination; it cannot add history that
was never captured. Counterexample: work starts as a direct editorial pass
under light expectations and grows into a publication subject to review and
sign-off; the earliest changes sit inside a governed result with no account
of who checked what. The design needs to say that earlier work is then
re-verified or its thin record is accepted as a deviation by someone
entitled to accept it.

**Practice.** Right as a requirement, and it cannot be shown to hold because
the thing whose identity is preserved has no identity criterion and the
guardrail forbids naming a carrier. Counterexample: elaboration that
retroactively reclassifies done work, as when a completed chapter becomes
one of two competing contributions awaiting selection. Its identity is
preserved and its standing is not.

**Guarantees.** Cannot be judged. The risk is not duplicated records but
the reverse: a directly invoked editorial pass leaves only a conversation,
and a later synthesis package must depend on its result. Either a record is
written after the fact or the dependency points at a by-product that may be
gone. Once a Mission exists its event record is authoritative for its
progression and the part before the Mission is not in it, so history is
split by construction.

**Where they agree.** All four say the claim cannot be shown for the
Undertaking without an identity criterion. *Domain*, *governance* and
*guarantees* independently say history that predates the added coordination
is either absent or must be made afterwards. *Domain*, *practice* and
*guarantees* independently raise the move to a lighter arrangement.

**Where they disagree.** On the verdict, from "holds for identity" to
"cannot be judged". *Governance* treats identity as holding and locates the
weakness in history; *domain* and *guarantees* say identity itself is not
established for the Undertaking.

**Genuine or naming.** *Domain* and *guarantees*: genuine. *Governance* and
*practice* do not use the word here; both describe a gap in the design and
not a matter of naming.

**Bears on.** [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity), [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements), [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities), [UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance).

### 10. Mission Types, useful and not mandatory

**Domain.** Two things share one name: a recipe as knowledge and advice to a
coordinator, and an interpreted definition that is input to an engine. If
the meaning of progression comes only from a Mission Type, any work that
wants progression semantics needs one, and optionality is nominal. The
commission's section 7 says a Mission Type is not a prerequisite for the
existence of an Undertaking; it does not say so of a Mission, which the
debrief adds.

**Governance.** The guard against repetition acquiring normative force is
well stated. Counterexample: governance makes a recipe required, the recipe
permits discretion, and the dispatcher uses that discretion to drop the
consistency review. Unless a recipe marks which of its parts bind, a
required recipe is unenforceable. Who has standing to make a recipe required
is not said.

**Practice.** The concept travels best of all outside software: run sheets,
production schedules, the document of how it was done last year. The real
threat of becoming mandatory is tooling that makes the recipe path the only
smooth one, and habit. Recipes for single pieces of work, such as a
copy-edit checklist, are the most common in practice and the definition
excludes them.

**Guarantees.** Not mandatory only if something other than a Mission Type
can establish a legitimate transition. Counterexample: a recipe is adopted
midway; it is not said whether transitions made before adoption are now
judged by it.

**Where they agree.** All four reach the same verdict. *Domain* and
*guarantees* independently say optionality depends on a floor that exists
without a type. *Domain* and *practice* independently say that "Mission
Type" is a misnomer once it is not the type of Missions in general.

**Where they disagree.** On where the threat lies: in the source of
progression meaning (*domain*, *guarantees*), in a required recipe with
unmarked discretion (*governance*), or in tooling and habit (*practice*).
These are different findings and no reviewer disputes another's.

**Genuine or naming.** *Domain*: genuine, plus a naming incoherence.
*Guarantees*: a deficiency, already recorded. *Practice*: naming, with one
conceptual gap (recipes for single pieces of work). *Governance* does not
classify.

**Bears on.** [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe), [UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor), [UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit), [UK-48](./untangled-kitty-reconciliation.md#uk-48-the-arrangement-wayfinder-keeps-reusing).

### 11. Non-software undertakings

**Domain.** The spine transfers. Three limits: the model is project-shaped,
so standing responsibilities with no verifiable outcome are neither
Undertakings nor anything else in the vocabulary; attempts assume
repeatability, which a surgical procedure, a negotiation or a live
performance does not have; several realisation terms sit in domain
positions.

**Governance.** The concepts are free of software terms; the proportionality
argument is not, since capture through ordinary execution works because
software tooling leaves a request, a change and a report behind. A site
inspection or a clinical judgement leaves nothing unless someone writes it
down. Regulated work outside software has a named, qualified person who must
personally sign, statutory retention, and duties attaching to a legal
person.

**Practice.** The core distinctions transfer and were used in all three of
the reviewer's cases. What does not transfer: examples that are writing done
like software; machine words such as invoke, dispatcher and spawn; time,
since nothing in the eleven concepts has a deadline; physical and
irreversible results; standing work.

**Guarantees.** Holds for writing and is not shown beyond it. Three
assumptions are software-shaped: that a retry is possible, where a poured
slab cannot be repeated or undone; that absence is a definite, testable
fact; and that the three placement roles generalise from findings about one
storage arrangement. Substitution and renegotiation fit rival resources such
as a crane well.

**Where they agree.** All four say every example of 11 December is writing
or software. *Domain* and *practice* independently find standing work
without a place. *Domain*, *practice* and *guarantees* independently raise
irreversible work. *Governance* and *practice* independently say ordinary
execution leaves nothing behind where there is no tooling.

**Where they disagree.** On how much has been shown, not on the findings.

**Genuine or naming.** *Domain*: genuine, to be stated as a scope limit.
*Governance*: not a deficiency of the abstraction; an untested claim.
*Practice*: mostly example and naming problems; time and pull-based
allocation are conceptual. *Guarantees*: a deficiency for selection among
valid contributions; other items may be naming.

**Bears on.** [UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received), [UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles), [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks). The
[coordination scenarios](./coordination-scenarios.md) page was added after
the reviews and was not read by any reviewer.

### 12. Independent Lives guarantees

**Domain.** Nothing in the new design weakens I01 to I08. The five lifetimes
were listed before the split, and there are now at least four more things
with lifetimes: the Undertaking proper, the arrangement, the Work Package
and the attempt. Reading every lower-case "undertaking" in the research as
the new concept gives that concept a provenance it did not have.

**Governance.** The page preserves the research's standing and does not
over-claim. The gap is that accountability evidence has latent dependants: a
future reviewer, auditor or disputing party who does not exist when the
environment is retired. Counterexample: a specialist session's transcript is
the only record of why a seventh typo was left alone; the result is
incorporated, the session discarded, every stated invariant honoured and the
account gone.

**Practice.** Nothing read weakens them, and they pass the reviewer's tests
outside software. The reviewer could not say "holds" because the full
invariants, desiderata and journeys are not in the repository, and because
the placement page, as it then stood, had not been reconciled with section
14 of the commission.

**Guarantees.** The premise does not hold. The research established no
guarantee: it catalogued guarantees of one implementation that were broken.
The phrase could refer to the implementation's observed guarantees, none of
which is named anywhere; to the five-lifetime distinction, intact as a
hypothesis; or to continuity of required availability, a hypothesis the
research advised against formalising with an owner. The reviewer walks eight
cases through the new concepts and counts two made intelligible, one whose
outcome is named, and five on which the list is silent or wrong-sided; for
#7931 it finds the failure intelligible after the fact and not prevented.

**Where they agree.** No reviewer finds that the design of 11 December
weakens what the research holds. *Practice* and *guarantees* independently
found the placement page out of step with section 14 at the commit they
read. *Domain*, *practice* and *guarantees* independently say the lifetimes
now include the Undertaking without a criterion for when one has ended.

**Where they disagree.** On whether the point has a subject. See
[disagreements preserved](#disagreements-preserved), item 4.

**Genuine or naming.** *Domain*: genuine but small. *Guarantees*: a
deficiency, and a standing problem in the commission's wording.
*Governance* and *practice* do not classify.

**Bears on.** [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity), [UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants), [UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles), [UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received), [UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks),
[UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).

### 13. Terminology conflicts

**Domain.** Conflicts are introduced. The genuine one is that the head noun
moved and its compounds did not: Mission Proposal, Commissioning, child
Mission, Mission outcome, Mission Type, Mission definition, Mission Engine
and Progression each still depend on Mission meaning the pursuit. The
reviewer lists the rest as naming, and adds one the pages do not register:
Allocation, which the glossary already defines as assigning architectural
expectations to solution elements.

**Governance.** Most are naming; two are substantive. "Responsible actor"
means the one who answers for the package, which the organisational domain
reserves for accountability. "Resolved applicable guidance" covers binding
constraints, while in regulated usage guidance is what does not bind, so a
reader will under-read it.

**Practice.** In order of harm: Mission, which in ordinary English is a
committed pursuit of an objective and so means what Undertaking now means;
Governed Operation, which has three referents in its founding documents and
collides with the operations Wayfinder names; operational coordination;
responsible; Project, which outside this ecosystem is the word for what
Undertaking means.

**Guarantees.** Four that affect guarantees. *Invariant* covers two kinds of
statement: the INV entries say what must hold, and seven of the eight I
entries say what may not be inferred. *Guarantee* is used in section 14 for
a research hypothesis with no obligor. *Contribution* is a placement role,
an output and a lifetime. *Progression* is a Mission's and now also a Work
Package's.

**Where they agree.** All four say conflicts are introduced. *Domain* and
*practice* independently identify the Mission compounds as the worst.
*Domain*, *governance* and *practice* independently raise "responsible".
*Domain* and *practice* independently raise the collision of "Operation"
with Wayfinder's own named operations and with the existing tool's "Op".

**Where they disagree.** On which conflicts are genuine. *Domain*: only the
Mission compounds. *Governance*: "responsible actor" and "resolved
applicable guidance". *Practice*: Mission, as conceptual and not preference.
*Guarantees*: the two registers of invariants, as a deficiency in standing.
Each names a different set.

**Bears on.** [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning), [UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas), [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation), [UK-07](./untangled-kitty-reconciliation.md#uk-07-goal-and-project), [UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance),
[UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation), [UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants), [UK-33](./untangled-kitty-reconciliation.md#uk-33-the-earlier-work-package-entry).

## Disagreements preserved

Each item gives the positions and their rationale. None is resolved here.

### Between reviewers

**1. Whether the distinction between Mission and Governed Operation holds.**

| Position | Held by | Rationale |
|---|---|---|
| Does not hold | *Domain*, *practice* | Nothing observable separates the two. Direct invocation is an act found inside human-led coordination, so the two are not co-ordinate kinds (*domain*). The six concerns are the model and two of its regions have been named (*practice*). |
| Holds with qualification | *Governance*, *guarantees* | Something is decided by it, because governance may say which arrangements are permitted (*governance*). It would be useful if some guarantee differed between the two; none is named, so it holds weakly (*guarantees*). |

**2. What should be done about it.** *Domain*: bind Mission to a Mission
definition and keep no noun for arrangements. *Practice*: drop both nouns
and describe coordination by its dimensions, or keep "Mission" only for
coordination that has been written down. *Governance*: leave the edge blurry
and attach governance to properties of the work. *Guarantees*: state the
required durability of coordination information for each, or let nothing
depend on the difference.

**3. Accountability in substantial undertakings.** *Governance*: does not
hold as written, because accountability has no anchor above the Work
Package. *Guarantees*: does not hold at integration, where the research
found no accountable actor. *Domain*: cannot be judged, because the sources
name no party at Undertaking level. *Practice*: holds with qualification,
because the decision split and the chain from completion to incorporation
are what large work needs.

**4. Whether point 12 has a subject.** *Guarantees*: the premise does not
hold, since the research established no guarantee, and the commission's
section 14 states as settled ("the intended guarantee") what the research
labels a hypothesis. The same reviewer says the Architect may direct a
design intention, and that this is a decision to be recorded as one, not a
finding. *Domain*, *governance* and *practice* accept the premise and report
that nothing weakens the guarantees, each with a qualification.

**5. What the typo example shows about acceptance.** *Governance* and
*practice* read acceptance as absent from the commission's example, and say
this either makes silence an authorising act or shows the semantics are not
shared. *Guarantees* reads production, acceptance and incorporation as one
legitimate act of one actor, and objects that INV-09 with shared semantics
would force a second party into it. *Domain* places who may accept among the
relational properties and gives the requester by default under direct
invocation, which is also *governance*'s proposed way out.

**6. Smallest vocabulary or the eleven concepts.** *Practice*: eleven is not
proportionate; five nouns and ordinary adjectives would do the same job.
*Domain*: keeps most of the concepts, removes the nouns for arrangements and
redefines Mission. *Governance* and *guarantees* propose no reduction;
*governance* says the design draws the right distinctions and that its
weakness is not a wrong distinction.

**7. Recursion and delegation.** *Domain* reads a delegated package as still
one package whose holder organises it. *Governance* reads delegation at the
top level as ordinary allocation by the coordinating actor, with the puzzle
arising only when a dispatcher was itself allocated the package. *Practice*
reads it as subcontracting, with the delegator still answering. All three
keep the delegator answerable; they differ on what the delegated thing is.

**8. Whether proportionality is achieved or promised.** *Practice*: it is
asserted by guardrail and not achieved by construction; systems of this
shape grow a form for each noun. *Domain*: the guardrail is a sentence and
the vocabulary is a structure. *Governance*: point 5 holds, and what is
missing is an owner for the judgement of proportion. *Guarantees*: it holds
for idempotent work, and the trigger for more is what a retry must know.

**9. Whether a rule between scopes is wanted now.** *Governance*: yes, a
derogation principle, which it says is not a precedence algorithm.
*Practice*: no answer to conflicts is acceptable for now.

**10. Whether statements of principle are additions the commission
permits.** *Governance* proposes five sentences on answerability, four
defaults for silence and uncertainty, and a derogation principle, and says
none is a mechanism, record, field, state, event or approval step. The same
reviewer records the opposite reading against itself: a reader could harden
them into required fields, and if the Architect judges them "New mandatory
governance mechanisms" within section 20 of the commission they should stand
as reviewer challenge only. *Guarantees* asks for thirteen guarantees to be
stated with an obligor before any assessment. *Practice* would not change
the refusal to prescribe records, engines or lifecycles, and its honest rule
for the light case is to record on purpose where the stakes require it and
otherwise accept that nothing is kept. No reviewer settles whether a
statement that someone answers is governance machinery.

**11. Whether continued availability should have an owner.** *Guarantees*:
a guarantee nobody owes cannot be violated, tested or kept; either name who
owes it or call it a design aid everywhere and take it out of the assessment
criteria. *Governance*: the future reader of an account is a latent
dependant, and someone must speak for that need. The research, as
*guarantees* reports it, advised against formalising the concern with an
owner. The two reviewers agree that the present position cannot stand and
pull in different directions.

### Between a reviewer and the pages' recommendations

| Recommendation on the pages | Reviewer | The reviewer's position and rationale |
|---|---|---|
| [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission): option (b), a Mission is an arrangement whose coordination is itself kept as something identifiable | *Domain* rejects | It makes a record the defining criterion of a concept on pages that say no concept is a record, and defines Mission by one of the six concerns the commission says vary independently. The reviewer calls it circular. |
| The same | *Practice* accepts as a rescue, with a reservation | It is a real, observable line between coordination in someone's head and coordination written down. If that is the meaning, "Mission" is a poor name for it and "Governed Operation" is not its opposite. |
| [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion): a delegating Work Package delegates to a further Undertaking | *Domain* rejects | An Undertaking requires a commitment to an Objective. If an actor holding a package can create one, actors commission, which sits badly with the statement that the ability to spawn a specialist does not establish authority to commission. |
| [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities): leave INV-03 as it is and decide after the capability assessment | *Guarantees* rejects | The order is backwards: the assessment needs to know which of precedence, sufficiency and gap detection it is looking for. Precedence without sufficiency is unsafe. The page's sentence "A transition can be legitimate and unrecorded." cannot stand beside INV-03. |
| [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity): as it stood at the commit reviewed, a desideratum with no owner or mechanism implied | *Guarantees* rejects | A guarantee with no obligor cannot be tested or kept. The entry has since been rewritten around section 14 and still names no owner. |
| [UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes): option (a), no rule now | *Governance* rejects | A derogation principle is not an algorithm and is already implied by the page's own candidate. Without it an existing override mechanism cannot be judged against anything. |
| [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity): no recommendation between (a) and (b) | *Domain* says it is not really open | Option (b) is incompatible with section 8 of the commission; only (a) is coherent. *Guarantees* asks for a decision for (a). *Practice* says the question shows where the guardrail gives. |
| [UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment): the dispatcher stays responsible and the specialist performs an attempt | *Governance* qualifies | Right for the nested case; the entry should say that it is about that case. *Domain* and *guarantees* agree with the recommendation. |
| The eight questions listed as most consequential for the next step, as the list stood at the commit reviewed | *Governance* rejects the weighting | None of UK-23, UK-26, UK-27, UK-29, UK-34, UK-35 or UK-36 is among them, so an assessment could find an override, bypass or silent default and have no criterion for calling it right or wrong. The list has since been revised to ten and includes [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation), which gathers those paths; the single questions are still not on it. |
| "A category that is empty is not a gap." ([decisions and operational history](../../architecture/domain/decisions-and-operational-history.md)) | *Governance* rejects | True for doing the work. For accounting for it later, an empty category and an omitted one cannot be told apart. |
| The guardrail that the concepts are not entities | *Domain* rejects the wording | Work Package and Undertaking are entities conceptually, since identity through change is what the commission asserts of them. What the commission rules out is a mandatory persistent entity, and the pages have merged the two. |
| "The Undertaking is the same one throughout." (the elaboration example on undertakings and coordination) | *Domain* disputes | The example chosen to show preserved identity is one where the Objective widened and a further commitment was made. |
| I05 listed as a semantic invariant, and continued availability among the guarantees to establish | *Guarantees* rejects | I05 presupposes that continued need is a domain concern, the research's first unanswered question. As an assessment criterion it is, in the reviewer's words, "formalisation by the back door". |
| The reconciliation of INV-03 with the commission's caution as "qualified, not contradicted" | *Guarantees* disputes | The reviewer calls it "formally correct and operationally evasive". |

## The strongest objections

### By reviewer

**Domain.**

1. Mission is the accidental entity. Undertaking is the Mission of 7
   December renamed; what the design introduces is a narrowed Mission with
   no identity criterion and a set of compounds that still mean the old
   thing.
2. Arrangements are treated as kinds of thing when the commission describes
   dimensions. The reviewer says the boundary questions UK-01, UK-02, UK-21
   and UK-27 follow from that.
3. The two real entities have no identity criteria, and the guardrail hides
   it. Identity is conferred by a holder, so a holder and a name are
   implied.

**Governance.**

1. Accountability has no anchor above the Work Package. The design does not
   say who commits, on whose authority, who answers for the whole, that
   delegating does not shed answerability, or that the chain ends at a
   human.
2. The constrained party is the judge at every boundary, and silence is read
   as compliance. The minimal record cannot distinguish compliance from an
   unrecorded breach.
3. Every governance failure path is open, and none is treated as
   consequential for the next step.

**Practice.**

1. The model does not collapse in the small case; it only promises not to
   make anyone fill it in.
2. Mission and Governed Operation are a dimension presented as two kinds,
   and both names are wrong for it.
3. Work Package bakes in push allocation to exactly one actor, which
   misfits self-selected work, jointly owned work and deliberate two-person
   controls.

A fourth, smaller: the reference example of simple work is cheap because it
is reversible, and the design reads that as cheap because it is small.

**Guarantees.**

1. The guarantees have no obligors and no positive conditions. The eight
   semantic invariants forbid inferences, bind no one to ask anything before
   acting, and give no condition under which retirement is allowed.
2. The design is tested against one incident family of three and adds fresh
   instances of the other two: several attempts per package, roles that may
   coincide on one destination, several Undertakings in a Project with no
   boundary, and one meaning realised under several arrangements.
3. Identity and history are promised without a carrier, and INV-03 is left
   unsafe.

A fourth, procedural: at the commit reviewed the placement page had not been
re-read against section 14.

### Raised independently by two or more lenses

Convergence between reviewers who did not see each other's reports is
information. It is not agreement on a remedy.

| Objection | Lenses |
|---|---|
| The Undertaking has no stated identity criterion, and something durable is implied wherever its identity is relied on. | All four |
| A single-package, human-led Mission cannot be told from a Governed Operation by anything observable, and something may depend on the difference. | All four |
| The six independently varying concerns are the model; two kinds have been laid over them. | *Domain*, *practice* |
| No party is named as answering for an Undertaking as a whole. | *Domain*, *governance* |
| "Responsible" means answerable here, and the organisational domain uses the word the other way. | *Domain*, *governance*, *practice* |
| Jointly held work does not fit one responsible actor per allocation. | *Domain*, *practice*; *guarantees* by a case from the research |
| "Allocated" should not be part of what a Work Package is. | *Domain*, *practice* |
| Acceptance under direct invocation is unstated, and the typo example does not show it. | *Governance*, *practice*, *guarantees* |
| A progression floor without a Mission Type is needed before Mission Types are optional in more than name. | *Domain*, *guarantees* |
| The undertaking scope of governance is the thing governed, not a governor. | *Domain*, *governance*, *practice* |
| The external party is missing from the scopes. | *Governance*, *practice* |
| Repository is a software term in a scope position. | *Domain*, *practice* |
| The unanswered referral is unhandled. | *Governance*, *practice*, *guarantees* |
| Proportion follows something other than size. | *Governance*, *practice*, *guarantees*, each naming a different thing |
| A minimal record cannot support a later account, and ordinary execution leaves nothing where there is no tooling. | *Governance*, *practice* |
| Standing work with no verifiable outcome has no place. | *Domain*, *practice* |
| Irreversible work breaks the assumption that an attempt can be repeated. | *Domain*, *practice*, *guarantees* |
| The compounds of Mission still carry the old meaning. | *Domain*, *practice* |
| "Operation" collides with Wayfinder's named operations and the existing tool's "Op". | *Domain*, *practice* |
| The move to a lighter arrangement is unaddressed. | *Domain*, *practice*, *guarantees* |
| The placement page was out of step with section 14 at the commit reviewed. | *Practice*, *guarantees* |

## Alternative models and vocabularies proposed

> [!NOTE]
> **Reviewer proposals, not adopted.** Each is a challenge for the Architect
> to weigh. None is the design, none is recommended by this page, and none
> is to be read as a component, record or state.

### Models

| Proposal | Proposer | What it says | Cost stated by its proposer |
|---|---|---|---|
| Mission as an Undertaking conducted under a Mission definition | *Domain* | Three things with identity (Undertaking, Work Package, and Objective as a stated outcome), attempts as occurrences, coordination as attributes of an Undertaking, and no nouns for arrangements. A Mission is an Undertaking, or part of one, bound to a Mission definition. Direct invocation is an act, not a noun. | It contradicts the debrief in two places ("not necessarily recipe-driven", and the naming of B and C as Missions). B and C lose a noun. The Mission Engine becomes visibly narrower than operational coordination. Work without a Mission definition needs a progression floor from elsewhere. Statements that work requires a Mission must be rewritten. The existing tool's split of Ops and Missions loses a one-to-one concept, which the reviewer counts as neutral. |
| Recursive Undertaking and Work Package | *Domain*, noted and not pressed | Undertaking and Work Package may be one recursive concept, committed intended work with someone answering for it, with Undertaking as the name of a root. | The commission lists them as separate levels, and fulfilment against an Objective and completion of work would become relative to level. |
| Mission as a presentation name | *Domain*, as a conservative variant | Keep the debrief's naming and adopt option (c) of UK-01: Mission is a name like Campaign and nothing normative may depend on it. | Mission Engine and Mission Type are then named after a presentation term. |
| One piece of asked-for work that acquires the rest | *Practice* | A single thing that acquires an owner, a checker, siblings, a plan and a record only when something requires it. Responsibility is a relationship a piece of work can have none, one or two of. | Not stated as a cost. The reviewer notes the Mission Engine and existing vocabulary may make "Mission" unremovable, and gives a fallback meaning for that case. |
| Governance attached to properties of the work | *Governance* | Rules attach to stakes, reversibility and whether the performer may accept their own result, not to the name of an arrangement. | Not stated. |
| Identity of an Undertaking as its mandate or commitment | *Governance*, *domain*, *guarantees*, each separately | *Governance*: who committed, to what Objective, on whose authority; an authorised change of Objective amends the mandate. *Domain*: individuated by its commitment, with an Objective its holder may revise. *Guarantees*: not an identity but a commitment relation between a committer and an Objective, held by the organisational side. | *Domain* says its criterion fails honestly on the emergent pursuit with no act of commitment. *Practice* reports that in volunteer work commitment cannot be dated. The three readings are not the same: one is a mandate, one an entity, one a relation. |
| Intrinsic and relational properties of a Work Package | *Domain* | Shared semantics are claimed only for intrinsic properties; dependencies, ordering, lane, who may accept and the named lifecycle belong to the coordination. | Offered so that there is a position to reject. |

### Vocabularies

| Proposal | Proposer | What it says | Cost stated by its proposer |
|---|---|---|---|
| Five nouns and one adjective pair | *Practice* | Objective (including by when), Undertaking, Work Package or "piece of work", Result, Recipe. Coordination is an ordinary word described as light or heavy, in someone's head or written down, led by a person or by an agent, improvised or from a recipe. Execution Attempt and Task are kept as distinctions and not as nouns. | Not stated beyond the fallback for Mission. |
| "Mission Type" for the approach, "Mission definition" for its bound form | *Domain* | Names the knowledge and the interpreted definition apart. | Not stated. |
| "Allocable", not "allocated" | *Domain* | Removes a phase from the definition of a Work Package. | Called genuine but small. |
| "Coordination arrangement" as the only term for the instance | *Domain* | Keeps *operational coordination* for the domain. | Called cheap to fix. |

### Statements of principle

*Governance* proposes these as candidate statements, and says the guardrail
the pages repeat applies to them too. They are reported in full because the
disagreement in item 10 above is about them.

- **On answerability.** An Undertaking has someone who committed to it and
  answers for it. Delegating coordination or work does not transfer that
  answerability. Authority to decide does not pass with an allocation or an
  attempt unless the one passing it was entitled to pass it on. The chain of
  answerability ends at a human authority holder. Acceptance of a result is
  always someone's, and under direct invocation it is the requester's unless
  governance places it elsewhere.
- **On silence and uncertainty.** Uncertainty about authority is not
  authority. An unanswered referral leaves authority where it was; time
  confers nothing; referring does not discharge the referrer. The absence of
  a record establishes neither compliance nor breach. A record that
  applicable governance requires is an applicable constraint and is conveyed
  with the work.
- **On derogation and non-conformance.** What was made binding is relaxed
  only by, or under the authority of, whoever made it binding, and two
  binding expectations that cannot both be met are referred and not resolved
  by the actor. Work done under an unpermitted arrangement, or in ignorance
  of a binding constraint, yields a non-conforming result whoever is at
  fault. A constraint on the arrangement can realistically be checked only
  where results are accepted, incorporated or published.

*Guarantees* proposes two restatements: that after coordination is added,
each piece of work already established is identified by exactly one thing
and anything that later refers to it resolves to that thing; and that "no
silent reversal" become "no unreported loss and no false statement of
safety". Cost: neither is stated with one.

## What would change each reviewer's mind

| Lens | On | What the reviewer says it would need to see |
|---|---|---|
| *Domain* | Mission as accidental entity; arrangements as kinds | One normative consequence that turns on Mission-or-not and cannot be expressed through a Mission Type binding or the six concerns. Or a statement that human-led and autonomous coordination carry coordination state that is not package state. |
| *Domain* | Governed Operation | An instance with identity or state of its own that is not a Work Package plus an act of invocation. |
| *Domain* | Identity | An identity criterion for Undertaking in one sentence, tested against its five counterexamples, and an answer to UK-54 that is (a). |
| *Domain* | Shared semantics; non-software scope; terminology | The property table filled in; one worked case with no document and no code, or an explicit scope statement excluding standing responsibilities; a decision on the Mission compounds taken as a set. |
| *Governance* | Accountability above the package | The Architect stating that answerability for an Undertaking is deliberately the organisational domain's alone; or the journeys showing a multi-actor undertaking with a wrong result traced to an answerable party. |
| *Governance* | The constrained party as judge | One worked case in a regulated setting walked backwards from a later challenge and answered using only what ordinary execution left behind. |
| *Governance* | Failure paths | The full I01 to I08 and UJ10 to UJ12, if they cover silence, lapse and conflict; or an explicit decision that the assessment treats governance failure paths as out of scope, with the reason. |
| *Governance* | UK-23; point 12 | An example where the derogation principle gives the wrong answer; a ruling on UK-11 that continued need, including a future reader's, is or is not a domain concern with an owner. |
| *Practice* | Mission and Governed Operation | One case where two people would handle the same work differently because it is one and not the other, unexplained by the six concerns; or an observable test a volunteer coordinator could apply. |
| *Practice* | Proportionality | A walk of the typo case that counts what must durably exist to meet the stated guarantees and arrives at the request and the reply. |
| *Practice* | Allocation; eleven concepts | A walk of unclaimed, self-selected and jointly owned work through the definition without rewriting it; evidence that someone outside the project sorts ten real situations into the eleven definitions consistently. |
| *Practice* | Non-software fit; point 12 | One fully walked case with a physical, irreversible result and an external deadline, including a failure; the placement page reconciled with section 14 and the full invariants and journeys brought in. |
| *Guarantees* | Obligors | A statement that continued need is a domain concern, naming who owes availability and when the duty ends; or the opposite, with I05 and the two assessment criteria reworded as aids. |
| *Guarantees* | The evidence | The #8009 sequence run at the baseline; the tests of the #7887 and #7940 fixes run; a second fixture for each of the two unnumbered cases; a non-software case of something retired while needed. |
| *Guarantees* | Untested incident families | One worked scenario each for two Undertakings sharing a coordination destination and for a second writer during incorporation, showing which existing concept decides the outcome. |
| *Guarantees* | Identity, history and INV-03 | A decision on UK-54 for (a), and on UK-10 saying which of precedence, sufficiency and gap detection INV-03 means; a floor that gives direct work a legitimacy test without a Mission Type. |
| *Guarantees* | The basis | The placement page re-read against sections 14 and 18; the Switchyard findings and the full I01 to I08 supplied. |

## Consequences for the reference

### What the reviews have and have not changed

The commission asks for an account of "Which challenges materially affected
the design." (section 21). At the time of writing, **the design pages have not
been changed in response to these four reviews.** The reviews stand as
challenge. The questions in the list below have been added to the
[reconciliation page](./untangled-kitty-reconciliation.md#questions-for-the-architect),
which also marks each of its recommendations that a reviewer rejects and has
revised its list of the questions most consequential for the next step. No
recommendation there was changed or withdrawn. Whether any design page
changes is for the Architect.

Three findings describe the pages as they stood at the commit reviewed and
have since been overtaken, for reasons other than the reviews:

- Placement and lifetimes now says it has been rebased on section 14 of the
  commission. Whether that rebasing answers the four differences *guarantees*
  lists between section 14 and the debrief (the word "guarantee", the
  addition of transfer, the addition of integrity, and "distinction" for
  what the research calls a hypothesis) has not been checked by a reviewer.
- UK-11 now quotes section 14 and records continuity of required
  availability as the Architect's direction. It still names no owner, which
  is the substance of the objection.
- UK-56 now carries the ninth area of section 18, which *guarantees* found
  uncarried.

### Proposed new or sharpened questions for the Architect

Drawn from the reviews. Each names the lens or lenses it comes from. The
numbers 1 to 31 are local to this list. The questions themselves are kept
once, on the
[reconciliation page](./untangled-kitty-reconciliation.md#questions-for-the-architect),
and the line beginning with the word *Now* under each item gives the entry or entries
there that carry it: a new entry (UK-57 to UK-70), or an existing one that
has been extended. The text of each item is left as the reviews gave it.

1. Who answers for an Undertaking: the one who committed, the one who
   coordinates, or someone else? On whose authority is the commitment made,
   and must the chain of answerability end at a human authority holder?
   (*governance*, *domain*)
   Now [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking), [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking).
2. What is not an Undertaking? Is every request with a requester, a
   performer and a result one, or is there an exclusion criterion?
   (*domain*)
   Now [UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking).
3. Can an Undertaking come about without a datable act of commitment, as
   when separate pieces of work are seen afterwards to form one pursuit, or
   when volunteer work accretes? (*domain*, *practice*)
   Now [UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking), [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking).
4. Is an arrangement a countable thing with identity of its own, or a
   description of how an Undertaking is conducted? May one arrangement serve
   two Undertakings? (*domain*)
   Now [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements).
5. What does a Work Package belong to, now that the entry of 29 November is
   withdrawn: an Undertaking, an arrangement, or nothing? How is a directly
   invoked package for the same pursuit known at Undertaking level?
   (*domain*)
   Now [UK-33](./untangled-kitty-reconciliation.md#uk-33-the-earlier-work-package-entry).
6. Are attempts on one Work Package one at a time? If more than one may
   act, what reconciles them, and what may an attempt that was presumed
   interrupted still do after reassignment? (*guarantees*)
   Now [UK-63](./untangled-kitty-reconciliation.md#uk-63-concurrent-attempts-and-who-holds-work-between-attempts).
7. Who holds the work between attempts: who answers for a partial result
   and for side effects already made, from interruption until reallocation?
   What can a later attempt learn of an earlier attempt's effects?
   (*guarantees*)
   Now [UK-63](./untangled-kitty-reconciliation.md#uk-63-concurrent-attempts-and-who-holds-work-between-attempts), [UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results).
8. Is standing or ongoing work with no verifiable outcome (a rota, an
   on-call shift, keeping documentation tidy) inside the model, or is the
   model limited to work with an Objective that can be fulfilled? (*domain*,
   *practice*)
   Now [UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking).
9. May the responsible actor for a Work Package be a group? How is jointly
   held work, or deliberate two-person responsibility as a control, to be
   described against one responsible actor per allocation? (*domain*,
   *practice*, *guarantees*)
   Now [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work).
10. Is allocation part of what a Work Package is, or something it may
    acquire? How is work that is offered and taken, or noticed and done,
    described before anyone holds it? (*practice*, *domain*)
    Now [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work).
11. Who holds acceptance when one actor performs, accepts and incorporates,
    as in the commission's typo example? Does INV-09 apply to that case, is
    acceptance the requester's unless governance places it elsewhere, and
    does silence accept? (*governance*, *guarantees*, *practice*, *domain*)
    Now [UK-65](./untangled-kitty-reconciliation.md#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates).
12. For each guarantee the reference states, who owes it, to whom, under
    what condition is it discharged, and what happens when it cannot be met?
    In particular for continuity of required availability: is there a
    condition under which retirement is permitted, so that keeping for ever
    does not count as compliance? (*guarantees*)
    Now [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee), [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity).
13. Which guarantee, if any, differs between a Governed Operation and a
    Mission? (*guarantees*)
    Now [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission).
14. Does INV-03 mean precedence, sufficiency, gap detection, or which
    combination? Can establishing a transition and recording it come apart?
    Is this to be decided before the capability assessment and not after?
    (*guarantees*)
    Now [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities).
15. Do the governance failure paths (conflict between scopes, a binding
    constraint never conveyed, an unpermitted arrangement, an unanswered
    referral, a record that was too thin, delegation beyond authority)
    belong among the questions most consequential for the next step?
    (*governance*)
    Now [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation).
16. Is a derogation principle wanted now: that what was made binding is
    relaxed only by or under the authority of whoever made it binding, and
    that an actor facing two binding expectations it cannot both meet refers
    and does not resolve? (*governance*)
    Now [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation), [UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes).
17. What is the status of a result produced under an unpermitted
    arrangement, or in ignorance of a binding constraint, whoever is at
    fault? (*governance*)
    Now [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation), [UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit), [UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor).
18. Is an obligation to keep a record itself an applicable constraint, to be
    conveyed with the work before it starts? Where nothing is kept, is "no
    account is possible" an acceptable outcome, and who decides that?
    (*governance*, *practice*)
    Now [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation), [UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).
19. Does authority to decide pass with an allocation, an attempt or a role
    named in a recipe? May delegated authority be delegated further? Who
    evidences the grant? (*governance*)
    Now [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking).
20. What becomes of the account of coordination when the coordinating actor
    is interrupted or replaced? (*governance*)
    Now [UK-63](./untangled-kitty-reconciliation.md#uk-63-concurrent-attempts-and-who-holds-work-between-attempts).
21. What are the lifetimes of the arrangement, the Work Package and the
    attempt, beside the five of the research? When a Mission ends and its
    Undertaking continues, what becomes of its coordination records?
    (*domain*, *guarantees*)
    Now [UK-69](./untangled-kitty-reconciliation.md#uk-69-lifetimes-of-the-arrangement-the-work-package-and-the-attempt).
22. When an Undertaking moves into stricter governance, is earlier work
    re-verified, or is its thin record accepted as a deviation by someone
    entitled to accept it? What standing has completed work that later
    elaboration reclassifies? (*governance*, *practice*)
    Now [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements).
23. In a destination shared by several Undertakings, whose records are
    whose, and what may incorporation by one touch? Who may write a shared
    record while an incorporation runs? Is a named recovery a guarantee
    someone answers for? (*guarantees*)
    Now [UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee).
24. Which governance binds a later attempt after reassignment, and an
    Undertaking that spans a change of rule: that in force at allocation or
    that in force when the work is done? (*guarantees*, *governance*)
    Now [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation).
25. Are scopes above and beside the organisation (law, regulation,
    contract, a client, a venue, a funder) to be represented? Is repository
    a scope of governance in the domain, or a realisation term?
    (*governance*, *practice*, *domain*)
    Now [UK-61](./untangled-kitty-reconciliation.md#uk-61-scopes-outside-the-organisation-and-repository-as-a-scope).
26. Does a recipe that governance makes required mark which of its parts
    bind? Are recipes for a single piece of work Mission Types, profiles or
    Charter guidance? (*governance*, *practice*)
    Now [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe).
27. Where does a deadline sit? (*practice*)
    Now [UK-59](./untangled-kitty-reconciliation.md#uk-59-where-a-deadline-sits).
28. Homonyms to settle: Allocation (the glossary's sense and the allocation
    of work); arrangement (coordination arrangement and execution
    arrangement); Operation (Governed Operation, Wayfinder's named
    operations, the existing tool's "Op"); invariant and guarantee, each
    used for two kinds of statement; "resolved applicable guidance" where
    binding constraints are meant. (*domain*, *practice*, *guarantees*,
    *governance*)
    Now [UK-70](./untangled-kitty-reconciliation.md#uk-70-homonyms-and-the-compounds-of-mission).
29. The compounds of Mission that still carry the old meaning (Mission
    Proposal, Commissioning, child Mission, Mission outcome, Mission Type,
    Mission definition, Mission Engine, Progression): are they to be decided
    as a set? (*domain*, *practice*)
    Now [UK-70](./untangled-kitty-reconciliation.md#uk-70-homonyms-and-the-compounds-of-mission), [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning).
30. Is "Independent Lives guarantees" in section 17 to be read as the
    existing implementation's guarantees, the five-lifetime distinction, or
    continuity of required availability? Is section 14's "intended
    guarantee" a decision of the Architect to be recorded as one?
    (*guarantees*)
    Now [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee).
31. Is refusal, and work that was taken and then silently dropped, to have a
    question of its own? (*practice*, *governance*)
    Now [UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped).

Several of these sharpen questions that exist: 1 to 3 sharpen UK-53; 6 and 7
sharpen UK-31 and UK-32; 9 and 10 sharpen UK-29; 11 sharpens UK-55 and
UK-08; 12 sharpens UK-11 and UK-18; 14 sharpens UK-10; 16 sharpens UK-23;
17 sharpens UK-26 and UK-27; 18 sharpens UK-20; 23 sharpens UK-15 and
UK-18; 29 sharpens UK-04. Where the reconciliation page gave such a group an
entry of its own, the sharpened entry points to it. Item 15 is also acted
on directly: the list of questions
[most consequential for the next step](./untangled-kitty-reconciliation.md#most-consequential-for-the-next-step)
was revised after this review and now includes UK-60.

### Readiness for a capability assessment

Reported, not decided. Operation Hidden Treasure is not started and nothing
here assesses any existing capability.

| Lens | What the reviewer says must be stated first |
|---|---|
| *Guarantees* | Thirteen guarantees, each with who owes it, to whom, when it is discharged and what happens when it cannot be met: attempt exclusion; interruption; retry safety; partial results; identity; record authority; required availability; loss that nobody decided; record ownership between undertakings; writers during incorporation; recovery statements; failure direction; and the existing guarantees section 14 says to preserve, named with a source. |
| *Governance* | What a governance failure looks like. A reference that cannot say so cannot be used to assess whether an existing capability prevents one. The failure paths should be marked consequential, and four negative scenarios added as candidates: refusal, unanswered referral, delegation beyond authority, and a record that was too thin. |
| *Domain* | An edge for "Mission coordination", which an assessment told to find it does not now have. An identity criterion for Undertaking. A decision on the name Governed Operation, since "Op" will be matched to it by sound. |
| *Practice* | The identity of an Undertaking, which is tolerable given only by negation for a practitioner and not for the assessment. A locatable boundary between Mission and Governed Operation, in the one place where a matter of degree decides which obligations attach. |

The reconciliation page reports these beside the preparing agent's own
qualifications, under
[readiness for a capability assessment](./untangled-kitty-reconciliation.md#readiness-for-a-capability-assessment).

No reviewer says the assessment should not be commissioned. *Guarantees*
says that once a criterion is in the reference the next undertaking will
test the existing implementation against it, and gives that as the reason to
settle the standing of I05 and of continued availability first.

## Open questions

This page raises none of its own. The questions the reviews raise are listed
[above](#proposed-new-or-sharpened-questions-for-the-architect), each with
the entry that now carries it on the reconciliation page, where questions
for the Architect are kept once (UK-57 to UK-70 are the new ones).
[UK-51](./untangled-kitty-reconciliation.md#uk-51-a-challenge-from-outside) (a challenge from outside) remains open and is not answered by
this review, since no person took part.

## Traceability

- [Commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#17-critical-challenge-and-independent-review)
  of 11 December 2026, section 17 (the thirteen points, the instruction to
  preserve disagreement, and the limit of the Architect's approval);
  section 20 (scope and authority, for "New mandatory governance
  mechanisms"); sections 14 and 18 as the reviewers cite them.
- The four reviewers' reports. They are **not in this repository**. They
  were written to the working space of the session that coordinated the
  review. The record of them is the summaries on this page together with
  the full reports attached to the pull request that adds this page.
- The pages reviewed, as they stood at commit `7b2a4e4` for the two
  reviewers who state a commit:
  [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md),
  [contextual governance](../../architecture/domain/contextual-governance.md),
  [work packages and execution](../../architecture/domain/work-packages-and-execution.md),
  [decisions and operational history](../../architecture/domain/decisions-and-operational-history.md),
  [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) and the
  [reconciliation page](./untangled-kitty-reconciliation.md).
- The [Independent Lives dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md),
  for the issue numbers and research findings the *guarantees* reviewer
  argues from. They are evidence about one implementation at one time and
  are not intended architecture.
- This page was compiled by an editing session from the four reports. It
  adds no finding and resolves no disagreement.
