---
title: "Ways of working amended; Wayfinder set up for Spec Kitty"
description: "On the Architect's instruction, the ways of working say how an environment's ruling settles the choice of Op or Mission, and the repository is initialised for Spec Kitty."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Changelog
kind: Changelog
tags: [ways-of-working, spec-kitty, governance, standing-orientation]
related:
  - operations/ways-of-working
---

# 2026-12-17 — Ways of working amended; Wayfinder set up for Spec Kitty

On the Architect's instruction, given in the contributing session on
17 December 2026 ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/73)),
in the Architect's words: "ammend page. yes, set up wayfinder". It answers
the two questions put to the Architect on the
[standing orientation record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-orientation-2026-12/README.md#what-this-asks-of-the-architect).

## Changed

- **[Ways of working](../operations/ways-of-working.md#tools-coordination-and-traceability).**
  The sentence "Don't open Ops or Missions just because an agent is doing
  the work" is replaced by the proposed wording: an environment's operator
  may rule which instruments its sessions use; where a ruling applies,
  choose the unit of work first and follow it; where none applies, the old
  guidance stands. A new paragraph says the repository is set up for Spec
  Kitty and that Op records are kept in `kitty-ops/`, outside the knowledge
  base. The page stays `active`; its ratification note records the
  amendment and the instruction. Its `verified` stamp is unchanged.
- **The repository is initialised for Spec Kitty** with the released CLI,
  4.0.0rc9 (`spec-kitty init --ai claude`). Committed: `.kittify/` project
  configuration, `.claude/CLAUDE.md`, `.gitattributes`, the managed block in
  `.gitignore`, and this change's Op record in `kitty-ops/`.
  `.claude/CLAUDE.md` imports `AGENTS.md` above Spec Kitty's block. Without
  it, Claude Code stopped loading `AGENTS.md` once a `CLAUDE.md` existed,
  as a resumed session showed; the import survives a re-run of `init`.
- **[CONTRIBUTING.md](https://github.com/open-kitty/wayfinder/blob/main/CONTRIBUTING.md#working-with-spec-kitty)**
  says how to use it, and that it is optional.

## Left out on purpose

- **Project-level session hooks.** `init` writes `.claude/settings.json`
  with `spec-kitty session-start` and `session-stop` hooks. It is not
  committed. The `SpecKitty` environment already installs the same hooks at
  user level, so they would run twice there, and a contributor using Claude
  Code without Spec Kitty would get a failing hook in every session.
  Wayfinder must stay usable without agentic tooling.
- **No Charter is generated or activated** (`spec-kitty charter`). The
  ratification of the ways of working "is not the adoption or activation of
  any technical Charter configuration", and that is unchanged.
