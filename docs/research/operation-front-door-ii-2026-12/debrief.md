---
okf_version: "0.2"
title: "Operation Front Door II: the debrief"
description: "Pack Composer against Charter's API: what survives, what Charter covers, human and agent journeys, the browser constraint, agent guidance and MCP, effort, slices and open questions. Evidence and advice."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, front-door-ii, charter, pack-composer, kitty-studio, frontend, mcp, agent-skills]
related:
  - research/operation-front-door-ii-2026-12
  - research/operation-front-door-ii-2026-12/frontend-architecture
  - research/operation-front-door-ii-2026-12/commission
  - research/operation-front-door-ii-2026-12/evidence
  - architecture/logical-architecture
  - architecture/invariants
  - plans/open-decisions
  - research/operation-front-door-2026-12
  - research/operation-rosetta/r5-ecosystem-boundaries
audience:
  - profile: architect
    guidance_text: What a Charter frontend and agent administration can rest on today, the one constraint that shapes every option (Charter refuses browsers by design), and the questions left to you. Nothing here decides them.
  - profile: kitty-maintainer
    guidance_text: What of Pack Composer survives, what Charter's contract already covers, a demonstrated consumer interaction, and seven slices. It authorises no implementation.
---

# Operation Front Door II: the debrief

*Research evidence and advice, 24 December 2026. Not architecture, not
guidance and not a decision. Each claim carries one of the commission's tags:
**observed** (observed incumbent capability), **demonstrated** (demonstrated
API consumption), **experimental** (experimental feasibility), **proposal**
(architectural proposal) and **unresolved** (unresolved dependency). Charter
evidence was gathered at pre-release, from a local build of the rc.10
release head `6deb9453`. The raw evidence and the coordinator's verification
are in the [evidence](./evidence/README.md).*

## Dispositions, 24 December 2026

