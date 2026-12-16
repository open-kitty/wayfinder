---
okf_version: "0.2"
title: Operation Native Kitty, December 2026
description: "Has Spec Kitty's native harness adaptation atrophied while its governance machinery grew? A historical reading of Core, 16 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Hub
tags: [research, core, harness, charter, open-packs, native-kitty]
related:
  - research
  - research/operation-native-kitty-2026-12/commission
  - context/architect-direction-2026-12-16-operation-native-kitty
  - context/architect-disposition-2026-12-16-native-kitty
  - research/operation-native-kitty-2026-12/evidence/historical-sweep
  - research/operation-native-kitty-2026-12/evidence/navigation-verification
  - research/operation-bike-shed-2026-12
  - research/unencumbered-kitty
  - architecture/logical-architecture
  - plans/open-decisions
---

# Operation Native Kitty, December 2026

*Research evidence, 16 December 2026. Evidence and advice, not architecture
and not a decision. One squad session and one research agent started by it;
the agent is separate from the session but not independent of it. Nothing in
Core was run or changed.*

> [!NOTE]
> **Disposition.** On 16 December 2026 the Architect accepted these
> findings, "including the counterexamples and methodological
> limitations". The hypothesis below "is superseded by the more precise
> observation of diminished independent utility despite increasing
> integration breadth", and "no additional historical investigation is
> required for this undertaking"
> ([disposition](../../context/architect-disposition-2026-12-16-native-kitty.md), research disposition). The same disposition
> decided the four questions of section 7 (D1 to D4). Where it differs
> from this page's advice, it prevails: in particular, D2 holds that a
> native artefact may legitimately be a pointer to consultation or
> coordination, the objection being to unnecessary compulsory mediation,
> and D3 tells environment provisioning apart from harness adaptation.
> The findings below are kept as written.

**The hypothesis**, the Architect's, as [commissioned](../../context/architect-direction-2026-12-16-operation-native-kitty.md):
Spec Kitty's native harness adaptation capabilities have atrophied in recent
months, whilst its internal governance, coordination and enforcement
machinery has expanded.

**Short answer.** The second half holds. The first half does not hold as
worded, and something near it does. Core has become better at putting things
into harnesses in their native form: more harnesses, more native surfaces,
more care. What it puts there has become less able to stand on its own: it
mostly tells the agent to call the `spec-kitty` command line and enter the
governed lifecycle. Most of that thinning was decided on purpose between
January and April 2026, not drifted into since June.

## 1. How to read this page

| Marked | Means |
|---|---|
| *Observed* | Read in a repository at the revision given. *Observed (checked)* means the squad session re-read it after the research agent reported it. |
| *Interpretation* | The squad's reading of what was observed. |
| *Supporting* | Taken from earlier research in this repository, within its stated limits. |
| *Advice* | What the squad suggests. The Architect decides. |

Revisions: `open-kitty/spec-kitty` (Core) at `341cb19158`, six files beyond
the tag `v4.0.0rc9` (`5876f31f3a`, 16 December 2026) and treated as the same
snapshot; `open-kitty/open-packs` at `ce51f84`;
`open-kitty/spec-kitty-charter` at `6ce345d`; `open-kitty/doc-kitty` at
`b570498`. Paths are in Core unless another repository is named.

The full comparison, with ten snapshots, a support matrix and a capability
ledger, is the [historical sweep](./evidence/historical-sweep.md). This page
gives the verdict and what it rests on. A harness here is "an environment in
which agents or tools execute, such as a coding assistant"
([glossary](../../context/glossary.md)).

## 2. Verdict, by part

| Part of the hypothesis | Verdict | Confidence |
|---|---|---|
| (a) Native harness adaptation atrophied in recent months | **Not supported** as worded. **Partly supported** when restated: the independent utility of what is delivered declined, and the depth of native adoption lags its breadth | High for the first; medium for the restatement |
| (b) Governance, coordination and enforcement machinery expanded | **Supported**, with real removals alongside | High |
| (c) The two are related | **Partly supported**, as capture and not as starvation | Medium |

*Interpretation.* "Atrophy" misdescribes an area with this much recent,
careful work. The evidence fits a different statement: harness adaptation
became a delivery channel for the governed lifecycle and stopped being a
capability that is useful by itself.

## 3. What speaks against atrophy

All *Observed*, in the sweep unless marked.

- **More harnesses.** The supported list went from 3 (`v0.0.20`, September
  2025) to 12 (`v0.5.0`, November 2025), stood still for about five months,
  and reached 16 at `v3.2.0` (June 2026) and 17 now. *Observed (checked)*:
  `AI_CHOICES` in `src/specify_cli/core/config.py` has 17 keys at
  `341cb19158` and 12 at `v0.5.0`.
- **Vendor changes are followed.** One harness was removed after its vendor
  shut down. One was added in September 2026. One was moved from workflow
  files to skills two days after its vendor changed (commit `8078451928`,
  21 October 2026).
