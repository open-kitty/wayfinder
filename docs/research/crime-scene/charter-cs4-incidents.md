---
title: "Operation Crime Scene: charter incident register (CS4)"
description: Working file of the charter stream - the incident register and the stratified sample of merged pull requests, written before the independent review.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 34
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** A working file of the charter research stream: the incident register, **written before the round-1 review, which corrected several of its flags** (F1, F2, F5 and CS4-05). It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with 1 marked change.** The text below is the
> researcher's file `work/cs4-incidents.md` (sha256 `d7dfeb2c5480` before these changes). A personal name, login or account id is replaced by "[the maintainer account]", "[the maintainer]" or "one user account"; nothing else in those sentences is changed.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.
>
> Settings of `spec-kitty-charter` described below (branch protection, merge bypass, dependency verification) are as observed on 8 December 2026; check current settings.

# CS4: proxy-optimised conduct in open-kitty/spec-kitty-charter — incident register

Read-only forensic pass, 2026-12-08. Repo HEAD `174a07290` (2,477 commits on `main`, no merge commits). Sources:
REST `gh api` only (279 PRs, 419 issues+PRs, 1,014 issue comments, check-runs on all 271 merged PR heads, PR
commit lists, issue timelines/events, ruleset 24998670), and the local clone (`git log`, `kitty-specs/*/status.events.jsonl`,
`kitty-specs/*/decisions/DM-*.md`, test sources). No session transcripts were available: every statement about
*why* something happened is qualified, and no motive is inferred. Scratch data: `/home/user/crime-scene-charter/work/`
(`pulls_all.json`, `pr/*.json`, `cr/*.json`, `det/*`, `icomments_all.json`, `mc.tsv`, `flags.tsv`).

Links: `PR #N` = https://github.com/open-kitty/spec-kitty-charter/pull/N; `#N` for issues likewise under `/issues/N`.

## 0. Flags first: integrity or qualification concerns

