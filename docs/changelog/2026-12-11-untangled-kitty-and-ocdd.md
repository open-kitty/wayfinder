---
title: Operation Untangled Kitty and OCDD
description: The design of 11 December on Undertakings, coordination arrangements and Work Packages is formalised, and OCDD is introduced as Wayfinder's principal methodology.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [untangled-kitty, ocdd, methodology, undertaking, operational-coordination]
related:
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/architect-direction-2026-12-11-ocdd
  - context/methodology
---

# 2026-12-11 — Operation Untangled Kitty and OCDD

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft. No address changes.

The Architect's
[commission of 11 December 2026](../context/architect-direction-2026-12-11-untangled-kitty.md)
asks Wayfinder to formalise and critically review the design on operational
coordination, contextual governance, work execution and accountability. A
[supplementary commission](../context/architect-direction-2026-12-11-ocdd.md)
approves Objective & Collaboration-Driven Development (OCDD) as the
principal methodology of Wayfinder.

## The Architect's direction

Two things are approved direction, in the commissions' own words:

- "The introduction of Undertaking and the separation between undertaking
  identity and coordination arrangement are explicitly approved
  architectural directions."
- "The Architect approves Objective & Collaboration-Driven Development
  (OCDD) as the principal methodology of Wayfinder."

Approved direction guides the work. It does not approve a page: every page
named here is a draft until the approval act of
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

## Added

Source records, kept as given:

- [Operation Untangled Kitty commission](../context/architect-direction-2026-12-11-untangled-kitty.md),
  in full, with the two diagrams that came with it.
- [Untangled Kitty architectural design debrief](../context/design-debrief-2026-12-11-untangled-kitty.md),
  transcribed from the attached PDF, with its fourteen figures redrawn.
- [Untangled Kitty supplementary commission on OCDD](../context/architect-direction-2026-12-11-ocdd.md).
- [OCDD methodology debrief](../context/design-debrief-2026-12-11-ocdd.md),
  transcribed from the attached PDF, with its three diagrams redrawn.

Methodology:

- [Objective & Collaboration-Driven Development (OCDD)](../context/methodology.md):
  definition, principles, relationship to other approaches and to the
  architecture, Wayfinder's two purposes, the initiatives and the possible
  convergence, and limitations.
- [OCDD in practice](../context/methodology-in-practice.md): six scenarios,
  the application to Wayfinder itself and a critical challenge.

Architecture, beside the domain pages of 7 December:

- [Untangled Kitty reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md):
  the hub, the register of differences from the existing pages, scenario
  coverage and the questions for the Architect.
- [Undertakings and coordination arrangements](../architecture/domain/undertakings-and-coordination.md).
- [Governance of the operational context](../architecture/domain/contextual-governance.md).
- [Work Packages, attempts and execution arrangements](../architecture/domain/work-packages-and-execution.md).
- [Proportionate traceability, decisions and operational history](../architecture/domain/decisions-and-operational-history.md).
- [Placement, incorporation and independent lifetimes](../architecture/domain/placement-and-lifetimes.md).
- [Capability and collaboration views](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/capability-and-collaboration-views.md).
- [Coordination scenarios and behavioural view](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/coordination-scenarios.md).
- [Critical review](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-critical-review.md):
  four specialised reviewers on the commission's thirteen points, with
  their disagreements kept.

## Changed

- The repository README and the [knowledge base index](../README.md)
  introduce OCDD and Wayfinder's two purposes.
- The [glossary](../context/glossary.md) gains the terms of 11 December.
  Mission is refined: Undertaking now names the committed pursuit of an
  Objective, and the wording confirmed on 7 December stays in the entry,
  dated.
- The domain pages that the design touches carry a dated note pointing to
  the new pages. The page on operational coordination also gains two dated
  sentences, and the questions page a section pointing to the new
  questions. Nothing earlier is reworded; the reconciliation lists each
  difference.
- [Distinctions to preserve](../handbook/distinctions.md), the
  [open decisions](../plans/open-decisions.md) and the
  [vision](../context/vision.md) each carry a dated pointer.
- The site navigation, the Context hub, the source record registry and the
  architecture hubs list the new pages.

## Two rounds

The commission reached the session as pasted text that was cut off at the
start of section 14, twice. The first round of pages was written from
sections 1 to 13 and the debriefs, reviewed and corrected. The Architect
then supplied the full text. A second round took up sections 14 to 21:
placement was rebased on the Architect's own text, the nine scenarios and
the capability, collaboration and behavioural views were added, and the
design was challenged by specialised reviewers as section 17 asks.

## How it was made, and what review found

A coordinating agent session received the commissions and recorded them. It
wrote a common brief and gave each page to a separate writer session. A
further session folded the writers' reported differences and questions into
the reconciliation, and another applied the dated additions to the existing
pages.

Two reviewer sessions then checked the pages against the sources: one the
architecture pages, one the methodology pages and entry points. The
reviewers wrote none of the pages. They were started by the same
coordinating session, used the same kind of agent and read the same
sources, so the review is separate, not independent in a stronger sense.
No person reviewed the pages before the pull request.

The review of the methodology pages found no fabricated quotation among
those it checked. It found, and the pages were corrected for: three
sentences of the debrief attributed to initiatives where the debrief speaks
of advisers; the debriefs recorded with the Architect as author, where an
adviser wrote them; a statement in the register that the vision page had
been noted when it had not; open questions kept in three places; and
several unsupported remarks.

