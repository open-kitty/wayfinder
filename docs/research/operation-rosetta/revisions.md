---
title: "Inspected revisions"
description: Historical record - the repository revisions inspected by Operation Rosetta, and the other revisions that matter to its findings.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 15
  label: "Inspected revisions"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** The revisions inspected.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# Inspected revisions

All repositories were read at the tip of their default branch on 2026-11-30.

| Repository | Revision | Commit date |
|---|---|---|
| open-kitty/spec-kitty-charter | `acb4b140b0a69172556ad168fe66f54be82297d5` | 2026-11-28 |
| open-kitty/open-packs | `f608be11b7199ec757a0bcb3643766fe1221e2ac` | 2026-11-29 |
| spec-kitty/spec-kitty-pack-composer | `d40a8bac24b24bac340d485760c896ebd8d7f253` | 2026-08-25 |
| open-kitty/wayfinder | `0c1b329657880148fe87fa5e2c01ad2b0f4fa41d` | 2026-11-29 |
| open-kitty/spec-kitty (Core) | `5b8f2318c216a5c60313a90201f057a35ccc59f2` | 2026-11-30 |
| open-kitty/spec-kitty-events | `1774473df7c902429f9c4e4dc3e26fc67414efbd` | 2026-11-30 |
| sddevelopment-be/quickstart_agent-augmented-development | `141d273c7e5aa7284b18753270b67c8b4a1f2bde` | 2026-02-14 |

Other revisions that matter to the findings:

| What | Revision |
|---|---|
| Installed `spec-kitty` CLI 4.0.0rc9 used by every live probe | editable install of Core at `f6b0050689` (not the inspected revision, not an ancestor of it) |
| open-packs commit pinned by Core | `a79c36318` (50 commits behind the inspected open-packs revision) |
| Charter revision pinned by open-packs CI | `f6f21e4c0` (workflow read, not run) |
