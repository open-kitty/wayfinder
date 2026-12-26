---
okf_version: "0.2"
title: Operation Open Reach, December 2026
description: "How the ecosystem can make its capabilities and knowledge reachable (MCP, native plugins, hosting, installation) without enlarging its architecture. Evidence, not decisions."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Hub
tags: [research, open-reach, mcp, distribution, plugins, hosting, product-composition, harness-adaptation]
audience:
  - profile: architect
    guidance_text: The questions for the Architect in section 8, with what is decided and what is not, and the evidence behind the recommendation that the ecosystem lacks reach rather than interfaces.
  - profile: kitty-maintainer
    guidance_text: The defects in your component's access surfaces (section 7, step 0), and how an MCP server, a plugin or a hosted service would sit against your component's responsibilities.
related:
  - research
  - research/operation-open-reach-2026-12/evidence
  - research/operation-open-reach-2026-12/commission
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
---

# Operation Open Reach, December 2026

> [!NOTE]
> **Note, 26 December 2026, at landing.** This research stands as evidence at
> its date and is not updated. Two later records bear on it:
> - the [ecosystem evaluation](../../context/operator-evaluation-2026-12-25-ecosystem-curation.md),
>   whose disposition for the spec-kitty-mcp repository is to "reconsider MCP
>   only if actual usage establishes need";
> - the [Events persistence rulings](../../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md),
>   which make Events persistence service-owned and configurable, so the
>   local-only access described below is one arrangement among others.

*Research evidence, 19 December 2026. Architectural research and a
consumer-journey investigation: evidence, recommendations, candidate
realisations and questions for the Architect. It is not architecture and
not a decision. One research session, run as a Spec Kitty RC9 Op, with a
squad of five delegates and three reviewers it started. They are not
independent corroboration. Nothing was implemented, deployed or
published, and no other repository was changed.*

