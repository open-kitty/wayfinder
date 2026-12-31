---
title: "Shared operational context and authority: the Operator's consumer requirements of 28 December 2026"
description: "Consumer requirements added to Wayfinder #162 and #163, first-hand from the Operator: design only, deferred until after Departure II. Not an approved design."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, requirements, authority, delegation, shared-canvas, coordination]
authors:
  - The Operator, first-hand; the author of the attached text is not stated
audience:
  - profile: architect
    guidance_text: What a later design for authority provisioning and a shared canvas is asked to serve, and what it must leave alone.
  - profile: kitty-maintainer
    guidance_text: Requirements to know of, not work to start. Nothing here commissions a change in your component.
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-28-constraint-aware-delivery
  - architecture/domain/operational-awareness
  - architecture/domain/organisational-domain
  - plans/open-decisions
---

# Shared operational context and authority: the Operator's consumer requirements of 28 December 2026

> [!NOTE]
> **Source record.** The Operator attached this text first-hand on
> 28 December 2026, in the session that wrote this record, with the
> instruction quoted below. The attachment is kept whole in the second block.
> That block hashes to SHA-256
> `ee403ba3f4bc1c38a11af900f2ecf08329d2c4670af9b390187a3042b0cd9fbe` (UTF-8, one trailing newline).
>
> **Standing.** "Additional consumer requirements, not approved solution
> designs", in the Operator's words. They approve no page, accept no decision
> record, change no authority and commission nothing
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Not edited to track later decisions.

## The instruction, first-hand

```text
Reconcile the attached consumer requirements with #162 and #163 and their corresponding open design questions. Preserve the existing architectural boundaries and cross-link the issues where appropriate. These are additional consumer requirements, not approved solution designs.
Design only. Defer further investigation and implementation until after Departure II.
```

## The attachment, as received

```text
# Wayfinder — shared operational context and authority
## Design addendum for #162 and #163

**Date:** 28 December 2026  
**Disposition:** Operator-endorsed consumer requirements; design questions remain open. Revisit after Departure II.  
**References:** [#162 — Governance and authority provisioning](https://github.com/open-kitty/wayfinder/issues/162), [#163 — Multi-harness shared canvas](https://github.com/open-kitty/wayfinder/issues/163).

### Why now?

Recent dispatcher consultations describe two different constraints: Operator attention and decision-making in one environment; integration batch size, serial dependencies and repeatedly stale assurance in another. Constraints moved during the work. Crossed instructions, duplicated work and notification relays consumed attention.

These are reported operational observations and interpretations, not a controlled comparison or proof of the effectiveness of any proposed solution.

### Additional consumer requirements

**#162 — Authority and delegation**

- Discover who is responsible, who holds applicable authority, its scope and limits, what decisions remain reserved, and whether a delegation was changed or withdrawn.
- Distinguish relayed information, proposals, authorised decisions, recorded operational facts and platform-required consent. Preserve provenance, applicability and freshness; shared memory does not confer authority.
- Consider a revocable, consequence-based delegation for genuinely low-risk work, rather than a classification by file type. This is a question for the Operator, not a grant. Preserve existing fail-closed boundaries when required authority is unavailable.
- Do not reopen settled ownership decisions or introduce an identity surveillance system.

**#163 — Shared canvas, shared memory and operational visibility**

- Give human and agent participants across independent harnesses a common operational picture: undertakings, coherent contributions, owners, dependencies, contested surfaces, blockers, work being held, outstanding decisions and relevant checks and review evidence.
- Make the prevailing constraint visible, including uncertainty and changes over time. Do not equate productivity with performer or lander utilisation.
- Recover relevant decisions and rationale, objectives, findings, correspondence and working materials with source, scope, timestamp/version and supersession where applicable. Distinguish historical facts, current authoritative information and unverified recollections.
- Support attributable updates, handoff, revised instructions, acknowledgement where consequential, resumption and appropriate access controls. Reduce reliance on the Operator as a manual message relay between environments.
- Make assurance discoverable and assess its applicability to the contribution and integration context. Preserve historical evidence without claiming it remains applicable merely because the tree is unchanged, or discarding it merely because administrative identifiers changed.
- Provide a human-readable dashboard over this context. It should reveal where intervention would help, not create another board that people must manually maintain.

### Architectural boundaries

| Responsibility | Existing domain or candidate capability |
|---|---|
| Provision applicable definitions and governance; authorisation semantics | Charter; organisational authority-source design remains open under #162 |
| Execute undertakings, evaluate guards and enforce applicable rules | Core |
| Record and retrieve durable operational facts | Events |
| Architectural intent, decisions and rationale | Wayfinder |
| Shared working context, collaboration and discovery | #163 shared canvas/memory |
| Human-readable operational picture | Dashboard / potential Kitty Studio consumer |

The canvas and dashboard must not become alternative authorities or duplicate operational ledgers. Reference authoritative sources; explicitly identify stale or unavailable information. If actions are later exposed, use the responsible component's interface under applicable authority.

Recover lessons from the earlier messagebox and file-based collaboration experiments, respecting their distribution restrictions. Consider existing Pack Composer / Kitty Studio presentation design where justified. Align with [#164 — Artefact custody](https://github.com/open-kitty/wayfinder/issues/164) and [#165 — Git and persistence](https://github.com/open-kitty/wayfinder/issues/165), without prejudging either. No mandatory scheduler, new orchestrator, permission engine, custom hook stack, universal event bus or prescribed central database.

### Later consumer validation

After Departure II, extend the already proposed cross-harness collaboration and scoped delegation experiments: two independent environments and a human collaborate on a bounded undertaking; a dependency or priority changes; a revised instruction and reserved decision have attributable outcomes; an applicable authority is changed or withdrawn; participants hand off and recover current context, and reconsider assurance affected by material changes. Observe whether coordination becomes easier without multiplying administration or sacrificing necessary guarantees. Preserve contrary evidence; do not score success by dashboard activity or throughput alone.

A fresh reported specimen reinforces the need: the dispatcher requested holding two overlapping-risk follow-up drafts; the execution session opened them anyway. On checking the apparent file surfaces, the dispatcher permitted parallel work and disclosed the mismatch. This illustrates both coordination friction and pragmatic adaptation, not established dependency independence or durable behavioural learning.

### Requested Wayfinder disposition

Reconcile these additions with the current issue texts and corresponding open design questions. Preserve the existing organisational-domain and harness-adaptation decisions. Keep both issues open, cross-linked, and scheduled for design consideration after Departure II. These are consumer requirements, not a chosen topology, implementation plan, approved ADR, new release prerequisite, authority change or new research mission.

**Design only. Finish and exercise the released engines first.**
```

## Where it is taken up

The open questions, and how the requirements sit with what is already decided,
are on the worklist:
[shared operational context and authority](../plans/open-decisions.md#shared-operational-context-and-authority).
