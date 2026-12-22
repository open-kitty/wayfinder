---
okf_version: "0.2"
title: "Operation Ancestral Debt: chronology"
description: "One timeline of Core's governance packages, the rules behind their gates, the decisions that moved the responsibility and the removal, February to December 2026."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, ancestral-debt, core, chronology, governance, history]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/census
  - research/operation-ancestral-debt-2026-12/chains
  - research/operation-native-kitty-2026-12
  - adr/0007-core-executes-work-and-consumes-established-governance
audience:
  - profile: architect
    guidance_text: When each need, choice, rule and decision entered, in one sequence, so that what was decided can be told from what was merely still running.
  - profile: kitty-maintainer
    guidance_text: The dated history of the packages removed on 21 December 2026, each row with the commit or record it rests on.
---

# Operation Ancestral Debt: chronology

*Research evidence. Read from Core's history at `fc3e52318e`, measured up to
the base before the removal, `eacde182`. Dates are committer dates; work on a
branch may be weeks older than the date it reached main.*

Earlier research dated parts of this: package sizes by release
([Native Kitty](../operation-native-kitty-2026-12/README.md)), the rules that
generate gates ([Crime Scene](../crime-scene/README.md)), and a chain of
decisions about moving the charter from August
([architectural coherence](../architectural-coherence/README.md)). This page
joins them with the packages' own history and with the dates of the other
repositories. It adds the months before August, and what happened to the code
after each decision.

## Five periods

1. **A file and a prompt (August 2025 to February 2026).** Governance was a
   Markdown "constitution" for an agent to fill in, with no Python package.
   A Mission record of January says it "should never be a requirement".
   Mission Types appeared in October 2025 as directories of templates.
2. **A compiler in the command line (22 February to March 2026).** In one
   day the constitution became compiled state with an interview, a resolver
   and a freshness check, and a doctrine framework arrived as authored
   content inside a Python package. The decision record of the next day
   states a preference for the "local-first and repository-native".
3. **Layer on layer (April to August 2026).** A body of work built off main
   landed at once; organisations, packs, activation, a reference graph and a
   synthesizer were each answered in the same package. The first ratchets
   and the gate rule date from here. Open Packs was created in July and
   named the source of truth for authored content in August.
4. **Decided to leave, still growing (September to early November 2026).**
   The package was renamed and re-split twice more. A service was proposed
   on 3 October, a repository of its own decided on 12 October, and
   replacement instead of extraction ruled on 18 and 19 October. For two
   more weeks Core's implementation kept growing: a recorded decision had
   made it the reference that the replacement would be tested against.
5. **Stopped, then removed (4 November to 21 December 2026).** A ruling of
   3 November put the service first. Net growth of the package from then to
   the base is 185 lines. The allocation was accepted as architecture in
   Wayfinder on 16 December, a correction putting deletion first was relayed
   on 18 December, and the removal landed on 21 December.

## Timeline

