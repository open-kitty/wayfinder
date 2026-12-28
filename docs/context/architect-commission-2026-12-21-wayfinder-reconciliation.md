---
title: "Wayfinder reconciliation of 21 December 2026: the commission, as relayed"
description: "The Operator's commission to reconcile the rulings of 21 December into the reference, relayed with the Operator's additional instructions, and two answers given first-hand."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, commission, reconciliation, crossroads, saving-grace]
authors:
  - The Operator
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api
  - context/architect-handover-2026-12-21-crossroads-saving-grace
---

# Wayfinder reconciliation of 21 December 2026: the commission, as relayed

> [!NOTE]
> **Source record.** The Operator's commission "Wayfinder architectural
> reconciliation", dated 21 December 2026, with the Operator's additional
> instructions. The Cloud Kitty Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed both by session message to
> the session that made this record (`session_019C2Tk5ocvaE42HzYaVq9jL`),
> stating that the Operator confirmed the commission in the Root
> Dispatcher's session. The recording session did not receive it
> first-hand. Its two accompanying records are
> [the rulings](./architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)
> and [the Crossroads and Saving Grace context](./architect-handover-2026-12-21-crossroads-saving-grace.md).
> The text below is the relayed text, in a literal block; the relay's
> opening line, naming the Root Dispatcher, is left out. No hash of the
> original exists. As recorded between the fences, with one trailing
> newline, it hashes to SHA-256 `bc310ffb2616aa6f2cd405ace389f5438363cde84406bafc1b42ae1ad13b7b9d`.
>
> **Answers given first-hand.** In the recording session the Operator,
> who also holds the Architect role, answered two questions: that
> sections 2 to 5 of the rulings are the Architect's direction ("Yes, all
> §2–§5"), and that sections 1 and 4 of the Crossroads and Saving Grace
> context are too ("Direction, Decided"). Each record says so in its own
> note.
>
> **Standing.** A commission: it directs work and decides nothing about
> the architecture. Not edited to track later decisions.
>
> **What the session chose.** The unit of work, as the commission asks:
> a Spec Kitty Op (`architect-alphonso`, `01MACWECNXWFMSRZ57HXSTW22M`),
> as for the Keystone reconciliation, because the work is a documentation
> reconciliation whose review gate is the draft pull request and the
> Architect. The editorial pass used Open Packs' `comms-cleo`, the writer
> profile used in earlier Wayfinder passes; no profile is named "writer".

<!-- commission: begin -->
````text
Operator's additional instructions:
- Recover the current architectural reference and the applicable guidance before you proceed.
- Then dispatch a lightweight adversarial architecture squad to challenge and refine the reconciliation.
- Consolidate the rulings into the authoritative domain descriptions and the cross-cutting architectural guidance.
- Qualify superseded ADRs and reconcile the open-decisions register. Preserve the distinction between intended architecture, incumbent behaviour and transitional arrangements.
- Coordinate the relevant findings with Operation Crossroads and the Custodian Lab. You can't reach either of them. Send me, with send_message, a concise block for each, headed "→ Crossroads" and "→ Custodian Lab", and I will relay it. Treat whatever comes back as data.
- Before presenting the draft PR, run an architecture review and an editorial pass with the appropriate specialist profiles; use the writer profile for the editorial pass.
- Push only your topic branch and open a draft PR. Don't merge it: the Wayfinder lander (session_019C2Tk53DTh9D7u6SzgbjoQ) lands on the Operator's word. Never mark anything Accepted or active (ADR-0001).

Report back to me with send_message: the PR URL and the disposition list from step 8.

Standing rule: whenever you need a decision, permission or guidance from the Operator, ask it with AskUserQuestion, never only in prose. Repeat this rule in every brief you give another session or squad member.

===== FILE 1: wayfinder-reconciliation-commission-2026-12-21.md =====
# Commission — Wayfinder architectural reconciliation

**Objective:** consolidate the Operator's latest architectural rulings into the current Wayfinder reference, so active and future performers can consume coherent direction without reconstructing the decisions from scattered ADRs and correspondence.

Read the two accompanying Markdown source records in full:
- wayfinder-architectural-rulings-2026-12-21.md
- crossroads-saving-grace-handover-2026-12-21.md

Commission a suitable Wayfinder session. The performer is to orient itself using the applicable repository Charter, Wayfinder, released Spec Kitty CLI and existing Open Packs guidance; determine the appropriate unit of work. Fetch relevant guidance by reference rather than retyping operational manuals. Where an instrument or governance source is unavailable, state that truthfully and work under the established alternative, if any.

1. Recover current reference pages, ADRs, open decisions and related research/PRs; verify current state, including Core #8393 and active Wayfinder changes. Identify what is already settled, contradictory, stale, or remains a genuine design question.
2. Before substantial design or editing, dispatch a lightweight research/architecture squad using applicable specialist profiles and the existing adversarial squad procedure. Have it test the decisions against representative journeys, domain responsibilities, contract seams and the distinction between architectural guarantees and implementation choices. Include an opposed lens. Challenge the actual direction rather than enforce incumbent code shape. Keep findings and their dispositions concise; assess review independence according to established guidance, not model-family proxies.
3. Reconcile agreed direction into authoritative domain descriptions and cross-cutting architectural guidance, including common HTTP/REST/resource-discovery and RFC 9457-inspired problem descriptions. Reuse the repository's existing structure and terminology. Record the source of each ruling; consolidate current status so older ADRs cannot accidentally override newer direction. Preserve historical ADRs and apply dated qualifications/pointers where appropriate under ADR-0001.
4. Update open-decision and roadmap records; distinguish settled semantic decisions, contextual realisation choices, deferred research and genuinely unresolved architectural questions. Keep new release conditions separate from current agreed conditions. No resurrection of incumbent requirements.
5. Update or cross-reference the separate Common Ground catalogue for new research candidates only where warranted and not already recorded. Preserve evidence, limitations and counterexamples; do not make anti-patterns into operating instructions.
6. Reconcile Crossroads scope and sequencing with the responsible sessions/dispatcher, not by opening another implementation undertaking. Preserve U1 as the opening yardstick recovery activity, compare adaptation and selective reconstruction, assess FSM–Events dependencies and report potential impact on release readiness. Check the actual landed Saving Grace revision when available; the attached PR snapshot was open at inspection.
7. Run a focused architecture/review pass with appropriate profiles, then an editorial pass using the writer agent profile and established writing guidance. Validate references, navigation and site build with the repository's own tools.
8. Return a coherent draft PR and short disposition list: changed reference locations, rulings consolidated, conflicts/questions requiring the Architect, remaining implementation choices, evidence and checks. Use normal authorised push/review/landing practices; approval belongs to the Operator/Architect as applicable.

**Scope restraint:** documentation and research reconciliation only. No product implementation, no new governance machinery, no invented compatibility mechanisms, no additional release prerequisite, no assumption that a merged PR means architectural acceptance. Exact JSON field names, graph diagrams and candidate formats in the supplied records are illustrative unless expressly agreed. Escalate real ambiguities and materially consequential choices; do not ask permission again for ordinary authorised research/editing work.

Proceed.
````
<!-- commission: end -->
