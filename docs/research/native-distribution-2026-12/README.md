---
okf_version: "0.2"
title: Native distribution of the Java services, and the macOS build
description: "Dropping the macOS native build and whether GraalVM native-image still fits the Charter and Events services: evidence, measurements and the Operator's relayed answers."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Hub
tags: [research, native-build, graalvm, macos, charter, events, core, distribution, ci, open-questions]
related:
  - research
  - research/native-distribution-2026-12/measurements
  - research/native-distribution-2026-12/squad-reports
  - plans/open-decisions
---

# Native distribution of the Java services, and the macOS build

*Research evidence, 18 December 2026. Architectural view: deployment
(physical) view of the services Core launches. Evidence and advice for a
decision that is [the Architect]'s; it decides nothing. Every statement is
labelled **observation**, **interpretation**, **hypothesis** or
**proposal**. Commissioned by the dispatcher of the lab of [the
Architect's delegate]; one research session and four subagents it
started, so not independent corroboration
([limits](#limits-and-independence)).*

**The question, as asked.** The Operator, 18 December 2026,
about 07:25 UTC, relayed by the dispatcher: *"Well, first I'd like to know
the trade-off of dropping explicit macOS support. We moved to Java to
ensure cross-compatibility across operating systems. Graal VM was selected
because it was supposed to be a reliable way to convert that JVM
implementation into a natively deployable distribution. If it turns out
that is not the case or cannot be done efficiently, maybe we should
reconsider the technology choice. [...] Not that we should reconsider
using Java for the service. We will lock in that tech choice for the time
being."*

**Read as.** Java is fixed. (a) What is gained and lost by dropping an
explicit macOS native build and check? (b) Is GraalVM native-image still
the right way to distribute the Java services natively, or does another
arrangement serve the purpose better?

This page extends Question 3 of
[Release build margin and the cold-cache rule](https://github.com/open-kitty/wayfinder/blob/6786fe10c48ec994717a3d5df29a4800b4afbd52/docs/research/release-build-margin-2026-12.md)
(Wayfinder #80, draft), which asks what macOS users keep if the macOS
build goes and what Core's `macos-arm64` pin would consume. It answers the
second part and tests that page's hypothesis; it does not restate its
Questions 1 and 2.

Companion pages: [measurements](./measurements.md) (method, raw numbers,
the harness) and [squad reports](./squad-reports.md) (the four lenses,
verbatim, with dispositions).

## Short answer

- **Interpretation.** "Dropping explicit macOS support" bundles three
  separable things: the **recurring macOS check** (nightly in Charter, on
  every service push to `main` in Events), the **macOS native release
  asset**, and **macOS as a supported platform**. macOS stays supported
  in every option below: Core already sends a host with no pinned native
  build to the jar. What changes is whether a Mac user needs Java 25, and
  how fast and how heavy the service is on their machine.
- **Observation.** No user depends on the macOS native binary today. At
  Core `09c76ee` the CLI launches no service on a user's machine: the read
  service is pinned for CI only, and the write and Charter services are
  not pinned. Whether Core adopts the Charter service at all is still open.
  The decision is therefore cheap to take now, and cheap to reverse.
- **Observation (measured here).** On linux-x64 the Charter service's
  native executable first answered in about **0.2 s at 150 MB RSS**. The
  jar on Java 25 took about **4.3 s at 300–345 MB**, against the 5 s target
  of Charter's NFR-001. The jar with a JDK 25 AOT cache took about
  **1.9 s at about 360 MB**.
- **Observation (measured here).** native-image peaked at **7.13 GB RSS**
  building the Charter service, under an 8g native-image heap. That is
  more than all the memory of the 7 GB macOS runner that builds it, and
  the cost policy rules out a larger runner. The macOS leg runs with a 4g
  heap, which was not measured. **Hypothesis:** the macOS release
  fragility comes from the runner, not from GraalVM. The same build took
  4 min 54 s of native-image time here, with 15 GB.
- **Observation (tested here).** native-image 25.0.2 could not build for
  another OS or architecture from linux-x64: all three `--target` builds
  of a Hello World failed. A macOS native binary needs macOS hardware.
- **Observation.** The Events write service has a **macOS-specific native
  code path**: an FFM downcall to `open` and `flock`, with Darwin constants
  and a variadic argument. Only a macOS native build and run exercises it.
- **Interpretation, on (b).** For the purposes stated in the ADRs (no JVM
  to install, fast start, one raw file per OS checked by a digest), GraalVM
  native-image is still the only mechanism examined that meets all of them.
  Every alternative gives up at least one. The open choice is less "GraalVM
  or not" than three narrower ones:
  - which purposes a Mac user is owed;
  - where a macOS binary is built;
  - how often it is checked.

## The Operator's answer (relayed)

> [!NOTE]
> **Where these words and their consequence are recorded.**
>
> - **The words.** The Operator's texts of 18 December 2026 on
>   distribution are kept verbatim, with times, in the source record
>   [Native distribution of the Java services: direction, as relayed](https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-direction-2026-12-18-native-distribution.md)
>   (pull request 86, draft). That record is the citation for every
>   quotation below. This page quotes from it and is not its home.
> - **The ecosystem-level guarantee.** It is proposed, not decided, as
>   [ADR-0010: A qualified JVM journey on every supported OS; native distribution optional](https://github.com/open-kitty/wayfinder/blob/main/docs/adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md)
>   (pull request 86).
> - **What the record adds.** It holds the Operator's later words, not
>   repeated here:
>   - Core "no longer installs, launches or manages Charter"; it consumes
>     an available endpoint;
>   - NFR-001's 5 s startup requirement is to be revisited;
>   - the jar-only Charter release is cut as rc.6.
>
>   The first of these weakens this page's start-time purpose (P2) for
>   Charter. It assumed a CLI-launched daemon (interpretation).

**First answer, relayed by the dispatcher.** The Operator
answered on 18 December 2026, at about 08:10 UTC, in the session of the
dispatcher of the lab of [the Architect's delegate]
(`session_01JuXv6cg26yznKQNC1qFdou`):

> "Option C for now, we can add it in once the ecosystem advances."

**The clarification.** The Operator gave it directly to the Events session
working on Events #353, at about 08:19–08:20 UTC. That session relayed it
verbatim to the dispatcher, and the dispatcher relayed it here. It is not
taken from a source record.

> Clarifying Option C:
> For the present architectural transition, native macOS GraalVM distribution is not a release requirement. This should apply to both Charter and Events services wherever a supported Java/JAR installation provides the required functionality.
> A release may proceed without a native macOS executable when the documented alternative consumer journey has been adequately qualified.
> Do not confuse the absence of a particular distribution format with the absence of platform support.
> We are currently replacing substantial parts of the ecosystem's implementation. Our priorities are correct domain allocation, functional capabilities, integration and consumer usability.
> Do not invest additional engineering effort in native macOS runners, native signing, notarisation or native-build timeout optimisation solely to maintain distribution symmetry.
> Preserve useful existing material where proportionate. Revisit native distribution when actual consumer demand, deployment constraints, operational costs or ecosystem maturity justify the investment.
> No fixed release milestone or arbitrary cost threshold is required. Record the decision and its rationale rather than introducing another decision framework.
> Qualify the supported JAR journey and proceed.

**The revised direction for Charter.** The Operator revised the direction
for Charter in the dispatcher's session at about 09:10 UTC, 18 December
2026. The dispatcher relayed it here; it is not taken from a source record.
The elisions are the dispatcher's.

> "Retire the GraalVM native-image build and associated native release machinery across all platforms, rather than merely excluding macOS. The JVM distribution is sufficient for our current intended consumer journeys. Qualify those journeys and document the Java prerequisite. … Retain the native distribution research in Wayfinder as architectural knowledge. We may revisit native compilation when demonstrated consumer needs or deployment constraints justify the investment. Do not introduce alternative packaging machinery using jlink, AOT caches, bundled runtimes or compatibility layers. … The objective is a useful, reliable, releasable Charter service. Native compilation is not an objective in itself."

> "Preserve the research, retire the machinery."

**Scope.** Which direction governs which service:

- **This revision applies to Charter.** For the Charter service it goes
  beyond option C, to option E without jlink: the jar on a user-supplied
  Java on every platform. It also rules out options D and F, and the
  jlink and AOT-cache forms measured on this page.
- **The Events services are governed by the option C clarification
  above:** the macOS native asset is dropped, and the other native targets
  are kept. That holds unless the Operator extends this revision to them.

**Consequences for Charter (interpretation).**

- **For users.** On every host, the Charter service starts as the jar and
  needs Java 25. The measured first answer is 4.1–4.6 s at 300–345 MB, on
  linux-x64.
- **For P1, P2 and P5.** For Charter they are given up on every OS. P3
  and P4 hold, because a jar is one pinned file. P2 is still met under
  NFR-001's 5 s, but with a margin of under 1 s on the hardware measured.
- **For the release-margin record.** Questions 1 and 2 of #80 lose their
  Charter native subject. Question 2's cache rule still applies to the jar
  build.
- **For Core.** No code change is needed: a pin with only a `jvm` asset
  selects the jar on every host (`service_hosts.py:52–58`). The companion
  wheel's platform wheels would carry no Charter binary.
- **For the records.** Charter's own records are its repository's to
  amend, and are not changed here: ADR-0046 decisions 4 and 5, ADR-0060,
  and the ADR-0079 timeout decision.

**A correction to the first version of this section.** It read "for now"
as an *interim* decision. The dispatcher has said that this was its
misreading. The clarification describes a standing position for the
present transition, with stated conditions for revisiting and no
milestone.

**Status.** This page records the Operator's answer and approves nothing
([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
The records that fix each release's asset set belong to their
repositories and are not changed here: Charter ADR-0046 decisions 4, 5 and
7, and Events ADR-0003.

**What it answers among the [constraint questions](#constraint-questions-for-the-operator).**
This is interpretation, against the quoted text:

- **Question 1 (the Mac guarantee): answered.** For the present
  transition, a native macOS executable is not a release requirement. A
  Mac user may run the jar on a supported Java. This applies to both
  Charter and Events. For Charter, the revised direction goes further: no
  native build on any platform.
- **Question 2 (what "costly" means): answered in substance.** "No fixed
  ... arbitrary cost threshold is required."
  - Native distribution is revisited when demand, deployment constraints,
    operational costs or maturity justify it.
  - No further effort goes into native macOS runners or native-build
    timeout optimisation solely for distribution symmetry.
- **Question 3 (may a release publish without a target): answered, yes.**
  The condition is that "the documented alternative consumer journey has
  been adequately qualified".
- **Question 4 (the Events lock run natively on macOS): moot.** The
  decision covers the Events services, so no macOS native write service
  ships. On macOS the lock runs through the JVM's FFM path, which
  `lock-interop` already tests on macOS (interpretation).
- **Question 5 (when to revisit): answered.** Native distribution is
  revisited on actual consumer demand, deployment constraints, operational
  costs or ecosystem maturity, with no fixed milestone.
- **Question 6 (signing and notarisation): moot.** No further effort goes
  into "native signing, notarisation" for distribution symmetry. Intel
  Macs are unchanged; they already run the jar.

**What it leaves to do (interpretation).** This lists the work the text
names; none of it is done here.

- **"Qualify the supported JAR journey".** Each repository qualifies the
  jar on macOS, so that a release can proceed without the native asset.
- **Consumer evidence that bears on that qualification.** It is on this
  page:
  - a measured jar start of 4.1–4.6 s against NFR-001's 5 s, on linux-x64;
  - Core's `SERVICE_UNSUPPORTED_PLATFORM` remedy, the only guidance a Mac
    user without Java 25 receives;
  - the consumer lens's findings on keg-only Homebrew JDKs and on
    `JAVA_HOME` ([squad reports](./squad-reports.md#a-macos-operator-installing-spec-kitty)).
- **None of this has been run on a Mac.**

**What it implies for Question 3 of #80**
([at `6786fe1`](https://github.com/open-kitty/wayfinder/blob/6786fe10c48ec994717a3d5df29a4800b4afbd52/docs/research/release-build-margin-2026-12.md);
not edited here). This is interpretation.

- **What macOS users keep:** the jar on a supported Java, which is
  ADR-0046's existing fallback and the first of #80's candidates. It is a
  supported platform with a different distribution format.
- **What Core's pin consumes:** with no `macos-arm64` asset, the jar. This
  takes no Core code change ([above](#what-core-would-have-to-change-answers-80-question-3-second-part)).
- **Who decides:** the guarantee is [the Architect]'s to decide, and the
  Operator's answer is recorded above, as relayed. No approval is
  recorded under ADR-0001. Whether one is needed remains #80's open
  point.
- **#80's Question 1 for macOS:** by #80's own note, the release-margin
  question becomes moot for macOS for as long as no macOS native build is
  a release requirement. It still applies to the other targets.

## What native distribution is for

Purposes, with the record that states each. Mechanisms are judged against
these below.

| # | Purpose | Stated in | Status |
|---|---|---|---|
| P1 | **No Java on the user's machine** on the supported targets | Charter ADR-0046 context and Consequences; Events ADR-0003 drivers ("native first", citing Core ADR 2026-10-22-1 D-5) | Stated |
| P2 | **Fast start for a CLI-started loopback daemon**: about 50–200 ms native against 1–2 s for a JVM | Charter ADR-0046 context; Charter ADR-0011 | Stated, now weaker: Charter ADR-0086 leaves the service's lifecycle to the deployer, and the write service is reused per git common dir and idles out at 1800 s |
| P3 | **One raw executable per OS**, one SHA-256, re-hashed before exec | Charter ADR-0046 decision 4 ("raw files, not archives: core runs them directly"); Core `resolution.py` | Stated |
| P4 | **Integrity and provenance**: pins, `SHA256SUMS`, attestations | Charter ADR-0046 decision 6; Core `pins/README.md` | Stated; independent of native (a jar is pinned the same way) |
| P5 | **Low idle memory** with several daemons per user | Not stated in any record found | **Unstated**: raised by the squad's opposed lens; measured here |

**Interpretation.** P4 does not depend on native-image. P2 is the reason
the ADRs give most prominence, and is the weakest for a daemon reused across
commands. P1, and the unstated P5, carry the case for native.

## Evidence

### Today's arrangement (observation)

- **Charter.** Four native targets plus a jar, released on `service-v*`
  ([ADR-0046 at `1c208ed`](https://github.com/open-kitty/spec-kitty-charter/blob/1c208edbab7efbe3bfae4f0cf88ae122b4347569/docs/adr/0046-service-release-line-and-native-packaging.md)).
  - Built nightly on `main` and per release, no longer per pull request
    ([ADR-0060](https://github.com/open-kitty/spec-kitty-charter/blob/1c208edbab7efbe3bfae4f0cf88ae122b4347569/docs/adr/0060-native-build-runs-nightly-and-per-release.md)).
  - An Intel Mac already runs the jar and needs Java 25 (ADR-0046
    decision 5).
  - "Unsigned binaries... Code signing is a later decision" (ADR-0046
    Risks).
- **Charter's macOS leg.** It runs on `macos-15` with 7 GB:
  - heaps of 4g and 1g;
  - "It still swaps at 4g; a larger runner is not an option";
  - a 60-minute limit
  ([`service-native.yml` at `1c208ed`](https://github.com/open-kitty/spec-kitty-charter/blob/1c208edbab7efbe3bfae4f0cf88ae122b4347569/.github/workflows/service-native.yml),
  lines 103–130 and 245–251).

  Cold runs took 32 to 53 minutes in December, and `service-v0.1.0-rc.5`
  passed 60 (Wayfinder #80, at `6786fe1`).
- **Events.** Two deployables, the read service `mission-status-api` and
  the write service `command-cli`, each with four native targets and a jar
  ([Events ADR-0003 at `7193f17`](https://github.com/open-kitty/spec-kitty-events/blob/7193f17b5679bf9b225f8bd3f107d992d215cf5f/docs/adr/0003-gradle-build-and-service-release-line.md)).
  - A pull request builds native on linux-x64 only. Every push to `main`
    under the service paths, every manual run and every release builds all
    four targets. The workflow says "macOS slots are scarce" (the Operator's
    ruling of 2026-12-17, #341;
    [`service.yml`](https://github.com/open-kitty/spec-kitty-events/blob/7193f17b5679bf9b225f8bd3f107d992d215cf5f/.github/workflows/service.yml),
    lines 124–143).
  - The native jobs have 90-minute limits (lines 284 and 420).
  - The jlink alternative was rejected only by citing Core's "native
    first" (ADR-0003, considered option 3).
- **Core** at
  [`09c76ee`](https://github.com/open-kitty/spec-kitty/tree/09c76ee62fd73a47fa2deb025557d4dc146c1af2).
  - **Pins.** Only `read-service` is pinned, "for CI conformance only: the
    CLI never launches it". The write and Charter services are "not pinned
    yet" (`pins/README.md`, lines 35–40).
  - **Launcher.** `ServiceLauncher.ensure` has no production caller. Its
    only use is `service stop` (`src/specify_cli/cli/commands/service.py:294`;
    found by the squad, confirmed by the session).
  - **Host selection.** `select_build` returns the pinned native build for
    the host, else the pinned jar (`src/kernel/service_hosts.py`, lines
    52–58). The jar needs a Java 25+ runtime. Without one the user gets
    `SERVICE_UNSUPPORTED_PLATFORM` with the remedy to install Java 25
    (`src/specify_cli/services/resolution.py`, lines 199–204 and 234–237).
  - **Companion wheel.** The builder makes a platform wheel only "per
    native target that has at least one pinned companion"
    (`scripts/build_services_wheel.py`, lines 6 and 217). Hosts without one
    get the binary-free fallback wheel.
  - **No macOS handling.** No quarantine, `xattr`, `codesign` or Gatekeeper
    handling was found in Core's `src/`.
- **Whether Core adopts the Charter service.** It is undecided until a
  stable release, by the Architect's decision B of 14 December, as relayed
  in
  [Operation Parallax](https://github.com/open-kitty/wayfinder/blob/714e029fc705bdb545a37c29de41b19d987288ca/docs/research/operation-parallax-2026-12/synthesis.md)
  (lines 940–950, "not verified" there).

### What Core would have to change (answers #80 Question 3, second part)

- **Observation.** Nothing in code, for "no macOS native". A pin without
  `macos-arm64` sends an Apple Silicon Mac down the path an Intel Mac takes
  today. The jar runs if Java 25+ is found; otherwise a refusal names the
  remedy. The macOS companion wheel simply is not built.
- **Observation.** A jlink runtime image would need real change:
  - **Core** would need a new asset kind, archive extraction and a digest
    model for a directory tree rather than one file re-hashed before exec.
  - **Records** would need amendments to Charter ADR-0046 decision 4, Events
    ADR-0003's asset table and Core ADR 2026-10-29-1's wheel contents.
- **Hypothesis.** Core's documentation and remedies would need the macOS
  Java requirement stated plainly. The squad's consumer lens found the
  companion README's "fetches on first use" misleading for Intel Macs
  already. Not verified line by line by the session.

### Building a macOS binary elsewhere (tests #80's hypothesis)

**Observation.** Oracle GraalVM 25.0.2 on linux-x64 (`native-image
25.0.2 2026-01-20`) tried to build a one-class Hello World with `--target`
set to each of three foreign platforms. All three failed:

- **`darwin-aarch64`:** a builder crash (`ForeignFunctionsFeature ... ClassCastException`);
- **`windows-amd64`:** `Substitution target ... WinNTFileSystem_BuildTime is not loaded`;
- **`linux-aarch64`:** the same crash as `darwin-aarch64`.

The same build for the host succeeded in 38.6 s. #80's hypothesis holds for
this version: a native macOS executable cannot be built on Linux.
**External knowledge, high confidence:** GraalVM documents no cross-OS
compilation. The tested distribution is Oracle GraalVM, not the GraalVM CE
the workflows use; the two share the builder.

### The macOS-specific native path in Events

- **Observation.** The write service's ledger lock calls `open`, `flock`
  and `close` through FFM.
  - It has separate Darwin constants (`MACOS`: `O_NOFOLLOW` 0x100,
    `EWOULDBLOCK` 35).
  - `open` is called as variadic (`firstVariadicArg(2)`).
  - Both are in
    [`FlockLedgerLock.java`](https://github.com/open-kitty/spec-kitty-events/blob/7193f17b5679bf9b225f8bd3f107d992d215cf5f/service/event-log/src/main/java/org/speckitty/missionstatus/adapter/out/ledger/FlockLedgerLock.java),
    lines 39–58, and the downcall is registered in `command-cli`'s
    `reachability-metadata.json`.
- **External knowledge, high confidence.** Apple's arm64 calling convention
  passes variadic arguments differently from Linux aarch64. So the native
  downcall stub for `open` differs on macOS arm64.
- **Observation.** `NativeSmokeTest` performs "a real FFM-locked Mission
  write against the built native binary" and checks that the lock file
  exists (`service/command-cli/src/test/java/org/speckitty/commandcli/nativesmoke/NativeSmokeTest.java`,
  lines 21 and 71). It runs wherever the native leg runs, so on macOS on
  every service push to `main` and every release.
- **Observation.** The interoperability test against Python's `flock`
  (`lock-interop`) runs on the JVM only, on macOS too (`service.yml`,
  lines 506–580). The spike says of native: "This is not tested here"
  ([`lock-interop-spike.md`](https://github.com/open-kitty/spec-kitty-events/blob/7193f17b5679bf9b225f8bd3f107d992d215cf5f/docs/architecture/services/lock-interop-spike.md),
  line 90).
- **Interpretation.**
  - **Events:** shipping a macOS native write service without any macOS
    native build-and-run would ship a lock path that differs by ABI and has
    never been run. The lock is the write service's mutual-exclusion
    guarantee with the CLI.
  - **Charter:** no FFM was found under its `service/`, and its native-only
    risks (reachability hints) are not OS-specific. So a macOS-specific
    defect is less likely there, though not excluded.

### Measurements (observation)

The Charter service at `1c208ed`, built here, was timed from process start
to the first `200` on `GET /api/v1/info`. Five runs each, linux-x64, 4 vCPU
and 15 GB, uncontended. Method, raw runs and caveats are in
[measurements](./measurements.md).

| Arrangement | First answer | Idle RSS | What is shipped |
|---|---|---|---|
| GraalVM native executable | **177–208 ms** | **150 MB** | 136.4 MB raw file; 52.9 MB zip-deflated |
| Jar on a user's Java 25 (Temurin 25.0.5) | 4.1–4.6 s | 303–344 MB | 32.5 MB jar, plus the user's JDK |
| Extracted jar on Java 25 | 3.5–4.0 s | 284–298 MB | Same, unpacked |
| Extracted jar with a JDK 25 AOT cache | 1.7–2.1 s | 351–363 MB | Plus an 80 MB cache, valid only for the exact JVM build that trained it |
| jlink runtime (13 modules) + jar | 3.2–4.0 s | 322–333 MB | 65 MB runtime; 70 MB `.tgz` with the app |
| jlink runtime + jar + AOT cache | 1.9–2.7 s | 357–360 MB | 89 MB `.tgz` |

| Build | Wall time | Peak RSS |
|---|---|---|
| `:deployable:nativeCompile`, 8 GB native-image heap, 4 vCPU and 15 GB, warm dependencies | 9 min 25 s in total; native-image 4 min 54 s | **7.13 GB** |
| For comparison, `macos-arm64` on `macos-15` (7 GB), from Charter's workflow and #80 | native-image 19–37 min; job 32–53 min cold | swaps at 4g |

- **Interpretation.** On this machine the jar is within 1 s of NFR-001's
  5 s, and a smaller laptop or a cold disk could exceed it. An AOT cache
  halves the time, but it can only be shipped with a runtime it was trained
  on, which means a jlink image. It must also be trained on the target OS,
  though that is a run of seconds, not a 35-minute build.
- **Interpretation.** Native uses about half the memory of the JVM forms.
  A user with a write-service daemon per repository and a Charter daemon
  per worktree feels that.
- **Observation, a side finding.** Charter's native executable alone is
  about 53 MB compressed. Core's companion wheel guard fails above 95 MB
  and warns above 60 MB per platform wheel, and that wheel is to carry the
  write service as well (Core ADR 2026-10-29-1, companion-wheel amendment,
  "Size"). **Hypothesis:** both together may approach or pass the warning.
  The write service's size was not measured.

### CI cost (observation and external knowledge)

- **Observation.** All three repositories are public: an anonymous clone
  through the session's git proxy succeeded.
- **External knowledge, medium confidence, not verified for this
  organisation's plan.** Standard GitHub-hosted runners, macOS included,
  are free for public repositories. Larger runners are billed even for
  public repositories. Concurrency is capped per organisation, and macOS is
  the scarcest.
- **Interpretation.** If that holds, "very costly" is not mainly dollars.
  It is the following, and a larger runner would turn free minutes into a
  paid line:
  - scarce macOS slots shared across Charter, Events and Core (Core runs
    macOS acceptance legs nightly);
  - release wall-clock time;
  - the attention a flaky release leg costs.

  This is why the cost lens's dollar estimates are not repeated as
  findings ([squad reports](./squad-reports.md#ci-cost-and-release-reliability)).

## Options against the purposes

Proposal-free comparison; ✔ met, ✘ not met, ◐ partly.

| Option | P1 no JVM on Mac | P2 Mac start | P5 Mac memory | P3 one raw file | Events macOS lock checked natively | macOS CI load | Release blocked by macOS variance | Core change |
|---|---|---|---|---|---|---|---|---|
| **A. Today**: native ×4; macOS nightly (Charter) or per main push (Events), and per release | ✔ | ✔ ~0.2 s | ✔ | ✔ | ✔ | High | **Yes** (rc.5) | None |
| **B. macOS native at release only** (and on demand) | ✔ | ✔ | ✔ | ✔ | ✔ at release | Low | Yes, and the only macOS run is the tag's | None |
| **C. Drop macOS native**: Linux and Windows native, Mac runs the jar | ✘ needs Java 25 | ✘ ~4 s (linux-x64) | ✘ | ✔ (jar) | n/a (not shipped) | None | No | None in code; docs and remedies |
| **D. Linux and Windows native, Mac gets a jlink image (+AOT cache)** | ✔ | ◐ ~2 s | ✘ | ✘ archive | n/a, but the JVM path differs | A short macOS training run, or none | No | Yes: an archive asset kind, a tree digest, ADR amendments |
| **E. No native anywhere** (jlink per OS, or the jar) | ✔ jlink / ✘ jar | ◐ / ✘ | ✘ | ✘ / ✔ | n/a | Low | No | Yes for jlink |
| **F. Keep A or B on a better macOS runner** (larger hosted, self-hosted Apple Silicon, third party) | ✔ | ✔ | ✔ | ✔ | ✔ | Moves to paid or owned capacity | **Hypothesis:** much less, by removing the swap | None |
| **G. Release best-effort on macOS**: a red macOS leg publishes without the macOS asset; Core falls back to the jar | ✔ when green, ✘ when red | ✔ / ✘ | ✔ / ✘ | ✔ | ✔ when built | As A or B | No | None; ADR-0046 decisions 4 and 7 forbid it today |

Notes on the table:

- **C and D (interpretation).** For Events, if the macOS native write
  service is not shipped, its macOS native lock path stops mattering. The
  JVM's FFM path then carries the lock, and `lock-interop` already tests it
  on macOS.
- **B and A (adjudicated divergence).** The pro-native lens judged B to
  keep "most of the guarantee". The cost lens judged B less reliable than
  A, because the one cold, high-variance run becomes the tag's.
  - **Interpretation:** both hold. B keeps the *product* guarantee and
    worsens the *release* guarantee, unless the variance is removed (F) or
    a release may publish without macOS (G).
  - **Observation:** Charter's procedure already runs the native build
    before tagging (ADR-0060 Consequences). B in Charter would mean that
    manual pre-tag run plus the release run.
- **Startup times (observation).** P2's times are this sandbox's linux-x64
  figures. macOS figures were not measured.

## The trade-off of dropping macOS native (C), stated plainly

**Gained (observation unless marked):**

- No macOS native-image build in Charter or Events. That removes the leg
  that blocked rc.5 and the scarcest runner from routine CI.
- Releases no longer depend on swap-driven variance on a 7 GB runner.
- *Interpretation:* nothing macOS-specific is left to maintain in the
  native configuration.
- No Core code change: the jar fallback exists.

**Lost:**

- **Every Mac user would have to install Java 25** before any service
  runs. *External knowledge, medium confidence:* most developer Macs have
  no Java 25; 17 and 21 are the common installs.
- The service would start about 20 times more slowly, and use about twice
  the memory, on the platform that is plausibly the largest developer
  desktop group (hypothesis; no user data found).
- An Apple Silicon Mac would get a *worse* arrangement than a Linux arm64
  laptop, although the language was chosen for parity across OSes.
- **Interpretation:** Java was chosen for portability. The jar delivers
  that, but P1 does not.

## Is GraalVM still the right mechanism? (b)

- **Interpretation.** Measured against P1, P2, P3 and P5, native-image
  is still the best fit. Its reliability problem in this ecosystem is the
  macOS runner's memory, not the technology.
  - On Linux the same build took under 5 minutes of native-image time.
  - The ADRs record no failing Linux or Windows release leg.
- **Interpretation.** Its real costs are these:
  - reachability hints maintained by hand;
  - native-only failures that surface late (ADR-0060);
  - one build per OS, with no cross-compilation (tested above);
  - a large raw binary of 136 MB.
- **Interpretation.** The strongest alternative is a jlink runtime with an
  AOT cache. It meets P1 and roughly halves the JVM start, but:
  - it gives up P3 and P5;
  - it would need Core's asset model changed;
  - it still needs the target OS once, to train the cache.

  Cross-OS jlink also needs the target JDK's `jmods`. The Temurin 25.0.5
  JDK here had none (JEP 493 linking from the run-time image), so this
  depends on the vendor's build.
- **Hypothesis.** Events ADR-0003 rejected jlink only by citing "native
  first". If the Operator's constraint is now macOS capacity, a weighed
  comparison of jlink against native would be new information, not a
  repeat.

## Challenge to the brief

- **"Dropping macOS support" is not on the table in any option.** The
  choices are about the check, the asset and the runner. Each has
  different consequences, so it helps to name which one is meant.
- **"GraalVM ... supposed to be a reliable way" (interpretation).** The
  evidence does not show GraalVM to be unreliable. It shows a native-image
  build that needs about 7 GB peak running on a runner that has 7 GB in
  total. Reconsidering the technology to fix a capacity decision would put
  a mechanism change in place of the constraint question.
- **Timing (interpretation).** No user runs a native service today. There
  is room to decide the guarantee (P1 for Macs) first, and the mechanism
  when Core first pins the write or Charter service.

## Constraint questions for the Operator

These are framed as constraints, not patches. Ownership is suggested, not
decided.

1. **The Mac guarantee.** Must a macOS user be able to run Spec Kitty's
   services without installing Java?
   - If **yes**: C is out, and the choice is among A, B, D and F.
   - If **no**: C is the cheapest path, and the cost is borne by every Mac
     user at first use.
   - *Owner, suggested:* the Architect, as an ecosystem guarantee.
   - *Consequence:* it settles #80 Question 3.
2. **What "costly" means.** Is it dollars, scarce macOS slots, release
   wall-clock or attention?
   - If dollars on public repositories are near zero, the cost is
     capacity, and F (a larger runner, at a price) or B (fewer runs) are
     the levers.
   - If capacity must stay at zero, D or C.
   - *Owner:* the Operator.
3. **May a release publish without one target?** This is G, against
   Charter ADR-0046 decisions 4 and 7 and Events ADR-0003. It trades a
   blocked release for a release in which Macs fall back to the jar.
4. **The Events lock on macOS.** If a macOS native write service ships,
   must its FFM lock be run natively on macOS before release, as
   `NativeSmokeTest` does today? And should the interop test against
   Python's `flock` also run on the native binary?
   - *Owner:* the Events maintainers, under the Operator.
5. **When.** Decide now, or when Core first pins a service that the CLI
   launches?
6. **Signing (raised by the consumer lens).** If macOS native stays, is
   Developer ID signing and notarisation a prerequisite for managed Macs?
   - *External knowledge, medium confidence:* an ad-hoc-signed binary can
     be allowlisted under MDM only by hash, and the hash changes with
     every release.
   - Signing would add a further macOS-only step.

## Proposals (for the Operator to accept, change or reject)

These are proposals, not decisions.

1. **Answer question 1 first.** The mechanism follows from it.
2. **If the answer is "yes, no Java on a Mac":**
   - keep GraalVM native for macOS;
   - drop the nightly or per-push macOS legs in both repositories, keeping
     the per-release and on-demand runs (B);
   - fix the variance at its cause, either with a runner that has room for
     the 7 GB peak (F, priced) or by accepting G.
3. **If the answer is "no":** take C, and amend Charter ADR-0046 and Events
   ADR-0003 to say plainly that macOS runs the jar and needs Java 25. Core
   needs no code change.
4. **Either way, commission one measurement:** the same timings on Apple
   Silicon. Every startup and memory figure here is linux-x64.

## Squad dispositions

The four lenses, their findings and the disposition of each are in
[squad reports](./squad-reports.md#dispositions). In brief:

- **Pro-native lens.** Its central finding, the Events macOS FFM path, is
  confirmed. "Nothing tests it today" is corrected: `NativeSmokeTest`
  drives a locked write natively; only the interop with Python is
  JVM-only.
- **Opposed lens.** The following are confirmed:
  - no Core code change for C;
  - jlink's cost to Core;
  - jlink was never weighed on its merits;
  - memory is a point in native's favour.

  "Startup does not justify native" is qualified: the measured jar start
  is 4.1–4.6 s against a 5 s target, not 1–3 s.
- **Consumer lens.** "Nothing bites today" is confirmed. Its Rosetta, TLS
  and MDM findings concern Core's existing option, A. They are recorded
  but not checked against an actual Mac.
- **Cost lens.** The public-repository point is confirmed. Its dollar
  figures and Events' push frequency are hypotheses. Its judgement on
  release-only builds is adjudicated above.

## Limits and independence

- **Not independent.** One session commissioned, wrote and adjudicated
  this. The four lenses were subagents it started, briefed from the same
  starting points.
- **No macOS hardware.** Nothing was run on macOS. All timings are for
  linux-x64 on a 4 vCPU and 15 GB sandbox, with one build, five runs per
  arrangement and Oracle GraalVM, not CE.
- **Charter only.** The Events services were not built or timed.
- **Not reached.** GitHub's API and release assets were not reachable for
  Charter, Events or Core from this session, so:
  - Charter #800, #801 and #802 and the 18 December ADR-0079 amendment are
    cited through Wayfinder #80 at `6786fe1`, not read first-hand;
  - CI run histories, organisation plan and billing were not read.
- **Relayed sources.** The Operator's words are relayed by the dispatcher,
  not taken from a source record. Decision B is relayed through Parallax.
- **No CI or release workflow was run** on any repository, and nothing was
  changed in Charter, Events or Core.

## Traceability

- **Op.** `01MA40JGSV57HSQFSJ9SKZRXSZ` (profile `researcher-robbie`),
  record in `kitty-ops/`.
- **Revisions read:**
  - Charter `1c208edbab7efbe3bfae4f0cf88ae122b4347569`;
  - Events `7193f17b5679bf9b225f8bd3f107d992d215cf5f`;
  - Core `09c76ee62fd73a47fa2deb025557d4dc146c1af2`;
  - Wayfinder `714e029` (`main`) and `6786fe1` (#80).