The review of the architecture pages compared the debrief transcription
with the PDF and checked the quotations mechanically; it found none
fabricated. It found, and the pages were corrected for: a reading of the
collaboration catalogue written onto an existing page as if it were the
Architect's direction; an open point described as settled; a sentence of
the commission on independent lifetimes that no page had quoted; register
rows that did not say which edits had been applied; and an earlier glossary
sentence that had been altered instead of added to. It also raised three
objections that the pages had not: an Undertaking has no stated criterion
of identity; the pages say no concept is a record while listing guarantees
that need something durable; and the claim that Work Packages mean the same
under every arrangement was restated, not tested. These are now questions
`UK-53` to `UK-55` in the
[reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md).
Both review reports are on the pull request.

## The critical review of the design

Commission section 17 asks for specialised reviewers to challenge the
design itself. Four reviewer sessions each took one lens: domain
modelling; governance, authority and accountability; practice outside
software; and operational guarantees and research evidence. They were
started by the same coordinating session, and no person was among them.
The [critical review](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-critical-review.md)
reports their verdicts on the commission's thirteen points and keeps their
disagreements.

Among what they found: two of the four say the distinction between Mission
and Governed Operation does not hold as drawn; accountability has no
stated holder above the Work Package; the eight semantic invariants say
what must not be inferred and bind no one to act; and one responsible
actor per allocation does not fit jointly held or self-selected work. The
design pages are not changed in response. The challenges stand as
questions for the Architect in the
[reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md).

## Second pass: reconciliation and continuation

The Architect's
[reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
and its [companion on Historical Calcification](../context/architect-direction-2026-12-11-historical-calcification.md)
asked for the first pass's dated additions to give way to coherent current
descriptions, with history kept apart from current authority. A second
agent session took the pull request over on the Architect's instruction and
built on the first pass's final commit.

- **Current descriptions.** The domain pages, the overviews, the vision, the
  distinctions, the methodology and the glossary now state the established
  direction of 11 December directly: Objective and Undertaking; Mission and
  Governed Operation as names for recognisable arrangements, not a
  partition; ten characteristics that vary independently; Mission Types as
  reusable knowledge; Work Packages apart from attempts, with no universal
  single responsible actor; governance from six contexts; five things kept
  apart around history; distinct lifetimes and logical destination roles.
  Earlier wordings stay in the source records and in a glossary section of
  their own; each page keeps a short line on how it changed.
- **Decision topics.** The question register is regrouped into thirteen
  decision topics with what is settled, what is open, alternatives and
  consequences. Where a question, or part of one, rested only on the
  superseded binary reading, its entry marks that part as superseded or
  falling away; every question keeps its id. The first pass's register,
  coverage and review stay as a record.
- **Historical Calcification.** A [failure-pattern page](../handbook/failure-patterns.md)
  and glossary entries for Historical Calcification and Accommodation Creep.
- **Operation Switchyard.** The synthesis was supplied and is held as
  [research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md),
  derived and not copied, at the version that records AD-5 as ruled in
  direction. The placement page's attribution of the destination roles to
  Switchyard is corrected.
- **"Authoritative record".** The logical architecture and the coordination
  semantics now carry the direction on history; INV-03 is not edited.
- **Designations.** The name of the system the two debriefs were kept in is
  replaced by a neutral phrase.

- **Recovered source material.** The Architect then supplied the outstanding
  [acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md):
  desiderata D-01 to D-27, candidate invariants I-01 to I-08 and journeys
  UJ-01 to UJ-17 with their 85 acceptance criteria. Its standing is agreed
  design direction and candidate criteria, not blanket ratification. The
  design pages cite it by identifier in place of the debrief's summaries;
  the scenarios are related to all seventeen journeys; the register answers
  UK-12, refines six decision topics, and lists where the summaries differed
  from the full material. The criteria are copied nowhere else. The Switchyard
  findings carry the Architect's standing: historical investigation evidence,
  not automatically current implementation facts or approved remedies.

## Baseline acceptance

The Architect's
[baseline acceptance](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
of 11 December decided what an Undertaking is, asked for restraint in
modelling, and authorised landing this pull request as a documentation
baseline: "This does not constitute blanket approval of every candidate
proposition or implementation consequence." Every page stays a draft.

- **Undertaking.** The pursuit of an Objective within an established scope;
  identifiable and referenceable; amended or replaced by authorised actors;
  no commitment ontology, identity calculus or continuity mechanism. UK-53
  and UK-54 are sufficiently resolved; the operational questions they leave
  are on the worklist.
- **Modelling restraint** is stated once, in the
  [handbook](../handbook/design-from-the-problem.md#modelling-restraint).
- **An architectural worklist.** The remaining decision topics are a
  [worklist](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#architectural-worklist),
  reachable from the [architecture overview](../architecture/README.md),
  which also tells five kinds of statement apart: established direction,
  candidate propositions and acceptance criteria, open decisions, historical
  observations and findings, and implementation questions.
- **The capability assessment.** Open questions do not block it. The
  register lists the findings that would be conditional on an open
  interpretation, with the assumption to state for each.
- **Final review.** A focused review for contradictions, source fidelity and
  accidental normative changes checked the quotations and identifiers
  against the sources and found seven material defects, all corrected. Among
  them: seven pages still gave the earlier wording of Undertaking; one
  invariant was misworded on the register; a compatibility reading had been
  placed under the decision's mark; and a reliance condition had been added
  to the Switchyard evidence that the Architect did not state. The reviewer
  was an agent commissioned by the session that wrote the pages.

## Not done

- No assessment of existing repositories. Operation Hidden Treasure is not
  begun here; it is to be commissioned separately, by its own brief.
- No state machine, event catalogue, entity, service or lifecycle is
  introduced.
- Source records, research reports, decision records and approved pages
  are not edited.
- Nothing is outstanding among the source material: the acceptance material
  and the Switchyard synthesis, missing in the first pass, are both held.
