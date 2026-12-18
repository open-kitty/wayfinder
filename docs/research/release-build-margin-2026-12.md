---
okf_version: "0.2"
title: Release build margin and the cold-cache rule
description: "Two open questions and one observation from Charter's native build timing out on its service-v0.1.0-rc.5 tag (Charter PR #800, 18 December 2026): what margin a release build must hold against its timeout, whether 'Gradle cache off' states the guarantee or a proxy for it, and an unrecorded runner constraint. Questions, not decisions."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, release, native-build, ci, open-questions]
related:
  - research
  - plans/open-decisions
---

# Release build margin and the cold-cache rule

*Research evidence, 18 December 2026. Two open questions and one observation
from the Charter repository. It decides nothing and proposes no decision. It
was written by the session that fixed the build (Charter PR #800), so it is not
an independent reading.*

## Why this record exists

Charter's `service-v0.1.0-rc.5` release was blocked: the `macos-arm64` native
build hit its 60-minute limit on the release tag. Charter PR #800 removed the
cause it found: memory competition between Gradle's own JVMs and native-image
on the 7 GB runner. Charter ADR-0079 now carries the measured numbers. Three
questions came out of the investigation that are not Charter's alone to
settle, and on which Wayfinder is silent. The investigation found no Wayfinder
ADR, research page or plan on build topology, runners, cache rules or release
timeouts.

## What happened (observation)

All evidence is from `open-kitty/spec-kitty-charter`.

- **The limit's basis.** Charter ADR-0079 decision 7 sets 60 minutes for a
  native build. Its basis was one cold `macos-arm64` run of 35 minutes,
  against 26.5 warm
  ([ADR-0079 at `8739ebf`](https://github.com/open-kitty/spec-kitty-charter/blob/8739ebf9a3ff62f3ab84818cce483cdb4cdca9dd/docs/adr/0079-dependencies-resolve-through-a-maven-central-mirror.md),
  lines 83–84).
- **Cold runs drifted towards the limit.** In December 2026, cold runs of
  that job took 32 to 53 minutes. On the rc.5 tag it passed 60 (run
  50099188384).
- **No code change explains it.** The same configuration took 18 to 37
  minutes of native-image time across November and December.
- **A rehearsal passed, the release did not.** A cold rehearsal on 16 December
  passed in 33.5 minutes (run 49904549254). The release failed the next day.
- **After the fix,** three cold runs took 35, 39 and 40 minutes (runs
  50224183694, 50228966012, 50234432563), recorded in the
  [ADR-0079 amendment of 18 December at `c43eced`](https://github.com/open-kitty/spec-kitty-charter/blob/c43eced41138964a3c7dead74dbf6ff49402fda0/docs/adr/0079-dependencies-resolve-through-a-maven-central-mirror.md)
  (PR #800, unmerged when this was written).
- **The amendment's own caveat.** It says three runs do not bound the spread,
  so the margin is recorded, not proven. Two follow-ups remain open: Charter
  #801 (native-image heap) and #802 (contract phase).

## Question 1: what margin must a release build hold against its timeout?

*Open question.*

- **Observation.** The 60-minute limit was set from a single cold measurement.
  Nothing recorded what share of it the build may use, or how many runs
  establish that.
- **Observation.** On GitHub-hosted runners, one configuration varied about
  twofold from run to run. One passing rehearsal did not predict the release.
- **Interpretation.** Whether a release completes is then a matter of
  run-to-run variance. Raising a timeout moves the limit without answering
  the question.

Unanswered:

- Should a release build hold a stated margin against its timeout?
- How is that margin established: a number of cold runs, a percentile, a
  recurring measurement?
- Who owns it: the component, or an ecosystem release practice?

## Question 2: is "Gradle cache off" the guarantee, or a proxy for it?

*Open question.*

- **Observation.** Charter's release workflows build with the Gradle cache off
  "for reproducibility"
  ([ADR-0079 at `8739ebf`](https://github.com/open-kitty/spec-kitty-charter/blob/8739ebf9a3ff62f3ab84818cce483cdb4cdca9dd/docs/adr/0079-dependencies-resolve-through-a-maven-central-mirror.md),
  line 48). That sentence is context, not one of the ADR's numbered
  decisions.
- **Observation.** The amendment of 12 December exempted the GraalVM archive
  cache from that rule, because every hit is checked against the archive's
  pinned SHA-256 (same file, lines 146–151). The same amendment keeps the
  Gradle cache off.
- **Interpretation.** The exemption suggests that the property protected is
  that every release input is either built from the tagged commit in the
  release run, or verified against a pin. "Cache off" would then be one way
  to get that, not the property itself.
- **Hypothesis.** Stated that way, the property would also allow outputs
  built earlier in the same release run and passed between jobs by checksum.
  That changes which build topologies are open: for example, one Linux job
  doing the platform-neutral work for the four native targets. Charter's
  Windows job already receives a contract bundle built on Linux, checked by
  its SHA-256.

Unanswered:

- Which property should a release build guarantee?
- Should it be stated as the property rather than as the mechanism?
- At what level: Charter, or the ecosystem's release practice?

## Observation: a runner constraint without a recorded source

- **Observation.** A comment in Charter's native workflow states "a larger
  runner is not an option"
  ([`service-native.yml` at `8739ebf`](https://github.com/open-kitty/spec-kitty-charter/blob/8739ebf9a3ff62f3ab84818cce483cdb4cdca9dd/.github/workflows/service-native.yml),
  line 251).
- **Observation.** No Charter ADR, charter text or development page states it,
  and neither does any Wayfinder record. The repository's history is grafted,
  so the comment's origin cannot be traced.
- **Observation.** Charter ADR-0046 lists "a runner stops being available" as
  a revisit trigger, so runner choice is expected to change over time
  ([ADR-0046 at `8739ebf`](https://github.com/open-kitty/spec-kitty-charter/blob/8739ebf9a3ff62f3ab84818cce483cdb4cdca9dd/docs/adr/0046-service-release-line-and-native-packaging.md),
  line 293).
- **Interpretation.** As recorded, the constraint is an assumption, not a
  decision. A larger macOS runner is the other structural lever if native-image
  cannot be given enough memory on the current one (Charter #801). The
  question of who decides runner cost and availability was put to the Captain
  on 18 December 2026 through the dispatcher. This page records only the gap.

## Limits

- **Not independent.** One session wrote this. The Charter investigation behind
  it used in-session subagents, so its research squad and reviews were not
  independent of it either.
- **Few runs.** The run times come from GitHub Actions logs; three after-runs
  are a measurement, not a distribution.
- **No external check.** GitHub's larger-runner offerings and costs were not
  checked.
