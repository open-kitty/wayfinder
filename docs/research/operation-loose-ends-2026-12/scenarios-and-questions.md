---
okf_version: "0.2"
title: "Operation Loose Ends: interoperability scenarios and open questions"
description: "Representative future scenarios for working with external work-management systems, existing tools that could realise them, a correlation with the intended model, and questions for a later design session. Evidence and advice, not architecture."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Explanation
tags: [research, tracker, interoperability, loose-ends]
related:
  - research
  - research/operation-loose-ends-2026-12
  - architecture/domain/strategic-coordination
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/information-ownership
---

# Interoperability scenarios and open questions

*Research advice, 17 December 2026. Not architecture and not a decision.
The scenarios are illustrations chosen to separate kinds of interaction;
they are not requirements. Designing the capability belongs to a later
design session and to Operation Open Channel.*

## Four kinds of interaction, not one

The inherited integration treated every external interaction as
synchronisation: bind a project to a provider, map identities, pull and
push, resolve conflicts
([inventory](./inventory.md)). The scenarios below show that most useful
interactions need much less. They differ along three questions that vary
independently:

- **Direction.** Does information enter, leave, or both?
- **Durability of the link.** Is the external item referred to once, or
  kept in step?
- **Authority.** Whose record prevails about which fact?

| # | Scenario | Direction | Link | Authority question |
|---|---|---|---|---|
| S1 | External issue reference | none (a pointer) | kept as a reference | None: the reference is evidence of intent, not a copy |
| S2 | Importing work | in, once | dissolves after import | Who decided the imported text is the Objective? |
| S3 | Publishing progress | out | per event | Who may tell a third party what, and with whose consent? |
| S4 | Bidirectional synchronisation | both, continuous | durable mapping | Field-by-field ownership, conflict resolution |

### S1. External issue reference

A requester says "do what GH-123 asks". The Undertaking carries a
reference to the external item. Nothing is copied and nothing is kept in
step. Later readers follow the reference.

- **Needs:** a stable way to write the reference (a URL is usually enough)
  and a place to keep it with the intent.
- **Does not need:** credentials, a provider abstraction, a mapping store,
  conflict handling.
