---
title: "Native distribution of the Java services: direction of 18 December 2026, as relayed"
description: "The operator's words of 18 December 2026 on native and JVM distribution of the Charter and Events services, relayed verbatim with approximate times."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [direction, source-record, distribution, native-build, graalvm, jvm, charter, events, release]
authors:
  - The operator, as relayed
related:
  - context/founding-sources
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
  - context/glossary
---

# Native distribution of the Java services: direction of 18 December 2026, as relayed

> [!NOTE]
> **Source record.** These are the words of the operator ("[the
> Architect]" in the relays), given on 18 December 2026.
>
> - **How they were given.** All but two were given in the conversation of
>   the Custodian Lab dispatcher (session
>   `session_01JuXv6cg26yznKQNC1qFdou`). The clarification of option C
>   (section 4) was given to the agent session working on Events #353,
>   which relayed it verbatim to the dispatcher. Section 11 was given in
>   the Charter agent session.
> - **How they reached this page.** The dispatcher relayed each text to
>   the research session that prepared this page. Sections 3 and 4 came
>   in its messages of about 08:10 and 08:25. Sections 1, 2 and 5 to 9
>   came in one message of about 11:03 headed "the exact texts",
>   section 10 in one of about 11:30, section 11 in one of about
>   15:07, and section 12 in one of 19 December at about 06:54. That
>   session did not read the conversations and copied the texts from the
>   relays.
> - **Times.** They are the dispatcher's, approximate, in UTC. Section 12
>   was given on 19 December; the rest on 18 December.
> - **What was changed.** Each quotation is unchanged. Headings and the
>   bracketed context lines are the recording session's, taken from the
>   relays. Where a quotation names "Saving Grace" or "SG-3", those are
>   the operator's words.
>
> **Standing.** The texts are not confirmed in a public record. Under the
> [glossary](./glossary.md#responsibility-and-authority), the operator's
> position confers no architectural authority. These texts direct work in
> Charter and Events, and they are the input to the proposed
> [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md).
> They are not its acceptance. This page is not edited to track later
> decisions.
>
> **Cited by:**
> - the research record
>   [Native distribution of the Java services, and the macOS build](https://github.com/open-kitty/wayfinder/pull/81)
>   (pull request 81);
> - the proposed ADR-0010;
> - the components' own records: Charter ADR-0090 (Charter #805) and
>   Events ADR-0009 (Events #353); and, by section 10, Core's
>   ADR 2026-10-22-1.

## 1. The macOS runner (about 07:20)

[Answering whether "no larger macOS runner" was a cost decision.]

> "The macOS runner was limited in terms of resources to save on CI
> execution costs. That said, I am slowly moving away from the idea of
> maintaining a dedicated macOS check. It is very costly."

## 2. The question (about 07:25)

> "Well, first I'd like to know the trade-off of dropping explicit macOS
> support. We moved to Java to ensure cross-compatibility across operating
> systems. Graal VM was selected because it was supposed to be a reliable
> way to convert that JVM implementation into a natively deployable
> distribution. If it turns out that is not the case or cannot be done
> efficiently, maybe we should reconsider the technology choice. With
> which I mean maybe we should consider using GraalVM. Not that we should
> reconsider using Java for the service. We will lock in that tech choice
> for the time being."

## 3. Option C (about 08:10)

[Answering the research record's options.]

> "Option C for now, we can add it in once the ecosystem advances."

## 4. Clarifying option C (about 08:19 to 08:20)

[Given to the agent session working on Events #353 and relayed verbatim
by it to the dispatcher.]

> Clarifying Option C:
>
> For the present architectural transition, native macOS GraalVM
> distribution is not a release requirement. This should apply to both
> Charter and Events services wherever a supported Java/JAR installation
> provides the required functionality.
>
> A release may proceed without a native macOS executable when the
> documented alternative consumer journey has been adequately qualified.
>
> Do not confuse the absence of a particular distribution format with the
> absence of platform support.
>
> We are currently replacing substantial parts of the ecosystem's
> implementation. Our priorities are correct domain allocation, functional
> capabilities, integration and consumer usability.
>
> Do not invest additional engineering effort in native macOS runners,
> native signing, notarisation or native-build timeout optimisation solely
> to maintain distribution symmetry.
>
> Preserve useful existing material where proportionate. Revisit native
> distribution when actual consumer demand, deployment constraints,
> operational costs or ecosystem maturity justify the investment.
>
> No fixed release milestone or arbitrary cost threshold is required.
> Record the decision and its rationale rather than introducing another
> decision framework.
>
> Qualify the supported JAR journey and proceed.

## 5. Retiring native for Charter (about 09:10)

[One message.]

> For Charter, retire the GraalVM native-image distribution machinery
> altogether. Qualify the JVM distribution instead, and coordinate the
> consequences with Saving Grace.
>
> Preserve the research, retire the machinery.
>
> ---
>
> Revise the distribution direction for Charter.
>
> Retire the GraalVM native-image build and associated native release
> machinery across all platforms, rather than merely excluding macOS.
>
> The JVM distribution is sufficient for our current intended consumer
> journeys. Qualify those journeys and document the Java prerequisite.
>
> Investigate the affected build, publication, documentation and
> consumer-resolution paths. Prefer coherent removal over disabling
> machinery that we would then continue maintaining.
>
> Preserve meaningful functional guarantees, not tests or configuration
> that exist solely to support native compilation.
>
> Retain the native distribution research in Wayfinder as architectural
> knowledge. We may revisit native compilation when demonstrated consumer
> needs or deployment constraints justify the investment.
>
> Do not introduce alternative packaging machinery using jlink, AOT
> caches, bundled runtimes or compatibility layers.
>
> Coordinate with SG-3 to establish whether its Charter consumption and
> provisioning work requires adjustment.
>
> The objective is a useful, reliable, releasable Charter service. Native
> compilation is not an objective in itself.

## 6. The Charter release and NFR-001 (about 09:15)

[Answering whether the retried Charter release candidate should go out
now with native binaries, or as jar-only after the removal.]

> "After the removal, jar-only rc.5 ."

In the same message:

> Release Charter after the coherent removal of the GraalVM native
> distribution machinery. Do not retry the incumbent native release.
>
> In addition, revisit the rationale and applicability of NFR-001, the
> five-second startup requirement.
>
> Core no longer installs, launches or manages Charter. It consumes an
> available service endpoint.
>
> Distinguish cold startup, operational readiness and request-response
> latency. Establish which guarantees are actually desirable in the
> intended architecture.
>
> Do not introduce optimisations or compensatory machinery merely to
> satisfy a requirement inherited from a previous deployment model.
>
> Preserve meaningful requirements. Reconcile or retire those whose
> underlying premises no longer hold.
>
> Then qualify and release the JVM distribution.

## 7. The release tag (about 10:10)

[On `open-kitty/spec-kitty-charter`: the tag `service-v0.1.0-rc.5`
already existed, at `8a4e635`, from the failed native attempt that was
never published. The choice put was to move the tag or to cut rc.6.]

> "Cut it as rc.6, don't move the tag"

This replaces "rc.5" in section 6 as the version of the jar-only release.

## 8. Charter ADR-0090 (about 10:25)

[Item 1 of a list.]

> 1. ADR-0090:
>    - JVM distribution across the four supported platforms is agreed.
>    - Avoid platform-specific distribution machinery unless actual
>      platform requirements necessitate it.
>    - Restate the proposed shutdown criterion and its rationale. The
>      desired guarantee is reliable process termination and appropriate
>      resource cleanup, not compliance with an arbitrary stopwatch.

## 9. Where the decision is recorded (about 11:05)

[Two questions from the research session, answered in a structured
question form.]

- **Where the ecosystem-level statement belongs:** "Wayfinder, then
  charter + events with reference to the wayfinder decision/design page".
- **Where the operator's words live:** "Source record plus ADRs
  (Recommended)". The option described was:
  - one dated `docs/context` source record of his words;
  - cited by pull requests 81 and 85;
  - with Charter ADR-0090 and Events ADR-0009 recording the mechanics.

## 10. Core (about 11:15)

[An addition to section 9, on which records cite the Wayfinder page.
Relayed with the dispatcher's reading that Core ADR 2026-10-22-1 D-5
("native first") will be amended to cite it, alongside Charter ADR-0090
and Events ADR-0009.]

> "Core cites it too"

## 11. Qualifying Charter's JVM journey (about 15:00)

[Given directly in the Charter agent session
(`session_01JuXv6drjZGfCTxs6a8rerL`), and relayed by the dispatcher to
the recording session. Answers 1 and 2 are options he selected from
questions that session wrote; answer 3 is his own words in the chat. The
lines in brackets are the dispatcher's account of each question.]

1. [Which Java vendor to name, when CI qualifies only Temurin 25.]

   > "Name Temurin as qualified"

2. [Whether the journey on the four platforms runs on pull requests.]

   > "Keep it off PRs"

3. [Whether a release requires all four platforms.]

   > "we just decided to skip the Mac one as it is too troublesome"

   Then, asked which macOS piece he meant:

   > "Keep macOS, not gating"

   The dispatcher's account of the result: Charter's macOS jar journey
   runs and is reported, but does not gate the release. Linux x64,
   Linux arm64 and Windows gate it.

## 12. jlink, and gating the Events macOS journey (19 December 2026, about 07:00)

[Given in the dispatcher's session on 19 December 2026, a day after this
record's other sections, and relayed by the dispatcher. The first ruling
is item 3 of a list; the dispatcher did not relay the other items.]

> "3. jlink: Do not reopen this distribution alternative. The JVM
> distribution direction is sufficient for our current objectives.
> Revisit only when actual consumer needs justify additional packaging
> machinery."

On the Events macOS journey:

> "Retain qualification of the supported JVM consumer journey, including
> meaningful ledger locking, replay and shutdown behaviour. Reconsider the
> necessity and frequency of release gating against actual
> platform-specific risks. Do not reintroduce native distribution
> requirements or arbitrary performance thresholds."
