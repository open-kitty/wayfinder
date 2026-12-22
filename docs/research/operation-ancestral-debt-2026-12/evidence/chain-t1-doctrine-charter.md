---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: chain T1: constitution, doctrine, charter"
description: "The delegate's report on the lineage from constitution through doctrine to charter in Core, February to December 2026. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, charter, doctrine, constitution]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chains
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the
> Operation Ancestral Debt research session on the lineage from constitution through doctrine to `src/charter`, 22 December 2026. Its
> text is unchanged; only the front matter and this note are added. The
> delegate was started by the session's lead with a written
> [brief](./brief.md). It shares the lead's harness, model family and brief,
> not its context or its conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/180076782443/scratchpad/` are the
> research session's scratch space, which no longer exists. `/home/user/…`
> paths are the session's local clones of the public repositories. What the
> session checked and condensed from this report is on the
> [chains](../chains.md) page; where the two differ, this report is the
> delegate's and the page is the session's.
>
> Passages labelled as proposed remediation are the delegate's hindsight.
> They are not proposals of this research, and none is a rule. Some
> figures here were corrected by the later [reviews](./reviews.md); the
> pages carry the corrected ones.

# Chain T1 — constitution → doctrine → charter → `src/charter` (Core), and its relation to the Charter service and Open Packs

Operation Ancestral Debt, chain tracer T1. Read-only. Roles, not names. Labels: **[Observed]**, **[Historical record]**, **[Candidate explanation]**, **[Decision]**, **[Proposed remediation]**.

## 1. Scope and method

**Read.** Core history at `origin/main` `fc3e52318e`, measured up to the pre-removal base `eacde182c8` (2026-12-20). Mission records (`spec.md`, `plan.md` where named) of: 011, 043, 044, 057 (+ created-dates of 045/046/048/054), 063, `excise-doctrine-curation-and-inline-references-01KP54J6`, `charter-ownership-consolidation-…-01KPD880`, `phase-3-charter-synthesizer-pipeline-01KPE222`, `layered-doctrine-org-layer-01KRNPEE`, `charter-mediated-doctrine-selection-01KRTZCA`, `charter-pack-activation-layer-01KSYE4V`, `doctrine-canonical-structure-remediation-01KYEYSD`, `drg-edge-migration-extractor-retirement-01KYFV8C`, `charter-preflight-missing-charter-advisory-01M050PD`, `charter-code-topology-01M152G1`, `charter-service-architecture-4x-01M40EXY`, `governance-realign-oct-direction`, `persistent-deactivation-ledger-01M59YAA`. Core ADRs `2026-02-23-1`, `2026-07-14-2`, `2026-07-15-1`, `2026-08-02-1`, `2026-08-16-2`, `2026-10-03-1`, `2026-10-12-2`, `2026-10-16-1` (context, decision, amendments; not every section). Charter-service README at its first docs commit and ADR-0008, 0010, 0013, 0015, 0055, 0084 (status + decision). Wayfinder ADR-0004 and ADR-0007 (status, context), glossary § Research vocabulary, CG-MEC-001/005. GitHub API: issues 461, 462, 832, 3101, 3664, 3732, 6099; PRs 305, 348, 390 (bodies only; saved under `scratchpad/gh/`).

**Not read.** Issue comments, PR reviews, CI states. Plans/tasks/research files of most Missions; roughly 200 other lineage specs were listed (§ 9) but not opened. Test bodies (counts only). The Charter service's code, and Open Packs' content history. `AGENTS.md`/charter text. Core's 28 November recovery assessment. Anything about `src/glossary` (another chain). Wayfinder's proposal was read for outline only; its content is taken from the recovery summaries.

**Extends, does not repeat.** Prior research established the end state, the allocation (Wayfinder ADR-0007), first-appearance dates and two size points for `charter`. New here: the pre-February baseline, the stated needs per introducing change, per-module growth, a dated decision chain for the move to a service that starts in February not August, measurement of what happened to `src/charter` after each decision date, and the April excision traced forward.

**Counting rules.** "Lineage packages" = `src/{doctrine,charter,constitution}` and `src/specify_cli/{constitution,charter,doctrine}`. Line counts are `.py` only unless stated. Commit dates are committer dates (`%cs`). A count of commits touching a path is not a count of changes to behaviour.

## 2. Dated chronology

| Date | Commit / record | What changed | Size |
|---|---|---|---|
| 2025-08-22 | `22c8928889` | Initial check-in carries `memory/constitution.md` (50 lines) and an update checklist: a Markdown file an agent fills in through a slash-command prompt. No Python. | 2 files |
| 2026-01-12 | spec 011 | "Constitution should never be a requirement. Solo developers and small teams often don't need formal constitutions." Constitution stays a template + prompt; one migration. | — |
| 2026-01-25 | `v0.13.1` | **[Observed]** no `src/specify_cli/constitution/` package exists; constitution = templates + `m_0_10_12_constitution_cleanup.py`. | 0 py modules |
| 2026-02-22 | `4e6077bb75` | First Python machinery: `specify_cli/constitution/{extractor,parser,sync,schemas,hasher}.py`, `constitution sync` CLI, `.kittify/constitution/`, migration `m_2_0_0_constitution_directory`. No Mission spec found for it. | 33 files, +3,884 |
| 2026-02-22 | `e4adfd7c8f` | "add deferred doctrine framework track on 2.x": `src/doctrine/` (schemas, curation, directives, tactics, styleguides, toolguides, templates) and a **second copy** of the mission trees (59 files under `src/doctrine/missions`, 67 kept under `src/specify_cli/missions`; 12 blob-identical). Adds `constitution/resolver.py` (144 lines). | 174 files, +18,246; 153 added, 21 modified |
| 2026-02-22 | `7bf4fae1e1`, spec 043 | "doctrine-lite": removes curation, agent-profile schema, empty scaffolding the same day; adds `generator.py`, `catalog.py`; injects governance header into `next` prompts. | +1,304 −1,123 |
| 2026-02-22 | `117e7de678`, spec 044 | Interview + compiler + first-load context bootstrap (`compiler.py` 543, `interview.py` 216). | +1,817 −1,870 |
| 2026-02-23 | `933849cdd5`, ADR `2026-02-23-1` | First doctrine ADR. Option 3 "Move doctrine selection/generation to an external service" considered, not chosen. | — |
| 2026-02-24 | `v2.0.0` | Lineage packages: 16 `.py` files, ≈2.7k lines; 20 dedicated test files; 3 lineage-named migrations. | |
| 2026-02-23 → 03-31 | specs 045/046/048/054/057 (created 02-23, 02-25, 03-08, 03-09, 03-19); PR 305 (opened 03-18, not merged) → PR 348 (opened 03-31) | A long-lived branch `feature/agent-profile-implementation` builds the full "doctrine stack" outside `main`. March on `main`: 4 lineage `.py` commits, net −8 lines. | PR 348: 712 files, +69,822 −992 |
| 2026-04-04 | `623057f978` (mission 057, PR 348) | Doctrine stack lands: 8 artefact kinds with repositories, agent profiles, step contracts, curation pipeline, `reference_resolver`; `src/constitution/` created as a "new peer package" while `src/specify_cli/constitution/` still exists. | 521 files, +41,384 |
| 2026-04-05 | `e4a1c75bac`, PR 390, spec 063 | constitution → charter rename, with migration `m_3_1_1_charter_rename` for three legacy layouts. PR opened and merged 83 minutes apart. | 324 files, +7,685 −13,289 |
| 2026-04-07 | issue 461 | EPIC "Charter as Synthesis & Doctrine Reference Graph": "the Charter / Doctrine / Glossary rebuild that began on April 7, 2026" — three days after 057 landed. | — |
| 2026-04-13 | `8fe5fa24d4` (Phase 0) | DRG: `graph.yaml`, validator, `build_context_v2`, migration `extractor.py` (514 lines). | |
| 2026-04-14 | `db451b8fe2` (Phase 1, #627) | Excision of curation, `_proposed/`, inline `tactic_refs`/`paradigm_refs`/`applies_to`, `reference_resolver`, legacy context builder. | 147 files, +8,637 −5,329 (src: +1,075 −2,574; kitty-specs +5,718) |
| 2026-04-17 | spec `…01KPD880` (#611) | Two overlapping charter packages (`src/charter`, `src/specify_cli/charter`) consolidated, 13 days after the second was created. | |
| 2026-04-18/19 | `cb9c4f8d02`, `602a8ca99a` (Phase 3) | Charter Synthesizer (model-driven generation behind an adapter seam). | 82 files, +16,281 |
| 2026-05-19 | `fa80fa0f96` (4 missions; issue 832) | Three-layer DRG (built-in / org / project), org packs, `pack_validator.py` (613), `org_charter.py` (455), `mission_type_profiles.py` (370). | 1,289 files, +69,031 |
| 2026-05-26 | `3bd6887582` | Charter preflight (`charter_runtime/preflight/`). | |
| 2026-05-31 → 06-02 | `f07bed9b1d`, `02df434f67`, `fe2c5695d9` | Activation layer: default charter pack, `pack_manager.py` (463), `consistency_check.py` (346), `activation_engine.py` (381); "hard restriction" model. | |
| 2026-06-16 | `v3.2.0` | Lineage: 167 `.py` files, ≈37.6k lines; 222 dedicated test files; 5 of 55 architectural gate files lineage-named; 12 lineage-named migrations. | |
| 2026-07-12 | Open Packs `4d88f4d` | Open Packs repository bootstrapped (5 commits in July, none in Aug–Sep). | |
| 2026-07-14/15 | ADR `2026-07-14-2`, `2026-07-15-1` | "Doctrine offers, charter activates, runtime consumes only activated" (operator-stated, binding). Records two mission trees, three governance surfaces, built-in identity hard-coded in ~9 lists. | |
| 2026-07-26 | `1a15bcf6c1`, `1aed89411b` | "The doctrine layer predates its own canonical model, and nothing enforces the model that replaced it." Five-mission remediation programme; extractor declared "scaffolding". | |
| 2026-07-31 | `51cf99e722` (`charter-delivery-finish-context-degod-01KYT4BY`, identified by name; spec not read) | `context.py` 3,049 lines (v3.2.0) → 632 (rc1), split into `context_renderers/` (5,002 lines / 15 files at rc1). | |
| 2026-08-02 | ADR `2026-08-02-1` | Charter wheel "extractable in principle"; cut-over deferred as one no-partial follow-on. | |
| 2026-08-05 | `8462468daa` | Built-in mission data → `packs/built-in/` in Core (502 files at rc1). | |
| 2026-08-16 | ADR `2026-08-16-2` | **[Decision]** Open Packs is source of truth for built-in doctrine (decider recorded as "Maintainer"). On 2026-10-11 its amendment records that Open Packs "holds **no** built-in content". | |
| 2026-08-22 → 31 | PR 3664, `58105021db`, `e72f8b8a0b` | "doctrine" term retired; 265 files relocated into `src/charter/offering`, offering/activation split; shim `src/doctrine.py` (115 lines). | 905 + 1,450 files touched |
| 2026-09-13 | `v4.0.0rc1` | Lineage: 228 `.py` files, ≈63.4k lines; 439 test files; 29 of 215 gate files; 15 migrations. | |
| 2026-09-30 | `6bb119d0d0` | Doctrine shim deleted (30 days after it was added). | |
| 2026-10-03 | ADR `2026-10-03-1` (Proposed) | Java charter service strangler: "Python is a temporary conformance oracle and write implementation, not the permanent production reader." | |
| 2026-10-09 | `6d3d4dd336`, `b89f353c89` (#3732) | "doctrine pack" → "Charter Pack" cutover; `tests/doctrine` → `tests/charter_offering`; migration `m_4_0_0rc6_charter_pack_cutover`. | 373 + 892 files |
| 2026-10-12 | ADR `2026-10-12-2`; `d082b18106` | **[Decision]** (operator) charter becomes an external contract package in its own repository. Lineage: 237 `.py` files, ≈67.6k lines; 545 test files; 39 of 322 gate files; 23 migrations. | |
| 2026-10-13 | Charter `7bd2e4bb7` | Charter service repository created. | |
| 2026-10-18/19 | Charter ADR-0008, ADR-0010; amendments to the three Core ADRs; issue 6099 re-scoped | **[Decision]** (operator ruling) rewrite and replace: "the Python charter stays in core until it is retired, and nothing Python moves". | |
| 2026-10-19 | `3f6ef61fc3` (#6451) | Core stops tracking `packs/built-in` and `packs/internal`; pins and fetches Open Packs (`pack_fetch.py`, `pack_pin.py`). | 648 files, −53,179 |
| 2026-10-20 | amendment to ADR `2026-10-16-1` | **[Decision]** (operator) after the contract's 1.0.0 cutover "the charter service is authoritative for activation"; until then Core's ledger is the authority. | |
| 2026-10-21 | `35436fc779` (#6496) | Core adds `activation_ledger.py` (1,347 lines) — "Core side of spec-kitty-charter ADR-0013". | src/charter +3,135 −569 |
| 2026-11-03 | Charter ADR-0055 | **[Decision]** (operator) design, not Core's Python answers, is the acceptance oracle; service first, Core's integration after. | |
| 2026-11-09 | `v4.0.0rc8` | Lineage ≈77.7k lines. | |
| 2026-12-01 | Wayfinder ADR-0004 | **[Decision]** (the Architect) Core adapts to the Charter and Events contracts. | |
| 2026-12-05 | Charter ADR-0084 | Service holds the authoritative active charter; Core's `activation.yaml` "is such a copy". | |
| 2026-12-16 | Wayfinder ADR-0007 | **[Decision]** (the Architect) Core executes work and consumes established governance. | |
| 2026-12-17 | `5bac870383` | Earliest commit found (message search, after 10-13) about Core distinguishing "governance-provider situations"; Charter client packaging follows 12-18/20. A service pin and companion wheel exist from 11-01/02 (`0d37f75acb`, `62ead105c7`). | |
| 2026-12-18 | Wayfinder proposal § 9 | **[Decision]** (the Architect) deletion first; no compensatory infrastructure for the incumbent. | |
| 2026-12-20 | `eacde182c8` | Base before removal: 248 `.py` files, 77,154 lines in `src/charter`; 632 dedicated test files; 47 of 354 gate files; 12 migrations. | |

## 3. The eight questions

### Q1. What need or constraint originally motivated it?

Three needs were stated, at three different times, and they are not the same need.

1. **Project principles available to agents (2025 → January 2026).** **[Observed]** From the first commit the product had a `constitution.md` that an agent fills from a prompt (`22c8928889`). **[Historical record]** spec 011 (`kitty-specs/011-…/spec.md@v2.0.0`): "Constitution should never be a requirement"; with no constitution, "Constitution Check section is skipped gracefully". At `v0.13.1` this need was met with no Python package at all.
2. **Deterministic, validated selection, and context in prompts (February).** **[Historical record]** spec 043 (`@7bf4fae1e1`): "Keep doctrine as a deterministic, constitution-first system"; "Ensure doctrine selections are read and surfaced in runtime prompt contexts"; non-goals "Building a full doctrine orchestration framework. Introducing new agent orchestration entities." Spec 044 (`@117e7de678`): "Rebuild constitution creation as an interview-driven compiler, not a static scaffold"; "first execution of `specify`, `plan`, `implement`, `review` includes constitution context automatically"; non-goal "New doctrine entity categories or orchestration runtime." ADR `2026-02-23-1` gives the drivers: "Make doctrine behavior auditable and deterministic. Keep governance artifacts local-first and repository-native. Enforce schema-level quality gates for doctrine artifacts." Its stated problem is partly reflexive: "Without an ADR, these choices are hard to evaluate and easy to accidentally regress."
3. **Reusable governance across an organisation, without forking (April–May).** **[Historical record]** issue 832 and spec `layered-doctrine-org-layer-01KRNPEE@fa80fa0f96`: "organisations must either fork the CLI to embed their governance standards, or repeat the same configuration in every project — both of which are unsustainable at scale." Spec 057 (`@8af53689a0`): "Today, the constitution interview is a disconnected step users must discover on their own"; profiles must be loaded "Without it, profiles are metadata that agents ignore."

**[Observed]** What "deferred doctrine framework track on 2.x" meant is not stated anywhere I found beyond the commit subject. The adjacent subjects on the same day read "apply PDR-aligned glossary semantics on 2.x (no doctrine layer)" (`e5e9bd6cf2`) and "make ci-quality workflow compatible with 2.x no-doctrine" (`691cbcea15`): the 2.x line had no doctrine layer that morning, a framework was added (`e4adfd7c8f`), and the same day spec 043 cut it back to "doctrine-lite". The framework that 043 declined then continued on a separate branch from 2026-02-23 (spec 045's created date) and landed on 2026-04-04.

### Q2. Which implementation or design choice introduced the machinery?

**[Observed]** The design choice is ADR `2026-02-23-1` option 2: "Store doctrine as typed, schema-validated repository artifacts and compile constitution bundles from them", with "Runtime default mission/template assets resolve from doctrine package assets (`src/doctrine/missions/...`)". It was chosen over "Keep doctrine behavior implicit in templates and command handlers" and over "Move doctrine selection/generation to an external service". The ADR records no reasoning against option 3 and no assumptions about process model or offline use; its only relevant driver is "local-first and repository-native". Deciders are recorded as teams, not persons.

Three consequences of that one choice recur through the chain:

- **Content and its interpreter live in the CLI wheel.** Authored material (directives, tactics, templates, mission definitions) became package data of a Python package, so every later question about content (who may add it, how an organisation extends it, how it is versioned) was answered by adding code to Core.
- **A second copy of the mission trees.** **[Observed]** `e4adfd7c8f` *added* `src/doctrine/missions/**` and kept `src/specify_cli/missions/**` (153 A, 21 M, no renames). **[Historical record]** ADR `2026-07-14-2`, five months later: "two parallel trees and three competing governance surfaces … The two trees have already drifted with no parity guard". `src/specify_cli/missions` still held 37 files at the base.
- **Compilation.** The constitution became a compiled bundle (Markdown → `governance.yaml`, `directives.yaml`, `metadata.yaml`, later `references.yaml`, `library/`, `context-state.json`), which created derived state that can be stale, and so `sync`, hashing and freshness checks from the first day (`4e6077bb75`).

Per-module introductions (`git log --diff-filter=A --follow`; "commits" = commits in the follow log up to the base; lines at intro / v3.2.0 / rc1 / 2026-10-12 / base):

| Module at base | Introduced | Introducing Mission / issue, stated need | Lines | Commits |
|---|---|---|---|---|
| `activation/compiler.py` | 2026-02-22 `117e7de678` (as `specify_cli/constitution/compiler.py`) | spec 044: interview answers + doctrine → constitution bundle | 543 / 1,012 / 1,750 / 2,250 / 2,266 | 72 |
| `activation/resolver.py` | 2026-02-22 `e4adfd7c8f` | validate selections "against concrete doctrine catalogs" (spec 043) | 144 / 459 / 1,030 / 1,075 / 1,211 | 57 |
| `activation/interview.py` | 2026-02-22 `117e7de678` | spec 044 | 216 / 615 / 814 / 829 / 829 | 27 |
| `activation/context.py` (+ `context_renderers/`) | 2026-02-22 `117e7de678` (as `specify_cli/constitution/context.py`; the follow log stops at `623057f978`) | spec 044: first-load context in prompts | 218 (v3.0.0) / 3,049 / 632 / 630 / 702; renderers 920 / 5,002 / 5,095 / 5,283 | 78 |
| `offering/drg/migration/extractor.py` | 2026-04-13 `8fe5fa24d4` | issue 462 WP0.2 "Migration script: extract inline references" | 514 / 884 / 1,944 / 2,147 / 2,166 | 65 |
| `activation/synthesizer/` | 2026-04-18 `cb9c4f8d02` | Phase 3: "the charter interview collects project-specific signal … and then discards the opportunity to materialize *project-tuned* doctrine" | — / 5,998 (21 files) / 7,339 / 7,200 / 9,072 (27 files) | — |
| `offering/packs/pack_validator.py` | 2026-05-19 `fa80fa0f96` (as `specify_cli/doctrine/pack_validator.py`) | issue 832: pack authors "validate and assemble packs before publication" | 613 / 1,082 / 1,569 / 2,152 / 2,249 | 40 |
| `activation/mission_type_profiles.py` | 2026-05-19 `fa80fa0f96` | `charter-mediated-doctrine-selection`: mission-type-scoped governance profile; "Silent fallback to `software-dev-default` is explicitly forbidden" (module docstring) | 370 / 494 / 1,434 / 1,451 / 1,626 | 51 |
| `activation/org_charter.py` | 2026-05-19 `fa80fa0f96` | org layer | 455 / 777 / 935 / 1,140 / 1,179 | 34 |
| `activation/pack_manager.py` | 2026-05-31 `f07bed9b1d` | `charter-pack-activation-layer`: "the charter activation state is written but never read … two WPs produced correctly-implemented components that are never called" | 463 / 740 / 1,011 / 1,063 / 1,555 | 52 |
| `activation/consistency_check.py` | 2026-05-31 `02df434f67` | same Mission: "a consistency validation command" | 346 / 380 / 1,803 / 1,700 / 1,832 | 33 |
| `activation/activation_engine.py` | 2026-06-02 `fe2c5695d9` | "pure plan_activation/commit_plan activation seam" | 381 / 387 / 519 / 666 / 1,086 | 25 |
| `offering/drg/merge.py` | 2026-06-02 `348ef90db7` | three-layer merge relocated into doctrine | 477 / 478 / 1,300 / 1,342 / 1,486 | 27 |
| `activation/activation_ledger.py` | 2026-10-21 `35436fc779` | `persistent-deactivation-ledger`: "A user who deactivates a charter artifact expects it to stay gone. Today it does not"; Input: "Core side of spec-kitty-charter ADR-0013" | 1,347 / — / — / — / 1,467 | 10 |

**[Observed]** Why process definition came to "travel as governance" (an open item in the recovery record) has a dated origin here: `mission_type_profiles.py` enters on 2026-05-19 as a *governance profile loader keyed on mission type*; ADR `2026-07-15-1` then decides (operator-stated, binding) that mission types, step contracts, gates and templates are activated "by the same mechanism for every artefact kind". From that date the process definition is, by decision, an activatable governance artefact.

### Q3. Under what architectural assumptions was the choice reasonable?

**[Observed / Historical record]** The assumptions were implicit in February and written down only when they were being withdrawn:

- One process, one repository, files on disk: "local-first and repository-native" (ADR `2026-02-23-1`).
- No service existed. The Charter repository dates from 2026-10-13; Open Packs from 2026-07-12 and held no built-in content until October (ADR `2026-08-16-2`, amendment of 2026-10-11).
- Governance is optional and small: spec 011, and spec 043's non-goals.
- ADR `2026-10-03-1` states the withdrawn assumption: "Charter guidance is currently loaded, parsed, merged, activated, and resolved in Python for each CLI or agent interaction. Repeated process startup and graph construction are hypothesized to make high-frequency reads expensive, but that has not been established by an end-to-end benchmark. Independently of performance, the current shape makes the capability harder to offer consistently through CLI, REST, and MCP."

**[Candidate explanation]** Within those assumptions, typed artefacts plus a compiler in the CLI was a proportionate answer to need 2 at February's size (≈2.7k lines). It stopped being proportionate when need 3 (organisations, packs, layering, activation) was answered in the same place, because that need is a multi-party distribution and applicability problem and the single-process assumption was not revisited when it was taken on. Refuted if a record from April–May shows a service or separate package was weighed for the org layer and rejected on grounds that still held; I found none, but did not read `docs/development/layered-doctrine-resolution-design.md`.

### Q4. Which subsequent changes enlarged, duplicated, reinforced or protected it?

**[Observed]** Monthly `.py` churn in the lineage packages (commits / added / removed / net): Feb 4 / 3,004 / 276 / +2,728; Mar 4 / 89 / 97 / −8; Apr 47 / 21,943 / 5,902 / +16,041; May 54 / 16,443 / 1,497 / +14,946; Jun 69 / 6,711 / 1,906 / +4,805; Jul 87 / 19,235 / 6,998 / +12,237; Aug 120 / 16,814 / 8,414 / +8,400; Sep 164 / 11,358 / 4,070 / +7,288; Oct 174 / 19,089 / 10,167 / +8,922; Nov 85 / 3,632 / 1,200 / +2,432; Dec (to base) 21 / 593 / 1,164 / −571. The nets sum to the base figure within 0.1%.

Enlargement came in four distinguishable ways.

- **A large body built off `main` and landed at once.** Mission 057 was developed from 2026-02-23 on a feature branch and merged as PR 348 (+69,822 lines) on 04-04. It reintroduced what spec 043 had removed six weeks earlier (agent-profile governance, curation) and created a second charter package beside the first. **[Observed]** Three days later issue 461 opened a "rebuild"; within ten days Phase 1 excised 057's curation pipeline and reference resolver; within thirteen the duplicate package was consolidated.
- **Each new requirement answered as a new layer in the same package.** Org layer (May 19), activation and hard restriction (May 31), default charter pack "so that existing users retain all currently available behavior under the new hard-restriction model", consistency check, cascade, presets, scope, ledger. **[Historical record]** `charter-pack-activation-layer` spec: the previous Mission's state "is written but never read". ADR `2026-07-15-1`: the default is "**triple-sourced** (constants, `default.yaml`, `merge_defaults`)"; "the identity of the four built-ins is hardcoded in ~9 independent lists, two of which have already drifted".
- **Duplication that later had to be reconciled.** Two mission trees (Feb 22 → base); two charter packages (Apr 4 → 17); inline references beside the graph (below, § 5); activation state in several homes (`config.yaml`, the `charter.yaml` its pointer names, `answers.selected_*`: spec `persistent-deactivation-ledger`), reconciled by adding a fourth. These are within-component cases of **competing semantic authorities (CG-MEC-001)**; the term was defined on a cross-component lifecycle, so the fit is by analogy.
- **Relocation and renaming.** Three whole-tree renames in six months: constitution → charter (04-05, 324 files), doctrine → `charter/offering` (08-31, 265 files moved, 825 importers), "doctrine pack" → "Charter Pack" (10-09, 373 + 892 files). **[Historical record]** issue 3732: "'doctrine' reads badly to an Anglo-American audience, and military vocabulary is a real problem for words that install into a customer's own infrastructure." Each rename added a migration, compat readers and new gates (spec `charter-code-topology`: a new AST gate "is a **hard M2 exit criterion**"; "deprecation-warning compat readers (CR-02…CR-07)"). None changed which component held the responsibility. Wayfinder ADR-0007 later put this in one sentence: "Relocation may be a useful evolutionary intervention, but it is not evidence of correct architectural allocation."

### Q5. Which tests, gates, ratchets, compatibility accommodations, guidance or decisions made it expensive to change or remove?

**[Observed]** Stock at each revision (one counting rule per column; columns are different populations and are not to be added):

| Revision | Lineage `.py` files | Dedicated test `.py` files¹ | Architectural gate files with a lineage word in the name² / all | Lineage-named migrations³ |
|---|---|---|---|---|
| v2.0.0 (02-24) | 16 | 20 | 0 / 0 | 3 |
| v3.1.0 (04-07) | 87 | 85 | 0 / 3 | 8 |
| v3.2.0 (06-16) | 167 | 222 | 5 / 55 | 12 |
| v4.0.0rc1 (09-13) | 228 | 439 | 29 / 215 | 15 |
| 2026-10-12 | 237 | 545 | 39 / 322 | 23 |
| base (12-20) | 248 | 632 | 47 / 354 | 12 |

¹ under `tests/{doctrine,charter,charter_offering,constitution}` and `tests/specify_cli/{constitution,charter}`. ² name matches `charter|doctrine|drg|pack|activation|offering`. ³ file name matches `charter|constitution|doctrine|activation|pack`; the fall from 23 to 12 follows the 3.2.7 upgrade floor, already recorded.

Dedicated test files grew faster than source files after June (222 → 632 while source went 167 → 248). I did not read the tests, so I make no claim about their value; **structural ossification** and **incidental-verification rigidity (CG-MEC-017)** are *not established by this chain*.

Specific accommodations with a dated origin:

- **Tests and ratchets as the definition of done.** **[Historical record]** `charter-mediated-doctrine-selection` spec: "The canonical executable spec is the 7-file ATDD suite … Mission work is complete when the 29 failing-first assertions all turn green, the boundary ratchet's allowlist drops to its documented final size". Phase 1 spec NFR-002b: "the same command invocations must return byte-identical JSON" against a mission-owned baseline — the earliest byte-identity requirement on charter context that I found (2026-04-14). Whether that baseline survived as a standing test I did not establish; it is a lead for the "Unlocated specimen", not a location of it.
- **Core's Python as the acceptance oracle for its own replacement.** **[Historical record]** ADR `2026-10-03-1` amendment: "makes the conformance corpus the only gate"; issue 6099: "The corpus is the only gate for the later switch-over"; Charter ADR-0008: the corpus "adds expected results produced by the Python charter". **[Decision]** Reversed by operator ruling on 2026-11-03 (Charter ADR-0055 D3). For those two weeks, making the incumbent's answers right was, by recorded decision, a precondition of replacing it.
- **Boundary baselines.** ADR `2026-10-16-1`: "236 `(file, module)` reaches … into `charter.activation` internals as a shrink-only baseline". The baseline priced the coupling and kept it visible; it also made "drain the reaches onto a seam" the unit of progress, which is work on the incumbent.
- **Immutable migrations and legacy layouts.** Rename migration for three layouts (spec 063); `m_4_0_0rc6_charter_pack_cutover`; the ledger migration. Spec `persistent-deactivation-ledger`: inside the upgrade runner "the seam keeps targeting the legacy surface so shipped migrations that run before the ledger migration behave byte-for-byte as today".
- **A gate that passed while violated.** **[Historical record]** ADR `2026-08-02-1`: the layer rule "was **green with the violation present** … A gate that cannot fail on the one violation it nominally guards is worse than no gate: it manufactures false confidence." This is recorded by Core itself and is an instance of **assurance debt** in the glossary's sense.
- **Governance as a precondition of work.** **[Historical record]** spec `charter-preflight-missing-charter-advisory` (2026-08-16): "`spec-kitty next` / `spec-kitty implement` hard-block on a missing charter"; "blocks the primary mutation path for every fresh project until governance is set up". January's "never a requirement" had been inverted by mechanism, not by decision, and was repaired by an advisory mode. Commit `65089d28aa` (10-25) records the same shape again: "implement then refused every work package with `synthesized_drg missing`".

### Q6. When did the original need disappear, move, or cease to justify the implementation?

The needs did not disappear. The *allocation* moved, in dated steps, and it was decided earlier than its acceptance in Wayfinder.

| Date | Record | Standing |
|---|---|---|
| 2026-02-23 | Core ADR `2026-02-23-1`, option 3 | External service considered, not chosen. Foreseeable, not decided. |
| 2026-08-02 | Core ADR `2026-08-02-1` | Separate wheel "extractable in principle", deferred. |
| 2026-08-16 | Core ADR `2026-08-16-2` | **[Decision]** authored content belongs to Open Packs. Not true on disk until 2026-10-19 (`3f6ef61fc3`). |
| 2026-10-03 | Core ADR `2026-10-03-1` (Proposed) | Python "temporary". Proposed, accepted 10-18/19. |
| 2026-10-12 | Core ADR `2026-10-12-2` | **[Decision]** (operator) own repository, still Python. Superseded seven days later. |
| 2026-10-18/19 | Charter ADR-0008/0010; Core amendments | **[Decision]** (operator ruling) the Python charter is to be **retired and replaced**. This is the date retirement was decided. |
| 2026-10-20 | Core ADR `2026-10-16-1` amendment | **[Decision]** service authoritative for activation "after the cutover". |
| 2026-11-03 | Charter ADR-0055 | **[Decision]** service first; Core's answers no longer the oracle. |
| 2026-12-01, 12-05 | Wayfinder ADR-0004; Charter ADR-0084 | **[Decision]** Core adapts; the service's store is the record. |
| 2026-12-16 | Wayfinder ADR-0007 | **[Decision]** (the Architect) the allocation as architecture. |
| 2026-12-18 | Wayfinder proposal § 9 | **[Decision]** deletion first. |

**[Observed]** What happened to `src/charter` after each date (`git log eacde182c8 --since=<date> --no-merges -- src/charter`, `.py` numstat; test churn is `tests/charter` + `tests/charter_offering`):

| Since | Commits | `.py` added / removed | Test lines added / removed |
|---|---|---|---|
| 2026-10-13 (service repo created) | 273 | 14,931 / 5,368 (all files 15,840 / 5,887) | — |
| 2026-10-19 (retire-and-replace ruled) | 249 | 14,354 / 5,278 | 31,138 / 11,163 |
| 2026-10-21 | 207 | 9,476 / 3,604 | 19,180 / 5,384 |
| 2026-11-04 (after ADR-0055) | 89 | 1,817 / 1,632 | 4,168 / 4,465 |
| 2026-12-06 | 28 | 593 / 1,164 | 730 / 4,102 |
| 2026-12-17 | 4 | 16 / 525 | 69 / 825 |

Per ISO week: W42 24, W43 59, W44 64, W45 79, W46 5, W47 6, W48 3, W49 5, W50 16, W51 12. By area (all files): `activation` +12,021 −3,936; `offering` +3,623 −1,413. By subject prefix: fix 145, feat 43, docs 43, refactor 32, perf 4, other 6. By scope tag: `fix(charter)` 57, `fix(landing)` 45, `feat(charter)` 21, `docs(landing)` 21; 76 of 273 carry the `(landing)` scope, which marks review fold-ins. Of the 273 commit messages, 2 mention the Charter service or one of its ADRs and none mentions "conformance".

Systematic sample (every 11th of the 273 in date order, n = 25), classified from subject, body and the `src/charter` part of the diff:

| Class | n | Members |
|---|---|---|
| Defect fix in incumbent behaviour | 10 | `aee4c36692`, `dbde24f8e6`, `63548b238e`, `874613dba7`, `c18c800d57`, `af8f7d0fc4`, `ca20998173`, `7f964dcaa8`, `6aac4c380a`, `7bd0287ad9` |
| New capability in the incumbent | 4 | `93e515af6b` (mission-type capability facets), `ae0cc425e1` (synthesis lock, +181), `d93a3cca10` (selection resolver, +166), `8af0703af0` (resynthesis layer split) |
| Responsibility moved out, with new machinery to follow it | 1 | `3f6ef61fc3` (content to Open Packs; `pack_fetch`/`pack_pin` added, +551 in `src/charter`) |
| Compatibility / migration repair | 1 | `65089d28aa` (upgrade step seeded an absent activation key) |
| Gate-driven with no behaviour change | 2 | `e43118c11f` (shipped-text gate), `d0ce154a32` (mypy) |
| Incidental (≤ 4 lines; subject elsewhere) | 3 | `8078451928`, `c678037c8b`, `1f6326a74f` |
| Documentation | 1 | `c5a40a8c9d` |
| Removal / de-duplication (all December) | 3 | `619b756d56` (−274), `ef5fd00e43`, `38924dbe1a` (−105) |

Reading:

- **[Observed]** Yes: Core's implementation was repaired and extended after its retirement had been ruled. Between 2026-10-19 and 2026-11-03 it gained about 12.5k and lost about 3.6k `.py` lines (difference of the two rows above), including an entirely new 1,347-line ledger, a language catalogue and authority (`#6444`, four `feat` commits on 10-20), a synthesis lock, org-pack registration commands (`#6267`), and pack fetch and pin (the pin lockfile and `vendor` command are from 10-18).
- **[Observed]** This was not concealed drift. The rulings themselves kept the incumbent in service: "the Python charter stays in core until it is retired"; "Python code remains the production writer initially"; "Until then the activation ledger stays core's authority". The ledger Mission's first input line cites the service's ADR. Growth after the ruling was **transitional complexity** created knowingly, plus continued product work on Core's own issue queue.
- **[Observed]** Growth stopped at the ruling of 2026-11-03, not at the creation of the service and not at ADR-0007: net `.py` change from 11-04 to the base is +185, and from 12-06 it is negative. The fall also coincides with the rc8 cut (11-09). I cannot separate the two.
- **[Candidate explanation]** **Repair of a superseded responsibility (CG-MEC-005)** fits the 10-19 → 11-03 window only in part. The catalogued mechanism has a local blocker framing success as restoring the incumbent. Here the incumbent was still the only working provider, and until 11-03 its answers were the designated oracle; repairing it was the decided course, not a reflex. The term fits better for single episodes after 12-01 (the catalogued pack-descriptor case of 17 December). Refuted for October if a record shows the repairs were made against the stated direction; the two-in-273 mention rate shows only that the commit messages did not refer to the direction, which is silence, not contradiction.
- **[Candidate explanation]** What the record lacks between 10-19 and 12-18 is a dated end condition for the incumbent and a rule about what work on it was still worth doing. "Until it is retired" and "post-GA" carried no date; the GA date itself was removed on 10-12 ("done when done"). **Historical Calcification** does not fit well: the old assumption was reassessed, on record, in October. What persisted was the implementation's work queue.

### Q7. Which useful guarantees or intellectual assets survived the retirement?

This chain can only say what the lineage produced that the allocation kept (who holds it after removal is established elsewhere).

- **The conceptual model.** The artefact taxonomy of February (paradigm, directive, tactic, styleguide, toolguide, template set: `glossary/contexts/doctrine.md@e4adfd7c8f`), agent profiles with inheritance (spec 057), the reference graph (issue 462), the three layers (issue 832), "offers / activates / consumes" (ADR `2026-07-15-1`), and the deny-list semantics of deactivation (the ledger Mission and Charter ADR-0013, which cite each other). **[Observed]** The Charter service's ADR-0013 was accepted on the same day (2026-10-19) as Core's Mission was created: the decision was made once and implemented twice.
- **The authored content.** Built-in and internal packs moved to Open Packs on 2026-10-19 (`3f6ef61fc3`, −53,179 lines in Core).
- **Stated guarantees worth keeping as requirements.** No silent fallback to the software-development type for other Mission Types (ADR `2026-07-14-2`: a documentation Mission "silently loads **software-dev** doctrine"); "A user who deactivates a charter artifact expects it to stay gone"; a pack path must not escape its root (`7f964dcaa8`); governance is optional for a fresh project (spec 011, restored by the advisory Mission).
- **Recorded diagnoses.** ADR `2026-07-14-2`, ADR `2026-07-15-1` and the 26 July programme record are precise descriptions of the liabilities, written five months before removal. They are evidence that the liabilities were known and named inside Core.
- **Not carried.** The interview and synthesizer (9,072 lines at the base) have no service equivalent per prior research; the curation pipeline's staging-with-provenance was removed in April with no successor in Core (a candidate case of **capability attrition through migration (CG-MEC-018)**; whether anyone used it is not established).

### Q8. What alternative engineering responses would have addressed the need without perpetuating the liability?

**[Proposed remediation]**, each tied to a point where the record shows the choice was open:

1. **Keep authored material and its interpreter apart from the first day.** February's ADR put content in a Python package. Content as data with a published schema (which ADR `2026-08-16-2` and Charter ADR-0015 later decide) would have let need 3 be met by distribution, not by code in Core.
2. **Record the rejected option's reasons and a revisit trigger.** Option 3 of ADR `2026-02-23-1` has no reasoning. A line such as "revisit when governance must be shared across repositories" would have fired on issue 832 (27 April).
3. **Land large bodies incrementally, or not at all.** The 057 landing reintroduced declined scope and was partly excised within ten days. A rule that a branch may not land what an accepted spec's non-goals exclude without a superseding decision would have forced that decision in February or March.
4. **Give every transitional tool an end condition that something checks.** The extractor (§ 4) and the "post-GA" activation rework had none; the April excision's completeness check was not kept as a standing check and one excised name was back the next day.
5. **When retirement is ruled, rule the incumbent's work queue in the same record.** On 2026-10-19 the record said what would replace the Python charter and not what work on it was still justified. A short list (data-loss and security fixes yes; new capability no; capability the replacement needs is specified there, not built here first) would have covered the ledger, the language authority and the pack machinery.
6. **Do not make the incumbent the oracle for its replacement.** Tried 10-03 → 11-03 and withdrawn by ruling. The design-as-oracle position of ADR-0055 was available from the start.
7. **Rename last.** Three whole-tree renames were spent on an implementation whose location was under review from 2 August.

## 4. The April excision as precedent (task item d)

**What was removed.** **[Observed]** `db451b8fe2` (#627, 2026-04-14): `src/doctrine/curation/`, the `spec-kitty doctrine curate|promote|reset|status` CLI, `validators/doctrine_curation.py`, the `_proposed/` trees, inline `tactic_refs`/`paradigm_refs`/`applies_to` in YAML, schemas and models, `charter/reference_resolver.py`, the legacy context builder. Source: +1,075 −2,574 lines; tests: `tests/charter` −1,815, `tests/doctrine` −810; Mission record +5,718.

**Why.** **[Historical record]** spec: "The coexistence of both models is the root problem. It doubles maintenance cost, permits inline/edge drift … and keeps the legacy resolver, the legacy context builder, and the curation UX alive." Authority: "EPIC #461 §10 and the Phase 1 tracking issue #463 have explicitly authorized excision — **no fallback, no backwards compatibility, just excise it**"; constraint C-001 "No fallback, no backwards compatibility, no deprecation shim, no dual-read mode". Method: an occurrence map and "verification-by-completeness", with a grep-zero requirement (NFR-004).

**Why it is a precedent.** Core removed a ten-day-old subsystem outright, under an explicit authorisation, eight months before Saving Grace, using the same stance (deletion, no shim). The excised parts were young, had no shipped migrations and "curation was never advertised for project use". Removal was cheap because nothing had yet accumulated around them.

**Did the removed thing come back?** In two different senses.

- *The curation pipeline as code*: no. **[Observed]** No `curation` package and no `_proposed/` directory exists at the base. Curation continues as an activity carried out through agent profiles and Ops (commit subjects `op(curator-…): classify`), which is a relocation of the activity out of Python.
- *One excised symbol*: yes, within a day. **[Observed]** Occurrences of `include_proposed` in `src`: 14 before the excision, 0 at `db451b8fe2` (as FR-011 and NFR-004 required), 12 at `ec843dd7f8` on 2026-04-15 ("fix: remove pytest and junit prompt bias (#656)", `src/charter/catalog.py` +76), 16 at v3.2.0, 17 at rc1, 11 at the base, with no `_proposed/` directory in the tree at any of those points. At the base `load_offering_catalog(include_proposed=False)` documents itself: "accepted for call-site compatibility but has no effect". This is **vestigial complexity** with an exact birth date. **[Candidate explanation]** A change prepared against the pre-excision tree landed the day after and carried the parameter back; nothing re-ran the Mission's completeness check after the Mission closed. Refuted if #656 was written after the excision and chose the parameter deliberately; I did not read PR 656.
- *The competing authority that Phase 1 set out to remove*: it persisted under another field and grew. **[Observed]** Files with inline `tactic_refs`: 22 before, 1 after. But YAML files with a top-level `references:` list: 55 before, 47 after, 103 at v3.2.0, 139 on 26 July, 152 at rc1; files with `directive-references`: 14, 14, 23, 24, 27. The migration extractor that read them: 514 lines in April, 884 at v3.2.0, 1,229 in July, 2,166 at the base. **[Historical record]** 26 July programme record: "The doctrine layer predates its own canonical model, and nothing enforces the model that replaced it"; operator framing: "The extractor is to be considered as mostly a migration/curation enabler, not a stable, repeatable system"; "559 MIGRATE-class entries across 169 files"; the freshness canaries had degenerated to "`overlay == overlay` — vacuous for 72% of the edge set, and no requirement noticed". **[Observed]** The Mission that would retire the extractor (`drg-edge-migration-extractor-retirement-01KYFV8C`) still reads "NOT YET SPECCED — deliberately" at the base; it has no plan or tasks. The extractor and its 2,223-line overlay left Core only with the whole package.

**[Candidate explanation]** Phase 1's completeness check was lexical (named strings grep to zero) and ran once, inside the Mission. It was satisfied while the same kind of thing continued under names not on the list, and it did not hold the day after for a name that was on the list. Refuted if `references:` in April was a different relationship from the excised fields; the July record treats them as the same class ("inline_reference_inventory").

## 5. Counterexamples and competing explanations

1. **Building in Core was the only way to meet the need for eight months.** No service existed before 2026-10-13, and I found no Core commit that reads governance from the service at run time before mid-December (message search only; the direction check of 14 December already records "Responsibilities transferred from Core to Charter in the window: none"). Throughout, Core's Python was the only thing that put governance context into prompts (from 2026-02-22) and the only thing that gave an organisation a shared pack without forking (from 2026-05-19, issue 832 closed "completed"). These were delivered to users in releases v2.0.0 through rc9.
2. **Growth that answered recorded defects.** The July ADRs and the preflight advisory Mission fix real misbehaviour (non-software Missions inheriting software doctrine; fresh projects blocked). The ledger fixes a real user-visible fault ("Today it does not" stay gone). Ten of 25 sampled post-October commits are defect fixes with a stated user-visible symptom.
3. **Core removed things repeatedly.** April excision; `context.py` 3,049 → 632 lines; doctrine shim added 08-31, deleted 09-30; `charter sync` no-op command removed 10-13 (`0189965d78`, −630); packs content −53,179 on 10-19; December net-negative. Removal was possible whenever a decision or a named programme asked for it, which agrees with the recovery record's "no unprompted removal".
4. **The package was a clean leaf.** `src/charter` imported only `kernel` (ADR `2026-08-02-1`, gate repaired in WP10). That boundary is an intended architectural one and is what made deletion tractable; tests pinning it are not structural ossification by the glossary's own definition.
5. **Transitional work was labelled as such.** The October rulings say "until", "temporary", "initially". The record is candid; what it lacks is dates.
6. **Competing explanation: release push, not responsibility drift.** September–October is also the 4.0 release-candidate run (rc1 09-13 → rc8 11-09). The W42–W45 burst (226 of 273 commits) may be release hardening of the only shipping implementation. The drop in W46 fits both the rc8 cut and the 11-03 ruling.
7. **Competing explanation: authorship volume.** 76 of 273 post-October commits are review fold-ins; some of the count is the landing procedure's granularity, not additional change.
8. **Term that does not fit:** **Content Duplication as Capability Compensation (CG-PAT-011)** for the February second mission tree. The copy is observed; a missing composition capability as its motive is not. **Vestigial complexity** fits the `charter sync` no-op (removed) and the legacy `specify_cli/missions` configuration; it does not fit the extractor, which was transitional and unfinished, not purposeless. **The Configurable Monolith (CG-PAT-012)** is supported as a historical record by ADR `2026-07-15-1` (built-ins hard-coded in ~9 lists; an unactivated type on disk "is fully runnable"); I add no new specimen. **Inverted assurance (CG-PAT-013)** and **methodological entanglement (CG-MEC-002)**: not assessed.

## 6. What could not be established

- Why the framework was "deferred" on 2.x, and who commissioned bringing it in on 22 February. No Mission record exists for `4e6077bb75` or `e4adfd7c8f`.
- The reasoning against the external-service option in February.
- Whether the org layer (issue 832) was weighed against a separate package or service.
- Who approved the 057 landing after spec 043 had excluded its scope; commit identity and co-author trailer say nothing about approval.
- Whether the W42–W45 work was driven by the conformance programme, the release, or the ordinary issue queue: commit messages do not say (2 of 273 mention the service).
- Whether the April byte-identical baseline became a standing test (the "Unlocated specimen").
- Value or redundancy of the 632 dedicated test files and 47 gate files: counted, not read.
- Whether anyone used the curation pipeline or the synthesizer in the field.
- The content of the confidential strategy material behind the 12 October direction (the Mission record declines to reproduce it).
- Dates are committer dates of rebased or squashed commits; development may precede them (057 by six weeks).

## 7. Reproduction commands

Run in `/home/user/open-kitty/spec-kitty` unless noted; `B=eacde182c899cac434fd64e08293af5fe5b30e51`.

```bash
# Mission specs of the lineage, by add date
git log origin/main --diff-filter=A --format='%cs %h' --name-only -- 'kitty-specs/*/spec.md' \
 | awk '/^20/{d=$1" "$2;next} NF{print d,$0}' \
 | grep -iE 'doctrine|charter|constitution|governance|pack|drg|profile|activation|offering' | sort
