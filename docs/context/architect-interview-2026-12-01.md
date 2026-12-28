---
title: Architect's answers on status, naming and the Charter direction
description: Seven questions put to the Architect on 2026-12-01 after a documentation review, with the answers as given, on draft status, Core, Charter use, authority and updates.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, charter, direction, writing]
authors:
  - The Architect
related:
  - context/founding-sources
  - plans/strategic-direction
  - plans/roadmap
---

# Architect's answers on status, naming and the Charter direction

A review of these pages on 2026-12-01 left seven questions that only the
Architect could answer. The coordinating agent put them, each with its
options and trade-offs. The questions are summarised; the answers are the
Architect's words or the option the Architect chose. This page is a source
record and is not edited to track later decisions.

| # | Question | Answer |
|---|---|---|
| 1 | How should a page signal that it is unapproved, given that most pages opened by saying what they are not? | "Say it once: status in Page metadata, may be rendered as banner" |
| 2 | Four names are used for the part that coordinates work. What does "Core" mean? | Chosen option: retire "Core" in architecture pages. Architecture pages speak of logical responsibilities. "Core" appears in plans, ADR-0004 and research, glossed as the existing spec-kitty implementation. |
| 3 | Who is the first standalone user of Charter? | "Any client, agent or human. Usability is determined by the scenario or "can this be used to achieve my goal/describe how to do it?"" |
| 4 | For a Charter client, which copy of the selected governance is the record once a service is involved? | "In a multi-user environment, the service wins by default. Though, in general: the service is autorative, the local copy serves to identify discrepancies, or recover from failed persistance/changes. The operator decides what happens." |
| 5 | A pack update takes effect at once for every project using it. Is that acceptable for first use? | Chosen option: "Intended: governance is live". Live updates are the design, not a limit; work in flight sees the change. |
| 6 | Where does Charter's serving stop and Harness Adaptation start? | Chosen option: "Let the experiment show". The line is not drawn yet. |
| 7 | What standing does the Architect's confirmed direction have before a decision record is accepted? | Chosen option: "It applies now". Stated direction guides work from the moment it is given; an accepted decision record is the durable form that follows. |

The same message asked that the review's findings be applied to these pages,
using the Charter research and the advisers' collection, and that the
direction and language be clarified by discussion.