- **New native surfaces, added in June 2026 and maintained since.**
  Instruction and rules files for 13 of 17 harnesses
  (`src/specify_cli/session_presence/writers/registry.py`). Session hooks
  for one. Native agent definitions for five
  (`src/specify_cli/tool_surface/profiles/capability_matrix.py`). Plugin
  bundles for four (`src/specify_cli/tool_surface/bundles/`).
- **Later additions.** Skills that a team's own pack can ship to every
  configured harness (Core ADR `docs/adr/3.x/2026-09-27-1`), and skill
  names that conform to the harnesses' rules so that they are not dropped
  silently (Core ADR `docs/adr/4.x/2026-10-20-1`).
- **Care about ownership.** Manifests, drift detection, copies in place of
  symlinks, and no writing into the folders of harnesses a project never
  configured.
- **Attention.** Since 16 June 2026: 126 commits under `skills`, 99 under
  `tool_surface`, 37 under `session_presence`. Harness-related test files
  went from 270 to 385. Commit counts show attention, not capability.
- **A project may hand provisioning to the harness.** *Observed (checked)*:
  `src/specify_cli/cli/commands/init.py` accepts an explicitly empty agent
  list, "so a harness or plugin supplies the commands, skills and profiles".

## 4. What speaks for hollowing

- **Workflow commands became shims early, and on purpose.** *Observed
  (checked)*: `templates/commands/implement.md` is 14,138 bytes of authored
  workflow at `v0.5.0`. Its successor,
  `src/specify_cli/missions/software-dev/command-templates/implement.md`, is
  2,178 bytes at `v0.13.1` (January 2026) and says: "Run this command to get
  the work package prompt and implementation instructions", followed by a
  `spec-kitty` command. Core ADR
  `docs/adr/3.x/2026-03-09-1-prompts-do-not-discover-context-commands-do.md`
  made it a rule: "Legacy slash commands remain supported, but they become
  thin wrappers around command-owned context resolution instead of
  free-form workflow guides." At `341cb19158`, six of the fourteen consumer
  commands are such shims (`src/specify_cli/shims/registry.py`:
  implement, review, accept, consolidate, status, tasks-finalize), and
  `src/specify_cli/shims/generator.py` states: "No workflow logic is
  embedded in command files."
- **Planning prompts kept their guidance and became bound to the command
  line.** *Observed.* The specify prompt was 15,948 bytes with two
  `spec-kitty` call lines at `v0.5.0`. Its successor in Open Packs
  (`packs/foundation/missions/software-dev/steps/specify.prompt.md` at
  `ce51f84`) is 49,633 bytes with 32.
- **Skills are scoped to operating the product.** *Observed (checked)*:
  `src/charter/offering/skills/README.md` opens "Shipped skills that teach
  agents how to operate Spec Kitty correctly", and says skills should "not
  become a second source of truth for mission behavior". *Interpretation:*
  of 45 skills, about 34 look like short routers to a command. That count
  is by name prefix (`spk-`) and size (0.7 to 3.8 KB); about ten skills
  were read. Of those read, a handful are usable with no Mission.
- **The instruction file redirects the agent to the command line.**
  *Observed (checked)*: `src/specify_cli/session_presence/content.py` writes
  "ALWAYS run `spec-kitty dispatch "<request verbatim>"` - do NOT answer
  directly." The same block was met in use during this work: it is the
  content of `.claude/CLAUDE.md` in `open-kitty/doc-kitty` at `b570498`.
- **Projected native agent profiles are stubs.** *Observed.* They carry a
  name, a description, roles, purpose and focus, and no tools, model,
  directives or tactics (`src/specify_cli/tool_surface/profiles/_render_helpers.py`).
  The source profile is several times larger.
- **Coupling grew.** *Observed.* Import lines from harness-delivery code
  into the `charter`, `doctrine` and `kernel` packages: 0 at `v3.0.0`, 12 at
  `v3.2.0`, 42 at `v4.0.0rc5`, 60 now. The skill sources moved into
  `src/charter/offering/skills` on 29 August 2026.
- **Neglected edges.** *Observed:* four harnesses have an empty instruction
  writer, hooks cover session start and stop for one harness, there is a
  slot for MCP configuration in plugin bundles and no server, and moving
  the twelve slash-command harnesses to skills is deferred.
  *Interpretation, not verified against vendor documentation:* some of the
  "no native agent primitive" entries look out of date.

*Supporting.* Two earlier studies saw the consequence from the other side.
With Core's charter package cut away, `init` committed 6 files where the
unmodified run committed 199: "Skills, slash commands, agent profiles,
mission templates" were absent, and every command then failed in the
per-invocation refresh of agent commands
([Unencumbered Kitty findings](../unencumbered-kitty/findings.md), section
3.2; a destructive probe in a local copy, not a design). A contributor that
consumed the Charter service directly found the served material still
written for Core's command line
([Bike Shed](../operation-bike-shed-2026-12/README.md); one session, and a
contributor not independent of its assessor).

## 5. Retired, relocated, lost

