# Operation Clockwork: working files

**Working material, not reference.** These are the files the research
session and its delegates worked from on 20 December 2026. They are
kept so that what the pages of
[Operation Clockwork](../README.md) rest on can be read. They are not
pages: they have no frontmatter, they are not checked as pages, and
they are not published on the site. Nothing here is intended
architecture, a decision or a requirement. Where a file and a page
differ, the page holds: the pages were corrected after review, and
these files were not.

Kept at the Operator's request, as the Custodian Lab dispatcher relays
it, when the research session was closed on 21 December 2026.

## What was changed in copying

The files are as they were written, with three replacements, made for
the same reason the pages make them: records here name roles, not
people.

- One designation is replaced by `[the navigator]`, as the
  [source record](../../../context/architect-answers-2026-12-20-clockwork.md)
  does. Three files: `relayed/operator-answers.txt`,
  `relayed/original-commission.txt`, and one line of
  `reports/followup-review.md`.
- One account name is replaced by `[the Operator's account]`, and a
  search pattern that held the Operator's name is replaced by a
  description of it. One file: `reports/studio.md`, three lines.

So the two relayed texts that the source record prints do not match a
byte-for-byte copy of what was received, and no hash of them is given
here.

Paths that begin `/tmp/claude-0/…/scratchpad/` are the session's
scratch directory, which no longer exists. `reports/` and
`archaeology/` there are the folders of the same name here. `ext/`
held read-only clones of the examined repositories at the commits the
pages pin; they are not kept.

## `reports/`: the first record and its follow-up

Each report is one delegate's. The delegates were started and briefed
by the research session, and are separate from it and not independent
of it.

| File | What it is | Cited by |
|---|---|---|
| `wayfinder-inventory.md` | An inventory of what Wayfinder says on the question, by a delegate loaded as `architect-alphonso` | [The record](../README.md), sections 4 and 10 |
| `kestra.md`, `garrison.md`, `muster.md`, `studio.md` | One reading of each external system from its public sources at a pinned commit, by delegates loaded as `researcher-robbie` | [Four external systems](../external-systems.md), wherever a statement is marked as a delegate's |
| `opposed-review.md` | The opposed review of the first complete draft, by a delegate loaded as `randy-reducer` | [The record](../README.md), section 9 |
| `verification.md` | The check of quotations, standings and constraints on that draft, by a delegate loaded as `reviewer-renata` | [The record](../README.md), section 9 |
| `coverage-core.md`, `coverage-wayfinder.md` | A first check, of finished documents only, of what earlier investigations already hold on Core and the Orchestrator | [The record](../README.md), section 11 |
| `followup-review.md` | The opposed reading of section 11, the source record and the candidates page, by a delegate loaded as `reviewer-renata` | [The record](../README.md), "Review of this addition"; [Candidate relationships](../candidate-relationships.md) |
| `x/` | Scratch files that reviewer saved beside its report: its reference copies of the two relayed texts, and a link checker of its own | — |

## `archaeology/`: the implementation archaeology

| File | What it is | Cited by |
|---|---|---|
| `brief-common.md` | The brief every archaeology delegate was given | [Implementation archaeology](../implementation-archaeology.md), section 2 |
| `intent-sheet.md` | What Wayfinder intends, as fifteen tests, by a delegate loaded as `architect-alphonso` | [Implementation archaeology](../implementation-archaeology.md), section 5 |
| `core-mission-types.md`, `core-lifecycle.md`, `core-three-states.md`, `orchestrator.md` | The four read-only reports on Core and the Orchestrator at the pinned commits | [Core and the Orchestrator as they are](../execution-traces.md), which was compiled from them and then corrected |
| `pedro_tools/classify.py` | The text classifier one delegate ran over source files as text | [Core and the Orchestrator as they are](../execution-traces.md), "Sources" |
| `../reports/archaeology-opposed-review.md` | The opposed review of the first draft of the assessment, by a delegate loaded as `randy-reducer`. It is in `reports/` | [Implementation archaeology](../implementation-archaeology.md), section 11 |
| `../reports/archaeology-verification.md` | The check of that draft against its sources, by a delegate loaded as `reviewer-renata`. It is in `reports/` | [Implementation archaeology](../implementation-archaeology.md), section 11 |

The evidence page was corrected after the verification. These reports
were not, so a citation here may be one of those the verification
found wrong.

## `relayed/`: texts as the session received them

Each reached the research session by message from the Custodian Lab
dispatcher. None is a first-hand record.

| File | What it is | Where it is on a page |
|---|---|---|
| `operator-answers.txt`, `operator-scoping.txt` | The Operator's message on the research and four scoping answers | Printed in full on the [source record](../../../context/architect-answers-2026-12-20-clockwork.md) |
| `original-commission.txt` | The original commission, once recovered | Printed in full on [its page](../original-commission.md) |
| `operator-instruction-archaeology.txt` | The Operator's authorisation of the implementation archaeology | Quoted in [Implementation archaeology](../implementation-archaeology.md), section 1 |
| `dispatcher-practical-notes.txt` | The dispatcher's own notes that came with that authorisation | The same section |
| `operator-dispositions-archaeology.txt` | The Operator's dispositions on the archaeology, and the answers on the two observations sent on | Quoted in [Implementation archaeology](../implementation-archaeology.md), section 13 |

The last file was written by the research session from two messages,
with its own lines saying when each arrived.

## `debriefs/`: the two debriefs as PDF

Both were made for the Operator, on the debrief template of Open Packs
(`packs/internal/assets/debrief/` at `780a158`), which is not copied
here.

| Folder | The PDF | Its text is |
|---|---|---|
| `first-record/` | `operation-clockwork-debrief.pdf`, made at the first proposal of the record, before the Operator's answers | A rendering of the [debrief](../debrief.md) as it then stood |
| `archaeology/` | `operation-clockwork-archaeology-debrief.pdf`, made after the landing review of the debrief page | A rendering of the [debrief of the implementation archaeology](../archaeology-debrief.md) |

Each folder also holds what built its PDF: `collect_facts.py` (takes
the figures from the pages and the review files), `facts.json` (what it
found), `build_synthesis.py` and `synthesis.json` (the text placed on
the template), and `topdf.js` (prints the page). The scripts name
scratch paths and will not run as they stand.

## What was not kept

The clones of the examined repositories; the scratch project used for
the reproduction, whose commands and results are on
[the evidence page](../execution-traces.md#reproduction-with-the-released-rc9);
the scripts that edited the pages and resolved index conflicts; and
the delegates' other scratch files.
