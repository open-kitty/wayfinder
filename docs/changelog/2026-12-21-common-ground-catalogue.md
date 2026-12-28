---
title: "Operation Common Ground: the research catalogue"
description: "The Common Ground research catalogue added to the research evidence, with its register moved out of the research programme."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, common-ground, patterns, catalogue]
related:
  - plans/research-programme
  - handbook/failure-patterns
---

# 2026-12-21 — Operation Common Ground: the research catalogue

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft.

## Research added

- **[Operation Common Ground: research catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md)**,
  kept with the research evidence and not published on the site. It
  catalogues the patterns and anti-patterns, behavioural observations and
  failure mechanisms, causal models, remediation approaches, experiments
  and hypotheses that Operation Common Ground recorded from 7 to
  21 December 2026. Each entry carries its standing, labelled statements,
  counterexamples and sources, and links to Wayfinder's own investigations
  instead of repeating them. It rests on an archive supplied by the
  Operator on 21 December 2026, which is not committed; selected excerpts
  are. Sensitive and editorial material was left out and persons are named
  by role. It decides nothing and commissions nothing.

## Source record added

- **[Operation Common Ground: commission, as relayed, and the Operator's choices](../context/architect-commission-2026-12-21-common-ground.md)**:
  the Operator's commission of 21 December 2026, relayed verbatim by the
  Root Dispatcher, and the five choices the Operator made first-hand in the
  authoring session. It decides no architectural question.

## Pages changed

- **[Research programme](../plans/research-programme.md)**: the candidate
  pattern and experiment registers of § Emerging Patterns & Experiments
  moved to the catalogue, by the Operator's choice of 21 December 2026.
  The section keeps a summary and a link. The mechanisms and causal models
  stay on the page.
- **[Discover before building](../handbook/discover-before-building.md)**:
  the links for CG-PAT-004 and CG-PAT-006 now point to the catalogue.
- **[Context](../context/README.md)** and
  **[source records](../context/founding-sources.md)**: one row each for the
  source record above.
- **[Research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md)**:
  the row for Emerging Patterns & Experiments now points to the catalogue.

The glossary is not changed. The questions the catalogue leaves to the
Architect are listed on its hub.

## Review at landing

A review session independent of the authoring session, but of the same
model family, read the change before landing. It is a structured check, not
independent review. The lander folded in its substantive findings:

- Reverted this change's edit to the
  [failure patterns](../handbook/failure-patterns.md): operational guidance
  is not edited inside a research change.
- Corrected claims: the three governance situations are already ADR-0007
  § 3 (D-3, Accepted), and Wayfinder #83 governs only the open D-3a; X-09's
  and X-07's dropped qualifications restored; the 21 December handover's
  cited parts named; "has since settled" marked as the catalogue's
  interpretation; the Clear Deck figures attributed to X-11 and the
  ambiguous byte figure quoted as written; the #8024 figure marked as a
  forecast; an unlocated specimen said to be "not located in this audit".
- Corrected labels: "Endorsed for capture" became "Candidate (Operator
  asked for capture)"; a reported reading of Charter #818 is no longer
  labelled Verified; CG-MEC-006 is a hypothesis; CG-MEC-013 is renamed
  "Persuasive reversal under challenge"; CG-PRA headings are descriptive.
- Added: CG-PAT-012's limits, the routing statement (no amendment to
  operational guidance proposed or routed), and links to "Guarantees
  outlive mechanisms".

The Operator, who also holds the Architect role, decided first-hand in the
landing session on 21 December 2026:

- The commission and the five authoring choices are the Operator's own.
- The table mapping archive personas to role phrases is dropped, and the
  profanity in excerpt X-06 is paraphrased rather than marked as removed.
- The register's move out of the research programme stands. That answers
  the hub's question 2 and takes the register off the published site.
  Question 1, publication of the catalogue or a summary, stays open.

Deferred to a follow-up: de-duplication (CG-MEC-017 and the glossary's
structural ossification, the Configurable Monolith restated about seven
times, CG-MEC-001 restating Event Horizon and ADR-0006); hub index links
and anchors for CG-MOD and CG-EXP; a codename key; citation style; arrow
chains; long table cells; missing Counterexamples blocks.
