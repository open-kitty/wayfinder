---
title: Sense-making meta model
description: The Architect's Sense-making meta model, kept unchanged as a conceptual foundation, with a reading of its elements and relationships and an editable reconstruction.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Explanation
tags: [sense-making, conceptual-foundation, environmental-forces, values, creeds, methodology, charter]
audience:
  - profile: innocent-bystander
    guidance_text: A picture of how circumstances, values and fundamental laws shape what people believe and do, and what follows from it. Start with the original diagram and the table of elements.
  - profile: architect
    guidance_text: The original is kept unchanged and its labels and relationships are transcribed exactly. The reading, the correspondences and the reconstruction are the curator's, for you to confirm or correct.
  - profile: kitty-maintainer
    guidance_text: A conceptual foundation, not a component model. It asks nothing of a component's design, schema or API.
related:
  - context/methodology
  - context/glossary
  - architecture/domain/charter-domain
  - architecture/domain/contextual-governance
  - ref: context/architect-direction-2026-12-12-sense-making-and-charter-boundary
    note: The Architect's instruction that identifies the model as a conceptual foundation and asks for this page.
  - context/architect-direction-2026-12-08-purpose-before-proxy
  - context/architect-direction-2026-12-14-cartographers-compass
---

# Sense-making meta model

*View: conceptual foundation. Not a domain decomposition, a bounded context
or a logical architecture, and not a model of software components.*

The Architect has named their Sense-making meta model as "a guiding conceptual
foundation for Wayfinder, Charter and the broader OCDD approach", to be
treated "as a conceptual foundation, not a prescribed software component
model" (**Decided**,
[direction of 12 December 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md#part-1--supplementary-instruction--sense-making-foundation),
part 1).

The model is a picture of how people come to act as they do. Circumstances,
values and fundamental laws drive what people believe and how they behave,
and those behaviours, together with the circumstances and the laws, bring
about effects. This page keeps the original, transcribes it, offers a
reading and gives an editable reconstruction. Only the original is the
Architect's model. The rest is this page's reading, and stays *Candidate*.

## The original

