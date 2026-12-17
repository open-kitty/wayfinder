---
okf_version: "0.2"
title: "Operation Open Channel: the commission as given"
description: "The research commission of 17 December 2026 for interoperability with external systems of work, as relayed in condensed form by the dispatching session, with its working rules."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, interoperability, events, trackers, open-channel]
related:
  - research/operation-open-channel-2026-12
---

# Operation Open Channel: the commission as given

Given on 17 December 2026 by the dispatching session of the lab of [the Architect's delegate]
to its research session OC-1. The dispatcher relayed it as the commission
of [the Architect], with engineering oversight by
[the Architect's delegate], and described its own text as "condensed
faithfully". This page therefore keeps the commission **as relayed and
condensed**, not as [the Architect] wrote it. The research session did not
receive it from [the Architect] directly; the attribution is the
dispatcher's. Designations are replaced by neutral phrases in square
brackets, as on earlier records
([open-kitty/wayfinder#51](https://github.com/open-kitty/wayfinder/pull/51)).

## The commission, as relayed

**Type.** Architectural reconnaissance and capability investigation.
Destination: Wayfinder.

**Objective.** Investigate interoperability between the Open Kitty
productivity ecosystem and external systems through which people describe,
organise, commission, monitor and manage work. Establish the problem-domain
responsibilities, relevant existing capabilities, representative
collaboration scenarios and architectural questions required for a
subsequent design session. It is *not* a commission to replace
spec-kitty-tracker with an equivalent implementation.

**Guiding question.** How can independently useful systems of work
collaborate without becoming unnecessarily responsible for one another's
internal operation?

**Context.** The inherited spec-kitty-tracker package provides a canonical
issue model, connector protocol, ownership policies, conflict resolution
and synchronisation; Core consumes only a subset (local Beads and FP
integrations). A sibling operation, Operation Loose Ends, handles the
incumbent implementation, the consequences of retiring it and the recovery
of knowledge from it; this operation is not to duplicate that removal
investigation.

**Working hypotheses, to investigate and not to assume.** Distinguish:
(a) outbound communication of operational occurrences; (b) inbound
acquisition of external work information; (c) establishment and
commissioning of undertakings; (d) optional reconciliation between
independently maintained representations.

**Research streams.**

- **A, outbound communication.** How operational occurrences become
  available to interested external consumers without the originating
  system acquiring responsibility for their external representations.
  Existing event types and production boundaries; the Events ledger
  against event distribution; subscription, retrieval, filtering, replay;
  correlation with external records; occurrence against notification or
  projection; realised, intended but unavailable, or needing new
  capability. Consumers: a Jira issue updater, a GitHub Issues
  integration, a programme dashboard, a Markdown status publisher,
  several independent consumers of the same occurrences. Allocation of
  responsibility for delivery failure, retries, duplicates, ordering,
  replay, credentials, rate limits and external unavailability. Do not
  assume exactly-once delivery or compulsory centralised integration
  management. Test the hypothesis that operational execution can stay
  independent of external tracker availability, and find legitimate
  counterexamples.
- **B, inbound acquisition and intake.** Jira, GitHub issues, Monday,
  Workday, repository Markdown, Beads and local tools. Existing retrieval
  capabilities. Distinguish discovering, interpreting a request,
  identifying an objective, establishing an undertaking, commissioning
  execution, recording external references and provenance, and
  establishing an ongoing relationship with an external record. Can
  existing tools and capable contributors do this without a dedicated
  integration subsystem? Human, capable agentic and constrained harness
  contributors. Retrieving a ticket does not authorise its execution.
- **C, correspondence and change.** One ticket to several undertakings,
  several to one, one undertaking to several systems; external changes
  after establishment; cancellation or amendment requests; external
  status changes that do not alter operational state; deliberate
  bidirectional synchronisation. Distinguish identity, external
  reference, correspondence, provenance, authority, field ownership and
  reconciliation. Do the incumbent's canonical model, ownership policies
  and conflict concepts meet genuine recurring needs? No universal issue
  representation by default.
- **D, authority, information and governance.** Permission to retrieve
  and to disclose; authority to commission, amend, or update an external
  record; applicable governance; credentials and configuration; historical
  evidence of external interactions. Permission to perform an API
  operation is not authority to make the decision it represents.
  Proportionate disclosure. Charter may state expectations about external
  interactions; do not assume Charter performs or owns them.
- **E, architectural alternatives.** (1) external tools used directly by
  contributors; (2) native harness integrations; (3) independently useful
  connector capabilities; (4) event-consuming publication adapters; (5) a
  separately deployable interoperability system; (6) compositions. Assess
  against the scenarios, independent utility, operational coupling,
  authority boundaries and practical complexity. Inbound and outbound need
  not share a component, protocol, lifecycle or deployment. Identify what
  external systems already provide.

**Deliverables.** A reviewable research contribution in Wayfinder:
inventory, scenarios, current architectural correspondence, evidence of
realised Events and retrieval capabilities, gaps and uncertainties,
responsibility and authority distinctions, alternatives and trade-offs,
questions requiring an architectural decision; editable Mermaid diagrams;
sources preserved; evidence told apart from inference. Recommendations are
candidates for discussion, not accepted direction.

**Non-objectives.** Implementing integrations; retiring the tracker
package; a universal issue schema; commissioning a service prematurely;
reconstructing the former SaaS transport; requiring all external systems
to synchronise; compulsory mediation where existing tools suffice;
changing Events, Charter or Core production contracts; treating the
incumbent tracker as the specification.

## Working rules the dispatcher attached (summarised)

- Read other repositories read-only; do not work around a refused
  permission.
- Use public documentation for external systems; call no API that needs
  credentials the session does not hold.
- Tell apart accepted architectural direction, current implementation,
  external capability and proposed design.
- Open a draft research pull request in Wayfinder, following its
  conventions, and report to the dispatcher.
