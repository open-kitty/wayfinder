---
title: "Execution-service direction reconciled"
description: "The disposition of 30 December 2026 recorded and carried to the design article, the worklist and the pages it touches; the CLI-first recommendation marked superseded."
doc_status: active
updated: 2026-12-30T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Changelog
kind: Changelog
tags: [execution, custody, extraction, design-studio]
related:
  - context/architect-disposition-2026-12-30-execution-service
  - context/architect-approval-2026-12-30-execution-service
  - design/execution-domain-and-undertaking-custody
  - plans/open-decisions
---

# 2026-12-30 — Execution-service direction reconciled

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

- **Source record:** the
  [disposition of 30 December 2026](../context/architect-disposition-2026-12-30-execution-service.md),
  kept whole.
- **Design article:**
  [execution domain decomposition and undertaking custody](../design/execution-domain-and-undertaking-custody.md)
  now sets the intended architecture, the preferred direction, the proposed
  first increment, the remaining choices and the evidence apart. Core's CLI is
  a consumer of the execution service, and extraction is a way to remediate.
  The CLI-first sequence is kept as superseded history.
- **Worklist:** a
  [new entry](../plans/open-decisions.md#the-execution-service-what-the-direction-leaves-to-design)
  holds what the direction leaves to design. Q5 of Operation Left Luggage is
  settled in part.
- **Pointer notes** on
  [operational coordination](../architecture/domain/operational-coordination.md),
  [candidate realisation](../architecture/candidate-realisations.md),
  [system context](../architecture/system-context.md) and the
  [roadmap](../plans/roadmap.md), where earlier text excluded a new service or
  drew Core and its command line as one.
- **Not verified:** the quotations from
  [discussion #20](https://github.com/orgs/open-kitty/discussions/20) rest on
  the authoring session's reading. Review could not open the discussion; part
  of what they say is corroborated by Spec Kitty Events issue 455 and the
  relayed local assessment.
- **Research kept as written:** Operation Left Luggage carries notes that say
  which of its recommendations are superseded.
- **Evidence added:** the
  [local assessment of the execution service](https://github.com/open-kitty/wayfinder/blob/main/docs/research/execution-service-assessment-2026-12/README.md),
  kept whole. The design article also cites the cloud performance assessment
  and Ocelle Studio's requirements, with its offer to test a candidate
  contract.
- **Approved by the Architect:** six approved pages changed and carry new
  `verified` stamps: the design article, the System Design hub, operational
  coordination, candidate realisation, the Context hub and the changelog
  ([source record](../context/architect-approval-2026-12-30-execution-service.md)).
- **Ruled:** the execution service is Core's own executor made persistent, not
  a component beside Core. ADR-0007 stands.
- **Not changed:** no invariant, quality attribute or decision record.
