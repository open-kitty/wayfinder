---
okf_version: "0.2"
title: Operation Clean Sweep - Events
description: CS-2's record of the spec-kitty-events CI remediation in Operation Clean Sweep - findings, pull requests, the verdict-lane retirement and release prerequisites.
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, clean-sweep, ci, events, verdict-lane, historical-record]
related:
  - research/operation-clean-sweep-2026-12
---

# Operation Clean Sweep - Events

> [!WARNING]
> **Evidence, contributed by the CS-2 session on 17 December 2026 and kept
> as sent, lightly formatted.** It is part of the
> [undertaking record](./README.md). Pull request states are as at that date.
> Tracking issue: [spec-kitty-events#341](https://github.com/open-kitty/spec-kitty-events/issues/341).
> Evidence tags: [config] configuration inspection, [local] local
> verification, [hosted] hosted CI.

## Findings and classification

1. **`pr-pause-ci.yml` on `pull_request_target`.** Every run since 2026-12-06
   was a `startup_failure` with no jobs. The file was unchanged, and the
   failures predate the transfer of 2026-12-15/16 [hosted]. Broken
   capability; the root cause is uncertain, probably an Actions policy or
   platform change. Fixed by #342, which moves the workflow to `pull_request`.
   - **A pre-existing flaw, found by exercising it.** GitHub files the
     pause's posted failing gates into a gate's own check suite. When that
     suite is re-run, the failing gates are copied in after its jobs and
     outrank the real results, so the PR stays blocked after unpause
     [hosted]. Fixed in #342: on resume they are renamed
     `pr:pause-ci (resumed): <gate>` and set neutral before the re-run. Tested
     again, green [hosted].
2. **`ci.yml` `suite` and `ci-pr-lane-canary.yml`** ran on
   `blacksmith-4vcpu-ubuntu-2404`. Neither had acquired a runner since
   2026-12-03 [hosted]. They also needed the former organisation's
   `spec-kitty-factory-ci` App secrets and a clone of
   `spec-kitty/spec-kitty-planning` [config]. Active former-org dependency,
   broken. Fixed by #346.
3. **`acceptance.yml`** installed from PyPI unpinned, ignoring `uv.lock`;
   that caused the mypy 2.5.0 drift. Its `candidate_*` and
   `verification_profile` inputs were read by no step [config]. Obsolete
   configuration. Fixed by #344.
4. **`service.yml`:**
   - **(a) No Gradle cache** on the `native` and `native-command-cli` jobs
     (8 legs), so every run resolved dependencies from Maven Central and hit
     429s (#337) [config, hosted]. A workaround gap, mitigated by #343. The
     cache takes effect once `main` writes it after the merge.
   - **(b) The macOS arm64 legs** are hosted runners with a real need; their
     failures were capacity only [hosted]. Legitimate, retained.
   - **(c) The Core peer** was hard-coded as `spec-kitty/spec-kitty` in three
     jobs and worked only through the transfer redirect [config]. A latent
     active former-org dependency. Fixed by #343: the repository is read from
     `service/core-pin.json`, now `open-kitty/spec-kitty`, and the checkout
     works [hosted].
5. **The service guides** used `gh api repos/spec-kitty/...`. Their
   `gh attestation verify --signer-workflow spec-kitty/...` would refuse any
   release built after the move [config]. Obsolete. Fixed by #345.
6. **The docs site** used `spec-kitty.github.io` canonical URLs, a dead
   domain, and so did the README links. Obsolete and broken. Fixed by #345.
7. **Former-org metadata and PyPI wording** [config]. The `pyproject`
   `[project.urls]` pointed at the former organisation; `python-package.md`
   said to install 10.6.0 from PyPI; and several documents said "PyPI v*".
   Obsolete. Fixed by #345; the charter wording is CS-3's #347.
8. **`release-protection-audit`** was red every day from 2026-12-02 [hosted],
   on obsolete expectations that were already fixed on `main`. Confirmed
   green: dispatch run 50001373307 on `main` @fa612e6 passed every settings
   check [hosted].
9. **Missing attestations.** Since the transfer, no attestation is found
   under `open-kitty` for any `service-v0.1.0-rc.1` to `rc.4` asset [hosted,
   audit]. A known historical limitation that can't be fixed retroactively.
   Documented in #345; because these are prereleases, the audit only warns.
10. **No scheduled workflow fired on 2026-12-17** (service nightly, sonar,
    canary, audit), checked at 08:13 UTC. All four show `active` [hosted].
    Uncertain; open, to re-check on 2026-12-18.
11. **Hosted queue waits** of up to about 14 minutes. The contention is
    organisation-wide; Events had about six jobs running at the time
    [hosted]. Capacity. Mitigated in #343: PR docs builds cancel superseded
    runs, and, by the Captain's ruling, the PR native matrix is linux-x64 only.
12. **Legitimate, retained** [config, hosted]:
    - SonarCloud, in the `open-kitty` organisation;
      `spec-kitty_spec-kitty-events` is only the project key.
    - `@open-kitty/doc-toolkit` from GitHub Packages.
    - The `pypi` and `testpypi` environments.
    - Third-party packages from PyPI, Maven Central and npm.

    Not found: GHCR, private reusable workflows. Webhooks could not be
    inspected (uncertain). Required checks are pinned to integration 15368
    (GitHub Actions), so none is left pending.
13. **`tests/test_zeitgeist_forbidden_keys_drill.py`** skips without a sibling
    zeitgeist checkout; its docstring cites the planning VM layout.
    Historical reference: it skips and never fails. Left as is.

## Pull requests

All reference #341. The Captain merges with rebase. States are as at 17
December 2026.

- **[#342](https://github.com/open-kitty/spec-kitty-events/pull/342) (P2):**
  pause on `pull_request`, plus the resume fix. Ready. Pause and resume were
  exercised twice on hosted runs, and the required checks read green after
  unpause.
- **[#343](https://github.com/open-kitty/spec-kitty-events/pull/343) (P3,
  refs #337):**
  - a Gradle cache on the native legs;
  - the Core peer repository read from the pin;
  - PR docs builds cancel superseded runs;
  - native legs on linux-x64 only for PRs (the Captain's ruling).

  Ready. The first service attempt hit 429s; re-running the failed jobs was
  green.
- **[#344](https://github.com/open-kitty/spec-kitty-events/pull/344) (P4):**
  acceptance installs from `uv.lock`; the dead inputs are removed. Ready, with
  acceptance green.
- **[#345](https://github.com/open-kitty/spec-kitty-events/pull/345) (P5):**
  docs, metadata and site canonical URLs on `open-kitty`; the "PyPI v*"
  wording; the rc attestation limitation. Still a draft:
  - acceptance and docs-build are green;
  - service-gate is red: the native linux-x64 leg hit a Maven Central 429 on
    both attempts. The branch predates #343's cache, and its
    `service/README.md` change triggers the full service matrix;
  - plan: rebase after #343 merges, then re-run.
- **[#346](https://github.com/open-kitty/spec-kitty-events/pull/346) (P1):**
  `suite` is self-contained on `ubuntu-24.04`, and the verdict lane and the
  canary are retired. Ready. Dispatch run 49999217947 ran `make test-full`
  green end to end.
- **[#347](https://github.com/open-kitty/spec-kitty-events/pull/347)** is
  CS-3's (charter wording).

## Verdict-lane retirement

`suite` now runs `make test-full` from its own checkout (setup-uv 0.13.6,
Temurin 25.0.5, Gradle cache). It uses no secret and no other repository, and
reports an ordinary check.

Removed:

- the `spec-kitty-planning` clone, `bin/ci-run.sh` and `bin/ci-post.sh`;
- the `[ci]` verdict comment and the `ci:green`/`ci:red` label automation;
- App token minting;
- `ci-pr-lane-canary.yml`;
- the tests that asserted the lane.

The accepted risk D7 (the canary's App token) is marked retired. `AGENTS.md`
(which `CLAUDE.md` links to) and the `Makefile` drop the "CI agent" and
"Actions off" wording.

## Linux-only PR native matrix (Captain's ruling of 2026-12-17)

- On `pull_request`, `native` and `native-command-cli` run on linux-x64 only.
- Every other event runs all four targets: the push to `main` after a merge,
  a dispatch, and the `service-release` build (tag push or rehearsal
  dispatch). Releases stay gated on every platform.
- Every PR still runs lock-interop on three operating systems, `gradle`,
  `contract-bundle` and `write-core-parity`. `service-gate` is unchanged.
- The trade-off: a regression specific to linux-arm64, macos-arm64 or
  windows-x64 is caught on `main` after the merge. That covers native
  compilation, tagged native tests, golden digests and the command-cli
  launcher contract.
- The nightly never ran the native legs; that is pre-existing.

## Administrative retirement (Captain's ruling of 2026-12-18)

**Decision** (Captain, about 08:05 UTC, relayed by the dispatcher): complete the administrative retirement once no active consumer remains. Remove the obsolete CI secrets, the App grant and the `from:ci` label, and escalate only where administrative permissions require the Operator. CS-2 did this as governed Op `01MA42TWKKWZ9E3V7YZ5SSG42D`.

### 1. Consumers (observation, 2026-12-18 08:0x UTC)

Searched `SK_CI_APP`, `spec-kitty-factory-ci` and `from:ci` in:

- **Events `main` (@7193f17), the whole tree.** Only historical mentions remain: the `ci.yml` header comment, the #341 changelog fragment, accepted-risk row D7 in the protection guide, a `kitty-specs` work package and a `kitty-ops` research note. No workflow reads the secrets or files the label.
- **All 41 remote branches, `.github/workflows`.** 32 stale branches still carry the pre-#346 `ci.yml` / `ci-pr-lane-canary.yml`. Of these, only one is the head of an open PR: #331 (`claude/jolly-noether-nsp4d6`, old `ci.yml`). That job runs only with a `squad:*` label and on the Blacksmith runner, which is never acquired, so it cannot run either way. A rebase onto `main` replaces it.
- **Org code search (`org:open-kitty`).**
  - `SK_CI_APP_*` appears only in an Events `kitty-ops` research note.
  - `spec-kitty-factory-ci` appears only in Events' historical mentions above.
  - `from:ci` appears in 26 files, all in `open-kitty/spec-kitty`. Those use Core's own `from:ci` label in Core's own repository, not the Events label.
- **Not searchable from the session:** org settings, other repositories' secret usage, and webhooks.

**Interpretation:** there is no active consumer.

### 2. `SK_CI_APP_*` secrets: needs the Operator

`GET repos/open-kitty/spec-kitty-events/actions/secrets` and `.../actions/organization-secrets` were both refused by the session's proxy (HTTP 403). CS-2 can neither list nor delete them, and did not work around that. It is also unverified whether these secrets exist under open-kitty at all: they were secrets of the `spec-kitty` organisation, and organisation secrets do not move with a transferred repository.

**Operator:**
- Organisation **Settings → Secrets and variables → Actions → Organization secrets**: delete `SK_CI_APP_ID` and `SK_CI_APP_PRIVATE_KEY` if listed.
- Repository **Settings → Secrets and variables → Actions → Repository secrets**: delete them if listed there.
- Do the same in the former `spec-kitty` organisation if it still exists.

### 3. `from:ci` label: done

- Before: `from:ci` (`006B75`, "Filed by the CI agent") had no open items and one closed item, issue #116 "CI PR-lane canary failing".
- `DELETE repos/open-kitty/spec-kitty-events/labels/from:ci` succeeded.
- Read-back: the label returns 404, and #116 now carries no labels. Its timeline keeps the history.
- `ci:green` (7 closed PRs) and `ci:red` (1 closed PR) still exist. They were outside the ruling and are left for the Captain.

### 4. `spec-kitty-factory-ci` App grant: needs the Operator

The session cannot see installations: `repos/.../installation` needs an App JWT (HTTP 401), and `orgs/open-kitty/installations` is refused by the proxy.

**Operator:**
- Organisation **Settings → GitHub Apps** (Installed GitHub Apps) → `spec-kitty-factory-ci` → **Configure** → **Repository access**: remove `spec-kitty-events`, or **Uninstall** if no repository still needs it.
- If the App is installed only on the former `spec-kitty` organisation, the same path there.

## Release prerequisites

This is release work, not done in the operation.

- **The next service build** needs:
  - `service-gate` green on `main` after #343 merges, so that `main` writes
    the native-leg Gradle cache;
  - Maven Central not rate-limiting. If 429s persist, escalate a Central
    mirror or Gradle retry settings;
  - a Core pin that exists in `open-kitty/spec-kitty` (it does, and checks
    out);
  - the `service-release` environment intact (it is).
- **Fixture regeneration under 12.0.0** needs the Core peer at
  `open-kitty/spec-kitty` (#343) and a green `write-core-parity`. Both hold on
  #343.
- **Package release.** `publish-release.yml` now calls `acceptance.yml` with
  no inputs (#344). That path is first exercised by a dispatch from `main`,
  which builds and checks only.
