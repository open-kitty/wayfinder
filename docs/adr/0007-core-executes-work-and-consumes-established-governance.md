---
title: "ADR-0007: Core executes work and consumes established governance"
description: "Core interprets, executes and coordinates work; Mission Types are not intrinsically Core's; one executor serves governed and ungoverned projects; one product line."
doc_status: active
updated: 2026-12-16T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-16T22:51:00Z
type: ADR
kind: ADR
tags: [core, charter, open-packs, mission-type, governance, release, authority]
related:
  - ref: context/architect-acceptance-2026-12-16-adr-0007
    note: The Architect's acceptance, with the two places the instruction was given.
  - ref: context/architect-direction-2026-12-16-saving-grace-sg6
    note: Source record for the decisions as [the Architect] now states them. Relayed by a dispatching session; the operator confirmed the work, not the text, in the recording session.
  - ref: context/delegate-response-2026-12-16-saving-grace-sg6
    note: "[the Architect's delegate]'s endorsement of the direction, confirmations of D-1, D-1a, D-3 and D-10, two qualifications and the glossary instruction. Relayed. Not the Architect's approval."
  - ref: context/architect-closeout-2026-12-16-bring-down-the-house
    note: Source record naming D-1, D-1a, D-3 and D-10 as agreed direction. Typed to the recording session.
  - ref: context/architect-correction-2026-12-16-bring-down-the-house-d1
    note: Source record for the correction to D-1. Typed to the recording session.
  - ref: context/architect-direction-2026-12-16-bring-down-the-house-extension
    note: Source record for D-3 and D-10 as first worded. Relayed.
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
---

# ADR-0007: Core executes work and consumes established governance

## Status