*Observed*, with the stated intent where there is one.

| | What | Evidence |
|---|---|---|
| **Retired on purpose** | Self-contained workflow prompts for implement and review | Core ADR `3.x/2026-03-09-1` |
| | Bash and PowerShell helper scripts | Commit `00c018c73d`; Core ADR `3.x/2026-04-08-5` |
| | The bundled orchestrator, with its per-harness invokers | Commit `6add9af9a9`, 18 February 2026 |
| | Project-local copies of commands; symlinked skills; one clarifying command | Core ADRs `3.x/2026-04-07-1`, `3.x/2026-07-19-2`, `2.x/2026-03-20-1` |
| **Relocated** | Built-in agent profiles and mission-step prompts, to Open Packs | `packs/built-in.source.yaml`; Core ADR `3.x/2026-08-16-2` |
| **Not relocated** | Skills. Open Packs carries five internal ones. The Charter service has a skills read interface with nothing built in to serve | `open-kitty/open-packs` `packs/internal/skills/` at `ce51f84`; `open-kitty/spec-kitty-charter` at `6ce345d` |
| **Lost outright** | Nothing significant was found | |

*Interpretation.* A reasoned retirement is not atrophy. What was retired,
taken together, is the material a performer could use without the product:
the authored workflow, and the means to run it with nothing else installed.

## 6. The growth of the machinery

*Observed*, measured as bytes of Python under `src`, in path groups the
research agent chose. Proportion, not measurement: the largest package,
`cli/`, is in neither group.

| Snapshot | Harness delivery | Governance and coordination | Files under `tests/architectural` |
|---|---|---|---|
| `v0.5.0`, November 2025 | 61 KB (22%) | 59 KB (21%) | none |
| `v2.0.0`, February 2026 | 126 KB (4%) | 1,218 KB (44%) | none |
| `v3.2.0`, June 2026 | 571 KB (6%) | 5,757 KB (59%) | 60 |
| `v4.0.0rc9`, December 2026 | 1,150 KB (5%) | 14,053 KB (62%) | 434 |

- The turn is at `v2.0.0`, in February 2026. The months since June
  continued an established slope.
- Harness code doubled since June while its share went from about 6% to
  about 5%. It was not starved.
- **Counterexamples**, machinery removed: the service synchronisation
  transport, the bundled dashboard (commit `3d5c85d09c`), several team
  surfaces, half of the upgrade migrations, and built-in doctrine content,
  which moved to Open Packs.

*Interpretation.* Volume is not capability, in either direction. The
figures are given because the hypothesis is partly about proportion. The
verdict on (a) rests on sections 3 to 5, not on this table.

## 7. What it suggests for the architecture

*Advice.* The reconciled pages stated these as Candidates; the
disposition of the same day has since decided some of them, and the pages
say which. The links go to them.

- **Delivery and coordination are separable, and the evidence shows them
  fused.** A native artefact whose only content is an instruction to enter
  a coordination arrangement delivers nothing a performer can use alone
  ([harness adaptation](../../architecture/logical-architecture.md#harness-adaptation)).
- **The useful part to preserve is the mechanism of section 3**: knowing
  what each harness can take, writing it in that form, owning what was
  written and repairing it. It serves any authored material, not only
  Core's.
- **The part to recover is content that stands alone.** Authored
  operational skills are a kind of material with an author, and they are
  not the same as instructions for operating one product.
- **Projection loses information today, silently.** A profile projected as
  a stub does not say what it left out. The intended architecture asks
  that it say so.
- **Nothing here needs a new service.** The Charter service already
  resolves and serves; a harness can consult it directly or take a native
  projection. Which component carries the projection is not decided here.

The questions this leaves for the Architect are on the
[worklist](../../plans/open-decisions.md#harness-adaptation-and-native-delivery).
They were decided on 16 December 2026 ([disposition](../../context/architect-disposition-2026-12-16-native-kitty.md)).

## 8. Limits

- **Static reading.** No command was run and no provisioned project was
  inspected. Whether a delivered artefact loads in a given harness today is
  not shown.
- **Sampled.** One prompt family and about ten of 45 skills were read.
  About 280 intermediate tags were not.
- **The squad re-read only the claims marked *Observed (checked)*.**
  The rest are the research agent's reading.
- **Sizes are bytes in chosen path groups.** First-seen dates come from
  `git log` on paths and may miss renames.
- **"Stale" judgements about what a harness supports** rest on general
  knowledge and were not checked against vendor documentation.
- **Open Packs and Charter were read at their head only.** Charter pull
  request 780 was not read.
- **One model family** did the reading and the checking.
- **No user of Spec Kitty was asked** what they lost or gained. The
  consumer journey is read from the repository, not observed.

## 9. The site navigation

The same commission asked for a correction of the site's section
navigation. It is recorded on
[repository governance](../../operations/repository-governance.md#publication)
and in the [changelog](../../changelog/2026-12-16-operation-native-kitty.md);
the evidence is the
[navigation verification](./evidence/navigation-verification.md).
