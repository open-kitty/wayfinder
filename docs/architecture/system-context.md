---
title: System context of Core
description: "A proposed system-context view: Core, the Spec Kitty command line, with its users and the components around it - Charter, Open Packs, Events and Doc Kitty."
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Explanation
tags: [system-context, ecosystem, core, charter, events, open-packs, doc-kitty, proposal]
related:
  - architecture/logical-architecture
  - architecture/ecosystem-portfolio
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
  - plans/roadmap
  - plans/open-decisions
sidebar:
  order: 4
---

# System context of Core

*View: system context, at the level of the ecosystem's components. A
proposal.*

> [!NOTE]
> **Proposed, not ratified.** This view was asked for by the Operator's
> ruling D4 of 25 December 2026 ("draft a small system-context view for
> Wayfinder"), confirmed first-hand by the Operator on 26 December 2026, in the Operation Curator session. It was first relayed to the Core documentation
> reconnaissance and recorded in its debrief (*evidence*:
> [`open-kitty/spec-kitty@f86ddb69:kitty-ops/research/01MAQBMWGQCHC7EC8QG73S1K32/debrief/core-docs-debrief.md`](https://github.com/open-kitty/spec-kitty/blob/f86ddb69ff98661e660f1fc5325b9dcd8b2449cd/kitty-ops/research/01MAQBMWGQCHC7EC8QG73S1K32/debrief/core-docs-debrief.md),
> Part D.1). Accepting or rejecting it is the Architect's. It adds no
> responsibility, decides nothing that the pages it links to do not
> already decide, and adds no release prerequisite.

The view places Core, the Spec Kitty command line, among the people and
agents who use it and the components it works with. It is a context view:
it shows what lies around Core and what passes across each boundary, not
how any component is built. What each component is for is decided on
[who owns what in the ecosystem](./logical-architecture.md#who-owns-what-in-the-ecosystem);
what Open Kitty maintains is on the
[ecosystem portfolio](./ecosystem-portfolio.md). Where this page and those
differ, they prevail.

It replaces, for Wayfinder's purposes, the context diagram in Core's own
documentation, which the reconnaissance proposes to retire (debrief,
Part A.4).

## The view

```mermaid
flowchart TB
  people["People<br/>adopter, Operator, contributor, reviewer"]
  agent["Agents, in their harnesses"]
  core["<b>Core</b><br/>the Spec Kitty command line<br/>executes work on supplied definitions"]
  charter["<b>Charter</b><br/>establishes and supplies applicable<br/>governance and executable definitions"]
  packs["<b>Open Packs</b> and other authors<br/>author methodology and Mission Types"]
  events["<b>Events</b><br/>records facts; owns their persistence<br/>(read and write services)"]
  dockitty["<b>Doc Kitty</b><br/>documentation and publishing framework"]

  people -- "establish governance;<br/>decide" --> charter
  people -- "run and steer work" --> core
  agent -- "perform<br/>attempts" --> core
  core -- "guidance, in<br/>the harness's<br/>native form" --> agent
  agent -- "may ask what applies,<br/>without Core" --> charter
  core -- "consults governance and<br/>definitions (Charter's client)" --> charter
  packs -- "offers material for<br/>registration" --> charter
  core -- "writes and reads facts,<br/>only through the services' clients" --> events
  dockitty -. "renders published<br/>documentation" .-> people
```

*The arrows are collaborations, "not mandatory live calls for every
operation"
([who owns what](./logical-architecture.md#who-owns-what-in-the-ecosystem),
D8). The dotted arrow is not a runtime relation of Core's.*

## The elements

| Element | What it is for | The boundary it keeps |
|---|---|---|
| **People**: adopters, the Operator, contributors, reviewers | Answer for undertakings; establish governance through Charter; take the decisions that are theirs | — |
| **Agents, in their harnesses** | Perform attempts; receive guidance in the harness's native form ([harness adaptation](./logical-architecture.md#harness-adaptation)); may also consult Charter directly, without Core ([useful without a Mission](./logical-architecture.md#useful-without-a-mission)) | — |
| **Core**, the Spec Kitty command line | "Executes work on supplied definitions"; owns operational failure handling and the operational decision on transitions | Supplies no governance; authors no methodology; holds no ledger of its own |
| **Charter** (`spec-kitty-charter`) | Establishes and supplies applicable governance and executable definitions; publishes its technical contract for each release | Runs no machine; judges no outcome; is not a second authority for execution |
| **Open Packs** and other authors | Author methodology, Mission Types, procedures and other reusable material | Acceptance and applicability are Charter's; whether a project adopts the material is the adopter's |
| **Events** (`spec-kitty-events`) | Records attributable operational facts with continuity and consistency, through its read and write services and their published contracts; owns the persistence of those facts | Judges no lifecycle legality ([described below](#events-persistence)) |
| **Doc Kitty** | Generic documentation and publishing framework; Wayfinder's site is built with it | Independently useful; no runtime dependency of Core ([portfolio](./ecosystem-portfolio.md#the-intended-portfolio)) |

The quotations are from the
[logical architecture](./logical-architecture.md#who-owns-what-in-the-ecosystem).
The Events service is the Java backend with an OpenAPI description and a
generated client, as Charter's is
([logical architecture](./logical-architecture.md#contracts-and-the-direction-of-adaptation),
*since 24 December 2026*).

### Events persistence

**Decided** in direction by the Architect's rulings of 25 December 2026
([persistence and continuity](../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md);
[persistence and checkout independence](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md)).
In this view it reads as follows:

- **Service-owned.** The Events services own persistence and the layout of
  their storage. Core does not know where a ledger lives.
- **Configurable.** The Operator or the deployment selects the persistence
  arrangement through service configuration. A single configured state
  directory per repository is enough for the current rebuild; other
  arrangements are future design (`spec-kitty-events` issue 417), not
  commissioned. A Git-backed arrangement is permissible, chosen by
  configuration; in every arrangement Core makes no status Git commits.
- **Through the clients only.** Core writes through the write service's
  client and reads through the read service's client, and addresses
  records by Mission identity. It determines no ledger path, makes no
  status-specific Git commit and does not depend on checkout topology for
  recording.
- **Continuity, not necessarily portability.** Recovering authoritative
  history through the configured arrangement is essential. Whether that
  history travels with a clone depends on the arrangement selected.

## What the view leaves out

- **The execution service.** *Since 30 December 2026* the direction is a
  persistent operational execution service with Core's command line as one of
  its consumers
  ([source record](../context/architect-disposition-2026-12-30-execution-service.md)).
  This view still draws Core and its command line as one element. The service
  is Core's own executor made persistent
  ([approval](../context/architect-approval-2026-12-30-execution-service.md)),
  and how this view should show that is not yet drawn.
- **Product composition and provisioning.** Selecting, combining,
  acquiring, installing and configuring components is a product role, not
  a Core responsibility
  ([composition, provisioning, operation and consumption](./logical-architecture.md#composition-provisioning-operation-and-consumption)).
  It is not drawn here, because
  [ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md)
  is still Proposed.
- **Presentation.** Interfaces that compose authoritative information
  without becoming a second authority combine Charter's meaning with
  Events' facts; they are not drawn around Core in this view.
- **Places of work.** The repository and forge on which contributions are
  made.
- **Product-line names.** The classification into Build Kitty, Brain Kitty
  and Team Kitty (with Team Kitty's "Multiplayer Mode") is not used. *History:*
  it described Open Kitty's offerings in the components' own documentation
  until the Operator retired it on 25 December 2026 (debrief, executive
  summary and Part C.2; ruling D1, confirmed first-hand by the Operator on 26 December 2026, in the Operation Curator session). The
  [ecosystem portfolio](./ecosystem-portfolio.md) takes its place.

## Open for the Architect

Neither question is decided by this page.

- **Are places of work external systems?** If they are, they belong in this
  view. Custody is not in question: it is a responsibility, seated in the
  [work context](./domain/work-context.md) (**Decided**,
  [disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.3; for undertaking custody,
  [answers of 28 December 2026](../context/architect-answers-2026-12-28-left-luggage.md)).
- **Is the harness an actor or a system?** The view draws agents in their
  harnesses as one actor. Related, and decided:
  [harness adaptation](../plans/open-decisions.md#harness-adaptation-and-native-delivery).
