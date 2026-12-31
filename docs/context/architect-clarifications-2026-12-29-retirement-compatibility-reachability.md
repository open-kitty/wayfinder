---
title: "Retirement order, compatibility and reachability: the Architect's clarifications of 29 December 2026"
description: "First-hand: competing mechanisms go before or with the transfer, compatibility follows actual consumers, and deployable does not mean reachable or durable."
doc_status: active
updated: 2026-12-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, clarification, retirement, compatibility, deployment, charter, events]
authors:
  - The Architect, first-hand (the answers)
  - A local agent session (the wording put to the Architect, and this record)
audience:
  - profile: architect
    guidance_text: The three clarifications as you confirmed them, and what each leaves open.
  - profile: kitty-maintainer
    guidance_text: The words to cite when you retire a mechanism, weigh a compatibility obligation or plan where a service runs.
related:
  - context/founding-sources
  - context/principles
  - context/architect-guidance-2026-12-26-delivery-and-preservation
  - plans/roadmap
  - plans/open-decisions
---

# Retirement order, compatibility and reachability: the Architect's clarifications of 29 December 2026

> [!NOTE]
> **Source record.** The Architect gave an engineering handover to a local
> agent session on 29 December 2026 and asked it to align Wayfinder with it.
> The handover is internal and is not quoted here. The session prepared three
> clarifications in its own words and put them to the Architect in its
> question dialog. The Architect answered first-hand. The questions and
> answers are below; omissions are marked `[...]`.
>
> **Standing.** Direction. It approves no page, accepts no decision record,
> commissions no work and sets no release prerequisite
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Not edited to track later decisions.

## The clarifications

### 1. Retirement order

> A mechanism that competes for authority with its successor, or bypasses it, is retired before the transfer or together with it, not afterwards. Other obstacles are removed beforehand where they materially complicate the receiving side. Unrelated clean-up is scheduled on its own value. The guarantee and a working route remain until the replacement is available; where the old mechanism is the only route, the change is made in one step.

The words after the last semicolon are the session's addition. The question
said so, and the Architect confirmed the text with them.

### 2. Compatibility

> Compatibility obligations follow actual consumers, not version numbers. Release candidates and intermediate pack versions serve development and qualification; publishing one creates no support commitment. [...] A documented replacement or export is considered first; an automated migration, adapter or fallback needs a demonstrated consumer need. Commitments actually made, security, data integrity and safe handling of work in progress still hold.

The Architect chose to leave one sentence out of the published text. It is
marked `[...]`.

### 3. Reachability

> That a service can be deployed independently does not show that every environment can reach it, or that what it stores outlives that environment. For Charter, the open question is the smallest authorised way for a performer in a short-lived remote environment to consult it. Events is a separate question, because its records may have to outlive the environment. No hosting platform, public exposure or topology is chosen.

## The exchange

"(Recommended)" is the session's own mark on the option it advised.
The explanation shown with each option is not reproduced.

| Question | Options offered | Answer |
|---|---|---|
| "Retirement order. May Wayfinder publicly record this as your clarification of 29 December 2026?", with text 1 | "Yes, as worded (Recommended)"; "Yes, without our addition"; "Do not publish" | "Yes, as worded (Recommended)" |
| "Compatibility. May Wayfinder publicly record this as your clarification of 29 December 2026?", with text 2, the omitted sentence included | "Yes, as worded (Recommended)"; "Yes, without [...]"; "Do not publish" | "Yes, without [...]" |
| "Reachability. May Wayfinder publicly record this as your clarification of 29 December 2026?", with text 3 | "Yes, as worded (Recommended)"; "Only as open question"; "Do not publish" | "Yes, as worded (Recommended)" |

In the same dialog the Architect approved one new row on each of two approved
pages, the [Context hub](./README.md) and the
[changelog](../changelog/README.md): "Approve both rows (Recommended)". The question showed
the text of both rows and said that nothing else on those pages changes. Their
`verified` stamps are renewed on that answer. No other page is approved by it.

## What each leaves open

The recording session's reading, not a ruling.

- **Retirement order:** which mechanisms compete with a successor is
  established case by case, by the component that owns them.
- **Compatibility:** which consumers exist, and what they need. A version
  label settles neither.
- **Reachability:** both questions are on the
  [worklist](../plans/open-decisions.md#reaching-charter-and-keeping-events-records-from-a-short-lived-environment).
