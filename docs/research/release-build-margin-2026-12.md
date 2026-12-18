---
okf_version: "0.2"
title: Release build margin and the cold-cache rule
description: "Open questions from Charter's rc.5 native build timeout (PR #800): timeout margin, whether cache-off is a proxy, and what macOS users keep if the macOS build goes."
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

*Research evidence, 18 December 2026. Three open questions from the Charter
repository, and the operator's answer to a fourth. It decides nothing and
proposes no decision. It was written by the session that fixed the build
(Charter PR #800), so it is not an independent reading.*

## Why this record exists

Charter's `service-v0.1.0-rc.5` release was blocked: the `macos-arm64` native
build hit its 60-minute limit on the release tag. Charter PR #800 removed the
cause it found: memory competition between Gradle's own JVMs and native-image
on the 7 GB runner. Charter ADR-0079 now carries the measured numbers. The
investigation raised questions that are not Charter's alone to settle, and on
which Wayfinder is silent. The investigation found no Wayfinder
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

## The runner constraint: the operator's answer

- **Observation.** A comment in Charter's native workflow states "a larger
  runner is not an option"
  ([`service-native.yml` at `8739ebf`](https://github.com/open-kitty/spec-kitty-charter/blob/8739ebf9a3ff62f3ab84818cce483cdb4cdca9dd/.github/workflows/service-native.yml),
  line 251). No Charter ADR, charter text or development page states it, and
  neither does any Wayfinder record. The repository's history is grafted, so
  its origin could not be traced from the repository.
- **Answer.** The operator (the Captain) answered on 18 December 2026, at about
  07:20 UTC, in the dispatcher's session. It is relayed to this session by the
  dispatcher, not recorded in a Wayfinder source record:

  > "The macOS runner was limited in terms of resources to save on CI
  > execution costs. That said, I am slowly moving away from the idea of
  > maintaining a dedicated macOS check. It is very costly."

- **Interpretation.** The runner size is a cost decision, and the operator
  owns it. The workflow comment records the decision without its reason.
- **Observation (direction, not decision).** The second sentence states a
  direction: "slowly moving away" from a dedicated macOS check. It has not
  been decided. It bears on two open Charter follow-ups from the same work:
  #801 (measure a larger macOS native-image heap) and #802 (the cold contract
  phase on macOS). Whether they stay worth doing is the operator's call, and
  this page does not change their standing.

## Question 3: if the dedicated macOS build goes, what do macOS users keep?

*Open question.*

- **Observation.** Charter ADR-0046 releases the service "native per OS with
  the jar as fallback". `macos-arm64` is one of the four native targets that
  Core's pin names, and "every other host takes the jar"
  ([ADR-0046 at `8739ebf`](https://github.com/open-kitty/spec-kitty-charter/blob/8739ebf9a3ff62f3ab84818cce483cdb4cdca9dd/docs/adr/0046-service-release-line-and-native-packaging.md),
  lines 2 and 133).
- **Observation.** The release builds each native target on its own platform's
  runner (same file, line 248): one runner per target, plus one for the jar.
- **Hypothesis.** A native macOS executable cannot simply be built on another
  platform instead, because GraalVM native-image builds for the platform it
  runs on. This was not checked for this page.

Unanswered:

- If the dedicated macOS check or the native macOS build is dropped, what
  guarantee do macOS users of the Charter service keep? Candidates include
  the jar on a JVM (ADR-0046's existing fallback), a native binary built some
  other way, or none.
- What would Core's pin, which names `macos-arm64`, consume then?
- Who decides: the operator as owner of CI cost, the Architect as owner of
  the ecosystem's guarantees, or both?

**Consequence for Question 1 (interpretation).** If the native macOS build is
dropped, the margin question may become moot for macOS, which is the target
that came closest to the limit. It would still apply to the other targets
and to any release build with a timeout.

## Limits

- **Not independent.** One session wrote this. The Charter investigation behind
  it used in-session subagents, so its research squad and reviews were not
  independent of it either.
- **Few runs.** The run times come from GitHub Actions logs; three after-runs
  are a measurement, not a distribution.
- **No external check.** GitHub's larger-runner offerings and costs were not
  checked.
- **Relayed answer.** The operator's answer is relayed through the dispatcher's
  session, not recorded in a source record. It is quoted as the dispatcher
  relayed it.
