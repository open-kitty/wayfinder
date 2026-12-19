---
title: "ADR-0010: A qualified JVM journey on every supported OS; native distribution optional"
description: "Accepted - each Java service offers a qualified JVM journey on every supported OS; native compilation is optional and owner-decided; no alternative packaging machinery."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-19T06:31:42Z
type: ADR
kind: ADR
tags: [distribution, native-build, graalvm, jvm, charter, events, core, macos, release, consumer-journey]
related:
  - ref: context/architect-direction-2026-12-18-native-distribution
    note: The operator's distribution decisions of 18 December 2026, relayed verbatim with times. The source of every quotation here.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
---

# ADR-0010: A qualified JVM journey on every supported OS; native distribution optional

## Status

Accepted on 2026-12-19 by the Architect, `@stijn-dejongh`
(`human:stijn-dejongh`), holder of the role per
[`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS).
The session landing
[open-kitty/wayfinder#86](https://github.com/open-kitty/wayfinder/pull/86)
asked whether the record should land with its Proposed status wording.
The Architect answered in that session, unchanged: "accept it. this reply
counts as ratification". The landing session entered the marker on that
instruction; under the
[Architect's ruling of 18 December 2026](../context/architect-ruling-2026-12-18-landing-confirmation.md), the
lander's recorded confirmation is sufficient for ADR-0001 §2.

Drafted on 18 December 2026 by an agent session of the lab of [the Architect's delegate].
The operator answered directly, at about 11:05, that the ecosystem-level
statement belongs in Wayfinder first, "then charter + events with
reference to the wayfinder decision/design page". That answer asked for a
draft. It was not an acceptance; the acceptance above is the Architect's
act under
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2.

**Where the words come from.** Every sentence in quotation marks is the
operator's, from the
[source record of 18 December 2026](../context/architect-direction-2026-12-18-native-distribution.md).
That record holds them as relayed and is not confirmed in a public record.
Under the [glossary](../context/glossary.md#responsibility-and-authority),
the operator's position confers no architectural authority. The direction
is therefore the input to this record, not its approval; the approval
is the Architect's acceptance above.

**What the draft adds.** The operator's words direct two components:
option C for both services, then the retirement of native for Charter.
This record states the guarantee those directions share at the level of
the ecosystem, so that each component can cite one decision. Two steps
generalise beyond the words, and they are marked where they occur:

- the rule against alternative packaging (decision 3), which the words
  give for Charter;
- the scope of "supported OS" (decision 1).

## Context

- **The services.** Charter's service and Events' read and write services
  are Java services. Core pins their releases and checks every asset
  against a digest; at `09c76ee` it launches no native build of them.
  Java is fixed for them, in the operator's words: "We will lock in that
  tech choice for the time being."
- **"Native first."** Native distribution entered as a component
  decision:
  - Core ADR 2026-10-22-1 D-5;
  - Events ADR-0003, which cites D-5 as its only reason for rejecting a
    jlink image;
  - Charter ADR-0046 decision 5, "native per OS, with the jar as
    fallback".

  No Wayfinder record states the guarantee distribution must give.
- **What the research found** ([Native distribution of the Java services](https://github.com/open-kitty/wayfinder/blob/main/docs/research/native-distribution-2026-12/README.md),
  draft; evidence, not authority):
  - Native-image cannot build for another OS. Each native target needs a
    runner of its own.
  - On a 7 GB macOS runner, Charter's native build swapped. One release was
    blocked by its timeout.
  - No user runs a native service today: Core launches none at
    `09c76ee`.
  - Core falls back to the pinned jar on any host without a native build,
    with no code change.
  - On linux-x64, the Charter jar first answered in 4.1–4.6 s, against its
    5 s target. The native executable took about 0.2 s.
- **The operator's direction.** On 18 December 2026 the operator ruled
  that a native macOS executable "is not a release requirement" for Charter
  or Events. "Do not confuse the absence of a particular distribution
  format with the absence of platform support." For Charter, the native
  build and its release machinery are retired "across all platforms".
  The operator, on Charter's ADR-0090 (source record, section 8): "JVM
  distribution across the four supported platforms is agreed", and
  "Avoid platform-specific distribution machinery unless actual platform
  requirements necessitate it."
- **Who starts the service.** For Charter: "Core no longer installs,
  launches or manages Charter. It consumes an available service
  endpoint." The research's start-time argument for native assumed a
  CLI-launched daemon. The operator has asked that NFR-001's 5 s startup
  requirement be revisited: "Distinguish cold startup, operational
  readiness and request-response latency."

## Decision

1. **Every Java service of the ecosystem offers a supported, qualified
   JVM journey on every OS the ecosystem supports.**
   - The consumer runs the service's jar on a supported Java installation,
     and the Java prerequisite is documented.
   - A platform is supported when that journey is qualified there, whether
     or not a native executable exists for it.
   - *Generalisation:* the operator's words name the jar journey for the
     platforms each component serves. Which OSes "the ecosystem supports"
     is not fixed here. Each component's record states its platforms.
2. **Native compilation is optional, and the owning component decides it.**
   - A component may ship native executables for some platforms, all of
     them or none.
   - A release may proceed without a native executable for a platform
     "when the documented alternative consumer journey has been adequately
     qualified".
   - Native compilation "is not an objective in itself". Its absence is
     not the absence of platform support.
3. **No alternative packaging machinery** stands in for native
   compilation: no "jlink, AOT caches, bundled runtimes or compatibility
   layers". More generally, "avoid platform-specific distribution
   machinery unless actual platform requirements necessitate it" (the
   operator, on Charter's ADR-0090; source record, section 8).
   - *Generalisation:* the operator gave this rule in the Charter
     direction. This record proposes it for every Java service of the
     ecosystem.
4. **Native distribution is revisited on need, not on schedule.** The
   triggers are "actual consumer demand, deployment constraints,
   operational costs or ecosystem maturity", with "no fixed release
   milestone or arbitrary cost threshold".
5. **Components record their mechanics in their own decisions and cite
   this record.** These are mechanics, not guarantees, and they stay with
   the component:
   - which native targets, if any, a component ships;
   - how its JVM journey is qualified;
   - how its release machinery changes.

   Charter (ADR-0090), Events (ADR-0009) and Core (ADR 2026-10-22-1,
   whose D-5 says "native first") are expected to cite this record from
   their own decisions: "Core cites it too".

## Consequences

### Positive

- **One home for the guarantee.** "Supported on this OS" no longer
  depends on a distribution format, so components can drop or add native
  targets without changing what users are promised.
- **Releases no longer wait on a native leg.** A missing native target
  does not block a release once the JVM journey is qualified.
- **Less to maintain.** The ecosystem does not maintain native runners,
  signing or notarisation, or timeout tuning "solely to maintain
  distribution symmetry".

### Negative

- **Java becomes a user prerequisite** wherever no native executable
  ships. On Charter, after its retirement, that is every user.
- **Slower start, more memory.** On the hardware measured, the JVM journey
  starts several times more slowly and uses about twice the memory of a
  native executable.
  - Charter's measured jar start leaves under 1 s of margin against
    NFR-001's 5 s.
  - The operator has asked for that requirement to be revisited rather
    than met by "optimisations or compensatory machinery".
  - Whether start time matters depends on the requirement that replaces
    it.
- **"Qualified" is not yet defined at ecosystem level.** Until it is,
  each component judges its own qualification.

### Risks

- **A JVM-only defect goes unseen without per-platform evidence.** A
  journey qualified on one OS may fail on another: file locking, paths,
  signals. Qualification needs evidence from each platform.
- **A stale "native first".** Core ADR 2026-10-22-1 D-5 still says "native
  first". Until Core's owner reconciles it, a reader can find two answers.
- **A generalisation the Architect may not want.** Decision 3 applies a
  Charter rule to all services.

## Alternatives considered

### Keep "native first" as the ecosystem default

Not proposed. The operator's direction removes native as a release
requirement. The research found its cost concentrated in per-OS runners,
with no user yet depending on it.

### Leave the matter to each component

Not proposed, on the operator's answer: "Wayfinder, then charter +
events with reference to the wayfinder decision/design page". Without one
record, each component would restate the guarantee, and the restatements
would drift.

### A bundled runtime (jlink, with or without an AOT cache) in place of native

Excluded by the operator for Charter (decision 3). The research measured
it: no Java to install and a start of about 2 s. It also found the cost:
a directory-tree asset that Core cannot pin as one file, and an AOT cache
that must be trained on each target OS.

## Open questions for the Architect

1. **Qualification.** What makes a JVM journey "adequately qualified":
   - a documented prerequisite;
   - a scripted start and check on each OS;
   - a consumer walk-through;
   - all of these?
2. **Scope.** Is decision 3 meant for every Java service, or for Charter
   only?
3. **Supported OSes.** Should "every OS the ecosystem supports" be named
   here, or left to each component?
4. **Core ADR 2026-10-22-1 D-5 ("native first").** The operator has said
   "Core cites it too". As relayed, D-5 will be amended in Core to cite
   this record. This record does not change Core. Until that amendment
   lands, the risk of a stale "native first" stands.
5. **Is macOS's JVM journey release-gating?** Decision 1 asks for "a
   qualified JVM journey on every supported OS". The two components
   disagree on what that means for a release:
   - **Charter.** On the operator's answer of about 15:00 ("Keep macOS,
     not gating"; source record, section 11), Charter runs its macOS jar
     journey and reports it, but does not gate the release on it. Linux
     x64, Linux arm64 and Windows gate.
   - **Events.** As relayed by the dispatcher, Events #353 makes its macOS
     jar journey gating. This drafting session has not read #353.

   Two readings follow. Either a supported OS needs a gating journey, or a
   journey that runs and is reported is enough. This record does not
   choose between them.

## References

- [Source record: the operator's native-distribution decisions of 18 December 2026](../context/architect-direction-2026-12-18-native-distribution.md)
- [Native distribution of the Java services, and the macOS build](https://github.com/open-kitty/wayfinder/blob/main/docs/research/native-distribution-2026-12/README.md),
  research
- [Release build margin and the cold-cache rule](https://github.com/open-kitty/wayfinder/pull/80),
  research (draft pull request 80)
- Evidence from other repositories, not intended architecture:
  - Charter ADR-0046 and ADR-0060 at
    [`1c208ed`](https://github.com/open-kitty/spec-kitty-charter/tree/1c208edbab7efbe3bfae4f0cf88ae122b4347569/docs/adr);
  - Events ADR-0003 at
    [`7193f17`](https://github.com/open-kitty/spec-kitty-events/blob/7193f17b5679bf9b225f8bd3f107d992d215cf5f/docs/adr/0003-gradle-build-and-service-release-line.md);
  - Core ADR 2026-10-22-1 (D-5),
    `docs/adr/4.x/2026-10-22-1-the-java-write-service-is-the-canonical-event-writer.md`
    (revision not pinned);
  - Core `src/kernel/service_hosts.py` at
    [`09c76ee`](https://github.com/open-kitty/spec-kitty/tree/09c76ee62fd73a47fa2deb025557d4dc146c1af2).
