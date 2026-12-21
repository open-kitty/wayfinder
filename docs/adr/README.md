---
okf_version: "0.2"
title: Decision Records
description: Architectural decisions for the Spec Kitty ecosystem, each accepted by the Architect, still proposed or withdrawn.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: ADR
kind: Hub
---

# Decision Records

An ADR's decision status is in its `## Status` section; its `doc_status` is the
document lifecycle. A record is accepted only as described in
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md). Accepted
records are immutable: supersede, never edit. New records start from the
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
| [0008](./0008-operational-coordination-decides-transitions-and-events-records-them.md) | ADR-0008: Operational coordination decides transitions; Events records them | Proposed | 2026-12-19 |
| [0009](./0009-discover-the-operational-capability-before-its-software-realisation.md) | ADR-0009: Discover the operational capability before its software realisation | Accepted | 2026-12-18 |
| [0010](./0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md) | ADR-0010: A qualified JVM journey on every supported OS; native distribution optional | Accepted | 2026-12-19 |
| [0011](./0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md) | ADR-0011: Product composition, provisioning and the Core 4.0.0 boundary | Proposed | 2026-12-19 |

## Latest standing, read with later direction

An accepted record is not edited; later direction reaches it through a
dated pointer note under its Status. A reader who consults a record should
read its notes, and the reference page each names, before acting on it.
The notes of 21 December 2026 read records with the Keystone dispositions
confirmed as the Architect's direction
([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md);
[answers of 21 December](../context/architect-answers-2026-12-21-keystone-reconciliation.md)).

| Record | Read with | Where the current direction is stated |
|---|---|---|
| [ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md) | ADR-0005 (Events, 11 Dec); ADR-0005 and ADR-0006 (A5); ADR-0007 (A4); the design of 17 December (transitions); Keystone D1 (Charter contract, 21 Dec) | [Contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation) |
| [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md) | Keystone D8 for Core's executor (21 Dec) | [Definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution) |
| [ADR-0006](./0006-component-contracts-and-semantic-authority.md) | Keystone D1 (21 Dec) | [Who holds which contract](../architecture/logical-architecture.md#who-holds-which-contract) |
| [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md) | The design of 17 December (D-1b); Keystone D7, D8, D1 and D9 (section 3, section 1, release conditions 1 and 4; 21 Dec) | [Correct the provider](../architecture/logical-architecture.md#correct-the-provider-do-not-rebuild-it); [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution) |
| [ADR-0008](./0008-operational-coordination-decides-transitions-and-events-records-them.md) (Proposed) | Directions of 18 December; Keystone D8 (21 Dec) | [Definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution) |
| [ADR-0011](./0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md) (Proposed) | Keystone handover section 1, D1 and D7 (21 Dec) | [Who owns what in the ecosystem](../architecture/logical-architecture.md#who-owns-what-in-the-ecosystem) |

ADR-0001, ADR-0003, ADR-0009 and ADR-0010 carry no later qualification;
ADR-0002 is withdrawn.
