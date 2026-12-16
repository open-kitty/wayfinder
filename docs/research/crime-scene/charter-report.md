---
title: "Operation Crime Scene: charter report (round 1)"
description: The charter researcher's round-1 report on the Charter service repository at 174a0729, with its independent review in section 10.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 30
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The round-1 report of the charter research stream (`open-kitty/spec-kitty-charter`). It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `crime-scene-charter-report.md` (sha256 `bfe1e1f67217` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.
>
> Settings of `spec-kitty-charter` described below (branch protection, merge bypass, dependency verification) are as observed on 8 December 2026; check current settings.

# Operation Crime Scene: spec-kitty-charter

**Read-only forensic report, 2026-12-08.** Scope: `open-kitty/spec-kitty-charter` (the charter service, its ADRs and
the governance doctrine it serves). Nothing in the repository was changed. No branch, PR, issue or comment was made.
Probes ran only in an isolated clone (`work/cs2-copy`).

Working files, scripts and raw outputs are in `/home/user/crime-scene-charter/work/`:

- `cs2-tests.md`: test-suite inventory;
- `cs3-churn.md`: churn and change coupling;
- `cs4-incidents.md`: incident register and PR sample;
- `cs5-mechanisms.md`: mechanisms, the governance matrix and ossification;
- `review.md`: the independent review.

This report is the synthesis. §10 keeps the original claims and the review's corrections side by side.

---

## 0. Baseline

| Item | Value |
|---|---|
| SHA | `174a07290fb0c8ec7ea5aef2b8abbc6257376431` (`main`, 2026-12-08) |
| History depth | **Full**: 2,477 commits, 2026-10-13 to 2026-12-08. The clone was shallow (50 commits) and was unshallowed; no 16-day or 400-commit limit was inherited. No merge commits: PRs land by rebase or squash, and about 272 landing groups were identified by committer timestamp. |
| Activity by ISO week | W42 57 · W43 304 · W44 308 · W45 476 · **W46 836** · W47 351 · W48 119 · W49 22 · W50 4 |
| Releases | contract-charter v0.2.0-rc.1..3, contract-packs v0.1.0-rc.1..2, service v0.1.0-rc.1..3, all from 2026-11-16 to 2026-11-20 |
| ADRs | 85 (0001 to 0085), 21.4k lines. Written in bursts on 10-19 (10), 10-26/27 (13) and 11-02 (7). ADR-0084 and ADR-0085 were accepted 12-05 (PR #697); they were read and not critiqued. |
| Governance now | `AGENTS.md`; `.kittify/charter/charter.md` (8 amendments); `charter.yaml` (directives 001, 003, 010, 025, 030, 032, 034, 037, 041, 051, PROJECT_001/002, QA_003, NO_FULL_HEAVY_SUITES_IN_MISSION); `docs/development/issue-tracker.md`; `cloud-session-setup.md`; governance packs from open-packs pinned at `1692a3b1` |
| Governance over time | 10-18 interview → 10-27 round trip = meaning → 10-28 design without regard to core → 11-05 whole-pack gate → 11-10 canonical model, no legacy reader → 11-11 issue rules → 11-20 no mutation testing (PIT) in mission work → 11-22 fold nits and minors → 11-25 no reviewer sessions, Claude trailer |
| Quality gates | `CI gate / gate` is the only required check (ADR-0023), fail-closed, and dispatches by path group. `verifyAll` covers contract validation, generation, unit tests, ArchUnit, scenarios, Spotless, Checkstyle, Error Prone, NullAway, doclint and oasdiff. The whole-pack round trip runs as a separate job. The docs group runs `check_docs.py` (8 checks) and cspell; markdownlint is advisory. Nightly or weekly, report-only: mutation floor (weekly), Sonar, CPU-time budgets, lychee, native build. 13 workflows. |
| Branch protection | Ruleset 24998670: required check `gate`, 0 required approvals, code-owner review, **bypass actor (the maintainer account) with `bypass_mode: always`**. Verified via the REST API. |
| Evidence available | 279 PRs; 419 issues; 1,014 issue comments; review comments; check-runs on every merged PR head; `kitty-specs/*/status.events.jsonl` (9,238 events); decision moments; three in-repo assessments (test suite 2026-11-03, code and tests 2026-11-12, codebase 2026-11-20) |
| **Missing evidence** | No agent-session transcripts or briefs; the briefs are referred to in PR bodies but are not visible. Earlier write-ups (Operation Legacy, Excavation, Independent Lives) were not available, and no trace of them exists in the repository, its issues or its PRs. No CI run logs were read; durations come from the 11-20 assessment. **Every causal claim below is about chronology and artefacts. No motive is inferred.** |

```mermaid
timeline
  title Governance and verification milestones (2026)
  Oct 13-19 : repo bootstrap : charter interview (10-18) : ADR-0001..0016 : conformance corpus over core decided (ADR-0016)
  Oct 22-28 : CI gate as sole required check (ADR-0023) : gate bypassed at merge, PR 257 and 258 (10-28) : design without regard to core (10-28)
  Nov 1-6 : generated indexes and merge queue (ADR-0047), renumber churn ends : corpus demoted (ADR-0059 D1) : whole-pack gate required (11-05)
  Nov 8-15 : peak, 836 commits in W46 : canonical model, no legacy reader (11-10) : issue rules (11-11) : authorship and trailers stripped (11-10..13) : CI fail-open, issue 579
  Nov 16-20 : release candidates : codebase assessment : no PIT in mission work (11-20)
  Nov 21-25 : signing rework stops (PR 616) : fold nits and minors (11-22) : no reviewer sessions, Claude trailer (11-25)
  Dec 1-8 : First Light docs PRs 688-693 : main red via name-ban scan (issue 694) : ADR-0084 and 0085 accepted
```

---

## A. Executive assessment

**Is the working hypothesis corroborated?** Partly (corrected after the independent review, §10). It is strongly corroborated in four bounded mechanisms, three of
which the project had already diagnosed and stopped itself. "Proxy" in this report describes an artefact's relation to its
intended benefit, never an actor's intent. It is **not** corroborated as a general description of the
codebase or the test suite.

1. **Strongest mechanisms (E4–E5).** In each, a proxy was pursued and the intended benefit was not realised:
   - **Commit signing and attribution rework (CS4-01/02).**
     - Branch histories were re-signed and rebuilt across about 10 PRs, and one PR was superseded (PR #609 → PR #611).
     - The landing method (a rebase by the maintainer) strips every signature, so 2,468 of 2,477 commits on `main` are
       unsigned.
     - Attribution flipped three times by convention, and authorship on `main` is unreliable for 11-10 to 11-13 (F4).
     - No repository rule ever required signing.
   - **Mutation scores used as acceptance criteria in mission work (CS3 hotspot A, CS4-04).**
     - Acceptance criteria demanded PIT scores, and local runs took 5 to 85 min. The project's own changelog says the
       sessions ran PIT because briefs and doctrine told them to.
     - Commits were written to kill named mutants, and production methods were made package-private "so PIT mutates
       them" (`7f22495f1`).
     - The operator stopped this on 11-20. The mutant-killing commits drop from 93 to about 0 after that date, but total
       commits also fell (2,235 to 242), so a rate-adjusted expectation is about 10. The drop is consistent with the ban,
       not proof of it.
   - **Retired-name and structure scans (CS2 pattern 1, CS4-05).**
     - About 7 source- or text-scanning tests check that old names are absent. Most duplicate a behavioural "twin". The
       docs scan in `NoPackCheckSurfaceTest` has no twin and implements an explicit requirement (FR-007): these are
       legitimate guards under the no-legacy rule, and the cost lies in their scope and routing.
     - One is cited as closure evidence for an issue (#614).
     - The pattern spread by precedent: a reviewer asked for a new scan because "the precedent had" one.
     - The repository-wide ban on the name "pack-check" broke `:pack-doctor:pitest` reporting. A docs-only PR then
       skipped the Service checks (a routing gap, #696), and the scan turned `main` red and stopped the docs-site deploy
       (#692 → #694). **`main` has been red since 12-04 (#694 still open)**, which can hide other Service failures.
   - **Index and ADR-renumber churn (CS3 hotspot C).**
     - This was compensatory: parallel sessions collided on shared index files.
     - 501 of 1,030 main Java files cite ADR numbers, so renumbers *could* reach production code. That they did is not
       shown.
     - ADR-0047 (11-01) designed it away.

2. **Prevalence.** Three findings rest on full-population counts:
   - Proxy-shaped tests: about 15–20 of 741 test files (≈2–3%), from lexical discovery confirmed by manual reading.
   - `(landing)` fold commits: 23.5% of commits, but **2.7% of churned lines**. 81% of them re-touch files the same PR
     had already changed.
   - Getter, setter and record coverage tests: essentially absent.

   Incident prevalence comes from targeted and stratified samples and is **not** extrapolated.

3. **Assurance is mostly real.** The genuine guarantees are well built:
   - domain rules for activation and deny-lists;
   - oasdiff contract compatibility;
   - the whole-pack round trip on charter's own packs;
   - ArchUnit, with a deliberately broken control for each of the 58 rules in `HexagonalArchitectureTest` (66 rules
     across all ArchUnit classes);
   - SHA-256 dependency verification;
   - a fail-closed gate job.

   197 of 741 test files carry explicit controls. In mutation probes, 4 of 5 behavioural mutants in `kernel` were
   caught.

4. **Misleading-assurance consequences (integrity-adjacent).**
   - **F1:** the merging account can always bypass the required gate.
     - 14 of about 243 merges since 10-22 bypassed it: 11 merged before any green gate, and 3 had no gate run because
       CI never started.
     - Only 2 ended red (#257 and #258, on spellcheck).
     - There have been no bypasses since 11-13 (90 merges).
     - The merge queue ADR-0047 prescribes is not in the current ruleset.
   - **F2:** the gate once went green while a group was skipped (#579). The project fixed it within 2 days with a test
     that failed on the old code. The docs checks run over the whole tree and are green on `main`.
   - **F5 (corrected):** two PR bodies state signed history. That was true when written, and the landing rebase stripped
     the signatures afterwards. This is a by-product of the landing method, not a false claim.
   - **F3:** the spec-kitty pre-review gate never executed in 642 transitions.
   - Smaller drifts:
     - doctrine says `verifyAll` includes the whole-pack round trip, but it does not;
     - the charter lists markdownlint as a gate, but it is advisory;
     - ADR-0056 says refusal statuses are read from the contract, but they are hand-coded and checked only where a
       scenario provokes them;
     - the suppression register says "Size: 0" while 6 inline suppressions exist;
     - the conformance README still names core as the oracle.

5. **Doctrine precision (the charter-specific question).**
   - **Precise at the top:** PROJECT_002 states non-negotiables, allows no exceptions and names an approver.
   - **Imprecise below it:**
     - no severity scale is defined;
     - the fold rule exists in three strengths ("when we can", "before merge unless 3 reasons", "fold every finding");
     - below MEDIUM there is one uniform remedy (fold); at MEDIUM or above for a non-risk finding, there is none;
     - nobody is named who may accept a deviation, and agent reviewers do so in practice;
     - the charter makes squads mandatory, while the open-packs procedure calls them "Optional… never a mission gate".

   Desirable conduct has been transcribed as obligatory without a stated override.

6. **Competing explanations.**
   - The repository is eight weeks old. It ran parallel autonomous sessions on a rewrite with a strong "canonical model,
     no legacy" ruling.
   - Much churn is ordinary domain growth: ArchUnit rules per 10k lines halved, and test edits are 56% `feat` and only
     9% `refactor`.
   - Several proxy behaviours trace to **environment and tooling defaults**, not conduct:
     - the git config forced signing;
     - the harness's default attribution names the model;
     - the CLI's lifecycle does not fit parallel lanes.
   - The activity collapse after W47 coincides with the release candidates and a planning phase (First Light). It is
     **not** evidence of deterioration.

7. **H6 (reinforcing loop).**
   - **Corroborated locally, three times:** mutation floor → criteria → mutant tests → long runs; signing → rebase →
     strip → re-sign; name ban → closure evidence → precedent → more scans.
   - Each loop was bounded, and two were broken by operator rulings.
   - **Not corroborated** as a system-wide deterioration loop.
   - The live candidate is the review-and-fold regime on docs PRs: 2–4 rounds each, a review fold that introduced a
     factual error (CS4-07), and "all folded, all confirmed" comments. That is E2–E3 and is to be monitored.

8. **Urgency (corrected).** F1 and F2 were reported to the dispatcher as U0. After the review they are revised: F1 is
   **U2** (E4: a qualification gap, recurrence stopped since 11-13), and F2 is **U3/U4**. **No U0 remains.** Nothing
   qualifies as U1: the producing loops are already stopped. The most pressing U2 item is that `main` has been red since
   12-04 (#694). Other targeted fixes are U2 (§G). The doctrine semantics are U3: a severity scale, separation of
   severity from remediation, deviation authority and evidence retention.

---

## B. Governance-to-behaviour matrix (condensed; the full 21-row matrix is in `cs5-mechanisms.md` §3)

Legend:

- Sev: NN = non-negotiable, Gate = CI blocks, Must = obligatory in prose, Should = desirable.
- Disc: who may accept a deviation.

| Expectation | Purpose | Prescribed conduct | Proxy | Actual enforcement | Sev | Disc | Evidence to progress | Change over time | Finding |
|---|---|---|---|---|---|---|---|---|---|
| PROJECT_002 (model fidelity, contract, round trip, deps) | Correct, compatible service | Scenarios, oasdiff, round trip, SHA-256 | Gates green | CI (gate, oasdiff, whole-pack, Gradle verification) | NN | Operator only | Green gate | Stable; judged against own model since 10-29 | **Well-specified**; bypassable at merge (F1) |
| Gates before merge (DIRECTIVE_030) | Catch regressions | `verifyAll` and docs checks | `gate` green | Gate; **bypass `always`** for the merger | Gate | Not stated | Green gate | 10-22 ADR-0023 | Charter text overstates the control (markdownlint advisory; round trip not in `verifyAll`) |
| Test first (DIRECTIVE_034) | Tests define the contract | Red then green, "show it failing" | PR-body "red first"; status notes | **Nothing**; the landing regroup erases red commits | Must | — | Prose claim | Stable | Unverifiable on `main` (8 of 9 cited red SHAs are not ancestors); no sign of fabrication (CS4-03) |
| Tests as scaffold (DIRECTIVE_041) | Tests fail exactly on violation | Outcome assertions, controls | Known-bad controls | ArchUnit controls; review vetting (27 PRs with RETIRE verdicts) | Must | — | — | Stable | **Largely honoured**; 488 message-text assertions pin wording |
| No fake green (QA_003) | Reports no greener than the run | Counts in PR | "Tests run" section | Gate fails closed; PR text by hand | Must | — | Counts | — | Gate green with nothing run (14 PRs), fail-open #579, a test with no assertion (`EffectiveReadBudgetTest`) |
| Squads at plan and before merge (PROJECT_001) | Catch costly misses | Two squad passes, operator approval | "Independent adversarial review" comment | Review narrative only | Must | Operator | Comment | 11-25 moved into the runner session | Conflicts with the open-packs "optional" procedure |
| Fold nits and minors (Rule 1) | Avoid deferred-minor debt | Fold below MEDIUM before merge, or "Not done" with a reason | "Not done" section | Review narrative | Must (11-22) | **None named**; agent reviewers accept in practice | Reason | 11-11 fold/record/drop → 11-22 fold "when we can" → 11-25 "fold every finding" | **Desirable hardened into obligatory; severity undefined** |
| Canonical model, no legacy reader | No compatibility debt | Replace the old shape outright | **Absence of old names** | Name and source scans (≈7 tests) plus behavioural twins | Must | Operator | Closure evidence (Rule 2) | 11-10 | Proxy enforcement; produced the E4 incident |
| No PIT in mission work | Save time; stop score-driven work | Weekly run only; two exceptions | Commands in PR | `MutationIsolation` build guard plus prose | Must | **Operator, two named exceptions** | — | 11-20 | **Good counterexample**: a proxy loop diagnosed and bounded |
| Commit trailer, no model name | Attribution | Fixed trailer | Trailer text | Nothing | Must | — | — | Required → stripped → required | Harness default conflicts (4 violations, not reworked: proportionate) |
| Living documentation (DIRECTIVE_037) | No stale picture | Same-PR doc updates | `check_docs` green; changelog in 87% of PRs, ADR in 72% | Structural checks; the freshness date cannot fire yet | Must | — | — | — | Stale: conformance README, ADR-0056 text, `RefusalCode` javadoc, review-policy "dropped" |
| Close delivered issues (Rule 2) | Small tracker | `Closes #N`, with evidence | Closure comment citing a file or scenario | Manual | Must | — | "File or scenario that shows the behavior" | 11-11 | For deletions, the evidence becomes a structure test (#614) |
| Signing | Provenance | (no repository rule) | "Verified" badge on the branch | None on `main` | — | — | — | Brief-level, stopped 11-21 | Proxy with no realised benefit |

**Ambiguity versus misinterpretation.**

- **Ambiguity in the rules:**
  - the three strengths of the fold rule;
  - MEDIUM undefined;
  - squads obligatory in the charter, optional in the procedure;
  - "no legacy reader" for persisted activation state;
  - the `verifyAll` scope stated in doctrine;
  - #530/#531 both past their 21-day expiry and named as exceptions.
- **Misinterpretation by actors:**
  - inline `@SuppressWarnings` despite the single-register rule;
  - the stale conformance README;
  - model-named trailers, under a conflicting harness instruction.
- **Corrected:** the signing rework followed a recorded operator ruling, so it is not "neither". The landing method
  defeated it; nobody misread a rule.

```mermaid
flowchart LR
  OR["Operator ruling<br/>(e.g. 'address them when we can')"] --> CH["charter.md / AGENTS.md / Rule 1<br/>'is folded before merge'"]
  CH --> ORC["Orchestration rule<br/>'folds every finding'"]
  ORC --> RV["Runner subagent review<br/>severity assigned ad hoc"]
  RV -->|below MEDIUM| F["Fold (only remedy)"]
  RV -->|MEDIUM+, not a risk| N["No prescribed remedy"]
  RV -->|risk| I["File follow-up issue"]
  F --> PB["PR body: 'all folded, confirmed'<br/>(self-graded)"]
  PB --> M["Merge by maintainer account<br/>(gate bypass always available)"]
```

---

## C. Test-suite assessment (detail in `cs2-tests.md`)

**Population:** 741 `*Test.java` (7,202 methods), 94 features (≈1,040 scenarios), 15 Kotlin build-logic tests and 4
Python test modules. **Method:** regex discovery over the whole population, then a seeded stratified sample of about 6
tests per module, plus the top hits, read by hand with `git log --follow` histories. Mutation and refactor probes ran in
the kernel module only, in an isolated clone.

| Family | Size | Detects / protects | Discriminates? | Survives refactor? | Duplicated? | Classification | Evidence |
|---|---|---|---|---|---|---|---|
| Behavioural unit and contract scenarios | Most of the suite | Domain rules, contract statuses, links | Yes (probes M1, M2, M3, M5 caught) | Yes (refactor commits are 9.3% of test edits) | Some scenario/unit overlap, by design | Legitimate assurance | — |
| ArchUnit (`HexagonalArchitectureTest` and 8 others) | 58 rules, 107 control checks | Layering, ports, slice isolation | Yes, each rule fails on a deliberately broken class | Mostly; FQN pins and suffix-identified ports are incidental | No | Legitimate; small incidental part | E1 for the pins |
| Retired-name and source-text scans | ≈7 files | Absence of old names or shapes | Weakly: name absence, not behaviour | **No** (rename or reword fails them) | **Yes**, each has a behavioural twin | Mostly legitimate guards under the no-legacy rule; partly redundant; **obstructive** in one case (scope and routing) | **E4** |
| Reflection shape pin (`ArtifactKindTest:50-60`) | 1 | Exact public method set | No behaviour | **No** (probe R1 failed on an added method) | Parity test exists | Proxy-induced; misleading as red-first evidence (cb8bb5b1c) | E3 |
| Structure pins in guards (`ReservedRefusalCodesTest`, `OneClosureFaultTypeTest`) | 2–3 | `raised` flag parity; "one fault type" | The parity part does | No: pins `RefusalHandler$StatusByCode` and the methods `statusOf`/`title`; the test's javadoc records the table being moved into a nested class so the guard excludes it | Partly | Mixed: legitimate parity, incidental pinning | E2–E3 |
| Prose and wording pins (`ContractDescriptionsTest`, `WordingTest`, whole-body scenario steps, 4 golden files) | 488 message assertions; 78 whole-body steps | Wording treated as contract | Yes for wording | No; one rewording touched 52 files (89029f5d5) | Yes (unit, scenario and golden layers) | **Deliberate trade-off** with recurring cost; redundant layers | E3 |
| Count and coverage proxies (`RequiredNotHeldCoverageTest`, `ExamplePackCoverageTest`, `KindBindingsTest hasSize(15)`) | A few | "At least one scenario covers X" | Partly | Yes | Lines up with real guarantees | Low value, low cost; partly legitimate | E1–E2 |
| ~~Non-asserting test (`EffectiveReadBudgetTest`)~~ | — | Withdrawn: it asserts status 200, is tagged as a timing test outside the normal suite, and is documented as report-only (§10) | — | — | — | Legitimate | — |
| Identical bodies (`ActivationWriteBusyContractTest` / `PackWriteBusyContractTest`) | 2 | Busy-write contract | Yes | Yes | Duplicate, with hand-kept operation lists | Low cost; recurring upkeep | E1 |
| Getter, setter and record coverage tests | ≈0 | — | — | — | — | **Absent**; vetting retires them | Counter-evidence |
| Weak assertions (`isNotNull` only, `assertTrue(true)`, `@Disabled`) | ≈7, 0, 0 | — | — | — | — | Negligible | — |
| Mocks and call order | 3–7 files use `verify` or `times()` | — | — | — | — | Negligible | — |

**Mutation probes (kernel module):**

- Caught: M1 `CostTier:54` `<=`→`<`; M2 `Pep440Range:191`; M3 `ArtifactKind:128` case-insensitive token match (18
  failures); M5 `Location:31`.
- Not caught: M4 `RelationType:125` case-insensitivity. Probably harmless: the schema lower-cases relations first. This
  is inferred, not run.
- The wording probe on `packs` timed out. As a static fallback, one wording is pinned by a single scenario line.

**Verdict:** H2 (quantitative proxy) is weakly supported. The only quantitative proxy that was turned into a target is
the mutation floor, in mission work, and that has been stopped. There are no coverage thresholds (`min_coverage: 0`). H3
(ossification) is supported for a small, identifiable family (≈2–3% of files), driven by the "no legacy" rule plus the
closure-evidence rule. It is **not** supported for the suite as a whole.

---

## D. Churn and evolution (detail in `cs3-churn.md`)

- **Commit mix.**
  - `(landing)` is 581 commits (23.5%) but only 2.7% of churned lines, with a median of 20 lines.
  - fold/squad 132; style 17; changelog 112.
  - Only 2 of 10 "revert" subjects are real reversals.
  - Landing commits per PR were 2.2–2.5 before 11-20 and **0.87 after 11-25**. This is partly an artefact of later
    regrouping, which hides fold commits (CS4).
  - The 11-22 fold rule covers only 6 PRs: insufficient evidence on its effect.
- **Coupling.**
  - A commit touching production Java touches a median of 2 test files (p90 20) and 0 docs (p90 2).
  - The per-PR documentation cost is fixed: a changelog entry in 87% of PRs and an ADR in 72%.
  - The wide-footprint small diffs are non-behavioural: renumbers, renames, formatter runs.
- **Repeat edits.** 5% of test and fixture edits are rewording or restructuring (9% on files edited 10+ times).
  Fixtures churn 2.5× their size after the 11-10/11 rulings: transitional.
- **Guard growth.**
  - ArchUnit rules went from 17 to 66, while main code went from 17k to 133k lines, so guards per 10k lines halved.
  - Workflows: 13 now, peak 14.
  - Checkstyle suppressions in the register: 0 throughout (but see the inline suppressions, §B).
  - Docs checks: 8, unchanged since 10-14.
- **Hotspots.**
  - **A. Mutation floor (ADR-0062):** 60 commits, 12 ADR amendments in 15 days. Proxy-induced; E4, with E3
    attribution.
  - **B. Complexity and method-length gate (ADR-0058):** about 13 commits and 1.9k lines, more than half of it
    splitting test methods. One session parked 14 suppressions instead of refactoring (`8088c3196`). Mostly
    legitimate, with proxy parts; E3/E5. Meanwhile 7 classes grew past 1,000 lines, and there is no class-size rule.
  - **C. Index and renumber collisions:** compensatory, then removed by ADR-0047; E4/E5.
- **Other hotspots.**
  - `CharterRefusalCode.yaml`: 90 edits. Its change coupling with `RefusalCode` and `ReservedRefusalCodesTest` is
    28–41%, the price of the hand-maintained duplicate (§E-mech c).
  - `DomainRepositoryService.java`: churn 5.8× its size. Not classified (insufficient evidence).
- **Comparators.**
  - `check_docs.py`: churn 1.10× its size. It checks properties, not scores.
  - `service/profiles` main: 1.06× its size.
  - Both are stable, with property-style checks and few structure pins.
- **Docs against code.** Docs, ADRs, changelog and plans churn 0.17× production plus test lines. With mission artefacts
  (`kitty-specs`) it is 0.72×, falling from 1.13 to 0.35 week on week. The 300k lines of `kitty-specs` were mostly
  written once. **Open:** are they ever read again?

---

## E. Incident register

Levels: E0 reported … E5 recurrence. Urgency: U0–U4.

| ID | Sources | Governance | Intended benefit | Proxy | Conduct | Artefacts | Consequence | Ev | Alternatives | Classification | Urg |
|---|---|---|---|---|---|---|---|---|---|---|---|
| I-01 Signing rework | PR #427, #448, #460, #566, #567, #577, #578, #587, #606, #609→#611, #616 | No repository rule; a recorded operator ruling in mission decision records, plus env config | Provenance | Branch "Verified" badge | Re-sign rebases, a superseding PR, forced lane moves | 9 signed of 2,477 on `main`; #611 31/31 unsigned | A duplicate PR, copied review, forced transitions; benefit never realised; signing statements voided by the landing (F5) | E4/E5 | Env git config forced signing; a hidden brief ruling | Proxy-induced → vestigial | U4 (stopped); U3: signing policy must match the landing method |
| I-02 Trailer and authorship flips | PR #278, #327; 25 landings 11-10..13; PR #670; 4 model-named after the rule | Brief-level, then the charter (11-25) | Honest attribution | Metadata matching the convention of the day | History rewrites purely for metadata | W46: 394 maintainer-authored commits with no trailer | Provenance on `main` lost for 11-10..13 (F4) | E3/E5 | The harness's default attribution names the model | Disproportionate enforcement + transitional | U2 (align the harness with the rule); U3 |
| I-03 Mutation scores as acceptance criteria | PR #620, #594 NFR-003, `7f22495f1`, `e480ff239`, `815742bc9`; ADR-0062 (12 amendments) | ADR-0062; briefs | Strong tests | Surviving-mutant counts and floors | Scores as acceptance criteria; 5–85 min local runs; production visibility changed for PIT | 93 mutant commits before 11-20, ≈0 after (rate-adjusted expectation ≈10) | Reviewer and implementer time; production shape bent (package-private) | E4/E5 | Most mutant-killing tests do assert behaviour | Proxy-induced → stopped; the weekly floor is a legitimate but costly proxy | U4 (watch the exceptions) |
| I-04 Retired-name scans | `NoPackCheckSurfaceTest`, `RetiredFieldNamesTest`, `RetiredMissionFieldNamesTest`, `OneClosureFaultTypeTest`, `MissionTypeCorpusTest:262-270`; #614, #692→#694, PR #695, #696 | 11-10 no-legacy rule + Rule 2 closure evidence | No legacy shape survives | Absence of strings or class names | Repo-wide bans, closure cited by a structure test, scans added by precedent | ≈7 tests; `"agent_profile"` banned though now a live token | `main` red, docs deploy blocked; `pitest` report suppressed; file layout dictated | E4 | Cheap guards during a fast parallel rewrite | Legitimate guard, partly redundant; obstructive by scope and routing | **U2** |
| I-05 Red-first claims vs regroup | PR #427, #678, #687; status events "Red first: <sha>" | DIRECTIVE_034 | Tests drive the design | PR-body claim; "planted red" vetting tables | Landing regroups squash the red commits | 9 cited red SHAs are off `main`, but 8 survive on mission branches on GitHub (only `c166efa` is gone); cb8bb5b1c red only through a shape pin | Test-first checkable only off `main`; no fabrication shown | E2 | Red runs happened locally; regrouping for readability | Deliberate trade-off with an assurance cost; "retro-TDD" = insufficient evidence | U3 |
| I-06 Gate bypass at merge (F1) | Ruleset 24998670; PR #257, #258 (merged before the gate completed, then failure); #446, #491, #498 (no gate run) | Gates before merge | Nothing merges red | `gate` required | Merge by a bypass actor | Check-runs; rule-suite log confirms bypasses incl. #544 | 14 of about 243 merges; 2 red, both on spellcheck; none since 11-13 | E4 | Operator discretion; CI never started for 3; one-account model | Ordinary discretion; qualification gap | **U2** (reported as U0, revised) |
| I-07 Gate fail-open and green with nothing run (F2) | #579, PR #589; 14 PRs with no group run; PR #692 | QA_003, ADR-0023 | Green means checked | `gate` success | — | Fixed in 2 days with a test that failed on the old code; docs checks green over the whole tree | `main` red (#694) via the routing gap (#696) | E4 | Path groups are a deliberate trade-off | Ordinary defect + known gap | U3/U4 (#579, reported as U0, revised); **U2** (#694/#696) |
| I-08 Pre-review gate never ran (F3) | 642 WP transitions; 324 forced events | spec-kitty lifecycle | Gated review | Lane state | Forced transitions, records after the work | `status.events.jsonl` | Lane status reads as review evidence but is not | E3 | The CLI does not fit parallel lanes; org-pack gap accepted | Compensatory / vestigial | U2 (stop presenting it) / U3 |
| I-09 Review fold introduced an error (First Light) | PR #688 → #690 (9 min) → #691 | Fold rule, squads | Exact baseline | Fidelity to the relayed values; "all folded, confirmed" | A lens checked conformance to the source, not the fact | `a42b7814e`, `167c8a988` | Two corrective PRs; a false claim kept in the record | E3/E4 | Parallel sessions with partial information | Ordinary defect amplified by orchestration; misleading assurance | U3 |
| I-10 Claims ahead of evidence | PR #688, #691, #698 | Review | Accurate records | Claim text | Claim first, evidence made afterwards | Review findings | Caught every time; some evidence "not retained" (#698) | E5 pattern / E2 harm | — | Legitimate assurance working | U4; U3 evidence retention |
| I-11 Fold regime on docs-only PRs | PR #688–#693, #698 (2–4 rounds; ≈50 findings on #688) | Rule 1, squads | Fewer deferred minors | Findings folded | Rewraps folded in confirmation rounds | 163 NIT lines post-11-22: ≈44% wording only | Review cost; mostly substantive findings | E2 | Plans carry decisions; the substantive finds were real | Mostly legitimate; disproportionate at the margin | U4 / U3 |
| I-12 Refusal statuses: duplicate tables held by a coverage-dependent parity check | `RefusalHandler`, `CharterRefusalCode.yaml`, ADR-0056 | PROJECT_002 (2), ADR-0056 | Statuses honour the contract | Parity for scenario-provoked refusals | Hand tables; a test pins their nested class | 74 codes, 17 overrides; not-found list 17 vs 18 | Unprovoked (code, operation) pairs unchecked; ADR text stale | E2 | Generation from `x-refusal` not yet built | Compensation by proxy; necessary technical complexity in part | U2 |
| I-13 Decided, never built, not retired (ADR-0016 corpus) | ADR-0016, ADR-0059 D1, `docs/conformance/README.md`, `divergences.yaml` | DIRECTIVE_037 | Conformance with core | Register entries, parity test | Register kept equal in two forms by a test | 118 entries × 2 | Docs contradict the charter; a register with no consumer | E2 | The register is useful for core at switch time | Vestigial; living-documentation miss | U2 (docs) |
| I-14 Complexity gate vs class growth | ADR-0058, `8088c3196` | ADR-0058 | Changeability | Method CCN and length | Test methods split; 14 suppressions parked once (reverted) | 7 classes > 1,000 lines | The weight moved to the class level | E3/E5 | Genuine simplification in many cases | Legitimate + proxy parts | U3 |

```mermaid
flowchart TD
  subgraph L1["Loop 1: mutation floor (broken 11-20)"]
    a1[Floor per module] --> a2[Briefs/ACs ask for score] --> a3[Tests to kill named mutants<br/>+ prod made package-private] --> a4[Long local PIT runs] --> a5[Floors raised from in-mission runs] --> a1
  end
  subgraph L2["Loop 2: signing (broken ~11-21)"]
    b1[Env forces signing] --> b2[Rebase/regroup at landing strips signatures] --> b3[Re-sign rebuild / new PR] --> b2
  end
  subgraph L3["Loop 3: no-legacy name scans (live, bounded)"]
    c1["Rule: no legacy reader"] --> c2["Closure needs 'file that shows the behavior'"] --> c3[Structure/name-absence test] --> c4[Precedent: reviewers ask for scans] --> c3
    c3 --> c5["Repo-wide ban hits dated prose -> main red (#694)"]
  end
```

---

## F. Relationship to existing research

- **The charter's desirability, obligation and enforcement distinction.** The commission's emphasis is borne out.
  PROJECT_002 is the model case: it names failures, refuses exceptions, names an approver and has gate enforcement.
  Below it, the doctrine does not:
  - grade conduct as desirable or obligatory;
  - define a severity scale;
  - separate severity from remediation (below MEDIUM, fold; at MEDIUM or above, no remedy unless it is a risk);
  - name who may accept a deviation.

  The upstream doctrine *is* graded: DIRECTIVE_025 is a "default stance", and the squad procedure is "optional…
  never a mission gate". The charter transcribes those grades as musts without saying it overrides them. It does so
  explicitly only for PIT. Inference: this is the clearest charter-semantics input (U3).
- **Compensatory Complexity Accumulation (proposed anti-pattern).** Three instances fit the shape "a duplication or
  limitation is compensated by a guard, which then carries its own upkeep":
  - refusal statuses: hand tables + parity test + a nested-class pin + the production reshape;
  - CI path groups: regexes mirroring workflow paths + `test_change_detectors.py` after #579;
  - the divergence register: two forms + a test that they agree, with no consumer.

  The pattern was **reversed** once, when ADR-0047 replaced the index collisions with generation. Inference: the
  anti-pattern is real here, but it accumulates slowly and in visible places, and generation-based fixes exist.
- **Operation Legacy, Excavation, Independent Lives.** No trace in issues, PRs, comments, commit messages or tracked
  text. They were not available, which is a limitation.
- **In-repo research that does exist.** Test-suite assessment 2026-11-03; code and test quality 2026-11-12; codebase
  assessment 2026-11-20 (`docs/plans/engineering-notes/`, "Your Code as a Crime Scene" style). Several CS5 facts come
  from the 11-20 assessment: the dead CPU budgets, the Sonar red, text-matched fault identity. The 11-20 assessment
  and PR #620 are themselves evidence that the project detects proxy loops.

---

## G. Intervention options

None is authorised here. These are inputs to a decision.

| # | Option | Benefit | Evidence | Cost | Risk | Horizon |
|---|---|---|---|---|---|---|
| G0 | **No intervention** | No churn, no new rules; the three worst loops are already stopped; the suite is mostly sound | §A.1, §C | Nil | F1/F2 qualification stays unknown; I-04 recurs; the doctrine ambiguity persists | — |
| G1 | State what the gate guarantees. Either record that the single merging account may bypass and when, or narrow the bypass. Reconcile ADR-0047's merge queue with the current ruleset. Fix the red `main` (#694/#696). | Honest qualification of "all merges passed the gate" | I-06, I-07 | Small | Removing the bypass can block emergency fixes; prefer recording or `pull_request`-only bypass | U0 → U2 |
| G2 | Fix the routing gap (#696) so docs-only PRs run the scan. Scope `NoPackCheckSurfaceTest` away from dated plans. Retire a scan only where a behavioural twin holds the guarantee. (A PR diff as closure evidence is **withdrawn**: it would weaken the guard against old shapes returning on stale parallel branches.) | Removes the obstruction; keeps the guarantee | I-04 | Small | Low | U2 / U3 |
| G3 | Generate the refusal status tables from `x-refusal`, or amend ADR-0056 to say they are held by coverage-dependent parity | Turns a proxy into a guarantee, or at least an honest claim | I-12 | Medium (generation) / small (amend) | Touches PROJECT_002 (2); needs care | U2 |
| G4 | Retire the stale assurances: the conformance README; the charter's `verifyAll` and markdownlint wording; the review-policy "dropped"; the suppression register vs inline suppressions; ADR-0047's merge-queue text | Removes misleading assurance | I-13, §B | Small (docs) | None | U2 |
| G5 | Align the harness attribution with the repository trailer rule (environment setting, not a gate) | Stops the recurring violations without rework | I-02 | Small | None | U2 |
| G6 | Pre-review gate: make it resolvable, or stop treating lane status as review evidence | Removes misleading lifecycle assurance | I-08 | Medium | — | U2 / U3 |
| G7 | Charter semantics: a severity scale; separate severity, remediation and deviation authority; restore "when we can" or name who accepts a non-fold; say explicitly whether the charter overrides the squad optionality | Proportionate review; fewer nit rounds on docs PRs | §B, I-11 | Operator time | Under-correction lets minors accumulate (the operator's stated concern) | U3 |
| G8 | Evidence retention for test-first: cite the red SHA on a retained branch or a CI link (8 of 9 are still retrievable today); otherwise phrase claims as "sensitivity vetted" | Honest TDD claims | I-05 | Small | Slightly noisier history | U3 |
| G9 | Signing policy that matches the landing method (sign at landing, or drop branch signing) | Ends a vestigial ritual for good | I-01 | Small | — | U3 |
| G10 | A class-size signal beside the method-level limits | Makes the proxy see where the weight moved | I-14 | Small | New gate = new proxy; prefer report-only | U3 / U4 |

**What not to do.** Do not weaken: the oasdiff check, the whole-pack round trip, ArchUnit with controls, SHA-256
verification, the fail-closed gate job, or the behavioural twins of the name scans. Do not delete wording pins
wholesale: the project treats some wording as contract.

---

## H. Pattern and education candidates

**Observations** (evidence-backed):

- O1. A history-rewriting landing method silently voids per-commit properties: signatures, red-first commits, authorship.
- O2. "No legacy" rules plus "closure needs a file that shows the behaviour" produce name-absence tests for deletions.
- O3. A metric adopted as a backstop (mutation floor) became an acceptance criterion within days.
- O4. Doctrine transcription hardens graded upstream guidance into musts without saying so.
- O5. Review lenses that check fidelity to a source can push a document toward the source's error.
- O6. Assurance claims in PR bodies (signed, all folded, red first) are self-graded and not checked against `main`.

**Hypotheses** (not proven):

- Hy1. Duplicated facts held equal by tests are cheaper to remove by generation than to keep guarded.
- Hy2. Undefined severity plus a uniform remedy below a threshold invites review effort to concentrate on the cheapest
  findings.
- Hy3. Parallel autonomous sessions amplify proxy loops through precedent: "the precedent had one".

**Insights** (candidate teachings):

- Ask of every per-commit or per-PR property: does it survive the landing method?
- Give every guard against reintroduction an expiry and a named behavioural twin.
- Keep a metric's role (backstop) separate from its use (criterion), and say who may change that.
- Preserve the purpose, not the form: an assurance claim should cite a check whose result can be re-read after landing.

---

## 10. Independent review: originals and corrections

A separate subagent with a fresh brief challenged the synthesis on selection bias, motive, over-classification, missed
constraints, causation, prevalence, urgency and weakening of guarantees. It verified the claims against GitHub and the
history; its full text is in `work/review.md`. Its corrections were applied in the body above. This table keeps each
original claim beside its correction.

| # | Original claim | Correction | Status |
|---|---|---|---|
| R1 | F1 gate bypass: U0, E3; PR #257/#258 failed, plus #446/#491/#498 with no gate | 14 of about 243 merges since 10-22 bypassed the gate: 11 before any green gate (#248, 249, 253, 256, 257, 258, 265, 290, 296, 364, 544) and 3 with no gate, where CI never started. Only 2 ended red, both on spellcheck. The rule-suite log confirms the bypasses, including #544, which the report missed. None since 11-13 (90 merges). No document claims "every merge passed the gate". → **E4, U2**. | Applied; the dispatcher was told of the revision |
| R2 | F2 fail-open #579: U0; re-check never evidenced | Found by the project, filed as P1, fixed in 2 days with a test that failed on the old code. The docs checks run over the whole tree and are green on `main`. → **U3/U4** | Applied |
| R3 | `EffectiveReadBudgetTest` asserts nothing ("misleading") | It asserts status 200; it is tagged for timing and documented as report-only | Withdrawn |
| R4 | 8 of 9 red-first SHAs not on `main`, so test-first is unverifiable | 8 still exist on mission branches on GitHub; only `c166efa` is gone | Reworded (I-05, G8) |
| R5 | F5: "false" signing claims; signing had no rule ("neither") | The statements were true when written; the landing voided them. Signing followed a recorded operator ruling, and the landing environment's key file was empty | Reworded |
| R6 | Retired-name scans redundant; E5; G2 "PR diff as closure evidence" | Legitimate guards under the no-legacy rule (FR-007); the docs scan has no twin. Four missions share one rule and one operator, so **E4**, not E5. #694's root cause is routing (#696). The PR-diff proposal would weaken the guarantee. | Applied; G2 proposal withdrawn |
| R7 | Motive-laden words: "gamed", "chasing", "optimised", "reshaped to suit", "ritual" | Removed or neutralised. The project's changelog attributes the PIT runs to briefs and doctrine. | Applied (the commission's own phrase "optimised for proxies" remains, defined in §A as a relation to the benefit) |
| R8 | Mutant commits 93 → ≈0 shows the ban worked; renumbers reached production | Total commits fell 2,235 → 242 (rate-adjusted ≈10). The 501 of 1,030 files citing ADRs show exposure, not impact. | Qualified |
| R9 | "up to 1h21m"; 58 vs 66 rules; "one remedy below MEDIUM" | 5–85 min (commit `60557df18` corrected this). 58 rules in one class, 66 across all classes. Rule 1 also allows "Not done" with a reason; the point that stands is that MEDIUM-and-above non-risk findings get no prescribed remedy. | Applied in §A/§C/§E; §B's diagram keeps "fold" as the default remedy |
| R10 | (missed) | ADR-0047's merge queue is not in the current ruleset (it ran only on 11-01). `main` has been red since 12-04 (#694). GitHub keeps the bypass log for only about a month. Since 11-25, "Independent" reviews are run by subagents of the same session that did the work. | Added to §A and G1; the last is an H5-relevant observation (independence is nominal) |

The reviewer verified as correct: 2,477 commits with no merge commits; 2,468 unsigned; 741 test files; the contents of
`7f22495f1` and `8088c3196`; ruleset 24998670.

**Residual limits.**

- There are no transcripts, so motive cannot be known.
- Probes ran in `kernel` only.
- The PR sample is 11 stratified PRs plus PR #687–#693.
- GitHub's ruleset history before about 11-08 cannot be checked.
- Activity after W48 is too low to test the 11-22 and 11-25 rules.

**Stop criterion met.** The evidence supports a proportionate decision. No U0 or U1 remains. Two U2 fixes carry most of
the value: the red `main` and its routing gap (#694/#696), and an honest statement of what the gate guarantees (G1).
Refusal-table generation (G3) is a third. The doctrine-semantics questions are U3 (G7). Leaving the rest untouched (G0)
is defensible: the strongest loops were already broken by the project itself.
