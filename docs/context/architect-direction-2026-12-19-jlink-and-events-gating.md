---
title: "jlink, and release gating of the Events macOS journey: direction of 19 December 2026, as relayed"
description: "The operator's two rulings of 19 December 2026: jlink is not reopened; Events keeps its JVM journey qualified and reconsiders macOS release gating against actual platform risks."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, distribution, jvm, jlink, events, macos, release]
authors:
  - The operator, as relayed
related:
  - context/founding-sources
  - context/architect-direction-2026-12-18-native-distribution
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
  - context/glossary
---

# jlink, and release gating of the Events macOS journey: direction of 19 December 2026, as relayed

> [!NOTE]
> **Source record.** Two rulings by the operator ("[the Architect]" in the
> relay), given on 19 December 2026.
>
> - **Times.** They are the dispatcher's, approximate, and not
>   reconciled. The relay dates the rulings to about 07:00 UTC, but
>   relays them in a message of about 06:54 UTC, and this page was first
>   committed at 06:57 UTC. The rulings must precede their relay, so at
>   least one of these times is wrong or not in UTC.
> - **How they were given.** In the conversation of the Custodian Lab
>   dispatcher (session `session_01JuXv6cg26yznKQNC1qFdou`).
> - **How they reached this page.** The dispatcher relayed both rulings to
>   the research session that prepared this page, in one message of about
>   06:54 UTC. That session did not read the conversation and copied the
>   texts from the relay.
> - **What was changed.** The quotations are unchanged. The headings and
>   the bracketed context lines are the recording session's.
>
> **Standing.** The rulings are not confirmed in a public record. Under the
> [glossary](./glossary.md#responsibility-and-authority), the operator's
> position confers no architectural authority. This page is not edited to
> track later decisions.
>
> **What they bear on.**
>
> - [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md),
>   Accepted on 19 December 2026. Its open question 5 asks whether a
>   macOS JVM journey must gate a release. Charter runs its macOS journey
>   without gating ("Keep macOS, not gating";
>   [the record of 18 December](./architect-direction-2026-12-18-native-distribution.md),
>   section 11). Events #353, as relayed, made its macOS journey gating.
> - **The second ruling**, as relayed, asks Events to reconsider that
>   gating against actual platform-specific risks. Its quoted text does
>   not name Events or macOS; tying it to the Events macOS journey is the
>   relay's.
> - **Pending.** As relayed, the Events session is preparing that
>   analysis. Neither ADR-0010 nor the record of 18 December is changed
>   by this page.
> - **If the analysis changes** what "a qualified JVM journey on every
>   supported OS" means for gating, that is for a new ADR, not an edit of
>   ADR-0010. Accepted ADRs are immutable under
>   [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

## 1. jlink

[Item 3 of a list; the dispatcher did not relay the other items.]

> "3. jlink: Do not reopen this distribution alternative. The JVM
> distribution direction is sufficient for our current objectives.
> Revisit only when actual consumer needs justify additional packaging
> machinery."

## 2. Release gating of the Events macOS journey

> "Retain qualification of the supported JVM consumer journey, including
> meaningful ledger locking, replay and shutdown behaviour. Reconsider the
> necessity and frequency of release gating against actual
> platform-specific risks. Do not reintroduce native distribution
> requirements or arbitrary performance thresholds."
