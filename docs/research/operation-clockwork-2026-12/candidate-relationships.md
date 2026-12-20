---
okf_version: "0.2"
title: "Operation Clockwork: candidate relationships with the four external systems"
description: "A candidate relationship for Kestra, Garrison, Muster and Studio on the Operator's three-way distinction, with alternatives, dissent and uncertainty. Not decisions."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, external-systems, kestra, garrison, muster, studio, candidate]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/external-systems
  - context/architect-answers-2026-12-20-clockwork
---

# Operation Clockwork: candidate relationships with the four external systems

*Research evidence, added on 20 December 2026 after the
[record](./README.md) was written. Candidates for the Architect and
[the navigator] to revisit, not decisions. Nothing here adopts,
integrates or supports any external product, commissions any work, or
is a 4.0.0 matter.*

## The Architect's ruling of 20 December 2026

After this page was written, the Architect ruled on it
([rulings of 20 December](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#109--external-systems)):

> Accept architectural reference as the current standing of all four
> systems.
> Preserve their different prospective uses, particularly Muster's
> behavioural research capabilities separately from its existing Spec
> Kitty adapter, and Studio's potential as an independent presentation
> consumer.
> No officially supported integration is established.

What follows for this page, as the landing session reads it:

- **Standing.** Architectural reference is now the **current standing**
  of Kestra, Garrison, Muster (both parts) and Studio, not only a
  candidate. The candidates table below is kept as written, with its
  alternatives, counter-views and uncertainty: they describe the
  prospective uses the ruling asks to preserve.
- **Prospective uses kept apart.** Muster's behavioural research and its
  static Spec Kitty adapter stay two rows. Studio's row keeps its
  reading as a possible independent presentation consumer. The "for now"
  on those rows marks a prospective use, not a second standing.
- **No officially supported integration** is established for any of the
  four. Nothing is adopted, integrated or commissioned by the ruling.
- The ruling does not settle this page's readings of the three
  relationships, which stay the page's
  ([Dissent and limits](#dissent-and-limits)).

## Why this page exists

The record laid out options per system and recommended none, because
its scope was unconfirmed. The Operator has since asked for more
([answers, as relayed](../../context/architect-answers-2026-12-20-clockwork.md)):

- "Recommend candidate relationships for each external system,
  preserving alternatives, dissent and uncertainty."
- "Distinguish architectural reference, independent contractual
  interoperability and officially supported integrations. No external
  integration commitment is made by this research."
- "Muster's static Spec Kitty adapter and its broader behavioural
  research capabilities should be considered separately."
- "No external product adoption, integration or implementation is
  authorised."

The evidence for every statement about a system is on
[the external-systems page](./external-systems.md), with its labels and
its limits. This page adds no new evidence.

## The three relationships, as read here

The Operator asks that three relationships be distinguished, and gives
their names only. This page uses them in place of the addendum's three
(reference, supported external instrument, future implementation). The
readings below are this page's (**[Interpretation]**) and are kept
thin on purpose: they build no obligation into a term that the Operator
did not put there.

| Relationship | Read here as |
|---|---|
| **Architectural reference** | The system is read for what it shows about a problem. Nothing of ours depends on it or is shaped to fit it. Used here to mean reading *and nothing more*. |
| **Independent contractual interoperability** | Two independently developed things work together through a published contract, with neither built for the other and no commitment by either to the other. |
| **Officially supported integration** | The ecosystem commits to the combination. None is made, proposed or a candidate here. |

**What the second reading leaves open.** For an outside tool to
interoperate through a contract of ours, there has to be a contract of
ours. Whether a given schema or interface *is* one is not something
this page can say. It is already open elsewhere
([the record, section 7](./README.md#7-reconciliation-with-operation-keystone-and-the-dispositions-of-20-december)),
and this page asks for nothing to be done about it.

**A fourth thing that is not a relationship.** An environment's
operator may choose to work through an external tool. The glossary
already has this: an operator "states intent and the bounds of an
environment (for example, which instruments its sessions use)", and
such a ruling "governs how work is done in that environment, not what
Wayfinder intends." That is a choice of instrument by one environment.
The ecosystem enters no relationship by it.

## Candidates

Standing of all of it: **[Interpretation]**. Each row gives a
candidate, the alternatives with what would have to be true for them,
the counter-view on record, and what is uncertain.

| System | Candidate | Why | Alternatives, and what each would need | Counter-view on record | Uncertainty |
|---|---|---|---|---|---|
| **Kestra** | **Architectural reference.** | It shows two separate guards on recursion and a durable wait for a person, and its conveniences can be read against the rules already decided on silence, takeover and exclusivity. Nothing of ours needs it. | *An instrument one environment chooses* (not a relationship of the ecosystem's): Kestra starts and watches work that an existing capability carries out. It would need a stated boundary (Kestra decides no transition of ours), an answer on which of our references a run carries, and a minimal flow kept free of our lifecycle, which is a discipline someone maintains. *Independent contractual interoperability:* set aside; nothing of ours is a contract Kestra consumes. *Officially supported integration:* not a candidate. | The opposed review of the record: taking Kestra's plumbing without its semantics "is not cleanly achievable", since the plumbing is declared inside flows. This page agrees and says so. | Nothing was run. The finer cycle behaviour was read in a development head. Which controls are commercial follows the documentation's own tags, which are inconsistent in one place. |
| **Garrison** | **Architectural reference.** | Its written rationale and specifications give worked answers on activation, capacity, scoped environments and a sealed tool surface, with the alternatives it rejected. Its author names the specifications as the reusable part. | *Independent contractual interoperability:* set aside; it would need a correspondence between its ticket and a Work Package, which does not exist, and its guarantees rest on its own persistence. *Officially supported integration:* not a candidate. | The opposed review of the record: Garrison's shape "resembles the dispatcher-and-delegate part of Cloud Kitty" more than the first draft allowed. That argues for reading it closely. It does not argue for more than reading. | One person's system over about two months. Its memory benefit is unvalidated by its own account. History and releases were not read. |
| **Muster, the static Spec Kitty adapter** | **Architectural reference, for now.** | It validates profiles against a schema pinned by commit and digest, and that schema differs from the one RC9 ships. Until a profile schema is offered as a contract, Muster's pin is its own affair. | *Independent contractual interoperability*, with Muster as the consumer: this is what it would be if the profile schema were a contract others may rely on. Whether it is belongs to an open decision (Keystone's D1) that this page does not touch. *A compulsory gate:* excluded by the addendum. *A replacement for Charter's own validation:* not a candidate. | The opposed review of the record: Muster is better understood as a consumer "of Spec Kitty's own schema" than as an instrument, and its pinning "is deliberate". The review of this page: calling it interoperability *already* would assert a contract that has not been decided. | Not run against RC9's schema; its refusal is inferred from reading its source. Most of its profile rules are its own conventions. |
| **Muster, the behavioural research** | **Architectural reference.** | How a checking tool guards against its own false assurance: controls that must fail, a marker on replayed results, a register of its own known gaps. It does not cover Spec Kitty profiles. | *Independent contractual interoperability* and *officially supported integration:* set aside; nothing of ours is checked by it. | None recorded. | Nothing was run. Whether it would say anything about our agent definitions was not examined. |
| **Studio** | **Architectural reference, for now**, for keeping presentation apart from retrieval and vocabulary out of components. | The Operator's answer 3: "Independent status consumers are intended." This page reads Studio as one such consumer in kind; that reading is the page's, not the Operator's. But the contract it pins is not on Core's main today, and it fixes lanes and phases as closed lists. | *Independent contractual interoperability*, as an independent status consumer: this is what it would be once a contract for such consumers exists that keeps "the open lifecycle vocabulary". Whether and where one exists was not established. *The realisation of our presentation responsibility:* not a candidate. | The opposed review of the record held the closed lane list in a published status contract to be "a live inconsistency with an owner". The record checked Core's main and did not find the contract there, so it reports the finding as unestablished. | One commit; unpublished packages; conflicting licence statements; hosts are placeholders. |

## What the candidates have in common

- **Every candidate is architectural reference.** Two are "for now",
  because what they would otherwise be depends on a question that is
  open on our side.
- **No officially supported integration is a candidate for any
  system.** The Operator's text makes no integration commitment and
  authorises none.
- **Nothing is commissioned.** Where a candidate names something that
  would have to be true, it names a condition, not a task.
- **Sequencing is unchanged.** The Operator's text says to "complete
  and reconcile the architectural research, continue the 4.0.0
  qualification, and subsequently investigate external integration
  where justified."

## Dissent and limits

- **On the framing.** The opposed review of the record held that
  reading a system is implied by any other relationship, and that the
  earlier framing had no place for "no relationship" or for a consumer
  of ours. The Operator's three-way distinction gives the consumer case
  a place. "No relationship" still has no name; this page uses
  "architectural reference" for reading and nothing more.
- **On this page.** A second opposed reading was made of this page and
  of the section that introduces it. What it found, and what was done,
  is in the
  [record](./README.md#review-of-this-addition).
- **The candidates rest on reading, not use.** Nothing was installed,
  run or integrated, and each system's limits on
  [the external-systems page](./external-systems.md#what-was-not-established)
  apply unchanged.
- **The readings of the three relationships are this page's.** If the
  Operator meant them otherwise, the rows for Muster's adapter and for
  Studio are the ones that would move.