![Sense-making meta model, the Architect's original diagram: three primary drivers (Current Context, Values, Axioms & Fundamental Laws) in a dashed boundary; Creeds; Behaviours; Effects; with labelled relationships and a legend](./assets/sense-making/sense-making-meta-model-original.webp)

*The Architect's original, as supplied on 12 December 2026, committed
unchanged
(`docs/context/assets/sense-making/sense-making-meta-model-original.webp`
in the repository).
It is the authoritative form of the model. Where anything on this page
differs from it, the original is right.*

## What the diagram shows

The text below transcribes the diagram. Labels, spelling and punctuation
are as drawn, including "organizational".

### Elements

The diagram has six elements. Three of them sit inside a dashed boundary
titled **Primary Drivers**.

| Element | In Primary Drivers | Legend marks | Qualities as drawn | Description as drawn | Facets as drawn |
|---|---|---|---|---|---|
| **Current Context** | Yes | actual; external system (grey) | (none) | "The circumstances, background, or setting that influence and shape the way ideas and behaviours are interpreted and enacted." | personal situation · internal · external |
| **Values** | Yes | conceptual; system (blue) | mutable, learned, contextual | "Deeply held beliefs, reflecting what is considered important and worthwhile." | societal · organizational · personal |
| **Axioms & Fundamental Laws** | Yes | absolute; system (blue) | immutable, discovered, universal | "Core principles or truths that form the foundation for reasoning and understanding." | principles · forces |
| **Creeds** | No | conceptual; system (blue) | mutable, learned, contextual | "Formal statements of belief or tenets that people adhere to." | concepts · tenets |
| **Behaviours** | No | actual; system (blue) | mutable, learned, contextual | "Observable actions or reactions of individuals." | guidelines · practices · procedures |
| **Effects** | No | actual; external system (grey) | (none) | "The outcomes or consequences that result from specific actions, behaviours, or conditions within a given context." | (none) |

In the original the facets are written between vertical bars, for example
"| personal situation | internal | external |".

### Relationships

Nine labelled arrows. The label is as drawn; the reading in the last column
is this page's.

| From | Label | To | Read as |
|---|---|---|---|
| Values | reflected in | Creeds | Values are reflected in creeds. |
| Axioms & Fundamental Laws | reflected in | Creeds | Axioms and fundamental laws are reflected in creeds. |
| Creeds | drives | Behaviours | Creeds drive behaviours. |
| Values | drive | Behaviours | Values drive behaviours directly, not only through creeds. |
| Current Context | influence | Behaviours | Current context influences behaviours. |
| Axioms & Fundamental Laws | constrain | Behaviours | Axioms and fundamental laws constrain behaviours. |
| Current Context | drives | Effects | Current context drives effects directly. |
| Behaviours | influence | Effects | Behaviours influence effects. |
| Axioms & Fundamental Laws | determine | Effects | Axioms and fundamental laws determine effects. |

There is no arrow into any of the three primary drivers, and none between
them.

### Legend

As drawn: **system** (blue); **external system** (grey); **boundary**
(dashed); and three marks, **conceptual** (a light bulb), **actual** (a
figure with a flag) and **absolute** (a pin).

The colours and the boundary come from the diagramming notation the
original is drawn in. The original does not say what "system" and
"external system" mean for this model. This page's reading, *not stated in
the original*, is that the grey elements, Current Context and Effects, are
those that lie outside what the people concerned hold and choose: the
circumstances they act in, and what follows from their actions. They are
not software systems.

## A reading of the model

This section is this page's interpretation (**Candidate**), offered for
the Architect to confirm or correct. It adds nothing to the model.

**Three kinds of driver, with different qualities.** The primary drivers
differ in kind. Current Context is *actual*: the situation as it is.
Values are *conceptual* and "mutable, learned, contextual": they differ
between societies, organisations and persons, and change. Axioms and
fundamental laws are *absolute* and "immutable, discovered, universal":
they are found, not chosen, and they hold whatever anyone believes.

**What is held, and what is done.** Creeds are conceptual: what people
state they believe and adhere to. Behaviours are actual: what people
observably do. The model has both values and creeds drive behaviours, so
behaviour is not simply the execution of a creed. Values act directly as
well, and context influences what is done.

**Effects are not chosen.** Nothing that people hold points straight at
Effects. Behaviours *influence* effects; context *drives* them; laws
*determine* them. Acting according to a creed does not by itself bring
about the intended effect. This is the distinction that the
[engineering directive Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)
makes for practices: observable adherence is not the benefit.

**Laws bound behaviour; they do not prescribe it.** Axioms and fundamental
laws *constrain* behaviours and are *reflected in* creeds. What remains
within those constraints is shaped by values, creeds and context.

**What the model does not say.** It says nothing about authority, about who
decides, or about obligation. It does not say how creeds are written down,
selected or put in force. Those questions belong to the
[organisational domain](../architecture/domain/organisational-domain.md)
and the [Charter domain](../architecture/domain/charter-domain.md).

## How it relates to Wayfinder, Charter and OCDD

These correspondences are this page's reading (**Candidate**). They are
analogies that help a reader find the model in the architecture; none is
an equivalence, a mapping of types or a design.

| In the model | Where a related idea appears | Note |
|---|---|---|
| Current Context | **Environment** and **environmental forces**, the preferred terms for emerging designs ([glossary](./glossary.md#environmental-forces-and-judgement)) | The model's own label stays "Current Context". The direction prefers "environmental forces" to the overloaded, unqualified "context" in emerging domain designs; it does not rename the model. Not the "forces" facet of Axioms & Fundamental Laws, which are laws that hold regardless of circumstances. |
| Values | Values and value preferences in the Charter domain ([values and creeds](../architecture/domain/charter-domain.md#values-and-creeds)) | The model's facets (societal, organisational, personal) are, *on this page's reading*, levels at which values are held. |
| Creeds | Creeds of an organisation, a project or a profile ([Creed and Charter](../architecture/domain/knowledge-establishment-and-guidance.md#creed-and-charter)) | The model has creeds reflect values *and* fundamental laws. The direction of 14 December 2026 has a Creed express beliefs and tenets, values, and principles adhered to: "intellectual orientation", distinct from a Charter. |
| Behaviours, with guidelines · practices · procedures | The ways of working a Charter offers and an actor adopts ([Charter domain](../architecture/domain/charter-domain.md)) | In the model these are what people do. Offered guidance is not yet behaviour. |
| Axioms & Fundamental Laws, with principles · forces | No separate concept of the Charter domain model ([below](#what-the-model-recognises-and-what-charter-represents)); foundational assumptions are expressed through intellectual material. Forces that hold whatever is believed bear on work as part of its environment. | A law constrains whether or not anyone states it. The model's facet "principles" is not Charter's Principle. |
| Effects | Realised benefit, as against procedural compliance ([Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)) | Effects follow from behaviour, context and laws together. |

The model also supports the methodology's insistence that actors use
judgement in their circumstances
([OCDD, actor-centric](./methodology.md#actor-centric)). In the
Architect's direction of the same day, judging suitability belongs to the
actor, and Charter stays a purely deterministic service
([Charter domain](../architecture/domain/charter-domain.md#a-deterministic-service-judgement-with-actors)).

## What the model recognises, and what Charter represents

**Decided**
([first supplement to the direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md#supplement-1-principles-and-axioms)):
"Do not retain Axiom as a separate first-class concept in the Charter
domain model." And: "Reconcile this simplification with the Sense-making
meta model. Distinguish the philosophical concepts recognised by that
model from the concepts requiring explicit representation within
Charter."

The model is a way of thinking about how people come to act. Charter
represents what a group writes down, offers and establishes. The two
lists differ, and neither is wrong for it. The first two columns are the
Architect's model and decision; the third is this page's reading
(*Candidate*) except where marked.

| Recognised by the model | Represented in Charter? | How it bears on work |
|---|---|---|
| Current Context | No. It is the case, and nobody authors it. | An actor states the part that matters when it asks what applies. |
| Values | As intellectual material and as what a holder declares. | They inform judgement. |
| Axioms & Fundamental Laws | **No** (**Decided**). | "Foundational beliefs and assumptions may be expressed through Creeds, principles or supporting intellectual material where appropriate." A law holds whether or not it is written anywhere. |
| Creeds | Yes: a Creed, expressing intellectual orientation. | It informs establishment and judgement. |
| Behaviours, with guidelines · practices · procedures | The written forms are represented: principles, directives, tactics, procedures. Behaviour itself is not; it is what people do. | Offered and established guidance is not yet behaviour. |
| Effects | No. | Observed, and related to what was sought. |

Two words are shared and mean different things. The model's
"principles" is a facet of Axioms & Fundamental Laws: core truths that
are discovered. Charter's **Principle** is "the foundational
intellectual proposition guiding reasoning and behaviour, expressing the
philosophy underpinning practices, techniques, paradigms and
ideologies".

**Decided** ([closeout decisions of 14 December 2026](./architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
"distinguish the independently existing intellectual proposition from an
actor's or organisation's adherence to it. Do not exclusively place
Principle among what is held in the sense-making model." So two things
are placed, not one. The proposition exists as intellectual material
whether or not anyone holds it. Adherence to it is what a group holds,
and sits with what the model calls Creeds. An earlier revision of this
page placed a Charter Principle only with what is held; that is
corrected.

And on Axiom (same decisions): "removal as a separate Charter concept
does not remove the ability to express or distinguish foundational
assumptions, adopted beliefs and propositions through intellectual
material." The model's line between what is "mutable, learned,
contextual" and what is "immutable, discovered, universal" can still be
drawn by an author in what they write
([foundational assumptions, without Axiom](../architecture/domain/knowledge-establishment-and-guidance.md#foundational-assumptions-without-axiom)).

## Not a component model

Read the diagram as a way of thinking, not as a structure to build:

- An element is a concept, not a service, a store or a record type.
- An arrow says what shapes what. It is not a message, a call, a data flow
  or a sequence of steps.
- "system" and "external system" in the legend are the notation's words, not
  software.
- Nothing here adds a field, a schema or an API to any component, or asks
  for one ([direction](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
  parts 1 and 2).

The commission of 11 December 2026 says the same of concepts generally:
"The introduction of a concept does not automatically require the
introduction of a corresponding software component or persistent entity."
([section 4](./architect-direction-2026-12-11-untangled-kitty.md#4-principal-conceptual-abstraction)).

## Reconstruction (editable)

> [!IMPORTANT]
> **Reconstruction.** An editable redrawing of the original, made for this
> page. It is not the Architect's model; the [original](#the-original) is.
> Labels and relationships are copied from the original; the layout, the
> styling and the bracketed legend marks are approximations. Correct this
> reconstruction against the original, never the other way round.

```mermaid
flowchart TB
    subgraph PD["Primary Drivers"]
        direction LR
        CC["<b>Current Context</b><br/>[actual]<br/>The circumstances, background, or setting that influence and shape the way ideas and behaviours are interpreted and enacted.<br/>| personal situation | internal | external |"]
        V["<b>Values</b><br/>[conceptual]<br/>mutable, learned, contextual<br/>Deeply held beliefs, reflecting what is considered important and worthwhile.<br/>| societal | organizational | personal |"]
        AX["<b>Axioms &amp; Fundamental Laws</b><br/>[absolute]<br/>immutable, discovered, universal<br/>Core principles or truths that form the foundation for reasoning and understanding.<br/>| principles | forces |"]
    end
    CR["<b>Creeds</b><br/>[conceptual]<br/>mutable, learned, contextual<br/>Formal statements of belief or tenets that people adhere to.<br/>| concepts | tenets |"]
    BH["<b>Behaviours</b><br/>[actual]<br/>mutable, learned, contextual<br/>Observable actions or reactions of individuals.<br/>| guidelines | practices | procedures |"]
    EF["<b>Effects</b><br/>[actual]<br/>The outcomes or consequences that result from specific actions, behaviours, or conditions within a given context."]

    V -- "reflected in" --> CR
    AX -- "reflected in" --> CR
    CR -- "drives" --> BH
    V -- "drive" --> BH
    CC -- "influence" --> BH
    AX -- "constrain" --> BH
    CC -- "drives" --> EF
    BH -- "influence" --> EF
    AX -- "determine" --> EF

    classDef system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class V,AX,CR,BH system
    class CC,EF external
    style PD fill:none,stroke-dasharray: 5 5
```

*Legend of the reconstruction:* blue, system; grey, external system;
dashed, boundary. The marks [conceptual], [actual] and [absolute] stand for
the original's icons.

## A derived model, as a candidate

> [!WARNING]
> **Candidate, subordinate to the original.** Not the Architect's model and
> not a decision. It is kept here only so that it can be found beside the
> model it derives from. Where it and the original differ, the original
> is right.

With the original, the Architect supplied a phone screenshot of a model
derived by [the Architect's delegate], captioned "Derived Charter
assessment model — candidate design, informed by the Architect's
sense-making meta model". The delegate's remark beside it reads, as far as
the screenshot shows it: "I would regard this as a subordinate model
explaining how Charter can assist judgement, rather than a replacement for
y[our model]". The Architect confirmed that this remark may be published
([PR #30](https://github.com/open-kitty/wayfinder/pull/30#issuecomment-7651891530)).
The screenshot is not committed. Its boxes, transcribed:

| Level | Box | Contents as shown |
|---|---|---|
| Inputs | Environmental forces | Circumstances · Enabling forces · Resisting forces |
| Inputs | Values | Desired qualities · Preferences · Trade-offs |
| Inputs | Artefact relationships | Dependencies · Complementarity · Tensions |
| Assessment | Informed assessment | Applicability · Suitability · Benefits · Costs |
| Uses | Establishment | What should we adopt? |
| Uses | Operational resolution | How should we proceed? |
| Bounded by | Established authority and obligations | (no further text) |

The screenshot draws the three inputs feeding the informed assessment,
which feeds establishment and operational resolution, both of which meet
established authority and obligations. The direction of the lines is this
page's reading of an image without arrowheads.

Read with the Architect's direction of the same day: Charter "shall not
contain an AI or reasoning component responsible for interpreting
environmental forces, determining practical suitability or exercising
judgement". In this candidate, the informed assessment is therefore made
by actors, with structured information from Charter, not by Charter
([Charter domain](../architecture/domain/charter-domain.md#a-deterministic-service-judgement-with-actors)).

## Sources

- The original diagram: supplied by the Architect on 12 December 2026 with
  the [direction of that day](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
  committed unchanged.
- The instruction to keep it, explain it, reconstruct it and make it
  discoverable: the same direction, part 1, "Preserve the source model".
- The derived candidate: the screenshot supplied in the same message,
  transcribed above; the image is kept on the dispatching session's working
  branch (wayfinder `claude/confident-sagan-5q30br` at `bfcd55e`,
  `dispatch/assets/`).
