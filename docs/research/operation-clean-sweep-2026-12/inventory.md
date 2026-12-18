---
okf_version: "0.2"
title: Operation Clean Sweep - inventory
description: The CS-1 reconnaissance of the twelve Open Kitty repositories for former-organisation CI, credential, distribution and protection dependencies, as at 17 December 2026.
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, clean-sweep, ci, inventory, historical-record]
related:
  - research/operation-clean-sweep-2026-12
---

# Operation Clean Sweep - inventory

> [!WARNING]
> **Evidence, kept as written at reconnaissance on 17 December 2026.** Not a
> current description of any repository. Later dispositions (what was
> remediated, reassigned or resolved) are in the
> [undertaking record](./README.md). Paths and line numbers refer to each
> repository's `main` at that date.

Date: 2026-12-17. Sources: shallow clones of all 12 `open-kitty` repos at `main` HEAD, plus `gh api` reads of rulesets, required checks, workflow-run history and job logs.
Evidence tags: **[cfg]** configuration inspection · **[hosted]** hosted CI run/log evidence · **[live]** live HTTP check of a deployed site · **[local]** local verification.
Classes: **AFD** active former-org dependency · **OBS** obsolete config/workaround · **BRK** broken operational capability · **RET** legitimate retained dependency · **HIST** historical reference (no action) · **UNC** uncertain.

Limits: the proxy blocks the environment, secret, variable and Actions-permission API paths, so secret presence is **inferred from run logs only**. pack-doctor's credentialed attach was refused, so for pack-doctor I have config evidence only (no runs, no rulesets).

---

## Cross-cutting results