> [!NOTE]
> **The shared Open Reach record.** This contribution, Wayfinder pull
> request 97, is the shared record of Operation Open Reach for both
> environments: Cloud Kitty and the successor of the Custodian Lab. The
> Operator wrote in the Root Dispatcher's session on 20 December 2026: "Use
> Wayfinder #97 as the shared Open Reach record". The Dispatcher relayed
> it, and the Operator confirmed it in the session that prepared this
> page. It follows the Architect's disposition of 19 December 2026,
> section F: "Coordinate the research with both environments and avoid
> duplicate undertakings"
> ([answers of 19 December 2026](../../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md)).
> Work on Open Reach in either environment contributes here rather than
> starting a second undertaking. Who commissions further work is not
> settled by this note. Section F also says Open Reach's subjects "are
> prospective capabilities and consumer-journey improvements. They do not
> gate Core 4.0.0."
>
> **Revised on 20 December 2026** to reconcile it with the provisioning
> and product composition disposition and answers of 19 December
> (Wayfinder pull request 95), which landed after the first draft. The
> revision is described in the
> [evidence register](./evidence.md#e-8-revision-of-20-december-2026).

**Question.** How can the ecosystem make its capabilities and
intellectual material readily accessible to human operators,
productivity agents and external consumers, through MCP interfaces,
native agent plugins, hosted services and convenient installation, while
each component stays useful on its own and keeps its responsibilities?
The commission is kept [as relayed](./commission.md). Its closing line
frames the answer: "The objective is to make the ecosystem easier to
adopt, not to make its architecture larger."

**Labels.** Each finding and recommendation carries one of these labels:

| Label | Meaning |
|---|---|
| **Demonstrated** | Run or read by this session at the pinned revisions; the [evidence register](./evidence.md) says how |
| **Relayed** | Reported by a delegate or an earlier undertaking, and not re-checked by this session |
| **Hypothesis** | Nobody checked it |
| **Recommendation** | This research's advice |
| **Candidate** | One possible realisation among others |
| **Open** | A question for the Architect (section 8) or for the Operator and component owners |

## Short answer

- **What is missing is reach, not interfaces** (*Demonstrated*). Almost
  everything the commission asks about already exists in some form:
  - a generic, read-only MCP server over any Doc Kitty site;
  - machine indexes and `llms.txt` on every published site;
  - Charter's REST contract, with an MCP transport already planned in that
    contract;
  - Core's harness adaptation, which already builds plugin bundles for
    four harnesses with a place for MCP configuration.

  What fails is that these do not reach their consumers, or reach them
  wrongly:
  - Wayfinder's machine surfaces show 13 of its 239 published pages, and
    no page bodies;
  - the MCP server drops whether a page is a draft or approved;
  - the MCP server is unpublished;
  - Core's plugin marketplace points at a path that is not in the
    repository;
  - Core's plugin falls back to PyPI, against the documented channel;
  - the org site links agents to none of the components.

  In the records read (Front Door, Bike Shed, Native Kitty, Open
  Channel), no failure of access was caused by a missing protocol.
- **Recommended surface** (*Recommendation*):
  - **One existing MCP server:** Doc Kitty's, once it carries each page's
    standing and is installable without a token. Configured once per site,
    it serves Wayfinder, Open Packs, Doc Kitty and Charter's documentation.
    It cannot serve Wayfinder's research, which is not on the site by the
    Architect's direction.
  - **Charter's own MCP transport:** already planned in Charter's
    contract, built only when the gate recorded in Charter is passed: a
    read-only script and real usage first.
  - **No Core MCP, no Events MCP**, and no Open Kitty-run dynamic
    endpoint as a first step.
  - **Plugins** carry pointers and no logic. Core's existing projection is
    one carrier; a component may ship its own.
  - **The org site** is the discovery entry point, made of content, not of
    a service.
- **One case is not settled** (*Open*, [Q-3](#8-decisions-for-the-architect)):
  consumers without a shell.
  - Web and mobile chat assistants can use an MCP server only if it is
    remote, which means hosting (*Relayed*, from Claude Code's
    documentation).
  - Desktop chat applications may run a local server (*Hypothesis*).
  - Wayfinder's records show one such consumer may exist: the
    Architect's delegate, whose work reaches sessions as screenshots and
    pasted text
    ([sense-making meta model](../../context/sense-making-meta-model.md)).

## 1. Consumer journeys and demonstrated needs

The journeys were walked on 19 December 2026, against the live sites and
the repositories at the pinned revisions
([evidence](./evidence.md#revisions-read)).

| Consumer and aim | How it works today | Where it fails | Standing of the need |
|---|---|---|---|
| **A person new to Open Kitty**, arriving at the org website and wanting to know what to use | Home, then the Ecosystem cards, then a component's site or README, then an install route that differs for each component: `uv` with a custom index for Core, a token for Doc Kitty's npm packages, a Java jar for Charter | There is no "start here" or "use one part" page. The org README promises that "People should not have to adopt the entire ecosystem", and no page shows how to take one part. Core's quick start does not install RC9 as written. | *Demonstrated* (F-21). The RC9 failure was reproduced by the adversarial reviewer (F-25, *Relayed*) |
| **A productivity agent with a shell** (Claude Code, Codex, Cursor and others) doing architectural work that should consult Wayfinder | From `llms.txt` or `/api/index.json` it finds 13 pages and no page bodies, and nothing says anything is missing. A clone or raw GitHub files give everything, with each page's standing only in its frontmatter. | The surface is silently incomplete: such an agent concludes that Wayfinder is eight ADRs, four personas and a ways-of-working page. Outside Cloud Kitty, nothing prompts an agent to consult Wayfinder at all. | *Demonstrated* (E-1, E-2). The absence of a prompt is *Relayed* from [Front Door](../operation-front-door-2026-12/README.md) (F-22) |
| **The same agent, consulting Charter** | Run the service: Java, a jar, a token, pack registration and an activation. The Architect has since asked that Charter's standard installation journey "acquire and register the foundation pack by default" (answers of 19 December, B5). Then make one HTTP request per consultation ([Charter ADR-0088](https://github.com/open-kitty/spec-kitty-charter/blob/956ec7184b01d8a7f8870b68bd0c58df82a4d906/docs/adr/0088-a-charter-is-consulted-without-a-mission.md)). | Getting a running Charter is the heavy step, and an MCP adapter removes none of it. [Bike Shed](../operation-bike-shed-2026-12/README.md) showed direct HTTP consumption works. | Acquisition: *Demonstrated* (Charter #234, no image). The need for an MCP: no record found |
| **A consumer without a shell**: a chat assistant in a web, mobile or desktop app | Where the product allows, it can fetch public pages. It cannot run a local process or reach a service on loopback. | MCP reaches web and mobile chat only through a remote endpoint. | *Open*. One candidate consumer is on record; its needs are not ([Q-3](#8-decisions-for-the-architect)) |
| **An external consumer of one component**: Open Packs material, Doc Kitty, Charter guidance or Events | Open Packs: a clone, raw files or its site's index. Doc Kitty: npm packages that need a token. Charter: a jar. Events: GitHub releases. | Packaging and registry gates, and READMEs that present each part as "for Spec Kitty". | *Demonstrated* (Doc Kitty README; Doc Kitty #408; Charter #234) |
| **A Core user who wants everything wired together** | `spec-kitty` writes native skills, commands and plugin bundles for the harness in use. | The Claude Code marketplace it writes names a source path that git ignores. Its wrapper falls back to PyPI. Its install guide names the former owner. | *Demonstrated* by reading (F-8 to F-10). The install failure itself is a *Hypothesis* |
| **An offline or partly provisioned environment** | A clone and a search work offline and are complete. `doc-kitty-mcp --dir` works offline, but it needs a built site, and building one needs the token-gated toolkit. | The full set needs three runtimes: Java, Node and Python. | *Demonstrated* by reading. The static route needs none of them |

**What this shows.** The demonstrated needs concern **reach and the
correctness of surfaces that already exist**:

- surfaces that are silently incomplete;
- links that point nowhere;
- installation gated by tokens or blocked by missing releases;
- no entry point;
- no prompt towards the right source.

No record found shows a need for a Wayfinder-specific interface, a Core
MCP, an Events MCP or a hosted service. Front Door reached the same
conclusion: "What fails is **reach**: guidance exists and does not
arrive" ([Front Door](../operation-front-door-2026-12/README.md)).

**Prompting is not the same as access.** An MCP server is
reached only when the consumer goes to it, just as a site or a file is.
Nothing in this research changes whether an agent is prompted to consult
Wayfinder or Charter. Today only the standing orientation of the Cloud
Kitty environment prompts an agent to do that
([standing orientation](../standing-orientation-2026-12/README.md)).

## 2. Capabilities and interfaces

### What an "MCP interface" is

"An MCP interface" is not one architectural thing (*Recommendation*,
from the allocation delegate, checked against the decided material). The
Architect has distinguished four logical responsibilities by which
capabilities reach those who use them: product composition,
provisioning, service operation and capability consumption (**Decided**
by the [Architect's answers of 19 December 2026](../../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md);
[composition, provisioning, operation and consumption](../../architecture/logical-architecture.md#composition-provisioning-operation-and-consumption);
proposed for record as
[ADR-0011](../../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md)).
Harness adaptation stays as Native Kitty decided it. Read against these:

| What is meant | Responsibility | Who carries it | Grounds |
|---|---|---|---|
| A component exposes **its own operations** over MCP. `doc-kitty-mcp` is one case: Doc Kitty's own retrieval operation over content whose meaning belongs to others | Service operation, through that component's technical contract | The component. The meaning of what it carries stays with the responsible domain | [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md); service operation is "providing the capabilities owned by an individual system". Charter's contract already says so for Charter |
| **Native representations** that point at a server, a skill or a source | Harness adaptation | Whoever delivers to harnesses; today, Core | Native Kitty D2 and D3 ([disposition](../../context/architect-disposition-2026-12-16-native-kitty.md)) |
| **Acquiring, installing and configuring** a server or a plugin where work takes place | Provisioning, of which environment provisioning is a form | Left to solution design | D3, refined: "Environment provisioning is a form of provisioning whose scope may extend beyond the ecosystem itself" |
| **Several capabilities offered together** for convenience | Product composition: "selecting and combining capabilities into useful product offerings" | The spec-kitty repository in its second role, composing the integrated product, which owns no domain | Q6 ([candidate realisations](../../architecture/candidate-realisations.md#the-intended-product-composition)); ADR-0011, section 2 (proposed) |
| An agent or a person **finding and using** an MCP server, a site or a skill | Capability consumption: "discovering and using available capabilities" | The consumer | The four responsibilities. Most of this research's findings are failures here |

**A test for any proposed interface.** Remove it, and check whether the
capability is still fully usable through what existed before: REST, a
CLI, a site or files. If it is, the interface is an adapter. If it is
not, the interface has absorbed domain logic.

### The capabilities, one by one

| Candidate | Consumer and purpose | Read-only or consequential | Existing surface enough? | Existing MCP? | Dedicated adapter? |
|---|---|---|---|---|---|
| **Wayfinder**: architectural knowledge, decisions and terms | Agents and people doing architectural work; maintainers checking intent | Read-only | Partly. A clone or raw files: yes, complete. The machine indexes: no, 13 of 239 pages and no bodies (E-2) | **Yes.** The generic Doc Kitty server, once Wayfinder publishes per-page JSON and the server carries standing. Research is not on the site and stays reachable on GitHub | **Not justified** (*Recommendation*): it would duplicate Doc Kitty's server |
| **Charter**: contextual consultation of established governance | Any actor deciding how to do work, with or without a Mission (Open Door) | Reads are read-only. Registration, activation and modification are consequential and scoped by token | Yes, for an agent with a shell and a running service: one HTTP request (Charter ADR-0088; Bike Shed) | No. Doc Kitty's server reads Charter's documentation, not its governance | **Planned by Charter, and gated** (*Demonstrated*: Charter ADR-0007, its service contract, and open question 7, which records the Operator's R4). Contextual resolution is the one capability here that static files cannot give |
| **Open Packs**: discovery and retrieval of available material | Pack authors, adopters, agents looking for practice | Read-only | Yes: its site's index, raw files, and Charter for what applies | **Yes**: the generic Doc Kitty server on Open Packs' site (run: 59 pages, E-1) | **Not justified.** A separate server would blur "available" with "applicable" unless it said which was which; Charter already answers the second |
| **Core**: undertaking execution | Performers and coordinators | **Consequential**: starting work, transitions, refusals, overrides | Yes: the CLI, and the native skills Core already delivers | — | **Not justified** (*Recommendation*). It would be a second command surface for consequential acts the CLI already serves. Event Horizon places those acts in operational coordination |
| **Events**: operational history | Coordinators, reviewers, projections | Read-only, but disclosure-sensitive: occurrences carry decisions and their reasons | Yes, locally: the files, the library, and `mission-status-api` on loopback | — | **Not justified**, and not to be considered until disclosure authority is decided ([Open Channel](../operation-open-channel-2026-12/findings.md)) |
| **Doc Kitty**: discovery and retrieval | Anyone reading a Doc Kitty site | Read-only | Yes: the static machine surfaces | **It is the existing MCP** | **Keep it and fix it** ([section 3](#3-existing-implementations-and-assets-to-reuse)) |
| **Doc Kitty**: authoring | Authors and agents writing documentation | Consequential, in the author's own repository | Yes: files, the toolkit's validation and Doc Kitty's skills | — | **Not justified.** Writing a file in one's own checkout needs no protocol |

### Recommendations against interfaces

*Recommendation.* On present evidence, do not build:

- a Wayfinder MCP;
- an Open Packs MCP;
- a Core MCP;
- an Events MCP;
- an MCP for Doc Kitty authoring;
- a server that merges several domains and answers for them;
- a shared, organisation-wide Charter service, or an MCP over one;
- an Open Kitty `curl | sh` installer.

Each would add a surface to maintain without removing a failure anyone
has recorded. Core's 17 harnesses are the warning. The Architect's
disposition of Native Kitty observed "diminished independent utility
despite increasing integration breadth"
([disposition](../../context/architect-disposition-2026-12-16-native-kitty.md)).

### Capability relationships

Solid arrows are paths that exist today. Dotted arrows are pointers, or
paths that are intended and not yet realised.

```mermaid
flowchart TB
  subgraph H["Harness: person or agent"]
    P["Performer"]
    PL["Plugin, skill, MCP configuration<br/>harness adaptation (D3)<br/>carried by Core or by a component"]
  end
  subgraph DK["Doc Kitty: owns the retrieval contract, not the meaning"]
    DKM["doc-kitty-mcp, existing, read-only<br/>gaps: standing, publication"]
  end
  WF["Wayfinder site<br/>meaning: the Architect<br/>gaps: drafts hidden, no page JSON"]
  OP["Open Packs site<br/>available material"]
  CD["Charter's documentation site"]
  subgraph CH["Charter: contract and consultation"]
    REST["REST contract, existing<br/>offerings: available; activations: in force"]
    CM["Charter MCP transport, planned<br/>same read application; gated"]
  end
  subgraph CO["Core: operational coordination"]
    CLI["CLI, existing: consequential acts"]
  end
  subgraph EV["Events: records, does not adjudicate"]
    LOG["Event logs and library"]
    MSA["mission-status-api, loopback"]
  end
  AGG["Product composition (Q6)<br/>wires and offers; owns no domain"]
  P --> PL
  PL -.-> DKM
  PL -.-> CM
  PL -.-> CLI
  DKM --> WF
  DKM --> OP
  DKM --> CD
  CM --> REST
  CLI -.->|"intended: consumes governance"| REST
  CLI --> LOG
  MSA --> LOG
  AGG -.-> PL
```

Today Core does not call the Charter service (Charter's
[README](https://github.com/open-kitty/spec-kitty-charter/blob/956ec7184b01d8a7f8870b68bd0c58df82a4d906/README.md)).
The arrow from the CLI is the intended direction
([ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md)).

## 3. Existing implementations and assets to reuse

The details and revisions are in the
[evidence register](./evidence.md#e-3-existing-assets-that-bear-on-access).

| Asset | Reuse | What stands in the way | Owner |
|---|---|---|---|
| `doc-kitty-mcp`: generic, read-only, stdio, one site per process | The one MCP server for documentation, configured once per site | (1) It drops `doc_status` and `kind` (*Demonstrated*). (2) It is unpublished, and the channel ruled for it needs a token even for public installs (Doc Kitty #408) | Doc Kitty |
| Doc Kitty's `links.mcp` pointer, and `llms.txt` | Each site advertises how to reach it | Only Charter's site uses `links.mcp`, and its link names the former owner | Each site's owner |
| `doc-kitty-find` native skill | The route for an agent with web access and no MCP | Doc Kitty's own assessment finds that its skills do not reach consumers in a usable form (*Relayed*) | Doc Kitty |
| Wayfinder's published site | The source for agents | No per-page route, so no page bodies. Drafts are hidden from machines without saying so. Research is not built | Wayfinder |
| Charter's REST contract, with a `standing` on every answer | Consultation without a Mission, by any agent that can make a request | Getting a running service: no image (Charter #234), and a Java prerequisite ([ADR-0010](../../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md)) | Charter |
| Charter's planned MCP transport | The adapter the commission asks about, already allocated | The Operator's R4, recorded in Charter's open question 7: script and usage first. The script does not exist | Charter |
| Core's harness adaptation: 17 harnesses (*Relayed* count); plugin bundles for four, each with a place for MCP configuration | One carrier for pointers into harnesses, to Core and to other capabilities | The marketplace source path is ignored by git. The wrapper falls back to PyPI. The install guide names the former owner | Core |
| Core's release index and its one-line `uv` install | Acquisition of Core | It does not satisfy an index-only install of RC9 (referred by Front Door; reproduced, *Relayed*) | Core |
| The org site and `ecosystem.yaml` | The discovery entry point | It has no adoption page, and its `llms.txt` lists none of the component sites | The organisation |

*Recommendation.* Pass the defects to their owners through the
Dispatcher, as Front Door did with its referrals
([answers of 18 December](../../context/architect-answers-2026-12-18-front-door.md#1-charter-and-doc-kitty-referrals)).
They are listed in
[section 7](#7-recommended-initial-realisation-and-evolutionary-path),
step 0.

## 4. Deployment alternatives

| | Local stdio processes | A remote hosted endpoint | A shared organisation service | Self-hosted per project or team | Hybrid |
|---|---|---|---|---|---|
| **Independent availability** | Best: depends on nothing Open Kitty runs | Its users depend on it, unless it is optional and duplicates something static | Every user depends on it | Owned by whoever deploys it (Charter ADR-0086, *Relayed*) | Public reads survive; operational work stays local |
| **Public and private material** | Private material stays on the machine | Only public material belongs there | Mixes tenants | Private within the team | Public material hosted, private local |
| **Authentication and trust** | The operating-system user and a local token | Needs an identity provider, and none is decided | Needs tenancy, which Charter defers to its #396 and treats as commercial (Charter ADR-0034) | Static bearer tokens (Charter ADR-0087) | None needed for public static files |
| **Isolation** | Per process | None today | None: one Charter token reads every activation (Charter ADR-0087, confirmed by the adversarial reviewer) | Per deployment | Natural |
| **Discovery and configuration** | Client configuration per harness | One URL | One URL | Per team | Static index plus client configuration |
| **Cost and maintenance** | About none | Ongoing: TLS, authentication, patching, on-call | Highest | The team's | About none: GitHub Pages |
| **Versioning** | The consumer pins | The operator pins for everyone; a contract before 1.0 can break clients on a minor version | The same | The team pins | Static content is versioned per build |
| **Offline** | Works | No | No | On the local network only | Degrades to local |

*Recommendation.* Use the minimal hybrid, which already exists:

- **Public knowledge** stays as static files on GitHub Pages: no new
  operations, no runtime and no credentials.
- **MCP servers** are optional local processes over those files or over a
  clone.
- **Charter** is consulted wherever its deployer runs it: locally, or
  self-hosted by a team, as Charter supports. Its deployment is
  independent, with the lifecycle chosen by whoever deploys it
  ([direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md)).
- **Nothing dynamic** runs on Open Kitty infrastructure.

This meets the commission's constraint of no compulsory hosted
dependency. The roadmap leaves "a hosted Charter" out on purpose and says
that "leaving them out decides nothing about them"
([roadmap](../../plans/roadmap.md#not-on-this-roadmap)). The
recommendation therefore rests on the evidence above, not on the roadmap.

**Candidate, if Q-3 confirms a consumer without a shell:** a **hosted,
read-only MCP endpoint over the public Doc Kitty sites only**.

- It would hold public content and need no credentials.
- Being optional, it would duplicate the static files, so losing it
  would cost little.
- It is still a new deployable. It needs an operator, the environment the
  Operator mentions, and a decision by the Architect.

A hosted Charter is a different matter. It would carry tenancy and
authentication that Charter defers, and a contract that is not yet at 1.0.

Solid arrows are paths that exist. Dotted arrows are alternatives or
candidates.

```mermaid
flowchart LR
  subgraph PUB["Public, unauthenticated: GitHub Pages (exists)"]
    S1["Doc Kitty sites, /api/index.json, llms.txt"]
    S2["Package index; GitHub Releases with checksums and attestations"]
  end
  subgraph WS["Trust boundary: the user's machine"]
    A["Agent or person"]
    M1["doc-kitty-mcp, stdio, read-only"]
    M2["Charter MCP transport (planned, gated): read scopes only"]
    C["Charter service, local"]
    E["Events mission-status-api, loopback"]
    K["Core CLI: consequential acts"]
  end
  subgraph TEAM["Trust boundary: a team's self-hosted Charter"]
    CT["Charter behind TLS, static token, one replica"]
  end
  subgraph CAND["Candidate only, if Q-3 confirms the case"]
    HM["Hosted read-only MCP over public sites"]
  end
  A --> M1 --> S1
  A --> C
  A -.-> M2
  M2 -.-> C
  M2 -.-> CT
  A --> K
  A --> E
  HM -.-> S1
```

## 5. Native plugins and ecosystem distribution

**What exists:**

- Core writes native commands and skills for 17 harnesses (*Relayed*
  count).
- Core builds plugin bundles for Claude Code, Codex, Copilot CLI and
  VS Code (*Demonstrated*, by reading the projectors). The Codex bundle
  copies an existing `.mcp.json` if one is present. Core generates no MCP
  configuration of its own.
- Its scope guard reads: "no auto-install, no plugin registration, and no
  marketplace publication."
- Claude Code installs plugins from a marketplace, which is a repository
  holding a `marketplace.json`. A plugin may carry skills, commands,
  agents, hooks and MCP server configuration (*Relayed*: the integration
  delegate read Claude Code's documentation on 19 December 2026).
- The mechanisms of the other harnesses could not be checked from this
  session (F-20).

**Keeping harness adaptation apart from domain work.** Under D3, as
refined on 19 December, a plugin is harness adaptation, and putting it in
place is provisioning. The spec-kitty repository has two roles:
developing and distributing the Core execution capability, and composing
and distributing the integrated product. "Do not conflate
repository-level product responsibilities with runtime domain
responsibilities" (answers of 19 December, C7). Publishing Core's own
bundles (B below) belongs to the first role. Listing other components'
plugins beside it belongs to the second. Under D2, native artefacts that point at another
capability are legitimate. So:

- A plugin that consults Charter calls Charter. It does not carry a copy
  of the governance.
- A plugin that offers Wayfinder points at Wayfinder's site or at the Doc
  Kitty server.
- Where a native artefact carries a selection or a summary, D4 asks it to
  "preserve meaning, provenance and normative force" and to "make
  incompleteness and retrieval failures intelligible".

**Distribution alternatives**, from least to most new machinery:

| | What it is | New machinery | Reading |
|---|---|---|---|
| **A. Install lines owned by each component, gathered on the org site** | Each component's README says how to install or use it alone. The org site has an adoption page and an `llms.txt` that link them. | Content only | *Recommendation*: do first |
| **B. Publish what Core already builds** | Core's Claude Code and Codex bundles, released with Core's releases or from a pinned ref, with a marketplace that points at a source that exists | Publication, not logic | *Recommendation*. Harness adaptation and provisioning for Core (D3) |
| **C. A plugin owned by each component** | For example, a Doc Kitty plugin holding the `doc-kitty-find` skill and MCP configuration for each site, published by Doc Kitty | Publication by the component | *Recommendation*, as a peer of B. It keeps Doc Kitty usable without Core (D2: no unnecessary compulsory mediation) |
| **D. One configuration-only marketplace for the organisation** | A `marketplace.json` that lists the plugins of B and C | A repository with no logic | *Candidate*. Q6: "A new repository … is not inherently required". Take it only if B and C show that one catalogue is wanted |
| **D′. A composition manifest** | A declarative record of the component releases qualified together, published with a composed offering | Documentation or data | *Candidate*, as the Architect describes it: "desirable for composed product offerings", "not a mandatory artefact for every Core CLI release"; "Prefer simple documentation or declarative data initially" (answers of 19 December, C8) |
| **E. A combined installer script or manifest** | One command that installs Core, the Doc Kitty server and Charter, and configures the harness | An installer to maintain across three runtimes and every operating system | *Not recommended now*. A `curl \| sh` form would replace the checksummed and attested artefacts the components already publish with a channel nobody can verify |
| **F. A plugin manager or provisioning service** | — | A runtime | *Not recommended*. The commission does not presume one, and no evidence asks for it |

**The one-line journey.** Core already has its one line: `uv tool install
… --index https://open-kitty.github.io/spec-kitty/simple/ spec-kitty-cli`.
It needs its index repaired for RC9, not a second line. The other
components:

- Charter has a jar from a release, with a qualified Java journey
  (ADR-0010).
- The Doc Kitty server will have one line once it is published.
- Open Packs needs a clone, or nothing at all when consulted through
  Charter.

*Recommendation.* The org site shows each component's line and links its
guide. That keeps each component useful on its own, and makes the org
site the entry point without a combined installer.

## 6. Security and trust boundaries

Where this section cites the [evidence](./evidence.md), the finding is
*Demonstrated* unless labelled otherwise. The rest is *Recommendation*.

- **Read-only access and consequential acts are separate surfaces.**
  These are read-only: reading a Doc Kitty site, Charter's offerings, or a
  Charter consultation. These are consequential:
  - registering a pack, or composing or modifying an activation (Charter's
    write scopes);
  - starting or transitioning work (Core);
  - writing documentation.

  A read surface must not grow a write path for convenience.
- **The corpus is the trust boundary, not the transport.** Every way of
  retrieving material puts instruction-shaped text into an agent's
  context, and pack material is instruction by design. That is so over
  MCP, HTTP or a clone alike. Therefore:
  - serve only pinned, published sources;
  - carry provenance in each answer: the source, and its build or commit;
  - do not combine, in one session, reading untrusted corpora with
    Charter's write scopes or Core's consequential acts, unless a person
    gates the acts.
- **Standing is a trust property.** An agent that cannot tell a draft from
  an accepted decision, or available material from governance in force,
  will treat proposals as rules.
  - The Doc Kitty server must carry `doc_status` and `kind`.
  - A Charter adapter must pass on Charter's `standing`, its summary of
    what it did not list, and its reference, all unchanged.
- **Distribution channels are trust roots.**
  - Core's plugin wrapper falls back to PyPI, where versions after rc8 are
    not published (*Demonstrated*). Whoever can publish `spec-kitty-cli`
    there would then decide what the plugin runs (an inference).
  - The MCP package is named `@spec-kitty/doc-kitty-mcp`. Doc Kitty's
    quickstart names `npx -y @spec-kitty/doc-kitty-mcp` as its future form,
    while Doc Kitty's README and its ADR-0073 say that form is never
    advertised (*Demonstrated*). Whether the organisation holds that scope
    on any registry is a *Hypothesis*.
  - Install pointers that name the former `spec-kitty` owner rely on
    GitHub's redirects (*Demonstrated*). The risk that someone takes over
    that name is a *Hypothesis*.

  A launcher should resolve only from the documented channel.
- **Disclosure.** Events occurrences carry decisions and their reasons,
  and nothing decides which of them may leave the machine
  ([Open Channel](../operation-open-channel-2026-12/findings.md)). Until
  that is decided, access stays local and on loopback.
- **Hosting multiplies these risks.** A shared Charter has one replica,
  static tokens and no tenancy, and one token reads every activation
  (Charter ADR-0061 and ADR-0087). That suits a team that trusts its own
  members, not an organisation-wide service.

## 7. Recommended initial realisation and evolutionary path

The path follows
[ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md):
realise the capability with what exists, use it, and decide any durable
realisation from that experience. Wayfinder's glossary names this pattern
the Agentic Reasoning Scaffold; the commission calls it the Agentic
Learning Scaffold. Each step is useful on its own, and only steps 2 and 3
depend on another step. Each step is a referral or a decision, not a
commission. None touches Saving Grace. Open Reach's subjects "do not gate Core
4.0.0" (answers of 19 December, F). The Core fixes go to Core for its own
sequencing.

**Step 0. Repair what exists.** These defects belong to the components
and are referred to their owners.

| Fix | Owner |
|---|---|
| Mount the per-page JSON route on Wayfinder's site | Wayfinder |
| Let the Doc Kitty server return `doc_status` and `kind` | Doc Kitty |
| Choose an install channel for the Doc Kitty server that needs no token, under a scope the organisation holds (Doc Kitty #408) | Doc Kitty and the Operator |
| Point Charter's `_links.mcp` at the current owner | Charter |
| Give Core's marketplace a source that exists | Core |
| Pin Core's plugin wrapper to the release index | Core |
| Use the current owner in every install guide | Core and Doc Kitty |
| Repair the release index for RC9 (already referred by Front Door) | Core |

*Observable:* every `source` in Wayfinder's index answers, and the server
reports standing.

**Step 1. The entry point.** Content on the org site, with no service
behind it:

- an `llms.txt` and machine index that link every component's site and
  `llms.txt`, generated from `ecosystem.yaml`;
- one adoption page: what each part does alone, and its install line;
- a Wayfinder `llms.txt` that says what it leaves out and where to find
  it, whichever way Q-1 is answered (D4: "make incompleteness … 
  intelligible").

*Observable:* an agent given only the org site's address reaches each
component's index.

**Step 2. One MCP server, published.** Once its row in step 0 is done,
the Doc Kitty server is published:

- each site's `links.mcp` advertises it;
- each consumer configures it once for each site they want;
- it stays local, read-only and optional;
- the static route stays the zero-install path.

*Observable:* a consumer installs it without a token and reads a
Wayfinder page with its standing.

**Step 3. Pointers into harnesses.** Core's bundles are published (B).
Doc Kitty may publish its own plugin (C). A shared marketplace (D) is set
up only if those show it is wanted.

*Observable:* in later sessions, how often agents consult Wayfinder,
Open Packs or Charter without being told to. There is no baseline today,
and recording one comes first.

**Step 4. Charter, by the gate recorded in Charter.** Charter builds the
read-only agent script its open question 7 calls for, and the script is
used on real work. Charter then decides its MCP transport, keeping these
guarantees:

- governance is resolved once, by the existing read application
  (Charter's service contract);
- standing stays intelligible, and inapplicable or unspecified guidance
  is not presented as binding (Open Door's intended capabilities 5 and 6);
- contextual declarations qualify scope and establish nothing (Open Door
  reconciliation, direction 1);
- Charter is consultable without Core or its CLI, and without hosting
  (Open Door constraints; direction of 12 December).

*Observable:* the script's usage record, which is what R4 asks for.

**Step 5. Hosting, only once a need is confirmed.** If Q-3 confirms a
consumer without a shell, consider the hosted read-only endpoint over
public sites ([section 4](#4-deployment-alternatives)). Revisit a hosted
Charter only once Charter's tenancy and contract are ready, and only if
the Architect then wants it.

```mermaid
flowchart LR
  S0["0. Repair what exists<br/>referrals"] --> S2["2. Publish doc-kitty-mcp"]
  S2 --> S3["3. Pointers into harnesses"]
  S1["1. Entry point<br/>org site content"]
  S4["4. Charter: script, usage,<br/>then its MCP decision"]
  S3 -.-> S5["5. Hosting, only once<br/>a need is confirmed"]
  S4 -.-> S5
```

**What would change these recommendations:**

- a confirmed consumer without a shell who needs Open Kitty knowledge or
  Charter guidance;
- measured evidence that agents with a shell do materially better with MCP
  than with web fetch and files;
- a decision on Q-1 that narrows or widens what machines may read.

## 8. Decisions for the Architect

Each question separates what is decided by the Architect, what this
research takes as given, and what is open. The recommendations are
advice. Every question is *Open*.

**Q-1. Should Wayfinder's draft knowledge and its research be readable by
machines?**

- **Decided:** research is not built into the site
  ([direction of 1 December 2026](../../context/architect-direction-2026-12-01-research-placement.md)).
  The hub says the site "is meant to be useful on its own, to people and
  to agents" ([hub](../../README.md)).
- **Given:**
  - Drafts are published as HTML, marked as drafts and kept from search
    engines (the site workflow).
  - The machine surfaces follow Doc Kitty's rule and drop every draft:
    226 of 239 pages, including decided direction held in draft pages.
    Nothing tells the agent so.
  - The unit of approval is itself an open matter
    ([approval in Wayfinder beyond ADR-0001](../../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)).
- **Options for drafts:**
  1. The machine surfaces carry drafts, each marked with its standing.
  2. They carry only accepted pages, and `llms.txt` says what is left out
     and where it is.
  3. They stay as they are.
- **Recommendation:** option 1, once the server carries standing. It
  matches the choice already made for people. Option 2 leaves about the
  same 13 pages. Research stays on GitHub, where it is plainly evidence,
  unless the Architect wants it reachable by machines too.

**Q-2. Is "an MCP interface" a component's contract, a harness
representation, or part of the composed product?**

- **Decided:** ADR-0006 (a component owns its technical contract); Native
  Kitty D2 and D3; Q6; the four logical responsibilities of 19 December
  (composition, provisioning, service operation, consumption), with D3
  refined. ADR-0011, which would record them, is proposed.
- **Open:** whether this research's reading holds. An MCP is a component's
  service operation through its own contract (ADR-0006), a native
  representation delivered into a harness (D2) and provisioned there, or
  part of what product composition offers. It is never a new domain
  responsibility.
- **Recommendation:** confirm the reading. It decides who builds each
  candidate. It also means that no aggregating server may answer for the
  domains or reinterpret them. Whether to build a pass-through
  aggregating server at all is a separate matter; this research finds no
  need for one.

**Q-3. Does Open Kitty mean to serve consumers without a shell?**

- **Decided:** ADR-0009 (discover the capability before its software
  realisation).
- **Given:** the commission's constraint of no compulsory hosted
  dependency. The roadmap leaves a hosted Charter out, which decides
  nothing about it.
- **Open:** whether chat assistants in web or mobile apps are consumers
  Open Kitty means to reach. If they are, the only MCP route is a remote
  endpoint. Wayfinder's records show one candidate: the Architect's
  delegate, whose work reaches sessions as screenshots and pasted text.
  Whether it lacks a shell, and what it would consume, is not recorded.
- **Recommendation:** confirm or set aside that case under ADR-0009.
  Serve it first with public pages. Consider the hosted read-only
  endpoint over public sites only after that. Finding no need is a
  legitimate outcome
  ([Front Door, answer 4](../../context/architect-answers-2026-12-18-front-door.md#4-receptionist-qualification),
  said there of a Receptionist skill).

**Q-4. Hosting, if any, and the former SaaS surfaces.**

- **Decided:** nothing in Wayfinder.
- **Given:** the repositories name `docs.spec-kitty.ai` and the former
  SaaS surfaces (`team.spec-kitty.ai`, `app.spec-kitty.ai`,
  `api.spec-kitty.com`), which Core removed and asks not to bring back
  (*Relayed*).
- **Open:** whether a service on the environment the Operator mentions
  would be read as the return of those surfaces, and what would
  distinguish it. Section F of the answers of 19 December names "The
  existing Open Kitty DNS name and hosted environment" as a subject of
  this research. It was not visible to this session (evidence, E-4).
- **Recommendation:** say so explicitly before any hosting is considered.

**Q-5. Is an Open Kitty entry point a responsibility distinct from the
Spec Kitty aggregator?**

- **Decided:** Q6. The aggregator has "product composition, service
  provisioning and initiation of offering registration" and owns no
  domain. Its first technical realisation is delegated to engineering.
  The spec-kitty repository's second role is "Composing and distributing
  the integrated Spec Kitty product offering" (answers of 19 December,
  C7). That offering "should provide a convenient consumer journey for
  acquiring, configuring and using cooperating ecosystem capabilities"
  ([logical architecture](../../architecture/logical-architecture.md#composition-provisioning-operation-and-consumption)).
- **Given:** the commission names the org site as the entry point for
  discovery and adoption.
- **Open:** whether that org-level entry point is part of the Spec Kitty
  aggregator's product composition, or a separate responsibility of the
  organisation across products. Doc Kitty, Open Packs and Charter are
  useful without Spec Kitty.
- **Recommendation:** treat the org-level entry point as the
  organisation's, made of content, with each component owning its install
  line. It links to the Spec Kitty product's own journey as one of the
  offerings, beside the components used alone. The product's realisation
  stays engineering's.

**Q-6. Events exposure.** No new question. Any exposure of Events beyond
loopback waits on the disclosure question Open Channel left open. It is
listed so that nothing decides it by implication.

### For the Operator and component owners

These are not architectural decisions. Later steps depend on them.

- **The Doc Kitty server's channel** (step 2). The Operator ruled on
  21 November 2026 to publish it to GitHub Packages "with
  `@open-kitty/doc-toolkit`" (Doc Kitty's README, evidence). GitHub
  Packages needs a token even to install a public package. The package's
  scope is `@spec-kitty`, under an organisation named `open-kitty`.
  Options include a GitHub Release tarball with checksums, as the other
  components ship, or a public registry under a scope the organisation
  holds.
- **The hosted environment** (Q-4, step 5). The commission mentions an
  existing DNS name and a hosted environment. This session could see
  neither. Name the environment, who operates it, and its limits, before
  any design depends on it.
- **The referrals of step 0**, through the Dispatcher.

## What remains unverified

- No plugin was installed, so the marketplace failure is inferred from
  code and documentation.
- Ownership of the npm scope, and exposure to someone taking over the
  former owner's name, are hypotheses.
- The mechanisms of the other harnesses (Gemini CLI, Codex, Cursor,
  VS Code, the MCP registry) were not checked.
- Whether desktop chat apps run local MCP servers was not checked.
- No agent was measured using MCP against plain fetch.
- Charter's deployment limits were read partly by delegates. The reach of
  a token was confirmed by the adversarial reviewer; the rest is relayed.
- The hosting environment was not visible.

## Pages

| Page | What it holds |
|---|---|
| [Evidence register and squad ledger](./evidence.md) | The demonstration, the assets at pinned revisions, the hosting environment, the squad, every finding with its verification and disposition, and the reviews |
| [The commission](./commission.md) | The Operator's dispatch as relayed, and the Dispatcher's working rules |

## How this was done

- **Unit of work.** A Spec Kitty RC9 Op, opened by `spec-kitty dispatch`
  under the profile `researcher-robbie`. The first dispatch was routed to
  a generic implementer profile and was closed as abandoned. The Op
  record is kept in `kitty-ops/`.
- **The squad.** Five delegates, each loaded with a profile, one of them
  with an opposed lens, deployed by
  `procedure:adversarial-squad-deployment`. This session verified their
  findings first-hand wherever the
  [ledger](./evidence.md#e-6-findings-their-verification-and-disposition)
  says so.
- **Review.** Three reviewers, each loaded with a profile, reviewed the
  draft before presentation: architectural, adversarial and editorial.
  Their findings and what was done with them are in the
  [evidence register](./evidence.md#e-7-review-before-presentation).
