---
title: "macOS expected to run, not qualified: a departure from ADR-0010 raised"
description: "Charter and Events no longer qualify macOS; the departure from ADR-0010 is raised, and the Architect answers that macOS is supported through the JVM."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [distribution, macos, jvm, charter, events, adr-0010]
related:
  - plans/open-decisions
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
---

# 2026-12-25 — macOS expected to run, not qualified: a departure from ADR-0010 raised

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. ADR-0010 is unchanged.

## Changed

- **[What a qualified JVM journey promises](../plans/open-decisions.md#what-a-qualified-jvm-journey-promises)**:
  a dated note. Charter (23 December) and Events (25 December) no longer run
  macOS in CI, and each says its jar is "expected to run" on macOS but is not
  qualified there. ADR-0010 decision 1 asks for a qualified journey on every
  supported OS. Whether macOS is supported, and what standing "expected to
  run, not qualified" has, was put to the Architect. Both commits are cited as
  evidence.
- The same day, the Architect answered first-hand, in the raising session:
  "MacOS is supported, by means of the Java JVM being cross platform. Native
  builds are not supported currently." Whether CI must qualify a supported
  OS's JVM journey stays open, under ADR-0010's questions 1 and 5.
