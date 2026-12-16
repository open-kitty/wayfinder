---
okf_version: "0.2"
title: "Operation Rosetta"
description: Index of the Operation Rosetta research evidence - purpose, scope, the reports, the probes, the inspected revisions and the evidence limitations to read first.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Hub
tags: [research, operation-rosetta, historical-evidence]
related:
  - research
  - ref: handbook/reasoning-and-evidence
    note: How evidence is used in design.
  - ref: plans/discussion-agenda
    note: Design conversations drawn from the questions this research raised.
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: The brief that closed the investigation and asked for its preservation.
---

# Operation Rosetta

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Nothing
> here is intended architecture, an architectural decision or a requirement.
> The reports are kept as written and are not revised to follow later
> decisions. "Draft" on these pages means unapproved; the records themselves
> are not edited.

## Purpose

Operation Rosetta was a bounded, read-only reconnaissance of the existing
Charter ecosystem, commissioned by the Architect on 2026-11-30 to inform the
collaborative design of Spec Kitty 5.0 in Wayfinder. It asked what Charter can
express, where its boundaries lie and what its composition guarantees are. It
was research, not remediation: it created no issues, changed no contract and
proposed no architectural decision.

## Scope

Nine assignments (R1 to R9), one researcher each, and a consolidated
synthesis. The [assignment](./assignment-and-amendment-1.md) gives each one in
the Architect's words.

## Evidence limitations

Read these before relying on any finding.

1. **The Java Charter service was never run.** Every statement about the
   service comes from its design documents, contracts and source code.
2. **Every live probe used Core's Python charter** through the installed
   `spec-kitty` command-line tool 4.0.0rc9. That tool was an editable install of Core at
   `f6b0050689`, which is not the inspected Core revision and not an ancestor
   of it (85 files differ).
3. **Core pins an older open-packs commit** than the one inspected (50 commits
   behind). "What a pack can express" therefore has two answers, depending on
   the reader.