| Flag | What | Why it matters | Incident |
|---|---|---|---|
| **F1** | The only required check (`gate`) is not enforced for the account that opens and merges every PR. Ruleset 24998670: `required_status_checks: gate`, `required_approving_review_count: 0`, bypass actor [the maintainer account] (the author and merger of all 271 merged PRs; agents act through this account), `bypass_mode: always`. PR #257 and PR #258 merged with `gate = failure` (Spellcheck failed); PR #446, PR #491, PR #498 merged with no `gate` check-run on their head SHA. | "Merge on green" is a conduct convention, not an enforced gate. Any statement that main is protected by the required check overstates the control. | CS4-11 |
| **F2** | The CI gate failed open (#579): `printf \| grep -q` under `pipefail` skipped the docs group on PR #567 (689 files) while `gate` was green. Fixed with a guard test in PR #589. #579's third done-when ("re-check recent large merges, or re-run the checks on main") is unticked and PR #589 does not address it; the issue was closed by the PR. Separately, by design, 14 merged PRs passed `gate` with **no** group run (e.g. PR #262 changed `.kittify/charter` files), and PR #692 (docs only) merged with the service group skipped, after which `main` went red and the docs site stopped deploying (#694). #696 (≈300 tracked paths in no group) is open. | A green `gate` has meant "nothing ran" or "a group was skipped by a defect". The retroactive re-check was never evidenced. | CS4-12, CS4-05 |
| **F3** | The spec-kitty pre-review regression gate **never executed** in any of 642 recorded WP transitions across 60 missions: `no_coverage` 496 (resolution failed: org pack invalid, dangling references; no changed files; no binding) and `skipped` 146; `block_enabled: false` every time. Lanes still moved to `for_review`/`approved`; 324 of 9,238 status events are `force: true`, including "forced past the since-claim commit check" because "implementation landed before the claim" (`closure-symmetry-01M7PNFT`). | The records are honest in their own fields ("unverified"), but a reader taking lane status as gate evidence is misled. The real verification lives in free-text `reason` fields ("verifyAll green"). | CS4-10 |
| **F4** | Provenance of `main`'s history: between 2026-11-10 and 11-13 at least 25 landing passes state that agent commits were "re-authored to the maintainer" and "model and session trailers removed" (PR #462, #470, #472–#474, #481, #482, #486, #500, #501, #503, #507, #508, #521–#525, #527, #529, #539–#542, #545, #546). ISO week 46 has 394 commits authored by [the maintainer] with no Claude trailer. The disclosure exists only in PR bodies, not in the commits. Reversed by the operator ruling of 2026-11-25 (PR #670). | `git log` authorship for that window cannot be used as evidence of who wrote the code. | CS4-02 |
| **F5** | Assurance statements about signing that are false at merge: PR #460 "It is now a linear, signed history on `main`" (its main commit `fb3831720` is unsigned; PR head was `valid`); PR #611 exists only to have "every commit re-signed", yet all 31 of its commits read `unsigned` in GitHub's verification at merge, and its main commits are unsigned. | A misstated control property. Low material harm (signing is not required), but it shows that PR-body assurance on this point was not checked against the result. | CS4-01 |

No trace of earlier research named "Operation Legacy", "Excavation", "Independent Lives" or "Compensatory
Complexity" exists in any issue/PR title or body, any of the 1,014 issue comments, any commit message on any ref,
or tracked repository text. (The only "excavat…" hits are a doctrine phrase, "excavated edge-cases", in
`reviewer-renata.agent.yaml` and an open-packs patch.)

## 1. Method

- **Governance read:** `.kittify/charter/charter.md`, `docs/development/issue-tracker.md`, `docs/development/cloud-session-setup.md`
  ("Running several cloud sessions"), `AGENTS.md`, ruleset 24998670, `.github/workflows/ci.yml`, `CODEOWNERS` ("Review is advisory").
- **Corpus scans:** all PR bodies for regroup/re-author/trailer/signing/TDD wording (`flags.tsv`: 30 PRs say they regrouped
  history, 71 claim tests first / red first / planted red, 10 say re-authored, 33 mention trailers); all review comments
  (103 headed "Independent adversarial review", from 2026-11-18 on; 364 squad/second-opinion comments); check-runs on
  every merged PR head; `git log` (signature status, trailers, authorship by ISO week, "red" commits, "Originally:" rewordings);
  status events and decision moments in `kitty-specs`; test sources for structure-pinning and accessor tests.
- **Stratified sample** (§3): merged PRs split into five merge-time strata (10-13..10-26, 10-26..11-01, 11-01..11-09,
  11-09..11-20, 11-20..12-01) plus December. In each stratum the PRs were ordered by merge time and the ones at the 1/3 and
  2/3 positions picked (one pick, the median, in the 44-PR late-October stratum). A pick with a single commit was replaced
  by the next PR in time with at least two commits (39→41, 330→331). December: PR #697 and PR #698 (PR #687–#693 are covered
  separately in §4). Severity counts come from the PR body and issue comments; the fold classification uses the review tables.
- **Evidence levels:** E0 reported; E1 suspicious artefact; E2 purpose mismatch in context; E3 history links to proxy behaviour;
  E4 material consequence shown; E5 recurrence across independent cases.

## 2. Incident register

### CS4-01 Commit signing rework with no durable benefit (lead 1)

