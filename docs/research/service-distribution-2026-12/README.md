---
okf_version: "0.2"
title: Service distribution for the 4.0.0 release
description: "Which consumer journeys of Spec Kitty 4.0.0 need service artefacts, how Charter and Events distribute today, and what a usable 4.0.0 distribution journey requires (Core issue 8363). Evidence and proposals, not decisions."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, distribution, provisioning, product-composition, core, charter, events, release, open-questions]
related:
  - research
  - research/native-distribution-2026-12
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
  - architecture/candidate-realisations
  - architecture/logical-architecture
  - context/architect-rulings-2026-12-20-outstanding-decisions
---

# Service distribution for the 4.0.0 release

*Research evidence, 19 December 2026. Deployment (physical) view of the
services a Spec Kitty 4.0.0 consumer may run. It decides nothing. Every
statement is labelled **observation**, **interpretation**, **hypothesis** or
**proposal**. Commissioned by the Custodian Lab dispatcher under section 4 of
the Architect's disposition of 19 December 2026 ("Provisioning and product
composition"). It was written by one research session (Op
`01MA7X33EP73Y542EFWPD3HZJW`, profile architect-alphonso, in
open-kitty/spec-kitty) and three read-only subagents it started, with
distinct lenses (component distribution, Core journey trace, and an opposed
lens arguing that 4.0.0 needs no new journey). It is not independent
corroboration ([limits](#limits)).*

> **Answered.** The Architect answered the four returned decisions on
> 19 December 2026, at about 20:20 UTC. The answers are quoted in
> [The Architect's answers](#the-architects-answers-19-december-2026) and
> govern wherever this record's proposals differ. Two proposals were
> corrected by them:
> - the "dormant pin" guard;
> - option D's rejection.
>
> Both are marked where they appear.
>
> **Ruled again on 20 December 2026.** The Architect gave rulings on the
> four decisions, directly to the Wayfinder landing session. They are
> quoted in
> [The Architect's rulings of 20 December 2026](#the-architects-rulings-of-20-december-2026),
> with what follows for this record's proposals and options. They confirm
> the answers of 19 December and refine two points: the composition
> record and the Charter #773 question.

## The question

Core issue [open-kitty/spec-kitty#8363](https://github.com/open-kitty/spec-kitty/issues/8363)
is a P0 release blocker. Two releases published a `spec-kitty-services`
companion wheel that carried no service, and no release check noticed. The
companion is retired (Core ADR 2026-10-29-1, Amendment 2026-12-19; Core
#8366). The disposition keeps #8363 release-blocking "until a suitable
service distribution journey has been established", and adds: "The
retirement of the companion wheel does not establish a requirement to
develop a replacement mechanism." It asks us to establish:

1. which consumer journeys require service artefacts;
2. how the individual component releases are distributed today;
3. how the composed Spec Kitty offering can acquire and distribute
   appropriate released versions;
4. how consumers can use services they have already provisioned
   independently;
5. which guarantees a usable 4.0.0 distribution genuinely requires.

Sources were read at Core `75752b60`, Charter `956ec71`, Events `main` and
Wayfinder `de00e2f`, all on 19 December 2026. Core PR #8334 (SG-3, open)
was read from its description and file list.

## Summary

- **Observation.** No 4.0.0 consumer journey runs a service binary that
  Core delivers. Core starts no service, pins no service it may start, and
  writes status to local files.
- **Observation.** The governed journey with Charter
  ([below](#2-with-charter)) uses two artefacts from two owners: Charter's
  Python client, installed through Core's release index as the `charter`
  extra (Core PR #8334, open), and the Charter service, which the consumer
  provisions and points Core at. Today the consumer provisions Charter by
  hand. No Charter installer exists, and the jar-only release that Charter
  ADR-0090 describes has not been published.
- **Interpretation.** For 4.0.0, the distribution question in #8363 is
  mainly about the Charter journey, not about Core-delivered binaries. That
  journey's gaps belong to Charter and to the composed offering's
  documentation, not to a new Core mechanism.
- **Proposal.** Close #8363 for 4.0.0 with:
  - a stated negative guarantee for Core ("the Core CLI needs no service");
  - a documented, qualified governed journey that composes the owners'
    released artefacts;
  - release evidence that tests what a consumer receives.

  Put write-service distribution with the write-service cut-over (Core
  #6195). The Operator decides whether that is successor work. The
  [decisions for the Architect](#decisions-for-the-architect) are below.
- **Challenge to the brief.** The Charter ruling of 18 December assumes "an
  independently useful installation arrangement". Charter's own records
  still say the aggregator provisions Charter and initiates registration
  (Charter #773). Charter ADR-0065 D3 still refuses registration of the
  foundation pack. The arrangement is unbuilt and its owner's records have
  not caught up ([tensions](#tensions-and-challenges)).

## 1. Which journeys need a service artefact

| Journey | Service artefact needed in 4.0.0? | Evidence (observation) |
|---|---|---|
| Core CLI alone, ungoverned | None | The event bridge defaults to `LocalFileEventBridge` (`src/specify_cli/events/event_bridge.py`). `bind_event_bridge` (`src/runtime/next/_internal_runtime/events.py:300`) has no caller. |
| Core CLI alone, no Charter pointer | None | Without `.kittify/charter/charter-service.json`, the project is `NotEstablished` and Core runs unchanged (`src/specify_cli/core/governance_provider.py`). |
| Core with Charter (governed) | The Charter service and its Python client, both from Charter | On `main`, `_ask` always returns `CHARTER_CLIENT_MISSING` (`governance_provider.py:170-178`). PR #8334 adds the `charter` extra (`openkitty-charter-client==0.2.0rc5`) and `SPEC_KITTY_CHARTER_URL` / `SPEC_KITTY_CHARTER_TOKEN_FILE`. |
| Events write service | None in 4.0.0 as built | `pins/` holds no write-service pin. The write-service protocol is a dead symbol until #6195 (`src/specify_cli/status/write_service_protocol.py`). |
| Events read service | None for consumers | It is pinned for CI conformance only, and the CLI never launches it (Core ADR 2026-10-29-1 D-6; `policies.py:60`). |
| Air-gapped | The CLI wheel and its dependencies. With Charter, also the Charter jar, packs and Java 25. | `spec-kitty service fetch --offline` and `SPEC_KITTY_SERVICE_ASSET_DIR` work, but nothing in the consumer path uses them, because no launchable service is pinned. |

**Observation.** `ServiceLauncher.ensure()` is the only start path. Nothing
in production calls it. The only `ServiceLauncher(` call is `service stop`
(`src/specify_cli/cli/commands/service.py:294`). With no launchable pin,
`spec-kitty service fetch --all` prints "No service is pinned in this
spec-kitty version yet." (`service.py:53`).

**Interpretation.** For 4.0.0, the honest answer to #8363's first question
is that Core delivers no service to any consumer journey. The empty
companion harmed no journey, because no journey needed it. The defect was
in the release evidence: it checked consistency with the pins, not what a
consumer receives.

## 2. How the components distribute today

### Charter

- **Observation (release).**
  - The newest published service release is `service-v0.1.0-rc.4`
    (17 December). It predates ADR-0090 and still carries native builds for
    four targets, plus the jar and `pack-doctor`.
  - `service-v0.1.0-rc.5` is tagged but was never published: its macOS
    native build timed out.
  - The first jar-only release, `service-v0.1.0-rc.6`, waits for the
    Operator's tags (Charter #805).
  - Contracts ship on their own tag lines. `contract-charter-v0.2.0-rc.5`
    carries the Java client, the Python wheel `openkitty_charter_client`
    and per-file `.sha256` files.
- **Observation (run).**
  - Java 25 or later (ADR-0090).
  - Started with `CHARTER_TOKEN=… java -jar … --configRootLocation=<dir> [--server.port=N]`.
  - Listens on loopback only. The default port is 0, and the chosen port
    appears only in a log line (`docs/guides/run-the-service.md`).
  - ADR-0086: "the deployer decides how the charter service runs". A
    CLI-started service is "supported, not a prerequisite".
- **Observation (install).**
  - No installer, install script, published container image or
    registration step exists. Container image #234 is still open.
  - The planned M1 "personal start script" and its `~/.charter` interface
    (`pid`, `port`, `jar`) are not built
    (`docs/plans/charter-delivery-2026-12-01.md`).
  - The foundation pack cannot be registered. ADR-0065 D3 makes only org
    and project packs writable, and #773, which asks to reconsider that,
    is open. The only route is copying files into `<config-root>/packs/`.
  - Registration is off by default (`charter.registration.enabled`).
- **Observation (readiness).** No published Charter release reads the
  current Open Packs release (#804, open).

### Events

The Events session answered on 19 December; the repository was read as well.

- **Observation (release).**
  - `service-v0.1.0-rc.5` (published 18 December, pre-release) carries both
    services, `mission-status-api` (read) and `command-cli` (write). Each
    has natives for four targets and a jar.
  - It also carries the contract bundles, contract tools and conformance
    fixtures, a `.sha256` per asset, `SHA256SUMS`, and a build-provenance
    attestation for every asset.
  - The write service has been released since rc.2.
  - The next release drops the macOS natives (ADR-0009, #353). It is gated
    on a macOS jar journey on Temurin 25 (#360).
- **Observation (run).**
  - The write service runs as `<binary> serve --git-common-dir <abs>`, one
    instance per git common dir.
  - It publishes `<gcd>/spec-kitty-write-service/endpoint.json` with the
    port and a bearer token (`contracts/mission-write/LAUNCHER.md`). A
    client finds it through that file, whoever started it.
  - The read service is told its root and port on its command line and
    publishes no endpoint file.
- **Observation (install).**
  - There is no install arrangement. The documented journeys
    (`docs/guides/running-the-service.md`) are:
    - download an asset, verify its checksum and attestation, and run it;
    - run the jar on Java 25;
    - build from source.
  - No open Events issue concerns a consumer install journey.
  - **Interpretation.** Events expects consumers to fetch its release
    assets.
- **Observation (drift, Events-owned).** Events'
  `service/command-cli/README.md` ("How core binds it") still lists the
  entry-point slot that Core retired on 19 December.

### Core

- **Observation (pins and fetch).**
  - Core pins services by tag and per-asset sha256 (`pins/*.source.yaml`).
    It fetches and verifies on first use, or through `spec-kitty service
    fetch` and `SPEC_KITTY_SERVICE_ASSET_DIR` (ADR 2026-10-29-1 D-3, D-4).
  - Every user of this machinery today is a developer, CI or a release
    maintainer.
- **Observation (index).**
  - The release index (Core ADR 2026-12-15-1) lists Core's own wheels.
  - It also lists two other owners' Python distributions: the
    `spec-kitty-events` wheel and Charter's `openkitty-charter-client`.
  - Each file is listed by its original release-asset URL and the owner's
    checksum, and nothing is copied.
  - It lists no jar or native binary.
- **Observation (release evidence).**
  - `release.yml` waits until the index lists the new CLI files. It then
    installs `spec-kitty-cli==X` from the index and runs
    `spec-kitty --version` (`scripts/release/check_exact_install.py`).
  - The service steps fetch the read-service pin and check that it is
    consistent.
  - No step installs the `charter` extra, needs Java, or runs a service.

## 3. Using services provisioned independently

- **Charter.**
  - **Observation.** With PR #8334, the consumer names the service in
    `SPEC_KITTY_CHARTER_URL` and the token in
    `SPEC_KITTY_CHARTER_TOKEN_FILE`, and the activation in
    `.kittify/charter/charter-service.json`.
  - **Observation.** Core checks the contract version at the handshake and
    refuses, with a named code, when the service is absent or mismatched.
  - **Interpretation.** Core already consumes an independently provisioned
    Charter. It needs no knowledge of how Charter was installed.
  - **Hypothesis.** Charter M1's `~/.charter` port file could later spare
    the consumer the URL. That would be a convenience offered by Charter,
    not a Core mechanism.
- **Events write service.**
  - **Observation.** The endpoint file is the discovery contract, so an
    independently started write service would be found, whoever started
    it.
  - **Observation.** Core's launcher still resolves its own binary from
    its pin when it needs to start one.
- **Events read service.** **Observation.** Not consumed by the CLI.

## 4. Options for the composed 4.0.0 journey

The disposition rules out recreating the companion, a compulsory
provisioning service, and service-specific implementation knowledge in Core.

| Option | What it is | Reading |
|---|---|---|
| **A. A documented, composed journey with consumer-facing release evidence** | Core's install guide gains a "Spec Kitty with Charter" journey. It installs `spec-kitty-cli[charter]` from the index, follows Charter's own release or install guide for the service (Java 25, jar, packs), and points Core at the service. The release checks what a consumer gets: the CLI and the `charter` extra install from the index, and the CLI runs with no service. | **Proposal**, for 4.0.0. It uses only existing mechanisms: the index, the owners' releases, and the pointer and env of #8334. It adds no machinery. |
| **B. A composition manifest** | Each Spec Kitty release states which component releases were qualified together (Charter service tag, contract and client version, Open Packs release, Events release), as data in the release notes or a release asset. | **Hypothesis**: useful for reproducible provisioning, which the 14 December Q6 closeout asks for ("Preserve independent releases, reproducible provisioning"). It is a product-composition artefact, not Core execution knowledge. It needs a ruling on where it lives. **Ruled on 20 December**: product composition in the spec-kitty repository, in existing release records and qualification evidence; no separate compatibility infrastructure ([rulings](#decision-4-the-composition-manifest)). |
| **C. A composed install script** | A script that runs each owner's installer in turn. | **Interpretation**: premature. There is no owner installer to compose yet. Charter M1 comes first. **Ruled on 20 December**: an installer is not a 4.0.0 prerequisite ([rulings](#decision-3-the-charter-installation-arrangement)). |
| **D. Core or the index distributes jars or natives** | Listing service binaries on the release index, or a Core command that installs Charter or Events. | **Interpretation** (as first written): rejected, because it would recreate the companion under another name. **Corrected by answer E**: "Do not categorically prohibit distribution of JARs, native executables or other service artefacts." Read now as *not needed for 4.0.0; not prohibited*. Any such distribution waits for an established consumer need (answer A3). |

## Decisions for the Architect

These are consequential and are returned rather than decided here.

1. **The 4.0.0 guarantee.** Is it the negative Core guarantee plus a
   documented and qualified governed journey with Charter (option A)? Is
   that journey release-gating? The Saving Grace Mission's "Wait for
   Charter" gate already holds stable 4.0.0 until a Charter release runs a
   governed project end to end.
2. **Write-service distribution.** Is it successor work coupled to #6195,
   as #8363's own question 4 asks?
   - **Proposal** (as first written). A guard: no launchable service is
     pinned in a release unless a production path starts it. **Corrected
     by answer A3**, which says not to make Core's launching a
     precondition. Restated: no acquiring, pinning or bundling of service
     artefacts without an established consumer need.
   - **Interpretation.** Without that guard, vendoring the released
     `command-cli` before #6195 binds it would repeat #8363 exactly:
     artefacts consistent with the pins that give the consumer nothing.
3. **The Charter installation arrangement in the 4.0.0 timeframe.** Is a
   Charter-owned installer (Charter M1 or equivalent) a 4.0.0
   prerequisite? Or is the hand-run guide, once qualified under ADR-0010,
   enough for 4.0.0? Either way, registering the foundation pack needs a
   ruling on Charter #773 (ADR-0065 D3).
4. **A composition manifest (option B).** Is it wanted, and is the
   spec-kitty repository's product-composition role the right owner? The
   disposition already gives that role to the repository, not to the Core
   execution capability.

## The Architect's answers (19 December 2026)

**Decision.** The Architect gave these answers in a second disposition on
19 December 2026, at about 20:20 UTC, in the Custodian Lab dispatcher's
session. They are quoted verbatim as the dispatcher relayed them (record
sha256 `6a14f6cb…9f2df8`); the conversation itself was not read.

- **A1, the release identity.** "4.0.0 refers to the Core CLI release. A
  composed Spec Kitty product distribution may acquire its own release
  identity as the ecosystem evolves. These releases need not be
  synchronised."
- **A2, the 4.0.0 guarantee.** "Ratified. Core 4.0.0 must demonstrate:
  Standalone undertaking execution without requiring an active external
  service. Governed undertaking execution against an actual released
  Charter service. A documented and qualified consumer journey for
  connecting Core to Charter. Successful Charter integration is a release
  gate for Core 4.0.0. Automated Charter installation, service lifecycle
  management and integrated ecosystem provisioning are not release
  prerequisites."
- **A3, Events.** "Integration with the independently deployed Events
  services is successor work and does not gate 4.0.0. The existing use of
  the Events library may remain. The successor release version is not
  predetermined. Establish it according to the actual scope and
  compatibility implications of the work. Do not acquire, pin or bundle
  service artefacts without an established consumer need. Do not introduce
  a requirement that Core itself must launch a service before that service
  may be distributed or included in a composed product offering."
- **B4, the Charter installer.** "A documented and qualified manual Charter
  installation journey is sufficient for 4.0.0. An installer is desirable
  but is not a release gate."
- **C8, the composition manifest.** "A declarative record of component
  releases qualified together is desirable for composed product offerings.
  It is not a mandatory artefact for every Core CLI release, nor a new
  prerequisite for 4.0.0. Prefer simple documentation or declarative data
  initially. Establish any further machinery through demonstrated consumer
  needs."
- **E, what proceeds.** "Proceed with: Qualification of the documented
  "[charter]" consumer journey. Removal of stale service-distribution and
  command documentation. Referral of outdated Events documentation to its
  owners. Do not categorically prohibit distribution of JARs, native
  executables or other service artefacts. Retiring the companion wheel
  removes an unnecessary coupling; it does not prohibit independently
  distributed components or convenient composed distributions. Resolve
  #8363 against the agreed 4.0.0 release boundary. Do not broaden its scope
  into delivering the eventual integrated ecosystem installer."

**Interpretation: the resolved 4.0.0 boundary for #8363.**

- **Gates 4.0.0:**
  - standalone execution with no active service;
  - governed execution against a *released* Charter service;
  - a documented, qualified consumer journey (`[charter]` extra, pointer,
    environment variables) with a manual Charter installation.
- **Proceeds without gating, under E:** the removal of stale Core
  service-distribution and command documentation, and the referral of the
  Events README drift.
- **Not 4.0.0:** Events service integration, any installer, service
  lifecycle management, a composition manifest, and pinning or bundling
  without a consumer need.

## The Architect's rulings of 20 December 2026

**Decision.** The Architect gave these rulings on 20 December 2026,
directly to the Wayfinder landing session of Operation Cloud Kitty, under
the heading "#96 — Distribution". The session received them first-hand.
They are recorded in the
[source record of 20 December](../../context/architect-rulings-2026-12-20-outstanding-decisions.md).
The Architect asked that this record be reconciled with "the Operator's
existing rulings", and stated them as follows. Each ruling is quoted
verbatim and paired with the decision it answers.

### Decision 1: the 4.0.0 guarantee

> "A documented and qualified governed journey using the released Charter
> service is a 4.0.0 prerequisite."

- **Agrees with** answer A2 of 19 December ("Governed undertaking
  execution against an actual released Charter service. A documented and
  qualified consumer journey for connecting Core to Charter") and with
  proposed ADR-0011, section 5.
- **What follows.** Option A stands as the 4.0.0 journey. The question
  "Is that journey release-gating?" is answered: yes.
- **Read with.** The Forward Bearings disposition of 20 December holds
  that "A pinned, published Charter release candidate is acceptable for
  qualifying Core 4.0.0"
  ([source record](../../context/architect-disposition-2026-12-20-forward-bearings.md)).
  This record does not decide whether "the released Charter service"
  includes such a candidate. It reads the two together and leaves the
  reading to the Architect.

### Decision 2: write-service distribution

> "Events write-service integration and distribution may follow in a
> subsequent release."

- **Agrees with** answer A3 ("successor work and does not gate 4.0.0";
  "The successor release version is not predetermined").
- **What follows.** Write-service distribution is successor work,
  coupled to the write-service cut-over (Core #6195) as proposed. The
  guard stays as corrected by A3: no acquiring, pinning or bundling of
  service artefacts without an established consumer need.

### Decision 3: the Charter installation arrangement

> "A dedicated installer is not a 4.0.0 prerequisite. A documented,
> qualified manual journey is sufficient."

> "Charter owns Pack registration and governance establishment. Recover
> the precise outstanding question in Charter #773."

- **Agrees with** answer B4 ("A documented and qualified manual Charter
  installation journey is sufficient for 4.0.0. An installer is desirable
  but is not a release gate") and with proposed ADR-0011, section 4.
- **What follows.** Charter M1, or an equivalent installer, is not on the
  4.0.0 path. Option C (a composed install script) stays premature and
  is not commissioned.
- **Ownership.** The ruling places pack registration and governance
  establishment with Charter. That matches B5 ("The standard Charter
  installation journey should acquire and register the foundation pack by
  default") and leaves product composition able to *initiate*
  registration through Charter's capabilities (B5, B6). The 14 December
  Q6 allocation that Charter #773 still states, the aggregator's
  "initiation of offering registration", is read with this as initiation,
  not ownership ([tensions](#tensions-and-challenges)).

**The outstanding question in Charter #773, recovered.** *Evidence:*
open-kitty/spec-kitty-charter issue 773 and its comment of 19 December
2026 (Op `01MA89ESXGH5H07ZSPCVXYYF3A`, read at Charter `main`
`956ec7184`), read through the API on 20 December 2026; the issue was last
updated at 2026-12-19T23:20Z.

- **The issue.** #773 asks for Charter ADR-0065 D3 to be reconsidered.
  D3 reads: "The `pack_level` of the staged pack must be `org` or
  `project`; built-in is read-only (`409 registration_conflict`)." It
  refuses registration of built-in-level packs. Seven of the nineteen Open
  Packs packs are built-in level, `foundation` among them. The
  development packs at org level depend on them.
- **Already excluded.** Option 4, keeping D3 and placing files, is
  excluded by Q5 of 14 December ("no second provisioning path").
- **No ruling is recorded** on #773.
- **What the ownership ruling settles.** Charter owns registration. It
  does not answer the six questions the comment puts:
  1. Is D3 amended by separating the level from writability (Option 1)?
     Or is it superseded with a renamed level, for example `foundational`
     (Option 2)?
  2. May a foundational pack be uninstalled (sub-choice 1b)?
  3. Is a digest required for foundational sources (sub-choice 1a)?
  4. Does Charter carry explicitly configured first-start provisioning
     itself (Option 3)? Or does the aggregator call `POST /packs` after
     start, with B6's guarantees stated for the aggregator?
  5. A replacement release may add must-have items or locks to an
     activation's closure. Is the impact report enough, or is explicit
     confirmation needed?
  6. Do files placed by a deployer remain a supported route?
- **Needs the Architect's judgement: question 4.** The ownership ruling
  bears most directly on this question: who initiates first-start
  provisioning. B6 already says that "The standard distribution may
  configure foundation-pack registration on first startup, provided this
  does not become an intrinsic requirement of the Charter service". It
  also says that "The precise implementation remains a solution-design
  decision". This record does not infer an answer from either ruling.
  Questions 1 to 3, 5 and 6 are Charter's design questions under its own
  governance, unless the Architect takes them.

### Decision 4: the composition manifest

> "The responsibility for recording which released components have been
> qualified together belongs to product composition and distribution,
> currently allocated to the Spec Kitty repository. Use existing release
> records and qualification evidence. No separate compatibility
> infrastructure is commissioned."

- **Agrees with** answer C8 ("desirable for composed product offerings";
  "not a mandatory artefact for every Core CLI release, nor a new
  prerequisite for 4.0.0") and with the repository's product-composition
  role in proposed ADR-0011, section 2.
- **Refines option B.** The owner is product composition and distribution
  in the spec-kitty repository, not the Core execution capability. The
  record is kept in existing release records and qualification evidence,
  for example the release notes and the qualification record of the
  governed journey.
- **No longer proposed.** A separate manifest file, a dedicated release
  asset, or any other compatibility infrastructure ("No separate
  compatibility infrastructure is commissioned"). Option B's "or a release
  asset" is read accordingly.

### The 4.0.0 boundary for #8363, after both sets of rulings

The [interpretation above](#the-architects-answers-19-december-2026)
stands, with two changes:

- **Gates 4.0.0.** A documented, qualified governed journey with the
  released Charter service and a manual Charter installation.
- **Not 4.0.0.** Events write-service integration and distribution; any
  installer; separate compatibility infrastructure.
- **Recorded, without new machinery.** Which component releases were
  qualified together, in the spec-kitty repository's existing release
  records and qualification evidence.
- **Open, and outside #8363.** The ruling on Charter ADR-0065 D3 (#773).
  Without it, the standard installation journey cannot register the
  foundation pack through Charter's own provisioning.

## Proposed closure of #8363 (proposals)

*Written before the answers above; where they differ, the answers govern.*

None of these introduces a mechanism.

- **Core, for 4.0.0.**
  - Correct stale consumer text:
    - `docs/development/how-to/service-pins.md:70` says "the first command
      that needs a service fetches, verifies and starts it", but no command
      needs one.
    - `service-pins.md:83-84` describes a binary "provided by an installed
      package", the slot that was retired.
    - The unreleased upgrade note advises `spec-kitty service fetch` for
      offline installs, but there is nothing to fetch.
    - The `spec-kitty service` help.
  - State the negative guarantee in the install guide.
  - Extend the existing exact-install release check to install
    `spec-kitty-cli[charter]==X`.
  - ~~Add the "no dormant launchable pin" guard to the existing pin checks
    or the release checklist.~~ Corrected by answer A3: no acquiring,
    pinning or bundling without an established consumer need; launching is
    not a precondition.
- **Core, through PR #8334.** The `charter` extra that ADR 2026-12-15-1
  Amendment 2026-12-17 (b), `build_simple_index.py` and
  `RELEASE_CHECKLIST.md` already name. Until #8334 lands, those references
  describe an extra that does not exist.
- **Charter (asks, not prescriptions).**
  - A published jar-only release that reads current Open Packs (rc.6; #804).
  - A qualified JVM journey (ADR-0010).
  - A ruling on #773.
  - The installation arrangement of the 18 December ruling. **Observation.**
    No Charter issue tracks it yet.
- **Events.** Correct the "How core binds it" README. Nothing else for
  4.0.0.

## Tensions and challenges

- **Who provisions Charter and registers the foundation pack.**
  - The 14 December Q6 closeout gives the aggregator "component
    acquisition, service provisioning and initiation of offering
    registration".
  - The 18 December ruling gives Charter an independently useful
    installation arrangement that "provisions and registers the foundation
    pack", which aggregation "may compose".
  - Charter #773 still states the first allocation.
  - **Interpretation.** The later ruling governs. The sister reconciliation
    of Wayfinder (disposition, section 3) covers this allocation, so this
    record does not edit those pages.
- **"Registers" is blocked by Charter's own decision.** ADR-0065 D3 refuses
  registration of the foundation pack today.
- **The brief's premise.** The brief speaks of Charter's "own installer
  direction". **Observation.** That direction is a ruling, not yet a design
  or an issue in Charter.
- **ADR-0010 open question 1 (qualification) decides what "a usable 4.0.0
  journey" means for Charter.** **Interpretation.** A documented
  prerequisite and a scripted start-and-check per OS would satisfy option
  A. A consumer walk-through would go further.

## Limits

- One session and the three subagents it started. They are not independent
  of each other.
- The key observations were re-read first-hand by the session:
  - the launcher's callers;
  - the pins;
  - the absence of a `charter` extra on `main`;
  - `governance_provider._ask`;
  - the Charter releases and ADR-0065 D3;
  - the M1 plan;
  - #773;
  - the release workflow's install check.
- Events' issues and releases were not read through the API. They come from
  the Events session's relay and the repository.
- PR #8334 was read from its description, not run.
- Nothing was installed or run on any OS. No Java journey was exercised.
- RC9's historical distribution is out of scope.
