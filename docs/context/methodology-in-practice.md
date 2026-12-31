---
title: OCDD in practice
description: Six illustrative applications of OCDD from a typo correction to a regulated release, how Wayfinder's own undertakings were run, and a critical challenge of the methodology.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Context
kind: Explanation
tags: [untangled-kitty, ocdd, methodology, scenarios, critical-review, candidate]
audience:
  - profile: architect
    guidance_text: The critical challenge is for you; its questions are on the reconciliation page. Nothing here alters the definition or the principles.
  - profile: kitty-maintainer
    guidance_text: The six scenarios show how much coordination and record an undertaking plausibly needs. They prescribe no procedure for your component.
  - profile: software-engineer
    guidance_text: Scenario 4 shows where explicit behavioural guarantees and test-first work fit, and what manufacturing a test history would lose.
  - profile: innocent-bystander
    guidance_text: Start with scenario 1 and scenario 5. The same approach asks for very little in one and a great deal in the other.
related:
  - context/methodology
  - context/architect-direction-2026-12-11-ocdd
  - context/design-debrief-2026-12-11-ocdd
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/design-debrief-2026-12-11-untangled-kitty
  - context/architect-direction-2026-12-08-purpose-before-proxy
  - context/architect-direction-2026-12-11-untangled-kitty-reconciliation
  - handbook/failure-patterns
  - operations/ways-of-working
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
---

# OCDD in practice

Objective & Collaboration-Driven Development (OCDD) is meant to fit a
five-minute correction and a regulated release alike. This page shows what
that looks like in six cases, describes how Wayfinder's own undertakings have
been run, and then challenges the methodology.

The definition, the seven principles and the relation to other approaches are
on [the methodology page](./methodology.md). They are not restated here.

**Standing of this page.** OCDD is the approved principal methodology; its
definition is the current working definition
([methodology](./methodology.md)). This page is a draft and has not been
approved.

