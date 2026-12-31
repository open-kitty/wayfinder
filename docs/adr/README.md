---
okf_version: "0.2"
title: Decision Records
description: Architectural decisions for the Spec Kitty ecosystem, each accepted by the Architect, still proposed or withdrawn.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: ADR
kind: Hub
---

# Decision Records

An ADR's decision status is in its `## Status` section; its `doc_status` is the
document lifecycle. A record is accepted only as described in
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md). An
Accepted record's decision text and status are never edited: supersede it
instead. Two exceptions do not change the decision. A dated pointer
note may be added under its Status, on the Architect's authorisation. An
editorial correction that preserves the meaning is permitted, and the record
logs it
([rulings of 29 November 2026](../context/architect-rulings-2026-11-29.md), section 1). New records start from the
[template](./template.md).

| ID | Title | Status | Date |
|----|-------|--------|------|
| [0001](./0001-architectural-authority-and-knowledge-lifecycle.md) | ADR-0001: Architectural authority and the knowledge lifecycle | Accepted | 2026-11-29 |
| [0002](./0002-founding-logical-architecture.md) | ADR-0002: Founding logical architecture | Withdrawn | 2026-12-11 |
| [0003](./0003-wayfinder-scope-authority-and-views.md) | ADR-0003: Wayfinder's scope, authority and architectural views | Accepted | 2026-11-29 |
| [0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md) | ADR-0004: Core adapts to the intended Charter and Events contracts | Accepted | 2026-12-01 |
| [0005](./0005-problem-space-direction-and-authority-over-meanings.md) | ADR-0005: Problem-space direction and authority over meanings | Accepted | 2026-12-11 |
| [0006](./0006-component-contracts-and-semantic-authority.md) | ADR-0006: Component contracts and semantic authority | Accepted | 2026-12-11 |
| [0007](./0007-core-executes-work-and-consumes-established-governance.md) | ADR-0007: Core executes work and consumes established governance | Accepted | 2026-12-16 |
| [0008](./0008-operational-coordination-decides-transitions-and-events-records-them.md) | ADR-0008: Operational coordination decides transitions; Events records them | Proposed | 2026-12-28 |
| [0009](./0009-discover-the-operational-capability-before-its-software-realisation.md) | ADR-0009: Discover the operational capability before its software realisation | Accepted | 2026-12-18 |
| [0010](./0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md) | ADR-0010: A qualified JVM journey on every supported OS; native distribution optional | Accepted | 2026-12-19 |
| [0011](./0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md) | ADR-0011: Product composition, provisioning and the Core 4.0.0 boundary | Proposed | 2026-12-19 |

An Accepted record's decision text and status are not edited. Later
direction reaches a record through dated pointer notes under its Status,
added on the Architect's authorisation, which a reader reads, with the
page each names, before acting on the record. The current direction is
summarised, with links to its sources, on the [architecture overview](../architecture/README.md#the-direction-in-brief).
