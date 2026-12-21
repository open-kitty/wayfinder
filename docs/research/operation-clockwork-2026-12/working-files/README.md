# Operation Clockwork: working files

**Working material, not reference.** These files are what the research
session and its delegates wrote and worked from on 20 December 2026.
They are kept so that a reader can see what the pages of
[Operation Clockwork](../README.md) rest on. They are not pages: they
have no frontmatter, they are not checked as pages, and they are not
published on the site. Nothing here is intended architecture, a
decision or a requirement.

**Where a file and a page differ, the page holds.** The pages were
corrected after review; these files were not. A citation, quotation or
line number here may be one that a review later found wrong.

Kept at the Operator's request, as the Custodian Lab dispatcher
relayed it, when the research session closed on 21 December 2026.

## How to use these files

- Start from a page, and follow its citation here. Read a file to see
  what a delegate found and how, not to settle what is true.
- Don't cite a file here as evidence on its own. Cite the page, or
  check the claim at its source and cite that.
- Line numbers and paths refer to the working trees and clones of
  20 December 2026, not to any current tree.

## What was changed in copying

The files are as they were written, except for these replacements.
They were made for the same reason the pages make them: records here
name roles, not people.

- One designation is replaced by `[the navigator]`, as the
  [source record](../../../context/architect-answers-2026-12-20-clockwork.md)
  does. Three files: `relayed/operator-answers.txt`,
  `relayed/original-commission.txt`, and one line of
  `reports/followup-review.md`.
- One account name is replaced by `[the Operator's account]`, and a
  search pattern that held the Operator's name is replaced by a
  description of it. One file: `reports/studio.md`, three lines.
- The name of an external repository's maintainer is replaced by
  `[the maintainer]`, in its three occurrences, two of them in
  copyright notices, and in one home-directory path. One file:
  `reports/muster.md`.
- Four session identifiers are replaced by the role of each session:
  `[the reconciliation session]`, `[the Saving Grace session]`,
  `[the dispatcher's session]` and `[the lander's session]`. One file:
  `relayed/dispatcher-practical-notes.txt`.
- Two gendered references to the Operator ("him", "his") are replaced
  by "the Operator". One file:
  `relayed/operator-dispositions-archaeology.txt`, two lines.
- Each report in `reports/` and `archaeology/` carries a dated note
  under its title pointing here.

So the relayed texts do not match a byte-for-byte copy of what was
received, and no hash of them is given here.

Paths that begin `/tmp/claude-0/…/scratchpad/` are the session's
scratch directory, which no longer exists. The `reports/` and
`archaeology/` folders there are the folders of the same name here.
`ext/` held read-only clones of the examined repositories at the
commits the pages pin; the clones were not kept.

## `reports/`: the first record and its follow-up

Each report was written by one delegate. The research session started
and briefed the delegates. They are separate from it but not
independent of it.

| File | What it is | Cited by |
|---|---|---|
| `wayfinder-inventory.md` | An inventory of what Wayfinder says on the question, by a delegate loaded as `architect-alphonso` | [The record](../README.md), sections 4 and 10 |
| `kestra.md`, `garrison.md`, `muster.md`, `studio.md` | One reading of each external system from its public sources at a pinned commit, by delegates loaded as `researcher-robbie` | [Four external systems](../external-systems.md), wherever a statement is marked as a delegate's |
| `opposed-review.md` | The opposed review of the first complete draft, by a delegate loaded as `randy-reducer` | [The record](../README.md), section 9 |
| `verification.md` | The check of quotations, standings and constraints in that draft, by a delegate loaded as `reviewer-renata` | [The record](../README.md), section 9 |
| `coverage-core.md`, `coverage-wayfinder.md` | A first check, of finished documents only, of what earlier investigations already hold on Core and the Orchestrator, by delegates loaded as `researcher-robbie` | [The record](../README.md), section 11 |
| `followup-review.md` | The opposed reading of section 11, the source record and the candidates page, by a delegate loaded as `reviewer-renata` | [The record](../README.md), "Review of this addition"; [Candidate relationships](../candidate-relationships.md) |

## `archaeology/`: the implementation archaeology

| File | What it is | Cited by |
|---|---|---|
| `brief-common.md` | The brief every archaeology delegate was given | [Implementation archaeology](../implementation-archaeology.md), section 2 |
| `intent-sheet.md` | What Wayfinder intends, put as fifteen tests, by a delegate loaded as `architect-alphonso` | [Implementation archaeology](../implementation-archaeology.md), section 5 |
| `core-mission-types.md`, `core-lifecycle.md`, `core-three-states.md`, `orchestrator.md` | The four read-only reports on Core and the Orchestrator at the pinned commits, by delegates loaded as `python-pedro` (the first three) and `researcher-robbie` | [Core and the Orchestrator as they are](../execution-traces.md), which was compiled from them and then corrected |
| `pedro_tools/classify.py` | The text classifier one delegate ran over source files, reading them as text | [Core and the Orchestrator as they are](../execution-traces.md), "Sources" |

The opposed review and the verification of the archaeology are in
`reports/`: `archaeology-opposed-review.md` (by a delegate loaded as
`randy-reducer`) and `archaeology-verification.md` (by a delegate
loaded as `reviewer-renata`). Both are cited in
[Implementation archaeology](../implementation-archaeology.md),
section 11. The evidence page was corrected after the verification;
the delegates' reports were not.

## `relayed/`: texts as the session received them

Each reached the research session in a message from the Custodian Lab
dispatcher. None is a first-hand record.

| File | What it is | Where it is on a page |
|---|---|---|
| `operator-answers.txt`, `operator-scoping.txt` | The Operator's message on the research, and four scoping answers | Printed in full on the [source record](../../../context/architect-answers-2026-12-20-clockwork.md) |
| `original-commission.txt` | The original commission, after it was recovered | Printed in full on [its page](../original-commission.md) |
| `operator-instruction-archaeology.txt` | The Operator's authorisation of the implementation archaeology | Quoted in [Implementation archaeology](../implementation-archaeology.md), section 1 |
| `dispatcher-practical-notes.txt` | The dispatcher's own notes that came with that authorisation | The same section |
| `operator-dispositions-archaeology.txt` | The Operator's dispositions on the archaeology, and the answers on the two observations passed on | Quoted in [Implementation archaeology](../implementation-archaeology.md), section 13 |

The last file was written by the research session from two messages.
Its own lines say when each message arrived.

## What was not kept

- The clones of the examined repositories.
- The scratch project used for the reproduction. Its commands and
  results are on [the evidence page](../execution-traces.md#reproduction-with-the-released-rc9).
- The two debrief PDFs, with the scripts and intermediate files that
  built them. They were proposed here and dropped at the Operator's
  instruction on 21 December 2026. Their text is the
  [debrief](../debrief.md) and the
  [debrief of the implementation archaeology](../archaeology-debrief.md).
- The follow-up reviewer's scratch files: its reference copies of two
  relayed texts, and its own link checker. The copy of the answers
  matched `relayed/operator-answers.txt`. The copy of the scoping text
  had one blank line more than `relayed/operator-scoping.txt`; that is
  the one blank line `reports/followup-review.md` mentions.
- The scripts that edited the pages and resolved index conflicts.
- The delegates' other scratch files.