4. **The Meridian Press experiment is not a demonstration of the Java Charter
   service and not a complete Mission execution.** See
   [below](#the-meridian-press-experiment).
5. **Some outputs were quoted but not captured**: the refusal to deactivate a
   required item, the override of a required directive by a project file with
   the same id, and the removal of the pack. They are quoted in R6 and are not
   among the probe files.
6. **Schema validation is not operational execution.** A pack that validates
   has not thereby been shown to load, to reach a participant or to be
   enforced.
7. **Verification was partial.** One independent verifier re-checked the
   synthesis's headline claims against primary sources and returned eighteen
   findings, five of them major, all applied to the synthesis. It did not
   re-check the nine reports line by line. The count "six relations with
   computed semantics" (R2) was not re-counted. Each report ends with its own
   "not verified" list; section 8 of the synthesis consolidates them.
8. **Conflicting documents were reported, not resolved.** Where two documents
   disagree, both are shown. No winner was picked.

The research treated the Charter service's design documents as the primary
source of intended Charter semantics, each subject to its own decision status,
and treated an implementation limitation as no evidence against the intended
model. That was the Architect's instruction for this research (Amendment 1).

## The records

| Record | Subject |
|---|---|
| [Consolidated synthesis](./00-synthesis.md) | Start here. Section 7 holds the full catalogue of questions for the Architect: 50 numbered items carrying all 75 questions the reports raised. |
| [R1](./r1-governance-topology.md) | Governance topology: pack levels, derivation, presets, required floors, integrity, removal and deactivation |
| [R2](./r2-reference-graph-semantics.md) | The relationship kinds of the Charter Reference Graph and what each actually does |
| [R3](./r3-mission-definition-expressiveness.md) | What a Mission definition can express: lifecycles, transitions, guards, actions, roles, evidence, delegation |
| [R4](./r4-resolution-integrity.md) | Resolution integrity: revision identity, provenance, reproducibility, change during ongoing work |
| [R5](./r5-ecosystem-boundaries.md) | Ecosystem boundaries: which component does what; duplicated authorities |
| [R6](./r6-publishing-probe.md) | The Meridian Press experiment |
| [R7](./r7-lexicons-and-knowledge.md) | Lexicons: glossary contexts, terms, contextual meaning |
| [R8](./r8-creeds-values-judgement.md) | Creeds, values, ethos and tension: what informs and what decides |
| [R9](./r9-organisational-intelligence-boundary.md) | Organisational structure and authority as Charter represents them today |

Some tables in the reports are wider than the page and scroll sideways.

| Supporting record | Holds |
|---|---|
| [Assignment and Amendment 1](./assignment-and-amendment-1.md) | The Architect's assignment, verbatim |
| [Common brief for researchers](./researcher-common-brief.md) | Sources, authority order, evidence tags and constraints every researcher followed |
| [Independent verification report](./verification-report.md) | The verifier's report on the first draft of the synthesis |
| [Verification findings as applied](./verification-findings-applied.md) | The eighteen findings in the form applied to the synthesis |
| [Inspected revisions](./revisions.md) | Repository revisions inspected |
| [Classification of the 50 questions](./question-classification.md) | Added 2026-12-01: a triage aid. It ratifies no answer and does not replace the catalogue. |

The full catalogue of questions is kept whole. The
[discussion agenda](../../plans/discussion-agenda.md) is a separate, smaller aid
drawn from it.

## The Meridian Press experiment

A researcher wrote a fictional publishing house, Meridian Press, as a Charter
Pack: shared governance, editorial practices, specialist roles, templates,
required and optional guidance, an editorial and a legal glossary, a creed
with competing values, and two kinds of work (a book, a journal issue). The
pack was then exercised with the existing tooling.

It is retained as a **research reference**: a source of concrete non-software
cases for design sessions. It is **not** a demonstration of the Java Charter
service and **not** a complete Mission execution.

| What the experiment did | What it did not do |
|---|---|
| Ran against Core's Python charter through the command-line tool | Run the Java Charter service |
| Advanced one Mission to the runtime's end-of-steps state | Exercise work packages, review, acceptance or consolidation |
| Used a mission definition written for the probe in the project layer | Run a mission definition supplied by the pack alone |
| Modelled a libel clearance as a free-text required input, which did block until answered | Declare the clearance as an obligation through Charter, or check the answer's content or who gave it |
| Checked the pack against the service's published schemas | Show that a pack valid for the service is also accepted by the tool, or the reverse |

The R6 report's bottom line, as first written, states the result more strongly
than the evidence supports. A note under it says so, and the synthesis states
the result in the narrower form given here.

## Probe files

The probe definitions, sample packs, scripts and captured outputs are kept in
the repository beside these pages, in
[`docs/research/operation-rosetta/probes/`](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-rosetta/probes).
They are files, not pages. Like the rest of `docs/research`, they are kept in the repository and not published on the documentation site.

**Paths in the records.** The reports, the probe scripts and the captured
outputs name a working directory as `<rosetta-workdir>`. It stands for the
temporary directory the research ran in, whose literal path was replaced on
2026-12-01 because it identified nothing a reader can reach. To follow or
repeat a step, read it as follows:

| In a record | Means |
|---|---|
| `<rosetta-workdir>/src/<repository>` | A checkout of that repository at the revision listed under [inspected revisions](./revisions.md) |
| `<rosetta-workdir>/probe/...` | The matching folder under `probes/` beside these pages |
| `<rosetta-workdir>/reports/...` | The report page of the same name in this folder |
| `/home/user/spec-kitty` | The research sandbox's own checkout of spec-kitty, as it appears in the probe outputs and in reports r1, r6 and r7. It is not a real home directory |

Nothing else in the captured outputs was changed.

| Folder | Holds |
|---|---|
| `probes/publishing/` | The Meridian Press experiment (R6). `build_orgpack.py` generates the pack the command-line tool runs, `meridian-press/`; `build_servicepack.py` generates the service-shaped pack, `meridian-press-svc/`; `validate_service_schemas.py` checks files against the Charter service's JSON Schemas; `logs/` and the `ctx-*`, `prompt-*` and `svc-validate-*` files are captured outputs; `proj/` is the scratch project the tool ran in. |
| `probes/r3/` | `probe.py`: which mission-type and lifecycle fields the published schemas accept (R3). |
| `probes/r4/` | Captured context reads before and after an activation change, and from a linked worktree (R4). `proj/` is the scratch project, `wt/` the linked worktree. Three byte-identical duplicates were removed; `DEDUPLICATED.md` lists them with their checksums. |

Not kept, because it can be regenerated or is machine state: git metadata and
git configuration files of the scratch projects, generated agent command
directories, files that `spec-kitty init` scaffolds unchanged, tool metadata
and caches, and the copies of three open-packs packs that the R5 probe
validated (take them from open-packs at the inspected revision). What is kept
of each scratch project is its run records: configuration, charter and pack
files, mission definitions, Mission records, events and Op records.

The reports, the common brief and the captured outputs contain absolute paths
of the research machine, including a session directory identifier, and are
left as written. No credentials are included.

To re-run a probe you need the repositories at the
[inspected revisions](./revisions.md), the `spec-kitty` command-line tool, and
Python with `jsonschema` and `pyyaml`. Scripts take the path to a checkout as
an argument or as a constant at the top of the file; adjust it.

## How it was produced

A coordinating agent session dispatched nine research agents in parallel with
one common brief, then a synthesis agent, then an independent verifier whose
findings were applied to the synthesis. The Architect and an adviser received the
result on 2026-11-30. On 2026-12-01 the Architect directed that the evidence
be kept in this repository under `docs/research`, clearly separated from
guidance ([direction](../../context/architect-direction-2026-12-01-research-placement.md)).

## How this sits with ADR-0003

Accepted [ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md),
decision 2, says historical observations and implementation evidence "are kept
in investigation records or the relevant component repositories", and that
Wayfinder does not maintain descriptions of implementations. These records are
investigation records. They are kept as written and are not maintained, and
they describe nothing that Wayfinder asserts. The Architect has since said that
this is consistent with ADR-0003 and needs no superseding record; the
[research index](../README.md#how-this-sits-with-adr-0003) says how. No
accepted ADR is edited.
