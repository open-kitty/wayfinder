---
title: "Charter: knowledge, composition and delegated judgement (design transfer)"
description: "An adviser's design transfer of 2026-12-12, Architect-endorsed in its named distinctions: philosophy, practice and procedure, open composition, Principle and Paradigm."
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, debrief, enlightened-kitty, charter, composition, principle, paradigm]
authors:
  - "An adviser (the Architect's delegate)"
related:
  - context/founding-sources
  - context/design-debrief-2026-12-12-capability-before-integration
  - context/architect-direction-2026-12-12-operation-enlightened-kitty
  - context/sense-making-meta-model
---

# Charter: knowledge, composition and delegated judgement (design transfer)

> [!NOTE]
> **Source record. Written by an adviser, not by the Architect.** An
> architectural transfer by [the Architect's delegate] to [the dispatching
> session], dated 12 December 2026, from a design conversation with the
> Architect. Its standing, in its own words: "Architect-endorsed
> conceptual direction and design investigation input. Not an
> implementation specification, release authorisation or instruction to
> restart existing work." By its section 11, the Architect endorsed the
> philosophy, practice and procedure distinction, the avoidance and
> adaptation guidance, the normative distinctions, open composition, the
> Principle concept and the Paradigm definition; the further diagrams and
> examples are the delegate's explanatory synthesis. The wording
> throughout is the delegate's: a page that relies on it cites it as
> direction as relayed, not as the Architect's words. It was recorded
> verbatim by [the dispatching session] on its working branch (wayfinder
> `claude/confident-sagan-5q30br` at `2ae3c03`,
> `dispatch/2026-12-12-[designation]-charter-knowledge-composition-delegated-judgement.md`)
> and copied from there by the curator session. The text is unchanged,
> with these exceptions: its title is a heading one level lower;
> designations of agents and advisers are replaced by neutral phrases in
> square brackets, including in cited file names, as for earlier records ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079));
> and four links to a system outside this repository, in section 11, are
> replaced by a neutral phrase, keeping their names and revisions. The
> Architect's informal designation is replaced by "[the Architect]", at the
> Architect's instruction ([pull request #35](https://github.com/open-kitty/wayfinder/pull/35#issuecomment-7654392671)). This page
> ratifies nothing and is not edited to track later decisions.
>
> **What it holds.** Charter's purpose and boundaries; operator-reported
> experience with test-driven development as reference evidence;
> philosophy, practice and procedure; avoidance and adaptation; normative
> distinctions; open composition across independently authored packs;
> Principle and Paradigm; actor assessment informed by values, principles,
> environmental forces and governance; and proposed design investigations.
> Read it with the [Sense-making meta model](./sense-making-meta-model.md)
> and the [Operation Enlightened Kitty
> commission](./architect-direction-2026-12-12-operation-enlightened-kitty.md).

## Charter — knowledge, composition and delegated judgement

