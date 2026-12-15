---
okf_version: "0.2"
title: Operation Unencumbered Kitty, December 2026
description: "A destructive laboratory experiment of 15 December 2026: Core's governance code deleted in a local clone, the Charter service used directly, and a minimal replacement tried. Evidence and advice."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Hub
tags: [research, core, charter, open-packs, integration, removal, unencumbered-kitty]
related:
  - research
  - research/unencumbered-kitty/findings
  - research/unencumbered-kitty/commission
  - plans/roadmap
  - plans/charter-integration-dependencies
---

# Operation Unencumbered Kitty, December 2026

A research commission given on 15 December 2026 by the dispatching session
of the Custodian Lab, relayed as the Architect's: can the historical doctrine
and Charter implementation be removed from Core wholesale, with its necessary
capabilities taken from the Charter service instead? Evidence and advice.
Nothing here is architecture or a decision, and nothing is approved.

> [!NOTE]
> **What this is and is not.** One session removed the code in a local
> clone, ran Core's focused tests against the result, built and ran the
> Charter service from source, and started one further agent to use the
> service without the Spec Kitty CLI. Nothing was pushed to Core, Charter or
> Open Packs. The agent's trial was started by the same session and is not
> independent corroboration. A sibling squad, Operation Bike Shed, worked on
> direct Charter consumption at the same time; the two did not coordinate
> and its findings are not compared here.

- [Findings](findings.md): the short answer, what was removed, what broke,
  what Charter already answers, the replacement tried, the seven questions
  of the commission and the decisions it puts to the Architect.
- [The commission as given](commission.md), verbatim, with the working rules
  attached to it.
- Probe files, kept in the repository as the experiment's instruments. They
  are not proposals for Core:
  - [`probes/tripwire_charter_init.py`](probes/tripwire_charter_init.py):
    stands in for the deleted package, records and refuses every use.
  - [`probes/import_walk.py`](probes/import_walk.py): imports every module
    and groups the failures.
  - [`probes/consumer-edits.patch`](probes/consumer-edits.patch): the edits
    made to Core's consumers after the deletion.
  - [`probes/thin_consumer_client.py`](probes/thin_consumer_client.py) and
    [`probes/thin_consumer_cli.py`](probes/thin_consumer_cli.py): the
    102-line consumer.
  - [`probes/trial-b-agent-log.txt`](probes/trial-b-agent-log.txt): the
    command log of the direct-consumption trial, as the agent wrote it.

## Revisions

| Repository | Revision |
|---|---|
| `open-kitty/spec-kitty` | `f4201272b4c17dc2efb9deb2de03f2beaa132bec` |
| `open-kitty/spec-kitty-charter` | `6ce345d5bdd03a51eb65122717f4a84601aee12b` |
| `open-kitty/open-packs` | `ce51f84cb60d2d1909c5a3e657e69bfc49b1ff06` |
| Wayfinder | `a0043707285d8277edded24cb4932f526547d195` |
