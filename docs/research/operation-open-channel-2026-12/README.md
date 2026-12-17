---
okf_version: "0.2"
title: Operation Open Channel, December 2026
description: "How systems of work can collaborate with external trackers without owning each other's operation, 17 December 2026. Evidence and candidates."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Hub
tags: [research, interoperability, events, trackers, intake, disclosure, open-channel]
related:
  - research
  - research/operation-open-channel-2026-12/findings
  - research/operation-open-channel-2026-12/evidence
  - research/operation-open-channel-2026-12/commission
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/collaboration-catalogue
  - architecture/invariants
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# Operation Open Channel, December 2026

*Research evidence, 17 December 2026. Architectural reconnaissance:
evidence and candidates for a subsequent design session, not architecture
and not a decision. One research session of the lab of [the Architect's delegate]; three
sub-readers it started are not independent of it. Nothing was run,
changed or pushed in Core or Events, and no external system was called.*

**Question.** How can independently useful systems of work collaborate
without becoming unnecessarily responsible for one another's internal
operation? Specifically: outbound telling of what happened, inbound
acquisition of external work, the establishment of undertakings from it,
and reconciliation between representations kept in two places. It is not
a commission to replace the inherited `spec-kitty-tracker` package;
Operation Loose Ends handles that package.

**Short answer.**

- **Four distinctions hold, and two more are needed:** recording a
  correspondence with an external record, and publication that an
  undertaking itself owes.
- **Wayfinder already states most of the meaning, partly as decided
  direction and partly as candidates**: notifications confer
  no authority, derived representations never compete, told is not kept,
  Events is not a transport. What is missing is the allocation of
  outward-facing work, disclosure authority, and the dossier's unadopted
  "External tracker mappings do not define the domain model".
- **What is realised outbound is keeping, not telling.** Occurrences are
  written to local logs, mostly committed to git; one loopback stream
  serves a status projection. Nothing leaves the machine. The git
  repository is itself a working, replayable distribution channel.
- **Execution can stay independent of tracker availability** when
  consumers read what was kept. The legitimate counterexample is an
  undertaking whose fulfilment includes an external effect, which is
  ordinary owed work.
- **Retrieval needs nothing new**: vendor CLIs and MCP servers already do
  it. Establishing an undertaking is an authorised decision no tool makes.
  The ecosystem lacks one small thing: a wired record of external origin;
  two half-built ones exist.
- **Most correspondence is a reference.** Field ownership and conflict
  handling matter only for deliberate two-way synchronisation.
- **Disclosure is the sharpest open matter.** Occurrences carry decisions
  and rationale; nothing decides which may leave, to where, or who
  decides.

## Pages

| Page | What it holds |
|---|---|
| [Findings](./findings.md) | Responsibilities, correspondence with Wayfinder, twelve scenarios, streams A to E, alternatives and trade-offs, gaps, ten questions for the Architect, and how it corresponds with Operation Loose Ends |
| [Evidence register](./evidence.md) | What Events, Core and seven external systems realise, at pinned revisions and access dates, labelled realised, declared or absent |
| [The commission](./commission.md) | The commission as the dispatcher relayed it, condensed |

## Revisions read

| Repository | Revision |
|---|---|
| `open-kitty/spec-kitty-events` | [`fa612e6e`](https://github.com/open-kitty/spec-kitty-events/tree/fa612e6e617446ee171dd0c1844168a077b38158), 16 December 2026 |
| `open-kitty/spec-kitty` | [`7e575877`](https://github.com/open-kitty/spec-kitty/tree/7e5758778cf831b7a218c6a55375a527bf4a8a65), 17 December 2026 |
| External systems | Public documentation, accessed 17 December 2026; many vendor hosts were not reachable, see [E-10](./evidence.md#e-10-external-systems-what-they-already-provide) |

## Limits

A static reading. The tracker package was read only through Core's use of
it. Vendor capabilities are documented, not exercised, and partly from
search extracts. The scenarios are constructed. Recommendations are
candidates for discussion. The full list is in
[findings, section 12](./findings.md#12-limits).
