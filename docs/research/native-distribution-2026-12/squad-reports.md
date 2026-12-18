---
okf_version: "0.2"
title: "Native distribution: squad reports and dispositions"
description: "The four lenses of the adversarial squad (keep native everywhere; drop native or macOS; a macOS operator; CI cost) verbatim, and the disposition of each finding after first-hand checks."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, native-build, graalvm, macos, adversarial-squad]
related:
  - research/native-distribution-2026-12
---

# Native distribution: squad reports and dispositions

*Research evidence, 18 December 2026, for
[Native distribution of the Java services](./README.md). Architectural
view: deployment view. The research session ran a squad
(`procedure:adversarial-squad-deployment`) of four read-only subagents.
Each was told to load a profile, given the same starting points, and
asked for findings labelled observation, interpretation or hypothesis,
together with the limits of its lens. They are not independent of the
session that started them. Their reports follow as returned, after the
dispositions.*

## Dispositions

Each disposition is confirmed (checked first-hand by the session),
corrected, qualified, or recorded (not checked).

| Lens | Finding | Disposition |
|---|---|---|
| Keep native | The Events write service's FFM `open`/`flock` downcall has Darwin constants and a variadic argument, so it is a macOS-arm64-specific native path | **Confirmed**: `FlockLedgerLock.java` at Events `7193f17`, lines 42 and 56; the reachability metadata registers it |
| Keep native | "Nothing tests it today" (`lock-interop-spike.md:90`) | **Corrected**: `NativeSmokeTest` performs a real FFM-locked write against the built native binary on every native leg (lines 21 and 71). The interop test with Python's `flock` runs on the JVM only |
| Keep native | `ServiceLauncher.ensure` has no production caller | **Confirmed**: no `.ensure(` call in Core `src/` at `09c76ee` |
| Keep native | Latency is a weak argument; no JVM on the machine is the strong one | **Qualified**: the measured jar start is 4.1–4.6 s against NFR-001's 5 s, not 1–2 s. Latency is weaker than P1 but not negligible. See [measurements](./measurements.md) |
| Keep native | Charter has no FFM, so a macOS-specific defect is unlikely there | **Confirmed** that no `java.lang.foreign` or `Linker` code is under Charter `service/`; "unlikely" stays an interpretation |
| Keep native | native-image cannot cross-compile | **Confirmed** for Oracle GraalVM 25.0.2 by test ([measurements](./measurements.md#cross-target-builds)) |
| Drop native | Without `macos-arm64` in a pin, Core falls back to the jar with no code change | **Confirmed**: `service_hosts.py:52–58`; the companion wheel builder skips absent targets (`build_services_wheel.py:6,217`) |
| Drop native | jlink was rejected only by citing "native first" | **Confirmed**: Events ADR-0003, considered option 3 |
| Drop native | A Spring JVM start of 1–3 s meets 5 s | **Corrected**: 4.1–4.6 s measured on 4 vCPU; 1.7–2.1 s with an AOT cache |
| Drop native | Native wins on idle memory | **Confirmed**: 150 MB against 300–360 MB |
| Drop native | jlink is not cheaper for Core and weakens single-file pinning | **Confirmed** by reading Core's resolution (a single file, re-hashed before exec) |
| Drop native | Make the macOS leg best-effort at release | Kept as option G, which ADR-0046 decisions 4 and 7 forbid today; put to the operator |
| Drop native | jlink can build foreign-OS images on Linux | **Qualified**: only with the target JDK's `jmods`; the Temurin 25.0.5 here has none (JEP 493) |
| macOS operator | No Mac user runs a service today | **Confirmed** (pins, launcher) |
| macOS operator | No Intel-macOS target; Rosetta Python is classed as Intel | Intel: **confirmed** (`HOST_TARGETS`). Rosetta: **recorded**, external knowledge, not tested on a Mac |
| macOS operator | TLS inspection, MDM binary authorisation and the accidental de-quarantine by `shutil.copyfile` | **Recorded**, not tested; they concern option A as it stands, not the choice between options |
| macOS operator | Signing and notarisation as a prerequisite for enterprise Macs | Put to the operator as constraint question 6 |
| CI cost | The repositories are public, so standard runners cost $0 and the cost is slots and time | Public: **confirmed** (anonymous clone). Pricing: **recorded**, external knowledge |
| CI cost | Dollar estimates, Events' push frequency, non-macOS leg times | **Recorded as hypotheses**; not used as findings |
| CI cost | Release-only macOS builds are less reliable than today's | **Adjudicated** against the keep-native lens: both hold. Release-only builds keep the product guarantee and worsen the release guarantee unless the variance is fixed ([hub](./README.md#options-against-the-purposes)) |
| CI cost | The variance comes from a 7 GB runner swapping | **Supported** by measurement: a native-image peak RSS of 7.13 GB for this build |

## Keep GraalVM native on every OS

Profile `architect-alphonso`.

> ## Lens: the strongest honest case FOR keeping GraalVM native executables on every OS, macOS arm64 included
>
> **Profile and guidance.** I loaded `architect-alphonso` (`agent profile show`). I ran `charter context --action research --profile architect-alphonso`; it returned directive IDs only and no tactics. I applied:
> - DIRECTIVE_053 (choosing the unit): this was the read-only research unit the brief named, with no dispatch.
> - DIRECTIVE_056 (purpose before proxy), through Wayfinder's AGENTS.md.
> - ADR-0001's labelling of evidence.
>
> I wrote nothing and pushed nothing.
>
> ### Findings
>
> 1. **[HIGH] spec-kitty-events:service/event-log/src/main/java/org/speckitty/missionstatus/adapter/out/ledger/FlockLedgerLock.java:42,56,80** — *observation*
>    - The write service's ledger lock is an FFM downcall to `open`/`flock`/`close`, with constants hard-coded per platform. `MACOS` has its own values (line 42: O_NOFOLLOW 0x100, EWOULDBLOCK 35).
>    - `open` is variadic: `firstVariadicArg(2)` at line 56, mirrored in `service/command-cli/src/main/resources/META-INF/native-image/org.speckitty/command-cli/reachability-metadata.json:8`.
>    - *Interpretation*, from external knowledge with high confidence: Apple's arm64 calling convention passes variadic arguments on the stack, unlike Linux aarch64. So the native-image downcall stub for this call works differently only on macos-arm64.
>    - Linux native builds and macOS JVM tests (HotSpot's FFM, not native-image's) never touch that code path.
>    - `lock-interop-spike.md:90` says it directly: "A native image needs the downcall registered… This is not tested here."
>    - This is the most likely real macOS-only native defect. It hits a guarantee (mutual exclusion with the CLI's `fcntl.flock`), not something cosmetic.
>    - *Recommendation:* keep at least one macos-arm64 native build plus a lock-interop smoke test of the Events write service per release. If that stays unchecked, ship no macOS native for Events.
>
> 2. **[MEDIUM] spec-kitty-charter:docs/adr/0046-service-release-line-and-native-packaging.md:137-138** — *observation*
>    - The stated purpose is a native start of about 50–200 ms against 1–2 s for the JVM, and "no Java on the user's machine".
>    - *Concession:* Core starts one service per git common dir, reuses it, and lets it idle out at 1800 s (`spec-kitty-events:docs/architecture/services/write-service-protocol.md:297-298`; `spec-kitty:src/specify_cli/services/launcher.py:1-36`).
>    - At Core HEAD 09c76ee, `ServiceLauncher.ensure` has no production caller. The only use is `service stop` (`src/specify_cli/cli/commands/service.py:294`).
>    - So the start-up delay is paid at most once per idle period, and in shipped flows it is paid today not at all.
>    - *Interpretation:* latency is a weak argument. Install without a JVM is the strong one.
>
> 3. **[MEDIUM] spec-kitty:src/specify_cli/services/resolution.py:12-15; src/kernel/service_hosts.py:30,53-58** — *observation*
>    - If the pin has no macOS native, macOS users fall to the jar and must have Java 25 or later. Otherwise they get `SERVICE_UNSUPPORTED_PLATFORM`.
>    - *Interpretation:* dropping macOS native turns every Mac user of a Python CLI into a user who must install a JDK 25. That is the main thing lost, and it lands on what is plausibly the largest developer-desktop group.
>    - *Recommendation:* if the macOS native goes, record that cost explicitly in an ADR amending ADR-0046 decision 5.
>
> 4. **[MEDIUM] spec-kitty-charter:.github/workflows/service-native.yml:103-110,199-205** — *observation*
>    - The macOS job runs on a 7 GB runner with heaps of 4g/1g, still swaps, and the timeout is 60 min.
>    - Wayfinder `pr80:docs/research/release-build-margin-2026-12.md:43-49` records cold runs of 32–53 min and one release blocked.
>    - *Concession:* the cost and fragility are real and come from the macOS build.
>    - *Interpretation:* much of that cost comes from running it nightly on top of per release (ADR-0060). Cutting to release-only, or on-demand for risky changes, keeps most of the guarantee.
>    - *Hypothesis*, from external knowledge with high confidence: native-image cannot cross-compile to another OS, so a macOS native always needs a macOS runner. The real choice is a "release-only macOS build" or "no macOS native", not "native without a check".
>
> 5. **[LOW] spec-kitty-charter: no FFM in `service/`** — *observation*
>    - A grep for `Linker`/`downcall` under Charter's `service/` finds nothing. Charter's native-only risks are reachability hints, which `CharterRuntimeHintsTest` and the Linux native build catch for every platform (ADR-0060:70-73).
>    - *Interpretation:* a macOS-specific native defect in **Charter** is unlikely. My lens is weak for Charter and strong for Events.
>
> 6. **[LOW] spec-kitty-events:.github/workflows/service-release.yml:201** — *observation*
>    - The binaries are unsigned.
>    - *Hypothesis*, external knowledge, medium confidence: Core downloads them through Python, which normally sets no quarantine attribute, so Gatekeeper does not block a cache fetch. A user who downloads one by browser does get blocked.
>    - This is neither for nor against native, but notarisation would need macOS tooling as well.
>
> 7. **[INFO] spec-kitty-charter:scripts/release/smoke-service.sh:1-35** — *observation*
>    - The smoke test checks reflection-dependent paths (registration DTOs, validator hints) by starting the built binary. This is the kind of check that only a built artefact can give.
>    - Whether it has to run per OS depends on whether the code has OS-specific native paths: Events does, Charter does not.
>
> ### Where my lens does not apply
> - Startup latency as the justification: the daemon is amortised over 30 minutes and today has no production caller that starts it.
> - Charter's macOS check as a defect detector: Charter has no OS-specific native code, and the Linux native build covers its hint coverage.
> - Nightly macOS builds: release-only plus on-demand keeps the guarantee at a fraction of the cost.
> - Integrity and pinning: SHA-256 pins and verification before exec (`resolution.py:18-20`) work the same for a jar.
> - Intel Macs, which already take the jar (ADR-0046 decision 5).
>
> ### Verdict
> The honest case for keeping macOS native is **not** startup latency or Charter. It rests on two things:
> - **Users can install without a JVM.** Dropping it pushes a JDK 25 onto every Mac user.
> - **The Events write service has a macOS-arm64-specific native path:** a variadic FFM `open`/`flock` downcall with Darwin constants. Only a macOS native build-and-run can show that it holds the lock that excludes the CLI. Nothing tests it today (`lock-interop-spike.md:90`).
>
> On that basis:
> - **GraalVM native-image is still the right way to distribute** wherever a JVM-free install is the goal. The alternatives (jlink/jpackage runtimes, a JVM with CDS/Leyden) give up the single small artefact without giving up the per-OS build. This is external knowledge, medium confidence.
> - **The dedicated nightly macOS check for Charter can go** at low risk, keeping the macOS build per release or dropping Charter's macOS native for the jar.
> - **For Events, dropping the macOS native check without dropping the macOS native would ship an unverified lock on the platform where its ABI differs.** Either keep one macOS native build with a lock smoke test per release, or deliberately send macOS to the jar.
>
> The decision is the operator's.

## Drop native, or drop macOS

Profile `reviewer-renata`.

> **Opposed-lens report: drop macOS native, or drop native-image altogether**
>
> Profile: reviewer-renata, loaded. `charter context --action review` failed with "Charter file not found at .kittify/charter/charter.yaml" in wayfinder, and `--include directive:DIRECTIVE_056` failed with "No directive found". I therefore applied DIRECTIVE_056 (Purpose before proxy) as AGENTS.md cites it, and the reviewer stance from the profile. I wrote nothing, dispatched nothing and pushed nothing.
>
> **Findings**
>
> 1. [HIGH] spec-kitty-events:docs/adr/0003-gradle-build-and-service-release-line.md:206-209. jlink was rejected only because "Core ADR 2026-10-22-1 D-5 makes the service native first". No cost, startup or integrity argument is given. *Observation.* Read with Charter ADR-0046:136-138, the whole native case is one premise: about 50–200 ms against 1–2 s at start, plus "no Java on the user's machine". Nobody weighed native against jlink on what it costs. *Recommendation:* have the decision weigh the options on the purposes, not cite D-5.
>
> 2. [HIGH] spec-kitty:src/kernel/service_hosts.py:50-58 and src/specify_cli/services/resolution.py:12-15 (the jar branch in `resolve_binary` is around lines 447-454). If a pin lacks `macos-arm64`, `select_build` falls through to the jar. No Core code changes. *Observation.* What macOS users lose is a guarantee, not a code path: they need JDK 25 (`host.py:23`, `find_java`). Without one they get `SERVICE_UNSUPPORTED_PLATFORM` (`resolution.py:199-204`). The companion wheel's `macosx_11_0_arm64` tag (core ADR 2026-10-29-1:229) would have nothing to carry. *Interpretation:* dropping macOS is cheap for Core and expensive for macOS users of a developer CLI. My guess (*hypothesis*) is that macOS users are a large share, possibly the largest.
>
> 3. [HIGH] spec-kitty-charter:.github/workflows/service-native.yml:111-130 and 249-251; wayfinder pr80:docs/research/release-build-margin-2026-12.md:24-49. *Observations:*
>    - The macOS leg needs heap tuning to fit 7 GB and still swaps.
>    - Cold builds take 32–53 minutes against a 60-minute limit; the rc.5 release was blocked by the timeout.
>    - A rehearsal passed and the release failed the next day.
>    - The cost is real and repeats: 12 native builds per release cycle across 2 repos (Charter 1 deployable × 4 targets; Events 2 deployables × 4, workflow `service.yml:137`), plus nightly runs.
>
>    *Interpretation:* the release is held hostage by the one target the operator calls "very costly". *Recommendation:* make the macOS leg best-effort at release. A red macOS leg publishes without the `macos-arm64` asset, and Core already falls back to the jar (finding 2). This contradicts Charter ADR-0046 decision 4 and the comment at `service-native.yml:90` ("one red target is reported, not hidden"), so it needs an operator ruling.
>
> 4. [MEDIUM] spec-kitty-charter:docs/adr/0060-native-build-runs-nightly-and-per-release.md:46-60. Native-only failures already surface late, on `main` and after the tag is pushed. *Observation.* Hints are maintained by hand in at least 10 main/test sources (the grep returned 23 Java files mentioning RuntimeHints, not all of them hints), plus the reachability-metadata repository (`charter.native-image.gradle.kts:15`). *Interpretation:* native imposes a lasting maintenance cost on every reflective change, and ADR-0060 has already moved its gate out of PR review.
>
> 5. [MEDIUM] spec-kitty-charter:.github/workflows/service-native.yml:284-286 ("NFR-001's 5 s"), and Charter ADR-0011:58, 84. *Observations:* the startup requirement is 5 s to first answer. The daemon starts once per worktree, or once per git common dir for the write service (core ADR 2026-10-29-1:112-113), and again after idle shutdown.
>
>    *External knowledge, high confidence:* a Spring Boot JVM start of 1–3 s meets 5 s. With the JDK 25 AOT cache (JEPs 483/514/515), 0.5–1.5 s is plausible.
>
>    *Interpretation:* startup latency does not justify native for a daemon. It mattered for the per-command design that core ADR 2026-10-22-1:84 and 243 rejected.
>
> 6. [MEDIUM] spec-kitty:src/kernel/service_artifacts.py (raw-file fetch, `verify_asset`); Charter ADR-0046:181 ("raw files, not archives: core runs them directly"). *Observation:* a jlink image is a directory tree. Core would need several changes:
>    - archive extraction;
>    - a digest model for a tree instead of the single re-hash before exec (NFR-003);
>    - a new asset kind in the pin;
>    - amendments to the companion-wheel contents (core ADR:227) and to ADR-0046 decision 4.
>
>    *Interpretation:* jlink meets "no Java on the machine". It is not cheaper for Core, and it weakens the simple pinning and integrity story. I concede this.
>
> 7. [LOW] *External knowledge, high confidence:* GraalVM native-image cannot cross-compile, so a Mac is needed. jlink can link for another OS from that OS's jmods on one Linux runner, in minutes. *Hypothesis:* a jlink image per OS removes the macOS runner entirely. However, an AOT-cache training run would again need the target OS, or would have to happen on the user's first start.
>
> 8. [LOW] *Hypothesis:* the operator's "costly" may mean wall-clock time and fragility rather than dollars. GitHub-hosted standard runners are free for public repos (external knowledge, medium confidence; I did not confirm whether these repos are public). Pricing alone may not settle it.
>
> **Where my lens does not apply**
>
> - **Memory footprint** (*external knowledge, medium confidence*). A native image idles at roughly 50–100 MB RSS against 200–400 MB for a Spring JVM. With two daemons per repo and one charter daemon per worktree, native wins on the user's machine. The brief's purpose list leaves this out, and it does not depend on startup.
> - **"No Java on the machine".** The jar fails it outright. Dropping macOS native fails it for exactly the macOS users.
> - **Pinning and integrity.** One raw file per OS with one SHA-256 is the simplest model to verify. A jlink archive is worse here (finding 6).
> - **Fragility.** It is concentrated in macOS and in release timing, not in native-image as such. The three Linux/Windows legs are not reported failing.
>
> **Verdict**
>
> The opposed case is strong against the *dedicated macOS check as a release blocker* and weak against native-image itself. Startup latency, the reason the ADRs give, does not justify native for a once-per-worktree daemon under a 5 s requirement. jlink was never weighed on its merits. Still, native remains the cheapest way to keep "no JVM, one raw file per OS, one digest", and probably to keep idle memory low. jlink would cost Core a new archive and integrity model, and the jar-only route gives up "no JVM" for everyone.
>
> Proposal (the operator's decision):
> - Keep native-image for Linux and Windows.
> - Demote macOS to a best-effort leg that never blocks a release. When it is absent, Core's existing jar fallback serves macOS users, and the release notes say so plainly.
> - Make the cost of that visible as a guarantee macOS users lose: they will need JDK 25.
> - Commission a measured comparison of a JVM jar with an AOT cache against native, on startup and idle RSS. Then revisit whether D-5's "native first" still earns its maintenance cost.
>
> The open questions belong in a Wayfinder `docs/research` contribution.

## A macOS operator installing Spec Kitty

Profile `analyst-annie`.

> ## macOS operator lens: report (analyst-annie, read-only)
>
> **Profile loaded:** `analyst-annie` (RC9 4.0.0rc9) and `charter context --action research`. **Applied:** DIRECTIVE_053 (unit: read-only research delegate inside the coordinator's squad, no Op opened, as the brief instructed), DIRECTIVE_056 purpose-before-proxy, user-journey mapping (happy, alternate and edge paths) from the profile's primary focus, and observation / interpretation / hypothesis labelling. Evidence is from clones at Core 09c76ee, Charter 1c208ed and Events 7193f17. External knowledge is marked **[ext, confidence]**.
>
> ### Baseline: what a Mac user runs today
> **Observation:** nothing.
> - Only `read-service` is pinned, and it is CI-only (spec-kitty:pins/README.md:29-35; ADR 2026-10-29-1 D-6).
> - Write-service and charter-service are not pinned ("waits for a release").
> - `ServiceLauncher.ensure` (launcher.py:394) has no caller in `src/`. Only `service stop` uses the launcher (cli/commands/service.py:294).
> - So every journey below describes the future that the write-service pin and the charter per-worktree daemon (Charter ADR-0011 decision 2, now amended by ADR-0086) would bring. None of it reflects current user pain.
>
> ### Journeys
>
> | Option | Steps | Failure points | What the user sees |
> |---|---|---|---|
> | **1. Native arm64 (today's design)** | `pip install spec-kitty-cli[services]` (macosx_11_0_arm64 wheel), or the first-run urllib fetch → sha256 check → chmod 0755 (service_artifacts.py:196-224) → spawn, 15 s health budget (launcher.py:78) | (a) Intel Mac: no `("Darwin","x86_64")` entry (service_hosts.py:24-33), so the jar route applies. (b) Python running under Rosetta also reports x86_64. (c) Corporate TLS inspection: python.org Python ignores the Keychain. (d) MDM binary authorization (Santa or Jamf in lockdown) blocks an ad-hoc binary. (e) Offline with no companion wheel. | (a, b) `SERVICE_UNSUPPORTED_PLATFORM` → "install a Java 25 runtime (JAVA_HOME)…" (errors.py:68). (c) a fetch failure that becomes `SERVICE_BINARY_MISSING` → "run `spec-kitty service fetch` while online, or set SPEC_KITTY_SERVICE_ASSET_DIR" (errors.py:51), and nothing points at SSL_CERT_FILE. (d) a spawn kill or `SERVICE_UNHEALTHY` "see …/service.log" (errors.py:70), which misdiagnoses a policy block. |
> | **2. Jar on the user's Java 25** | install the JDK (brew `openjdk` is keg-only and not on PATH; or SDKMAN, Temurin pkg) → set JAVA_HOME → fetch the jar → `java -jar` | Most Mac developers have no Java 25 **[ext, medium]**: 17/21 are the common LTS installs, and many have none. `/usr/bin/java` is a stub. Without a JDK it prints "Unable to locate a Java Runtime" and can raise a GUI install prompt **[ext, medium]**. host.py runs it with a 10 s timeout (host.py:24). JVM start is 1–2 s per daemon (Charter ADR-0046:138). | `SERVICE_UNSUPPORTED_PLATFORM` with the Java remedy (errors.py:68) for every Mac, Apple Silicon included. Under MDM the vendor-signed JDK passes Santa more easily than an ad-hoc binary **[ext, medium]**. |
> | **3. jlink/jpackage image** | one per-arch download (about 50–80 MB) → run the bundled `java` | The size is close to the companion wheel's 95 MB guard (ADR amendment §Size). A quarantine xattr (browser or offline-mirror path) applies to a whole tree of dylibs. Neither Core nor its ADRs have a resolution slot for an image: Core resolves a single file, as path or `java -jar` (resolution.py:102). | No Java prerequisite. With x64 and arm64 images it is the only option that serves Intel Macs without a JDK. It needs new refusal codes and remedies. **Hypothesis:** the JDK binaries keep the vendor signature if they are left unmodified. |
> | **4. Native built only at release** | same as option 1 | macOS regressions are found at the tag rather than on main. Events already builds macOS only on main pushes, not on PRs (spec-kitty-events:.github/workflows/service.yml:124-140). | Nothing changes for the user if the release gate still starts every executable (Charter ADR-0046:190). The cost falls on the release manager, as a red at tag time. |
>
> ### Findings
> - **[HIGH] spec-kitty:src/kernel/service_hosts.py:24-33.** No Intel-macOS target, so under options 1 and 4 every Intel Mac needs Java 25. The companion README says "every other host… fetches on first use", but for Intel Macs that fetch can only produce a jar refusal. The README misleads (packages/spec-kitty-services/README.md). *Observation.* **Recommendation:** state the requirement plainly: Intel Macs need Java 25, or get a jlink image.
> - **[HIGH] service_hosts.py:38 (`platform.machine()`).** An x86_64 Python under Rosetta on Apple Silicon (old /usr/local Homebrew, x86 conda) is classed as Intel and refused or sent to the jar, although an arm64 native binary would run. *Hypothesis, [ext, high] that uname reports x86_64 under Rosetta.* **Recommendation:** detect via `sysctl.proc_translated` and name it in the remedy.
> - **[MED] spec-kitty:src/kernel/release_assets.py:13-16.** TLS uses `ssl.create_default_context()`. python.org builds do not read the Keychain, so an MDM-pushed TLS-inspection root fails the fetch, and the remedy (errors.py:51) does not mention SSL_CERT_FILE. *Interpretation, [ext, high].* **Recommendation:** add an SSL_CERT_FILE / truststore hint to the fetch refusal.
> - **[MED] spec-kitty-charter:docs/adr/0046-…md:264-267 ("Unsigned binaries… code signing is a later decision").**
>   - **[ext, high]:** urllib and pip set no `com.apple.quarantine`, and GraalVM on macOS links through the system ld, which applies an ad-hoc arm64 signature. So the default path runs without a Gatekeeper prompt.
>   - **[ext, high]:** `shutil.copyfile` (service_artifacts.py:260) uses `fcopyfile(COPYFILE_DATA)`, which drops xattrs. A browser-downloaded file in ASSET_DIR is therefore de-quarantined when it is adopted into the cache, by accident rather than by design.
>   - **The real exposure is MDM binary authorization.** An ad-hoc binary has no Team ID, so it can be allowlisted only by hash, and that hash changes with every release. *Interpretation.*
>   - **Recommendation:** record the accidental de-quarantine as a guarantee or a test, and treat Developer ID signing plus notarization as the macOS enterprise prerequisite rather than a "later" item.
> - **[MED] spec-kitty:src/specify_cli/services/errors.py:55-58, 70.** No refusal names a macOS policy kill such as Gatekeeper, Santa or EndpointSecurity. The user is sent to noexec mounts or service.log. *Observation.* **Recommendation:** add a darwin-specific remedy hint ("blocked by system policy? check Console / MDM allowlist").
> - **[LOW] spec-kitty:src/specify_cli/services/host.py:60-78.** Only the first `java` on PATH is probed. With brew `openjdk@25` keg-only and an older default JDK, the user has Java 25 but gets a refusal unless JAVA_HOME is set. *Interpretation.* The remedy (errors.py:68) does say JAVA_HOME, which is adequate.
> - **[LOW] Offline path.** Option 1 with the companion wheel is the only fully offline first use on Apple Silicon. Option 2 offline needs a JDK and the jar pre-staged, because a stand-in jar is never downloaded (resolution.py:405-418). *Observation.*
>
> ### Where this lens does not apply
> - Linux and Windows parity.
> - Whether a JVM's cold start is acceptable for a per-worktree daemon. That is a latency question, beyond noting that Charter ADR-0046:138 treats it as a cost.
> - CI runner economics. The scarce macOS slots (service.yml:126-130) are a maintainer concern.
> - The read service, which never reaches a user machine.
> - Whether the per-worktree daemon should exist at all (ADR-0086 has moved that decision to the deployer).
>
> ### Verdict
> For a Mac user, none of this bites today, because the CLI launches no service at this HEAD. Of the four options, option 1, with option 4's release-only checking, gives the best first use on Apple Silicon: no Java needed, nothing quarantined, works offline through the wheel. Option 4 is invisible to users provided the release gate keeps starting the executable.
>
> Dropping native macOS (option 2) would turn the most common Mac developer machine into a "go install JDK 25" refusal, which is a real regression. Its one advantage is under MDM binary authorization, where a vendor-signed JDK is easier to allowlist than an ad-hoc binary.
>
> The gaps that matter belong to option 1 itself, not to the choice among options:
> - Intel Macs and Rosetta Pythons fall to the Java route, and the README is silent about it.
> - Enterprise TLS and MDM failures surface with misleading remedies.
> - Signing is deferred.
>
> Option 3 (jlink) is the only one that covers Intel Macs without a JDK. It needs a resolution slot that Core does not have, so it is a new decision rather than a drop-in.

## CI cost and release reliability

Profile `planner-priti`.

> **Lens: CI cost and release reliability.** Loaded `planner-priti`: I used its risk identification early and its Eisenhower prioritisation. `charter context --action plan` returned "Charter file not found" because Wayfinder has no charter.yaml, so no tactics were loaded from it. I applied DIRECTIVE_056 (purpose before proxy) and Wayfinder's labelling convention. Everything was read-only: I wrote nothing, dispatched nothing and pushed nothing.
>
> ## Evidence base
> - **Measured.** Only the macOS native times. Charter's warm build took 26.5 min and cold took 35 min. In December, cold builds took 32–53 min; rc.5 went past 60. After PR #800, three runs took 35, 39 and 40 min (Wayfinder `pr80` doc, lines 42–50).
> - **Not measured anywhere I could find.** Native times for linux-x64, linux-arm64 and windows-x64, and how often Events pushes to main. The figures below assume 20 min per non-macOS leg and 30 Events main pushes per month that touch `service/**`. These are **hypotheses**.
> - **Prices (external knowledge, medium confidence, as of 2025, with the cut GitHub announced for Jan 2026).** Per minute, standard runners: Linux x64 $0.008→$0.006, Windows $0.016→$0.010, macOS M1 (3 vCPU / 7 GB) $0.08→$0.062. That is roughly 1× / 2× / 10× Linux. The larger `macos-*-xlarge` runner (M2 Pro, about 14 GB) is about $0.16/min (2026 price uncertain).
> - **Public repositories.** Standard hosted runners are free and unlimited, and that includes macOS. Larger runners are billed even for public repositories and need the Team or Enterprise plan. Concurrency is capped per org: macOS was 5 concurrent jobs on Free/Team and 50 on Enterprise.
> - **Visibility is unconfirmed.** I could not reach the GitHub API. Clues: LICENSE files, the free `ubuntu-24.04-arm` label (originally public-only), and 5g+2g heaps on the Linux and Windows legs. The 7 GB figure matches `macos-15` exactly. The 16 GB public standard spec is not stated anywhere I read; I inferred it from the 5g+2g heaps (**interpretation**).
>
> ## Cost table (per month)
> | Option | Charter macOS min | Events macOS min | Other min (Linux / Windows) | Approx. $ if private | If public | Risk of blocking a release |
> |---|---|---|---|---|---|---|
> | 1. Today | ~30 nightly × 30 + ~40 × 4 releases ≈ **1,060** | 2 images × ~30 min × ~30 pushes (+ releases) ≈ **1,800–2,400** (H) | Charter ≈ 1,400 L / 700 W; Events about 2× that (H) | Charter ≈ $85–100; Events ≈ $150–250 (H) | $0; cost is macOS slots and queue time | **High**: macOS cold variance about 2×; rc.5 blocked |
> | 2. Drop macOS native | 0 | 0 | unchanged | saves about $66–85 (Charter) and $110–190 (Events) | frees macOS slots | Low (the observed blocker is removed) |
> | 3. macOS at release only | ~160 | ~240 (H) | unchanged | saves about 85% of macOS cost | frees most slots | **Higher than today**: the one cold, high-variance run is the tag, and a reachability regression first shows up at release |
> | 4. No native (jar + jlink ×4 built on Linux) | 0 (+ an optional ~5-min macOS smoke test) | 0 | about 5–10 min Linux per run (H) | about $1–5 | ~0 | Lowest |
> | 5a. Larger macOS runner | ~15 × 34 ≈ 510 (H: no swap) | ~900 (H) | — | ≈ $80 + $145; about cost-neutral per run, lower variance | **turns $0 into ~$225** | Low–medium |
> | 5b. Self-hosted Apple Silicon (Mac mini, 16–24 GB) | — | — | — | about $600–900 up front + ops (external, low confidence); GitHub announced a $0.002/min self-hosted fee for 2026, status uncertain | same | Medium (single host, upkeep) |
> | 5c. Third-party macOS (Cirrus flat ~$150/mo per runner; Namespace / WarpBuild / Depot per-minute M-series) | — | — | — | about $50–150 (external, low confidence) | paid either way | Low–medium; adds a supplier |
> | 5d. Cross-build | **Not possible for native**: GraalVM native-image builds only for the host OS and architecture (high confidence). jlink can build foreign-OS images if it has that OS's jmods. On JDK 25, check that the vendor ships jmods (JEP 493: medium confidence). | | | | | |
>
> ## Findings
> - [HIGH] spec-kitty-charter:.github/workflows/service-native.yml:128-130 - **observation**: a 60-min limit was set from one 35-min cold run; cold runs later spread 32–53 min and passed 60. **Interpretation**: whether a release completes depends on run-to-run variance, not on the code. - Decide on a margin rule, or remove macOS from the release's critical path (options 2, 4 or 5a), rather than raising the timeout again.
> - [HIGH] spec-kitty-charter:.github/workflows/service-native.yml:249-251 - **observation**: "It still swaps at 4g; a larger runner is not an option." **Interpretation**: the cause of the variance is memory on a 7 GB runner, and a cost policy forbids the fix. - Put the 5a cost (~$0.16/min, billed even on public repos) to the operator explicitly. Do not tune heaps further (#801).
> - [MED] spec-kitty-events:.github/workflows/service.yml:124-143,284,420 - **observation**: 2 native images × 4 targets run on every main push that touches service paths, with 90-min limits. "macOS slots are scarce" org-wide. **Interpretation**: Events likely spends more macOS time than Charter, and the two share a concurrency pool with Core. - Measure Events' push frequency and leg times before any cost decision. Consider Charter's model (nightly + release).
> - [MED] spec-kitty:.github/workflows/ci-nightly.yml:1920-1921,2063 - **observation**: Core runs 3 macOS acceptance legs every night (~16–25 min each). **Interpretation**: these are not native-distribution cost, but they use the same macOS slots. - Include them in any org-level slot budget.
> - [MED] spec-kitty-events:docs/adr/0003-gradle-build-and-service-release-line.md:206-209 - **observation**: jlink was rejected only on Core D-5 "native first" grounds. Cost and reliability were not weighed. - Revisit if the operator's cost concern is in fact the constraint.
> - [LOW] spec-kitty:.github/workflows/release.yml:430 - **observation**: Core repackages the service binaries on ubuntu and compiles no native code itself. **Interpretation**: Core adds no native CI cost, but it depends on every target in the pin existing.
> - [LOW] Wayfinder pr80 doc:119-121 - **hypothesis**: if the repositories are public, "very costly" means slots, queue time and attention rather than dollars. - Confirm visibility and plan tier. This is an open question for the operator.
>
> ## Where my lens does not apply
> - What macOS users are guaranteed: startup time, needing no JVM, Gatekeeper and quarantine on unsigned downloads.
> - Whether Core D-5 "native first" should stand.
> - Whether the binaries are equivalent (catching reachability regressions).
> - Supplier trust and security for self-hosted or third-party runners.
> - Who owns the decision (the operator for cost, the Architect for the guarantee).
>
> ## Verdict
> In dollars the native distribution is cheap: roughly $0 if the repositories are public, or about $250–350 a month if private (mostly macOS, and mostly hypothesised for Events). The real cost is reliability and scarce macOS slots. The release blocker comes from swapping on a 7 GB macOS runner, which the cost policy itself rules out fixing. Option 3 (release-only) saves minutes but makes releases less reliable, so I advise against it. Option 2 or option 4 (jlink images built on Linux, since native-image cannot cross-compile) removes both the cost and the blocking risk. Option 5a fixes the variance at roughly the same cost per run, but on public repositories it turns free CI into a paid line item. That trade-off is for the operator and the Architect to decide; this analysis does not settle it. Two numbers would sharpen it: the measured non-macOS leg times and Events' main-push frequency.