The Operator, acting as Architect, and K4::Navigator endorsed the principal
recommendations and disposed of Q-1 to Q-11. In the words cited for each:
"Operator and K4::Navigator disposition, 24 Dec 2026, relayed by the Root Dispatcher". The source record is the [disposition](../../context/architect-disposition-2026-12-24-front-door-ii.md). **All eleven questions are resolved.**
The dispositions are recorded in the
[worklist](../../plans/open-decisions.md#questions-left-by-operation-front-door-ii)
and in the
[logical architecture](../../architecture/logical-architecture.md#administering-charter-through-an-interface).
Below, the findings are kept as they were written. Where a disposition
changed a recommendation, it says so.

- The stateless host is accepted provisionally as a transport adapter.
- Delivery is local and single-operator first.
- `open-kitty/pack-composer` is retained and reconstructed selectively.
- No draft persistence.
- Open Packs' registration index is used for discovery.
- The frontend presents only what Charter provides.
- Charter owns its operational documentation, and Open Packs distributes
  skills and toolguides that point to it.
- MCP is deferred until usage shows a need.
- **No temporary lane-bound Mission Status adapter.** The Events contract is
  a preserved dependency.
- Angular, Atomic Design and feature-local signals, with RxJS where useful.
  Packaging and federation wait for consumers.
- The Operator is the first customer.

The research's implementation options (intent tables, universal Result
wrappers, contract-pin enforcement) are "not mandatory requirements".
Pre-release experimental evidence stays distinct from demonstrated
consumption of the released composition. No consumption of a released rc.10
has been demonstrated yet.

## Short answer

Accessible Charter administration is feasible on what Charter already
publishes. Reviving Pack Composer as it stands is not the way to get it.

**Charter's contract is ready.** It covers connecting, registering, browsing,
refusals, activation and effective governance with provenance. A disposable
pre-release instance was administered end to end over it. A fresh agent given
only an endpoint and a read token found what was in force, and was refused a
change for lack of scope, in nine requests. The agent's gap is reaching a
running, configured Charter, not using it.

**Pack Composer's server is a second governance system.** It keeps its own
PocketBase registry, activation state and conflict rule, and a hand-mirrored
copy of Core's bundle schema. All of it retires. What survives is part of its
Angular web UI: design tokens, primitives, a sanitised Markdown renderer, a
handful of molecules, and the artefact renderers once they are re-mapped.

**The recommendation is selective reconstruction.** That means a small fresh
frontend that takes those parts over, not a rehabilitation in place.

**One constraint shapes every option.** Charter refuses every browser
request, by an Accepted decision that cannot be switched off. Any web
frontend therefore needs something between the browser and Charter: a
stateless same-origin host holding a scoped token, a native shell, or a
change to Charter's decision. The proof of concept demonstrated the first.
Whether such a host counts as the "new backend" the commission rules out is
for the Operator and the Architect ([Q-1](#7-outstanding-questions)).

**For agents, guidance first; no MCP adapter now.** Recommended:
- a discoverable bootstrap and an administration toolguide, which consume the
  REST contract;
- Charter's own gate before any MCP ("a minimal read-only agent script and
  real usage come before an MCP adapter").

**Kitty Studio** is best kept as what the commission calls it: a prospective
composition. Proposed path:
- one Angular application now, with feature libraries behind transport-free
  ports;
- a shared component package once a second module exists;
- Web Components only when a non-Angular host must embed a module;
- runtime federation only when modules are released by different owners.

**Mission Status is blocked on Events' contract, not on the frontend.** That
contract closes over Core's nine lanes and names no definition. The
proposed architecture is on its [own page](./frontend-architecture.md).

## 1. Pack Composer: capabilities and obsolete dependencies

*Observed*, at `open-kitty/pack-composer@d40a8ba` (last commit 25 August
2026). Detail in [lens A](./evidence/lens-a-frontend.md) and
[lens D](./evidence/lens-d-opposed.md). Operation Rosetta's R5 §F8 and §F10 had
already found it stale, and this research confirms that.

| Part | What it is | Verdict |
|---|---|---|
| Go server on PocketBase | Collections `packs`, `pack_artifacts`, `pack_version_history`, `charters`, `charter_items`; its own `/api/charters/{id}/activate`, `/items/{id}/toggle`, `/grid`; ancestor resolution (`server/pack/resolve.go`); conflict detection by "(type,id) shared across packs" (`server/charter/conflict.go:35-41`); Core's bundle schema copied by value (`server/charter/bundle.go`); no authentication ("C-003: no auth this mission") | **Retire.** It is a competing registry, activation store and composition rule. Its conflict rule is coarser than Charter's, which settles sibling conflicts by settlement entries and dependency order (Charter ADR-0095) |
| CLI coupling | `spec-kitty doctrine pack validate` (removed), the `doctrine` Python package found through the CLI's shebang, file scanning by suffix, `org-charter.yaml` for identity | **Retire.** Every name is gone (R5 §F8) |
| Angular 22 web UI | About 11,000 lines of TypeScript and 62 components. Spartan "helm" primitives on Tailwind 4, signal-first state, Vitest. It builds; 2 of 498 tests fail on a jsdom `Blob` issue (relayed from lens A) | **Harvest selectively** (§2) |
| Data access | Six services, all bound to PocketBase collections or the Go routes | **Retire** |
| "Active charter" and client-side composition | `ActiveCharterStore`, `CharterMembershipService`, `add-to-charter-control`: the browser composes and holds an active charter | **Retire.** Composition and activation are Charter's ([Q-4](#7-outstanding-questions)) |

*Observed:* Charter's own documents still place "the pack composer" in
Team Kitty, as a reader of the Events *Mission Status Read API*. They do not
describe it as a Charter consumer (Charter `docs/context/product.md:50`).
Three sources gave three answers on this when R5 asked; the code now gives a
fourth ([Q-3](#7-outstanding-questions)).

## 2. Reusable components and boundaries

*Observed* for what each component injects; *proposal* for the verdict.

- **Reusable as they are.** These are presentation only:
  - the theme tokens (`src/styles.css`, shadcn-style CSS custom properties)
    and the theme selector;
  - the 26 helm primitives the app uses, out of 61 vendored;
  - `breadcrumb`, `confirm-dialog`, `error-state` and `loading-indicator`;
  - the chip-overflow molecules and the facet filter;
  - `markdown-content`, a fresh `Marked` instance whose output DOMPurify
    sanitises before binding.
- **To adapt.** These carry pre-service domain assumptions:
  - the pack table and filters (`origin`, `validation_status`, `source_path`,
    `org-charter.yaml` identity);
  - the per-kind artefact renderers, whose kind list includes the retired
    `mission_step_contract`;
  - the charter grid and its cards, which are keyed by a client-composed grid.
- **To retire.** All data access and every page; the "active charter" store
  and membership; the import dialog, which asks for "an absolute filesystem
  path to a local doctrine pack directory"; and export validation through
  CLI-produced headers.

*Interpretation (lens A):* the reusable share is roughly 15 to 25 per cent by
component count. The domain organisms and every page need rework either way.

**The boundary the reuse has to keep** (proposal, consistent with
[INV-04](../../architecture/invariants.md#inv-04-presentation-holds-no-authoritative-state)):
- Charter answers what is registered, what composes, what is in force and
  why, and who may change it.
- The frontend presents those answers and submits intentions.
- It keeps no registry, merges no packs, judges no conflict and decides no
  authority.

The specific risks are in [§5](#5-feasibility-effort-and-trade-offs).

## 3. Actual Charter API coverage

*Observed* in the contract by lens B, at tag `contract-charter-v0.2.0-rc.9`
and at `6deb9453`. The paths and operation ids are identical at the two refs
(81 operations); rc.10 adds one refusal, `422 lifecycle_edge_missing`.
*Demonstrated* where E-1 of the [evidence](./evidence/README.md#e-1-a-disposable-charter-instance-pre-release)
ran it.

| Journey step | Charter today | Status |
|---|---|---|
| 1. Connect | `GET /`, with HATEOAS links; `GET /info`, with versions and the pack schema table; `GET /openapi.yaml`; every answer carries `Charter-Contract-Version` | Supported, demonstrated |
| 2. Discover packs | Nothing lists what *could* be registered. Open Packs publishes a `registration-index-v<X.Y.Z>.json` with each release | **Unavailable in Charter.** A consumer can read Open Packs' index ([Q-5](#7-outstanding-questions)) |
| 2. Register | `POST /packs` from `git`, `https_archive` or `filesystem`; `PUT /packs/{id}` by upload; `?dryRun=true`; `202` plus a status to poll. Off by default (`charter.registration.enabled`) | Supported, demonstrated (dry run, refusal, success) |
| 3. Browse | `GET /offering` (packs in merge order, `dependsOn`, `registrationState`, `refusedClosures`); pack, document, artefacts, references, presets, and typed reads per kind | Supported, demonstrated. No `GET /packs` list: the offering is that list. Version history not examined |
| 3. Inspect definitions | Pack-scoped reads of profiles, skills, mission types, steps, skeletons and generic kinds; lifecycles are embedded in mission types | Supported; no separate lifecycle read |
| 4. Failures and conflicts | `application/problem+json`; a closed refusal-code enum with `retryable`; JSON-pointer `violations`; `refusedClosures` in the offering; `/tensions`, `/skipped`, `/graph` per activation | Supported, demonstrated (a pointer-addressed refusal; empty reports). A real conflict was not exercised |
| 4. Registration history | A registration's status is readable by id only; there is no list | **Gap.** A UI that showed past failures would have to keep ids itself, which is the start of a local governance store. Proposal: do not; show only the registration in hand |
| 5. Activation | Create, replace, delete; select and unselect; exclude and reactivate; apply a preset. Per-artefact writes need `If-Match` (`428` without it, `412` when stale) | Supported, demonstrated, including both refusals |
| 6. Effective governance and provenance | Per artefact: `packId`, `state`, `reason`, `required`, `policy`, `enforcement`, plus the activation's `revision` and `governanceFingerprint`; consultation context, action context, prompt, profile selection, vocabulary | Supported, demonstrated |
| 6. Merged effective result across packs | "Merging is not applied yet (#10, #11): the offering lists the packs, not a merged result" | **Unresolved** in Charter. The UI must wait, not merge |
| Source authoring | Charter does not author pack source. It writes four kinds into its own store (directive, paradigm, styleguide, toolguide), and relationships | Out of scope by design. Proposal: the UI exposes none of these writes at first ([§6](#6-recommended-minimal-useful-implementation)) |

**Authority** (*observed*, Charter ADR-0087, *Accepted*):
- Five scopes: `offering:read`, `offering:publish`, `activation:read`,
  `activation:compose` and `activation:modify`.
- `modify` cannot undo an established choice; `compose` can. *Demonstrated:* a
  read token's write was refused `403 scope_missing`.
- Scopes apply per operation, not per activation: any `activation:read` token
  reads every activation.
- Tokens are configured by the deployer. No issuer or login exists (ADR-0034,
  ADR-0087).

**Administration of registered packs vs authoring pack source.** These stay
apart. Authoring and versioning pack source happen in the pack's repository:
Open Packs, or a team's own. Its checks are `pack-doctor` (the same codes and
words as registration, Charter ADR-0083) and its CI. The frontend administers
what Charter holds: registration, the offering and activations. A future
authoring aid is a separate instrument over git, not a Charter feature.

## 4. Human and agent journeys

### 4.1 The human journey

*Proposal*, over the coverage in §3:

1. **Connect.** A local host the person starts holds the URL and a token of
   the scope they choose. The page reads `/info`, says which contract and pack
   schema versions it is talking to, and says plainly when Charter is
   unavailable. Unavailable is not the same as absent, which follows
   [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md).
2. **Discover and register.** Choose from Open Packs' registration index, or
   name a git or archive source. Preview with `dryRun`, register, and follow
   the status to `succeeded` or `refused`.
3. **Browse.** The offering in merge order, a pack's artefacts by kind, an
   artefact's rendered content and references.
4. **Understand failures.** Render the problem's `violations` by pointer,
   `refusedClosures` by code and pack, and an activation's tensions and skipped
   buckets. Every explanation is Charter's text.
5. **Activate.** Create, select, exclude and apply a preset, carrying the
   `ETag`. A `412` asks the person to re-read, and is never silently retried.
6. **Inspect.** The effective set, with state, reason, policy and pack for
   each artefact; the action context a performer would receive.

The browser constraint in §5 decides where step 1's host runs.

### 4.2 The agent journey

*Demonstrated* in the [unguided agent trial](./evidence/agent-trial.md). A fresh
agent had only an endpoint, a token file and the instruction to use the shell.
It answered all four questions in nine requests:
- the 308 from `/api/v1` led it to the root;
- the root's links led it to the offering, the activations and the contract;
- the contract gave it the scopes, `If-Match` and the body schema;
- its one write was refused `403 scope_missing`, naming the scope, and it did
  not retry.

It had two points of friction:
- the root's `activations` link names only `POST`;
- the contract is about 1.4 MB, so the agent searched it rather than reading
  it.

The trial tested an agent that already *had* a running service. The
undocumented knowledge an agent lacks comes before that (*observed*):
- how to obtain Charter: a jar from a release, Java 25;
- how to start it: a random loopback port unless one is given, and
  registration off by default;
- where its token is;
- that the foundation packs must be registered first, at a schema version
  Charter reads.

No well-known port or discovery file exists. Nothing tells an agent outside
a governed project that Charter exists. Front Door I and Open Reach found
the same: **reach, not interfaces**.

*Observed:* RC9's shipped `spk-charter-*` skills describe the in-process
Python service, not Charter's service. Open Packs has no skill or toolguide
for the service. Charter's own guides (`run-the-service`,
`consult-a-charter-without-a-mission`, `generate-a-client`) are the best
existing material, and they are written for people.

## 5. Feasibility, effort and trade-offs

### 5.1 The browser constraint

*Observed and demonstrated:*
- Charter's guard refuses any request carrying `Origin`, `Sec-Fetch-Site` or
  `Sec-Fetch-Mode`, valid token or not. Charter ADR-0018 D9 says "The browser
  checks are always on", and ADR-0087 (*Accepted*) keeps them.
- Charter sends no CORS headers, so a page cannot call Charter directly.
- Node's built-in `fetch` adds `Sec-Fetch-Mode: cors` on its own and is
  refused too.
- Events' read service has the same posture (loopback only, Host and Origin
  guard, "no allowed-origin configuration").

The guard exists against DNS rebinding and against cross-site use of a local
token. It is a deliberate security property, not an omission.

| Option | What it is | Keeps | Costs |
|---|---|---|---|
| **A. A stateless same-origin host** (demonstrated) | A small process the person runs: it serves the static frontend, forwards to Charter over plain HTTP with a scoped token, and stores and decides nothing | Charter's guard unchanged. The token never reaches the browser | A process to run. The token's scope is the whole authority, so a host shared by several people shares one authority |
| B. A native shell | The same host inside a desktop application (Tauri, Electron), as Ocelle's `kitty-core` does for Events | As A | A desktop distribution per OS |
| C. A browser mode in Charter | An opt-in allowed-origin list and CORS | One process fewer | Reopens ADR-0018 D9 and ADR-0087 against rebinding, and puts a token in browser storage. Charter's decision, not this commission's |
| D. Charter serves the frontend | Static files from the service | One process | Still refused: a same-origin `fetch` carries `Sec-Fetch-*`. Needs C as well |

**Proposal: A.** It is the only option that changes nothing in Charter. Under
INV-04 it is presentation's adapter, not a backend: it holds no
authoritative state and decides nothing, like the "local host" the record's
direction allows a builder to choose ("an interface's builder may still choose
one for their own reasons; it is then theirs, and derived",
[logical architecture](../../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)).

Whether the Operator's "no new backend" admits it was the Operator's to say
([Q-1](#7-outstanding-questions)). The Operator answered first-hand in the research
session on 24 December 2026: "Host is acceptable for now, we can revisit this
later". The answer is provisional, and the question stays open for the Architect. A *hosted*, multi-user frontend is another
matter. It would press for per-user and per-activation authorisation, which
Charter defers (ADR-0034, #396). Building it in the host would re-decide
ADR-0087's authorities outside Charter ([Q-2](#7-outstanding-questions)).

### 5.2 Where a frontend would drift into authority

*Proposal*, from lens D's analysis, checked.

| Temptation | Why it arises | Guard |
|---|---|---|
| Merging packs in the client | The offering does not merge yet (#10, #11) | Show the offering and the per-activation effective reads only; say that a merged view is not available |
| Keeping registration history | No list of registrations | Show the registration in hand; history is Charter's to offer |
| Judging conflicts | Pack Composer already does | Render `refusedClosures`, tensions and refusals verbatim |
| Per-user permissions in the host | Scopes are per operation | Local, single-deployer use until Charter decides authorisation |
| A "draft activation" in the browser | Pack Composer's "charter draft" | Selection held in view state until submitted; if drafts need persistence, they are Charter's ([Q-4](#7-outstanding-questions)) |
| Recomputing Mission states | Derived Mission states exist only in Core code, and Events' projection is lane-bound | Mission Status waits for a published projection (§8 of the [architecture](./frontend-architecture.md#8-mission-status-and-events)) |

### 5.3 Rehabilitation against reconstruction

*Interpretation*: relative sizes, not estimates. Nothing was built beyond the
proof of concept.

| | Selective rehabilitation in place | Selective reconstruction (recommended) |
|---|---|---|
| Start | The Angular app with its pages, store and models | An empty Angular workspace, with the harvested parts copied in |
| Work | Replace six data services. Rewrite every page and remove the composition flows (the bulk of the logic). Re-map models and the kind list. Fix two tests, a budget breach (870 kB against 500 kB) and 58 audit findings | A generated client and transport-free ports, a few organisms (offering, artefact, activation, refusal) and pages |
| Risk | Pre-service assumptions survive in the organisms' inputs, and the browser remains the composition authority by default | Lower; reuses the same presentation parts |
| Relative size | Medium to large | Small to medium |

## 6. Recommended minimal useful implementation

*Proposal.* Sequenced as independently useful slices. None is a release
prerequisite, and rc.11 is a possible horizon, not a commitment.

| Slice | What | Useful on its own because | Depends on |
|---|---|---|---|
| **S0** | Not this work: Charter rc.10 published, and an Open Packs release at pack schema 2.0 | Without it a fresh rc.10 has no foundation content (*unresolved*, E-1) | Charter, Open Packs |
| **S1** | **Agent guidance.** Charter's how-to, written for agents: get and start it, find the token, register the foundation packs, then an administration toolguide (scopes, `ETag`/`If-Match`, `dryRun`, problem codes, the Node `fetch` pitfall). Plus one entry pointer that is reachable without Charter | Closes the gap the trial found, at the cost of documents | S0 for accuracy |
| **S2** | **A read-only Charter explorer.** A fresh Angular app with harvested parts; a generated client over a non-`fetch` transport; the stateless host with a read-scoped token. Connect, offering, packs, artefacts, activations, effective set with provenance, tensions, skipped, refusals | A human can see what is registered and in force, and why. Writes nothing | Q-1 |
| **S3** | **Activation management.** Select, unselect, exclude and apply a preset, with `ETag`, rendered refusals and a host token with `activation:modify` or `compose` | The core administrative act | S2 |
| **S4** | **Registration.** From Open Packs' index, git, or upload, with a `dryRun` preview and status following | Completes the journey | S2; Q-5 |
| **S5** | **Shared presentation package.** Tokens, atoms and generic molecules extracted from the explorer | Only when a second module needs them | A second module |
| **S6** | **Mission Status module.** A lifecycle-agnostic view: Charter's lifecycle definition drives the states shown, and Events' records the facts | Operational awareness | Events integration and a definition reference (Q-9) |
| **S7** | **Kitty Studio host.** Navigation and a shared connection context over S2 to S4 and S6 | Composition, once there is something to compose | S5, S6 |

**Not recommended now:**
- an MCP adapter (§6.1);
- PocketBase or any registry outside Charter;
- a universal event bus or global store;
- runtime module federation;
- Storybook before the shared package exists;
- authoring of pack source in the frontend.

**A second feature to show reuse.** The cheapest is S2's artefact renderer
reused in S3's activation view. A Mission Status experiment with mocked
Events projections would test component reuse. It would not test
integration, and was not run.

### 6.1 Agent skills, toolguides and MCP

*Proposal*, in order:

1. **A bootstrap that does not need Charter.** A plain native skill, or a page
   that agents can reach, saying what Charter is, how to obtain and start it,
   where its token comes from, and what to register first. It carries
   pointers, not copies, as Front Door I's design asks. It is discoverable
   from the org entry point and from Charter's `llms.txt`, which Open Reach
   proposes, and it is honest about absence and unavailability.

   Its home is a question, Q-7:
   - Charter owns its how-to;
   - an Open Packs toolguide can point to it;
   - Wayfinder holds the rationale only, as the Architect's answers of
     18 December distinguish.
2. **An administration toolguide over the REST contract,** with the generated
   Python or Java client where a harness has one. The contract already
   describes itself, and the trial shows an agent can work from it. The
   toolguide supplies what the contract does not make easy to find:
   - the scope tiers;
   - the concurrency rule;
   - `dryRun`;
   - which refusals are retryable;
   - which list operations exist.
3. **No operational MCP adapter now.** Charter's ADR-0007 defers MCP: "would be
   one more thin adapter over the shared use-case seam", and "REST and MCP may
   never implement charter resolution independently". The Operator's R4 puts
   "a minimal read-only agent script and real usage" first, and that script
   does not exist yet. An adapter outside Charter would be a second
   implementation of Charter's surface. If usage after S1 shows friction,
   Charter builds a curated adapter under its own gate: a few task-level
   tools, read scopes first, the same token and guard.
4. **Doc Kitty's documentation MCP is a different thing.** It retrieves pages
   about Charter. It does not administer Charter, and it should not be
   extended to.

## 7. Outstanding questions

*Resolved on 24 December 2026*, all eleven, by the [disposition](../../context/architect-disposition-2026-12-24-front-door-ii.md) (see
[Dispositions](#dispositions-24-december-2026)). The questions below are
kept as they were raised.

Recorded in the worklist under
[Questions left by Operation Front Door II](../../plans/open-decisions.md#questions-left-by-operation-front-door-ii).
In short:

- **Q-1.** A web frontend needs something between the browser and Charter.
  Is a stateless same-origin host acceptable, or is it the "new backend" the
  commission excludes? Or should Charter offer a browser mode?
- **Q-2.** Does a hosted or multi-user Charter frontend wait for Charter's
  authorisation decision (ADR-0034, #396)?
- **Q-3.** Where does the frontend live, and under what name? And should
  Charter's own system context stop placing "the pack composer" under Team
  Kitty?
- **Q-4.** Is a persisted draft of an activation wanted? If so, it is
  Charter's.
- **Q-5.** Is discovery of registrable packs a Charter operation, or a consumer
  reading Open Packs' registration index?
- **Q-6.** Until Charter merges the offering, does a UI show only
  per-activation effective reads?
- **Q-7.** Where do the agent bootstrap and the administration toolguide live?
- **Q-8.** Does Charter's R4 gate on MCP stand as the only route to an
  operational adapter?
- **Q-9.** Should a Mission Status module consume Events' lane-bound contract
  behind an adapter now, or wait for a lifecycle-agnostic projection that
  names its definition?
- **Q-10.** Which framework should the shared presentation layer use, Angular
  or framework-neutral Web Components? It needs settling only when S5 starts.
- **Q-11.** Who is the first human consumer? None is named in the evidence,
  although Charter's guides address a `governance-lead`.

## 8. Contrary findings and limitations

- **No demonstrated human need was found** (lens D). The commission is the
  demand signal. The first slices are read-only and small, so that the cost of
  being wrong is small. Q-11 asks for a named consumer before S3 and S4.
- **Pre-release evidence.** E-1 ran a local build of an unreleased head with
  its tests skipped. The Open Packs foundation content was modified to be
  accepted.
- **One coordinating session and its delegates.** This is not independent
  corroboration. No independent review was arranged before presentation.
- **Not checked:**
  - Ocelle Studio's build;
  - Pack Composer's Go server build;
  - a TypeScript client generated from Charter's contract;
  - a composition conflict between two real packs;
  - Charter's pack version-history reads;
  - any harness other than Claude Code for the agent trial.
- **The framework comparisons** in the [architecture](./frontend-architecture.md)
  are from general knowledge, marked as such.
