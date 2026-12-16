---
okf_version: "0.2"
title: "Operation Native Kitty: the commission and the dispatcher's notes"
description: "Where the commission of 16 December 2026 is recorded, with the working rules the dispatching session attached to it and the direction it quoted."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, harness, native-kitty]
related:
  - research/operation-native-kitty-2026-12
  - context/architect-direction-2026-12-16-operation-native-kitty
  - context/architect-disposition-2026-12-16-native-kitty
---

# Operation Native Kitty: the commission and the dispatcher's notes

## Commission

The commission of 16 December 2026 is recorded as a source record:
[Operation Native Kitty commission](../../context/architect-direction-2026-12-16-operation-native-kitty.md).
It is not repeated here.

When the research was done, this page held the commission as relayed by a
dispatching session, because the squad did not receive it from the
Architect and no source record existed. The same day the Architect ruled
that it may stand as a source record, and disposed of the research
([disposition](../../context/architect-disposition-2026-12-16-native-kitty.md)).
The text there is the text this page held.

## What the dispatching session added

In the dispatcher's words where quoted, otherwise summarised.

- The repositories moved from the `spec-kitty` organisation to `open-kitty`.
- Work on one branch and open one pull request to `main`; never merge and
  never push to `main`. "The operator authorised this PR through the
  commission."
- "Do not modify Core's production implementation. Historical inspection of
  Core (git log, old tags such as 2.x/3.x, past releases) is the research."
- For the site: inspect Doc Kitty's navigation mechanism first. "If the
  defect is Doc Kitty's, make a separate draft PR in open-kitty/doc-kitty at
  that ownership boundary and reference it from the wayfinder PR. No
  Wayfinder-specific workaround for a generic defect." Verify the rendered
  site in a browser.
- "Escalate consequential ambiguity to the dispatcher rather than inventing
  obligations."

## Direction quoted by the dispatcher

The dispatcher quoted three sentences from "the Architect's 2026-12-16 Open
Door direction":

- "Authored profile material and structured relationships should be
  semantically congruent".
- "Roles may inform consultation and contextual resolution".
- "Contextual declarations do not independently establish, revoke or relax
  obligations".

They are items 4, 3 and 1 of the "Additional architectural direction" in
the [Open Door reconciliation direction](../../context/architect-direction-2026-12-16-open-door-reconciliation.md)
of 16 December 2026, which follows the
[Open Door commission](../../context/architect-direction-2026-12-15-operation-open-door.md)
of 15 December. When the research was done, neither was recorded in this
repository and the sentences were held as relayed.

The dispatcher also said that Operation Open Door's change in the Charter
repository (pull request 780, resolution independent of a Mission) was
being reconciled, and to "read it as in progress, not settled". It was not
read for this work.
