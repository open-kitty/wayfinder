---
title: "ADR-0011: Product composition, provisioning and the Core 4.0.0 boundary"
description: "Proposed - four logical responsibilities; the spec-kitty repository's two roles; Charter provisions and registers the foundation pack; 4.0.0 is the Core CLI release."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: ADR
kind: ADR
tags: [product-composition, provisioning, distribution, release, charter, core, registration]
related:
  - ref: context/architect-disposition-2026-12-19-provisioning-and-product-composition
    note: The Architect's disposition of 19 December 2026, relayed byte for byte. The source of the quotations marked (P).
  - ref: context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
    note: The Architect's answers of the same day, relayed byte for byte. The source of the quotations marked with a section number (A1 to E). D9 asks for this record.
  - ref: context/architect-ruling-2026-12-18-installer-placement
    note: The installer-placement ruling of 18 December 2026 and its later qualifications.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
  - context/architect-disposition-2026-12-16-native-kitty
---

# ADR-0011: Product composition, provisioning and the Core 4.0.0 boundary

## Status

Proposed. Not accepted: acceptance is the Architect's act under
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2.

Drafted on 19 December 2026 by the agent session reconciling Wayfinder
pull request 95, on the Architect's instruction D9: "Record the
architectural disposition in Wayfinder. Reuse, amend or qualify existing
ADRs where appropriate rather than introducing unnecessary parallel
records."

**Where the words come from.** Every quotation marked (P) or with a
section number is the Architect's. Those marked (P) are from the
[disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md);
those marked with a section number (A1 to E) are from the
[answers of the same day](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md).
Both were relayed and are not confirmed in a public record. The
directions are the input to this record, not its acceptance. Other
quotations name their source: the glossary, the closeout decisions,
ADR-0007 (whose section 5 principles are the Architect's delegate's
words) and the installer-placement ruling, given by the Operator.

**Why a qualifying record, and why this one.** *Proposal.*

- **It qualifies [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md)
  and supersedes nothing.** ADR-0007 already holds the nearest
  decisions: Core's responsibility (section 1), one product line towards
  4.0.0 (section 4), "a convenient product distribution is not an
  architectural ownership boundary" (section 5), I-2 on provisioning packs
  alongside Core, and release conditions it leaves undecided. The
  directions contradict none of these. They answer what ADR-0007 left
  open and draw distinctions it did not. An accepted record is immutable,
  so the qualification has to be a record of its own; section 7 below
  says how each provision reads with it.
- **One record, not two.** Product composition and the 4.0.0 boundary
  could be separate records. They come from one pair of dispositions and
  meet at one point: what the composed product is not, the Core CLI
  release is. Two records would each need the other to be read.
