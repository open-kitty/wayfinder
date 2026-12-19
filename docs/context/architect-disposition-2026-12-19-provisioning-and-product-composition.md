---
title: "Architectural disposition: provisioning and product composition"
description: "The Architect's disposition of 2026-12-19: composition, provisioning, operation and consumption; Charter installable alone; spec-kitty's two roles."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Reference
tags: [rulings, source-record, disposition, provisioning, product-composition, distribution, charter, core]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - plans/open-decisions
  - plans/roadmap
---

# Architectural disposition: provisioning and product composition

> [!NOTE]
> **Source record.** "Architectural disposition — Provisioning and product
> composition", given by the Architect on 19 December 2026 to the Custodian
> Lab and Cloud Kitty Root Dispatchers. The Custodian Lab dispatcher relayed
> it verbatim to the agent session that recorded it, in the brief that
> commissioned section 3; that session did not receive it first-hand. The
> text below is the relayed text, byte for byte, with no headings added: the
> dispatcher's saved copy and this page's text between the markers both
> hash to SHA-256
> `f08ea2fbaa9509e967f231bff2e1ea87aa1c0f380fb7b1bac598c74a59ab9759`
> (UTF-8, one trailing newline).
>
> **Standing.** It decides architecture (section 2) and commissions work
> (sections 1, 3 to 5). It accepts no decision record and ratifies no page.
> Where it bears on the reference, the current pages say so and cite this
> page. It is not edited to track later decisions. Not confirmed in a public
> record.

<!-- disposition: begin -->
Architectural disposition — Provisioning and product composition

Date: 19 December 2026
Authority: Architect
Recipients: Custodian Lab and Cloud Kitty Root Dispatchers

1. Operational disposition

Proceed with the outstanding work.

- Saving Grace may remove its obsolete companion-wheel changes and rebase accordingly.
- Continue the Wayfinder #89 and #90 landing sequence under the established landing arrangements and applicable Operator confirmations.
- Core #8363 remains a release-blocking question until a suitable service distribution journey has been established.

The retirement of the companion wheel does not establish a requirement to develop a replacement mechanism.

2. Architectural decisions

Distinguish the following logical responsibilities:

- Product composition: selecting and combining capabilities into useful product offerings.
- Provisioning: acquiring, installing and configuring those capabilities.
- Service operation: providing the capabilities owned by an individual system.
- Capability consumption: discovering and using available capabilities.

These distinctions do not imply separate deployable applications.

Charter provisioning

Charter shall be independently installable and useful without Core.

Its standard installation journey should provision the foundation pack by default, while allowing alternative offerings and installations without that default.

The installer or provisioning mechanism may ship alongside Charter.

Charter remains responsible for accepting, validating, registering and establishing governance. Open Packs remains responsible for authoring and distributing reusable intellectual material.

Registering an offering does not establish or activate its governance.

Spec Kitty product composition

The spec-kitty repository has two distinct roles:

1. Developing and distributing the Core undertaking-execution capability.
2. Aggregating the independently useful Open Kitty capabilities and distributing a composed product offering to end users.

The second role is a product-level responsibility, not an intrinsic responsibility of the Core execution engine.

The composed distribution should provide a convenient consumer journey for acquiring, configuring and using cooperating ecosystem capabilities.

Individual components must remain independently installable, deployable and consumable.

Composition should use the supported interfaces and provisioning capabilities of the participating systems rather than reproduce their internal responsibilities.

The precise realisation of product composition remains open. It may initially consist of installation scripts, distribution manifests, documentation and agent-assisted guidance. A dedicated application or installer may emerge when justified by consumer needs.

No compulsory central runtime orchestrator is implied.

3. Reconcile Wayfinder

Commission an appropriately bounded architectural and editorial review of Wayfinder's current treatment of provisioning, product composition, distribution and component responsibilities.

Consult the existing domain descriptions, logical architecture, candidate realisations, roadmap and relevant ADRs.

Ensure the reference explicitly distinguishes:

- The Spec Kitty repository from the Core execution capability.
- The Core CLI from the integrated Spec Kitty product distribution.
- Independently distributed components from composed product offerings.
- Provisioning from runtime operation.
- Offering registration from governance establishment and activation.

Reconcile the existing allocation concerning foundation-pack registration with this direction.

The fact that the Spec Kitty repository owns ecosystem product composition must not be interpreted as restoring the responsibilities currently being removed from Core.

4. Resolve Core #8363

Investigate the remaining distribution question against the architectural direction above.

Establish:

- Which consumer journeys require service artefacts.
- How individual component releases are currently distributed.
- How the composed Spec Kitty offering can acquire and distribute appropriate released versions.
- How consumers can use services that have already been independently provisioned.
- Which guarantees a usable 4.0.0 distribution genuinely requires.

Prefer existing distribution mechanisms where suitable.

Do not recreate the companion-wheel machinery, introduce a compulsory provisioning service or reintroduce service-specific implementation knowledge into Core merely to deliver the integrated product.

The existing GitHub-only publishing direction remains applicable to new releases. RC9 remains our released operational instrument; its historical distribution arrangements are outside this undertaking.

5. Working arrangements

Use the existing commissioning, research, architectural and review guidance.

Coordinate with Saving Grace and the relevant component owners. Review existing issues before establishing additional undertakings.

Proceed with documentation reconciliation and investigation. Return consequential unresolved design choices to the Architect before committing to a new implementation mechanism.

Preserve the distinction between architectural direction, product decisions and candidate realisations.

The objective remains independently useful capabilities whose composition provides additional utility.
<!-- disposition: end -->

## A related ruling of 18 December, as relayed

The same brief quoted a ruling it names "the Charter installer ruling of
18 Dec". The dispatcher later stated its provenance: the Operator (then
called "the Captain") gave it first-hand in the dispatcher's session,
`session_01JuXv6cg26yznKQNC1qFdou`, at about 08:05 UTC on 18 December
2026. The recording session has not seen that session. The ruling is
quoted as relayed and is not part of the disposition above. Whether it
should have a source record of its own is for the Architect.

> "Installer placement: Charter should provide an independently useful
> installation arrangement that provisions and registers the foundation
> pack. Product aggregation may compose this arrangement but must not be
> required for independent Charter utility. Registration does not imply
> establishment. Route the architectural amendment to K4."

The dispatcher reads the last sentence as routing: the referral went to
K4 through the Operator.
