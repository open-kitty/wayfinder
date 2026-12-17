---
okf_version: "0.2"
title: Operation Loose Ends, December 2026
description: "What the inherited tracker integration was for, what it guarantees, what retiring it would mean, and the questions it leaves for interoperability with external work-management systems, 17 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Hub
tags: [research, tracker, interoperability, retirement, loose-ends]
related:
  - research
  - research/operation-loose-ends-2026-12/inventory
  - research/operation-loose-ends-2026-12/history-and-uncertainties
  - research/operation-loose-ends-2026-12/retirement
  - research/operation-loose-ends-2026-12/scenarios-and-questions
  - research/operation-loose-ends-2026-12/preserved-artifact
  - architecture/domain/strategic-coordination
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# Operation Loose Ends, December 2026

*Research evidence and advice, 17 December 2026. Not architecture and not
a decision. One research session (LE-1), commissioned by the Captain and
coordinated by the Custodian Lab dispatcher, with three sub-readers it
started. The sub-readers were separate from it but not independent of it
(same dispatcher, same model family). Core was read and its tracker tests
run; Core was not changed.*

**Question.** Spec Kitty Core carries a `spec-kitty tracker` command group
and depends on the `spec-kitty-tracker` package, whose upstream is gone.
What was it for, what does it guarantee, what would retiring it cost, and
what does it teach about working with external work-management systems?
"Preserve the useful knowledge. Do not inherit the machinery by default."

## Findings in brief

1. **A residue of a hosted product.** The integration began in February
   2026 as the command-line half of a hosted tracker feature. The hosted
   half left Core in October. What remains drives two local tools, Beads
   and FP, through the package's sync engine
   ([history](./history-and-uncertainties.md)).
2. **An agent programme hardened one path for its own use.** The Beads
   "program gateway" (August 2026) was built by an earlier agent
   programme that ran its own work as a Beads graph; it stops the
   tracker from assigning, closing or claiming items. Beads and FP
   themselves predate that programme. No user outside the maintainers
   and that programme was found.
3. **Few guarantees are realised.** The egress consent gate, the Beads
   allow-list and credential file safety are real and tested. Field
   ownership, conflict handling and the sync engine itself are reached
   but never asserted by Core's tests, and the gateway's authority and
   conflict reporting is unreachable ([inventory](./inventory.md)).
4. **The mission-origin seam is dead.** Nothing produces or consumes a
   staged origin any more; its only effect is to refuse Mission creation
   when a leftover file exists
   ([history](./history-and-uncertainties.md#the-origin-seam)).
5. **The reusable knowledge is small and is kept here.** A reference is a
   triple (system, container, item); ownership can be stated per field;
   a field owned by one side should never be overwritten by the other;
   consent attaches to what is sent. The package itself is recorded with
   its digests and licence ([preserved artefact](./preserved-artifact.md)).
6. **Most wanted interactions need much less than synchronisation.**
   Keeping a reference, importing once and publishing progress need no
   mapping and no conflict handling, and existing MCP servers and CLIs
   already reach Jira, Linear, monday.com, GitHub and Beads
   ([scenarios](./scenarios-and-questions.md)).

**Advice.** Option B: remove the command group, module and dependency,
with the origin seam, and leave users' data where it is with an upgrade
note. A bounded proposal is ready if the Captain authorises it
([retirement](./retirement.md)).

## Deliverables

| # | Deliverable | Page |
|---|---|---|
| 1 | Capability and guarantee inventory | [Inventory](./inventory.md) |
| 2 | Historical evidence and remaining uncertainties | [History and uncertainties](./history-and-uncertainties.md) |
| 3 | Retirement consequences and treatment of user data | [Retirement](./retirement.md#consequences-for-existing-projects) |
| 4 | Representative future interoperability scenarios | [Scenarios and questions](./scenarios-and-questions.md) |
| 5 | Architectural questions for a later design session | [Scenarios and questions](./scenarios-and-questions.md#questions-for-a-later-design-session) |
| 6 | Bounded retirement proposal (Option B) | [Retirement](./retirement.md#bounded-retirement-proposal-option-b) |
| — | Preserved artefact and provenance | [Preserved artefact](./preserved-artifact.md) |

## Correlation with the intended model

**Inference**, offered for the design session:

- **Strategic coordination** already treats a tracker as one realisation
  of the concern, among planning documents and conversations
  ([strategic coordination](../../architecture/domain/strategic-coordination.md)).
  An external reference belongs there: it says where the intent came
  from.
- **Operational execution.** Under
  [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md)
  Core interprets, executes and coordinates work and delivers material to
  harnesses natively; it excludes unnecessary central mediation. A
  transport layer for third-party trackers is not among Core's five
  responsibilities as listed.
- **Historical evidence.** Publishing to a tracker is "told", not
  "kept"; a second record of a Work Package's standing does not establish
  the first
  ([five things about history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history)).

## Coordination

- Forward-looking design is Operation Open Channel's; the questions here
  are handed to it through the dispatcher.
- Questions about the earlier agent programme were put to the Ghost Fleet
  session (GF-1); its answer is reflected in the history page.