Accepted on 2026-12-16 by the Architect, `@stijn-dejongh` (`human:stijn-dejongh`),
holder of the role per [`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS).

The Architect gave the acceptance in these words, to the agent session
preparing [open-kitty/wayfinder#63](https://github.com/open-kitty/wayfinder/pull/63),
in answer to its question whether ADR-0007 is accepted and the marker
should be entered: "Yes, ADR-0007 is accepted, enter the marker". A
dispatching session had first reported that the Architect wrote "0007
accepted" in its own session; the preparing session did not act on that
report and asked directly
([record](../context/architect-acceptance-2026-12-16-adr-0007.md)). The
marker was entered by the agent session on that instruction.
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2
asks that a marker be authored or explicitly confirmed by the Architect in
the pull request that introduces it; that confirmation is requested in
pull request 63 and is not recorded here until it is given.

**What is accepted, and what is not.** The acceptance is of this record:
the architectural direction of Decision sections 1 to 5 and the reading of
the accepted records in section 7. It does not establish that any
implementation is complete, that the release conditions are met, or that
stable 4.0.0 embodies the replacement. The implementation decisions of
section 6 are accepted as recorded decisions of Operation Saving Grace,
not as architectural invariants. The Evidence section stays evidence.

**Endorsed beforehand by [the Architect's delegate]** on 16 December 2026: "I accept
the architectural direction as reported" ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 1),
with the same qualification: the endorsement "does not establish that the
implementation is complete or that the six outstanding release conditions
have been fulfilled". Under ADR-0001 §3 that endorsement did not itself
confer authority; the Architect's act above does.

**Whose statements these are.** The response asks that three voices stay
distinct, and the record keeps them so:

| Voice | What it contributes here | Source |
|---|---|---|
| [The Architect]'s authorisations | The commission for the research, its extension and closeout, and the commission for this reconciliation; D-1a in [the Architect]'s words; the intended release direction | The [extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md), [correction](../context/architect-correction-2026-12-16-bring-down-the-house-d1.md), [closeout](../context/architect-closeout-2026-12-16-bring-down-the-house.md) and [SG-6 commission](../context/architect-direction-2026-12-16-saving-grace-sg6.md) |
| [the Architect's delegate]'s statements | Endorsement of the direction; confirmation of D-1, D-1a, D-3 and D-10 in its own words; the two architectural principles of section 5 and their separation from implementation; the glossary treatment; the reading of ADR-0004 A4 as appropriate | The [response](../context/delegate-response-2026-12-16-saving-grace-sg6.md) |
| The research session's interpretations | The evidence, the reading of ADR-0004 A4 as first proposed, the release conditions as a list, the consequences and risks | The research record; marked as evidence or proposal where they appear |

> Note, 17 December 2026: D-1b, listed under
> [Not decided here](#not-decided-here), has since been decided by the
> [rulings of 17 December 2026](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md):
> the Work Package lifecycle is executable authored material that
> operational coordination interprets. It is not decided by this record,
> and the list below is left as written. Sections 1 and 2 are read with
> the [agreed design of the same day](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
> which places the interpreting and executing of transitions with
> operational coordination and their recording with Events. This note is
> a pointer added on the Architect's instruction; the record's text is
> unchanged.

> Note, 21 December 2026: read with the Keystone dispositions confirmed
> as the Architect's direction ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)):
> - **Section 3 and D-3a** with D7: with no provider established,
>   operation is "ordinary ungoverned operation"; an established provider
>   that is unavailable is reported, never treated as absent; an
>   operation that needs the unavailable input is refused "under current
>   integration semantics", and unrelated and recovery operations stay
>   usable. A recorded executable definition may permit progression
>   without a fresh call to Charter where no applicable obligation
>   requires one. Richer continuation policy is deferred.
> - **Section 1** with D8: Core is to become a
>   non-preconfigured executor of supplied definitions, judging only the
>   definition's declared completion conditions; the realisation is
>   assessed after Saving Grace and is not a 4.0.0 condition
>   ([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)).
> - **Release condition 1** with D1: a qualified, released Charter release
>   candidate may satisfy the present Core release journey.
> - **Release condition 4** with D9: in direction, ordinary registration
>   and activation of conforming, independently authored project material
>   meets it once qualified within the existing governed journey; no
>   synthesiser, special project-pack form or migration is a prerequisite.
>
> This note is a pointer added on the Architect's instruction; the
> record's text, its release conditions and their states are unchanged.

> Note, 21 December 2026, later: read with the rulings on definition
> continuity, execution trust and API semantics, confirmed as the
> Architect's direction ([source record](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)):
> - **Section 5**, "must remain distinguishable", with section 2 of the
>   rulings: running work is also ordinarily *interpreted* against its
>   recorded definition and referenced lifecycles, and an authorised
>   decision may move it to another with integrity preserved. This
>   answers what section 5 left open; it supersedes nothing
>   ([work in flight](../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)).
> - **Section 3** with section 4 of the rulings: a partial resolution
>   from an established provider is a condition of its own, reported
>   truthfully, and continuing under `report` is not evidence of
>   adherence ([incomplete resolution](../architecture/logical-architecture.md#incomplete-resolution)).
>
> This note is a pointer, prepared under the Operator's commission of the
> same day ([record](../context/architect-commission-2026-12-21-wayfinder-reconciliation.md))
> and authorised by the Architect in the landing session of pull request
> 126 on 21 December 2026; the record's text, its release conditions and
> their states are unchanged.

**Editorial corrections.** Recorded as the Architect's
[rulings](../context/architect-rulings-2026-11-29.md) of 2026-11-29,
section 1, require. No decision text changed.

| Date | Correction | Where |
|---|---|---|
| 2026-12-17 | A pointer note added to Status: D-1b has since been decided elsewhere, and sections 1 and 2 are read with the agreed design of 17 December 2026. Both source records reached the recording session by relay and were confirmed there by the operator, as each states. The note's wording was drafted by the agent session preparing [open-kitty/wayfinder#71](https://github.com/open-kitty/wayfinder/pull/71), and the note awaits the Architect's review in that pull request. No decision text changed. | On the Architect's instruction, given to the agent session preparing [open-kitty/wayfinder#71](https://github.com/open-kitty/wayfinder/pull/71) on 17 December 2026 in these words: "add the pointer notes to ADR-0007 and ADR-0004" |
| 2026-12-21 | A pointer note added to Status: section 3 and D-3a read with Keystone D7, section 1 with D8, release condition 1 with D1 and condition 4 with D9. No decision text changed. | On the Architect's instruction given first-hand to the reconciliation session on 21 December 2026 ([answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md), answer 2) |
| 2026-12-21 | A second pointer note added to Status: section 5 read with section 2 of the rulings on definition continuity, section 3 with their section 4. No decision text changed. | Under the Operator's [commission of 21 December 2026](../context/architect-commission-2026-12-21-wayfinder-reconciliation.md), step 3, as relayed; authorised by the Architect in the landing session of pull request 126, 21 December 2026 |

**History of this proposal.**

| Date | Change | Source |
|---|---|---|
| 2026-12-16 | First proposed, with D-1 as corrected, D-3 and D-10 | The [extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md) and the [correction](../context/architect-correction-2026-12-16-bring-down-the-house-d1.md) |
| 2026-12-16 | D-1a added in the research record's wording, marked as awaiting confirmation; agreed direction separated from outstanding decisions | The [closeout](../context/architect-closeout-2026-12-16-bring-down-the-house.md) |
| 2026-12-16 | D-1a replaced by [the Architect]'s wording; the persisted definition and D-2 added; D-10 restated; ADR-0004 A4 reconciled; the four kinds of statement separated | The [SG-6 commission](../context/architect-direction-2026-12-16-saving-grace-sg6.md), as relayed |
| 2026-12-16 | Accepted by the Architect; the marker entered on the Architect's instruction. No decision text changed with it | The [acceptance record](../context/architect-acceptance-2026-12-16-adr-0007.md) |
| 2026-12-16 | [the Architect's delegate]'s endorsement and confirmations recorded; two architectural principles separated from the implementation decisions they had been filed with; glossary entries for Legacy and Successor updated in the same pull request | [the Architect's delegate]'s [response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), as relayed |

## Context

Core carries its own governance machinery: a Python package of about
65,000 lines that resolves, activates, compiles and renders governance,
with about 20,000 more lines around it. The Charter service is the
intended authority for the same responsibilities
([ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
A1, [ADR-0006](./0006-component-contracts-and-semantic-authority.md) §3).
The closeout of 14 December set the first increment (establish in
Charter, consult from Charter, deliver to operational consumers), required
one unambiguous provider per project, and left adoption of Charter as a
product dependency to a later decision.

[Operation Bring Down the House](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/README.md)
then ran the removal and the Charter-enabled alternative. The research was
accepted as a foundation for Operation Saving Grace, which carries the
capability replacement forward. This record is the architectural
reconciliation that operation asks of Wayfinder.

The record keeps four kinds of statement apart, because the commission
asks for it and because they have different authority:

| Kind | Where in this record | Authority |
|---|---|---|
| Architectural direction | Decision, sections 1 to 5 | Accepted with this record |
| Implementation decisions | Decision, section 6 | Design choices the direction implies or that were stated with it. They bind implementation, not architecture, and belong to Operation Saving Grace to realise |
| Experimental findings | Evidence | What was observed, at stated revisions, with stated limits. Evidence, never intended architecture |
| Outstanding release conditions | Release conditions | What has to be true before a release embodies the direction. Not decided here |

## Decision

### 1. Core's responsibility (D-1)

> Mission Types are not intrinsically Core's responsibility. Core's
> responsibility is the operational interpretation, execution and
> coordination of work.

(The [correction](../context/architect-correction-2026-12-16-bring-down-the-house-d1.md),
verbatim.)

Five responsibilities are distinguished, and assets are allocated by them,
not by where a module sits or by what Core consumes, distributes or
requires today:

1. Authored Mission Type definitions and reusable process material.
2. Offering, discovery and distribution of that material.
3. Establishment, selection and contextual applicability.
4. Operational interpretation and execution.
5. Native delivery of relevant material to actors and harnesses.

The correction gives Core the fourth. This record adds the fifth as
well, on the strength of D-3's "Core delivers applicable guidance through
native mechanisms". "Relocation may be a useful
evolutionary intervention, but it is not evidence of correct architectural
allocation."

*[the Architect's delegate] confirms ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 2):* "Core is
responsible for operational interpretation, execution and coordination. It
does not thereby acquire responsibility for authoring, offering,
distributing, composing or establishing Mission Types."

### 2. Where a Mission Type definition comes from (D-1a)

One executor serves governed and ungoverned projects. What differs is the
source of the definition it runs.

> An ungoverned project can explicitly supply executable Mission Type
> definitions. A definition that is present and valid is available.
> Duplicate identifiers must produce an intelligible refusal rather than
> implicit precedence. No organisational layering, project-over-installation
> overrides, or embedded offering-resolution machinery. A governed project
> obtains its applicable definition through Charter. It must not silently
> fall back to local definitions.

(Offered as [the Architect]'s own words in the
[SG-6 record](../context/architect-direction-2026-12-16-saving-grace-sg6.md),
section 3. Relayed.)

*[the Architect's delegate] confirms ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 2):* "Governed and
ungoverned operation share an executor. Governed operation obtains
applicable executable definitions through Charter. Ungoverned operation
consumes explicitly supplied executable definitions without requiring
Charter."

Read as architecture (the research session's reading of the two
statements above):

- **Ungoverned.** Supply is explicit. Availability is presence plus
  validity. Core does not choose between two definitions of one
  identifier: it refuses, and says why.
- **Governed.** Charter puts the applicable definition in force. Core does
  not substitute a local one when Charter cannot be asked; that case is
  section 3's.
- **Excluded from Core in both cases:** layering, precedence between
  installation and project, and any resolution of an offering.

This replaces the wording this record first carried for D-1a, which was
the research record's ("pack material present in the installation or
project, read directly … what is present is what is available"). The
replaced wording was silent on duplicates and on fallback, and its
"installation or project" invited the precedence [the Architect]'s wording
rules out.

### 3. Governance provider availability (D-3)

| Situation | Intended behaviour |
|---|---|
| No provider established | Core operates normally without external governance. Absence is ordinary. |
| Established provider responds | Core delivers applicable guidance through native mechanisms. |
| Established provider unavailable | Core reports unavailability intelligibly. Whether an operation continues or refuses depends on the applicable obligation and on the operation. |

Unavailability is never silently read as absence. An unavailable provider
does not prevent unrelated operations, and there are no blanket gates. No
shadow resolver, no internal fallback governance engine, no compulsory
external governance, no unnecessary central mediation.

(The [extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md),
D-3, and its restatement in the
[SG-6 record](../context/architect-direction-2026-12-16-saving-grace-sg6.md),
section 1.)

*[the Architect's delegate] confirms ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 2):* "Provider absence
and provider unavailability are distinct conditions. Continuation or
refusal depends upon the applicable obligation and operation. No blanket
gates. No shadow governance authority."

### 4. One evolving product line (D-10)

There is one evolving product line, developed on ordinary topic branches,
with coherent capability replacement and no long-lived successor branch.
RC9 is its baseline. The intended direction is for stable 4.0.0 to embody
the replacement, subject to implementation, integration and qualification.
Charter keeps its independent utility: inclusion in the product
composition does not imply compulsory use or central mediation.

(The [extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md),
D-10, and the
[SG-6 record](../context/architect-direction-2026-12-16-saving-grace-sg6.md),
section 1.)

*[the Architect's delegate] confirms ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 2):* "Capability
replacement proceeds through one evolving product line. RC9 provides the
qualified remediation baseline. Stable 4.0.0 is intended to incorporate
the replacement, subject to implementation and release qualification."

"Intended direction" is the weight the sources give it. That stable 4.0.0
embodies the replacement is not decided here; the conditions are below.

### 5. Two principles that the implementation decisions serve

The first version of this reconciliation filed the recorded Mission
definition and the retirement of the bundled pack as implementation
decisions only. [the Architect's delegate]'s [response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 3, found that
"broadly correct, with two qualifications": each rests on an
architectural principle that is not the mechanism. The principles are
[the Architect's delegate]'s words.

**The consumed definition stays distinguishable from later governance.**

> The identity, revision and provenance of the executable definition
> consumed by an undertaking must remain distinguishable from subsequently
> applicable governance.

"The recording mechanism is not itself an architectural invariant. Another
realisation could preserve the same guarantee. Nor does recording the
definition make Core its authoritative publisher."

**Consuming or distributing is not owning.**

> Core does not own governance material or its establishment merely
> because it consumes or distributes that material. A convenient product
> distribution is not an architectural ownership boundary.

"We are eliminating misplaced responsibility, not establishing a
prohibition against convenient installation."

### 6. Implementation decisions stated with the direction

These came with the direction and constrain how it is realised. They are
recorded so that they are not mistaken for architecture, and so that they
are not lost. Each names the principle it serves.

| | Decision | Source | Serves | Why it is not architecture |
|---|---|---|---|---|
| I-1 | "Record the consumed executable definition at Mission creation and use that recorded input for subsequent operational interpretation." It is not a cache of Charter's answer; current guidance and applicability remain separate | [the Architect's delegate]'s [response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 3; first stated in the [SG-6 record](../context/architect-direction-2026-12-16-saving-grace-sg6.md), section 4 | Section 5, first principle; section 3 | "Another realisation could preserve the same guarantee." |
| I-2 | "Retire the incumbent built-in governance pack from Core's distribution as part of Saving Grace, with appropriate provisioning arrangements for independently authored material." (D-2.) "This does not prohibit a convenient product distribution from provisioning compatible packs alongside Core." | The same | Section 5, second principle; section 1 | A choice about one distribution. The principle forbids misplaced ownership, not co-installation |
| I-3 | A duplicate identifier among supplied definitions is refused with an intelligible message | Section 2 | Section 2 | The refusal is architecture; its form is the implementer's |

Everything else about realisation (the executor's input boundary, how a
project states that it is governed, how the client reaches Core's
distribution, the order of work) is Operation Saving Grace's and is not
recorded here.

### 7. How the accepted records read with this direction

No accepted record's text changes. Each keeps its provenance. The table
says how each provision is read on acceptance of this record.
[the Architect's delegate]'s [response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 1: "The interpretation of
ADR-0004 A4 is appropriate. Preserve the historical decision and its
original context. Do not retrospectively rewrite it to accommodate our
subsequent direction."

| Record and provision | Reading | Standing |
|---|---|---|
| ADR-0004 A1: "Core is the adapting consumer of the intended Charter … contracts" | Unchanged. Sections 1 to 3 say what consuming means: Core asks, Charter answers, and Core holds no governance model of its own | Stands |
| ADR-0004 A3: the existing Core implementation "is not an architectural commitment" | Unchanged, and applied: the incumbent governance machinery is not a commitment | Stands |
| ADR-0004 A4, first sentence: "No additional service integration is to be introduced into Legacy merely to satisfy the successor architecture." | A4 was written when Legacy (the 4.0 release line of the existing implementation) and the successor were two tracks. It protected a release in qualification from integration added *merely* to satisfy an architecture it was not built to. Under section 4 there is one product line, and the capability replacement is that line's own direction, not an addition made to satisfy another track's. **A4 does not constrain the replacement on the single line.** What survives of it: nothing is integrated into the RC9 baseline for architecture's sake alone, and the baseline's qualification is not reopened by this record | **Stands as qualified** |
| ADR-0004 A4, second paragraph: "Charter and Open Packs are not required to maintain compatibility with the rc9 distribution." | Unchanged. It is why a release that embodies the replacement needs a Charter release that reads the packs it ships with (Release conditions) | Stands |
| ADR-0004 A4, third paragraph: "Legacy qualification remains a separate undertaking." "Respect the approved release scope and component boundaries." | Unchanged for the RC9 baseline. Qualification of a release that embodies the replacement is the "qualification" of section 4, and is not the Legacy qualification A4 names | Stands |
| ADR-0006 §3: "Intended authority is not operational authority" | Unchanged. A project that names a provider is where the transition of authority becomes explicit, project by project | Stands |
| The closeout of 14 December: adoption of Charter as a product dependency "remains an explicit subsequent Architect decision" | Section 4 gives the intended direction. The adoption decision itself is the release decision below, still pending | Stands |
| The closeout of 14 December: "each project must have an unambiguous authoritative governance provider" | Sections 2 and 3 are its realisation: governed or ungoverned, never both, and no silent fallback between them | Stands |

**Superseded readings, named.** One, and only this: ADR-0004 A4 read as
forbidding Charter integration on the product line that releases 4.0.0.
A4 does not state it. It is named because the terms "Legacy" and
"Successor" could carry it there once the two tracks are one.

**Terms affected.** The glossary defined Legacy as "the 4.0 release line
of the existing implementation" and Successor as "developed on a separate
track from Legacy". Section 4 ends the separate track. On [the Architect's delegate]'s
instruction ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md), section 4: "Update it") the two entries are
updated in the same pull request, in the treatment the response suggests.
They stay intelligible as historical terms, and neither "denotes a
mandatory branch, repository, deployment or independently maintained
release track". Earlier records that use the terms are not edited:
"Preserve historical usage where it explains earlier decisions." The
glossary is a draft page; the change is the Architect's to confirm with
the rest.

**A pointer on ADR-0004.** A pointer note to this record is added to
ADR-0004's Status in the same pull request, in the form of its earlier
pointers. It changes no decision text.

## Evidence

What was observed, and what it does and does not support. All of it is in
the research record, at Core `8d34df67`, Charter `main` at `7c0ff2f`
(a source build) and release `service-v0.1.0-rc.3`, Open Packs `69df85c`.
It is evidence, not architecture.

| Finding | Supports | Limit |
|---|---|---|
| With the governance machinery deleted and no Charter service, a Mission runs from `init` to a consolidated change: 16 of 19 journey steps on two topologies, 19 on unmodified Core | Section 1: coordination does not depend on the machinery | One work package, a fresh project. Core still read its definitions from its pinned pack |
| With First Contact's adapter and about 100 lines of integration, the same journey runs with Charter's answer in the prompts | Section 3, second row | A source build of Charter. No agent consumed the output |
| No provider, provider answering and provider unreachable gave three distinguishable outcomes; refusal touched only the commands that hand work to a performer | Section 3 | One statement per project was tried for "continue or refuse". Whether that is fine-grained enough is open |
| A refusal raised while the prompt was built left a work package already claimed | Section 3: the question is asked before the transition | Observed once |
| Open Packs authors Mission Types in a format Core's reader cannot read; Charter serves it | Sections 1 and 2: the reader Core has is not the executor's input | The executor was not fed from Charter or from current Open Packs |
| Of about 7,500 retained lines, about 15% read as executor input, about 62% as offering, acquisition, composition and establishment | Section 1 | Judgement applied to whole files |
| Core's prompt paths catch every governance failure and proceed | Section 3 describes new behaviour, not preserved behaviour | Read and run on the paths exercised |
| The latest Charter release cannot read current Open Packs or Core's pinned pack | Release conditions | Demonstrated on one release |

## Release conditions

Outstanding. None is decided by this record, and the release decision is
[the Architect]'s.

| Condition | Whose | State |
|---|---|---|
| A Charter release that reads the packs it is released with, with a contract version that identifies its contract | Charter | Not met. The research found none |
| Core's executor running the lifecycle journey on Mission Types as they are authored now, from an explicitly supplied definition and from Charter | Core | Not met. The adapter is unwritten |
| A governed project taken through a Mission end to end, with a performer consuming what is delivered | Core and Charter | Not met. No performer has been governed through this path |
| A route for a project's own governance material into Charter | Charter and Core | Not met. Core's project-local pack was refused at registration |
| Qualification of the result against governed and ungoverned consumer journeys | The release owner | Not started |
| The decision that stable 4.0.0 embodies the replacement | [The Architect] | Pending the above |

## Consequences

### Positive

- One statement of what Core is for in this area, against which retained
  code can be judged.
- "Core useful without Charter" and "governance is Charter's" stop pulling
  against each other: the executor is one, and the source of its input
  differs.
- A governed project can tell a broken provider from an absent one, and
  cannot drift onto local definitions unnoticed.
- The Legacy restriction no longer has to be argued around each time the
  replacement touches the release line.

### Negative

- Core's executor needs an input boundary and an adapter from the authored
  format. Neither exists.
- Core's distribution stops carrying material it has always carried. An
  ungoverned project has to be given, or has to supply, a definition
  before it can run a Mission.
- A governed Core takes a runtime dependency on a service it does not
  start.
- Explicit refusal on duplicates and no fallback will surface
  misconfigurations that layering used to hide.

### Risks

- **The supplied-definition reader grows back into an offering.** Section
  2 forbids layering and precedence; pressure to add "just one override"
  will come from the first project that wants it.
- **The recorded input is mistaken for a cache.** I-1 says it is not. If a
  Mission's recorded definition is ever used to answer what applies today,
  section 3 is broken.
- **The release direction outruns the release conditions.** The direction
  names 4.0.0; four of six conditions depend on work not yet begun.
- **Proportionate delivery** of guidance is a principle with no
  demonstrated realisation.

## Not decided here

- The release decision and its conditions. The endorsement "does not
  establish that the implementation is complete or that the six
  outstanding release conditions have been fulfilled".
- The open decisions of the research record, section 7: D-1b (whether the
  work-package lifecycle is Core's code or authored material), D-3a
  (whether continue-or-refuse is stated per project or per operation), D-4
  to D-9 and D-11.

## Alternatives considered

### Core owns process definition (the first D-1)

Proposed by the research session on the strength of the removal
experiment and rejected by the correction: the experiment shows the
machinery separates from governance, not that Core should own it.

### An ungoverned Core reads whatever pack material is present, installation or project

The research record's wording for D-1a, replaced in section 2. It did not
say what happens when two definitions share an identifier, and "or"
between installation and project is the start of a precedence rule.

### With no provider, Core executes nothing, or its own minimal workflow

The first makes coordinating a Mission require a provider, which narrows
"independently useful" to Core's work-package, lane, review and
consolidation machinery. The second gives Core a second representation of
process, however small.

### A governed Core falls back to local definitions when Charter is unavailable

Convenient, and it turns unavailability into absence by another route.
Excluded by sections 2 and 3.

### Refuse every command when an established provider is unavailable

Simple, and contradicts "no blanket gates". The experiment shows only the
hand-offs need to ask.

### Keep a resolver in Core as a fallback

A second governance authority, excluded by the commission, the extension
and Charter's ADR-0011.

### Amend ADR-0004 A4 instead of reading it

Changing an accepted record's text loses what it meant when it was
accepted. The pattern of
[ADR-0006](./0006-component-contracts-and-semantic-authority.md) §4 is
followed: the text stands, the reading is stated, and the one superseded
reading is named.

## References

- [Operation Bring Down the House, findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/findings.md)
  and [extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md).
- Charter ADR-0011, ADR-0084, ADR-0086, ADR-0088, in
  `open-kitty/spec-kitty-charter` at `7c0ff2f`: evidence of Charter's own
  decisions, not Wayfinder architecture.