A *commission* is a written instruction from the Architect, kept unchanged as
a source record. Several were given on 11 December 2026; three matter here: the
[primary commission](./architect-direction-2026-12-11-untangled-kitty.md) on
the architecture, the
[supplementary commission](./architect-direction-2026-12-11-ocdd.md) on OCDD
and the
[reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
that continued the work.
Their words are the **Architect's direction (2026-12-11)**; the six scenario
titles and the nine considerations of the challenge come from the
supplementary one. A *debrief* is a design summary written by an adviser and
attached to a commission: the
[design debrief](./design-debrief-2026-12-11-untangled-kitty.md) and the
[methodology debrief](./design-debrief-2026-12-11-ocdd.md). Their words are
marked **Debrief (primary source named by the commission)** on the
methodology page; they are the sources to work from, not the Architect
speaking. Everything else here is **proposed here** unless a source is
quoted.

The Architect's direction gives the test the scenarios are read by
([supplementary commission](./architect-direction-2026-12-11-ocdd.md#9-representative-application-scenarios),
section 9):

> The relevant question is not whether a particular practice was followed, but whether its application contributes to the intended outcome and preserves the applicable guarantees.

## Six scenarios

> [!NOTE]
> **Illustrations, not procedures.** The six cases show differing
> coordination needs. They are not prescribed procedures, not a lifecycle,
> not acceptance scenarios, and are not added to the
> [register](../architecture/acceptance-scenarios.md). The rows of each table
> are the same so that the cases can be compared. They are not mandatory
> fields, documents or records. The governance named in each case is what
> would *plausibly* apply. No existing Charter content, release process or
> repository is described or assessed.

Words used in the tables. An *Undertaking* is the pursuit of an objective
within an established scope. A *Work Package* is a coherent unit of intended work, distinct from
any attempt to carry it out. *Charter* is the part of the ecosystem that
determines which guidance and governance apply. A *Mission Type* is reusable
coordination knowledge, such as a recipe; no Undertaking needs one. All are in the [glossary](./glossary.md). In the
"Source" lines, "commission" alone means the primary commission. Two rows
need a word more:

- **Governance** holds what plausibly applies, kept apart as *advice* (a
  recommendation), *obligation* (a binding expectation) and *enforcement*
  (something that imposes a consequence). The methodology debrief, section
  01, asks for the three to be distinguished.
- **Arrangement** names one of the illustrative arrangements A to D of the
  [primary commission](./architect-direction-2026-12-11-untangled-kitty.md#6-alternative-coordination-arrangements),
  section 6, described on
  [undertakings and coordination](../architecture/domain/undertakings-and-coordination.md#coordination-arrangements).
  They are "illustrative combinations of independently varying concerns",
  not four modes, and this page uses the commission's names for them. Mission
  and Governed Operation are useful names for recognisable arrangements, not
  a classification each must fit (reconciliation commission, section 2).

### 1. Direct editorial correction

Source: [primary commission](./architect-direction-2026-12-11-untangled-kitty.md#11-proportionate-coordination-and-traceability)
section 11 and the [design debrief](./design-debrief-2026-12-11-untangled-kitty.md)
section 7.

| | |
|---|---|
| Objective | Five or six typographical errors in a corpus of Markdown files are corrected, and nothing else changes. |
| Undertaking | The operator's request and the actor's taking it on. It needs no name and no record of its own. |
| Governance | *Advice:* the house style. *Obligation:* change only what was asked; keep the meaning; changes reach the main line the way the repository requires. *Enforcement:* whatever the repository already enforces, for example a protected branch or a build check. Nothing is added for this work. |
| Arrangement | **A, direct invocation.** One request, one actor, one bounded package. "No heavyweight specification, planning or Mission scaffolding is inherently necessary." More coordination would cost more than the errors do. |
| Work Packages and actors | One Work Package, one editor with a suitable profile. The debrief: "a prompt containing file, intent, profile, expected result and applicable constraints may suffice." |
| Decisions and authority | The editor decides spelling and punctuation. Whether an odd word is an error or a term of art is the author's or the operator's to say. |
| What is recorded | What ordinary execution leaves: who asked, who did it, the change itself, the report. "Do not manufacture half a phone book of administrative evidence." |
| What could go wrong | A "typo" is a deliberate spelling or a component-owned term. A correction changes meaning. The errors turn out to be one symptom of a terminology problem across the corpus, which is a different objective and is referred, not quietly taken on. The attempt is interrupted half-way: the package is still the same package when someone resumes it. |

### 2. Collaborative writing

Source: commission sections 6B, 12 and 13; design debrief sections 5 (Figure 4),
8 and 9.

| | |
|---|---|
| Objective | A piece of writing that argues a stated position, is supported by evidence and is fit to publish. |
| Undertaking | The committed writing effort. Its identity does not change when the operator adds a reviewer or a second round. |
| Governance | *Advice:* a structured-writing approach, if one exists, may be recommended. *Obligation:* evidence standards for the claims made; attribution; who may approve publication. *Enforcement:* possibly none beyond review by the person who approves. |
| Arrangement | **B, human-led coordination.** The operator invokes researchers, asks for synthesis, commissions an editorial pass and obtains a consistency review "without first defining a reusable Mission Type". The operator holds the relationships between the pieces because the route is not known in advance and the operator has the purpose in mind. |
| Work Packages and actors | Research to corroborate, research for counterpoints, research for alternatives; synthesis and drafting; editorial pass; layout; consistency review. Figure 4 notes that "actual package count and iteration are contextual". A package may be held by one actor or jointly; who holds it, who takes part and who answers for it are separate questions. |
| Decisions and authority | A researcher has authority to establish a research conclusion. The operator, or whoever commissioned the piece, has authority over the objective. "A finding does not automatically authorise a change of objective. A referral is not approval." |
| What is recorded | The findings with their sources; the draft; review findings; any decision to change the thesis, with who made it and on what evidence. |
| What could go wrong | A researcher finds the original hypothesis unsupported. That finding is kept, and the change of direction goes to whoever may decide it. Two researchers reach contradictory conclusions and both are valid. Synthesis starts from findings that later become unavailable or are revised: it depended on the findings, not on the research package being finished. Review asks for a rewrite and the undertaking ends without a publishable piece. |

### 3. Autonomous architectural investigation

Source: commission sections 6C and 10; design debrief sections 3, 4 and 7
(Figure 8); methodology debrief section 02, "Example: architectural research".

| | |
|---|---|
| Objective | Establish whether a stated architectural hypothesis is supported, contradicted or undecidable on the available evidence. The objective is the answer, not a confirmation. |
| Undertaking | The commissioned investigation. No recipe is chosen beforehand. |
| Governance | *Advice:* methods of challenge such as independent investigations for and against. *Obligation:* evidence discipline; the limits of the delegation; read-only access where that was set; no decision on the commissioner's behalf. *Enforcement:* access limits, where the environment provides them. "Autonomous does not mean ungoverned." |
| Arrangement | **C, autonomous coordination.** A coordinating agent receives "an objective, applicable governance and delegated authority" and decides which specialists to invoke and how to decompose the work. "The complete execution graph need not be known before execution commences." This is proportionate when the route cannot be known until the first findings are in. |
| Work Packages and actors | Decided as knowledge emerges: for example evidence gathering, a counter-reading, a synthesis, a separate review. The coordinator keeps "the objective, relevant context, allocation decisions, dependencies, progression and synthesis"; specialist sessions do bounded work. |
| Decisions and authority | The coordinator decides decomposition, method and sequence. It does not decide what follows from the answer. "The technical ability to spawn a specialist does not establish authority to delegate arbitrary work or commission additional objectives." |
| What is recorded | The commission; each specialist's brief and report; what was read and what was run; disagreements between reports; the review and what was done about it; what could not be checked. |
| What could go wrong | A specialist's report is incomplete or misleading and the coordinator builds on it. Context is lost at handover. The synthesis states a finding more strongly than its source does. The coordinator widens the question because it can. The hypothesis is unsupported, which is a result. The investigation cannot decide, which is also a result and is reported as such. |

### 4. Software development with behavioural guarantees

Source: [supplementary commission](./architect-direction-2026-12-11-ocdd.md#4-relationship-to-other-development-approaches)
section 4; methodology debrief section 02; the engineering directive
[Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md#engineering-practices).

| | |
|---|---|
| Objective | A change in behaviour that users rely on, with stated guarantees that hold at a collaboration boundary, for example what a caller may expect when an operation is refused. |
| Undertaking | The committed change, through however many attempts and review rounds it takes. |
| Governance | *Advice:* test-first development "where it provides useful feedback, design discovery or defect reproduction". *Obligation:* the stated guarantees are verified; the actual sequence of work is reported honestly; existing integrity protections and mandatory checks stay in force. *Enforcement:* the checks the repository already requires before a change lands. A recommendation is not turned into an obligation by being written down. |
| Arrangement | **B, C or D**, by need. A specification is warranted here because the guarantees are a contract with others and ambiguity is costly. Behavioural examples state the guarantees. The decomposition may still be left to the implementer. |
| Work Packages and actors | A package that states the guarantees as examples and acceptance criteria; implementation packages; a review. Concerns guide attention; acceptance criteria state verifiable conditions. "Not every concern should be converted into a deterministic acceptance criterion." |
| Decisions and authority | The implementer decides design within the guarantees. Changing a guarantee is not an implementation decision; it belongs to whoever owns the contract. |
| What is recorded | The guarantees and their examples; tests that would fail if a guarantee were broken; the change; the honest account of how it was developed. |
| What could go wrong | Tests are written afterwards and the history arranged to look test-first. The debrief names this: preserve "the purpose of the practice rather than manufacturing red/green history". The purpose of test-first work is feedback and design discovery; an arranged history has the trace and neither benefit. Tests assert incidental structure and break under a behaviour-preserving change. A guarantee proves unachievable and is silently weakened instead of referred. Coverage rises while the meaningful negative cases are missing. |

### 5. Regulated release

Source: methodology debrief section 01, "Proportionate formalisation"; design
debrief section 3; commission section 5. The example is invented and
describes no release process of this ecosystem.
[Section 11](./architect-direction-2026-12-11-ocdd.md#11-scope-and-coordination-with-the-primary-commission)
of the supplementary commission says it does not authorise "Changes to
existing release or recovery guarantees".

| | |
|---|---|
| Objective | A specific version is released to its users, having met the assessments that the applicable regulation and the organisation require. |
| Undertaking | The release effort for that version. It may end without a release. |
| Governance | *Advice:* little. *Obligation:* the prescribed assessments, in the prescribed form, by people or parties with the required standing; separation between the one who produces and the one who assesses, where required; a named authoriser. *Enforcement:* the release cannot proceed without the recorded authorisation, by whatever mechanism the organisation has. Here governance may *require* a particular recipe. |
| Arrangement | **D, recipe-driven coordination**, with little discretion over which assessments happen and real discretion over how each assessor reaches a judgement. The structure is proportionate because the cost of a wrong release falls on others and because an outside party must be able to see what was done. |
| Work Packages and actors | One package per prescribed assessment, each allocated to an actor entitled to make it; a package assembling the evidence; the authorisation itself, which is a decision and not a task to complete. |
| Decisions and authority | Charter may say what kind of authority a release needs. The organisation says who holds it. "Technical permission is not legitimate authority": being able to press the button is not being entitled to. An assessor decides the assessment; the authoriser decides the release; neither decides for the other. |
| What is recorded | The durable record the regulation asks for: each assessment, its assessor, its evidence, its result; the authorisation, its author, its scope and its date. This is the one case of the six in which a specific record is itself an obligation. |
| What could go wrong | An assessment fails, and the release does not happen; the undertaking has ended without fulfilment and the record is still correct. An assessment is recorded as done without having been done in substance: the practice was "followed" and the guarantee was not preserved. The authoriser is unavailable and someone with the technical means proceeds. The evidence assessed is not the version released. The recipe is followed where it no longer fits and nobody is entitled to adapt it. |

### 6. Repeated collaboration formalised into a recipe

Source: [commission](./architect-direction-2026-12-11-untangled-kitty.md#7-mission-types-as-reusable-coordination-knowledge)
section 7; design debrief section 5 (Figure 5).

| | |
|---|---|
| Objective | Two, in order. First, each writing undertaking's own objective (scenario 2, several times). Later, a separate one: a reusable approach to structured writing that others can select and adapt. |
| Undertaking | The earlier writing undertakings stay what they were. Codifying the approach is a new undertaking, small or large. |
| Governance | *Advice:* once codified, the recipe is at first a recommendation. *Obligation:* only if someone with authority over ways of working makes it one, for a stated context. *Enforcement:* none follows from the recipe existing. |
| Arrangement | The earlier undertakings were **B**. The codification is typically **A** or **B**: someone who was there writes down the collaboration logic. Later writing undertakings may be **D**, informed by the recipe. No "mandatory recipe-authoring lifecycle or organisational learning service" is implied. |
| Work Packages and actors | Reflection on what worked, where and why; drafting the recipe; a check by someone who was not part of the original runs. |
| Decisions and authority | The operator may decide to reuse an approach in their own work. Making it available to others, recommending it or requiring it are separate decisions, and belong to whoever governs ways of working in that context. |
| What is recorded | The recipe: "useful collaboration logic, conditions, rationale and discretion", not "one historical execution trace". With it, the conditions under which it was found useful and where it was not tried. |
| What could go wrong | The recipe copies the sequence of one run and loses the reasons. It is applied to a piece of writing it does not fit. It becomes required by habit: "Repetition alone does not establish effectiveness or normative authority." The earlier runs succeeded for reasons that had nothing to do with the arrangement. Reflection finds the arrangement was not what helped, and the right outcome is no recipe. |

### Comparison

| Scenario | Arrangement | Recipe? | What is kept, in this illustration | Who decides |
|---|---|---|---|---|
| 1. Editorial correction | A, direct invocation | No | What ordinary execution leaves | The editor, on spelling; the author or operator on anything that touches meaning |
| 2. Collaborative writing | B, human-led | No; one may be recommended | Findings with sources; consequential decisions and who made them | Researchers, on their conclusions; the operator or commissioner on the objective |
| 3. Autonomous investigation | C, autonomous | No | Commission, briefs, reports, review, limits | The coordinator, on method and decomposition; the commissioner on what follows |
| 4. Software with guarantees | B, C or D by need | Optional | Guarantees, verification of them, honest development account | The implementer, on design; the contract's owner on the guarantees |
| 5. Regulated release | D, recipe-driven | Required by governance | Prescribed: assessments and authorisation | Assessors, on assessments; the legitimate authoriser on release |
| 6. Practice codified | A or B, then D for later work | It is the result | The recipe with its conditions and rationale | The operator, on own reuse; whoever governs ways of working on recommending or requiring it |

The table is a summary of six illustrations. It is not a rule for choosing an
arrangement, and the arrangements are not necessarily mutually exclusive: an undertaking
"may acquire additional coordination as its needs become apparent" (commission
section 6).

## Applying OCDD to Wayfinder itself

The supplementary commission says "The development of Wayfinder is itself an
application of OCDD" (section 3B) and asks that OCDD be applied to this
undertaking (section 11); the reconciliation commission repeats it: "Apply
OCDD to this reconciliation itself" (section 3). How that bears on revising
Wayfinder's own pages is on
[methodology](./methodology.md#applying-ocdd-to-the-way-we-evolve-ocdd). This section describes how Wayfinder's undertakings
have in fact been run, in OCDD's terms.

> [!IMPORTANT]
> **A living case study, not validation.** The commission forbids claiming
> that Wayfinder's application "constitutes empirical validation of the
> methodology's general effectiveness". Nothing below shows that OCDD works
> better than anything else, or that it works in general. The earlier
> undertakings were not run *as* OCDD: the name was approved on 11 December
> 2026, and the records before that date do not use it. Reading them in OCDD
> terms is a retrospective description, **proposed here**, and this account
> is written by a participant in the undertaking it describes.

### The earlier undertakings

The table is a selection, not every undertaking in the record.

| Undertaking | Record | How it was run |
|---|---|---|
| Operation Cartography, 7 December | [changelog](../changelog/2026-12-07-domain-architecture.md) | A commission and design handover from the Architect; a first draft; a clarification from the Architect after the draft was reported; four further pages. |
| Operation Independent Lives, from 7 December | [dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md) | A commission; a [common brief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/researcher-common-brief.md) to every researcher; work-package reports written separately; a synthesis; an [adversarial review](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/adversarial-review.md); a [corrections register](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/corrections.md). |
| Operation Crime Scene, 8 December | [changelog](../changelog/2026-12-08-operation-crime-scene.md) | Two research streams, each with a review; a synthesis revised after review; a corrections register. |
| Purpose before proxy, 8 December | [changelog](../changelog/2026-12-08-purpose-before-proxy.md) | A directive recorded and adopted in guidance. "Reviewed by the landing agent alone, not by an independent squad: the change is small and its checks pass." |

In OCDD's terms:

| Principle | What the record shows |
|---|---|
| Objective-driven | Each undertaking began with a commission from the Architect that states what is wanted and what is not. The commissions are kept as source records, in the giver's words. |
| Contract-first | The commissions set boundaries as well as aims: read-only research, no ratification, no implementation. The researchers' common brief set the evidential standard and the expected result, and left the route to each researcher. |
| Contextually governed | [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) reserves approval to the Architect. The ratified [ways of working](../operations/ways-of-working.md) apply to people and agents alike. They present challenge methods as "available practices, not required steps". |
| Actor-centric | The Architect directs and decides. A coordinating session decomposes and synthesises. Specialist sessions write or review. The ways of working name the delegated decision: "A commissioned agent choosing suitable research methods." |
| Proportionately coordinated | A research dossier had several researchers and a separate reviewer. A four-link change had one agent and said so. |
| Evidence-informed | Statements are labelled as observation, interpretation or hypothesis. Reports are "kept as written" and corrected by note. Disagreements between reports "are evidence and are kept". |
| Evolutionary | Definitions were refined by adding the new wording beside the old, dated. That kept history visible but left earlier wordings standing on current pages; see [this undertaking](#this-undertaking-operation-untangled-kitty). |

### Where it did not go smoothly

These are from the record. They are the more useful half of the case study.

- **The synthesis overstated its sources.** The review of the Independent
  Lives synthesis found that "Three statements it relies on are wrong or
  unconfirmed at the baseline", and that a statement its source had labelled
  an interpretation had been upgraded to an observation. The synthesis was
  revised; the reports beneath it were corrected by note with the original
  words left standing. Without the review, the errors would have reached the
  Architect as findings.
- **A recommendation built on a hypothesis it said not to formalise.** The
  same review (finding M6) found the synthesis ranking first a proposal that
  rested on what it elsewhere called a hypothesis.
- **"Independent" review was less independent than first written.** The
  Charter Cartography changelog records that its reviewer "was an agent
  commissioned by the same session, with the same model and the same
  archive", and calls it "a separate reading, not an independent one in any
  stronger sense"
  ([changelog](../changelog/2026-12-08-charter-cartography.md)). A later
  entry records that "The Crime Scene reviews are no longer called
  independent"
  ([changelog](../changelog/2026-12-09-organisational-domain.md)). The
  correction is partial: it was made in later changelog entries, and the
  Independent Lives dossier still uses the word (register row UKR-62 on the
  [reconciliation page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#methodology-and-wayfinders-own-practice)).
  The directive says: "Do not describe delegated review as independent
  without explaining its actual independence."
  *Candidate* reading, since the Architect's
  [definition of 13 December 2026](./architect-definition-2026-12-13-proportionate-review-and-corroboration.md):
  sharing a session, model or archive did not by itself make those reviews
  less independent; what mattered was describing what each review
  actually did ("Report meaningful limitations, not ritual disclaimers").
- **Some things could not be checked.** A separate investigation's findings
  reached Independent Lives only as a paraphrase relayed by their writer,
  which "A reader cannot check". The directive's text "could not be compared
  with the original, which is not in the repository" when it was first
  recorded.
- **Results wait for one decision maker.** The Independent Lives dossier
  "awaits review by the Architect"; the Crime Scene dossier "has not been
  reviewed by the Architect".

### This undertaking: Operation Untangled Kitty

| OCDD term | In this undertaking |
|---|---|
| Objective | Set by the Architect's [commission](./architect-direction-2026-12-11-untangled-kitty.md#1-objective): "a coherent, discoverable and critically reviewed architectural reference". The [supplement](./architect-direction-2026-12-11-ocdd.md) adds the methodology documentation. |
| Contract | The commissions' boundaries: documentation and design, "not an implementation commission"; no new mandatory mechanisms; Operation Hidden Treasure not started; historical records not rewritten. |
| Governance | ADR-0001 and the ways of working. Every page of the undertaking is a draft, and no approval is recorded by an agent on its own initiative. |
| Coordination | A coordinating session; several writers working in parallel from one common brief, each responsible for named pages; one owner for the reconciliation edits to existing pages. No recipe was selected; the arrangement resembles the one used for the earlier undertakings. |
| Evidence | The commissions, the two debriefs and the recovered [acceptance material](./untangled-kitty-acceptance-material-2026-12-11.md) are kept as source records. Statements carry marks that keep approved direction, the Architect's direction, the debriefs' words, the Architect's unverified reports, candidates and proposals apart. |
| Decisions | Consequential questions are collected for the Architect on the [reconciliation page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md). They are referred, not taken. |
| Continuation | After the first pass was reported, the Architect gave a [reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md) and a [companion on Historical Calcification](./architect-direction-2026-12-11-historical-calcification.md). They set the established direction, restated OCDD as the approved principal methodology, and asked for it to be applied to the reconciliation itself. A second session took the pull request over on the Architect's instruction and revised the current pages. The Architect then supplied the acceptance material and the Switchyard synthesis that the first pass had lacked, and the current pages were refined from them. |

What did not go smoothly:

- **The contract arrived incomplete, twice, and then whole.** The primary
  commission first reached the session "cut off in the first sentence of
  section 14", and a second pasting was cut off at the same place. The work
  proceeded on sections 1 to 13, the debrief and the supplement's section
  11. The Architect then supplied the full text as a file. Its later
  sections did hold deliverables, review requirements and boundaries
  (sections 16, 17 and 20), and they were taken up afterwards: existing
  pages were corrected and three were added. Whether the work should have
  waited is a fair question (see the
  [challenge](#4-can-explicit-contracts-support-independent-actors)).
- **Material the commission names was not in the repository** when the
  first pass ran, and the gap was closed by asking. The first pass worked
  from the debrief's summaries, said so on each page that rested on them,
  invented no criteria, and put the gap to the Architect as a question
  ([UK-12](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-12-material-not-received)).
  The Architect then supplied both sources. The Switchyard synthesis is held
  as research evidence
  ([Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)).
  The full desiderata, invariants, journeys and acceptance criteria are held
  as a [source record](./untangled-kitty-acceptance-material-2026-12-11.md),
  with the standing "agreed design direction and candidate criteria, not
  blanket ratification of implementation consequences". Comparing them with
  the summaries confirmed the numbering the first pass had inferred and
  found
  [differences](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#how-the-debriefs-summaries-differ-from-the-full-material)
  that a summary could not show, such as the sentence that several facts
  may "legitimately become established through one action". The lesson is
  an evidence one: a page that rests on a summary should say so, so that the
  full source can replace the summary when it arrives.
- **Parallel writing has a cost.** Each writer read the same two commissions
  and two debriefs. Pages link to sibling pages that did not yet exist while
  they were written. Consistency between pages depends on a later
  reconciliation pass.
- **The first pass kept expired wording authoritative.** It added dated
  notes ("Since 11 December 2026", "*Added 2026-12-11*") above text it left
  unchanged, so several current pages gave two answers to one question: a
  diagram labelled with Missions under a note saying the committed pursuit
  is an Undertaking; a handbook table defining Mission as "a particular
  undertaking" under a note refining it; a vision page that said it was "not
  revised to follow". It also kept open questions that only the older
  wording raised, such as whether arrangements B to D "are Missions". The
  Architect's companion names the pattern
  ([Historical Calcification](../handbook/failure-patterns.md#historical-calcification)),
  and the second pass rewrote the current pages, keeping the earlier
  wordings in source and reconciliation records. The habit was older than
  this undertaking: earlier work had refined definitions the same way.
- **Not every old wording should go.** The second pass kept some on purpose:
  the source records, which are not edited to track later decisions; the
  candidate invariants, whose disagreement with the new direction is stated
  on the current pages and left for the Architect; and the reviewers'
  challenges, which do not lapse because a later direction exists.
- **Review was separate, not independent, and no person took part.** Two
  reviewer sessions checked the pages against the sources, one the
  architecture pages and one the methodology pages. They wrote none of the
  pages. They were started by the same coordinating session and read the
  same sources, so they are not independent in a stronger sense. No person
  reviewed the pages before the pull request. The review of this page and
  the methodology page found, among other things, three sentences of the
  debrief attributed to initiatives where the debrief speaks of advisers,
  and the debriefs recorded as the Architect's where an adviser wrote them.
  The changelog entry says
  [how the work was made and what review found](../changelog/2026-12-11-untangled-kitty-and-ocdd.md#how-it-was-made-and-what-review-found).

## Critical challenge

The supplementary commission asks for "proportionate critical review" under
nine considerations and says "Preserve substantive counterexamples,
limitations and disagreements"
([section 10](./architect-direction-2026-12-11-ocdd.md#10-critical-challenge)).
It also sets the limit of this section:

> The Architect has approved the name and principal methodological direction. Consequential changes to that direction should be referred rather than silently introduced.

So this section challenges and refers. It changes neither the definition nor
the principles. Every assessment is **proposed here**, by a participant. A
reviewer session started by the same coordinating session has read it; nobody
outside the undertaking has. No external literature was surveyed; the
methodology debrief calls its own comparisons "working descriptions of
emphasis, not exhaustive definitions or externally researched claims".

Each consideration ends with the question it raises for the Architect. The
questions themselves are stated once, on the
[reconciliation page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#questions-for-the-architect).

### 1. Does OCDD make meaningful distinctions from existing approaches?

**What holds.** OCDD does not claim to replace the approaches it names; it
claims to organise their use. The sources stress two things that their own
working descriptions of the five approaches do not mention: human, agent and
deterministic participants are treated in one vocabulary of role, profile,
authority and permission, and the committed pursuit of an objective is
separated from the arrangement that coordinates it. Whether those approaches
address either elsewhere was not researched.

**What is weak.** Each principle taken alone is a familiar idea. The debrief's
last comparison row says OCDD "Can employ all the above practices". An
approach that can employ everything excludes little, and an approach that
excludes little is hard to distinguish and hard to get wrong. The sources say
what OCDD is *not* in terms of form (no checklist, no gate, no lifecycle) more
clearly than they say what conduct would be contrary to it.

**Counterexample.** A team that writes a full specification for every change,
including typo corrections, can say that in its context ambiguity always
warrants it. Nothing in the definition says it is mistaken.

**For the Architect:** [UK-45](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-45-what-ocdd-excludes). Candidates
for what is contrary to OCDD, all drawn from the sources: work with no stated
objective; equal ceremony regardless of need; technical permission treated as
authority; a practice followed for its trace and not its benefit; a finding
treated as a change of objective.

### 2. Are the principles intelligible enough to guide practical decisions?

**What holds.** The debrief's "practical meaning" column and the six scenarios
give the principles concrete edges. Several source sentences settle real
cases: "A referral is not approval", "Technical permission is not legitimate
authority".

**What is weak.** The principles are adjectives, and the decisive one,
"proportionately", names no measure. The sources give factors: "ambiguity,
risk or coordination complexity" for specification; "coordination overhead,
feedback latency, execution duration, interference and integration cost" for
package size; the ways of working add "uncertainty, consequences, complexity
and the cost of being wrong" for scrutiny. They do not say how the factors
are weighed or who weighs them. Two competent actors can reach opposite
conclusions and each call theirs proportionate.

**Counterexample.** The typo correction that turns out to be a terminology
change. Before the work, direct invocation was proportionate. Afterwards it
was not. The principle is clearer in hindsight than in advance.

**For the Architect:** [UK-35](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-35-who-judges-proportion). A
reading, proposed here: it is a decision like any other, and belongs to
whoever holds authority over the undertaking unless governance says
otherwise. The sources do not say this.

### 3. Is the balance between actor discretion and governance coherent?

**What holds.** In statement, yes. Discretion is over "the manner of
fulfilment"; governance sets what binds. "Discretion is not absence of
governance." The split of Charter (what is expected, what kind of authority is
needed), organisation (who holds it) and coordination (allocating work) gives
each side a home.

**What is weak.** Three things.

- *The line between manner and outcome is not always sharp.* Test-first
  development is manner when it is advice and part of the outcome when a
  guarantee depends on it. A decomposition chosen by a coordinator shapes what
  is delivered.
- *Discretion depends on knowing what binds.* An actor can only use discretion
  safely if it can tell advice from obligation. That distinction is direction
  for the Charter domain and is not yet something an actor can look up.
- *In Wayfinder the balance is tilted.* The two commissions for this
  undertaking contain "Do not" twenty-seven times: twenty-two in the primary
  commission (fourteen of them in sections 1 to 13, which is what had been
  received when this was first counted) and five in the supplement. They are legitimate
  boundaries.
  They also leave agents little discretion beyond method and wording, and
  reserve every consequential decision to one person.

**Counterexample.** An agent told to "exercise contextual judgement" and given
a long list of constraints will, reasonably, spend its judgement on satisfying the
constraints.

**For the Architect:** [UK-47](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-47-terms-meant-in-a-strong-sense).
Wayfinder's own allocation gives agents almost no delegated decision
authority. It may be the right local allocation; the ways of working say it
"is not an ecosystem-wide rule". But Wayfinder then demonstrates referral far
more than delegation.

### 4. Can explicit contracts support independent actors?

**What holds.** Where a commission stated objective, evidential standard,
resources, authority and expected result, independent researchers produced
reports that could be compared and reviewed. The contract made disagreement
between them usable.

**What is weak.** Contracts are incomplete, and the sources say little about
what happens then.

- The primary commission of this undertaking arrived truncated, twice,
  before the full text was supplied. In the meantime the actors proceeded
  on judgement, and part of the work had to be revisited when sections 14
  to 21 arrived. A contract-first approach has no stated answer to
  "the contract is visibly incomplete": pause, proceed within the known part,
  or refer.
- The debrief includes "failure semantics" in contract-first. The commissions
  in Wayfinder state boundaries carefully and rarely say what an actor should
  do when the work cannot be done as asked.
- A contract is explicit to those who can read it. The contracts between
  Wayfinder and the other initiatives are not in this repository.
- The commission lists "Incomplete or misleading specialist reports" among the
  costs of the dispatcher arrangement, in which one coordinating actor hands
  bounded work to specialist sessions. A contract states what is expected; it
  does not show that what came back meets it. The Independent Lives synthesis
  is the example.
- An agent given a commission cannot negotiate it and rarely declines it. In
  that case "contract" may overstate what is a one-sided instruction.

**For the Architect:** [UK-46](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-46-an-incomplete-or-contradictory-contract).
Any minimum content for a contract would have to avoid becoming the mandatory
fields the commission rules out.

### 5. When does additional specification or coordination become necessary?

**What holds.** The sources name the triggers: ambiguity, risk and
coordination complexity; a requirement of governance; needs that "become
apparent" during the work. They also say adding coordination should not
require "restarting the undertaking, duplicating records or changing the
identity of already established work".

**What is weak.** The triggers describe conditions and do not help an actor
notice them in time. Under-coordination is usually discovered through a
failure. The sources also speak only of adding coordination. They do not
discuss removing it when an undertaking turns out simpler than expected, and
structure once added tends to stay.

Signals that more is needed, **proposed here** as prompts for judgement and
not as a checklist: a second actor needs something the first has not
finished; a result would be costly or impossible to undo; someone outside the
undertaking must be able to rely on what was done; the actors disagree about
what the objective means; the same question has been asked twice.

**For the Architect:** who may add or remove coordination during an
undertaking is part of [UK-35](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-35-who-judges-proportion).

### 6. Is OCDD at risk of becoming an overly broad umbrella term?

**Yes, and the risk is real.** The definition covers "purposeful development";
the commission extends the principles to "other purposeful undertakings". The
six scenarios run from a spelling correction to a regulated release. A term
that covers all of these can be attached to any outcome: a success shows the
approach working, and a failure shows it was not applied proportionately.

**What limits it.** The commission forbids the claims that usually accompany
an umbrella term: novelty, exclusive ownership, empirical superiority. OCDD is
presented as an organising philosophy for one ecosystem, with software as its
"principal proving ground".

**Counterexample.** Scenario 1 has one requester and one actor. What is
collaboration-driven about it is thin; what makes it an instance of OCDD is
mostly that nothing heavier was imposed.

**For the Architect:** [UK-45](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-45-what-ocdd-excludes), as under
consideration 1. Stating what is contrary to OCDD is the plainest protection
against the term meaning everything.

### 7. Do Wayfinder's actual ways of working contradict any stated principle?

No flat contradiction was found. Several tensions were.

| Principle or term | Tension in Wayfinder's practice |
|---|---|
| Heterogeneous actors | The actors in the record are one Architect, an adviser, and agent sessions of one kind. Reviewers have been agents commissioned by the same session, a fact the record first described as independence and later corrected in changelog entries; the Independent Lives dossier still uses the word (UKR-62). |
| Delegated decision authority | Agents hold authority over method and little else. See consideration 3. |
| Shared objectives | Objectives are set by the Architect and received by the others. "Shared" in the sense of commonly understood, yes; in the sense of jointly formed, the record does not show it. |
| Proportionately coordinated | No cost of coordination is recorded for any undertaking, so proportion has been judged and not checked. This undertaking's own apparatus, a common brief of rules, several kinds of mark and a page set written in parallel, is substantial for two commissions and two debriefs. It may be warranted. Nobody has assessed it. |
| Evidence-informed, "assess outcomes" | Corrections are kept carefully. Assessment of whether an undertaking fulfilled its objective is not recorded: the research dossiers await the Architect's review. |
| Evolutionary, "Learn from practice" | The same arrangement, a commission, parallel specialists, a separate review and corrections by note, has now been used repeatedly: for Independent Lives, for Crime Scene and for this undertaking, at least. No record reflects on whether it is effective or under what conditions. It is repeated practice of exactly the kind the debrief says does not establish effectiveness. |
| Living demonstration | Much of the collaboration the commission lists in section 3B, the design discussions and the other initiatives, happens outside this repository. Wayfinder records the commissions that result. The demonstration is partial. |

**For the Architect:** [UK-48](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-48-the-arrangement-wayfinder-keeps-reusing)
on the recurring arrangement, and
[UK-47](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-47-terms-meant-in-a-strong-sense) on whether
"heterogeneous" and "shared" are meant in the strong sense.

### 8. Can collaboration overhead outweigh its benefits?

**Yes.** The commission says so itself: "Handover loss", "Repeated contextual
grounding", "Additional latency and computational expenditure", "Coordination
complexity", "Incomplete or misleading specialist reports". The benefit of the
dispatcher arrangement is the Architect's report, which the commission records
"as experiential evidence rather than a universal empirical finding".

**What is weak.** OCDD has no way to tell, for a given undertaking, whether
the overhead was worth it. The costs are not recorded and the alternative is
never run. There is also a cost the sources do not list: the methodology's own
vocabulary. Marks, scenario forms and distinctions kept apart are themselves
administrative work, and can be produced to show that the methodology was
applied.

**Counterexample.** A single capable actor with the whole context might have
written a more consistent page set than parallel writers reconciled
afterwards. Wayfinder cannot say, because it did not try.

**For the Architect:** [UK-49](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-49-a-record-of-what-coordination-cost).
Any such record would be new record-keeping and must be weighed against "Do
not manufacture administrative work solely to demonstrate that administrative
requirements were satisfied."

### 9. Does the approach accommodate unsuccessful outcomes and uncertainty?

**What holds.** This is the best-supported consideration at the level of
meaning. The sources separate termination from fulfilment, an unsuccessful
attempt from an abandoned package, and a finding from a decision. The research
example ends: "If the hypothesis is unsupported, preserve that finding". The
convergence of Legacy and the successor design is kept as a hypothesis that
may fail.

**What is weak.** The living demonstration has no example. No undertaking in
Wayfinder's record ended without fulfilment, no commission was declined and no
approach was reflected on and dropped. Every recorded difficulty is an error
found and corrected inside an undertaking that then delivered. That may be
luck, the short span of the record, or a habit of always delivering something.

The uncertainty about OCDD itself is also unaddressed. The sources say what
may not be claimed for it. They do not say what observation would lead the
Architect to revise or withdraw it.

**For the Architect:** [UK-44](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-44-settling-or-revising-the-working-definition).
The [methodology page](./methodology.md#limitations-and-unresolved-questions)
proposes kinds of observation for and against, as a starting list.

### Further challenges

All four are **proposed here**.

- **Self-assessment.** OCDD is being documented, illustrated and challenged by
  actors working under it, commissioned by the authority that approved it.
  This page is an example. A challenge from someone with no stake in the
  undertaking has not been made
  ([UK-51](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-51-a-challenge-from-outside)).
- **The name.** "Development" sits in the name of an approach said to apply to
  "other purposeful undertakings", and two of the six scenarios, editing and
  release, are not development in the usual sense. The name is approved; this
  is noted, not reopened.
- **Dual purpose.** A repository that is also a demonstration has a reason to
  record what demonstrates well. The discipline of keeping corrections visible
  works against that, and so far the record includes its own errors. The risk
  remains, and section 3B's list of collaboration to capture could itself
  become record production for show.
- **Purpose before proxy and OCDD.** The engineering directive of 8 December
  already states, with authority, much of what OCDD says about practices and
  their purpose. How the two relate, as directive and as methodology, is not
  stated in either
  ([UK-50](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-50-ocdd-and-purpose-before-proxy)).

## Open questions

Each question is stated once, on the
[reconciliation page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#questions-for-the-architect), and is for the
Architect.

- [UK-45](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-45-what-ocdd-excludes): what conduct is contrary to OCDD (considerations 1 and 6).
- [UK-35](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-35-who-judges-proportion): whose judgement of proportion prevails (considerations 2 and 5).
- [UK-46](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-46-an-incomplete-or-contradictory-contract): what to do with an incomplete or contradictory contract (consideration 4).
- [UK-47](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-47-terms-meant-in-a-strong-sense): whether three terms of the definition are meant in a strong sense (considerations 3 and 7).
- [UK-48](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-48-the-arrangement-wayfinder-keeps-reusing): whether the arrangement Wayfinder keeps reusing should be reflected on (consideration 7).
- [UK-49](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-49-a-record-of-what-coordination-cost): whether a record of what coordination cost is wanted (consideration 8).
- [UK-44](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-44-settling-or-revising-the-working-definition): what would count as evidence against OCDD (consideration 9).
- [UK-50](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-50-ocdd-and-purpose-before-proxy): how OCDD and Purpose before proxy relate.
- [UK-51](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-51-a-challenge-from-outside): whether a challenge from outside the undertaking is wanted.

## Traceability

Each scenario and section cites its sources where it uses them. The page
rests on the [supplementary commission](./architect-direction-2026-12-11-ocdd.md)
(sections 3B, 4 and 9 to 11); the
[primary commission](./architect-direction-2026-12-11-untangled-kitty.md)
(sections 5 to 8 and 10 to 13); the
[design debrief](./design-debrief-2026-12-11-untangled-kitty.md) (sections 3
to 5, 7 to 9 and 12) and the
[methodology debrief](./design-debrief-2026-12-11-ocdd.md) (sections 01, 02
and 05); and, for Wayfinder's own practice, the
[ways of working](../operations/ways-of-working.md),
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
the [changelog](../changelog/README.md) entries of 7 to 11 December 2026 and
the Independent Lives dossier linked above; and, for the continuation, the
[reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
and its [companion](./architect-direction-2026-12-11-historical-calcification.md).
The form of the scenarios follows
the [cross-domain scenarios](../architecture/domain/scenarios.md).
