---
title: "Wayfinder's labels follow the six-tracker conventions"
description: "The label manifest adds home:doc-kitty and takes the shared wording for status:triage and priority:P2, matching the live labels the Operator's rulings of 27 December 2026 changed."
doc_status: active
updated: 2026-12-27T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [labels, repository-governance, tracker]
related:
  - operations/repository-governance
---

# 2026-12-27 — Wayfinder's labels follow the six-tracker conventions

> [!NOTE]
> **Not architectural knowledge.** A record of what changed in the
> repository's upkeep. It decides no architectural question and approves
> nothing.

On 27 December 2026 the Operator ruled that Doc Kitty joins the label
vocabulary the trackers share. The shared set is defined in Core's tracker
guide (open-kitty/spec-kitty, `docs/development/how-to/manage-issue-tracker.md`).
The live labels were changed on that day under Core Op `01MAVP8S`. This change keeps
[the label manifest](https://github.com/open-kitty/wayfinder/blob/main/.github/labels.yml)
in step with them:

- **`home:doc-kitty`** is added: an issue whose right home is
  open-kitty/doc-kitty, with a move pending.
- **`status:triage`** now says who sets and removes it: the filer or the issue
  form sets it, and triage removes it.
- **`priority:P2`** no longer suggests pairing a guessed priority with
  `triage:needs-revision`, which now means only that the scope needs rework.

[Repository governance](../operations/repository-governance.md#labels) lists
`home:doc-kitty` with the other `home:` labels. No issue was relabelled.
