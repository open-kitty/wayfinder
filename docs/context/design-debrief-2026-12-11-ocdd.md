---
title: OCDD methodology debrief
description: The methodology debrief of 2026-12-11 on Objective & Collaboration-Driven Development, attached to the supplementary commission, transcribed with its diagrams redrawn.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, untangled-kitty, ocdd, methodology, design-debrief]
authors:
  - An adviser to the Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-ocdd
  - context/design-debrief-2026-12-11-untangled-kitty
  - context/methodology
---

# OCDD methodology debrief

> [!NOTE]
> **Source record.** The methodology debrief of 11 December 2026, attached
> as a PDF to the
> [supplementary commission](./architect-direction-2026-12-11-ocdd.md).
> The text is transcribed unchanged; page headers and footers are omitted.
> The three diagrams are redrawn as Mermaid. Adviser and operator
> designations are replaced by neutral words in square brackets, on the
> Architect's instruction recorded on
> [pull request #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)
> of this repository. The name of the system the debrief was kept in is
> replaced by "[an external knowledge store]": on 8 December 2026, in the
> session that carried out
> [Charter Cartography](./architect-direction-2026-12-08-charter-cartography.md), the Architect instructed that such names are not
> to be included in Wayfinder pages. It ratifies nothing beyond what the commission
> states, and this page is not edited to track later decisions.

## Objective & Collaboration-Driven Development

### OCDD / Wayfinder methodology and initiative convergence

11 December 2026 | [an adviser] | Supplement to Operation Untangled Kitty

Decision: [the Architect] approves OCDD as the principal methodology of Wayfinder. This document consolidates the approved name, the emerging principles and their application to the ongoing architectural undertakings. It is design source material for the Productivity Stack, not an implementation commission.

### Definition

OCDD is an approach to purposeful development in which heterogeneous actors collaborate towards shared objectives, guided by contextual governance, explicit collaboration contracts and delegated decision authority, whilst retaining discretion over the manner of fulfilment.

### Wayfinder has two purposes

```mermaid
flowchart TD
    W["Wayfinder"]
    G["Guiding architectural reference"]
    L["Living demonstration of OCDD"]
    P["Product and ways of working co-evolve"]
    W --> G
    W --> L
    G --> P
    L --> P
```

Wayfinder captures intended architecture, domain collaboration and operational guarantees. It also captures the collaboration among initiatives through which that understanding emerges. Its application is a living case study, not empirical proof of superiority.

**Be deliberate about intent. Be explicit about expectations. Be flexible about execution.**

## 01 / Principles and decision space

| Principle | Practical meaning |
|---|---|
| Objective-driven | Establish purpose and verifiable outcomes; distinguish objective, undertaking and coordination. |
| Contract-first | Clarify expectations, responsibilities, boundaries, guarantees and failure semantics. |
| Contextually governed | Resolve relevant Charter principles, values and constraints; distinguish advice, obligation and enforcement. |
| Actor-centric | Use human, agent and deterministic capabilities appropriately; distinguish role, profile, authority and technical permission. |
| Proportionately coordinated | Select direct, human-led, autonomous or recipe-informed coordination according to need. |
| Evidence-informed | Assess outcomes and record consequential decisions; preserve provenance and distinguish historical evidence from current applicability. |
| Evolutionary | Learn from practice, codify useful recipes and adapt product and production architecture. Preserve understanding and guarantees rather than sunk code. |

### Discretion is not absence of governance

An actor can choose a sensible approach within delegated authority. Binding constraints still apply. Findings do not automatically authorise a change of objective; consequential decisions may require referral. Technical permission is not legitimate authority.

### Proportionate formalisation

A small editorial correction may require only a direct Work Package invocation. A regulated release may require explicit assessments and authorisations. The methodology does not mandate equal administrative effort for both.

## 02 / Relationship to other approaches

OCDD is an organising philosophy, not an exclusive replacement for other practices. The following comparisons are working descriptions of emphasis, not exhaustive definitions or externally researched claims.

| Approach | Relationship to OCDD |
|---|---|
| Spec-driven development | Explicit specifications guide development. Use them where ambiguity, risk or coordination warrants them; do not make exhaustive specification a prerequisite for all work. |
| Behaviour-driven development | Shared understanding of desired behaviour, often through examples. Useful for meaningful behavioural guarantees, without prescribing every actor action. |
| Test-driven development | Tests guide implementation and feedback. Preserve the purpose of the practice rather than manufacturing red/green history. |
| Contract-first development | Clarifies expectations and guarantees at collaboration boundaries; a central supporting principle. |
| Objective-driven development | Establishes intended outcomes and delegates pursuit; a central supporting principle. |
| OCDD | Organises development around shared objectives and collaboration among capable, contextually governed actors. Can employ all the above practices. |

### Example: architectural research

Commission a researcher to investigate a hypothesis. Establish the objective, evidential standards, resources, authority and expected result. Leave the investigative route and conclusion to the researcher. If the hypothesis is unsupported, preserve that finding; refer changes of direction outside delegated authority.

### Avoid methodological self-defeat

Do not convert these principles into a compulsory checklist, a new approval gate or a universal workflow. Repetition alone does not establish effectiveness or normative authority.

## 03 / Operational collaboration

```mermaid
flowchart TD
    O["Objective"]
    U["Undertaking"]
    C["Proportionate coordination"]
    WP["Work Packages and actors"]
    R["Results and evidence"]
    A["Assess fulfilment and learn"]
    O --> U
    U --> C
    C --> WP
    WP --> R
    R --> A
```

*Contextual Charter and organisational authority apply throughout, not merely to actor profiles. Learning informs subsequent objectives and reusable coordination recipes. This diagram is conceptual, not a mandatory lifecycle or persistence hierarchy.*

An Undertaking is the committed pursuit of an objective. Operational coordination can be direct invocation or Mission coordination; a Mission Type is optional reusable coordination knowledge. Work Package identity survives execution attempts, interruption and reassignment. Events may support traceability and state queries, subject to verified guarantees.

Charter, Organisation, operational coordination, execution and Events retain distinct responsibilities. Their semantic collaboration contracts belong in the architectural reference.

## 04 / Initiatives and potential convergence

```mermaid
flowchart TD
    LS["Legacy / Switchyard"]
    W["Wayfinder"]
    UK["Untangled Kitty formalisation"]
    AR["Architect review checkpoint"]
    HT["Hidden Treasure assessment"]
    EO["Evidence-informed evolutionary options"]
    PC["Potential convergence"]
    W --> UK
    UK --> AR
    LS --> HT
    AR --> HT
    HT --> EO
    EO --> PC
```

[One adviser] restores existing guarantees and investigates the machinery; [another] clarifies intended semantics and boundaries. [A third] supports portable knowledge transfer. The Productivity Stack formalises and challenges the design; the dispatcher coordinates evidence gathering. [The Architect] retains architectural decision authority.

Hidden Treasure remains held until the architectural reference has been reviewed. It will seek corroboration, counterexamples and missing complexity. Convergence is conditional, not a required outcome. Independent initiative objectives, lifetimes and release authority remain intact.

Common Ground captures transferable knowledge from these undertakings for patterns, education, authoring and actor collaboration. Preserve original models, progressive learning and remediation knowledge rather than sunk implementation effort.

## 05 / Wayfinder formalisation

### Repository entry points

README: establish OCDD as the principal methodology, introduce the dual purpose of Wayfinder and link to the dedicated methodology page. Main overview: explain how intent, architecture, domain collaboration and initiative collaboration fit together. Dedicated page: elaborate definition, principles, comparisons, examples, diagrams and limitations. Reconcile terminology and cross-links; preserve historical records.

### Suggested README introduction

Wayfinder is the architectural reference and living demonstration of Objective & Collaboration-Driven Development (OCDD). We establish shared objectives, explicit collaboration contracts and contextual governance, then enable capable actors to pursue those objectives through proportionate coordination. Wayfinder captures the intended architecture and the collaborative learning through which it evolves.

### Critical review

Challenge whether the principles support both simple and complex undertakings, whether contracts and authority are sufficiently explicit, and where discretion or additional formalisation is appropriate. Record limitations and counterexamples. Do not claim external novelty or empirical superiority: neither has been established.

### Scope and checkpoint

Supplement the Untangled Kitty documentation commission. No implementation changes, new governance gates, mandatory recipes or Hidden Treasure dispatch. Submit a reviewable documentation change and identify consequential unresolved decisions. The Architect reviews the resulting reference before capability assessment.

### Source records

[An external knowledge store], 11 December 2026: Wayfinder rev 64; Actual Projects rev 75; Emerging Patterns & Experiments rev 13; Terminology rev 4. Approved naming and direction are distinguished from candidate refinements and unverified implementation claims. Diagrams are reconstructed for this PDF; editable Mermaid sources are retained in Wayfinder.

## Transcription notes

- The document title and subtitle, and the lines that stand alone as titles, are rendered as headings. The emphasised line that closes the first page is rendered in bold, and the caption under the diagram in section 03 in italics.
- The diagrams under "Wayfinder has two purposes" and in section 04 carry no caption in the PDF.
- Where a designation opened a sentence, the bracketed replacement is capitalised ("[One adviser]", "[The Architect]").
- In section 04 the PDF draws the lines from "Legacy / Switchyard" and from "Architect review checkpoint" joining into a single arrowhead on "Hidden Treasure assessment"; they are drawn here as two edges.
- In the first diagram the PDF likewise joins the lines from the two purposes into a single arrowhead on "Product and ways of working co-evolve".
