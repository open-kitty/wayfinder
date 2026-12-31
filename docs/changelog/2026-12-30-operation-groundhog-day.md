---
title: "Operation Groundhog Day: research added"
description: "A research record on reusable engineering environments: caches, images and cloud sessions, measured. It decides nothing."
doc_status: active
updated: 2026-12-30T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Changelog
kind: Changelog
tags: [research, ci, cloud-sessions]
---

# 2026-12-30 — Operation Groundhog Day: research added

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

- **[Operation Groundhog Day](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-groundhog-day-2026-12/README.md)**,
  a draft research record, kept with the research evidence and not published on
  the site: whether reusable environments, dependency caches or
  a shared build image would improve delivery. It advises repairing the cloud
  setup script and against a shared image.
- **Corrected the same day:** Maven Central broke at least 28 CI runs, which the
  first version called rare. The recommended mirror script was replaced by one
  that asks a mirror first and, when tested, sent Maven Central no request.
- **What followed** is recorded: the Operator's approval of the setup script
  repair on the `spec-kitty` environment, given first-hand in the authoring
  session; the merged Core and Events changes; the first green Core nightly with
  them; and what is not proven yet.
- **Research hub:** one row added.
- **Not changed:** no architecture page, decision record or workflow.
