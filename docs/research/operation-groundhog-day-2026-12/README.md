---
okf_version: "0.2"
title: "Operation Groundhog Day: reusable engineering environments"
description: "Would reusable environments, caches or a build image speed up delivery? Measured in six repositories and one cloud session. Advice: repair the cloud setup script; build no image."
doc_status: draft
updated: 2026-12-30T00:00:00Z
type: Context
kind: Reference
tags: [research, ci, cloud-sessions, caching, containers, environments]
related:
  - research
---

# Operation Groundhog Day: reusable engineering environments

*Research evidence and advice, 30 December 2026. It decides nothing. Part of the
advice was carried out the same day: see [what followed](#what-followed).*

*Corrected on 30 December: the first version called network failures in CI rare
and recommended a mirror script that had passed by luck. Both are fixed below.*

## Conclusion

**Advice:** do not build a shared image. Repair the cloud setup script, and
stop CI from depending on Maven Central directly.

| | GitHub CI | Cloud agent sessions |
| --- | --- | --- |
| Main cost | Waiting for a runner, then the tests; runs broken by Maven Central | Failures caused by an incomplete environment |
| Provisioning | About 5% of runner time; caches work | About 40 seconds, once per snapshot |
| Shared image | Slower than what it would replace | Cannot be used as the base |
| Do next | Use the Maven mirror, with retries, in Events and Core; then fetch less Git history | Three repairs to the setup script |

The smallest useful increment is [below](#recommended-increment). It needs one
edit to one environment setting and a matching correction to Core's guide.

## What was measured

- **CI:** the job and step times of 2,499 jobs in the most recent runs of each
  workflow (up to 25, and 81 for Core's result collection), in six
  repositories, from 26 to 30 December. Logs of about 450 jobs, 172 of them
  failed, were searched for cache results and causes.
- **Cloud:** one session on 30 December, on the `spec-kitty` environment.
- **Earlier work reused:** Core's
  [CI speed investigation](https://github.com/open-kitty/spec-kitty/blob/d0b26e11d4967ff021b8d3f00cfa2b877a154227/docs/reports/ci-speed-investigation-2026-12-29.md)
  and its
  [follow-up](https://github.com/open-kitty/spec-kitty/blob/d0b26e11d4967ff021b8d3f00cfa2b877a154227/docs/reports/ci-follow-up-directions-2026-12-30.md).

## 1. Provisioning costs and recurring failures

### GitHub CI

| Repository | Jobs | Runner time | Provisioning | Checkout | Waiting for a runner |
| --- | --- | --- | --- | --- | --- |
| Core | 1,163 | 2,165 min | 152 min (7%) | 311 min (14%) | 1,861 min |
| Charter | 582 | 3,639 min | 110 min (3%) | 14 min | 3,480 min |
| Events | 288 | 1,203 min | 69 min (6%) | 14 min | 1,171 min |
| Doc Kitty | 259 | 577 min | 58 min (10%) | 10 min | 934 min |
| Open Packs | 162 | 234 min | 11 min (5%) | 4 min | 901 min |
| Wayfinder | 45 | 54 min | 24 min (44%) | 2 min | 140 min |
| **Total** | **2,499** | **7,872 min** | **424 min (5%)** | **355 min (5%)** | **8,487 min** |

"Provisioning" is installing tools and dependencies, restoring caches and
starting containers. Downloads inside a test or Gradle step count as work, so
the figure is a minimum.

- **Waiting outweighs provisioning about twenty to one.** Jobs across the
  repositories level off at 20 running at once. That matches the
  [limit GitHub publishes for its Free plan](https://docs.github.com/en/actions/reference/limits);
  the organisation's actual plan was not checked. Every repository draws on the same limit.
- **The wait has eased since Core's test fixes landed.** From 23:30 UTC on
  29 December the median wait was 3 seconds in Core, against 298 before. That
  was a quiet night, so a busy day still has to confirm it.
- **Core's largest fixed cost is Git.** A checkout with full history takes
  about 26 seconds, against 2 to 4 in most other repositories. Twenty-five
  workflow steps ask for full history.

### Cloud sessions

The setup script ran in about 40 seconds. Three faults were reproduced:

| Fault | Cause | Effect |
| --- | --- | --- |
| Service binaries missing | The script runs `make sync-packs && make sync-services`. Core removed `sync-packs`, so the second command never runs, and the script hides the error | `SERVICE_BINARY_MISSING` in tests |
| Events does not build | The mirror script leaves Gradle's plugin portal first. The portal redirects to Maven Central, which answers 429 (too many requests) | A fresh session cannot run the Events build |
| Core's environment is out of date | The snapshot keeps `.venv`, while the checkout is refreshed. Core's lock file had changed since the snapshot | Three packages had to be replaced on first use |

A fourth fault is not in the script. **`uv lock` fails with a 401.** It asks for
the headers of a wheel on GitHub (a HEAD request) and is refused, while a
normal download of the same file works. `uv sync --frozen` therefore works.
This is why one pull request edited `uv.lock` by hand. Whether the refusal
comes from GitHub or from the session's proxy was not established.

### Failures caused by the network

The first count covered 172 recent failed jobs and missed runs that were re-run
until they passed. A wider search covered 3,795 failed runs since 2 October,
plus 76 that passed only after a re-run.

| Source | Runs broken | Detail |
| --- | --- | --- |
| Maven Central | **28** | 18 in Events, 8 in Core, 2 in Charter, from 15 November to 30 December. 32 of the 33 failed jobs got a 429, one a 403 |
| Ubuntu and Microsoft package servers | 18 | 11 of them in one outage on 11 November |
| GitHub downloads | a few | Release files and one raw file |
| PyPI and npm | none found | See the limits of this count below |

- **Events suffers most.** Of its 28 runs that passed only on a re-run, nine
  had first failed on Maven Central (a separate count from the 28 above).
- **Core's eight failures ask for the same file,** the version list of
  Cucumber's `query` library. Two Cucumber formatters declare it as a version
  range, so Gradle asks for the list again when its cached copy is stale.
- **Charter's build already names the mirror.**
- **This is an undercount.** For Core, only part of the failed jobs in test and
  gate steps were read. Lists of passed runs are capped by GitHub, and a retry
  that succeeded inside a job leaves no failure. Slow downloads were not counted.

- **Nightly failures are mostly something else.** Of the last 14 nightly runs,
  11 were red. A search of their acceptance and service jobs found a network
  error in one.

## 2. Current caching

**CI caches work, and some of them hardly matter.**

- **Core, Python:** 77 of 80 test jobs restored the `uv` cache. Preparing the
  environment took 5 seconds with the cache and 5 seconds without it.
- **Charter and Events, Gradle:** caches are restored on pull requests and
  saved only from `main`. Restoring takes 5 to 6 seconds. Release builds use no
  cache. This is a sound trust boundary and should stay.
- **Service binaries:** fetching and checking all of Core's pinned services
  took 8 seconds cold in the cloud session, and 0.3 seconds warm (225 MB).

**Missed opportunities, largest first:**

1. **Full Git history in Core.** Several jobs only compare changed files.
2. **Core's Windows job** installs with `pip` in 84 seconds. It is the slowest
   installation measured. `uv` might do better there; this was not tested.
3. **The Maven mirror** is built into Charter, but not into Events or Core's
   `acceptance-jvm`. Both still depend on Maven Central directly.
4. **Wayfinder** installs its documentation toolkit and a browser on each run,
   about 21 and 25 seconds. The total is small.

GitHub's cache listing could not be read from this session, so total cache
size and evictions are unknown.

## 3. Alternatives compared

| Alternative | GitHub CI | Cloud sessions |
| --- | --- | --- |
| Correct existing caches | Little left to gain | **Yes:** repair the setup script |
| Reuse stable toolchains | Already so: Java and Python come with the runner | Already so: Java 25 is in the snapshot |
| Shared build image | **No:** see section 4 | Not possible as the base |
| Caches that persist between sessions | GitHub's cache already does this | The snapshot does this, for about two days |
| Published service binaries | In use, pinned and verified | In use once the script is repaired |
| Shared repository proxy | Not warranted yet: try Google's public mirror with retries first | Same |
| Execution on Catlena (Project LANTERN) | Never as a runner for these public repositories | A useful way to test before pushing, not a provisioning fix |

- **Proxy.** It would need hosting, access control and upkeep, and it would
  become one more thing that can fail.
- **Catlena.** Public pull requests could run foreign code on a machine
  registered as a runner. Core's follow-up report suggests one script for
  local runs instead. Its hardware is not known here.

## 4. Evidence on a shared image

**Against it in CI.** The repositories already run jobs in a large image, so the
cost is known. The Playwright image is 949 MB compressed:

| Job | Time to start its containers |
| --- | --- |
| Doc Kitty, accessibility and PDF | 22 and 26 s |
| Charter and Events documentation, with a second container | 37 and 42 s |

Provisioning takes a median of 6 seconds in a Core job, 7 in Charter and 9 in
Events. An image with Python, Java, Node and dependencies would probably be of
similar size; none was built to check. At 22 seconds per job, Core's
1,163 jobs would spend about 426 minutes fetching it, to save at most 152.
GitHub's hosted runners start clean, so the image is fetched every time.

It would not help with checkout or with waiting.

**Against it in cloud sessions.** Anthropic's documentation says that
["replacing the base image entirely isn't supported yet"](https://code.claude.com/docs/en/claude-code-on-the-web).
The setup script is the supported route. Its result is
[saved as a filesystem snapshot](https://code.claude.com/docs/en/cloud-environments)
and reused for roughly two days. The snapshot already does what an image would
do, without a registry or a release process.

**One image for both is therefore not available.** What the two can share is the
pins: lock files, the Java release and the service pins, which both already read.

**Where images do fit.** Keep the Playwright and PlantUML containers. They
supply a browser and a server that are awkward to install, and they are pinned.

**What would change this conclusion:** support for custom base images in cloud
sessions, runners that keep images between jobs, or a toolchain that takes
minutes to install.

## Recommended increment

### Cloud sessions: repair the setup script

1. **Fetch the services.** Remove `make sync-packs`, and keep the steps
   independent so that one failure cannot hide the next.
2. **Use a mirror script that works for Events.** Put the mirror first, leave
   Spring's plugin descriptors to the portal, and retry refused downloads.
3. **Refresh the environment in each session.** Run
   `uv sync --frozen --all-extras` before testing. When nothing changed it takes
   well under a second. This is an instruction, not a new mechanism.

The same outdated command is in Core's
[cloud environment guide](https://github.com/open-kitty/spec-kitty/blob/e9ec52eeff/docs/development/how-to/cloud-environment-setup.md)
(lines 202 to 206 and 299), so correct both together.

**The mirror change was tested on Events.** Maven Central refused 2 of 6 plain
requests from this session, so one passing build proves little:

| Mirror script | Result |
| --- | --- |
| The environment's current one | Fails after 31 s: 429 from Maven Central |
| The one in Charter's cloud guide | Fails: Events pins the portal's copy of a plugin descriptor, and the mirror's copy differs |
| Mirror first, all plugin descriptors from the portal | Built once, then failed twice on a 429: the portal redirects to Maven Central |
| Mirror first, only Spring's descriptors from the portal | Three of three cold builds were configured, with **no request to Maven Central** |
| The same, leaving alone a build that names the mirror itself, with five tries | Cold builds of Events and Charter were configured, again with no request to Maven Central. **Approved and saved** |

The change to Charter's documented script is one filter on the mirror, plus retries:

```groovy
def m = repos.maven {
    url = mirror; name = 'CentralMirror'
    content { excludeModuleByRegex('(io\\.spring|org\\.springframework).*', '.*\\.gradle\\.plugin') }
}
```

The tries are two lines in `~/.gradle/gradle.properties`. The property is
`max.tentatives`: Gradle ignores `max.retries`, which an earlier version of this
record and of the script used.

```properties
systemProp.org.gradle.internal.repository.max.tentatives=5
systemProp.org.gradle.internal.repository.initial.backoff=2000
```

**Optional: also download the Events dependencies in the setup script.** The
same build step took 97 seconds cold and 28 warm, and a warm session then
compiled with no network at all. It adds about 1 GB to the snapshot. Setup must stay under roughly five
minutes to be saved, so measure the total first. Do not add Charter's compile
step: it had not finished after about five minutes here.

### GitHub CI: two small, separate changes

1. **Use the Maven mirror in Events and in Core's `acceptance-jvm`, with
   retries,** as
   [Charter's ADR-0079](https://github.com/open-kitty/spec-kitty-charter/blob/b4d475cf81/docs/adr/0079-dependencies-resolve-through-a-maven-central-mirror.md)
   did. Keep strict checksum verification, and expect the Spring descriptor
   difference above ([Events 482](https://github.com/open-kitty/spec-kitty-events/pull/482)
   trusts its two hashes with `also-trust`). Pinning Cucumber's `query` library to one version removes
   the request that fails in Core: tested, from 72 requests to Maven Central to
   none.
2. **Fetch history without old file contents in Core's comparison jobs**
   (`filter: blob:none`). Start with the shard matrix, the Packs change check, the
   prose scan and the diff-cover job. In this session a clone took 14 seconds
   that way against 27 in full. The first of these jobs holds up all test
   shards. Leave the test shards alone at first: some read old commits and
   would download the missing contents one request at a time.

**Expected gain.** The mirror addresses the largest cause of network failures
found here. The history filter is modest: the four comparison jobs spend about 35 minutes of the
2,165 on checkout, so halving that saves about 1% of Core's runner time. The
useful part is the shorter wait before tests start, about 10 seconds or more.

### Not recommended now

- a shared image, a repository proxy or a caching service;
- more caching of Python packages;
- larger or additional runners, until a busy day shows that waiting is still a
  problem. If it is, the 20-job limit is the constraint to look at first.

## What followed

On 30 December the Operator approved the repaired setup script for one cloud
environment, first-hand in the session that wrote this record
(`session_01E5wJUBcHShrHxgYit7PEmw`; confirmed to the Custodian Lab lander the
same day), and these changes were merged:

| Change | Where |
| --- | --- |
| Maven mirror first, five tries, Cucumber's `query` library pinned | [Core 8728](https://github.com/open-kitty/spec-kitty/pull/8728), [Events 482](https://github.com/open-kitty/spec-kitty-events/pull/482) |
| Cloud guide corrected | [Core 8729](https://github.com/open-kitty/spec-kitty/pull/8729) |
| First Core nightly with them: every acceptance job passed | [CI Nightly run 52733785805](https://github.com/open-kitty/spec-kitty/actions/runs/52733785805), 30 December, at `fa27c0be93`. One green run, not yet a trend |

**Not proven yet:**

- **Events:** a release build without a cache. The next release tag is the first.
- **Cloud:** a fresh session on the repaired setup script.

**Recommended, not yet put to its owners:** the core team's SpecKitty
environment stores its own copy of the guide's script, and would need the same
change in that environment's settings.

The lighter Git fetch for Core was not taken up.

## Trust boundaries

| Requirement | How it is kept |
| --- | --- |
| Intended source revision | The checkout is refreshed per session and per job; only tools and dependencies are reused |
| Declared versions and integrity | Lock files, Gradle checksums and service digests are checked again on use |
| Current guidance | The snapshot must not carry copies of governance. The setup script writes an orientation block into the user-level instructions today; that copy can be out of date by up to two days |
| Isolation | Each session and each hosted job has its own machine |
| Untrusted contributions | Pull requests read `main`'s Gradle cache and cannot write to it; releases use no Gradle cache |
| Credentials | None belong in the script or on disk, because files written during setup are kept |

## Limits, risks and upkeep

- **The sample is recent and uneven.** Up to 25 runs per workflow is about a
  day for Core and longer for others. Core's fixes landed inside the sample.
- **Waiting time is approximate.** It is the difference between a job's
  creation and its start, as GitHub reports them.
- **Step names decided the categories,** so some steps may be misplaced.
- **Cloud results come from one session.** Most build timings are single runs. The
  429s depend on shared addresses and may not occur every time.
- **The repaired script ran as a whole** in a clean home folder (exit 0, 15 s),
  with Java and the CLI already installed. No fresh session has used it yet.
- **The final mirror version was tested up to configuring the Events build,**
  not compiling it. The Events tests were not run.
- **The history filter was not tested on a GitHub runner.**
- **The sessions working on releases and landings were not consulted,** to
  leave the critical path alone. The CI session's published reports were used.
- **Upkeep.** The setup script stays a hand-maintained setting outside version
  control, with a copy in Core's guide. That is how it drifted. Whoever removes
  a `make` target that it uses must change both.
- **The mirror adds a dependency on Google.** Checksums protect the content, not
  the availability.

## Evidence

Revisions read: Core `e9ec52eeff`, Events `4fd4024d56`, Charter `b4d475cf81`. Example runs:

| Observation | Where |
| --- | --- |
| Maven Central 429 in Core's nightly | [`CI Nightly` run 52703397571](https://github.com/open-kitty/spec-kitty/actions/runs/52703397571) of 30 December, 07:29 UTC, job "Acceptance BDD @wip" (163108019737) |
| Diagram check stopped by a 429 | [Charter's `Docs cleanliness` run 52605137946](https://github.com/open-kitty/spec-kitty-charter/actions/runs/52605137946) of 29 December, 20:16 UTC |
| `uv.lock` edited by hand after the 401 | [Core pull request 8714](https://github.com/open-kitty/spec-kitty/pull/8714) |
| Mirror and cache settings | `settings.gradle.kts` in Events and Charter; `acceptance-jvm/build.gradle` in Core |