**Architectural transfer | 12 December 2026 | [the Architect's delegate] → Dispatcher**

Status: Architect-endorsed conceptual direction and design investigation input. Not an implementation specification, release authorisation or instruction to restart existing work.

## 1. Purpose and boundaries

Charter is an independently useful deterministic service for distributing, composing, adopting and consulting actionable intellectual knowledge. Open-Packs supplies independently authored material. Humans, organisations, repositories, systems and agents can consume it. The CLI is a prominent consumer, not the owner of the domain. Wayfinder supplies the map of responsibilities and collaborations and the compass of intended guarantees.

We want actors to accomplish useful work with meaningful guidance and legitimate discretion. We do not want them to demonstrate ritual compliance at the expense of the objective. Preserve intellectual capital and meaningful guarantees, not historical API shape. Charter remains pre-stabilisation; coherent changes to contracts and schemas are acceptable before real integration. Current cooperating clients, security and meaningful verification still matter.

[the Legacy coordinator] owns Legacy remediation and current CLI release qualification; [the Architect's delegate] and Architect own to-be design. The dispatcher owns delegated engineering decisions. Existing I-1 construction remains authorised; this transfer does not expand its scope automatically or reopen its approval. Values and Creeds remain prospective capabilities, not delivered functionality.

## 2. Reference evidence: TDD

The Architect reports mixed experience establishing TDD as a universal way of working for agents:

- For some code tasks, test-first is excellent: agents understand the problem, discover issues, express expectations and implement the required behaviour.
- During a commissioned refactoring, agents decompiled code and asserted removal of private methods. Golden records and related mechanisms proliferated, and the resulting structural coupling obstructed the intended removal.
- When authoring documentation under universal TDD guidance, agents invented unit tests asserting that the document contained the document they were trying to write.

These are operator-reported experiences, not independently reproduced experiments or evidence of prevalence. The lesson is not that TDD is bad. It is that the desired outcome, recommended practice and prescribed mechanism were conflated. Verification should protect meaningful behaviour and guarantees, not incidental implementation structure. A structural check can be justified by an actual structural requirement; it is not inherently wrong.

## 3. Philosophy, practice and procedure

The Architect explicitly endorses establishing when NOT to use a technique, when to adapt it, and when to retain its philosophy without its procedures. TDD's underlying orientation can generalise to many kinds of work: establish expectations early, make assumptions explicit, seek feedback, assess evidence and adapt. This is not a claim that every such activity is literally TDD, nor a proposal for a new branded methodology.

| Activity | Potential realisation | Meaningful evidence |
|---|---|---|
| New software behaviour | Test-first behavioural development | Expected behaviour demonstrated |
| Refactoring | Existing behavioural tests; characterisation tests where needed | Behaviour preserved and intended structural improvement achieved |
| Documentation | Audience needs, learning objectives, editorial criteria | Accuracy, completeness, intelligibility, useful review |
| Architecture | Quality attribute scenarios, intended guarantees | Design assessment and relevant evidence |
| Research | Questions, competing hypotheses, assessment criteria | Corroboration, counterevidence and explicit uncertainty |

```mermaid
flowchart TD
  P[Principle: establish expectations early] --> S[Software: TDD]
  P --> D[Documentation: editorial criteria]
  P --> A[Architecture: quality scenarios]
  P --> R[Research: hypotheses and evidence]
  S --> V[Behavioural verification]
  D --> W[Editorial assessment]
```

Illustrative intellectual relationships, not normative inheritance or a proposed traversal algorithm.

## 4. Recover existing expressive capital

The Architect has already attempted much of this design. Existing vocabulary includes directives, paradigms (mindsets), examples, templates, anti-patterns, procedures and profiles. Relationships express their interconnectedness. Do not invent a replacement taxonomy merely because current formalisation has lost nuance. Assess existing expressive capabilities and recover intent first.

The Architect additionally approves **Principle** as a domain concept and defines **Paradigm** as a collection of principles, directives and supporting materials. A paradigm may be composed through relationships, not necessarily physical containment. Principles can be shared across paradigms; competing paradigms may coexist in the offering.

| Concept | Working meaning |
|---|---|
| Value | What is considered important |
| Principle | Foundational proposition guiding reasoning and behaviour, expressing the philosophy behind a technique, practice or ideology |
| Paradigm | Collection of principles, directives and supporting intellectual material |
| Directive | Guidance or prescription concerning behaviour |
| Procedure | Described or prescribed manner of performing an activity |
| Example | Concrete illustration |
| Anti-pattern | Recognisable detrimental approach or recurring misapplication |
| Template | Reusable form supporting production of an artefact |
| Profile | Reusable description of actor competencies, behaviour and ways of working |
| Creed | Formal statement of beliefs or tenets, distinct from a numerical preference vector |
| Axiom | Fundamental truth or constraint in the sense-making model, distinct from a chosen principle |

These are conceptual descriptions, not an exhaustive type hierarchy. Whether Principle warrants a distinct technical artefact type remains open. Do not silently replace existing paradigm semantics or require all artefacts to fit one uniform shape.

Useful expressive capabilities include intent, rationale, benefits, enabling and resisting forces, contraindications, adaptations, alternatives, misapplications and evidence. These are not mandatory fields. Preserve rich prose where it communicates distinctions better than machine-evaluable structure.

## 5. Normative character (D-C)

Distinguish five concerns: authorial recommendation; adopter-established normative force; operational applicability; actor discretion; verification/enforcement. An author's strong conviction does not itself establish governance authority over consumers.

| Illustrative statement | Meaning |
|---|---|
| TDD can improve design and feedback. | Intellectual guidance |
| Prefer TDD for new behaviour. | Preference |
| Normally use TDD; explain material departures. | Expectation with discretion |
| Demonstrate intended behavioural correctness. | Outcome obligation |
| Write a failing behavioural test before implementing designated new functionality. | Procedural obligation |

The last two can be equally binding while governing different things. A strictness score alone cannot express this distinction. Prescribe a manner of fulfilment when it serves an identifiable purpose, including legitimate safety, legal, security or independent approval requirements. Do not treat all procedural requirements as undesirable.

Adopting a principle does not automatically adopt every derived practice; adopting a practice does not automatically prescribe every associated procedure. Intellectual relationships do not themselves imply normative inheritance. Explicit dependency and governance semantics may carry legitimate consequences. A binding conditional obligation binds when its conditions hold; inapplicability is not exemption. Unknown applicability is neither silent dismissal nor automatic applicability.

An authorial contraindication is not automatically an adopter prohibition. A resisting force reduces suitability; a contraindication supplies a reason to avoid a practice in particular circumstances. Established obligations and exception authority remain distinct from personal preference. Preserve authorial position and adopter decisions without silently overwriting either.

## 6. Open composition: the library metaphor

The Architect's metaphor: packs are independently published books; Charter is the library. Consumers select books and decide which teachings to adopt. Borrowing a book does not make every sentence binding. Authors cannot anticipate every future publication or every organisation's needs.

An organisation may select five independently published packs and need to connect their graphs. The Architect identifies the existing Charter add-relationship capability as intended support. This is a first-class composition use case, not an incidental administrative feature. Current endpoint behaviour, authority, scope, persistence and resolution effects have not been independently verified in this discussion.

```mermaid
flowchart TD
  subgraph O[Independent offerings]
    F[Foundation: paradigm and directive]
    J[Java: procedure and example]
    W[Writing: template and procedure]
    R[Refactoring: anti-pattern and directive]
    S[Specialists: profile and example]
  end
  F -. adopter relationship .-> J
  F -. adopter relationship .-> W
  J -. adopter relationship .-> R
  S -. adopter relationship .-> W
  F --> C[Composed knowledge]
  J --> C
  W --> C
  R --> C
  S --> C
  C --> A[Established Charter and activation]
  A --> Q[Operational consultation]
  Q --> X[Actor judgement and action]
```

Illustrative composition, not a storage model or mandatory sequence. Each pack may already contain publisher-authored relationships. The adopter may add connections without forking all source material. Arbitrary selection does not imply every composition is valid; explicit constraints, incompatible identities and conflicts must remain intelligible.

Distinguish authorship (express knowledge), composition (connect material), adoption (establish expectations), activation and operational consultation. Preserve source provenance and distinguish publisher relationships from adopter-authored relationships. Exact layering and persistence remain design questions.

Investigate existing relationship semantics for intellectual connections, prerequisites, adaptations, alternatives, specialisations, tensions, incompatibilities and explicitly established normative consequences. Do not assume these require new edge types. Do not make mere graph connectivity a source of authority.

## 7. The martial arts metaphor

The Architect asks whether reading a book that teaches a technique for punching somebody in the nose makes the technique suitable or applicable in daily life. Knowing a technique does not establish that it should be used.

A self-defence paradigm may value safety, restraint and autonomy; express principles of proportionate response and disengagement; and describe techniques, examples, limitations and contraindications. Supervised training, ordinary disagreement, imminent threat and an opportunity to safely disengage present different circumstances. Fidelity to the philosophy may mean declining its associated technique. The example is about judgement, not instruction in physical force.

| Assessment | Question |
|---|---|
| Applicability | Does this material pertain to the circumstances? |
| Suitability | Would the approach serve the intended purpose under prevailing forces and values? |
| Permissibility | Is the action allowed under established authority and constraints? |
| Competence | Can the actor perform it effectively? |

Permissibility and competence are useful additional conceptual distinctions, not mandated schema fields. The actor interprets the environment and decides within authority. Charter can resolve explicit conditions and rules; it does not infer a licence to act from the presence of a technique.

## 8. Values, Creeds and environmental forces

Use environment for the circumstances in which work occurs; environmental forces are conditions and influences affecting suitability, application or consequences. Enabling forces favour an approach; resisting forces hinder it or diminish benefits. Applicability and suitability are distinct. Avoid unqualified context in new domain vocabulary where it creates ambiguity; preserve historical technical identifiers.

Values express importance, principles guide reasoning, paradigms organise knowledge, Creeds express beliefs/tenets, and axioms constrain behaviour in the underlying sense-making model. Environmental forces affect suitability and effects. Preserve the original sense-making model; this diagram is a derived illustration, not its replacement.

```mermaid
flowchart TD
  V[Values] --> J[Actor assessment]
  P[Principles and paradigms] --> J
  E[Environment and forces] --> J
  K[Practices and alternatives] --> J
  G[Established governance and authority] --> J
  J --> D[Decision within authority]
  D --> B[Behaviour]
  B --> F[Effects and evidence]
```

Charter remains deterministic and domain-independent. It may provide explicit applicability evaluation, graph resolution and value-alignment calculations where sufficient information exists. Actors interpret suitability, exercise judgement and decide. Do not introduce AI reasoning into Charter or make values a prerequisite for all composition. Signed value preferences, impact assessments and Creed modelling require further design; do not imply they are implemented. Distinguish unknown from neutral, alignment from permission, and recommendation from authorisation.

## 9. Operational reference scenario

An organisation adopts Foundation, COBOL, Java and Writing packs for a book on COBOL-to-Java migration. A COBOL specialist analyses existing behaviour and rationale; a Java specialist implements equivalent behaviour and verifies it; the Architect reviews and accepts; a writing specialist produces and edits the chapter. The same activation may serve different activities. Relevant artefacts differ without requiring recreation of the activation or crude filtering by pack. TDD may be appropriate for Java implementation, not for writing prose. Shared principles remain relevant. Consumer-added relationships can connect independently authored knowledge across these activities.

## 10. Design direction and investigation

Candidate synthesis: intellectual knowledge should be composable independently of adoption, and adoptable independently of operational application. This does not negate explicit composition constraints or binding obligations.

Reconcile the existing model against these endorsed distinctions before proposing changes. In particular:

1. Inspect actual artefact kinds and relationship grammar, including paradigms and add-relationship operations. Establish current semantics with source references and representative scenarios.
2. Assess expressive fidelity: can existing material communicate philosophy, rationale, when to avoid or adapt a technique, alternatives and intended evidence? Identify genuine gaps rather than missing mandatory fields.
3. Distinguish authorial intent, adoption, applicability, discretion and enforcement; assess outcome versus procedure obligations and the effect of relationship traversal on normative force.
4. Exercise five-pack composition with adopter-added relationships, provenance, authority, conflict handling and revision behaviour. Establish what exists versus what is proposed.
5. Relate principles and paradigms to prospective values/Creeds and the authorised applicable-environment work. Avoid scope expansion of I-1 without a consequential decision.
6. Use TDD, refactoring, documentation and mixed-language book scenarios to assess meaningful capability, not just schema presence. Keep explicit conditions separate from actor-interpretable forces.

Ordinary engineering decisions remain delegated. Refer consequential domain semantics, security/authority changes and material scope trade-offs. Do not repeatedly seek approval of already authorised work. No implementation or publication is commissioned by this record alone.

## 11. Provenance and status

Source: [the Architect]/[the Architect's delegate] design conversation, 12 December 2026. Architect endorsed the philosophy/practice/procedure distinction, avoidance/adaptation guidance, normative distinctions, open composition, Principle concept and Paradigm definition. Additional diagrams and examples are [the Architect's delegate] explanatory synthesis. Exact schema, edge semantics, storage, enforcement representation and values/Creeds implementation remain open. No new repository inspection was performed for this transfer.

Databank: Wayfinder [a link to a system outside this repository] rev 82; Actual Projects [a link to a system outside this repository] rev 90; Terminology [a link to a system outside this repository] rev 10; Emerging Patterns [a link to a system outside this repository] rev 23.