Each row is **[Observed]** in the repository named, or a **[Record]** quoted
from it. "Decision" marks a recorded decision, with the role its record
names: for Core and Charter records "operator", "repository owner",
"maintainer" or a team. Core's records name more than one holder of the
operator role over the period, so lower-case "operator" here is that
recorded role and not the Operator of Wayfinder's
[glossary](../../context/glossary.md#responsibility-and-authority). Rulings
of 19 to 22 December are given as Core's Mission record and issue 8399 give
them; they are not Wayfinder source records. Sizes are lines of Python in
the lineage packages (constitution, doctrine, charter) unless stated. Where
each record lives is in [records cited](#records-cited).

| Date | Record | What happened |
|---|---|---|
| 2025-08-22 | Core `22c8928889` | The first check-in carries `memory/constitution.md`, 50 lines, for an agent to fill in; a prompt for it follows in September. No governance code |
| 2025-10-29 | Core `bc9ceed9fb`, `3428436757` | Mission Types: "Adding a new mission requires only creating a new directory, no core code changes". The software-development type is extracted from the existing templates; research is a proof of concept that reuses the same commands |
| 2026-01-12 | Core Mission 011 | "Constitution should never be a requirement. Solo developers and small teams often don't need formal constitutions." |
| 2026-01-12, 01-25 | Core Mission 012 (from `c2c6cb1e49`), `e74320cc83` | Documentation and research deviate from the software type; each is accommodated by a branch on the type's identifier |
| 2026-02-16 | Core `c7202f4d66` and 63 more commits that day | The glossary package: a five-layer blocking pipeline, 5,029 lines by 27 February with 13,920 lines of tests. Its blocking path has no production caller, then or later |
| 2026-02-22 | Core `4e6077bb75`, `e4adfd7c8f`, `7bf4fae1e1`, `117e7de678` | Constitution becomes compiled state (extractor, parser, sync, hashing). A doctrine framework is added (174 files, 18,246 lines) with a **second copy** of the Mission Type trees, and cut back the same day to "doctrine-lite". Interview and compiler follow |
| 2026-02-23 | Core ADR `2026-02-23-1` | Decision (two teams, as first committed), written the day after the code: doctrine as "typed, schema-validated repository artifacts", with the driver "Keep governance artifacts local-first and repository-native". Moving "doctrine selection/generation to an external service" is listed and not chosen |
| 2026-02-24 | Core `v2.0.0` | Lineage packages about 2,700 lines |
| 2026-02-23 to 04-04 | Core pull request 348, Mission 057 | A "doctrine stack" is built on a long-lived branch and lands at once: 712 files and 69,822 lines in the pull request, of which one commit (`623057f978`) is 521 files and 41,384 lines. It reintroduces scope the February Mission had excluded and creates a second charter package beside the first |
| 2026-04-05 | Core `e4a1c75bac` | Constitution renamed charter: 327 files, with a migration for three legacy layouts |
| 2026-04-07 | Core issue 461 | "the Charter / Doctrine / Glossary rebuild", opened three days after the stack landed |
| 2026-04-14 | Core `db451b8fe2` | A first excision: the ten-day-old curation pipeline and three inline reference fields are removed outright, "no fallback, no backwards compatibility" |
| 2026-04-18 | Core `cb9c4f8d02` | Charter synthesizer, 16,281 lines in 82 files |
| 2026-04-27, 05-19 | Core issue 832; `fa80fa0f96` | Organisation layer, packs and pack validation, so that organisations need not "fork the CLI"; authored content gets a separate home, an organisation's own pack repository. The first shrink-only ratchets and the first governance gates arrive in the same commit |
| 2026-05-31 | Core `f07bed9b1d` | Activation layer: the earlier Mission's state "is written but never read" |
| 2026-06-16 | Core `v3.2.0` | Lineage about 37,600 lines; 222 dedicated test files |
| 2026-07-01 | Core `4d2cbddf17`, `03d19bb988` | `DIRECTIVE_043`, "Close Defect Classes by Construction", required: answering a recurrent defect with a process rule and no structural gate is "non-compliant". Standing Order 5 asks for a "concrete floor" |
| 2026-07-12 | Open Packs `4d88f4d` | Open Packs repository created; five commits in July, none in August or September |
| 2026-07-14, 07-15 | Core ADR `2026-07-14-2`, `2026-07-15-1` | Core records "two parallel trees and three competing governance surfaces" and that the bundled Mission Types "should eventually be deleted". Mission Types become activatable governance artefacts |
| 2026-07-21 | Core ADR `2026-07-21-2` | Decision (operator): retire the runtime glossary, "provably dead", as the last of four Missions |
| 2026-07-26 | Core ADR `2026-07-26-1` | Decision (operator): the reference graph has "two authorities for one concept"; the inline reference blocks its generator reads are residue "to be migrated and retired". The remedy never starts in Core; Charter and Open Packs carry it out in November |
| 2026-08-02 | Core ADR `2026-08-02-1` | The charter package is "extractable in principle"; a cut-over is deferred |
| 2026-08-16 | Core ADR `2026-08-16-2` | Decision (maintainer): Open Packs is the source of truth for built-in doctrine. Not true on disk until 19 October |
| 2026-08-22 | Core ADR `2026-08-22-2` | Decision (operator): retire the word "doctrine" everywhere, behind aliases, each with a removal wave. The record left the tree in a merge on 5 September |
| 2026-08-29, 08-30 | Core `2b5335cf81`, `4e8fc05969` | "retire the doctrine package": 261 files relocated into `charter/offering`, then split into offering and activation. Six compatibility layers and a new gate; the package's Python is 76 lines smaller |
| 2026-09-13 | Core `v4.0.0rc1` | Lineage about 63,400 lines; 439 dedicated test files; 29 of 215 Python files in the gate directory named for it |
| 2026-09-14 | Core ADR `2026-09-14-1` | Decision (operator and maintainer concurrence): a count floor pinned to the live count is adjudicated and deleted. "The gate punished the behavior it exists to encourage" |
| 2026-09-26 | Core `f290c7c3af` | The reachability guard is added with `assert len(packages) > 200` |
| 2026-09-30 | Core ADR `2026-09-30-1` | Decision (owner): allow-list ratchets are "priced debt"; a new gate only "when it can start empty" |
| 2026-10-02 to 10-15 | Core `v4.0.0rc5`, `rc6`, `rc7` | Three release candidates, each shipping this code |
| 2026-10-03 | Core ADR `2026-10-03-1` (proposed; accepted 19 October) | A service: "Python is a temporary conformance oracle and write implementation, not the permanent production reader." |
| 2026-10-06, 10-09 | Core ADR `2026-10-06-2`; `6d3d4dd336`, `b89f353c89` | Decision (repository owner): "The old names are removed, not deprecated". "doctrine pack" becomes "Charter Pack": a third whole-tree rename, the aliases removed, one upgrade migration |
| 2026-10-12, 10-13 | Core ADR `2026-10-12-2`; Charter `7bd2e4bb7` | Decision (operator): the charter leaves for its own repository. The Charter repository is created the next day. Lineage about 67,600 lines |
| 2026-10-14 | Core `bad92c8f61` | A seam, two gates and a 236-row list for the external-package plan, which is superseded five days later |
| 2026-10-18, 10-19 | Charter ADR-0008 and Charter ADR-0010; amendments to three Core ADRs | Decision (operator ruling): rewrite and replace. "the Python charter stays in core until it is retired, and nothing Python moves" |
| 2026-10-19 | Core `3f6ef61fc3` | Core stops carrying the built-in packs and pins Open Packs instead: 53,179 lines of authored content leave Core |
| 2026-10-21 | Core `35436fc779` | Core adds a new 1,347-line activation ledger, "Core side of spec-kitty-charter ADR-0013" |
| 2026-11-03 | Charter ADR-0055 | Decision (operator): the design, not Core's Python, is the reference for acceptance; service first |
| 2026-11-09 | Core `v4.0.0rc8` | Lineage about 77,700 lines |
| 2026-12-01 | Wayfinder [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) | Decision (the Architect): Core adapts to the intended Charter and Events contracts |
| 2026-12-08 | Wayfinder [source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md) | "Purpose before proxy" |
| 2026-12-12 | Core `6a49ef62ce`, `b5ad5b5cd8` | An upgrade floor is enforced, and 102 migrations below it are removed in one change |
| 2026-12-16 | Wayfinder [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md); Core `v4.0.0rc9` | Decision (the Architect): Core executes work and consumes established governance |
| 2026-12-18 | Wayfinder [governance transfer proposal](../governance-responsibility-transfer-2026-12/proposal.md), section 9 | A correction relayed from the Architect and the Architect's delegate, confirmed by the Architect on 19 December: deletion first; no compensatory infrastructure for the incumbent. Not a decision record |
| 2026-12-19 | Saving Grace Mission record, round 7 | Ruling (the Operator, as that record gives it): the glossary pipeline leaves Core |
| 2026-12-20 | Core `eacde182` | Base before removal: `src/charter` 77,154 lines of Python in 248 files; 632 dedicated test files; 47 of 354 Python files in the gate directory named for it |
| 2026-12-21 | Core `eacde182..e7ad884e` | The removal |
| 2026-12-21, 12-22 | Core issues 8394, 8399; pull requests 8425, 8429, 8430, 8439 | Ruling of 21 December (the Operator, as issue 8399 gives it): Purpose before proxy overrides the "concrete floor"; the gate tactics are to be revisited with the charter amendment. Operation Shattered Glass begins replacing count floors |

Nine of these rows are records on where the governance code should live:
2 and 16 August, 22 August, 3, 6, 12 and 18 to 19 October, 3 November and
18 December. At least four changed the destination.

## Size over time

Lines of all files in each tree at the last first-parent commit on main
before 00:00 UTC of each date, rounded to thousands
([data](./evidence/line-series.txt)). Trees are different populations and are
not to be added.

| Tree | 1 Mar | 1 May | 1 Jul | 1 Sep | 13 Oct | 1 Dec | 20 Dec |
|---|---:|---:|---:|---:|---:|---:|---:|
| `src` (all) | 115k | 219k | 344k | 446k | 503k | 555k | 539k |
| `src/doctrine` | 16k | 42k | 58k | 0 | 0 | 0 | 0 |
| `src/charter` | 0 | 12k | 23k | 73k | 87k | 97k | 97k |
| `src/glossary` and its predecessor | 5k | 6k | 6k | 6k | 6k | 6k | 6k |
| Lineage and glossary packages as a share of `src` | 20% | 27% | 27% | 19% | 18% | 19% | 19% |
| `tests` (all) | 110k | 341k | 642k | 985k | 1,336k | 1,518k | 1,467k |
| `tests/architectural` | 0 | 2k | 28k | 89k | 129k | 143k | 125k |
| Tests of doctrine and charter | 1k | 29k | 52k | 109k | 136k | 162k | 158k |

What the table shows that a single diff cannot:

- **The share was flat.** The governance packages were 20% of `src` one week
  after they were introduced and 19% at the base. The rise to 27% is the
  April landing; the fall in August is authored content leaving `src` for
  the bundled packs. After May the packages grew at the rate of `src` as a
  whole, which grew 4.7 times from 1 March and about eightfold from the end
  of January. Most of that growth is not the subject of this research.
- **`src/doctrine` did not shrink to nothing in August.** It moved into
  `src/charter`, which rose from 28k to 73k in the same month.
- **Tests grew faster than source across the tree.** Lines under `tests`
  for each line under `src`: 0.8 at the end of January, 1.9 on 1 July, 2.7
  at the base.

## What the code did after each decision

Change to `src/charter` between a decision and the base **[Observed]**
(`git log --numstat`, no merges). Commits are those touching any file in the
package; lines are Python:

| Since | Commits | Added | Removed |
|---|---:|---:|---:|
| 13 October, the Charter repository exists | 273 | 14,931 | 5,368 |
| 19 October, replacement ruled | 249 | 14,354 | 5,278 |
| 4 November, service first | 89 | 1,817 | 1,632 |
| 6 December | 28 | 593 | 1,164 |

- Between the ruling of 19 October and that of 3 November the package gained
  about 12,500 lines and lost about 3,600. Of the 273 commits after
  13 October, 145 are fixes and 43 are features by their subject prefix; a
  handful of the messages refer to the service (three, on one reading).
- After the ruling of 3 November the package stopped growing. It was not a
  general slowdown: commits on main as a whole peaked in November (4,438)
  while commits to this package fell. The eighth release candidate was cut
  six days after the ruling.
- The growth was not concealed. The rulings kept the incumbent in service in
  so many words: "until it is retired", "temporary", "initially". They gave
  no date and no rule for what work on the incumbent was still wanted; the
  replacement was not yet usable, and release candidates were shipping this
  code.

## The authored material left first

By the time of the removal most authored guidance was no longer Core's to
delete **[Observed]**:

- 5 August 2026: built-in Mission Type data moved from `src/doctrine` to
  `packs/built-in` inside Core (`8462468daa`).
- 14 October: Open Packs was seeded from Core. 19 October: Core stopped
  tracking the packs and fetched them at a pinned commit (`3f6ef61fc3`,
  648 files, 53,179 lines out of Core).
- 21 December: the pin and the fetch were removed with the package.

So the [census](./census.md) finds only 13,111 lines of authored and data
material inside `src` in the removal itself.

## What survived

Established by the removal's own records and by earlier research, with one
bounded check added here.

- **Guarantees.** 229 of the 278 gate files (`test_*.py` in the gate
  directory) survive, among them the destructive-operation guard, the
  path-listing seam, untrusted-path containment and the status and layer
  boundaries. Fixes that followed the first full run of the gates included
  real violations in the removal's own new code
  ([chains](./chains.md#3-the-assurance-footprint)).
- **Authored content.** The built-in packs are in Open Packs. Seventeen
  Mission Type templates deleted from `src` are paired by rename detection
  with their Open Packs counterparts, eleven at 95% similarity or more.
- **A check on what may not have been carried.** Of the 122 non-Python
  files deleted outright under `src`, seven have identical content somewhere
  in Open Packs' history, 33 share a file name with a file at Open Packs'
  head, and 82 match neither
  ([list](./evidence/authored-files-not-found-in-open-packs.txt)). The 82
  are 44 templates under `src/charter/offering/templates`, 12 schemas, 11
  skill files and 15 others (diagrams, defaults, a small corpus). Identical
  bytes and names are proxies: a rewritten successor under another name is
  invisible to both. The pull request retired "53 scaffold templates no Core
  code reads" and points to Open Packs issue 453 for their possible
  recovery, which was not commissioned. This check is consistent with that
  record and adds nothing about the templates' worth.
- **Knowledge in deleted files.** The 49 deleted gates state in prose the
  defect and the rule each answered, and 34 name the issue. The prose is now
  reachable only as `git show eacde182:<path>`.
- **Not carried, on the record.** The interview and synthesizer (9,901
  lines together); a check of work against the vocabulary in force. Two
  behavioural gates are recorded only by naming their deleted subject;
  whether Charter holds their guarantees was not checked ([chains](./chains.md#3-the-assurance-footprint)).

## Records cited

Issue and pull request numbers are `open-kitty/spec-kitty` unless stated.
Core records are at `eacde182` unless a commit is given. Charter records are
in `open-kitty/spec-kitty-charter` at `203b78a47`.

| Record | Path |
|---|---|
| Core ADR `2026-02-23-1` | `docs/adr/2.x/2026-02-23-1-doctrine-artifact-governance-model.md`; the deciders line is in the first version, `933849cdd5` |
| Core ADR `2026-07-14-2` | `docs/adr/3.x/2026-07-14-2-doctrine-to-core-mission-type-resolution-unification.md` |
| Core ADR `2026-07-15-1` | `docs/adr/3.x/2026-07-15-1-doctrine-offers-charter-activates-runtime-consumes.md` |
| Core ADR `2026-07-21-2` | `docs/adr/3.x/2026-07-21-2-glossary-first-order-doctrine-artefact.md` |
| Core ADR `2026-07-26-1` | `docs/adr/3.x/2026-07-26-1-drg-edges-are-the-canonical-relationship-authority.md` |
| Core ADR `2026-08-02-1` | `docs/adr/3.x/2026-08-02-1-charter-wheel-assessment.md` |
| Core ADR `2026-08-16-2` | `docs/adr/3.x/2026-08-16-2-open-packs-is-source-of-truth-for-built-in-doctrine.md` |
| Core ADR `2026-08-22-2` | `docs/adr/3.x/2026-08-22-2-retire-doctrine-term-charter-is-the-canonical-vocabulary.md` at `46ad687de0`; absent from the base |
| Core ADR `2026-09-14-1` | `docs/adr/3.x/2026-09-14-1-census-floor-ratchet-adjudication.md` |
| Core ADR `2026-09-30-1` | `docs/adr/4.x/2026-09-30-1-allowlist-ratchets-are-priced-debt.md` |
| Core ADR `2026-10-03-1` | `docs/adr/4.x/2026-10-03-1-charter-read-write-service-strangler.md` |
| Core ADR `2026-10-06-2` | `docs/adr/4.x/2026-10-06-2-charter-offering-active-charter-and-activation-presets.md` |
| Core ADR `2026-10-12-2` | `docs/adr/4.x/2026-10-12-2-charter-extraction-to-its-own-repository.md` |
| Core ADR `2026-10-16-1` | `docs/adr/4.x/2026-10-16-1-extract-charter-offering-first-activation-rework-post-ga.md` |
| Core's charter, Standing Order 5 | `.kittify/charter/charter.md`; first stated at `03d19bb988` |
| `DIRECTIVE_043` and its tactic | First committed in Core at `4d2cbddf17`; now `packs/foundation/directives/043-close-defect-class-by-construction.directive.yaml` and `packs/foundation/tactics/architectural-gate-non-vacuity.tactic.yaml` in `open-kitty/open-packs` at `c29d6da` |
| Core Mission 001 | `kitty-specs/001-mission-system-architecture/spec.md` at `bc9ceed9fb` |
| Core Missions 011, 041, 043, 044 | `kitty-specs/011-constitution-packaging-safety-and-redesign/`, `041-mission-glossary-semantic-integrity/`, `043-doctrine-lite-constitution-generator/`, `044-constitution-interview-compiler-context-bootstrap/`, each `spec.md` at `v2.0.0` |
| Core Mission 057 | The doctrine stack; specification at `8af53689a0`, landed as `623057f978` |
| Mission `ci-coverage-honesty` | `kitty-specs/ci-coverage-honesty-01M3CZVN/spec.md` |
| Mission `mission-type-canonical-source` | `kitty-specs/mission-type-canonical-source-01M302V9/spec.md` |
| Mission `charter-code-topology` | `kitty-specs/charter-code-topology-01M152G1/spec.md` |
| Saving Grace Mission record | `kitty-specs/core-consumes-only-01MA3P9W/` at `e7ad884e` |
| Charter ADR-0008, ADR-0010, ADR-0013, ADR-0055, ADR-0064 | `docs/adr/0008-rewrite-and-replace-against-bdd-and-openapi-contracts.md`, `0010-cutover-scope-and-seam-boundary.md`, `0013-persistent-deactivation.md`, `0055-cutover-sequencing-the-java-service-first.md`, `0064-graph-documents-are-the-only-source-of-relationships.md` |

Charter's ADR numbers are its own; Wayfinder has decision records with the
same numbers that are unrelated.

## Limits

- Commit identity says who committed, not who designed, commissioned or
  approved. Where a decision's role is given, it is the role the record
  itself names, and those roles resolve to very few people.
- Messages and specifications are evidence of what was stated.
- Why the doctrine framework was "deferred" on the 2.x line in February, and
  who commissioned bringing it in, could not be established: no Mission
  record exists for those two commits.
