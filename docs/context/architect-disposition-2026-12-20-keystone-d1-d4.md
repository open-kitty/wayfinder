---
title: "Operation Keystone: dispositions D1 to D4 of 20 December 2026, as relayed"
description: 'The commission of 2026-12-20 headed "Source: Operator and K4 architectural deliberations", recording four agreed decisions on Charter (contract authority, activation and consultation, a pack is a pack, resource addressing) and commissioning their reconciliation, as relayed.'
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [rulings, source-record, disposition, keystone, charter, contract, activation, packs, addressing]
authors:
  - The Operator
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-20-forward-bearings
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - plans/open-decisions
---

# Operation Keystone: dispositions D1 to D4 of 20 December 2026, as relayed

> [!NOTE]
> **Source record.** "Operation Keystone — Architectural dispositions
> D1–D4", dated 20 December 2026, with the lines "Source: Operator and K4
> architectural deliberations" and "Status: Agreed architectural
> direction; repository reconciliation pending". As the Cloud Kitty Root
> Dispatcher reports it, the Operator and Architect gave it verbatim in
> the dispatcher's session (`session_019C2Tk4FVcpEaNNTZmcgAVV`) on
> 20 December 2026. The dispatcher relayed it verbatim, by session
> message, to the session that wrote the reconciliation research
> (`session_019C2Tk3MFcaynHuHFhGvRVF`), which recorded it here. That
> session did not receive it first-hand.
>
> The text below is the relayed text, unchanged, kept as written in a
> literal block. It hashes to SHA-256
> `c8063af96d2f35a50325fe6ff1228619b5a7a883c3578d14c59a9030ae714e72`
> (UTF-8, one trailing newline, the text inside the block). That hash
> has not been compared with a copy held by the dispatcher.
>
> **Standing.** The text calls its four decisions "agreed architectural
> direction" and commissions a squad to "challenge, refine and
> reconcile their implications". Under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2 the Architect's stated direction applies from the moment it is
> given; it accepts no decision record and ratifies no page. Under the
> [glossary](./glossary.md#responsibility-and-authority), the Operator's
> position confers no architectural authority by itself; the record is
> attributed as relayed, to the Operator and Architect. In Wayfinder's
> own prose "K4" reads "[the Architect's delegate]"; the relayed text is
> unchanged. It is not confirmed in a public record, and it is not edited
> to track later decisions.
>
> **What it bears on in Wayfinder.** The
> [research and reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md)
> it commissioned maps each decision onto Wayfinder's records, Charter,
> Core and Open Packs. The
> [open-decisions](../plans/open-decisions.md#the-contracts-core-adapts-to)
> entry "The contracts Core adapts to" is the register entry D1 bears on
> most directly. The research source it names is Charter's
> [Operation Keystone assessment](https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md)
> (evidence, at `64f2002`). Charter's records are not Wayfinder's to
> change.

<!-- disposition: begin -->
```text
# Operation Keystone — Architectural dispositions D1–D4

Date: 20 December 2026
Source: Operator and K4 architectural deliberations
Status: Agreed architectural direction; repository reconciliation pending

## 1. Commission

Record the following four architectural decisions in Wayfinder and commission a lightweight architecture squad to challenge, refine and reconcile their implications.

The objective is to establish a coherent direction for Charter, not to produce another collection of disconnected implementation fixes.

Consult the current Wayfinder reference material, Operation Keystone, the applicable Charter ADRs, published contracts and relevant Open Packs material.

Primary research source:
https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md

Use the established operational instruments, specialist profiles and adversarial squad procedure. Commission performers by reference rather than reproducing their operating guidance.

## 2. D1 — Architectural and technical contract authority

### Decision

Wayfinder describes the intended architecture, domain responsibilities, semantics and collaboration contracts.

Charter owns, maintains and publishes its technical contract.

Core and other consumers adapt to the supported, published Charter contract. Core may consume it through a generated client.

Where Charter's technical contract fails to represent its intended responsibilities, remediate Charter rather than introduce compensatory machinery in Core.

There is no requirement for another canonical schema repository or central contract-management system.

### Rationale

The published contract is authoritative for interaction with a particular release. This does not make every historical contract decision an immutable architectural commitment.

A discrepancy between intended architecture and implementation is a reason to investigate and correct the discrepancy, not an obligation to preserve both interpretations indefinitely.

The Operator explicitly favours just-enough upfront design. Further design requirements should emerge from misaligned integration seams, unfulfilled use cases and incomplete user journeys.

Do not attempt to theoretically complete the entire ecosystem before qualifying its actual operation.

## 3. D2 — Activation and contextual consultation

### Decision

Charter needs awareness of context. It does not need to own or model the external context in which its governance is applied.

An activation identifies an established governance arrangement.

Different projects may have distinct activation identifiers while drawing upon the same available governance offerings.

Consumers consult Charter using the relevant activation identifier and contextual information about the work they are performing.

Examples of contextual information include:

- Documentation, implementation, testing or research.
- Java, Python, Angular or another relevant technology.
- The activity, purpose, role or circumstances of the work.

These are illustrative contextual dimensions, not a prescribed universal context schema.

Consultation determines applicable guidance within the established governance arrangement. It does not implicitly modify that arrangement.

### Rationale

Establishment, activation, applicability and consultation have distinct meanings. These distinctions do not necessarily warrant separate services, commands, persistence stages or aggregate roots.

Charter should not acquire a project-management model, organisational hierarchy or undertaking inventory merely to understand the context of a consultation.

The systems possessing that information can provide it.

The previously agreed distinction between availability and adoption also applies: making material available does not establish its use within an activation.

Future organisational capabilities may support propagation of authority and governance arrangements. They are not prerequisites for this design.

## 4. D3 — A pack is a pack

### Decision

The designations built-in, organisational and personal pack are historical artefacts of the CLI-bundled distribution architecture.

They do not represent meaningful distinctions in pack semantics.

A pack is a pack.

Such classifications may be retained as descriptive labels if useful, but must not intrinsically determine:

- Mutability.
- Ownership.
- Authority.
- Access permissions.
- Registration behaviour.
- Precedence.
- Governance resolution.
- Eligibility for activation.

Origin, provenance, ownership, mutability, authorisation and provisioning lifecycle are separate concerns.

An authorised provisioning operation may legitimately install, replace or retire a pack whose ordinary consumer operations are read-only.

### Rationale

The built-in designation formerly distinguished material bundled with the CLI from material subsequently supplied by organisations or users.

In the intended architecture, Charter accepts and distributes pack content independently of Core.

The original distribution distinction therefore no longer warrants a corresponding domain distinction.

Preserve meaningful mutability and authority guarantees. Do not preserve a historical classification system merely because existing validators, schemas and tests refer to it.

Investigate retirement of the classification-dependent machinery.

Reconcile Charter ADR-0065 D3, #773 and #818 accordingly.

This decision does not commission a new permissions framework, provisioning subsystem or additional storage enforcement layer.

## 5. D4 — Resource addressing and consumer interaction

### Decision

Charter follows a resource-oriented REST design.

Each independently retrievable aggregate root or resource has an unambiguous canonical address within its scope and a defined representation.

Finer-grained artefacts may be discovered and retrieved through their containing resources and pack identifiers, supporting iterative deepening.

Where useful, distinguish authored resources from their effective or resolved representations.

The Operator favours `/meta` as a conventional suffix for retrieving resource metadata separately from substantive content.

This is an available convention, not a requirement to furnish every resource with a metadata endpoint.

The published API contract describes the available resources, operations and representations.

Hypermedia and generated clients are complementary:

- Hypermedia supports discovery and navigation.
- Generated clients provide convenient access to known capabilities.
- Direct HTTP consumers remain legitimate consumers.

Neither hypermedia traversal nor generated clients are compulsory. Neither constitutes a competing authoritative contract.

### Illustrative resource addressing

The following paths illustrate the intended approach. They are not ratified endpoint names or prescribed DTO shapes.

- `/packs/{id}`
- `/packs/{id}/meta`
- `/packs/{id}/procedures/{slug}`
- `/activations/{id}`
- `/activations/{id}/mission-types/{slug}`

The actual addressing design should follow the domain semantics and consumer journeys.

### Rationale

A generic resource operation must not overlap a resource-specific operation in a manner that produces ambiguous addressing, incompatible representations or generated-client failures.

Do not introduce a universal DTO, artificial taxonomy restrictions or additional compatibility layers to preserve an unnecessary overlapping operation.

Keystone reports twelve route collisions. Investigate their common cause rather than treating each instance as an unrelated defect.

Likewise, investigate overlapping consultation operations before preserving or extending both.

Charter is an independently useful service, not an extension of the Spec Kitty CLI.

Its consumers may include:

- Spec Kitty Core.
- Human-facing administration and establishment interfaces.
- Agent harnesses.
- MCP interfaces.
- Community-built applications.
- Other independently developed integrations.

Reconcile Charter #796, the applicable addressing ADRs and Keystone findings K4 and K7.

## 6. Architecture squad

Select appropriate existing specialist profiles and include a genuinely opposed analytical lens.

The following perspectives are suggested:

### Domain architecture

Assess the coherence of D1–D4 against the wider intended architecture.

In particular, challenge unnecessary aggregate roots, classifications, ownership assumptions and dependencies between domains.

### Contract and consumer architecture

Investigate whether the current Charter contract supports the intended consumer journeys.

Identify addressing collisions, duplicated capabilities, representation ambiguities and dependencies on incumbent Core semantics.

### Provisioning and information stewardship

Investigate what meaningful guarantees depend on current pack classifications.

Distinguish those guarantees from the historical mechanism used to provide them.

Identify what can be removed rather than replaced.

### Opposed review

Challenge the decisions themselves.

Identify plausible counterexamples, lost capabilities, overlooked invariants and user journeys that would become impossible or unreasonably difficult.

Do not treat the exercise as obtaining unanimous endorsement.

Substantiate consequential findings from the actual sources. Do not discount a review merely because the reviewer shares a model family with another performer.

## 7. Qualification through representative journeys

Use concrete journeys to assess whether the combined decisions are coherent.

Suggested examples:

1. Register and apply published governance material to a project.
2. Establish two separate activations using shared offerings.
3. Retrieve different applicable guidance for documentation and implementation work under the same activation.
4. Discover a pack, inspect its metadata and retrieve a particular artefact.
5. Retrieve effective governance directly from an independent consumer without requiring Core.
6. Replace a read-only published offering through authorised provisioning without implicitly adopting its revision.
7. Consume a newly published Charter contract without introducing compensatory domain machinery in Core.

These are analytical examples, not additional release gates or a commission to implement every scenario immediately.

## 8. Expected return

Prepare one coherent Wayfinder contribution containing:

- The Operator's agreed decisions and rationale.
- The squad's findings, counterarguments and proposed refinements.
- Relevant contradictions in existing architectural records.
- Consequences for Charter, Core and Open Packs.
- Candidates for machinery retirement.
- Genuine missing capabilities or guarantees.
- Remaining questions requiring architectural judgement.
- A proposed reconciliation sequence grounded in existing work.

Reuse existing research and decision records. Preserve historical decisions and qualify or supersede them explicitly where appropriate.

Distinguish agreed architectural direction from candidate technical realisations.

The squad may recommend reconsideration of a decision, but must not silently replace it with its preferred interpretation.

## 9. Scope and sequencing

This commission concerns architectural research and reconciliation.

It does not authorise:

- New production functionality.
- A universal DTO or context model.
- A new compatibility framework.
- Additional enforcement machinery without an established invariant.
- Reintroduction of responsibilities being retired by Saving Grace.
- Additional prerequisites for the Core 4.0.0 release.

The established 4.0.0 qualification direction remains in force: the governed consumer journey against a supported, released Charter component must work. Subsequent Events integration may follow later.

Coordinate findings with Keystone, Clockwork and Saving Grace.

D5–D13 remain under active architectural deliberation. Do not assume their outcomes.

Return the architectural contribution for review before commissioning implementation.
```
<!-- disposition: end -->
