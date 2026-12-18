---
okf_version: "0.2"
title: "Operation Front Door: source recovery and chronology"
description: "The SDD agent-augmented development framework as Front Door's predecessor, checked at a pinned revision, with the chronology through Native Kitty and False Dawn. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, front-door, false-dawn, native-kitty, history]
related:
  - research
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/evidence/source-front-door-handover
  - research/operation-front-door-2026-12/evidence/source-custodian-lab-handover
  - research/operation-front-door-2026-12/evidence/squad-a-researcher
  - research/operation-native-kitty-2026-12
  - context/architect-disposition-2026-12-16-native-kitty
---

# Operation Front Door: source recovery and chronology

*Research evidence, 17 December 2026. Evidence, not architecture and not a
decision. It records where the ideas behind Front Door were already written
down, and in what order things happened. It does not rewrite the history of
the original framework and does not reproduce it; it links to it at a
pinned revision.*

Revisions: `sddevelopment-be/quickstart_agent-augmented-development` at
`141d273c7e` (14 February 2026, its last commit), read with its full history
of 824 commits. Paths in this section are in that repository unless another
is named. Links go to that revision.

| Marked | Means |
|---|---|
| *Documented* | Written in the framework's guidance. |
| *Implemented* | Present as a working file at the revision. |
| *Observed in use* | Recorded in the repository as having been used. |
| *Shown effective* | Shown to have the intended effect. |

