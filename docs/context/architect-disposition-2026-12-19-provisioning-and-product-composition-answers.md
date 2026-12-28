---
title: "Provisioning and product composition: the Architect's answers"
description: "The Architect's second disposition of 2026-12-19: 4.0.0 is the Core CLI release; Charter integration gates it; foundation-pack registration; D3 refined; records."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, disposition, provisioning, product-composition, release, charter, core]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition
  - context/architect-ruling-2026-12-18-installer-placement
  - adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary
  - adr/0007-core-executes-work-and-consumes-established-governance
  - plans/open-decisions
---

# Provisioning and product composition: the Architect's answers

> [!NOTE]
> **Source record.** "Architectural disposition — Provisioning and product
> composition", the second of that title dated 19 December 2026, given by
> the Architect in the Custodian Lab dispatcher's session
> (`session_01JuXv6cg26yznKQNC1qFdou`) at about 20:20 UTC. It answers the
> questions put by Wayfinder pull request 95 and by the investigation of
> spec-kitty issue 8363 (Wayfinder pull request 96); "architect-questions-2026-12-19.md"
> is the dispatcher's collation of them and is not held here. The
> dispatcher relayed the text verbatim to the agent session that recorded
> it, which did not receive it first-hand. The text below is the relayed
> text, byte for byte, with no headings added; the dispatcher's saved
> copy and this page's text between the markers both hash to SHA-256
> `6a14f6cb72da76f12c16e58c0796029fd7b7d1fc6ecb2093fa3b4b2b659f2df8`
> (UTF-8, one trailing newline).
>
> **Standing.** It decides architecture and release commitments, and
> commissions work. It accepts no decision record and ratifies no page.
> Its decisions are proposed for a durable record in
> [ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md),
> as D9 asks. It is not edited to track later decisions. Not confirmed in
> a public record.

<!-- disposition: begin -->
Architectural disposition — Provisioning and product composition

Date: 19 December 2026
Authority: Architect
References: Wayfinder #95, #96; spec-kitty #8363; "architect-questions-2026-12-19.md"

A. Release commitments

A1 — Release identity

4.0.0 refers to the Core CLI release.

A composed Spec Kitty product distribution may acquire its own release identity as the ecosystem evolves. These releases need not be synchronised.

A2 — Charter integration

Ratified. Core 4.0.0 must demonstrate:

- Standalone undertaking execution without requiring an active external service.
- Governed undertaking execution against an actual released Charter service.
- A documented and qualified consumer journey for connecting Core to Charter.

Successful Charter integration is a release gate for Core 4.0.0.

Automated Charter installation, service lifecycle management and integrated ecosystem provisioning are not release prerequisites.

A3 — Events integration

Integration with the independently deployed Events services is successor work and does not gate 4.0.0.

The existing use of the Events library may remain.

The successor release version is not predetermined. Establish it according to the actual scope and compatibility implications of the work.

Do not acquire, pin or bundle service artefacts without an established consumer need. Do not introduce a requirement that Core itself must launch a service before that service may be distributed or included in a composed product offering.

B. Charter provisioning and registration

B4 — Installer prerequisite

A documented and qualified manual Charter installation journey is sufficient for 4.0.0.

An installer is desirable but is not a release gate.

B5 — Foundation pack

The standard Charter installation journey should acquire and register the foundation pack by default.

Registration is distinct from governance establishment and activation.

Charter must remain capable of operating with alternative offerings or an initially empty catalogue.

Review the rationale behind Charter ADR-0065 D3 and issue #773. Distinguish compulsory embedded governance from the provisioning of an externally authored pack.

Product composition may initiate offering registration through Charter's supported capabilities. It is not the exclusive means of doing so.

B6 — First-start provisioning

Explicitly configured initial provisioning is permissible.

The standard distribution may configure foundation-pack registration on first startup, provided this does not become an intrinsic requirement of the Charter service.

Do not silently overwrite an established catalogue, impose compulsory offerings or introduce uncontrolled upgrades of registered content.

The precise implementation remains a solution-design decision.

C. Product composition

C7 — Relationship to Native Kitty D3

D3 is refined, not superseded.

Distinguish product composition, provisioning, service operation and capability consumption as logical responsibilities.

Environment provisioning is a form of provisioning whose scope may extend beyond the ecosystem itself.

The spec-kitty repository retains two distinct roles:

1. Developing and distributing the Core undertaking-execution capability.
2. Composing and distributing the integrated Spec Kitty product offering.

Do not conflate repository-level product responsibilities with runtime domain responsibilities.

C8 — Composition manifest

A declarative record of component releases qualified together is desirable for composed product offerings.

It is not a mandatory artefact for every Core CLI release, nor a new prerequisite for 4.0.0.

Prefer simple documentation or declarative data initially. Establish any further machinery through demonstrated consumer needs.

D. Architectural records

D9 — Decision record

Record the architectural disposition in Wayfinder. Reuse, amend or qualify existing ADRs where appropriate rather than introducing unnecessary parallel records.

D10 — Historical authority

Recover and preserve the original 18 December installer-placement ruling as a source record, together with its subsequent qualifications.

Do not retrospectively rewrite the historical reasoning.

E. Distribution recommendations

Proceed with:

- Qualification of the documented "[charter]" consumer journey.
- Removal of stale service-distribution and command documentation.
- Referral of outdated Events documentation to its owners.

Do not categorically prohibit distribution of JARs, native executables or other service artefacts. Retiring the companion wheel removes an unnecessary coupling; it does not prohibit independently distributed components or convenient composed distributions.

Resolve #8363 against the agreed 4.0.0 release boundary. Do not broaden its scope into delivering the eventual integrated ecosystem installer.

F. Subsequent research — Operation Open Reach

Operation Open Reach will investigate:

- MCP access to architectural knowledge, governance and other ecosystem capabilities.
- Reuse of existing Doc Kitty MCP functionality.
- Native agent plugin distribution.
- Local, hosted and hybrid deployment.
- The existing Open Kitty DNS name and hosted environment.
- Convenient integrated installation and organisation-site quick-start journeys.

These are prospective capabilities and consumer-journey improvements. They do not gate Core 4.0.0.

Coordinate the research with both environments and avoid duplicate undertakings.

G. Proceed

Reconcile Wayfinder #95 and #96 with these rulings, and inform the relevant Core, Charter and Events sessions.

Continue Saving Grace without introducing additional functionality beyond the agreed release commitments.

Proceed through the established review and landing arrangements.

4.0.0 is a coherent architectural increment, not the completion of every architectural ambition.
<!-- disposition: end -->
