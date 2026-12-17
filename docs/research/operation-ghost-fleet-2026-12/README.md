---
okf_version: "0.2"
title: Operation Ghost Fleet, December 2026
description: "Historical research: the unattended agent fleet (SkyKitty, KittyFleet, FleetKitty) that worked Core's tracker in September to November 2026, what the record shows of it, and how it was retired from Core on 17 December 2026."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Hub
tags: [research, core, experiment, agent-fleet, historical-record]
related:
  - research
  - plans/research-programme
---

# Operation Ghost Fleet, December 2026

Evidence from the retirement of the agent fleet from Core, commissioned by the
Architect on 17 December 2026 and carried out by one session (GF-1) under a
dispatching session. Evidence, not architecture or decision. Written for the
experiments register of Emerging Patterns & Experiments
([research programme](../../plans/research-programme.md#emerging-patterns--experiments)).

The three kinds of statement below are kept apart: what the repository and
tracker record (**observed**), the Architect's account (**assessment**), and
what this record can corroborate (**corroboration**).

## The experiment

The former organisation ran unattended agent runners continuously in an
externally hosted, containerised cluster, called SkyKitty, KittyFleet or
FleetKitty. Daily batch prompts started chains of automated work: filing
issues, implementing, verifying, running CI, reviewing and landing. The fleet
coordinated through GitHub labels: an issue admission queue (`status:ready`,
`status:claimed` as a lease), a PR lane (`ready-for-squad`, `squad:*`,
`needs:implementer`), a CI verdict mirror (`ci:green` / `ci:red`), lifecycle
stages (`stage:*`) and opt-in queues (`build-kitty:*`). A human working an
issue marked it `taken-by-human` to keep fleet runners off it. A CI workflow
(`CI Fleet Verdict`) posted an exact-head `[ci]` comment for the fleet to read,
and fed failures on `main` into the fleet's P0 intake. The dispatcher, groom,
review and merge roles and their scripts lived in a separate planning
repository (`EXPERIMENTAL-spec-kitty-planning`), whose `PROGRAM.md` the Core
charter still named as the binding PR process on 17 December 2026.

## Observed

From `open-kitty/spec-kitty` at `7e575877` and its tracker, read on
17 December 2026:

- The fleet's GitHub App account (`exe-dev-github-integration`) authored 121
  pull requests and 209 issues; the 113 merged pull requests were created
  between 2026-09-08 and 2026-09-21. Many of the issues are follow-ups titled as squad findings.
- 102 pull requests carried `ready-for-squad` (after 2026-10-19 also used by
  people as a "finished" marker, so it does not separate fleet work); 224 issues carried `status:claimed`; 262 issues and 237 pull
  requests carried `taken-by-human`.
- The fleet was declared switched off on 2026-10-19 (charter amendment; #6503
  pruned the label taxonomy and deleted the PR-lane labels). The `CI Fleet
  Verdict` workflow last ran on 2026-09-26 and was deleted on 2026-12-15.
- Fleet activity is recorded after 2026-10-19: a CI-queue runbook of 2026-11-01 naming "an
  external contributor fleet" that rebased and force-pushed dozens of open
  pull requests on every move of `main`, an Accepted ADR of the same date
  making "the external fleet stops pushing to queued PRs" an operator
  prerequisite, and #7266 ("Fleet PR hygiene", 2026-11-06). The record does
  not reconcile these with the 2026-10-19 date.
- On 17 December 2026 Core still held: a page describing the fleet's roles,
  fleet sections in the contributing and issue-tracker guides (including a
  note that its labels "would be recreated if the fleet is reactivated"), three
  reporter scripts with about 2,500 lines of code and tests and no workflow to
  run them, one live CI script importing the reporter's GitHub client, and
  six labels whose only defined purpose was fleet coordination. The internal
  doctrine pack (source in `open-packs`) still told sessions to claim issues
  with `status:claimed` and `taken-by-human` and to label finished PRs
  `ready-for-squad`.

## The Architect's assessment

The Architect's assessment, preserved as experiential evidence: several hundred
pull requests were merged through the fleet, and the experiment contributed
substantially to low-quality code and architectural liabilities in Core. It is
not presented here as an independently established causal finding.

## Corroboration

- **Volume.** The bot-authored count (113 merged) is a lower bound. Fleet
  output pushed under personal accounts cannot be separated by author in the
  tracker, so the record neither confirms nor contradicts "several hundred".
- **Quality.** This record did not measure code quality or attribute
  liabilities to fleet-authored changes. Other investigations of Core in
  December 2026 (for example [Operation Native Kitty](../operation-native-kitty-2026-12/README.md)
  and [Operation Pawl and Claw](../pawl-and-claw-2026-12/README.md)) describe
  the state of Core, not who caused it. The causal claim is uncorroborated.
- **Residue.** Corroborated directly: the fleet left operational residue in
  Core's documentation, CI scripts, labels, charter and doctrine pack that
  outlived its switch-off by about two months, and some of it (labels as
  claim tokens) had been reframed as "human workflow state" rather than
  removed.

## Candidate observations for the register

Candidates only, not patterns:

- **Coordination by label outlives its coordinator.** Labels that encoded a
  machine's queue were reinterpreted as human conventions instead of being
  retired, and doctrine kept prescribing them.
- **Switch-off is not retirement.** Turning the runners off removed the
  behaviour but left the descriptions, provisioning notes ("recreated if
  reactivated") and dead code. These were removed later as a separate step.

## The retirement in Core

Carried out on 17 December 2026. The state of each pull request below is a
report as of that date, not a current fact.

| Change | Where |
|---|---|
| Reporter scripts removed (`fleet_verdict.py`, `fleet_main.py`, `stale_running_sweep.py`); the one live caller keeps a small GitHub client | [spec-kitty#8322](https://github.com/open-kitty/spec-kitty/pull/8322) |
| Fleet documentation removed; the tracker guide records ownership by assignee | [spec-kitty#8323](https://github.com/open-kitty/spec-kitty/pull/8323) |
| Charter 1.13.0: fleet link, `ready-for-squad` and `PROGRAM.md` removed; the enforcement statement corrected | [spec-kitty#8324](https://github.com/open-kitty/spec-kitty/pull/8324) |
| Guards against the retired Blacksmith CI producer removed | [spec-kitty#8325](https://github.com/open-kitty/spec-kitty/pull/8325) |
| Internal doctrine pack stops prescribing the fleet's labels | [open-packs#418](https://github.com/open-kitty/open-packs/pull/418) |
| Labels deleted: `build-kitty:enabled`, `build-kitty:cli-20261012`, `stage:accepted`, `stage:implemented`, `stage:verified`, `stage:merged` | Core repository labels, 17 December 2026 |
| Labels to delete after the doctrine change and Core's pin bump: `ready-for-squad`, `status:claimed`, `taken-by-human` | Pending |