- **Not a new founding record.** ADR-0002, the founding logical
  architecture, is withdrawn. The responsibilities are written up on the
  [logical architecture](../architecture/logical-architecture.md#composition-provisioning-operation-and-consumption)
  page, and this record is their durable form.

> **Note, 21 December 2026.** Read with the Keystone dispositions
> confirmed as the Architect's direction ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)). Its
> section 1 affirms section 2 here: product composition "makes supported
> component combinations available and demonstrates interoperability",
> and "The Spec Kitty repository may fulfil aggregation/distribution as a
> product role, distinct from Core's domain responsibility". D1 refines
> A2's released Charter service: "A qualified released Charter RC may
> satisfy the present Core release journey." D7: "Product
> composition/First Contact may provide convenient connection conventions
> without imposing them on independent consumers." See
> [who owns what in the ecosystem](../architecture/logical-architecture.md#who-owns-what-in-the-ecosystem).
> This note was added on the Architect's instruction
> ([answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md), answer 2); the record stays Proposed.

## Context

- **What was conflated.** The glossary defined Core as "the existing
  `spec-kitty` implementation". The product composition of 14 December
  gave "component acquisition, service provisioning and initiation of
  offering registration" to an aggregator, without saying where the
  aggregator lives
  ([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition),
  Q6). Native Kitty's D3 had named product composition and environment
  provisioning as two of three responsibilities around native delivery
  ([disposition of 16 December 2026](../context/architect-disposition-2026-12-16-native-kitty.md)).
  Where the built-in pack and the companion wheel left Core, a reader
  could take the composed product as their new home.
- **What the 18 December ruling said.** "Charter should provide an
  independently useful installation arrangement that provisions and
  registers the foundation pack. Product aggregation may compose this
  arrangement but must not be required for independent Charter utility.
  Registration does not imply establishment"
  ([source record](../context/architect-ruling-2026-12-18-installer-placement.md)).
- **What was open on the release.** ADR-0007 names stable 4.0.0 as the
  intended embodiment of the replacement and leaves the release decision
  and its conditions undecided. Core issue 8363 asks how service
  artefacts are distributed, and the disposition makes it release-blocking
  "until a suitable service distribution journey has been established"
  (P, section 1).

## Decision

### 1. Four logical responsibilities

"Distinguish product composition, provisioning, service operation and
capability consumption as logical responsibilities" (C7):

| Responsibility | (P) |
|---|---|
| Product composition | "selecting and combining capabilities into useful product offerings" |
| Provisioning | "acquiring, installing and configuring those capabilities" |
| Service operation | "providing the capabilities owned by an individual system" |
| Capability consumption | "discovering and using available capabilities" |

"These distinctions do not imply separate deployable applications" (P).
Native Kitty's D3 "is refined, not superseded" (C7). "Environment provisioning
is a form of provisioning whose scope may extend beyond the ecosystem
itself" (C7).

### 2. The spec-kitty repository has two roles

"The spec-kitty repository retains two distinct roles: 1. Developing and
distributing the Core undertaking-execution capability. 2. Composing and
distributing the integrated Spec Kitty product offering" (C7). "The
second role is a product-level responsibility, not an intrinsic
responsibility of the Core execution engine" (P).

- "Do not conflate repository-level product responsibilities with
  runtime domain responsibilities" (C7).
- That the repository owns product composition "must not be interpreted
  as restoring the responsibilities currently being removed from Core"
  (P, section 3).

### 3. Composition uses what the components provide

- "Individual components must remain independently installable,
  deployable and consumable" (P).
- "Composition should use the supported interfaces and provisioning
  capabilities of the participating systems rather than reproduce their
  internal responsibilities" (P).
- "No compulsory central runtime orchestrator is implied" (P).
- The realisation is open: "installation scripts, distribution manifests,
  documentation and agent-assisted guidance" at first; "A dedicated
  application or installer may emerge when justified by consumer needs"
  (P).
- "A declarative record of component releases qualified together is
  desirable for composed product offerings. It is not a mandatory
  artefact for every Core CLI release, nor a new prerequisite for 4.0.0"
  (C8).

### 4. Charter provisions and registers; registration establishes nothing

- "Charter shall be independently installable and useful without Core"
  (P).
- "The standard Charter installation journey should acquire and register
  the foundation pack by default." "Charter must remain capable of
  operating with alternative offerings or an initially empty catalogue"
  (B5).
- "Product composition may initiate offering registration through
  Charter's supported capabilities. It is not the exclusive means of
  doing so" (B5).
- "Explicitly configured initial provisioning is permissible. The
  standard distribution may configure foundation-pack registration on
  first startup, provided this does not become an intrinsic requirement
  of the Charter service" (B6). "Do not silently overwrite an established
  catalogue, impose compulsory offerings or introduce uncontrolled
  upgrades of registered content" (B6).
- "Registration is distinct from governance establishment and
  activation" (B5).

### 5. 4.0.0 is the Core CLI release

- "4.0.0 refers to the Core CLI release. A composed Spec Kitty product
  distribution may acquire its own release identity as the ecosystem
  evolves. These releases need not be synchronised" (A1).
- **Charter gates it.** "Core 4.0.0 must demonstrate: Standalone
  undertaking execution without requiring an active external service.
  Governed undertaking execution against an actual released Charter
  service. A documented and qualified consumer journey for connecting
  Core to Charter." "Successful Charter integration is a release gate for
  Core 4.0.0" (A2).
- **Provisioning does not gate it.** "Automated Charter installation,
  service lifecycle management and integrated ecosystem provisioning are
  not release prerequisites" (A2). "A documented and qualified manual
  Charter installation journey is sufficient for 4.0.0. An installer is
  desirable but is not a release gate" (B4).
- **Events does not gate it.** "Integration with the independently
  deployed Events services is successor work and does not gate 4.0.0."
  "The existing use of the Events library may remain." "The successor
  release version is not predetermined" (A3).

### 6. Service artefacts

- "Do not acquire, pin or bundle service artefacts without an
  established consumer need. Do not introduce a requirement that Core
  itself must launch a service before that service may be distributed or
  included in a composed product offering" (A3).
- "Do not categorically prohibit distribution of JARs, native executables
  or other service artefacts. Retiring the companion wheel removes an
  unnecessary coupling; it does not prohibit independently distributed
  components or convenient composed distributions" (E).

### 7. How the accepted records read with this one

No accepted record's text changes.

| Record | Provision | Read with this record |
|---|---|---|
| ADR-0007, section 4 | "stable 4.0.0" as the intended embodiment of the replacement | 4.0.0 is the Core CLI release (decision 5). A composed distribution "may acquire its own release identity", not necessarily synchronised with it (A1) |
| ADR-0007, section 5 | "A convenient product distribution is not an architectural ownership boundary" | Unchanged. Decisions 2 and 3 say who owns that distribution and what it may not take on |
| ADR-0007, I-2 | Retire the built-in pack from Core's distribution; "a convenient product distribution" may provision compatible packs alongside Core | Unchanged. The default foundation pack is Charter's installation journey's to acquire and register (decision 4); a composed product may initiate registration through Charter's supported capabilities (B5). *Interpretation:* it does not replace that journey |
| ADR-0007, Release conditions | Outstanding, the release decision the Architect's | Decision 5 settles what 4.0.0 names and that Charter integration gates it. The conditions table is not restated; whether each is met is still for qualification |
| ADR-0010, decision 3 | No "jlink, AOT caches, bundled runtimes or compatibility layers" | Unchanged. *Interpretation:* distributing a component's released artefacts, which E does not prohibit, is not the packaging machinery decision 3 rules out (decision 6) |
| [Closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition), Q6 | The aggregator's "initiation of offering registration" | Refined, not withdrawn: it may initiate, and it is not the only means (B5) |

## Consequences

### Positive

- A reader can tell the repository, the Core execution capability, the
  Core CLI and the composed product apart, and knows which one 4.0.0
  names.
- Charter's independent utility has a stated installation journey that
  needs neither Core nor a composed product.
- What gates 4.0.0 and what does not is decided, so #8363 can be
  resolved against a boundary (E).

### Negative

- A composed product has no release identity yet. Until one exists,
  "Spec Kitty 4.0.0" will be read as the product by people who do not
  read this record.
- Charter integration as a release gate ties Core 4.0.0 to a Charter
  release, which ADR-0007 already listed as not met.

### Risks

- **Composition as a back door.** A composed distribution could
  accumulate what Core sheds: bundled packs, pinned services, startup
  management. Decisions 2, 3 and 6 forbid it in words. Nothing checks it
  mechanically.
- **First-start provisioning becoming intrinsic.** A default configured
  in the standard distribution could become a requirement of the service
  by habit. B6 forbids this; the test is that the service still runs
  with an empty catalogue (B5).

## Not decided here

- How Core issue 8363 is resolved, which is its investigation's (E:
  "Resolve #8363 against the agreed 4.0.0 release boundary").
- The implementation of first-start provisioning: "The precise
  implementation remains a solution-design decision" (B6).
- The review of Charter ADR-0065 D3 and Charter issue 773 that B5 asks
  for.
- Who offers the prepared arrangement a first Charter adopts (ADR-0007's
  D-4), and what a starter Charter contains (Q8); both stay on the
  [worklist](../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition).
- The successor release that integrates the Events services, and its
  version (A3).
- Operation Open Reach's subjects (F), which "do not gate Core 4.0.0".

## Alternatives considered

### Edit ADR-0007

Not possible: accepted records are immutable (ADR-0001).

### Supersede ADR-0007 with a restated record

It would restate sections 1 to 6, which the directions do not change,
and would be the "unnecessary parallel record" D9 asks to avoid.

### Keep the source records and living pages only

That was this reconciliation's first stance. D9 asks for the disposition
to be recorded with the ADRs reused, amended or qualified. The release
boundary in particular binds other repositories, which cite decision
records rather than worklists.

### Two records, one for composition and one for the release

See *One record, not two* under Status.

## References

- [Disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)
  and the [answers of the same day](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md).
- [Installer placement: the ruling of 18 December 2026](../context/architect-ruling-2026-12-18-installer-placement.md).
- [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md)
  and [ADR-0010](./0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md).
- [Logical architecture: composition, provisioning, operation and consumption](../architecture/logical-architecture.md#composition-provisioning-operation-and-consumption);
  [candidate realisations: the intended product composition](../architecture/candidate-realisations.md#the-intended-product-composition).
