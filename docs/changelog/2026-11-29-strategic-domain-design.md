---
title: Strategic domain design
description: The strategic domain proposal set out as candidate views, a canvas template, a seven-step model and a discussion companion, reconciled with the Architect's rulings.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [strategic-design, elaboration, candidate]
related:
  - context/strategic-domain-proposal
  - context/strategic-domain-design-brief
  - context/architect-response-2026-11-29-strategic-design
  - plans/architectural-elaboration
  - plans/design-sessions
  - plans/strategic-design-conflicts
  - plans/strategic-design-validation
  - adr/0003-wayfinder-scope-authority-and-views
---

# 2026-11-29 — Strategic domain design

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. **Everything added is a candidate or a proposal**: every new page is
> `draft`, no subdomain, boundary or mapping is decided, ADR-0002 is
> *Proposed* (ADR-0003 was accepted afterwards, see below), and accepted
> ADR-0001 is unchanged by this change. Merging draft
> documentation "does not constitute architectural ratification" (the
> Architect's response, section 2).

The Architect supplied the proposal "Wayfinder: Strategic domain decomposition"
(the Architect and an adviser, "Draft — not ratified") with an assignment to prepare
the documentation for it. A squad formalised and organised it; it did not decide
the domain model. The Architect then ruled on the conflicts the squad found and
on Wayfinder's scope, and the pages were reconciled with those rulings.

## What was added

- **Three source records.** The
  [proposal](../context/strategic-domain-proposal.md), the
  [assignment](../context/strategic-domain-design-brief.md) and the Architect's
  [response](../context/architect-response-2026-11-29-strategic-design.md),
  verbatim.
- **Problem space, candidates.**
  [Strategic domain decomposition](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md): the
  proposal's three architectural views, the candidate subdomain map with its
  candidate classifications, and the domain concerns of the candidate
  subdomains.
  [Domain language](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-language.md): which concept belongs to
  which candidate subdomain; it defines nothing. The
  [glossary](../context/glossary.md) gains proposed entries only where the
  proposal or the response has quotable wording.
- **Semantic boundaries, candidates.** [Bounded contexts](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/README.md),
  a reusable canvas [template](../handbook/bounded-context-canvas-template.md) adapted from
  the DDD Crew Bounded Context Canvas, and the
  [Mission Coordination](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md) canvas
  as a worked candidate example. On the site the canvas is laid out as panels by
  a stylesheet, from the same Markdown.
- **Traceability, illustrative.** The
  [domain-to-responsibility mapping](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-responsibility-mapping.md):
  contributions, not runtime dependencies, data ownership or an allocation. The
  seven logical responsibilities are unchanged.
- **Elaboration model.** The README and
  [architectural elaboration](../plans/architectural-elaboration.md) draw the
  seven-step model of proposal section 7, which supersedes the five-step model.
- **Discussion companion.** The [design session companion](../plans/design-sessions.md):
  the Architect's way of working, the first session, and the question catalogue.
- **Rulings and uncertainties.**
  [Strategic design rulings and remaining uncertainties](../plans/strategic-design-conflicts.md).
- **ADR-0003, since accepted.** [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)
  was put to the Architect as final wording: it replaces the
  perspectives of ADR-0001 §4 with a separate scope, authority and
  architectural view, lists the provisions of ADR-0001 it supersedes, and leaves
  ADR-0001's text unedited, as the
  [closeout response](../context/architect-response-2026-11-29-closeout.md)
  directs. The Architect accepted ADR-0003 on 2026-11-29, in the landing pass
  of [open-kitty/wayfinder#3](https://github.com/open-kitty/wayfinder/pull/3).
- **Validation.** The [validation report](../plans/strategic-design-validation.md).

## Reconciled with the Architect's response

- **Terminology.** "Architectural views" (C-01), "subdomain" and "application
  domain" (C-22), "domain concerns" (C-19), "domain-to-responsibility mapping"
  and "allocation" (C-06), and the distinction of semantic ownership, logical
  responsibility and component allocation (C-07) are used outside the verbatim
  records.
- **Sources.** [Source records](../context/founding-sources.md) now pins the four
  founding records to revisions (C-04); record 4 is still the rulings of
  2026-11-29 and the answers Q-09 to Q-13. It lists the later ruling and the
  design proposals separately, each with author and provenance (C-05). The
  opening notes of the proposal and assignment pages state the standing C-05
  gives them; their transcribed text is unchanged.
- **Elaboration.** The seven-step model supersedes the five-step one (C-02);
  priorities follow C-03; [elaboration inputs](../plans/elaboration-inputs.md)
  is kept as historical material (C-18).
- **ADR-0002** states that the seven logical responsibilities do not
  automatically correspond to seven bounded contexts (C-13).
- **Mapping.** The generic capabilities are deliberately not mapped (C-15).
- **Canvas.** Lifecycle state follows C-25. Which kind of ownership a canvas's
  "owned concepts" denotes stays open within C-09.
- **Scope (D-03).** Wayfinder does not describe existing implementations; the
  former observed implementation page is reduced to
  [pointers to historical evidence](../architecture/observed-implementation.md),
  and D-03 is recorded as decided.
- **Design sessions.** The former agenda is a discussion companion; the
  squad-drafted coordination model is not adopted.
- **Conflicts.** The conflicts page is reduced to the rulings and the
  uncertainties that remain; C-14 is treated as closed under section 7's guidance (not an explicit ruling) and C-16 is consolidated into C-09,
  still open.
- **Independent review.** An independent review of the reconciliation was folded
  in: the founding set restored, C-09 kept open on ownership, "domain concerns"
  used for C-19, "application domain" qualified in INV-01 and the Mission Engine
  row, ADR-0003's replace and stand lists made complete against ADR-0001 §4, and
  authorship and pins described as they are.

## Decisions taken to place the material

The coordinator's remaining placement choices are recorded on the
[rulings page](../plans/strategic-design-conflicts.md#recorded-facts-how-the-material-was-placed)
so that the Architect can overrule them.
