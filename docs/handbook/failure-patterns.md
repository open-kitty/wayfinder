---
title: Failure patterns
description: Historical Calcification and the patterns it must not be confused with, erosion patterns during structural change with three guardrails, and the three fidelities.
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Guide
kind: Explanation
tags: [failure-pattern, historical-calcification, reconciliation, ocdd, evolution]
audience:
  - profile: architect
    guidance_text: The inclusion is your direction; the formulation is an adviser's, refined editorially. Check that the distinction survived the editing.
  - profile: software-engineer
    guidance_text: Old is not the same as wrong. This page helps tell an arrangement that still serves its purpose from one that only persists.
  - profile: kitty-maintainer
    guidance_text: Read the counterevidence before removing anything. Old safeguards can carry real guarantees.
related:
  - context/architect-direction-2026-12-11-historical-calcification
  - context/glossary
  - plans/research-programme
  - handbook/evolutionary-assessment
  - context/methodology
sidebar:
  order: 6
---

# Failure patterns

Ways in which well-meant engineering and design practice turns against its
own purpose. This page holds one pattern in full, Historical Calcification,
sets it beside the patterns it is related to but not the same as, and lists
the patterns of erosion to watch for while a structure is being changed.

> [!NOTE]
> **Standing.** Including Historical Calcification in the glossary and in a
> failure-pattern collection is the Architect's direction of 11 December 2026
> ([source record](../context/architect-direction-2026-12-11-historical-calcification.md)).
> The name and the detailed formulation were proposed by an adviser; this page
> refines them editorially and does not change the distinction. The causal
> model is a candidate. The other patterns keep the standing they have in the
> [glossary](../context/glossary.md#research-vocabulary) and the
> [research programme](../plans/research-programme.md#mechanisms); their
> definitions are not repeated here.

## Historical Calcification

**Historical Calcification** is the progressive accumulation of constraints,
structures, practices and assumptions whose continued applicability is not
reassessed enough as the system and its context change. Historical
arrangements acquire continuing authority merely by being retained, even when
their original purpose can be served differently or no longer applies.

It is an established class of organisational and engineering failure. It is
not a claim that artificial intelligence introduced entropy, and it is not a
claim that every old mechanism is defective. What is distinctive in
agent-enabled development is the speed and scale at which the mechanism may
operate. That acceleration is a **hypothesis**, not a measured comparative
finding.

Historical knowledge is valuable. Existing mechanisms may preserve important
guarantees, users' investments and hard-won understanding. The failure is
not keeping things. It is being unable to tell enduring value from expired
applicability, and compensating for obsolete arrangements instead of
reassessing them.

### How it works

```mermaid
flowchart TD
 A[Initial understanding or arrangement] --> B[New evidence and changed context]
 B --> C[Historical arrangement treated as binding]
 C --> D[Add qualifications and compensations]
 D --> E[Competing mechanisms or descriptions]
 E --> F[Increasing reconciliation and change cost]
 F -.->|reluctance to revise| C
```

A **candidate causal model**, not a claim that every observed case passes
through the whole loop. The reinforcing step is the last one: rising change
costs encourage further retention. (The source's text diagram draws that step
as a separate node; its rendered figure draws it as a labelled return arrow,
as here.)

### Evidence and counterevidence

The Switchyard rows below carry the standing the Architect gave on 11
December 2026: "Switchyard findings constitute historical investigation
evidence, not automatically current implementation facts or approved
remedies." They say what one investigation found in Core at a pinned
revision. They are not statements about Core today, and the remedies the
investigation proposed are not adopted here.

| | What it shows | Standing |
|---|---|---|
| **This knowledge base's own first pass on Untangled Kitty** | The first reconciliation of 11 December recorded every change as a dated addition beneath unchanged earlier wording: banners saying "the text below is otherwise unchanged", Mission kept with its 30 November and 7 December wordings under the new one, compounds such as Mission Type still carrying the superseded meaning. The Architect's [reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md) asked for coherent current descriptions instead. | Observed in this repository's history (draft pull request #26). The interpretation as calcification is the commission's and this page's, not a finding about anyone's motives. |
| **[Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)** (a pinned investigation of Core at `7b376ae019`) | Three live doors for reading status, two divergent signals for "landed", two implementer-of-record authorities and a near-copied template resolver. Some already cause defects (#7990, #7905, #8006). It also separates the Architect's original intent, most of which Core's records already carried, from genuinely new direction: configurable placement, swappable storage and the three destination roles. | Duplicates **observed** at the pinned revision; the reading of intent rests on records **read, not re-verified**, and its "new, not lost" conclusion is **interpretation**. Research evidence, not ratified. |
| **[Migration retention](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md#migration-retention-hypothesis-b)** (Switchyard) | About 28.7 thousand static migration-only lines, of which about 8.4 thousand (a 3.2.x floor) or 14.8 thousand (4.x migrations only) source lines would leave Core; tests are the larger cost. Code kept alive only by migrations is about 2 thousand lines. No support policy was written, so Core in effect promised upgrade from any version. Historical upgrade value and affected users remain separate questions. **Retention is not automatically debt.** On 11 December the operator, here the Architect, ruled the direction (Core considers only the previous version; older migrations leave Core), and later that day the floor: 3.2.7, with migrations below it deleted. The pruning then showed that a migration's version label cannot by itself decide whether its responsibility has expired: several below the floor are kept, as environment provisioning, operational repair, shared implementation or evidence. That is the difference between age and expired applicability, in a worked case. The Architect clarified on 9 December 2026 that "the operator" means the actor driving the sessions, currently the Architect ([glossary, Operator](../context/glossary.md#authority-and-architectural-knowledge)); the synthesis itself records only an operator decision, relayed; the synthesis reads its figures as lower bounds for that. | Counts **observed**; the affected population **unknown**; the ruling **relayed** in the synthesis. |
| **Earlier investigations** | [Crime Scene](../plans/research-programme.md#operation-crime-scene), [Independent Lives](../plans/research-programme.md#operation-independent-lives) and [Legacy](../plans/research-programme.md#operation-legacy) give related evidence of assurance friction, duplicated or entangled responsibilities and repeated remediation. | Related evidence, not independent verification of this pattern, and no prevalence estimate. Examples are to be reconnected to their original evidence before they are cited in detail. |
| **[Counterevidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md#contrary-evidence-and-qualifications)** (Switchyard) | Of 34 sampled special cases, 20 were genuine defects, 10 legitimate variation, 3 existing configuration, 1 an operator setup problem, and none clearly disproportionate accommodation (four candidates). Eight named refusals protect integrity and are not to be simplified. A check made to remove one refusal found that unpinned absorption proofs could let lane cleanup delete unique work; another runner reproduced the data loss (#8083; draft fix #8084). Removing old safeguards indiscriminately can destroy real guarantees. | The classification is **interpretation**; the defect's call sites **observed**, its reproduction **reported, not re-verified**, and some executed paths still pending. |

### Not the same as its neighbours

These patterns can interact. They are not interchangeable. None of them
licenses inferring motives from artefacts, or treating every legitimate
maintenance cost as debt.

| Pattern | Its distinct mechanism | Defined in |
|---|---|---|
| Historical Calcification | Past arrangements keep authority without adequate reassessment. | This page |
| Structural ossification | Structures become hard to change, whatever their origin. | [Glossary](../context/glossary.md#research-vocabulary) |
| Compensatory complexity | Added machinery offsets weaknesses elsewhere. | [Glossary](../context/glossary.md#research-vocabulary) |
| Assurance debt | The way assurance is established creates future obligations or misplaced confidence. | [Glossary](../context/glossary.md#research-vocabulary) |
| Performative adherence, Goodhart Agents | Observable compliance displaces the intended benefit. | [Glossary](../context/glossary.md#research-vocabulary) |
| Rewrite Death Spiral | Replacement reproduces the mechanisms that generate liabilities. | [Glossary](../context/glossary.md#research-vocabulary) |
| Accommodation Creep | Special accommodations generate further variation and friction. **Candidate**, introduced by the source; Switchyard reportedly supports it only in part. | [Glossary](../context/glossary.md#research-vocabulary), as a candidate |

Later candidate mechanisms of the same family, such as competing semantic
authorities, methodological entanglement and the Configurable Monolith, are
recorded in the
[Common Ground research catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md).
That catalogue is research evidence, not guidance, and this page does not
adopt its entries.

Technical, architectural, organisational and conceptual debt are related
general terms. So are purpose fidelity and the
[seven evolutionary alternatives](./evolutionary-assessment.md#seven-alternatives).
Related is not synonymous.

## Erosion while structure changes

A second family of patterns shows up when a structure is being separated,
extracted or replaced. These come from the collection the Architect's
advisers handed over on 1 December 2026
([reconciliation direction](../context/architect-direction-2026-12-01-reconciliation.md)).
The names are the collection's and the one-line meanings are an adviser's.
They are candidates, they come largely from the situation of the existing
implementation, and they are aids to judgement, not rules for contributors.

| Pattern | Plain meaning |
|---|---|
| Facade laundering | A forbidden dependency is routed through a thin pass-through so that the check no longer sees it. |
| Extraction theatre | A part is moved to its own home but still cannot be built, tested or used alone. |
| Shared-kernel dumping | Whatever is awkward to place goes into a common part that everything then depends on. |
| Compatibility sediment | Temporary compatibility layers are never removed and pile up. |
| Duplicated contracts | One agreement is defined in two places that can drift apart. |
| Test weakening | A check is loosened until it passes, and the fault stays. |
| Mission-local optimisation | A piece of work meets its own goals in a way that makes the whole worse. |

Three guardrail ideas answer them. They are stated independently of any
tool.

- **No new erosion.** Whatever the present state, a change adds no new
  dependency cycle, private import across modules, reverse dependency on
  the core, presentation detail in domain logic, unauthorised change of
  state or direct access to a record that has an owner.
- **Baseline and ratchet.** Existing violations are recorded by a stable
  identity and only ever reduced. A new violation cannot be traded against
  an old one that was removed.
- **Qualified extraction.** A part counts as separated when it builds,
  tests and installs alone, nothing it left behind is depended on in
  reverse, its public interfaces are explicit, a consumer other than its
  origin uses it, and it can be replaced.

Each guardrail is itself a proxy. A ratchet that only counts violations
invites facade laundering, and a list of extraction criteria invites
extraction theatre. They serve the guarantee behind the boundary, which is
protected before the structure is replaced
([guarantees outlive mechanisms](../architecture/assurance.md#guarantees-outlive-mechanisms)).

## Three fidelities

| Fidelity | What it preserves |
|---|---|
| Historical | What was understood, decided and observed at the time. |
| Architectural | The current understanding and the intended architecture. |
| Purpose | The objectives and guarantees that justify an arrangement. |

```mermaid
flowchart LR
 H[Historical evidence] --> A[Applicability assessment]
 N[Current context and new evidence] --> A
 P[Purpose and guarantees] --> A
 A --> D[Authorised decision]
 D --> R[Retain or adapt]
 D --> S[Replace or retire]
 D --> Q[Defer or investigate]
 H --> K[Preserved historical knowledge]
```

The three can pull apart. **Historical evidence is not current
authorisation.** An obsolete formulation can be preserved as evidence without
remaining normative. A current architectural reference should be coherent
without requiring its readers to reconstruct its history. In Wayfinder this is
the division between [source records](../context/founding-sources.md), which
keep what was said, and the current pages, which say what is now understood.

## Recognising it, and responding

Signs worth a second look, not a checklist:

- several authorities answering one semantic question;
- old terms constraining new abstractions;
- dated qualifications instead of a coherent revision;
- unresolved questions that exist only because of an obsolete description;
- tests that pin incidental structure;
- compatibility machinery with no explicit support rationale;
- repeated repairs that preserve the cause of the problem.

When one is found, establish the purpose, current applicability,
beneficiaries, guarantees, dependencies and decision authority. Then consider
the [seven alternatives](./evolutionary-assessment.md#seven-alternatives):
retain, adapt, compose, extract, replace, introduce or retire. Preserve
useful knowledge and the historical evidence. Prefer removing the cause of
unnecessary compensation, where that is authorised and safe. Refer material
changes to support or to guarantees to whoever holds that authority. Do not
equate age, size, complexity or a deletion count with value.

The direction attaches no census, gate, checklist, deletion target or
production mechanism to this pattern. It is for judgement, in the spirit of
[OCDD](../context/methodology.md) applied to its own evolution: preserve
valuable historical understanding without perpetuating obsolete arrangements.

## Open questions

- Is the acceleration hypothesis worth investigating, and how, without a new
  investigation undertaking now? The public essay on it is deferred.
- Is Accommodation Creep a pattern of its own, or a case of compensatory
  complexity?
- Switchyard's figures above are taken from its synthesis with the synthesis's
  own labels ([research page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)); they were not re-measured here. Its
  verdict on accommodation is "partly supported": the loop is real, but it
  is driven more by an adversarial completeness standard on supported paths
  than by unusual setups. Whether that makes Accommodation Creep a case of
  assurance-driven compensatory complexity is part of the question above.

## Traceability

- [Historical Calcification commission](../context/architect-direction-2026-12-11-historical-calcification.md), 11 December 2026.
- [Untangled Kitty reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), 11 December 2026, section 1.
- [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md), research evidence derived from its synthesis, for the Switchyard rows. Standing, by the Architect's instruction of 11 December 2026: historical investigation evidence, "not automatically current implementation facts or approved remedies".
- [Reconciliation direction of 1 December 2026](../context/architect-direction-2026-12-01-reconciliation.md): the advisers' collection, for the erosion patterns and the three guardrail ideas. They stood on the assurance page until 11 December 2026.
- Related: [glossary, research vocabulary](../context/glossary.md#research-vocabulary); [Common Ground research catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md) (research evidence); [research programme, mechanisms](../plans/research-programme.md#mechanisms); [architectural approach and evolutionary assessment](./evolutionary-assessment.md).
