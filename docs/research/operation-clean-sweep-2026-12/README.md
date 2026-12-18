---
okf_version: "0.2"
title: Operation Clean Sweep
description: Undertaking record of freeing Open Kitty CI, build and release from the former organisation - findings, changes, retirements, open admin actions.
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Hub
tags: [research, clean-sweep, ci, distribution, verdict-lane, historical-record]
related:
  - research
  - research/operation-clean-sweep-2026-12/inventory
---

# Operation Clean Sweep

> [!WARNING]
> **An undertaking record. Not an architectural reference, not guidance, not
> a decision.** It reports what an operation on the repositories' CI found and
> changed in December 2026. Decisions quoted here were taken by the Captain
> (operator) and are recorded as relayed by the Custodian Lab dispatcher.
> Every page it mentions is a draft. **Closed on 18 December 2026**: states
> below are as at that date, and pull requests still open then are marked so.

## Commission

The Captain commissioned Operation Clean Sweep on 17 December 2026, under
the engineering oversight of K5::Custodian. Its objective is that the Open
Kitty ecosystem can do its required verification, build and release
without the obsolete infrastructure of the former organisation. That
organisation is the `spec-kitty` GitHub organisation, whose `spec-kitty.ai`
domain is gone. The commission framed it as "Remove the constraint, not the
symptom": success is operational independence, not identical workflows.

Scope: the twelve repositories under `open-kitty`: spec-kitty (Core),
spec-kitty-charter, spec-kitty-events, spec-kitty-orchestrator,
spec-kitty-analyzer, spec-kitty-mcp, open-packs, pack-composer, pack-doctor,
doc-kitty, wayfinder and `.github`.

Sessions:

- **CS-1**: reconnaissance, remediation of CI outside Events, and this record.
- **CS-2**: Events CI defects and the Events verdict lane.
- **CS-3**: the governance, documentation and alignment-check side of the
  distribution policy.
- **GF-1 (Operation Ghost Fleet)**: all of Core's former-fleet
  accommodations, including Core's guards against the retired CI lane.

## Evidence and its limits

- The [inventory](./inventory.md) is the reconnaissance as written. It is
  based on configuration inspection of every repository's `main`, plus
  `gh api` reads of rulesets, required checks, run histories and job logs
  (hosted CI evidence). Each finding carries an evidence tag.
- The proxy the sessions ran behind blocks the GitHub API paths for
  environments, secrets, variables and Actions settings. **Whether a secret
  exists is inferred from run logs only.** Installed GitHub Apps could not be
  listed.
- pack-doctor could only be read anonymously (configuration only): a
  credentialed attach was refused.
- "Green" below means a hosted CI run on the pull request's head. A green
  YAML lint, or a green local run, is not counted as evidence that a
  workflow gets a runner, authenticates or publishes.

## What was found

Summarised from the [inventory](./inventory.md):

- **Required checks** on every protected repository are reported by live
  jobs. No check was left permanently pending.
- **No private reusable workflows or actions** anywhere.
- **Blacksmith runners** remained in spec-kitty-analyzer (all workflows, so
  there was no working CI) and spec-kitty-orchestrator (publishing), and in
  Events (CS-2).
- **Broken capabilities, with hosted evidence:**
  - Core `docs-index-regen`: a secret was not carried over.
  - Core `ci-shard-recapture`: its token lacks `workflow` scope.
  - doc-kitty `adr-index`: Actions may not create pull requests in the new
    organisation.
- **Dead addresses:** the Events, Charter and doc-kitty docsites named
  `spec-kitty.github.io` as their canonical address. That domain answers 404.
- **Redirect dependencies on required paths:** open-packs' charter checks,
  Events' Core checkout, pack-doctor's oracle clone and the analyzer
  installers reached their targets only through GitHub's rename redirects.
- **PyPI publishing** remained in orchestrator and pack-doctor.

## What was removed, replaced or retained

Outcomes as at the close, 18 December 2026.

