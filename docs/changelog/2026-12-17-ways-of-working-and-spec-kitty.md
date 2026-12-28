---
title: "Ways of working amended; Wayfinder set up for Spec Kitty"
description: "On the Architect's instruction, the ways of working say how an environment's ruling settles the choice of Op or Mission, and the repository is initialised for Spec Kitty."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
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
  amendment and the instruction. Its `verified` stamp was refreshed at
  landing (see below).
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

## Review at landing

A review squad from the landing session (procedure
adversarial-squad-deployment; reviewer-renata, architect-alphonso on
authority, and doctrine-daphne as the opposed lens) read the change on
18 December 2026. Two lenses held it: the amended text kept the
5 December `verified` stamp, the wording gives an operator's ruling force
while the glossary said the operator position confers no authority, and
the instruction did not show that the review point left on the
[standing orientation's changelog](./2026-12-17-standing-orientation.md)
had been weighed. The Architect answered in the landing session on
18 December 2026, and the answers are folded in:

- **The instruction is the Architect's**, confirmed in that session; the
  ratification note says so and links the
  [instruction comment](https://github.com/open-kitty/wayfinder/pull/73#issuecomment-7822524008).
- **The `verified` stamp is refreshed** to the landing date, on the
  Architect's instruction in that session.
- **The amended wording stands.** The tension is resolved in the
  [glossary](../context/glossary.md#responsibility-and-authority): the
  Operator entry now says the position confers no *architectural*
  authority and directs in the manner of Auftragstaktik, setting intent
  and an environment's bounds; a new entry defines Auftragstaktik
  (mission command), *Candidate*.
- **"Set up Wayfinder" covers** the paragraph on `kitty-ops/` and the
  committed `.claude/CLAUDE.md`. CONTRIBUTING now tells Claude Code users
  without Spec Kitty that the Spec Kitty block's orientation does not
  apply to them.
- **No separate source record** of the instruction is wanted; the pull
  request record suffices.
- The branch was rebased onto `main` without its merge commit, both index
  entries kept and authorship unchanged.

Left as found, for the record:

- The import of `AGENTS.md` into `.claude/CLAUDE.md` (commit "Import
  AGENTS.md from .claude/CLAUDE.md") was made after the Op closed, so the
  Op record does not cover it.
- `.kittify/metadata.yaml`, `migration-ledger.jsonl` and
  `canonical-events.jsonl` are written by the tool and carry the
  initialising machine's platform and timestamps; they will change when
  Spec Kitty is upgraded.
- The amendment restates the choice of unit of work, whose doctrinal home
  is Open Packs (`DIRECTIVE_053`, `tactic:op-or-mission-selection`),
  rather than linking it.