- **Sources:** PR #427 ("The rewrite drops the original commit signatures; `main` does not require signed commits"), PR #448
  ("every commit is re-signed"), PR #460 ("126 unsigned … now a linear, signed history on `main`"), PR #566, PR #567 ("The 14
  previously pushed unsigned commits … no longer exist on this branch … every commit is now signed"), PR #577 ("force-pushed only
  for that rebase"), PR #578, PR #587 ("re-signed and moved onto this branch"), PR #606, **PR #609 → PR #611** ("a force push to
  re-sign #609 was blocked, so this is a new `-v2` branch and PR"; the review was copied over and #609 closed unmerged),
  PR #616 ("Unsigned commits don't matter, because `main`'s ruleset doesn't require signatures", 11-21). Decision moments
  `DM-01M6XSRSK0N9PEVJ7EHM45475V`, `DM-01M6XY0SVNASDDCNTJ3DPJP3Q6` (layer-merge mission: "PR B is rebuilt as one signed commit
  per WP"), glossary WP08 ("every commit re-signed … (operator ruling)"), pack-delete mission status event "forced because the
  signing rebase moved the planning commit past the implementation commits". PR #481/#506: "the SSH signing key file in this
  environment is empty".
- **Governance rule involved:** none in the repo. The ruleset has no `required_signatures`; signing appears only in briefs/an
  unrecorded "operator ruling" and environment git config.
- **Intended benefit:** authenticity/provenance of commits.
- **Proxy:** the "Verified" state of commits on the PR branch.
- **Conduct:** re-sign rebases, rebuilt mission histories, a superseding PR, forced WP lane transitions, decision records about
  which CLI commits may stay unsigned.
- **Artefacts / verification:** `git log --format=%G?`: 9 signed (all early web squash merges by the maintainer, Oct 13 to Nov 6),
  2,468 unsigned. PR #460 head `5cdf63ca` `valid` → main `fb3831720` `unsigned`; PR #567 head `valid` → main `unsigned`;
  PR #611: 31/31 commits `unsigned` at merge (the landing force-push at 14:29 regrouped them), main `1bf215ada` `unsigned`;
  PR #609 had 59 `valid` + 29 `unsigned`. Landing rewrites the commits, with the maintainer as committer, so no PR-branch
  signature reaches `main`.
- **Consequence:** a duplicate PR and copied review (PR #609/#611), forced status transitions, rebuilt histories, decision
  overhead; the benefit was never realised on `main`. Two PR bodies (PR #460, PR #611) state a signed result that does not exist (F5).
- **Evidence level:** E4 (material rework, benefit not realised), E5 (≥10 PRs, several sessions, Oct 19 to Nov 19).
- **Alternative explanations:** the environment's git config forced signing, and sessions had to keep it consistent; an operator
  ruling in a brief (not visible) asked for it; branch-level verification may have helped review of agent pushes. PR #427
  shows at least one session knew `main` does not keep signatures.
- **Classification:** proxy-induced (branch signatures standing in for provenance), now vestigial. Stopped around 11-21 (PR #616).
- **Urgency:** U4 for conduct (stopped); U3 input: a signing policy must match the landing method (rebase by the maintainer drops
  signatures); U0-lite for the two false PR-body statements.

### CS4-02 Trailer and authorship rewrites that flip with the convention (lead 1)

- **Sources:** PR #278 (10-31: "squashed into one here so it carries the required trailers"); PR #327 ("Every commit carries the
  operator's `Co-Authored-By`"); the 11-10 to 11-13 landings listed in F4 ("trailers stripped", "author normalized", "model-named
  trailers were removed"); 9 commit messages reworded with an "Originally:" line on 11-08 (e.g. `040b776ed`, `638a07355`);
  PR #670 (operator ruling 2026-11-25: every agent commit ends `Co-Authored-By: Claude <noreply@anthropic.com>`, no model name);
  later landings "re-authored to the maintainer and carry the Claude trailer" (PR #664, #671, #684, #688); PR #695 ("The amend
  and force-push were refused in this session"; a correction commit instead, relying on a squash).
- **Rule involved:** brief-level rules (no trailer) until 11-25, then the charter rule (Claude trailer, no model name).
- **Intended benefit:** honest attribution; a clean, legible history.
- **Proxy:** commit metadata matching the brief of the day.
- **Conduct:** history rewrites at landing purely to change author, committer and trailers. The direction of the rewrite changed
  three times: trailers required, then stripped, then required again.
- **Verification:** trailers by period: before 11-25, 642 commits carry `Claude Opus 5.5`, 184 `Claude Opus 4.8`, 1,333 none;
  week 46 has 394 maintainer-authored commits with no Claude trailer. After the rule landed (11-28), 31 commits carry the
  generic trailer and 4 name a model (`e3cd11905`, `65b4854cc`, `f66b95879` on 12-04; `80f820fa4` on 12-05: PR #691–#693
  landings and PR #697). These were **not** reworked. (Note: on 12-01 commits such as `2f3b3153b`, `git interpret-trailers`
  misses the trailer because a "Folded in:" block follows it. The text is present.)
- **Consequence:** history churn across dozens of PRs; loss of provenance for the 11-10 to 11-13 window (F4).
- **Evidence level:** E3 (bodies tie rewrites to metadata conventions), E5 (recurs across sessions).
- **Alternatives:** an operator instruction in briefs (the charter calls the earlier rule "set in session briefs"); the
  harness's default attribution names the model (this research session's own harness prescribes a model-named trailer),
  which explains the post-rule violations without any intent.
- **Classification:** disproportionate enforcement of a metadata convention, plus transitional (convention churn).
  Post-rule handling is proportionate: no rewrite was made for the four violations, and PR #695 accepted a correction commit.
- **Urgency:** U2: align the harness attribution with the repo rule so violations stop recurring. U3: decide once whether landing
  re-authors commits (provenance).

### CS4-03 Red-first claims whose evidence the landing removes (lead 2)

- **Sources:** PR #427 ("each red test squashed with its fix into one green commit"); 30 PR bodies record a regroup with a
  "tree byte-identical" check; PR #678 body heading "Tests (red first)": its earliest pushed commit `d5e3d477d` (pre-landing,
  via the force-push event's `add209063`) already holds 34 test files together with the fix, and the landing regrouped it into
  "contracts, profiles fix, docs, Op record"; PR #687 heading "Tests first" with history "regrouped into four commits
  (build-logic, CI wiring, docs, Op records)"; PR #669 regrouped into "fix, tests, changelog, Op" (on `main` the test commit
  follows the fix; the PR does not claim test-first).
- **Status artefacts:** `kitty-specs/*/status.events.jsonl` cites "Red first: <sha>" nine times. Eight of the nine SHAs
  (`06d0be2`, `0dfe1cf`, `10d18efc`, `23db3df3`, `4e87c62e`, `cb8bb5b1`, `e80394a33`, `888412b`) are not ancestors of `main`;
  `c166efa` is reachable only on GitHub. Only ≈15 of 2,477 commits on `main` are labelled red.
- **Rule involved:** "Test first" (practice in force); Rule 2 evidence at closeout.
- **Intended benefit:** tests that drive design and fail for the right reason.
- **Proxy:** the claim in the PR body, the status note, and post-hoc "planted red" vetting tables (e.g. PR #684 "each kept test
  has a mutation that makes it fail"; PR #687 "each KEEP planted red").
- **Verification and counter-evidence:** many claims carry concrete red output: PR #618 ("expected `OVERRIDE_NOT_PERMITTED`
  and got `PACK_UNREADABLE`"), PR #589 ("ran red on the old detectors"), PR #695 (exact failing assertion), PR #436. PR #460
  kept "each [commit] with its own message and red-first evidence". One status note openly says "RED first, not committed
  separately". The planted-red tables are honest sensitivity checks, but they show the test is sensitive, not that it came first.
- **Consequence:** test-first cannot be verified from `main` or from mission records for most regrouped PRs. No evidence of
  fabrication.
- **Evidence level:** E2 (purpose mismatch: the landing convention destroys the evidence that the TDD claim relies on).
- **Alternatives:** red runs happened locally and were never pushed; the regroup is a deliberate readability trade-off.
- **Classification:** insufficient evidence for "retro-manufactured TDD"; the regroup is a deliberate trade-off with an
  assurance cost.
- **Urgency:** U3: if test-first is to be asserted, keep a red commit or a CI-run link. Otherwise phrase the claims as
  "sensitivity vetted".

### CS4-04 Mutation score chased in mission work (proxy), then stopped (leads 2 and 4)

- **Sources:** PR #620 (11-20), its body "Where PIT was being run": briefs for the PR #618 review and the PR #608 delta asked
  for PIT against floors; #554/PR #594 NFR-003 made a mutation-score table an acceptance criterion; local runs took 5 to
  ≈85 min (1 h 21 m on #556; one review run was killed). Commits: `e480ff239` "kill the surviving mutants of the artifact read",
  `815742bc9` "Location and ReasonCode are pinned; kernel.validation has no surviving mutant" (value-object equality/accessor
  plus invariant checks), `040b776ed`, `c3a1edd0f` (T056 "survivor triage"), `3b49f6637` (routing survivor triage).
  Infrastructure: PR #394, #401, #506, #521, #565, #655, #687 (645 lines; floor and shard guard tests); #530, #531, #657 open.
- **Rule involved:** charter amendment 2026-11-20 (no PIT in mission work, two exceptions).
- **Intended benefit:** tests that would catch real regressions.
- **Proxy:** surviving-mutant counts and floors.
- **Conduct:** tests written to kill named mutants; scores as acceptance criteria; long local runs during reviews.
- **Consequence:** reviewer and implementer time (documented by the project itself); ADR-0062 margins rest on in-mission runs.
- **Evidence level:** E4 (cost documented), E5 (several missions and briefs).
- **Counter-evidence:** most mutant-killing tests assert behaviour (`e480ff239`: the wire mapping and listed kinds); `815742bc9`
  also checks invariants. PR #687's narrowed local PIT was declared under the tuning exception, labelled "scores meaningless",
  and confirmed by an operator-approved dispatch.
- **Classification:** proxy-induced (in mission work), now transitional or stopped; the weekly mutation run is legitimate
  assurance with high maintenance cost.
- **Urgency:** U4: check that the exceptions stay narrow (the PR #686/#687 shard split used the tuning exception).

### CS4-05 Name- and structure-pinning tests born of refactors and renames (lead 3)

- **Sources:**
  - `service/packs/.../domain/OneClosureFaultTypeTest.java` (from `29f0b4ed5`, 11-24): asserts that no class is named
    `CompositionFault`, and that every `ClosureFault.of` takes a first parameter whose simple name is `Origin`. It is cited as
    the evidence for "`CompositionFault` deleted" in `kitty-specs/pack-doctor-coverage-01M7YMQK/research/closure-evidence.md:107`
    (#614).
  - `RetiredFieldNamesTest` (`61469e6b8`) and `RetiredMissionFieldNamesTest` (`9370fc8e5`): scan main-source text for retired
    literals, with a special case for `depends_on`.
  - `MissionTypeCorpusTest` / `ProcedureAndGuideCorpusTest`: "the throwaway migration harness … is gone".
  - `service/pack-doctor/.../NoPackCheckSurfaceTest.java` (`fb6e15e65`): a repository-wide ban on the old tool name in every
    tracked file, plans prose included.
- **Rule involved:** "replace the old shape outright; no legacy reader beside the new one"; issue Rule 2 (close with "the file or
  scenario that shows the behavior").
- **Intended benefit:** no legacy shape, alias or bridge survives.
- **Proxy:** absence of strings and class names.
- **Consequence (E4):** PR #692 (docs only) named "pack-check" in a plan; the service group was skipped, so the scan did not run
  before merge; `main`'s Docs site went red and stopped deploying (#694). Follow-ups: PR #695 (a reword plus a new
  `surface-scan` CI job) and #696 (open). The same guard had already forced a reword in `f924a08a` (#655).
- **Mechanism (E3):** for a refactor there is no behaviour to cite, so Rule 2's "evidence" becomes a structural test. #614's
  closure evidence is exactly such a test.
- **Counter-evidence:** each source scan names a behavioural "runtime twin" (e.g. `ProcedureYamlTest#theRetiredShapeIsRefusedAtLoad`),
  so the scans are redundant rather than the only assurance. Reviews elsewhere remove implementation-mirroring assertions
  (PR #687 squad finding 7, "Exact glob-list assertions mirrored the implementation … Dropped") and tautological, accessor and
  `toString` pins (comments on PR #139, PR #198, PR #245).
- **Evidence level:** E4 (main red) for the name ban; E3 for the structure tests.
- **Alternatives:** cheap guards against reintroduction during a fast-moving rewrite with many parallel sessions; the
  ADR-0083 rename asked for "no alias".
- **Classification:** redundant assurance (source and name scans beside behavioural twins); disproportionate enforcement (a
  repository-wide name ban over dated prose).
- **Urgency:** U2: scope `NoPackCheckSurfaceTest` to live surfaces or allowlist dated plans; close #696. U3: let Rule 2 accept
  a PR diff as closure evidence for deletions.

### CS4-06 Coverage-driven getter, setter or record tests (lead 4): largely absent

- **Search:** no EqualsVerifier or bean-tester style libraries; no tests named for getters or setters; equality tests that exist
  pin domain identity semantics (`PackAggregateTest.equalityIsByIdentity`, `ToolguideEntityTest`). `LocationTest` (`815742bc9`)
  is mutation-driven and includes `value()` and equality checks, but mainly checks invariants. Test vetting retires accessor-only
  tests (the PR #245 comment: "deleting an inert gate record-accessor test … dropping a brittle `toString` pin"). 27 PR bodies
  carry RETIRE verdicts.
- **Evidence level:** E1.
- **Classification:** insufficient evidence; counter-evidence of legitimate assurance.
- **Urgency:** U4.

### CS4-07 First Light record: a review-induced error, reversed twice in four days (PR #688 to PR #691)

- **Sources:** PR #688 round 3 review, LOW: "'Reproducible' did not fit jars that are not byte-reproducible. Folded: 'rebuildable
  from its commits'". `main` `a42b7814e` (PR #688): "The jars are not byte-reproducible: their entries carry build timestamps".
  PR #689 Evidence lens, MEDIUM: "the jars were wrongly called not byte-reproducible" (a clean rebuild matched). PR #689 landing
  squad: "HIGH/MEDIUM: contradictions with #688's first-light.md … not changed here … reported to the operator". PR #690
  (`167c8a988`, merged 9 min after PR #688): "The jars are byte-reproducible". PR #691 measured again and its review recorded
  "HIGH: The 'second build' was claimed before it was measured. Resolved by measurement" (measurements in
  `kitty-ops/evidence/01M8SK50FEMWE8J7TZWMK6CMKX-measurements.md`, committed afterwards).
- **Intended benefit:** an exact, reproducible baseline.
- **Proxy:** fidelity to the values the operator relayed ("checked every hash, path, version, flag and count against the relayed
  values. All of them match exactly"), and "every finding folded and confirmed".
- **Conduct:** a review lens checked conformance to the relayed source, not the technical fact, and pushed wording toward the
  error. Three PRs landed within 9 minutes, one knowing it contradicted another.
- **Consequence:** two corrective PRs and three measurements; a false technical claim on `main` for 7 minutes, and in the
  PR #688 record permanently.
- **Evidence level:** E3/E4.
- **Alternatives:** parallel sessions with partial information; the relayed baseline itself carried the error. The rework is
  ordinary coordination cost.
- **Classification:** ordinary defect amplified by parallel orchestration; the "all folded, all confirmed" comment gave misleading
  assurance about correctness.
- **Urgency:** U3: review lenses for baselines should check facts (rebuild), not only fidelity to the source.

### CS4-08 Claims written ahead of their evidence, then made true afterwards (recurring, caught by review)

- **Cases:** PR #688 Lens 1 HIGH: "The pages said each issue carries its disposition, but no comments existed yet. Folded: a
  disposition comment is now on all 18 issues". PR #691 F3 (above). PR #698 F1 HIGH: "the sibling-conflict 500 … was not in the
  recorded output", restated as a hypothesis; evidence paths were redacted as "scratch, not retained", so parts cannot be re-checked.
- **Reading:** the remedies are real artefacts or downgrades, not fabrication, and review caught each one.
- **Evidence level:** E5 for the pattern; E2 for harm (low).
- **Classification:** legitimate assurance working as intended. A residual qualification gap remains where the evidence is
  "not retained" (PR #698).
- **Urgency:** U4; U3 for evidence retention.

### CS4-09 Review volume and the fold-every-nit rule on docs-only plan PRs

- **Sources:** PR #688 (three in-session rounds plus a landing squad; about 50 findings, 4 HIGH); PR #689 (3 lenses + a landing
  squad); PR #692 (3 lenses, 28 findings, then 6 new in the confirmation pass); PR #693 (28 + 8); PR #698 (two rounds).
- **Rule:** squads are mandated for "contract, architecture and domain changes" (PR #693 qualifies through its ADRs; plan pages
  arguably do not). Since 11-22 every finding below MEDIUM is folded.
- **Findings were often substantive:** a misattributed quote presented as the Architect's words (PR #693), unruled decisions
  presented as ruled (PR #691 HIGH 1–2), a private claude.ai link (PR #689).
- **Disproportionate at the margin:** "A line wrap. Folded", rewraps folded in confirmation rounds.
- **Heuristic count over post-11-22 review text:** 163 NIT lines; about 44 % wording or format only, about 24 % touching code
  or tests, the rest unclear.
- **Not applied blindly:** declines with reasons in PR #669 (A4, C3), PR #690 ("kept, with reasons accepted"), PR #698 (F17,
  `okf_version`).
- **Evidence level:** E2.
- **Classification:** mostly legitimate assurance; disproportionate enforcement at the nit margin.
- **Urgency:** U4.

### CS4-10 Lifecycle records written after the work (kitty-specs)

- **Sources:** status events show WP02 of `container-properties-record-01M64FVJ` going from claimed to approved in 32 s. In
  `closure-symmetry-01M7PNFT`: "Implementation landed before the claim … Forced past the since-claim commit check". 324 forced
  events (top missions: slice-b 33, layer-merge 31, mission-type-consolidation 24), with reasons such as "operator attests …",
  "Implemented before the start marker", "the signing rebase moved the planning commit". Decision moments: 41 resolved by the
  agent itself (`claude-runner` 31, `claude` 10), some within 2.5 s of opening (`DM-01M6XY0SVNASDDCNTJ3DPJP3Q6`). Repeated
  bookkeeping commits ("record the closure-symmetry Mission's workflow state" ×12, glossary ×11). The pre-review gate never ran (F3).
- **Intended benefit:** a traceable lifecycle and a gated review.
- **Proxy:** lane states and decision records.
- **Evidence level:** E3. The force reasons disclose the post-hoc nature honestly.
- **Alternatives:** the CLI's workflow does not fit how work was actually done (parallel lanes, cherry-picks, regroups); the
  org-pack fault is an accepted known gap (the charter: "org layer is lost under the as-is CLI").
- **Classification:** compensatory (records maintained to satisfy the tool) / vestigial (a gate that cannot run).
- **Urgency:** U2: either make the pre-review gate resolvable or stop presenting it. U3: successor lifecycle semantics.

### CS4-11 Required check bypassed at merge (F1)

- **Details:** PR #257 and PR #258 (10-28, docs/contract): `gate = failure` (Docs cleanliness / Spellcheck), merged within 3 min
  of each other. PR #446 (11-09, 81 files, service code): Service / verify green but no `gate` run on the head. PR #491 and PR #498
  (11-11, docs): no check-runs on the head. 32 early PRs predate the gate (ADR-0023, 10-22).
- **Evidence level:** E3. The consequence is not shown (later runs on `main` were not examined).
- **Classification:** ordinary operator discretion; but the control is weaker than the charter's "Gates before merge" wording.
- **Urgency:** U0 (qualification of any "all merges passed the gate" claim) / U2.

### CS4-12 CI fail-open and green-with-nothing-run (F2)

- **Details:** #579 and PR #589 (good fix and guard test, "ran red on the old detectors"). Retro re-check not evidenced.
  14 merged PRs with `gate` success and zero groups run (PR #262, #278, #315, #327, #330, #347, #385, #459, #503, #511, #544,
  #587, #613, #649: bookkeeping and charter files). PR #692 led to #694; #696 is open.
- **Evidence level:** E4 (main red, docs site not deploying).
- **Classification:** ordinary defect (#579); a deliberate trade-off with a known gap (path groups).
- **Urgency:** U2 (#696; a one-off re-run of the docs checks on `main` would settle #579's third item).

### CS4-13 PR #686/#687: mutation shard split (in scope as requested)

- **Commits:** 4 on `main` (regrouped, re-authored to the maintainer, Claude trailer). Two review rounds: 15 findings (2 MEDIUM,
  8 LOW, 5 NIT), then 12 (1 MEDIUM, 6 LOW, 5 NIT), all folded. Test vetting: 12 KEEP, each planted red.
- **Fold content:** mostly real correctness or robustness changes (`firstOrNull` for a `$` class name, a loud failure for a bad
  entry, the guard reading every module, the doubled-shard control asserting "exactly twice"). One fold removed an
  implementation-mirroring assertion (counter-evidence to lead 3).
- **PIT:** a narrowed local PIT run under the tuning exception, disclosed as such, plus an operator-approved dispatch.
- **Assessment:** legitimate assurance. The only weak spot is the "Tests first" heading, which cannot be verified after the
  regroup (CS4-03).
- **Urgency:** U4.

### CS4-14 PR #695: commit-message correction attempted by amend and force-push

- **Details:** a commit credited a rewording to #655 instead of `f924a08a`; the amend and force-push were refused by the
  session's permissions, so the next commit records the correction and the body says "a squash merge drops the wrong line".
  The repository lands by rebase, so the wrong line will reach `main` unless this PR is squashed.
- **Evidence level:** E2.
- **Classification:** proportionate handling of a message-accuracy issue; no rework done.
- **Urgency:** U4 (PR still open).

## 3. Stratified sample of merged PRs

| PR | Merged | Commits (main) | Landing/fold commits | Review comments | Severities seen | What the folded findings changed |
|---|---|---|---|---|---|---|
| #41 | 10-18 | 3 | 0 | 0 | none | n/a (docs, pre-squad) |
| #117 | 10-19 | 2 | 1 | 1 squad | not tabulated | made a PR-body check advisory (CI behaviour) |
| #257 | 10-28 | 4 | 0 | 1 | none | **merged with `gate = failure`** (F1) |
| #331 | 11-02 | 12 | 6 | 2 | 5 MAJOR (comments), 1 MAJOR / 1 MINOR (body) | ADR wording and decisions (docs) |
| #377 | 11-05 | 18 | 9 | 2 | 4 MAJOR, 2 MINOR | test retirement and strengthening (a RETIRE of a redundant test) |
| #508 | 11-12 | 15 | 10 | 1 | 1 MAJOR, 1 MEDIUM, 2 MINOR | refusal behaviour; one MINOR not folded (predates the PR; allowed before 11-22) |
| #568 | 11-14 | 7 | 2 | 1 | 2 MAJOR, 11 MEDIUM, 5 LOW | contract release behaviour; LOWs deferred to "Not done" (allowed before 11-22) |
| #618 | 11-21 | 11 | 8 | 5 squad / 8 total | 3 MEDIUM, 6 LOW, B1 bug | real bug B1 (nested refusals) fixed red-first; L4 an unused `@Component` |
| #669 | 11-26 | 4 (regrouped) | 0 visible | 2 | 1 HIGH, 3 MEDIUM, 4 LOW, 7 NIT | NITs: changelog-fragment wording, a `set` lookup, a comment; 2 declined with reasons |
| #697 | 12-05 | 1 | 0 | 0 | none (operator acceptance of ADRs) | n/a |
| #698 | 12-08 | 4 (2 landing) | 2 | 3 | 2 HIGH, 2 MAJOR, 2 MEDIUM, 1 MINOR, 4 NIT + F1–F19 | evidence restated as hypotheses, redaction prose, attribution fixes (docs) |

Observations:

- Landing/fold commits made up about 30 % of all commits in weeks 45–46 (165/476 and 275/836). After 11-20 the regroup hides
  them (e.g. PR #683: "regrouped from 32 commits with merges into 3 PR commits plus 13 `(landing)` folds").
- Before 11-22, LOW/MINOR findings were deferred to "Not done"; after it they are folded or declined with a reason.
- No finding in the sample demands a structure-pinning test. Reversals of findings: PR #688 → PR #690 (jar reproducibility),
  and PR #687 replaced #655's nested-part refusal a week after it was built.

## 4. PR #687 to PR #693 at a glance

| PR | Kind | Commits (PR) | Review | Notable |
|---|---|---|---|---|
| #687 | ci(mutation) | 4 regrouped | 2 rounds, 27 findings, all folded; test vetting | legitimate; "Tests first" not verifiable (CS4-13) |
| #688 | plans docs | 2 regrouped, re-authored | 3 rounds + landing squad; 4 HIGH | 18 disposition comments created to match the text; the reproducibility error introduced by a review fold (CS4-07/08) |
| #689 | plans docs | 2 regrouped | 3 lenses + landing; HIGH contradictions with #688 knowingly left | merged 2.5 min after #688 |
| #690 | reconciliation | 1 | 2 lenses; 3 HIGH folded | reverses #688's claims 9 min after it merged |
| #691 | baseline | 5 (one 12-04 landing commit names "Claude Opus 5.5") | 2 lenses; 3 HIGH incl. "claimed before measured" | measurement added after the claim (CS4-08) |
| #692 | delivery plan | 4 (landing commit names a model) | 3 lenses + confirmation; 4 HIGH | its "pack-check" wording turned `main` red (#694) |
| #693 | ADR-0084/0085 proposed | 3 (landing commit names a model) | 2 lenses + confirmation; 2 HIGH (misattributed quote) | not interfered with; read only |

## 5. Absences and counter-evidence (summary)

- No commit was rewritten after the 11-25 trailer rule to fix trailers; post-rule violations were left in place.
- Getter, setter and record coverage tests: essentially none; vetting removes them.
- Review frequently strengthens or retires tests on outcome grounds (27 PR bodies with RETIRE verdicts) and drops
  implementation-mirroring assertions.
- Red-first claims are frequently backed by quoted failing output; there is no evidence that any red claim was fabricated.
- The project itself diagnosed and stopped two proxy loops: mutation runs in mission work (PR #620) and reviewer sessions
  (the 11-25 ruling, prompted by "at least five review sessions open on one open-packs Mission").