| Repository | Change | Pull request | Hosted evidence | Outcome |
|---|---|---|---|---|
| spec-kitty-analyzer | Blacksmith → `ubuntu-24.04` (3 workflows); installers default to `open-kitty` | [#62](https://github.com/open-kitty/spec-kitty-analyzer/pull/62) | `ci` and `release readiness` green: the first runs to get a runner since the move | open at close: green, mergeable, awaiting the Captain. Until it merges, `main`'s scheduled `release readiness` still queues on Blacksmith |
| open-packs | Charter fetches (API, git, release jars, raw schemas) → `open-kitty/spec-kitty-charter` | [#415](https://github.com/open-kitty/open-packs/pull/415) | All checks green, including both required ones | merged 2026-12-17 by the Cloud Kitty Landers (rebase; `main` = `b678aa2`) |
| spec-kitty-orchestrator | PyPI + Blacksmith publishing → wheel, sdist and `SHA256SUMS` attached to the GitHub Release; README installs from the release | [#41](https://github.com/open-kitty/spec-kitty-orchestrator/pull/41) | Build green on `ubuntu-24.04`; attach not exercised (no release cut) | open at close: green, mergeable, awaiting the Captain |
| spec-kitty-charter | Docsite origin and edit links → `open-kitty`; client guide `curl` URLs fixed | [#789](https://github.com/open-kitty/spec-kitty-charter/pull/789) | All checks green, including required `gate` | merged 2026-12-17 (`eeaa02d`) after a merge of `main` resolved a conflict with #788; live canonical verified `open-kitty.github.io/spec-kitty-charter/` after deploy |
| doc-kitty | Example docsite origin → `open-kitty.github.io`, with link gate, build assertions, ToM-annex snapshot, MCP served-site lane and test expectations in lockstep | [#496](https://github.com/open-kitty/doc-kitty/pull/496) | All 9 checks green, including required `ci-ok` (two follow-up commits fixed stale test expectations) | merged 2026-12-17 (`006eba9`); live canonical verified `open-kitty.github.io/doc-kitty/` after deploy |
| spec-kitty-events (CS-2) | Pause workflow off `pull_request_target`; `suite` self-contained on `ubuntu-24.04` (Blacksmith, factory App and planning clone gone; canary retired); acceptance from `uv.lock`; Gradle cache and Core peer from the pin; docs, metadata and site canonical on `open-kitty` | #342 to #346 ([details](./events.md)) | `suite` ran `make test-full` green (run 49999217947); pause and resume exercised; acceptance green | all merged 2026-12-17: #342 (`a03a49b`), #343 (`a7353bc`), #344 (`e4c8e6d`), #345 (`b86c695`), #346 (`0c964ff`) |
| doc-kitty (follow-up) | Link gate: a same-origin URL outside the site's base is reported only when it names something the build emits, so a sibling project site on the shared `open-kitty.github.io` origin is no longer a false "base-less self-link". Found when charter#789 and charter#790 together turned charter's `main` docs build red; `main` was unblocked by SG-1's charter#795, which names the release index through `$SPEC_KITTY_INDEX` (docs build green again on `8739ebf`) | [#500](https://github.com/open-kitty/doc-kitty/pull/500) | All 9 checks green; new sibling cases fail on the old gate | open at close: green, awaiting the merge queue; reaches charter with the next toolkit release |
| pack-doctor | Oracle clone URL, PyPI → GitHub Release, metadata URLs, README install, GNU tar `--wildcards` bug in the version guard | not opened: no access | n/a | blocked |

**Retained by design:**

- **Core's read-service pin** still names `spec-kitty/spec-kitty-events`, the
  repository it was attested under. It resolves at the next pin bump.
- **SonarCloud** had already moved to the `open-kitty` organisation. Its
  project keys keep their `spec-kitty_` prefix, which is an identifier only.
- **Go module paths** in analyzer and pack-composer are identifiers, not
  downloads.
- **External dependencies stay on their upstream registries.** Third-party
  packages still resolve from PyPI, as `uv.lock` records.
- **Ordinary CI reporting**, which has live consumers: the `pr:pause-ci`
  label, and failure-tracking issues opened by nightly and scheduled
  workflows.

**Handed to other owners:**

- **Core's Events-12 dependency transition**, including the nightly warmup
  that resolves the newest Events release from PyPI, goes to Core's Lander.
- **Core's guards against the retired CI lane** go to GF-1.
- **Open Packs content** that still points at the retired planning
  repository goes to CS-3.

## Verdict lane retirement

The Captain's decision, as relayed: the former merge agent and the external
planning and coordination infrastructure are gone. Landers and operator
landings replace them. Their accommodations are retired wherever their
consumers no longer exist. No replacement App is added, no dormant
infrastructure is kept for hypothetical needs, and meaningful verification
and ordinary check results are kept.

Outside Core and Events, CS-1 searched for:

- `ci:green`/`ci:red` labels and verdict comments;
- `SK_CI_*` or factory-App credentials;
- clones of the planning repository;
- merge-agent hooks and the `ci-run`/`ci-post` scripts.

None of these is in any workflow, action or CI script. The only references
left are in Open Packs pack content, which went to CS-3.

**Core** is recorded by Operation Ghost Fleet, not repeated here:

- its historical record is
  [Operation Ghost Fleet](../operation-ghost-fleet-2026-12/README.md);
- Core's fleet verdict reporter is retired in
  [spec-kitty#8322](https://github.com/open-kitty/spec-kitty/pull/8322) (merged 2026-12-17, `bbc7c42`).
  It removes `fleet_verdict.py`, `fleet_main.py` and `stale_running_sweep.py`,
  and moves their GitHub client to `github_api.py`;
- Core's Blacksmith and `SK_CI_TOKEN` guards are retired in
  [spec-kitty#8325](https://github.com/open-kitty/spec-kitty/pull/8325) (merged).

**Events** (CS-2, [details](./events.md#verdict-lane-retirement)): `suite` now
runs `make test-full` from its own checkout and reports an ordinary check, with
no secret and no other repository. Removed:

- the planning-repository clone, `bin/ci-run.sh` and `bin/ci-post.sh`;
- the `[ci]` verdict comment and the `ci:green`/`ci:red` label automation;
- App token minting, the PR-lane canary, and the tests that asserted the lane.

The accepted risk D7 (the canary's App token) is marked retired.

## Distribution policy

Contributed by CS-3. The Captain decided this on 17 December 2026, as the
second point of a supplement to the commission.

**Policy.** Open Kitty distributes the packages it produces through its own
release channels. PyPI is not a publication destination, and not a required
distribution mechanism for internal packages, anywhere in the ecosystem. The
lasting guarantee is provider-neutral: every release is an artifact that is
identifiable, accessible, verifiable (checksums and provenance) and
consumable, and an automated release workflow publishes it.

GitHub is the current realisation, not a permanent constraint. Today that means
GitHub Releases assets with checksums, GitHub Packages where used, and the CLI
release index `https://open-kitty.github.io/spec-kitty/simple/`. The provider
is named only in operational context (ADRs, release workflows, runbooks and
install docs), never in reusable governance. External dependencies keep their
upstream registries (PyPI, Maven Central, npm); nothing is mirrored or
re-vendored. No new distribution abstraction or provider framework is
introduced.

**Rationale.** The CLI (Core ADR 2026-12-15-1) and spec-kitty-events (#339)
had already moved off PyPI, but governance text still required PyPI. A
provider-neutral guarantee keeps the rule stable if the provider changes, and
avoids replacing one unconditional provider requirement with another.

**Changes (CS-3):**

| Pull request | Change |
|---|---|
| [open-packs#416](https://github.com/open-kitty/open-packs/pull/416) | Provider-neutral pack wording; digests and manifests restamped |
| [open-packs#417](https://github.com/open-kitty/open-packs/pull/417) | Retired planning-repository defaults and the exe.dev caveat removed (part of the verdict-lane retirement) |
| [spec-kitty#8320](https://github.com/open-kitty/spec-kitty/pull/8320) | Core Charter 1.12.0: a provider-neutral distribution guarantee; Shared Package Boundaries reworded |
| [spec-kitty#8321](https://github.com/open-kitty/spec-kitty/pull/8321) | Release README, contributor guide, `AGENTS.md` and release checklist describe the GitHub Releases and release-index flow |
| [spec-kitty-events#347](https://github.com/open-kitty/spec-kitty-events/pull/347) | The Charter programme exception names the released-artifact rule |
| [spec-kitty-charter#790](https://github.com/open-kitty/spec-kitty-charter/pull/790) | Cloud-session setup installs the CLI from the release index |

All six had merged by the close. On the CI side, the publishing workflows of CS-1's orchestrator PR and the
blocked pack-doctor remediation realise the policy. A follow-up bumps Core's
internal-pack pin once open-packs#416, #417 and GF-1's open-packs PR have
merged.

**Routed elsewhere, not changed:**

- Core's `uv.lock` still resolves spec-kitty-events 11.5.0 from PyPI, and the
  nightly warmup reads PyPI. Both go to Core's Events-transition Lander.
- spec-kitty-tracker 0.5.2 resolves from PyPI. Its repository is outside
  `open-kitty` and could not be reached, so its status is uncertain. It goes
  to Operation Loose Ends.
- The release-protection expectations for the Events `pypi`/`testpypi`
  environments go to CS-2.
- Historical ADRs, migrations and changelogs that mention PyPI stay as
  history.

## Administrator actions

Settings no session could change, with their state at the close:

1. **Core `docs-index-regen`: resolved.** The run on 18 December 2026 (08:02
   UTC) succeeded after failing on every push since the move.
2. **Core `ci-shard-recapture`: still failing, with a new failure.** The
   scheduled run of 17 December 2026 gets past the push that the token's
   missing `workflow` scope used to refuse. It now fails at `gh pr create`.
   The cause was not determined. Check the token's pull-request permission,
   or the setting in item 3.
3. **doc-kitty, or organisation-wide: open.** Enable *Allow GitHub Actions to
   create and approve pull requests*. `adr-index` fails until then; its last
   run, on 16 December 2026, failed.
4. **open-packs: unverified.** Confirm that `PR_CREATION_TOKEN` exists. The
   charter bump path was not exercised during the operation.
5. **pack-doctor: open.** Access for whoever carries its remediation.
6. **Former-organisation Apps, secrets and labels: partly done.** The
   Captain ruled on 18 December 2026 that the Events administrative
   retirement goes ahead, and CS-2 carried it out
   ([details](./events.md#administrative-retirement-captains-ruling-of-2026-12-18)).
   - Done: the Events `from:ci` label is deleted.
   - Still for the Operator, because the session could not see them: delete
     `SK_CI_APP_ID` and `SK_CI_APP_PRIVATE_KEY` if they exist, and remove the
     `spec-kitty-factory-ci` App's grant.
   - Left for the Captain: the `ci:green` and `ci:red` labels.
   - Once analyzer #62 and orchestrator #41 merge, nothing in scope targets
     Blacksmith, and its App can be uninstalled if it was carried over.

Resolved during the operation: the Events release-protection audit. Its
expected file records the accepted sole-maintainer posture, and the hosted
run of 17 December 2026 on `main` passed (only warnings remain, for
attestations missing on old release candidates).

## Assessment

Each statement is labelled **observation** (seen in configuration, CI or a
live page), **interpretation** (what the observations mean), **hypothesis**
(believed, not shown) or **proposal** (a suggestion for someone else to
decide). None is a decision.

### Against the objective

- **Observation.** Ten of the twelve repositories can verify, build and, where
  they release, release without the former organisation's infrastructure.
  Their required checks run on GitHub-hosted runners, use only this
  organisation's credentials, and fetch from `open-kitty` addresses. The
  exceptions:
  - spec-kitty-analyzer: until #62 merges, `main` has no runner.
  - pack-doctor: not remediated; no access.
- **Observation.** No required check anywhere was left pending by a renamed
  or removed job, and no workflow depends on a private reusable workflow.
- **Interpretation.** The objective is met for the verification paths that
  gate merges. It is met for releases where a release has run since the move:
  Core, Events, Charter, Open Packs, doc-kitty and MCP. For orchestrator and
  pack-doctor it is met only on paper until a release is cut.
- **Observation.** The verdict lane is retired:
  - in Events, by CS-2;
  - in Core, by GF-1, in spec-kitty#8322 and #8325;
  - elsewhere it was absent from CI.

  No replacement App or dormant infrastructure was added.
- **Observation.** The distribution policy (CS-3) is recorded in Core's
  Charter and in Open Packs. The CLI, Events, Charter and doc-kitty already
  publish through GitHub. Orchestrator #41 moves the last CI publishing
  workflow in scope off PyPI.

### What the operation learned

- **Observation.** Most findings were not on the commission's list of
  suspects. They were:
  - a dead GitHub Pages origin (`spec-kitty.github.io`) still baked into three
    docsites;
  - secrets and token scopes that did not move with the repositories;
  - an organisation setting (Actions may not create pull requests) that
    differs from the former organisation.
- **Interpretation.** Moving repositories between organisations moves the
  code. It does not move the settings, secrets, Apps or published addresses
  the code assumes. The rename redirect hid every redirect-dependent fetch
  until a proxy that does not follow it exposed one.
- **Observation.** Two pull requests that were each green, charter#789 (the
  site origin) and charter#790 (a link to the CLI release index), turned
  charter's `main` red together. The doc-kitty link gate treated any URL on
  the site's own origin without the site's base as a broken self-link. Every
  Open Kitty site now shares `open-kitty.github.io`, so a sibling site
  qualified.
- **Interpretation.** The gate encoded an assumption that held for the former
  organisation, one site per origin, but not for an organisation's GitHub
  Pages. doc-kitty#500 removes the assumption rather than adding an allowlist.
  It keeps the guarantee, that a site's own links carry its base, and drops
  the proxy for it, that every same-origin URL belongs to the site.
- **Observation.** Configuration evidence was not enough: the doc-kitty
  change needed two follow-up commits for stale test expectations, found
  only by hosted CI. Secret presence could only be inferred from logs,
  because the proxy blocks those API paths.
- **Hypothesis.** Other copies of the former organisation's assumptions
  remain outside CI: product runtime defaults in Core (the PyPI upgrade probe
  and the default template repository), Go module paths, and pack content.
  They do not affect verification, build or release, and were left to their
  owners.

### Left open

- **Observation.** At the close:
  - three pull requests await the Captain: analyzer #62, orchestrator #41
    and doc-kitty #500;
  - pack-doctor waits on access;
  - administrator actions 2 to 6 above remain, wholly or in part.
- **Proposal.** Treat analyzer #62 as the priority merge: it is the only
  repository in scope whose `main` still has no CI.
- **Proposal.** Cut a release candidate of orchestrator after #41 merges, so
  the GitHub Release path is exercised once rather than first used for a real
  release.
- **Proposal.** When Core's read-service pin is next bumped, pass the
  `open-kitty` repository so it stops relying on the rename redirect, as
  `pins/README.md` already says.