- **Model fit:** the reference is part of
  [proportionate traceability](../../architecture/domain/decisions-and-operational-history.md#proportionate-traceability):
  it records who requested the work and why. It is a pointer into
  [strategic coordination](../../architecture/domain/strategic-coordination.md),
  which "exists wherever work is coordinated, whether it is kept in a
  tracker, a planning document or a conversation".
- **Inherited precedent:** `ExternalRef` in the package and the
  "pending origin" binding in Core ([inventory](./inventory.md#external-references)).
  The pending-origin binding no longer has a producer or a consumer
  ([history](./history-and-uncertainties.md#the-origin-seam)).

### S2. Importing work

An operator points at an epic in Jira, or at a Markdown backlog, and
asks for its items to become proposed Work Packages or the brief of a
Mission. The external text is read once, the operator confirms, and from
then on the Mission's own artefacts are the working record. S1 remains as
a reference back.

- **Needs:** read access to the source, a way to present what was read
  for confirmation, and S1's reference.
- **Does not need:** push, a durable mapping, conflict handling.
- **Model fit:** "considered is not established"
  ([strategic coordination](../../architecture/domain/strategic-coordination.md)).
  An imported item is material for establishing an Undertaking; the
  establishing act is the operator's, not the import's.
- **Inherited precedent:** `sync pull` and Core's brief-intake files
  (`.kittify/ticket-context.md`, `.kittify/pending-origin.yaml`), which
  the built-in specify prompt still tells agents to delete after intake.

### S3. Publishing progress

When a Work Package is accepted, or a Mission lands, a comment or status
change appears on the external item. Information leaves the project.

- **Needs:** write access under someone's credential, a decision about
  what may leave the project, and the S1 reference to know where to write.
- **Does not need:** a mapping beyond S1's reference, pull, conflict
  handling.
- **Model fit:** this is "told" (distribution), not "kept"
  ([five things about history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history)).
  The external tracker becomes a recipient. It does not become the
  history, and a successful post establishes nothing about completeness.
- **Inherited precedent:** `sync push` and the egress consent gate of
  issue #3108 ([inventory](./inventory.md#egress-consent)). The gate is
  the one piece of the inherited design that S3 needs in some form: who
  may send what to whom.

### S4. Bidirectional synchronisation

Spec Kitty's Missions and an external tracker are kept in step, in both
directions, over time. Either side may change a field; changes are
merged.

- **Needs:** everything above, plus a durable identity mapping, a
  per-field statement of which side prevails, change detection,
  conflict handling and a record of what was resolved how.
- **Model fit:** the hardest case for the model.
  [Authority over a meaning follows its domain](../../architecture/domain/decisions-and-operational-history.md#authority-over-recorded-meanings),
  so a field owned by the external system is not Spec Kitty's to
  overwrite. Two records of the same work's standing also invite the
  confusion the model warns against: current state is not history, and
  neither copy establishes the other's correctness.
- **Inherited precedent:** the package's ownership policies
  (`external_authoritative`, `spec_kitty_authoritative`, `split`), its
  conflict resolution and `SyncEngine`
  ([inventory](./inventory.md#field-ownership-and-conflicts)). That design
  is the most reusable knowledge in the package, and the least used: Core
  exercised it only for local providers.

A further case sits beside the four: **an external tracker as the
coordination arrangement itself**. An earlier agent programme appears to
have driven its own work from a Beads graph, with Spec Kitty's
tracker integration constrained so that it could not close or assign the
programme's items ([history](./history-and-uncertainties.md#relationship-to-the-retired-agent-programme)).
That is not interoperability with a user's tracker. It is one realisation
of [operational coordination](../../architecture/domain/operational-coordination.md)
borrowing another tool's records, and it should be judged as such.

## Existing tools that could realise the scenarios

Evidence of availability, gathered by web search on 17 December 2026 and
not tried. Listed so that a design session can ask whether Spec Kitty
needs to own any adapter at all.

| System | Realisations available outside Spec Kitty |
|---|---|
| GitHub issues | The `gh` CLI; GitHub's MCP server |
| Jira (and Confluence) | Atlassian's Rovo MCP server, hosted, OAuth 2.1 or API token, generally available; reported to serve Cloud only ([repository](https://github.com/atlassian/atlassian-mcp-server)) |
| Linear | Linear's hosted MCP server, `https://mcp.linear.app/mcp`, OAuth; the earlier community server is deprecated in its favour |
| monday.com | A hosted Platform MCP server, `https://mcp.monday.com/mcp`, and an open-source local package `@mondaydotcomorg/monday-api-mcp` ([repository](https://github.com/mondaycom/mcp)) |
| Beads | The `bd` CLI itself, a git-backed graph tracker designed for agents, with its own agent setup (`bd setup claude`) ([repository](https://github.com/steveyegge/beads)) |
| Markdown files | No adapter: files in the repository are read and written directly |
| Workday | Not searched |

**Inference.** For S1 to S3, an agent harness that already holds one of
these MCP servers or CLIs can perform the interaction under the user's own
credentials, with consent asked by the harness. What Spec Kitty would add
is the *content* (what is worth publishing, the reference to keep) and
the *governance* (whether it may leave the project), not the transport.
This is consistent with
[ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md)
section 1, which gives Core "native delivery of relevant material to
actors and harnesses", and with its exclusion of "unnecessary central
mediation".

## Questions for a later design session

For the Architect, and for Operation Open Channel. None is answered here.

1. **Which scenarios are wanted?** S1 to S3 may cover the stated
   interest (Jira, monday.com, Workday, Markdown, GitHub issues, Beads)
   without S4. Is bidirectional synchronisation wanted by anyone, or was
   it inherited from the hosted product?
2. **Where does an external reference live?** With the Undertaking, the
   Mission, the Work Package, or wherever the requester wrote it? Is a
   URL enough, or does a reference need a provider and an identifier
   that survive a URL change?
3. **Who owns the adapter?** Spec Kitty, the harness (an MCP server or
   CLI the user already has), or an independent component? The inherited
   answer was a shared package; its upstream is gone.
4. **What does consent attach to?** The inherited gate keyed refusal on
   the project. Is consent a governance matter (Charter, contextual
   governance), a harness permission, or a project setting?
5. **Which record prevails?** For any field kept in two places, is
   per-field ownership (the package's `split` policy) the right shape, or
   is the simpler rule that the external tracker is told and never
   reconciled?
6. **Is an external tracker ever a coordination arrangement?** If an
   organisation coordinates in Jira, does Spec Kitty execute Work
   Packages defined there, and how does that relate to
   [D-12, composability](../../architecture/domain/guarantees.md#design-qualities-d-01-to-d-27)?
7. **What is the smallest first increment?** S1 alone (keeping a
   reference) needs no credentials and no adapter. Is it worth stating
   as a guarantee before anything else is built?

## Sources

- Inventory and history pages of this operation, and the evidence they
  cite: [inventory](./inventory.md),
  [history and uncertainties](./history-and-uncertainties.md).
- Web search, 17 December 2026, for the tools table; links as given.
