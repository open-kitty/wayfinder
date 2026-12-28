---
title: "Release build margin and the cold-cache rule: research added"
description: "Open questions from Charter's rc.5 native build timeout recorded as research; Spec Kitty Op evidence is no longer kept in the repository."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, charter, release, native-build, repository]
related:
  - plans/open-decisions
---

# 2026-12-19 — Release build margin and the cold-cache rule

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft.

## Research added

- **[Release build margin and the cold-cache rule](https://github.com/open-kitty/wayfinder/blob/main/docs/research/release-build-margin-2026-12.md)**,
  kept with the research evidence and not published on the site: three
  open questions from Charter's `service-v0.1.0-rc.5` native build
  timeout (Charter pull request 800), on timeout margin, whether "Gradle
  cache off" is the guarantee or a proxy for it, and what macOS users of
  the service keep if the dedicated macOS build goes, with the operator's
  answer to a fourth. It decides nothing; it was written by the session
  that fixed the build, so it is not an independent reading.

## Repository

- **Spec Kitty Op evidence is not kept.** The evidence record under
  `.kittify/evidence/` that the change carried was removed at landing, and
  `.kittify/evidence/` is now ignored: its records refer to session-local
  paths that do not outlive the session. Op records in `kitty-ops/` are
  kept. Both on the Operator's instruction of 19 December 2026, given in
  the landing session.

## Review at landing

Reviewed by the landing session alone on 19 December 2026, in proportion
to its size: the page is marked as evidence, states that it is not an
independent reading, cites Charter by pinned commit and decides nothing.
Nothing in its text was changed. This section approves nothing.
