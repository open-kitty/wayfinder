---
title: "Native distribution of the Java services, and the macOS build: research"
description: "Research on dropping the macOS native build and on GraalVM native-image for the Charter and Events services, with the Operator's relayed answers."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, native-build, graalvm, macos, charter, events]
related:
  - plans/open-decisions
---

# 2026-12-19 — Native distribution of the Java services, and the macOS build: research

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft.

## Research added

- **[Native distribution of the Java services, and the macOS build](https://github.com/open-kitty/wayfinder/blob/main/docs/research/native-distribution-2026-12/README.md)**,
  18 December 2026, with its
  [measurements](https://github.com/open-kitty/wayfinder/blob/main/docs/research/native-distribution-2026-12/measurements.md)
  and [squad reports](https://github.com/open-kitty/wayfinder/blob/main/docs/research/native-distribution-2026-12/squad-reports.md):
  what dropping an explicit macOS native build would gain and lose, and
  whether GraalVM native-image still fits the Charter and Events
  services. It records the purposes native distribution serves, an
  options table judged against them, measurements of the Charter service
  on linux-x64, and the Operator's relayed answers: option C for macOS,
  its clarification, and the retirement of native distribution for
  Charter. Evidence and advice; it decides nothing. A row is added to the
  research hub.

## Review at landing

A review squad from the landing session (procedure
adversarial-squad-deployment, with researcher-robbie as the opposed lens)
read the change on 19 December 2026. This approves nothing.

Folded in:

- The `.kittify/evidence/` record was removed at landing on the
  Operator's instruction; its reference pointed at a deleted session
  scratchpad. The Op record in `kitty-ops/` is kept.
- The 7.13 GB native-image peak is said to have been measured under an
  8g heap; the macOS leg's 4g heap was not measured, and the macOS cause
  is labelled a hypothesis.
- Designations by capacity: "the Custodian Lab dispatcher" reads "the
  dispatcher of the lab of [the Architect's delegate]", and the answer
  recorded is called the Operator's, without a gendered pronoun.
- The measurements say where a command was elided or not recorded; no
  command was reconstructed.
- The options table's "~4 s" for a Mac start is labelled linux-x64.
- The research hub row mentions the Operator's answers and the
  retirement of native distribution for Charter.
- The links to the source record of pull request 86 point at `main`
  instead of a branch commit.

Questions for the Architect:

- The page repeats in full the clarification and the revised direction
  that pull request 86's source record holds, so the words have two
  homes. Should the page be trimmed to a link once #86 has landed?