These are the four capability labels the
[findings page](./README.md#1-how-to-read-this-body-of-research) uses.

## 1. What source document 1 said, and what checking found

The Front Door handover of 17 December, source document 1
([kept as evidence](./evidence/source-front-door-handover.md)), named four
files under `.github/agents/`. The researcher delegate checked each, and the
coordinating session re-checked the version paths, the stale copies and the
corrupted line itself.

| Claim in the handover | Checked | Qualification |
|---|---|---|
| `bootstrap-bill.agent.md`, last commit `5aa240c`, 11 February 2026 | Matches | `5aa240c` is a bot commit, "Sync .github and Claude artifacts with doctrine sources". The file is a generated copy. |
| `guidelines/bootstrap.md` 1.2.0, 7 February 2026, blob `8bbb780…` | Matches | The canonical source, `doctrine/guidelines/bootstrap.md` (blob `3cffbea`), changed again on 12 February 2026 (`7c6eb88`, a local-override step) without a version bump. The `.github` copy lags it. |
| `guidelines/rehydrate.md` 1.0.0, 17 November 2025, blob `4f1850c…` | Matches | Canonical source `doctrine/guidelines/rehydrate.md` (blob `6ebf21c`) also changed on 12 February 2026. |
| `guidelines/runtime_sheet.md`, blob `ef85300…` | Matches | Identical to the `doctrine/` copy. |
| `ops/scripts/assemble-agent-context.sh --agent <profile> --mode minimal\|full` | **Not at that path** | The path existed from 23 to 29 November 2025. The script now lives at [`tools/scripts/assemble-agent-context.sh`](https://github.com/sddevelopment-be/quickstart_agent-augmented-development/blob/141d273c7e5aa7284b18753270b67c8b4a1f2bde/tools/scripts/assemble-agent-context.sh). The guidance still cites the old path. |

*Observed.* The generated copy of Bootstrap Bill carries a rewrite defect:
line 53 reads "Create `..github/agents/` directory" where the source says
`.doctrine/`. The identities in the handover are right; the files it names
are the derived surface. The authoritative recovery target is `doctrine/`
at `141d273c7e`.

## 2. The assembler, qualified

The handover left the script "unqualified". The researcher delegate ran
it, read-only (it only reads files and prints them), and reported:

- *Implemented.* It reads the stale `.github/agents/` copies, not
  `doctrine/`. `--mode minimal` gave 18,930 bytes, of which the alias
  catalogue was 57%. `--mode full` added the two general guideline files,
  17% more, and not the risk and escalation directives the guidance
  promises for the "full governance pack". Any unknown mode silently runs as
  minimal. `--directives` fails (exit 127): its loader moved on 8 February
  2026.
- *Observed in use.* About four logged sessions record choosing the
  "small-footprint" path. None records running the assembler. No test or
  workflow runs it.
- *Shown effective.* None. The only evaluation in the
  repository is
  [`work/reports/analysis/preventing-bootstrap-shortcuts.md`](https://github.com/sddevelopment-be/quickstart_agent-augmented-development/blob/141d273c7e5aa7284b18753270b67c8b4a1f2bde/work/reports/analysis/preventing-bootstrap-shortcuts.md),
  which records a failure (an agent announced its context loaded without
  reading the files) and proposes metrics that were never collected.

The coordinating session did not rerun the script; it confirmed the old
path is absent and the new one present. The run is the delegate's
([researcher report](./evidence/squad-a-researcher.md), Q3).

## 3. Chronology

Dates are commit dates or the dates given in the records named.

| Date | What | Where |
|---|---|---|
| 15 Nov 2025 | First version of the SDD framework: bootstrap, rehydrate, general and operational guidelines, aliases, about fifteen agent profiles including Bootstrap Bill, a root `AGENTS.md` | `9df0fd1` |
| 17 Nov 2025 | Directives 001–012 moved out of the profiles; version headers added (rehydrate 1.0.0) | `2ef9b1b` |
| 23 Nov 2025 | Runtime sheet; "choose the path first" (small-footprint or full); `ops/scripts/assemble-agent-context.sh`; directive 014 (work logs) | `1af58d0` and same day |
| 29 Nov 2025 | The script moves out of `ops/scripts/`; the documented path is dead from here | `d1708c4` |
| 7 Feb 2026 | Restructured into `doctrine/`: a five-layer stack, tactics, templates, shorthands; Bootstrap Bill gains the duty to create `.doctrine/config.yaml`; bootstrap 1.2.0 | `fba9c45`, `b5cf56a` and others |
| 9 Feb 2026 | `AGENTS.md` gains a "mandatory bootstrap", an "Instruction Hierarchy (Immutable)" with user requests lowest, and line-count proof, after the shortcut incident | `4a8adac` |
| 11 Feb 2026 | Bot sync of `.github/agents/` from `doctrine/` (the copies the handover cites) | `5aa240c` |
| 12 Feb 2026 | Local-override step added to bootstrap and rehydrate | `7c6eb88` |
| 14 Feb 2026 | Last commit; the framework has been dormant since | `141d273` |
| Jan–Apr 2026 | In Core, workflow commands became thin pointers to the command line, by decision | [Native Kitty](../operation-native-kitty-2026-12/README.md), section 4 |
| 16 Dec 2026 | The Architect disposes of Native Kitty: D1 to D4 on skills, pointers, provisioning and completeness | [disposition](../../context/architect-disposition-2026-12-16-native-kitty.md) |
| By 17 Dec 2026 | Operation False Dawn, in the lab of [the Architect's delegate]: the sessions examined did not use the released RC9 as their instrument | Reported in both source documents; False Dawn's own record was not read and is not in Wayfinder |
| 17 Dec 2026 | [The Architect] directs the Lab to recover existing capabilities; [the Architect] and [the Architect's delegate] take Front Door; the SDD framework is identified as a predecessor | [source document 1](./evidence/source-front-door-handover.md) |
| 17 Dec 2026, about 18:50–19:45 UTC | The Lab's corrective environment work and fresh-session verification | [source document 2](./evidence/source-custodian-lab-handover.md) |
| 17 Dec 2026 | Cloud Kitty Undertaking I: setup changes and a fresh qualification session | Relayed by the Dispatcher; summarised on the [findings page](./README.md#4-undertaking-i-and-the-dispatchers-observations) |
| 17 Dec 2026, from about 20:00 UTC | Front Door commissioned to a Cloud Kitty session; held until Undertaking I's qualification completed; released by the Operator; this research | This body of research |

## 4. How it relates

- **To the SDD framework.** Front Door is not a revival of it. The ideas
  the two share were written down there first: pointers instead of
  pasted guidance, consultation in proportion to risk, entering kept apart
  from resuming, read-only discovery of what a repository offers. The
  mechanisms around them (an immutable precedence order, a mandatory
  full read with proof, mode aliases, a universal progress log, a
  two-position context switch and the assembler) drifted, partly broke and
  were never shown to work. What is carried forward, and why, is on the
  [design page](./design.md#9-reused-and-not-reused).
- **To Native Kitty.** Native Kitty found "diminished independent utility
  despite increasing integration breadth". Core's own orientation surfaces
  (the session-start block and the `spk-start-*` skills) are an instance:
  they exist, and they route the reader into the command line. The D1 to D4
  disposition is the frame Front Door's design is tested against.
- **To False Dawn.** False Dawn found, in one environment, that guidance
  existed and did not reach sessions. Front Door's research found the same
  pattern in two further places: the original framework's generated
  `CLAUDE.md` did not route to its own bootstrap protocol, and RC9's
  orientation skill is installed nowhere observed. False Dawn's findings are
  not taken to apply to Cloud Kitty; Cloud Kitty's own observations are on
  the findings page.

## 5. Limits

- One repository read at one revision with its history. The framework's
  use outside that repository was not examined.
- "Observed in use" rests on what the repository's own logs record.
- The assembler was run by a delegate in a research container, not by the
  coordinating session.
- False Dawn was not read; it is known here only through the two source
  documents (the Front Door handover and the handover from the lab of
  [the Architect's delegate]).
