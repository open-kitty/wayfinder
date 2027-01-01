---
title: "Who starts the custody service, and work without it: the disposition of 1 January 2027"
description: "The Operator on ES-3 and ES-8, as relayed: Core reuses or starts the custody service on demand, refuses truthfully without it, and keeps no permanent Python alternative."
doc_status: draft
updated: 2027-01-01T00:00:00Z
type: Context
kind: Reference
tags: [source-record, disposition, execution, custody, distribution, jvm]
authors:
  - The Operator, as relayed
audience:
  - profile: architect
    guidance_text: The words that answer ES-3 and ES-8 in direction, and what they leave open.
  - profile: kitty-maintainer
    guidance_text: How Core is to find, start and do without the custody service.
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-30-execution-service
  - design/execution-domain-and-undertaking-custody
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
  - plans/open-decisions
---

# Who starts the custody service, and work without it: the disposition of 1 January 2027

> [!NOTE]
> **Source record.** Section 2 of the Operator's commission "Second Light —
> Custody integration and first release", dated 1 January 2027 by the relay.
> Another agent session passed the commission on as the Operator's words,
> verbatim, to the Core session that wrote this record. This session did not
> read the conversation it was given in. The commission's other sections
> direct work in Core and are not reproduced.
>
> The text inside the block hashes to SHA-256
> `96b36a2bb49736e096e436fed1136909e52a4694ae505fd4132cd4bd0ef5968a` (UTF-8, one trailing newline).
>
> **Standing.** Direction, as relayed. It approves no page and accepts no
> decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> This page is not edited to track later decisions.

## The disposition, as relayed

```text
2. Service lifecycle and ES-8

The intended direction is:

- Reuse an explicitly configured or already running custody service where appropriate.
- Otherwise, Core provisions and starts the service on demand using its existing service lifecycle arrangements.
- Avoid repeatedly starting and stopping the service for individual commands.
- Where a required service or runtime cannot be made available, report a truthful, actionable refusal.

No permanent alternative Python implementation is authorised.

Java availability must not become an unconditional prerequisite for unrelated CLI operations. Equally, a command requiring custody cannot claim success when custody is unavailable.

Investigate the most practical distribution and runtime provisioning arrangement. A native executable, supplied JVM runtime or documented Java dependency are legitimate alternatives; no implementation choice is imposed yet.

Consider the consequences for existing Linux, Windows and macOS consumers before shipping a new runtime requirement. This resolves the architectural fallback question, not every distribution detail.

Relay this disposition to Wayfinder's ES-3 and ES-8 records.
```

## What it settles, and what it does not

The recording session's reading, not a ruling.

- **ES-3, answered in part.** Who starts the service: Core, on demand, when
  none is configured or running. One service or several, and one per project or
  shared, stay open.
- **ES-8, answered in direction.** There is no fallback implementation. A
  command that needs custody refuses when custody is unavailable, and a command
  that does not need it must not need Java either.
- **Left open.** How the service and its runtime reach a host: a native
  executable, a supplied JVM runtime or a documented Java dependency.
- **One tension to settle before a runtime is supplied.**
  [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md),
  Accepted, rules out "jlink, AOT caches, bundled runtimes or compatibility
  layers" as packaging machinery in place of native compilation, and leaves
  native compilation to the owning component. The text above names a supplied
  JVM runtime as a legitimate alternative. The other two alternatives agree
  with ADR-0010.
- **Different from Charter.** For Charter, "Core no longer installs, launches
  or manages Charter"
  ([direction of 18 December 2026](./architect-direction-2026-12-18-native-distribution.md)).
  The custody service is offered from Core's own repository, and here Core does
  provision and start it.

What these answers bear on is on the
[worklist](../plans/open-decisions.md#the-execution-service-what-the-direction-leaves-to-design).