# Monthly .py churn in the lineage packages
git log $B --since=2026-02-01 --no-merges -M --numstat --format='@%cd' --date=format:'%Y-%m' -- \
 'src/doctrine/*.py' 'src/charter/*.py' 'src/constitution/*.py' 'src/specify_cli/constitution/*.py' \
 'src/specify_cli/charter/*.py' 'src/specify_cli/doctrine/*.py' \
 | awk '/^@/{m=substr($0,2);c[m]++;next} NF==3&&$1!="-"{a[m]+=$1;d[m]+=$2} END{for(m in c)print m,c[m],a[m],d[m],a[m]-d[m]}' | sort
# Module origin and commit count (repeat per path)
git log $B --follow -M40% --format='C %cs %h %s' --name-status -- src/charter/activation/compiler.py
# Lines of one module at a revision (try each historical path)
git cat-file -p v3.2.0:src/charter/compiler.py | wc -l
# src/charter after a decision date: commits, per week, churn, tests
git log $B --since=2026-10-13T00:00:00Z --no-merges --format=%h -- src/charter | wc -l
git log $B --since=2026-10-13T00:00:00Z --no-merges --format='%cd' --date=format:'%G-W%V' -- src/charter | sort | uniq -c
git log $B --since=2026-10-19T00:00:00Z --no-merges --numstat --format= -- 'src/charter/*.py' \
 | awk '$1!="-"{a+=$1;d+=$2} END{print a,d}'
