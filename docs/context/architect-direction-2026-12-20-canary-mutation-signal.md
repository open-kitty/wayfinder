---
title: "Operation Canary: the Operator's disposition, as relayed"
description: "The Operator's disposition of 2026-12-20 on Charter's mutation testing after Operation Canary, relayed by the Cloud Kitty Root Dispatcher."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [source-record, direction, charter, assurance, mutation-testing, canary]
authors:
  - The Operator, as relayed
related:
  - context/founding-sources
---

# Operation Canary: the Operator's disposition, as relayed

> [!NOTE]
> **Source record, relayed.** The Operator's disposition of 20 December
> 2026 on Operation Canary's findings. Its source, as the brief gives it:
> "the Operator in the Cloud Kitty Root Dispatcher session, 20 Dec". The
> Root Dispatcher passed it to the curator session that prepared this
> page, in that session's brief, as seven numbered points and a closing
> sentence. **The recording session did not receive it from the Operator
> directly**, and the brief does not say whether the wording is the
> Operator's own or the Dispatcher's summary. It is copied below
> unchanged, except that its list is given as a numbered list.
>
> **Standing.** It is the Operator's direction on how Charter's work is
> done. Under the [glossary](./glossary.md#responsibility-and-authority),
> such a ruling governs work in that environment, not what Wayfinder
> intends; it decides no architectural question here and approves
> nothing. It is not confirmed in a public record. What it acts on is
> recorded as evidence in
> [Operation Canary](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-canary-2026-12.md).
>
> **Terms in it.** "R5" is recommendation R5 of the Forward Bearings
> addendum in Charter's repository. "Keystone" is named as given; this
> page does not say what it refers to. This page is not edited to track
> what Charter does with the disposition.

## The disposition

1. A monthly owned review Op, preceded by a full sweep; revisit the
   cadence after several cycles.
2. Targeted mutation testing is permitted in research, implementation and
   review where it yields meaningful evidence. It is not mandatory or
   definition-of-done. Canary's local runs are accepted.
3. The full sweep is report-only. The missing-report failure and
   informative statistics are kept. Numeric floors are retired as
   blocking gates. Storage stays in the sweep, because R5's justification
   is contradicted.
4. Investigate a measurement scope that credits cross-module and contract
   tests. No blanket adapter exclusions without established
   qualification.
5. Start with existing reports and lightweight human-readable triage.
   Deltas, equivalence suppression and other machinery wait for a
   demonstrated need.
6. Commission the storage-integrity and profile-inheritance remediation,
   scoped by behavioural guarantees.
7. Minor findings go to contextual triage. Redundant implementation and
   typed factories go to Keystone. No coverage manufactured for
   unjustified machinery.

The objective is Charter's engineering integrity, not its mutation score.
