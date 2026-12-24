---
okf_version: "0.2"
title: "Operation Front Door II: a proposed frontend architecture"
description: "Component layers on Atomic Design, transport-free service ports, feature-local reactive state, and a composition ladder from one app to an optional Kitty Studio. A proposal, not a decision."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, front-door-ii, frontend, atomic-design, reactive-state, composition, kitty-studio]
related:
  - research/operation-front-door-ii-2026-12
  - research/operation-front-door-ii-2026-12/debrief
  - research/operation-front-door-ii-2026-12/evidence
  - architecture/logical-architecture
  - architecture/invariants
audience:
  - profile: architect
    guidance_text: A proposed solution shape for Charter administration and a later Kitty Studio, kept inside the existing boundaries. The direction the Operator gave is marked as such; everything else is a proposal for you to accept, change or reject.
  - profile: kitty-maintainer
    guidance_text: How components, feature state, service ports and composition would be arranged if the slices go ahead, with the triggers for each step up. It authorises no implementation.
---

# Operation Front Door II: a proposed frontend architecture

*Architectural proposal, 24 December 2026. Solution design for the
"Awareness and presentation" responsibility. It describes neither Charter's
nor Events' contracts, which their components own
([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).
The framework comparisons are from general knowledge and are marked as such.
Evidence is cited from the [debrief](./debrief.md) and the
[evidence](./evidence/README.md).*

## 1. What is direction and what is proposal

**The Operator's direction, as relayed on 24 December 2026, not ratified by
the Architect.** It is in the [commission](./commission.md), transcribed from
a diagram:

- Kitty Studio is an optional composition host. It contains Pack Composer
  (Charter administration) and Mission Status (operational observability).
- Beneath them sits a shared atomic component library: tokens, atoms,
  molecules and organisms.
- Beneath that are two reactive service adapters, Charter feature state and
  Mission feature state.
- They sit on the Charter API (definitions and governance) and the Events API
  (the ledger and status projections).
- "Frontend events express user intentions and changes in view state, whereas
  the Events ledger records operational facts."

The commission also directs:
- Atomic Design for components;
- that presentation receives data and communicates intentions without owning
  service interactions or governance decisions;
- that no universal event bus, central store or orchestration framework is
  presumed;
- that Kitty Studio is not a prerequisite for the instruments.

**Already Decided or Candidate in Wayfinder.** A community-built interface may
consume Charter and the ledger independently. It decides no transition, and
nothing is prescribed between it and what it reads
([logical architecture](../../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)).
[INV-04](../../architecture/invariants.md#inv-04-presentation-holds-no-authoritative-state)
(Candidate) says presentation holds no authoritative state and submits
intent to whoever is entitled to decide.

**Decided since, as relayed** (the Operator acting as Architect, with
K4::Navigator, 24 December 2026; [disposition](../../context/architect-disposition-2026-12-24-front-door-ii.md)). Q-10: "Angular initially, Atomic
Design, feature-local signals and RxJS where useful. Defer shared packaging
and federation decisions until justified by actual consumers." Q-9: no
temporary lane-bound Mission Status adapter. Also: "The research's
implementation options are not mandatory requirements: intent tables,
universal Result wrappers and contract-pin enforcement."

**Everything else below is proposal.** The intent table (§5), the Result
wrappers and the contract pin (§4) are options, not requirements. §8's
stopgap alternative was rejected by the Q-9 disposition.

## 2. The arrangement

```mermaid
flowchart TB
    subgraph HOST["Kitty Studio, optional host (S7): navigation, connection context"]
        direction LR
        PC["Charter administration<br/>feature module (S2–S4)"]
        MS["Mission Status<br/>feature module (S6)"]
    end
    subgraph LIB["Shared presentation package (S5)"]
        ORG["organisms: data in, intentions out"]
        MOL["molecules"]
        ATM["atoms"]
        TOK["design tokens"]
    end
    CFS["Charter feature state<br/>signals; intent table"]
    MFS["Mission feature state<br/>signals; stream at the edge"]
    CP["Charter port<br/>transport-free; Result, never throws"]
    EP["Events port<br/>transport-free; Result, never throws"]
    LH["Stateless same-origin host<br/>scoped token; stores and decides nothing"]
    CH["Charter API<br/>definitions and governance"]
    EV["Events API<br/>facts and status projections"]

    PC --> ORG
    MS --> ORG
    ORG --> MOL --> ATM --> TOK
    PC --> CFS --> CP
    MS --> MFS --> EP
    CP --> LH
    EP --> LH
    LH --> CH
    LH --> EV
    MFS -. "definition named by a fact" .-> CP
```

*Proposal.* The arrows point from what depends on something to what it
depends on.

- Organisms never import feature state or ports. Pages connect them.
- Mission feature state asks the Charter port for the lifecycle definition a
  fact names. That is the only dependency between the features, and it goes
  through a port, not between stores.
- The same-origin host is there because both services refuse browsers
  ([debrief §5.1](./debrief.md#51-the-browser-constraint)). In a native shell
  it is the shell.
- No path writes to Events. An operational action, if a module ever offers
  one, goes to coordination, as the logical architecture already says.

## 3. Component layers, on Atomic Design

| Layer | Holds | May depend on | Must not | Seed from the incumbents (*observed*) |
|---|---|---|---|---|
| Tokens | Colour, type, space, radius and motion as CSS custom properties, light and dark | — | Hold literals elsewhere: styles reference tokens | Pack Composer `src/styles.css`; Ocelle's linted `--sk-*` rule as the discipline |
| Atoms | Button, badge, input, field, tooltip, icon, status chip | Tokens | Know any domain word | Pack Composer's helm primitives in use (26) |
| Molecules | Facet filter, chip overflow, breadcrumb, confirm dialog, error and loading states, a refusal line | Atoms | Fetch | Pack Composer `shared/` and chip and filter components |
| Organisms | Offering table, artefact view (with the sanitised Markdown renderer), effective-artefact table with state and reason, refusal and violation list, tension list, lifecycle board | Molecules | Fetch, inject services, decide | Pack Composer's per-kind renderers, re-mapped to Charter's DTOs |
| Feature modules | A domain's pages, feature state and port | Organisms, its port | Reach another feature's state | — (new) |
| Templates and pages | Layout, routing, connecting organisms to feature state | Feature modules | Hold domain logic | — (new) |
| Shell | Navigation, connection context, theme | Templates | Know a domain | Pack Composer's `app-shell`, minus the active-charter store |

**The organism contract** (*proposal*, after Ocelle's screen contract,
*observed*):
- data comes in as inputs;
- a `status` view state is one of `loading`, `ready`, `empty`, `refused` or
  `unavailable`;
- user intentions go out as typed outputs, for example `select(kind, id)`,
  `exclude(kind, id)` or `registerPreview(source)`;
- there is no I/O.

The distinction between domain-free presentation and domain organisms is
kept by folder and lint rule, not by convention.

**Proportionate extras** (*proposal*):

| Extra | When it earns its place |
|---|---|
| Accessibility | From S2: keyboard focus order, roles and landmarks tested per organism, as Ocelle does; automated checks when the package is shared |
| Theming | Light and dark from the incumbent tokens. A Kitty token set when a second module needs one |
| Component preview (Storybook or similar) | At S5, when the package has a second consumer: one story per view state |
| Documentation | The component manifest and stories, once shared. Before then, the code |
| Independent testing | Organisms as pure input/output units from S2; ports against fixtures generated from the pinned contract; one browser journey through the host |

## 4. Service interfaces

*Proposal.* One port per backend, owned by its feature:

- **Typed from the contract.** Types and fixtures are generated from a copy of
  the published OpenAPI document, pinned by digest, as Ocelle pins Events'.
  A gate fails when they are stale. The pin names a Charter contract release,
  never `main`.
- **Transport-free.** The port is an interface. Adapters: HTTP through the
  host, a fixture adapter for tests and design, and later a native-shell
  adapter. The HTTP adapter does not use the platform `fetch` on Node, which
  sends a header Charter refuses
  ([evidence E-2](./evidence/README.md#e-2-a-disposable-proof-of-concept)). In
  the browser it calls only the same-origin host.
- **Results, never throws.** Every call returns one of:
  - `ok(data, revision)`;
  - `refused(problem)`, carrying Charter's `code`, `violations`, `retryable`
    and text unchanged;
  - `unavailable(reason)`.

  This keeps "unavailable is not absent" (ADR-0007) visible to the page.
- **Concurrency is carried, not hidden.** The port returns the `ETag`. Writes
  send `If-Match`. A `412` surfaces as `refused(stale)`, and the feature asks
  the person to re-read. It never retries a write by itself.
- **Authority is the token's.** The host's token scope decides what the port
  can do. The port reads which scopes it has from refusals, never from a copy
  of Charter's rules.

## 5. Reactive state

### 5.1 What has to be modelled

| Concern | In Charter administration | In Mission Status |
|---|---|---|
| User intentions | Select, exclude, apply preset, register, preview | Filter, focus, open a history |
| Asynchronous interactions | Request and response; registration status polled until done | Request and response; a server-sent event stream for new facts |
| Feature-local state | The connection, the current activation and its revision, the last refusal | The Mission in view, its definition, its facts |
| Derived view state | Grouping by kind and state, filters, counts | States laid out from the definition; time since the last fact |
| Invalidation and refresh | After a write: re-read the activation and its effective set by the new revision. On `412`: re-read | On a stream gap or reconnection: re-read by cursor |
| Cross-module communication | The connection context, from the host | A link to a definition, through the Charter port |
| Error, loading, unavailable | Charter's refusal, rendered; unavailable, said plainly | The same, plus "the definition is unavailable; facts still shown" |

### 5.2 Mechanisms compared

*General knowledge, not verified here; the observations are marked.*

| Mechanism | Fits | Does not fit | Here |
|---|---|---|---|
| **Angular signals** (`signal`, `computed`, `effect`, `resource`) | Synchronous state and derived view state; request and response through `resource`/`httpResource`; fine-grained change detection | Event streams with time operators (debounce, retry with back-off, merging live streams) | *Observed:* Pack Composer is already signal-first (48 files). **Proposal:** the default for feature state |
| **RxJS** | Streams: server-sent events, polling until a terminal state, debounced search, cancellation | Holding state that a template reads. That job is now better done by signals | *Observed:* Pack Composer uses it only for debounced filters (6 files). **Proposal:** use it at the edges only, converted with `toSignal`. Charter offers no push channel, so heavy stream modelling would model events that do not exist |
| **NgRx SignalStore** | A structured feature store on signals, with conventions for several developers | One small app | **Proposal:** optional when a feature's state outgrows a service with signals |
| **NgRx Store / Redux** (a global store with actions) | Large apps that need one global action log or time travel | A design that wants feature-local state and no global bus | **Not proposed.** It would become the universal bus the commission says not to presume |
| **TanStack Query (Angular)** | Server-state caching, invalidation by key, deduplication | Anything that is not server state | **Proposal:** a candidate if invalidation logic grows; not needed at S2 |
| **A custom frontend event bus** | Decoupling modules that cannot share types | Modules in one workspace that can share a typed interface | **Not proposed** |

**Proposal.** Each feature has a small state service built on signals. It
exposes read-only signals and intention methods, and uses `resource` for
reads. It has a declarative **intent table** that maps each organism output to
one port call and the refreshes that follow. A table makes the frontend's
events, which are user intentions, inspectable. They are never persisted and
never sent to Events.

**Cross-module communication** goes through three things only:
- the URL;
- a host-provided context that holds the connection, the scope and the
  theme;
- the ports.

There is no shared mutable store between features.

## 6. Composition: the simplest arrangement and the ladder

*General knowledge for the costs; proposal for the choice.*

| Step | Arrangement | Take it when | Cost |
|---|---|---|---|
| **1 (now)** | One Angular workspace. The explorer app, with feature folders and the presentation layers kept apart by folders and lint | From S2 | Least |
| **2** | The same workspace as libraries: a presentation package, a Charter feature library, later a Mission feature library. Each feature also builds as a standalone app; the Studio host imports them at build time | A second module exists (S5, S6) | A workspace layout and a release convention |
| **3** | Web Components at chosen boundaries: an Angular feature exported as a custom element, or a Lit component library consumed by Angular | A non-Angular host must embed a module (a docs site, a native shell, Ocelle's shell), or Ocelle's Lit Mission components are adopted | Shadow-DOM theming, a weaker typed boundary, bundle size for Angular Elements |
| **4** | Runtime federation (for example Native Federation) | Modules are released by different owners on their own cadence, and the host must load them without a rebuild; or third-party plugins are wanted | Version skew of shared dependencies, manifest governance, harder testing and security review |

*Observed:* Ocelle Studio composes Lit packages at build time and uses no
federation. Its hosts are still placeholders. Its Mission components carry the
incumbent lane vocabulary in one defaults file. It is a pattern source, not
code to adopt as it stands.

**Proposal:** step 1 now, and step 2 when S6 starts. Angular consumes custom
elements natively. So if Mission Status reuses Ocelle-style Lit organisms, step
3 applies to those leaves only, and the host stays Angular. Which framework
the shared presentation layer uses is Q-10. It need not be settled before S5.

**Ownership** (*proposal*):
- the presentation package and the Studio host belong to whoever maintains
  the frontend;
- each feature module belongs with the frontend but is reviewed against its
  backend's contract;
- no frontend code lives in Charter's or Events' repositories, and no
  backend copies a frontend type.

**Authentication in the host.** The host holds a scoped token per backend, as
its deployer configures. Per-user identity is not the frontend's to invent
([debrief Q-2](./debrief.md#7-outstanding-questions)).

## 7. Where Pack Composer fits

*Proposal.* "Pack Composer" names the Charter administration feature module.
It is reconstructed selectively. The tokens, primitives, Markdown renderer
and generic molecules are harvested into steps 1 and 2. The server and
PocketBase retire. Where it lives, in the existing repository with a fresh
start or in a new one, is Q-3.

## 8. Mission Status and Events

*Observed:*
- Events' Mission Status contract closes over Core's nine lanes:
  `StatusLane`, sourced from Core's `Lane`. It has a fixed list of five phases,
  a `lifecycleStatus` derived from lane counts, and a closed list of seven
  event types, with unknown upstream types dropped.
- Status facts carry a `wpId` and from/to lanes, and no reference to the
  definition they were recorded under.
- Charter, by contrast, publishes authored lifecycles. Each state has an id,
  title, description, `terminal` and `outcome`; each transition has `from`,
  `to`, `event` and guards; and "no universal vocabulary applies".

**What a lifecycle-agnostic view needs** (*proposal*; the contracts belong to
Events and Charter):

- **From Events:** each fact names its subject by an opaque id, carries its
  state ids as open strings, and names its definition (pack, Mission Type,
  lifecycle, version or activation). Counts are keyed by state id. Unknown
  values are kept, not dropped.
- **From Charter:** resolution of that reference to the definition's states,
  initial state and transitions.
- **In the frontend:**
  - lay out states from the definition, in the order the definition gives;
  - show facts as recorded;
  - never decide whether a transition is legal;
  - say so when the definition is unavailable, and still show the facts, as
    the logical architecture requires;
  - keep apart the definition a fact was recorded under from governance that
    applies now.

*Unresolved dependency.* Events cannot yet say which definition governs a
record. Until it can, a Mission Status module either encodes the incumbent
lanes behind an adapter, as a stopgap with rework to follow, or waits. That
is Q-9.

## 9. A bounded proof of concept, done and next

- **Done** (*experimental*, [E-2](./evidence/README.md#e-2-a-disposable-proof-of-concept)):
  - a static page with pure presentation functions and one adapter that
    returns results and never throws;
  - a stateless same-origin host with a read-scoped token;
  - the offering, an activation and its effective artefacts read through it
    in Chromium;
  - a direct browser call refused;
  - a write refused by the host.
- **Next, if wanted:**
  - S2's offering table and artefact organism, reused in S3's activation
    view: component reuse inside one module;
  - a lifecycle board organism driven by a Charter Mission Type's lifecycle,
    fed with facts from a fixture adapter: reuse across modules.

  The second is a design aid only. It is not evidence of Events integration.