git log $B --since=2026-10-19T00:00:00Z --no-merges --numstat --format= -- tests/charter tests/charter_offering \
 | awk '$1!="-"{a+=$1;d+=$2} END{print a,d}'
# The 25-commit sample: every 11th, offset 6, in date order
git log $B --since=2026-10-13T00:00:00Z --no-merges --reverse --format='%cs %h %s' -- src/charter | awk 'NR%11==6'
# Stock of tests, gates, migrations at a revision R
git ls-tree -r --name-only $R tests | grep -E '^tests/(doctrine|charter|charter_offering|specify_cli/constitution|specify_cli/charter|constitution)/' | grep -c '\.py$'
git ls-tree -r --name-only $R tests/architectural | grep -iE 'charter|doctrine|drg|pack|activation|offering' | grep -c '\.py$'
git ls-tree -r --name-only $R src/specify_cli/upgrade/migrations | grep -icE 'charter|constitution|doctrine|activation|pack'
# Excision traced forward
for r in db451b8fe2~1 db451b8fe2 ec843dd7f8 v3.2.0 v4.0.0rc1 $B; do
  git grep -c 'include_proposed' $r -- src | awk -F: '{s+=$NF} END{print s+0}'; done
git show --format= --numstat db451b8fe2 | awk '{split($3,a,"/");k=a[1]"/"a[2];p[k]+=$1;m[k]+=$2} END{for(k in p)print p[k],m[k],k}'
for r in db451b8fe2~1 db451b8fe2 v3.2.0 1a15bcf6c1 v4.0.0rc1; do
  git grep -l -E '^references:' $r -- 'src/doctrine/*.yaml' 'packs/*.yaml' | wc -l; done
# Two mission trees at introduction
git show e4adfd7c8f --format= -M --name-status | cut -c1 | sort | uniq -c
# Charter service and Wayfinder records
git -C /home/user/open-kitty/spec-kitty-charter show origin/main:docs/adr/0008-rewrite-and-replace-against-bdd-and-openapi-contracts.md
git -C /home/user/open-kitty/spec-kitty-charter log --diff-filter=A --format='%cs %h' -- docs/adr/0055-cutover-sequencing-the-java-service-first.md
sed -n 1,60p /home/user/wayfinder/docs/adr/0007-core-executes-work-and-consumes-established-governance.md
```

Working files left in the scratchpad: `t1-charter-py-lines.txt` (per-file lines at the base), `t1-charter-post-oct13.txt` (the 273 commits), `t1-follow-*.txt` (follow logs), `gh/issue-*.json`, `gh/pull-*.json`.