* **Required checks:** every required-check context on every ruleset-protected repo is reported by a live job on recent merged PRs **[hosted]**. No check is left permanently pending. Contexts per repo: spec-kitty `Clean install verification`, `router gate`, `CI Modules gate`; charter `gate`; events `acceptance`, `service-gate`, `docs-build`; open-packs `Validate packs gate`, `Charter service validation`; doc-kitty `ci-ok`; wayfinder `docs-validate`. orchestrator, analyzer, mcp, pack-composer and .github have no required checks.
* **Private reusable workflows/actions:** none. All `uses:` are public marketplace actions or same-repo local actions **[cfg]**.
* **Blacksmith runners:** still in **spec-kitty-analyzer** (3 workflows), **spec-kitty-orchestrator** (1) and **spec-kitty-events** (2; CS-2's). Everywhere else, mentions are retirement notices, guards and tests (HIST/RET).
* **SonarCloud:** already migrated to the `open-kitty` org for spec-kitty, events and charter. The project keys keep their `spec-kitty_` prefix, which is an identifier only (RET).
* **Former-org GitHub Pages domain:** `spec-kitty.github.io` returns **404** **[live]**. Three deployed docsites still emit it as their canonical URL (see events, charter, doc-kitty).
* **Ghost workflow registrations** (registered workflows whose file is gone; harmless): spec-kitty `docs-freshness`, `drift-detector`, `plantuml-egress-spike`, `plugin-validate`; open-packs `docsite.yml`; doc-kitty `spike-268`; wayfinder `tmp-site-lockfile`; events `zz-*` (disabled). HIST, no action.

---

## spec-kitty (Core)

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| C1 | `docs-index-regen` fails on **every push to main**: `DOCS_INDEX_REGEN_TOKEN is not set`. The secret did not move to the new org/repo. | BRK | `.github/workflows/docs-index-regen.yml:90` | [hosted] run 49947592543 and 6/6 recent runs red | **Admin**: create repo secret `DOCS_INDEX_REGEN_TOKEN` (fine-grained PAT on open-kitty/spec-kitty: contents+PR write). Alternative (repo-local, "remove the constraint"): switch to `GITHUB_TOKEN` + allow Actions to create PRs. That costs CI on bot PRs (GITHUB_TOKEN PRs don't trigger workflows), so needs a Captain decision. |
| C2 | `ci-shard-recapture` fails **daily**: push rejected, `refusing to allow a Personal Access Token to create or update workflow ... without workflow scope`. The token exists but lacks `workflow` scope (or `Workflows: write` if fine-grained) for the new repo. The strict check then fails on the stale timings. | BRK | `.github/workflows/ci-shard-recapture.yml:184,298,359` (`CHARTER_SHARD_RECAPTURE_TOKEN`) | [hosted] run 49720798169, 6/6 scheduled runs red | **Admin**: reissue the token with `workflow` scope (classic) / `Workflows: write` (fine-grained) for open-kitty/spec-kitty. |
| C3 | Nightly "full" warmup resolves the **newest spec-kitty-events from PyPI JSON** (`pypi.org/pypi/{package}/json`). Events no longer publishes to PyPI, so full mode silently tests against a stale release and can never see 12.x. | AFD (degraded, silent) | `scripts/ci/warmup_events_rev.py:13,35,126`; `.github/actions/warmup/action.yml:94` | [cfg] | Fold into **Core's Lander** (Events 12.0.0 transition): resolve "newest" from the open-kitty simple index or GitHub Releases. Not mine; flagging so it isn't lost. |
| C4 | `uv.lock` resolves `spec-kitty-events 11.5.0` and `spec-kitty-tracker 0.5.2` from `pypi.org/simple`. `shared-package-compatibility.json` names `source_repo: spec-kitty/spec-kitty-events` / `spec-kitty-tracker` and says "public PyPI release train". | RET today / AFD for the next bump | `uv.lock:2326-2345`; `.kittify/release/shared-package-compatibility.json:7,15` | [cfg] | Owned by Lander's Events 12 transition (index + source_repo). Tracker: **UNC**. It isn't in scope and its release channel after the move is unknown; needs a Captain call. |
| C5 | `pins/read-service.source.yaml` downloads service assets from `github.com/spec-kitty/spec-kitty-events` (works only via the rename redirect). This is a deliberate, documented decision (`pins/README.md:21-26`): the pin keeps the repo it was attested under until the next bump. | RET (documented) | `pins/read-service.source.yaml:4` | [cfg] + green nightly/release [hosted] | No change now; the next `service vendor` bump passes `--repository https://github.com/open-kitty/spec-kitty-events`. |
| C6 | `src/specify_cli/core/upgrade_probe.py:49` probes PyPI JSON for the latest `spec-kitty-cli`; `core/config.py:62` defaults the template repo to `spec-kitty/spec-kitty`. These are product runtime paths, not CI. | UNC (out of CI scope) | as cited | [cfg] | Report to the Captain as a product follow-up (Core architecture is out of my remit). The `simple_index` distribution code suggests this is already in flight. |
| C7 | Blacksmith, `SK_CI_TOKEN`, EXPERIMENTAL producer: retired. Only guards/tests/retirement notices remain (`scripts/retired_surfaces.py`, `tests/release/test_release_ci_ownership.py`, etc.). | HIST/RET | — | [cfg] | None. These guards keep it retired. |
| C8 | `scripts/lint_canonical_producers.py:10-11,164,811` and `occurrence_map.yaml` mention `Priivacy-ai/spec-kitty`. | HIST | as cited | [cfg] | None (provenance). |
| C9 | `ci-windows`/`ci-*` show `action_required` on some PRs: first-time-contributor approval gate. | RET | — | [hosted] | None. |

Release distribution: `release.yml` publishes to GitHub Releases, verifies against `RELEASE_INDEX_URL=https://open-kitty.github.io/spec-kitty/simple/` (`release.yml:30,638-656`), and last ran green on 12-16 **[hosted]**. Current. (Saving Grace files untouched.)

## spec-kitty-charter

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| H1 | The deployed docsite's canonical URL is `https://spec-kitty.github.io/spec-kitty-charter/`, which returns 404. `SITE` defaults to the former-org Pages domain and the docs workflow sets no `DK_SITE`. | BRK (SEO/canonical, sitemap) | `site/astro.config.mjs:10` | [live] canonical tag on open-kitty.github.io/spec-kitty-charter/ | Repo-local PR: default `SITE` → `https://open-kitty.github.io`. |
| H2 | Starlight "edit this page" repo is `spec-kitty/spec-kitty-charter`, so edit links depend on the rename redirect. lychee excludes the old blob/tree URL. | AFD (cosmetic) | `site/astro.config.mjs:36`; `lychee.toml:13` | [cfg] | Same PR: `repo: 'open-kitty/spec-kitty-charter'`, update the lychee pattern. |
| H3 | Runners stock; Sonar on open-kitty; release workflows publish to GitHub Releases; `service-release` environment. | RET | — | [hosted] all green | None (release workflows are Saving Grace's; not touched). |
| H4 | `.github/CODEOWNERS` comment names `spec-kitty/...` org policy. `scripts/packs/path_corpus.py:13,31` uses a local default path. | HIST | — | [cfg] | Optional comment refresh in the H1 PR. |

## spec-kitty-events (CS-2 owns items marked ★)

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| E1★ | `ci.yml` "suite" on `blacksmith-4vcpu-ubuntu-2404`, with GitHub App `SK_CI_APP_ID/PRIVATE_KEY` (former-org app `spec-kitty-factory-ci`) and a clone of `github.com/spec-kitty/spec-kitty-planning.git`. Runs sit **queued/cancelled** (no runner). | AFD + BRK | `.github/workflows/ci.yml:1-3,36,58-66,121` | [hosted] latest push run queued, prior 4 cancelled | **CS-2.** Not required to merge (`suite` is not a required context), so it never blocks, but it never verifies either. |
| E2★ | `ci-pr-lane-canary.yml` same Blacksmith/App/planning-repo pattern; scheduled runs cancelled daily. | AFD + BRK | `.github/workflows/ci-pr-lane-canary.yml:1,91` | [hosted] 6/6 cancelled | **CS-2.** |
| E3★ | `pr-pause-ci.yml` → `startup_failure` on every PR. | BRK | `.github/workflows/pr-pause-ci.yml` | [hosted] 6/6 | **CS-2.** |
| E4★ | `acceptance.yml` installs from PyPI. | AFD | `.github/workflows/acceptance.yml` | per commission | **CS-2.** |
| E5 | **RESOLVED 2026-12-17** (hosted run 50001373307 on main @fa612e6 = success; live env matches the accepted D9 posture; only rc.1–rc.4 no-attestation WARNs remain, documented by CS-2). Earlier: awaiting confirmation. Per CS-2, the expected file on main records the accepted D9 posture (`can_admins_bypass` true, `prevent_self_review` false), so the next scheduled run should go green; escalate only if it stays red. Original finding: `release-protection-audit` fails daily. The 12-16 run failed on `expected "spec-kitty/spec-kitty-events"`; `main` now expects `open-kitty/...` (`scripts/release/release-protection-expected.json:8`), so that part looks fixed (verify on the next scheduled run). It **still** fails on environment drift: `service_release.can_admins_bypass` live true (expected false) and `prevent_self_review` live false (expected true). | BRK (settings drift) | `.github/workflows/release-protection-audit.yml:27-30` | [hosted] run 49737359687 | **Admin decision.** Either set the `service-release` environment to match (disallow admin bypass, prevent self-review), or, given the sole-maintainer posture, relax the expectation in the same PR (that's a governance choice for the Captain). Adjacent to CS-2's protection-guide item; suggest CS-2 carries any repo-side edit. |
| E6 | The deployed docsite's canonical is `https://spec-kitty.github.io/spec-kitty-events/` (404). | BRK (canonical) | `site/astro.config.mjs:10` | [live] | One-line PR (`SITE` → open-kitty). Hand to CS-2 to fold into its Events PR, or I do it after CS-2 lands, to avoid two concurrent Events PRs. |
| E7 | `service.yml` checks out `repository: spec-kitty/spec-kitty` at `service/core-pin.json` sha (lock-interop, nightly corpus, write-core parity). This works via the redirect only. | AFD | `.github/workflows/service.yml:529,621,672`; `service/core-pin.json:1` | [hosted] green (redirect) | Repo-local: `open-kitty/spec-kitty` in both. Same Events PR as E6 (CS-2 or after it). |
| E8 | `sonar.yml` failed 12-12..12-15 and has been green since 12-15 (migration). | RET | — | [hosted] | None. |
| E9 | `pyproject.toml:22-23` project URLs and CODEOWNERS comment point at `spec-kitty/`. | AFD (metadata) | as cited | [cfg] | Same Events PR (metadata URLs → open-kitty). |

## spec-kitty-orchestrator

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| O1 | The only workflow is `publish-pypi.yml`: Blacksmith runners for both jobs, and it publishes to **PyPI** via trusted publishing (`pypi` environment). Last ran 2026-05-29. On the next release it will queue forever (no Blacksmith runner), and PyPI is no longer a distribution channel. | AFD + OBS (latent BRK) | `.github/workflows/publish-pypi.yml:15,42,44-46,58` | [cfg] + [hosted] no runs since May | Repo-local PR: retire PyPI publishing. Replace it with a stock-runner build that attaches the sdist/wheel to the GitHub Release (`gh release upload`), mirroring Events' `publish-release.yml`. Whether orchestrator wheels go on the open-kitty simple index is a Captain call: is orchestrator still distributed? (**UNC**) |
| O2 | No CI at all (no test workflow). Classic branch protection exists with no checks. | UNC | — | [cfg]/[api] | Out of scope (don't manufacture work); note only. |

## spec-kitty-analyzer

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| A1 | **All three workflows** run on `blacksmith-4vcpu-ubuntu-2404`. `release-readiness` (daily) has been **queued then cancelled every day**; the last `ci` PR run was cancelled 12-15. The repo has no working CI and can't release. | AFD + BRK | `.github/workflows/ci.yml:18`, `release-readiness.yml:34`, `release.yml:15` | [hosted] 6/6 cancelled/queued | Repo-local PR: `runs-on: ubuntu-24.04` (3 lines). Then watch hosted CI to prove a runner picks up and the `-race` tests pass. |
| A2 | Installers default to `REPO=Priivacy-ai/spec-kitty-analyzer` for release downloads, so they depend on a two-hop rename redirect (Priivacy-ai → spec-kitty → open-kitty). This is the shipped install path for users. | AFD | `install/install.sh:4`, `install/install.ps1:11` (+ README, RELEASE_CHECKLIST) | [cfg] (redirect not verifiable via proxy) | Same PR: default → `open-kitty/spec-kitty-analyzer`; update README/RELEASE_CHECKLIST install URLs. |
| A3 | Go module path `github.com/priivacy-ai/spec-kitty-analyzer` (also the ldflags `-X` path in `release.yml:42`). It's an identifier; nothing fetches it unless someone `go install`s by path. | RET (identifier) | `go.mod:1` | [cfg] | Leave. A module rename is a breaking change, not CI work. |

## spec-kitty-mcp

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| M1 | Stock runners, GitHub Releases via `GITHUB_TOKEN`, no former-org secrets. `src/http.zig:517` uses `https://spec-kitty.ai` as a test origin (a negative-origin test value). | RET / HIST | — | [hosted] green (Aug) | None. |

## open-packs

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| P1 | Charter fetches are hard-coded to `spec-kitty/spec-kitty-charter`: GitHub API (`api.github.com/repos/...`), `git ls-remote`/clone, release-asset downloads, and `raw.githubusercontent.com/spec-kitty/...` for schemas. They work only through the rename redirect, and some proxies 404 them. **Every required check (`Charter service validation`, `Validate packs gate`) depends on these.** | AFD | `scripts/ci/charter_pin.py:51-53`; `scripts/ci/validate_pack_schemas.py:58,202`; `scripts/ci/charter_service_jar.sh:18`; `scripts/ci/charter_pack_doctor_jar.sh:19` (+ comments in `charter_release_asset.sh` callers) | [cfg]; hosted green via redirect | Repo-local PR: one constant per script → `open-kitty/spec-kitty-charter`. Check `charter.lock.yaml`/tests for an embedded repo string; run `scripts/ci` unit tests locally. |
| P2 | `ISSUE_TEMPLATE/config.yml:7` contact link → `github.com/spec-kitty/spec-kitty-charter/issues`. | AFD (cosmetic) | as cited | [cfg] | Same PR. |
| P3 | `charter-track` scheduled run failed once on 12-16 (charter service bean startup error), then green. A product flake, not infra. `PR_CREATION_TOKEN` path not exercised recently, so its presence is unverified. | UNC | `.github/workflows/charter-track.yml:415,623` | [hosted] | None now; if the next bump PR fails to open, it's a secret to (re)create (admin). |
| P4 | `check_vocabulary.py`, `validate-packs.yml:126`, pack YAML issue refs `spec-kitty/spec-kitty#NNNN`. | HIST | — | [cfg] | None. |
| P5 | Release work. | — | — | — | Already handled elsewhere; untouched. |

## pack-composer

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| K1 | Go module path `github.com/spec-kitty/pack-composer/server` (internal imports only; no fetch). CI on `ubuntu-latest`, green 12-15. | RET (identifier) | `server/go.mod:1` | [cfg]+[hosted] | None. |

## pack-doctor (no API access: config evidence only)

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| D1 | CI clones the baseline oracle from `https://github.com/Priivacy-ai/spec-kitty.git` at a pinned SHA (`PACK_DOCTOR_ORACLE_SHA`), so the **only CI job** depends on a two-hop redirect. | AFD | `.github/workflows/ci.yml:28` | [cfg] | Repo-local PR: → `https://github.com/open-kitty/spec-kitty.git` (same SHA; history is preserved across the transfer). |
| D2 | `publish-pypi.yml` publishes `spec-kitty-pack-doctor` to PyPI (trusted publishing, `pypi` environment). | AFD/OBS | `.github/workflows/publish-pypi.yml:54-72` | [cfg] | Same PR: retire the PyPI job and attach dist to the GitHub Release, as with O1. Distribution channel (simple index or not) is the Captain's call. |
| D3 | `pyproject.toml:29-31` URLs → `github.com/spec-kitty/spec-kitty-pack-doctor` (the old repo name, too). | AFD (metadata) | as cited | [cfg] | Same PR. |
| D4 | Attach refused: I can't open PRs here or read runs/rulesets. | — | — | — | **Needs Captain/dispatcher access**, or someone else carries the PR. |

## doc-kitty

| # | Finding | Class | Where | Evidence | Proposed action |
|---|---|---|---|---|---|
| K2 | `adr-index` fails: "GitHub Actions may not create pull requests in this repository". The org/repo setting **Allow GitHub Actions to create and approve pull requests** is off after the move. | BRK | `.github/workflows/adr-index.yml` | [hosted] run 49857979829 (3/3 recent red) | **Admin**: enable the setting (repo or org level). The same setting gates any `GITHUB_TOKEN`-based bot PR elsewhere (see C1 alternative). |
| K3 | The example docsite deploys to `open-kitty.github.io/doc-kitty`, but `OWNER='spec-kitty'` sets the site, canonical, sitemap and social link to `spec-kitty.github.io` (404). The CI link gate and build-artifact assertions hard-code the old origin. | BRK (canonical) | `example/astro.config.mjs:17-19,96`; `.github/workflows/ci.yml:357`; `src/scripts/assert-build-artifacts.mjs:270,1767,2722`; `src/scripts/assert-no-broken-links.mjs:9`; `example/src/content.config.ts:28-29` | [live] | Repo-local PR: `OWNER='open-kitty'`, update the gate `--site` and the assertion constants together. Test fixtures that merely use `spec-kitty.github.io` as an arbitrary origin can stay. |
| K4 | `src/scripts/packs-sync-contract.mjs:28` fetches the charter contract from `github.com/spec-kitty/spec-kitty-charter` (maintainer tool, not CI). Lock file records it as source. | AFD (tooling) | as cited; `src/lib/packs/contract/contract.lock.json:13` | [cfg] | Same PR: constant → open-kitty (lock `source` updates on next sync; leave as-is to avoid a fake re-pin). |
| K5 | `src/lib/routes/shared.ts:158` user-facing link → `github.com/spec-kitty/doc-kitty`. `@spec-kitty/doc-kitty-mcp` is a private package name, not published. | AFD (cosmetic) / RET | as cited | [cfg] | Link in the same PR; package name stays. |
| K6 | Release publishes to GitHub Packages npm (`npm.pkg.github.com`, `GITHUB_TOKEN`). | RET | `.github/workflows/release.yml:139-163` | [hosted] green | None. |

## wayfinder, .github

No findings. Stock runners, `GITHUB_TOKEN` only, site URL already `open-kitty.github.io`, required check reported **[hosted]/[live]**. `.github` mentions of `spec-kitty` are repository slugs in profile assets (RET).

---

## Proposed remediation PRs (repo-local; one coherent PR each)

Order is by operational value: unblock dead CI first, then remove redirect dependencies on required paths, then canonical/cosmetic.

1. **spec-kitty-analyzer**: `ci: run on GitHub-hosted runners; install from open-kitty` (A1, A2). 3× `runs-on` and 2 installer defaults plus docs URLs. Proof: hosted `ci` + `release readiness` (dispatch) green. *I can do this.*
2. **open-packs**: `ci: fetch the charter from open-kitty/spec-kitty-charter` (P1, P2). Constants in 4 scripts plus the issue-template link. Proof: required `Charter service validation` + `Validate packs gate` green on the PR. *I can do this.*
3. **spec-kitty-orchestrator**: `release: drop Blacksmith and PyPI; attach dists to the GitHub Release` (O1). *Pending the Captain's call on the distribution channel.* Proof: hosted build job on `workflow_dispatch` (no publication; I won't tag/release).
4. **pack-doctor**: oracle clone URL, PyPI retirement, metadata URLs (D1-D3). **Blocked on access**; someone with access carries it, or arrange my attach.
5. **doc-kitty**: `docs: publish under open-kitty.github.io` (K3, K4, K5). Proof: `ci-ok` green and the link gate passing with the new origin.
6. **spec-kitty-charter**: `docs(site): canonical and edit links on open-kitty` (H1, H2, H4 comment). Site config only, no release workflow touched. Proof: `gate` + docs-site build green; canonical verified after deploy.
7. **spec-kitty-events**: E6, E7, E9 (site canonical, core checkout repo, metadata URLs). **Hand to CS-2** to fold into its Events PR, or I open it after CS-2 merges, to avoid conflicting Events PRs.
8. **spec-kitty (Core)**: **no PR from me.** C1/C2 are admin-only. C3/C4 belong to Core's Lander (Events 12 transition). C5 resolves at the next service pin bump. C6 is a product follow-up.

## Admin-only actions (org/repo settings; I cannot do these)

1. **spec-kitty**: create secret `DOCS_INDEX_REGEN_TOKEN` (C1), *or* decide to switch that workflow to `GITHUB_TOKEN` (needs item 3).
2. **spec-kitty**: reissue `CHARTER_SHARD_RECAPTURE_TOKEN` with `workflow` scope / `Workflows: write` on open-kitty/spec-kitty (C2).
3. **doc-kitty** (or org-wide): enable *Settings → Actions → General → Allow GitHub Actions to create and approve pull requests* (K2).
4. ~~spec-kitty-events `service-release` drift (E5)~~: resolved, no admin action.
5. **open-packs**: confirm `PR_CREATION_TOKEN` exists for the charter bump PR path (P3; unverified).
6. **pack-doctor**: grant this session (or the carrier) access; confirm whether the `pypi` environment / PyPI trusted publisher should be retired there and in orchestrator (the commission allows the `pypi`/`testpypi` environments to remain).
7. **Blacksmith GitHub App / former-org apps**: once analyzer, orchestrator and Events (CS-2) are off Blacksmith, uninstall the Blacksmith app from the open-kitty org if it was carried over, and remove the `spec-kitty-factory-ci` App secrets from Events (`SK_CI_APP_ID`/`SK_CI_APP_PRIVATE_KEY`) after CS-2 retires their use. I couldn't verify installed apps (API path blocked).

## Decisions needed from the Captain

* Orchestrator and pack-doctor: are they still distributed? If yes: GitHub Release assets only, or also the open-kitty simple index? (This determines PR 3 and PR 4.)
* spec-kitty-tracker (Core dependency on PyPI, repo not in scope): where does it release now?
* C1: restore the PAT or move docs-index-regen to `GITHUB_TOKEN`?
