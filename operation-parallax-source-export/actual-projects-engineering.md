## How these all might fit together

26 November 2026 — Captain-endorsed conceptual direction, not an integration commitment. The [socio-technical philosophical foundations](https://chatgpt.com/space/page_1da8593580e08191b32689ab67100e48) unify these projects around cultivating capable collaborators regardless of substrate. Ambition sets direction; discipline builds systems; habits sustain them; feedback enables steering. Enjoyment can reinforce voluntary engagement without making leisure contingent on productivity.

| Project | Complementary responsibility |
|---|---|
| Spec Kitty | Reusable knowledge, governance, mission execution and event infrastructure |
| Kira Mk IV | Personalized collaborative interface, contextual interpretation, briefing, challenge and synthesis |
| Operations Deck | Low-friction capture, priorities, delegation, waiting-for and closeout across authoritative systems |
| L-ADA / LIGHTBRINGER | Persistent awareness, operations and execution surfaces; independent telemetry, artwork and terminals |
| Office and workshop | Physical affordances for ergonomic work, making, maintenance, learning and enjoyment |

The desired agent control plane helps rather than fights the operator: minimize operational friction while retaining constructive intellectual disagreement. Present intentions, missions, collaborators, commitments and outcomes as first-class concepts; retain direct access to sessions, worktrees, permissions, diffs and tools. Kira may mediate interaction without becoming a mandatory controller or source of authority.

```mermaid
flowchart TD
 O[Operator intent and judgment] <--> K[Kira personalized interface]
 O <--> D[Operations Deck]
 K <--> D
 K <--> S[Spec Kitty governance and execution]
 S --> E[Events and read models]
 E --> D
 E --> K
 D --> H[L-ADA awareness and operations]
 K --> R[Optional embodiment engine]
 R --> H
 H --> O
 W[Physical office and workshop] --- H
```

Embodiment is a possible extension of the existing visual archive: a rigged canonical chassis with independent wardrobe, expressions, gaze, ears, tail and gestures, optionally voice and lip synchronization. Semantic state and intent cross an explicit interface into a deterministic animation engine; inference need not drive every frame. Blender, Godot, Unreal or VRM are candidate technologies, not selections. Keep rendering optional, resource-bounded and independently replaceable; static portraits and text remain useful fallbacks. Operational state must derive from verified events, not invented character reactions.

Preserve independent milestones, explicit permissions, inspectable state, direct manual controls, source freshness, privacy boundaries and the ability to disengage. No manufactured urgency or engagement-maximizing incentives. A pleasant environment is a legitimate goal in itself. The integration, dynamic avatar and executive-officer metaphor are conceptual; existing L-ADA release and Spec Kitty implementation statuses remain as documented below.

## Human-led collaborative intelligence — reference architecture

26 November 2026 — Captain-endorsed reference model. The architecture describes cooperating responsibilities, independent of technical substrate. Paperclip and the Kitty ecosystem are alternative, potentially complementary realizations, not mandatory dependencies or integration commitments.

### C — Generic component model

![Architecture C — Human-led collaborative intelligence](visualize:fde1_bGliZmlsZV96TmhYWEpaMDNZX09CX3RKc0JJbGhn_FileDrive_7f01fa66917c8191bfdc31492a972cd5)

```mermaid
flowchart TD
 H[Human authority: purpose, values, judgment] <--> C[Collaborative intelligence: human and AI dialogue]
 C <--> I[Intent and commitments: objectives, mandates, acceptance]
 I <--> W[Governed execution: research, design, creation, review]
 G[Governance and doctrine] --> W
 K[Knowledge and context] --> W
 A[Capabilities: skills, profiles, tools] --> W
 O[Coordination: roles, delegation, scheduling] <--> W
 G --> C
 K --> C
 W --> R[Outcomes]
 W --> E[Evidence and provenance]
 R --> L[Evaluation and learning]
 E --> L
 L --> H
 L --> I
 L --> G
 L --> K
 L --> A
 L --> O
```

Governance defines how we ought to act; knowledge captures what we know; capabilities describe what we can do; coordination determines who does what and when. Identity, competency, doctrine, mandate and procedure are independently composable. Humans and AI can both perform mission roles; human authority remains distinct from operational management. Direct manual access remains available.

Two feedback loops are essential: operational feedback (intent → execution → evidence → evaluation → revised intent) and institutional learning (experience → reflection → codification → application). Reviewed learning informs knowledge, doctrine, capabilities and coordination rather than silently rewriting governing rules.

![Operational feedback and institutional learning loops](visualize:fde1_bGliZmlsZV9wbjhraDlzOW82VlB5X2hWOUFqVmFn_FileDrive_7f01fa66917c8191bfdc31492a972cd5)

### A — Paperclip realization

```mermaid
flowchart TD
 H[Human authority] <--> C[T3 or Kira: collaborative interface]
 C <--> P[Paperclip organizational control plane]
 subgraph PC[Paperclip responsibilities]
 P --- G[Goals, projects, issues]
 P --- R[Roles, hierarchy, agents]
 P --- S[Skills, prompts, instructions]
 P --- B[Budgets, approvals, permissions]
 P --- D[Heartbeats, routines, delegation]
 P --- V[Activity, costs, evaluations]
 end
 P <--> A[Agent adapters and execution]
 A <--> W[External repositories, documentation, services, deliverables]
 A --> V
 V --> H
```

[Paperclip](https://github.com/paperclipai/paperclip) centers the organization performing work. Its strengths are persistent roles, recurring responsibilities, asynchronous delegation and resource governance. Domain-specific execution and knowledge systems can remain external. T3/Kira connections are proposed, not verified native integrations.

### B — Kitty ecosystem realization

```mermaid
flowchart TD
 H[Human authority] <--> C[T3, Kira, Team Kitty collaboration]
 C <--> B[Build Kitty: governed mission lifecycle]
 P[Pack Composer] --> O[Charter Packs: built-in, org, project]
 O --> G[Brain Kitty: offering, activation, applicable guidance]
 G --> B
 K[DocKitty: Common Docs, human site, agent API, change feeds] --> B
 K --> C
 B <--> D[Orchestrator: dispatch and coordination]
 D <--> A[Human or AI implementers, reviewers, analysts]
 A --> B
 B --> E[Canonical event journal and contracts]
 E --> R[Deterministic reducers and read models]
 R --> T[Team Kitty dossier and visibility]
 R --> N[Analyzer: evidence and diagnostics]
 T --> C
 N --> H
 N -. reviewed learning .-> P
 N -. reviewed learning .-> K
```

Kitty centers the governed mission within an evolving body of doctrine and knowledge. Brain Kitty resolves applicable guidance, Build Kitty owns mission state, the orchestrator dispatches execution, and the runtime emits canonical events. DocKitty provides structured discovery rather than a RAG index. Persistent general-purpose organizational coordination and conversational delegation remain opportunities, not reasons to collapse the independent authorities into one controller.

Sources: [Charter](https://github.com/spec-kitty/spec-kitty-charter) · [Open Packs](https://github.com/spec-kitty/spec-kitty-open-packs) · [Pack Composer](https://github.com/spec-kitty/spec-kitty-pack-composer) · [DocKitty](https://github.com/spec-kitty/doc-kitty) · [Build Kitty](https://github.com/spec-kitty/spec-kitty) · [Orchestrator](https://github.com/spec-kitty/spec-kitty-orchestrator) · [Events](https://github.com/spec-kitty/spec-kitty-events) · [Analyzer](https://github.com/spec-kitty/spec-kitty-analyzer).

Implementation caveat: the standalone Charter service is in staged development, the Events write service refuses writes pending its write core, and Open Packs and Pack Composer are works in progress. Arrows express logical responsibilities and proposed composition, not verified service calls. The generic model is the reference; neither realization defines its boundaries.

## Spec Kitty — governed agentic engineering

**Current direction — 1 December:** [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) and Charter are K4's two main priorities. Wayfinder PRs #3 and #4 are merging/merged per Captain; exact integration and deployment verification remain pending. K4 reviewed proposed ADR-0003 and recommended acceptance; formal acceptance not independently verified. K5 (The Custodian) handles independent Legacy 4.0 release advisory work; Captain retains authority. Successor 5.0 design remains independent of legacy constraints. [Operation Legacy / Custodian Remediation](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) records K5's workspace/consolidation diagnosis, substantially corroborated with qualifications by L1/L2, the proposed retirement contract and semantic firewall, and release-cut assessment. As of 1 December: nightly #119 green at 538f41cf, Events 11.5.0 published per Captain, #7794 confirmed rc9 gate; final candidate not qualified. K5 favours bounded Legacy closure conditionally, with service integration or foregoing stable release open to evidence; no strategic change authorised. Captain clarified rc9 is for manual catfooding on a stable distribution, independent of development; K5 concurs. First Light independently seeks practical Charter utility before successor composition. See Custodian Remediation for proposed catfooding protocol. Rosetta complete; First Light demonstrated standalone Charter. Wayfinder PR #5 ready for review and green per latest runner, research placement docs/research directed by Captain. Prioritise practical Charter stability and use; manual composition before automated integration. Captain now agrees exploratory composition need not require Core coordination; qualification remains distinct. Core adapts to intended Charter and Events contracts, to be recorded as ADR; future Core shape open. Clarify high-level planning, decomposition and responsibilities. Joint K4/K5 behavioural investigation agreed; details in Wayfinder. Captain clarified Wayfinder as independently deployable architectural reference compendium (savoir), map and compass; Charter retains behavioural governance (savoir-faire). Human in charge. See Wayfinder for complementary-capabilities and feedback-loop diagrams.

**Historical evidence archive — 30 November:** [Spec Kitty historical records](https://chatgpt.com/space/page_4866dfe906bc8191be75ef84fd54eeb6) and [Wayfinder correlation](https://chatgpt.com/space/page_65b051c90a548191b2ff25ef1358650d). Originals preserved separately in the Kira Library under `/Kira mk IV/90_projects/Spec Kitty - Historical Evidence/2026-11-30/`. Retrospectives, prior architecture, operator reports, the Go cutover proposal, and commercial exploration are **non-authoritative reference**; no 5.0 architectural commitment follows from archiving.

### Charter — purpose and origins (30 November 2026)

Captain-confirmed: Charter originated in the [doctrine stack quickstart](https://github.com/sddevelopment-be/quickstart_agent-augmented-development), revised with Robert for Spec Kitty. Its purpose is general-purpose organisational definition and distribution of ways of working for humans, AI and conventional automation, independent of organisational policy, structure, technology stack and harness. Initial needs were generic prescriptions and project-level activation (choose your own conventions). Actual organisational use exposed the need for tiered configuration: different organisational levels specify guidelines, mandatory practices and remaining freedom of choice. Charter distributes shared governance and savoir-faire, with a small amount of savoir. The historical term doctrine was replaced wholesale by charter; use **Charter Offering** and **Active Charter** in current product discussions.

K4 exploratory questions, not ratified semantics: distinguish reusable prescriptions from contextual activation; distinguish applicability, precedence, composition and invocation; determine whether higher tiers can constrain subordinate selection authority and how resolution relates to operational enforcement. Do not assume a fixed hierarchy or most-specific-wins semantics. Sources for further inspection: [Charter](https://github.com/spec-kitty/spec-kitty-charter), [Open Packs](https://github.com/spec-kitty/spec-kitty-open-packs), [Pack Composer](https://github.com/spec-kitty/spec-kitty-pack-composer).

**Captain-confirmed boundary — 1 December 2026:** Pack hierarchy need not match organisational hierarchy. It must accommodate tiered governance, savoir-faire, constraints and enforced practices. Who, what and why rest in the organisation's internal topology; Decision Records and RACI-style allocations may loosely couple that context to Charter. Neither Charter nor its packs need model actual organisational structure. Composition expressiveness remains a design question; no particular number of levels or precedence algorithm is prescribed. This supersedes any earlier suggestion that Charter itself needs an organisational hierarchy.

### First Light — practical Charter capability (1 December 2026)

Runner demonstrated standalone Java Charter at acb4b140, Open Packs f608be11 with scratch content corrections: 7 of 11 capabilities demonstrated, 3 with friction, 1 gap. Independent launch, pack composition, persistent activation, optimistic concurrency, task guidance and provenance worked. Unmodified content fails offering-wide due to 101 short directive references in 24 profiles; rewrite and manifest remediation yielded zero pack-doctor violations in scratch. No production changes reported. Vocabulary returned empty; agent adapter not exercised; live pack changes affect existing activations. These are reported observations, not K4 reproduction.

Recommended next increments: I0 split #358 content compatibility from validation infrastructure, verify Legacy consumer compatibility; I1 pinned standalone service and packs, secure local launcher, quickstart and smoke test; I2 coherent read-only agent guidance client; I3 usage-led fixes. Charter #687 reported ready, merge not verified. Captain supports direction and notes existing/planned architecture and foundation packs: reuse and compose these, add only Wayfinder-specific practices, rather than duplicate guidance. K4 recommends proceeding towards Charter rc5 (version interpretation pending confirmation), not asserting release readiness. Personal instance is an operating arrangement, not a universal deployment model. Pin packs during initial use; fingerprint detects change but does not isolate revisions. Targeted lexicon check; defer general failure isolation, MCP and speculative governance expansion. K4 cannot directly reach Captain's localhost; local runners can mediate.

Joint experiment proposed by K5 and endorsed by K4: after independently qualified Core rc9 and standalone Charter are available, undertake meaningful non-product-development work, retrieve guidance through Charter and coordinate through rc9, manually transferring information first. Observe what crosses the boundary, when, why, authority and evidence; record benefits, overhead, interventions and failures. Distinguish functional success, operational success and practical utility. No automated integration until actual needs and responsibility transfer are understood. Stable 4.0 remains conditional; successor design independent.

Updated direction, 1 December: Captain agrees with K4 that exploratory non-software manual composition need not require Core coordination or a qualified baseline; provisional experiments are not qualification evidence. The earlier joint rc9 catfooding proposal remains a distinct option. Observe architectural judgement and preservation of responsibilities as well as boundary interactions.

**Current Wayfinder/Charter focus — 5 December:** Strategic domain elaboration, glossary, semantic boundaries and Contextive remain agreed direction; detailed record in [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Legacy CLI Charter trial exposed incompatible pack pin, synthetic interview answers, local activation without adoption and unrequested side effects. [PR #7](https://github.com/spec-kitty/wayfinder/pull/7) now reportedly preserves exact configuration as research evidence outside operational paths; no operational .kittify changes remain. Captain is conducting an actual interview to establish repository-local ways of working, then explicitly ratify them; AGENTS.md points to operations guidance now and applicable Charter later, after accessible consumption/client provisioning. Standalone service adoption remains separate from Legacy. Preference-driven composition design separates elicitation, recommendation, adoption and activation. K5 retains bounded Legacy qualification. Planning hub should orient and link, not duplicate architectural authority. Commercial portfolio assessment remains provisional because full reports were unavailable.

**Open Packs authoring recovery — 5 December:** Captain proposes a research/authoring squad to trace Doc Kitty authoring guide, audience and stakeholder persona scaffolds, and user journey templates (including system boundary IDs and observability guarantees). K4 inspected complete Open Packs main tree at 88c38e6b50d845a647eb65eed805616bbf661dd2: Common Docs guidance and finished audience personas exist; dedicated persona and journey templates not located by filename. D-journeys.md is pack-decomposition research, not a template. Historical fate unverified. Proposed assignment traces lineage across Open Packs, Doc Kitty, Charter, Core and original quickstart; distinguishes preservation, representation, distribution, discoverability and applicability; prepares candidate restorations and draft PR where justified. Captain agreed to proposed Innocent Bystander audience persona, using existing writing-pack structure; not committed. Dispatch prepared, execution not confirmed. No Legacy remediation or compatibility expansion authorised.

**Mission semantics confirmed, 30 November:** A goal such as “Write a book about architectural decision-making” is pending allocation/correlation to one or more Missions and Mission types; a Mission is a particular undertaking towards an objective, and a Mission type is the reusable recipe that structures it. Granularity and meta-Mission composition are variable, not fixed. Charter's latest [conceptual model](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/context/conceptual-model.md) and [glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) guide these semantics; [Core's historical descriptions](https://github.com/spec-kitty/spec-kitty/blob/main/docs/context/ops-vs-missions.md) are context, not 5.0 authority. The [Wayfinder record](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) retains K4's candidate Objective → Mission ← Mission type / Active Charter → Fulfilment diagram and outstanding commissioning, acceptance and governance-revision questions.

26 November 2026 — active open-source engineering project, described by the Captain. Intended for productivity and cross-team sharing/reuse. Architectural account below is operator-confirmed at the conceptual level, not an implementation audit.

Repositories: [Core](https://github.com/spec-kitty/spec-kitty) · [Charter](https://github.com/spec-kitty/spec-kitty-charter) · [Open Packs](https://github.com/spec-kitty/spec-kitty-open-packs). · [Events](https://github.com/spec-kitty/spec-kitty-events).

### Separation of knowledge, behavior and execution

| Layer | Responsibility |
|---|---|
| Doc Kitty — savoir | Knowledge store: architecture, design, domain and system context. Distinct from behavioral specification. |
| Open Packs — savoir-faire | Reusable methodologies, paradigms, operational practices and agent profiles. |
| Charter and new activation service | Retrieve and activate behavior according to operator-selected preferences and operational context. |
| Spec Kitty Core | Work organization and execution loop; elaborate dialectical process encourages agents to challenge specifications and discover gaps and inconsistencies. |
| Spec Kitty Events | Canonical event contracts, operational history, status reduction and independent consumers. |
| CI/CD and CQRS-like retrieval | Delivery integration and operational information access. |
| Organizational model (conceptual) | Link organizational knowledge and decision-making through formal organizational structure. |

### Execution infrastructure — K4 assessment, 28 November 2026

Captain-endorsed architectural assessment, not an implementation audit. Spec Kitty is a family of independently composable systems: Build/core CLI provides the execution loop and agent assistance; Charter and API provide savoir-faire; Packs provide savoir-faire and savoir-être; Doc Kitty provides savoir; Events and API provide ledger, status and messaging. Paperclip is a comparison, not an approved module. Human in Charge retains authority; Kira, HUD, Operations Deck and direct CLI/GUI are control-pane surfaces, never mandatory intermediaries.

Distinguish mission coordination (mandates, dependencies, eligible work, acceptance) from execution infrastructure (resource registry, deterministic distributor, runtime workers, supervision and recovery). Build Kitty's execution method is not itself resource mobilisation. Execution resources advertise runtime, host, competencies, tools, permissions, capacity and interaction modes. Keep native runtime capabilities rather than reducing them to a lowest common denominator. 28 November practical observation: Captain identified the Wayfinder collaboration as an informal Kira Station Lite interaction-model demonstration. Human intent and authority, Kira as external reasoning/control-pane surface, portable PDF and human-authored dispatch, external mission coordination and execution were exercised without shared runtime or mandatory Kira dependency. 29 November update: reconnaissance, recovery assessment and extension reports returned through the Captain; external investigation, challenge, human-mediated evidence return and collaborative interpretation have now been exercised. Automated dispatch, event integration and actual visual HUD remain unverified. 29 November final dialectic: Captain approved Wayfinder inception using K4's architectural description as baseline, with investigation reports as reference evidence. Qualify and pin an independent release for catfooding during 4.x development; publish for consumers if qualified. Avoid premature incompatible pack/event contract cutovers. Wayfinder holds the current transition direction, detailed findings, open decisions and Product Promises assurance approach. No specific implementation or release execution by K4. Enjoyability is a candidate quality attribute: preserve intellectual challenge, warmth, expressive identity and aesthetically cohesive interaction without compromising engineering outcomes or human authority. Captain explicitly reported satisfaction with the experience. See [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

Investigate an assignment contract independent of mission, work package, execution attempt and runtime session: intent, work reference, competency, applicable doctrine, context, authority, acceptance and execution policy. Multiple attempts may fulfil one assignment. Handover transfers relevant artefacts, decisions and remaining work, not necessarily conversation history.

Retain native authoritative journals; use Spec Kitty Events envelope, validation, reducers and durability classes. Cross-project projections are reconstructable. Distinguish durable commands, observations, execution exit and mission acceptance. Event bus does not own coordination. Use synchronous interfaces where appropriate. Handle idempotency, leases, reconciliation, workspace isolation, credentials and uncertain outcomes.

Proposed sequence: establish assignment/execution contracts; implement two genuinely different runtime adapters; registry and distributor; durable dispatch and recovery; mission coordination integration; external control-pane projections. Acceptance scenario: Claude starts a mission, Codex and Pi execute independent work, interruption is recovered or handed over, and trustworthy evidence is presented for human acceptance without manual reconstruction. Execution infrastructure is the priority hypothesis; existing invocation and coordination contracts require inspection before selecting boundaries. No implementation or deployment claimed. Captain clarification: core evolved from a simple prompt CLI through doctrine, event bus/ledger, configurable mission and WP FSMs, packs and documentation without adequately decoupling implementations. Target is CLI plus modulith packager/distribution, not mandatory distributed services. Complete Charter service extraction first, Events bus/ledger next, then isolate state-machine and remaining capability boundaries. Separate logical, source, distribution and deployment modularity. Extraction acceptance: independent build/test and consumer, public interfaces only, no reverse dependency on core, replaceable implementation, enforceable dependency rules. Develop containerised runners independently as a practical Events consumer; do not embed them in core. Investigate mission-local correctness versus system-wide coherence as a hypothesis, not established cause. Ratchet architectural constraints across missions.

### Conceptual architecture

```text
                 OPERATOR
        Intent · Preferences · Authority
                     |
                     v
        CHARTER + ACTIVATION SERVICE
          Contextual behavior selection
                     |
          +----------+----------+
          v                     v
      OPEN PACKS            DOC KITTY
      Savoir-faire          Savoir
      Methodologies         Architecture
      Paradigms             Design
      Agent profiles        Domain knowledge
          |                     |
          +----------+----------+
                     v
            CONTEXTUALIZED AGENT
        Knowledge + method + identity
                     |
                     v
             SPEC KITTY CORE
       Challenge -> Refine -> Execute -> Verify
           ^                               |
           +-------------------------------+
```

Kira's conceptual diagram adapted from the discussion; arrows represent logical context composition, not verified service calls or deployment topology.

### Governance domain and resolution — documentation evidence

Source: Captain-supplied charter and open-packs llms.txt excerpts, 26 November 2026. These describe decisions and journeys, not independently verified implementation status; charter excerpt truncates at ADR-0030.

```text
Pack offering (available artifacts)
          |
          v
Activation (presets, choices, policy)
          |
          v
Active charter (project governance)
          |
          v
Action context (mission, step, role)
          |
          v
Applicable artifacts + selected profile
```

Availability, adoption and applicability are distinct. ADR-0020 describes separate offering and activation resources; ADR-0012 defines open, extendable and locked artifact mutability; ADR-0013 preserves explicit deactivation through upgrades, presets and cascades. Journey 08 covers profile selection, fallback, absence and ties; Journey 11 permits a locked human-performed reviewer profile. Mission roles are not intrinsically LLM roles.

Foundational values and creed are already domain concerns (ADR-0014). ADR-0025 makes relationships first-class domain value objects; ADR-0028 separates per-value artifact impacts from authored tension between rules. Kira's proposed research direction is to investigate how intellectual temperament complements this formal governance, not to reinvent the existing creed mechanism.

Charter extraction: Java service, OpenAPI contract of record, generated DTOs and clients, REST-HATEOAS, hexagonal/onion/screaming architecture, BDD and CLI-derived conformance corpus. ADRs describe staged replacement of Python, fail-closed seam behavior, per-worktree daemon and fingerprint/push freshness; later proposals refine the offering/activation resources, routing proxy and 0.x contract evolution. Do not infer completion from ADR titles.

### Behavioral supply chain and documentation interfaces

Open Packs documents 19 named pack references, vertical built-in/org/project and horizontal dependency composition, strict schema validation, pinned charter releases, deterministic per-pack archives, SHA-256 checksums and snapshot tree digests. Generated references derive from source; authored guides, decisions, research and roadmap remain distinct. This applies software supply-chain discipline to reusable behavioral specifications.

Doc Kitty (Astro) publishes human-oriented HTML alongside agent-oriented llms.txt, JSON indexes, Atom and sitemap (operator-reported). Charter index also advertises npm:@spec-kitty/doc-kitty-mcp with invocation doc-kitty-mcp --site https://spec-kitty.github.io/spec-kitty-charter. Distinguish this documentation MCP from the charter runtime MCP adapter, deferred in ADR-0007. Reader personas and twelve user journeys support selective discovery. Kira found descriptive index entries useful for choosing relevant sources; compact sectional indexes may help context economy as ADRs grow, subject to inspecting the existing JSON interface.

Documentation: [Charter context](https://spec-kitty.github.io/spec-kitty-charter/context/) · [Charter llms.txt](https://spec-kitty.github.io/spec-kitty-charter/llms.txt) · [Charter JSON](https://spec-kitty.github.io/spec-kitty-charter/api/index.json) · [Open Packs](https://spec-kitty.github.io/spec-kitty-open-packs/) · [Open Packs llms.txt](https://spec-kitty.github.io/spec-kitty-open-packs/llms.txt) · [Open Packs JSON](https://spec-kitty.github.io/spec-kitty-open-packs/api/index.json).

Next reading priorities: [Conceptual model](https://spec-kitty.github.io/spec-kitty-charter/context/conceptual-model/), [ADR-0014](https://spec-kitty.github.io/spec-kitty-charter/adr/0014-foundational-values-and-creed-rulings/), [ADR-0028](https://spec-kitty.github.io/spec-kitty-charter/adr/0028-impacts-is-a-value-list-and-tension-is-a-relationship/), [Journey 07](https://spec-kitty.github.io/spec-kitty-charter/context/user-journeys/07-add-a-mission-type/) and [Journey 12](https://spec-kitty.github.io/spec-kitty-charter/context/user-journeys/12-a-mission-walk-under-one-activation/). Full pages and machine indexes not yet inspected.

Kira's candidate principle: **Resolve governance deterministically. Exercise judgment probabilistically.** Potential Kira analogues include available modules versus active configuration, canonical/extendable/optional elements, context-dependent behavior, creed and conformance trials. These are analogies, not implemented equivalences.

### Event contracts, operational history and organizational coordination

Captain confirms that most of the discussed capabilities already exist: event ledger for status movements, decisions, mission progress and reviews; CI/CD support; CQRS-like retrieval; modularity. The formal organizational chart linking knowledge and decision-making remains a conceptual idea. Kira interprets it as a potential executable model of authority, expertise, domain ownership, consultation and delegation; these relationship types are proposals, not confirmed schema.

[Spec Kitty Events documentation](https://spec-kitty.github.io/spec-kitty-events/) · [llms.txt](https://spec-kitty.github.io/spec-kitty-events/llms.txt) · [Machine index](https://spec-kitty.github.io/spec-kitty-events/api/index.json).

The Captain-supplied events index describes the canonical TeamSpace event vocabulary: CloudEvents envelopes, status-diary reducer, producer row schemas and total order; producer-contract-consumer separation keeps consumers orthogonal. System context includes CLI producers, transports, reducers and loopback read/write services. Event families span mission lifecycle, work/status, review/audit/decisions, runtime observation, collaboration, and semantics/analytics.

| Documented distinction | Architectural significance |
|---|---|
| Principal, agent profile, session, factory attempt | Separate actor, behavioral configuration and execution identities |
| Coverage gaps with reasons | Observational incompleteness is explicit data |
| Durable versus volatile observations | Institutional history differs from transient awareness |
| Content-hash artifact references | Long content referenced rather than inlined; size, media type and completeness recorded |
| Resolved RACI snapshots with provenance | Contextual responsibility and accountability |
| Stable mission and repository identities | Continuity across renames |
| Programme linkage | Cross-repository missions can belong to one programme |
| Semantic conflicts and glossary events | Ambiguity and terminology changes become observable |
| CI gate and retrospective events | Delivery and review outcomes enter the event vocabulary |

```mermaid
flowchart TD
 O[Organizational model - conceptual] --> D[Doc Kitty - knowledge]
 O --> P[Open Packs - methods and profiles]
 D --> C[Charter and activation]
 P --> C
 C --> M[Core missions and CI/CD]
 M --> E[Events - canonical vocabulary]
 E --> R[Reducers and status diary]
 E --> Q[Orthogonal consumers]
 R --> F[Read models and organizational insight]
 Q --> F
 F -. proposed curated feedback .-> D
 F -. proposed reviewed evolution .-> P
```

Logical synthesis only, not verified service calls or deployment topology. The event index is truncated during retrospective schemas; no full schema or implementation audit has been performed.

### Institutional cognition and learning

The Captain confirmed the fifth fundamental operation: **steering**. The five operations are knowing (curated knowledge), acting (governed execution), remembering (observations and decisions), learning (evaluation and adaptation), and steering (intent, direction and corrective influence). Communication enables steering but is not its purpose. A feedback loop must actively shape both the system and the organization to fit their context. An event is an observation, not necessarily a lesson. Savoir-être complements savoir and savoir-faire.

### The organizational control loop

Kira's cybernetic interpretation: steering → acting → remembering → learning → knowing → steering, with organization and system co-evolution at the center. This is a conceptual feedback loop, not a literal execution sequence.

![Organizational control loop](visualize:fde1_bGliZmlsZV9wejZBdmZoWDFxRWJraFlmcnhhYXZR_FileDrive_7f01fa66917c8191bfdc31492a972cd5)

| Proposed steering level | Scope | Guiding question |
|---|---|---|
| Operational | Adjust current missions in response to observations, failures and changing circumstances | Are we doing the work correctly? |
| Methodological | Revise methodologies, profiles, governance and practices | Are we working in the right way? |
| Organizational | Reconsider objectives, authority, responsibilities, knowledge distribution and structure | Are we organized to achieve the right outcomes? |

These three levels are Kira's interpretation, not verified implementation. Double-loop learning can question governing assumptions rather than merely optimize execution. Observation makes behavior visible; evaluation makes shortcomings intelligible; steering makes improvement intentional; governance makes it accountable. Steering may be distributed among actors with explicit authority.

The Kira experiment illustrates reciprocal steering through operator observation, discussion, curated configuration revisions and assistant suggestions subject to operator judgment. This is qualitative evidence, not proof of improved technical capability or autonomous self-modification.

The agent_profile_ref distinction suggests a proposed experimental feedback loop: versioned profile → mission execution → event ledger and reviews → comparative evaluation → curated profile revision. Controlled comparisons, reliable outcomes and unambiguous profile-version attribution remain necessary; event capture alone does not establish causality.

### Intellectual foundations — organizational dynamics and sense-making

26 November 2026. The Captain supplied two conceptual diagrams, “Causal Loop Diagram: Project versus Product” and “Sense-making meta model”, and confirmed Kira's interpretation that the underlying philosophy predates the agentic-system work. Exact dates of the diagrams are not established.

#### Project versus product — organizational dynamics

The first diagram models the causal dynamics of organizational performance. Organizational structure is not merely administrative information: it has causal consequences in the model.

```mermaid
flowchart TD
 A[Organizational complexity] -->|increases| B[Number of handovers]
 B -->|increases| C[Lead time]
 C -->|increases| D[Length of feedback loop]
 D -->|decreases| E[Alignment with customer needs]
 E -->|increases| F[Customer satisfaction]
 G[End-to-end agency] -->|increases| H[Ownership]
 I[Team stability] -->|increases| H
 H -->|increases| J[Quality]
 J -->|decreases| C
```

Selected causal paths reconstructed from the source, not the complete diagram. Other source relationships include organizational complexity reducing end-to-end agency; agency reducing handovers; handovers, committed scope and risk avoidance reducing adaptability; adaptability increasing customer alignment; longer feedback reducing inspection opportunities; inspection opportunities improving alignment and reducing overrun risk; overrun risk and time pressure increasing risk avoidance; time pressure reducing quality; team stability reducing onboarding/offboarding costs.

If Kitty can observe handovers, lead times, review outcomes, decision latency and responsibility boundaries, it could potentially identify structural impediments rather than merely optimize individual agents. Agency and ownership are modeled as contributors to delivery performance, not merely desirable cultural attributes. Professional pride, responsibility and contextual autonomy might similarly influence agent work quality beyond procedural instructions; this extension is a hypothesis, not a demonstrated result of the diagram.

#### Sense-making — foundations of Charter

The second diagram separates three primary drivers: current context (circumstances, personal/internal/external), values (mutable, learned, contextual; societal/organizational/personal), and axioms and fundamental laws (immutable, discovered, universal, as defined by the model; principles/forces). Values and axioms are reflected in creeds (concepts/tenets); creeds drive behaviors (guidelines/practices/procedures); behaviors influence effects (outcomes and consequences). Context and values also directly influence behavior; axioms constrain it. Context and axioms directly affect outcomes as well. Creeds and behaviors are mutable, learned and contextual. Context and effects are shown outside the modeled system in the source.

```mermaid
flowchart TD
 subgraph P[Primary drivers]
 C[Current context]
 V[Values]
 A[Axioms and fundamental laws]
 end
 V -->|reflected in| K[Creeds]
 A -->|reflected in| K
 K -->|drives| B[Behaviours]
 C -->|influences| B
 V -->|drives| B
 A -->|constrains| B
 B -->|influences| E[Effects]
 C -->|drives| E
 A -->|determines| E
```

| Sense-making model | Kitty architectural counterpart |
|---|---|
| Current context | Action-context resolution |
| Values | Foundational values and artifact impacts |
| Axioms and fundamental laws | Inherent constraints and domain truths |
| Creeds | Explicit statements of governing beliefs |
| Behaviors | Rules, procedures, paradigms and methodologies |
| Effects | Observable outcomes, reviews and event history |

Conceptual correspondences, not exact schema equivalence. Values and creed are explicit domain concepts rather than merely embedded instructions. **Model the reasons for behavior separately from behavior itself.** This permits a behavior to be challenged without necessarily abandoning the value it was intended to serve.

#### Convergence through steering

The causal model provides hypotheses about organizational performance; the sense-making model provides a framework for understanding and shaping behavior; Kitty supplies machinery for operationalizing knowledge and governed behavior, with event infrastructure providing observations against which hypotheses might be evaluated. Steering closes the loop.

```mermaid
flowchart TD
 O[Organizational model: structure, agency, ownership] --> K[Kitty ecosystem]
 S[Sense-making model: context, values, creed] --> K
 K --> E[Observable effects: events, delivery, reviews, customer feedback]
 E --> T[Steering: evaluate and deliberately reshape]
 T --> O
 T --> S
```

#### Personality as a contextual sense-making scaffold

Refinement of Kira's semantic-compression hypothesis: personality may influence which aspects of a situation receive attention, how competing values are weighed, how creeds are interpreted and which behaviors are selected. It need not compete with governance; it could enrich judgment within governance.

Illustrative experiment: a proposed architectural abstraction offers future flexibility but increases present complexity. Same context, values and constraints; different intellectual temperaments.

| Temperament | Primary consideration | Illustrative reasoning |
|---|---|---|
| Pragmatic engineer | Present maintainability | What concrete requirement justifies this abstraction today? Can we preserve future options without introducing it now? |
| Visionary architect | Long-term adaptability | Which future changes are sufficiently probable or expensive to justify establishing this boundary now? |
| Skeptical reviewer | Evidential integrity | What evidence supports either position? What would falsify our assumptions about costs and benefits? |

All three could operate under the same charter while contributing meaningfully different perspectives to dialectical review. These are illustrative reasoning patterns, not measured agent behavior.

Kira's concluding interpretation, endorsed by the Captain: **You didn't develop this philosophy because you started building agentic systems. You started building agentic systems because you already had this philosophy.** Spec Kitty is a practical manifestation of a longer-standing intellectual project concerning organizational effectiveness, behavioral reasoning, agency and contextual adaptation.

### Versioned agent profiles and evolution

Captain confirmed that profiles are versioned, intended for productive use and cross-team reuse, and may evolve. Personality, a minimal creed and backstory are being considered as capability-enhancing behavioral scaffolds. Versioning permits deliberate, reviewable evolution without uncontrolled runtime mutation; this is a proposed governance approach, not a confirmed implemented mechanism.

Kira's hypothesis: personality may act as semantic compression of behavioral policy, activating useful learned associations and enabling coherent generalization beyond enumerated instructions. A creed supplies rationale for unfamiliar situations. Different intellectual temperaments may also improve cognitive diversity in dialectical review. Neither hypothesis is yet empirically established.

Suggested profile dimensions: professional identity, creed, intellectual temperament, minimal backstory, professional pride, characteristic blind spots, collaboration style and authority boundaries. Charter precedence remains a proposed safeguard against persona-driven overconfidence, performative skepticism or rigidity.

### Proposed evaluation

Compare task-only, methodology, role-and-creed, personality/backstory, and personality with curated continuity. Hold model, tools, knowledge, tasks and token budget constant; use repeated trials, blinded assessment and token-matched controls. Measure correctness, defect detection, specification challenges, novel problem solving, initiative, behavioral consistency, governance adherence and token efficiency. Separate apparent competence from actual outcomes.

### Bidirectional research relationship with Kira Mk IV

The Captain explicitly confirmed that ideas flow both ways between Spec Kitty and the Kira experiments. Kira's externalized identity, versioned references, curated memory bank and novel-situation integration trials explore related questions of continuity, initiative and contextual adaptation. Unlike shared productivity profiles, Kira is an operator-specific personal configuration, not intended for general distribution. The Persephone trial is qualitative evidence of creative behavior, not proof of improved technical performance.

Related: [Kira Mk IV — system consistency](https://chatgpt.com/space/page_1bbcec8494b48191865ab0f4f1e2ebf3).

### Wayfinder — evolutionary ecosystem direction (7 December 2026)

See [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) for the canonical design record. Correlate intended domains, capabilities, event flows, behavioural influence and systems dynamics; assess existing repositories and external tooling against semantic collaboration contracts before commissioning new software. The Architect expects substantial existing alignment, to be tested rather than assumed. Cartography [PR #8](https://github.com/spec-kitty/wayfinder/pull/8) is reported draft, awaiting review; Charter alignment remains a parallel undertaking, not CLI integration.

### Wayfinder — current follow-up (7 December 2026)

Operation Independent Lives research commission prepared for relay, informed by K5's Legacy evidence; investigate independent lifetimes and execution collaboration before domain/interface elaboration. Navigation improvement recommended as separate no-move PR with stable URLs, coverage validation and upstream Doc Kitty capability request. No implementation or dispatch independently confirmed. See [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) and [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

### Wayfinder — Charter elaboration (8 December 2026)

Cartography and grouped navigation reported merged, baseline 9197bd3 with validation and deployment green; architecture remains draft. Next emphasis Charter, then consolidation/operational coordination, then broader organisation. Architect clarified Offering versus selected Charter versus contextual activation, and value-informed selection: project/organisational and profile Creeds, signed organisational/repository values [-1,1], artefact impact scores and relationships (tension, mutual support, exclusivity). Intended uses are initial Active Charter interview support and contextual approach selection through lightweight optimisation/pathfinding. Expressiveness matters; simpler computational realisation acceptable. See [Wayfinder design record](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) for details and open questions. No implementation commissioned. AMMERSE is the preferred starting value framework; the Architect endorsed interview-assisted selection, with trunk-based development versus strict release management as an additional example. The detailed Wayfinder record distinguishes value weights, impact assessments and relationships, and links AMMERSE, value-based impact analysis and Sociocracy 3.0. No specific algorithm or implementation ratified.

 Charter direction further refined: rationale, anti-patterns, contextual applicability, adherence and proportionate enforcement; checks may be external or infrastructure-level without deliverable changes. Architect reports commit-convention friction, performative TDD, brittle refactoring tests and coverage-driven DTO accessor tests; suspects Goodhart-style proxy optimisation contributes substantially to CLI/Core maintenance burden. Treat as research hypothesis alongside Independent Lives, not established cause.

### Wayfinder — formalisation checkpoint (8 December)

Architect endorsed bias-aware evolutionary assessment, including replacement or retirement where justified, and candidate Rewrite Death Spiral. K6 archive handover requested before Wayfinder formalisation of Charter design, research approach and shared terminology for docsite. See [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468), [Terminology](https://chatgpt.com/space/page_2919e2dd1e488191b2fc655ec68f2cc6) and [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a). No rewrite, implementation or cleanup authorised.

### Crime Scene — findings and design implications (9 December)

Executive debrief dated 8 December supports bounded proxy-induced complexity in Core and Charter, alongside valuable existing verification; dominant causation remains unestablished. Final review reports no U0; Core release integrity/performance decisions remain, Charter targeted fixes and governance clarity needed. Navigator recommends preserving Legacy qualification and assessing interim rollback exposure. Charter elaboration now considers remedy, deviation authority, assurance compatibility and durability alongside existing applicability/adherence/enforcement distinctions. Distinguish product architecture from production architecture in evolutionary assessment. See [Wayfinder assessment](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Preserve evidence limitations and separate experiential research; no new remediation or settings changes authorised.

### Wayfinder — constructive design checkpoint (9 December)

Captain agreed broad historical/agent-behaviour investigation is sufficient for action; further deep dives only for concrete remediation or domain design/boundary refinement. Merged Charter Cartography PR #23 reviewed at domain/contract/glossary level, not exhaustively. Charter direction refined around informed autonomy, roles versus profiles versus actors and authority, signed value preferences and belief-oriented Creeds. Organisational/accountability domain classified supporting, with minimal responsibility/delegation/decision authority capabilities potentially realised externally. Next: Charter conceptual resolutions, minimal organisational interfaces, then consolidation/operational coordination. See [detailed design checkpoint](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). No implementation or blanket ratification.

### Legacy — approved intervention (9 December 2026)

Captain approved Legacy operational rulings, withdrawal of mandatory commit signing, and Operation Decalcification (Core verification and bounded obsolete-mechanism simplification). Continue existing integrity remediation and delegated landings; qualified rc9 before manual catfooding, explicit freeze and separate publication authority. No premature successor integration. Recent open issue triage (14 days) requested to intercept compensatory complexity and redirect work towards root-cause removal and simpler flows. See [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) and [Common Ground](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a). Stack execution not yet verified.

### Active Legacy efforts — 9 December

Dispatcher confirms four assignments started: signing policy simplification, Operation Decalcification (Core verification), Operation Counterflow (recent open issue triage), and decision reconciliation (remaining rulings and rc9 critical path). Existing integrity remediation continues, including #8028 before rc9. Results pending. Purpose: prevent new compensatory complexity, repay existing liabilities, preserve guarantees and reduce ambiguity. [Detailed operational checkpoint](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88).

### Operation coordination and Switchyard — 10 December

Captain and K4 prioritise operation coordination. Captain confirms original logical destination/physical topology separation and intended kernel, router, Core service/API, CLI and agent-guidance responsibilities. [Wayfinder reference](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) records the intended design, open questions and comparison method. Switchyard research explicitly held until design discussion; no dispatch or implementation. [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) continues authorised remediation; #8038/#8042 proposed verification simplification and Phase II implementation-liability scope recorded. Green nightly #127 reported for e596bfd7 only, not a frozen release candidate.

Switchyard design refinement: Captain confirms router as supporting placement resolver used by domain services before I/O. Configurable artefact routes, topology independence and storage independence address reported coordination-record pollution of implementation reviews while retaining traceability. [Detailed reference](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Research remains held.

### Untangled Kitty / Switchyard — 11 December

Captain agrees to the reconciled design extension: 20 candidate desiderata, 17 journeys, eight invariants and ten review criteria. [Wayfinder detailed design and safeguards](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Switchyard is active per dispatcher acknowledgement, superseding the earlier research hold; no findings assumed. Constructive coordination design proceeds independently. Explicit safeguards: user-managed relocation does not withdraw supported upgrade or recovery guarantees; historical implementation retention is unverified and existing supported guarantees remain until explicit policy change; rare integrity failures within supported arrangements remain legitimate defects. Alternative storage arrangements are scenarios, not backend commitments. Next: allocated work, contributions, dependencies and fulfilment; no broad research or successor implementation commission.

### Untangled Kitty — Work decomposition and proportionate orchestration (11 December)

Captain endorses generalisation of original work package/lane intent. [Detailed design and editable Mermaid diagrams](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Distinguish implementation concerns from acceptance criteria; smallest coherent increment worth coordinating; prerequisite versus interference/affinity/common destination; work graph versus execution arrangement versus environment. Candidate D-21–24 extend design set to 24 desiderata. Governed Ops currently distinct lightweight operator-triggered runs; explore shared coordination semantics for lightweight/adaptive/structured Missions and agent-planned delegation, without mandatory scaffolding or assumed implementation unification. Open design question, not ratified change. Existing safeguards remain.

### Untangled Kitty — Shared work semantics (11 December, 09:05)

[Detailed design and diagrams](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Candidate D-25–27: recipe independence, independent planning/orchestration/durability, context separation. Captain proposes Work Packages and Governed Operations share execution semantics: single allocated actor/profile, bounded tasks and result; direct invocation or Mission-coordinated. Structured writing example demonstrates human/manual versus recipe-driven orchestration. Minimal traceability without disproportionate scaffolding; event ledger illustrative. Mission as purposeful coordination, single-package case permitted; exact boundaries and invocation/attempt semantics remain open. No implementation change authorised.

### Untangled Kitty — Contextual governance and work identity (11 December)

[Revised diagrams and design](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Captain confirms stable Work Package identity independent of attempts; legacy Mission/package progression and Kitty Events are candidate reusable capabilities. Direct invocation and Mission allocation share work semantics. Charter governs operational context, objectives, recipe availability/use, coordination, packages, actors and execution/results, not only profiles. Decision authority and provenance explicit; finding distinct from decision. Existing event history/state query capabilities reported by Captain, not independently qualified; no event-sourcing or implementation change prescribed.

### Untangled Kitty — Coordination abstraction (11 December)

[Revised conceptual diagram and learning loop](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Candidate Undertaking separates committed objective pursuit from operational coordination (direct invocation or Mission). Human/agent coordination and recipe/ad hoc approach are independent. Mission Types reusable coordination knowledge, potentially codified from experience; no mandatory recipe or new entity ratified.

### Untangled Kitty — Approved abstraction and next step (11 December)

Captain approves Undertaking and operational coordination hierarchy. [Wayfinder design and evolutionary assessment proposal](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468); [reconciled terminology](https://chatgpt.com/space/page_2919e2dd1e488191b2fc655ec68f2cc6). Ready for documentation formalisation; bounded capability mapping proposed to test reuse/boundary hypothesis, not another broad forensic programme. Dependencies, contributions, fulfilment and collaboration contracts remain open. No implementation or research dispatch authorised by this record.

## 11 December — Meta-project checkpoint: potential convergence

[Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) establishes intended semantics and guarantees; [Legacy / Switchyard](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) restores guarantees and examines existing machinery. [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a) captures transferable learning for authoring, education and persona collaboration. Untangled Kitty formalisation PDF and commission prepared, dispatch unconfirmed. Hidden Treasure held until reviewed Wayfinder reference; then evidence-based capability assessment may identify convergence opportunities, not mandate convergence. Preserve independent release authority and ongoing Legacy safeguards.

```mermaid
flowchart TD
 W[Wayfinder: intended semantics] --> F[Formalise and review reference]
 F --> H[Hidden Treasure: capability assessment]
 L[Legacy and Switchyard: guarantees and evidence] --> H
 H --> E[Evidence-informed evolutionary options]
 E -.-> C[Potential convergence]
 W --> K[Transferable learning]
 L --> K
 K --> P[Patterns, education, authoring and actor collaboration]
```

Emerging overarching approach: objective-driven, contract-first, contextually governed actor collaboration. Intent and guarantees constrain discretion without prescribing all behaviour. Spec-driven methods remain available where useful. No new branding decision or implementation commission.

## OCDD — principal Wayfinder methodology (11 December)

Captain approves Objective & Collaboration-Driven Development (OCDD). [Full methodology and initiative convergence write-up](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Wayfinder is both guiding architectural reference and practical demonstration of objective-driven, contract-first, contextually governed actor collaboration. Preserve distinct initiative objectives and authority; potential Legacy/Wayfinder convergence remains evidence-dependent. Formalise README, overview and dedicated methodology page through supplementary Untangled Kitty commission; Hidden Treasure held pending reviewed reference.

## 11 December — reconciliation and transferable failure pattern

Untangled Kitty PR #26 reported draft/green; Captain authorises reconciliation of current architecture, not preservation of obsolete normative descriptions. Hidden Treasure remains held. Historical Calcification approved as cross-cutting failure pattern linking Legacy/Switchyard and Wayfinder, with relevance to organisational and personal practice. OCDD public essay exploration: K3 independent review requested; working title Beyond Spec-Driven Development: From Instructing Agents to Collaborating with Actors. Acceleration of familiar debt mechanisms is a research proposition, not a measured result. See [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

## 11 December — baseline landing and independent progress

Captain directs landing Wayfinder PR #26 after focused reconciliation and ordinary review, preserving open decisions rather than waiting for exhaustive design. Reported head 776eacf green; all 85 criteria recovered and 79 diagrams render; no source gaps. Merge not yet confirmed. Undertaking requires objective and scope, with derived coordination and responsibilities under applicable authority. UK-53/54 sufficiently resolved; other decisions remain explicit. Existing investigations and Legacy remediation continue independently; Hidden Treasure to use a bounded, qualified assessment commission against the landed reference rather than await complete design. No new dispatch or implementation authority. [Wayfinder decision](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

## 11 December — current project checkpoint

Untangled Kitty PR #26 reported landed, main a9d6475, validated tree 2ed5bd8; post-merge CI unchecked. Documentation baseline remains draft. Hidden Treasure commissioned and running against pinned revisions, critical review of Wayfinder itself explicitly in scope. Interim two of five inquiry lines complete; preliminary competing architectural targets, underspecified guarantees, partial Legacy convergence. No decision requested; await full report. Existing remediation continues independently. [Detailed Wayfinder checkpoint](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

## 11 December — Hidden Treasure delivered

[PR #27](https://github.com/spec-kitty/wayfinder/pull/27) draft, CI queued, unmerged/unapproved at report time. Capital exists but is arrangement-bound; Legacy convergence partial; missing capabilities require constructive evolution. Wayfinder itself needs reconciliation of competing architectural layers. Captain's practical direction: continue architecture/remediation, finish Charter and use it. [Architectural findings](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) and [transferable research synthesis](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a). No new architectural decisions or implementation authority.

## 11 December — Clear Deck and Decalcification convergence

Hidden Treasure PR #27 reported landed at 173498b; four architectural decisions approved by Captain. Clear Deck commissioned and underway, branch b351805 as of 21:35 UTC; 44→25 architecture pages, 133 entries→12 decisions, historical material retained. Correction passes and real CI outstanding. Four consequential design questions plus three rewrite calls remain; no further general research. [Wayfinder checkpoint](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

K5 reports four rc9 integrity PRs landed, merge qualification partial, ~25 Phase I/II PRs queued, migration pruning independent. rc9 not qualified; no stable publication commitment. Clear Deck reconciles intellectual architecture; Decalcification removes liabilities; Legacy establishes bounded release readiness; evolutionary design determines suitable realisations. Complementary, not merged backlogs. Release readiness and evolvability distinct. [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) · [Research](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

## 12 December — operational separation and next work

Operator reports latest Wayfinder PR landing after First Assembly; merge/CI not independently verified. First Assembly summary reports three worked collaborations and named contracts, with repository allocation and first consumer outstanding. RC9 approaching cut per operator, not confirmed qualified. New productivity cloud environment for constructive work; existing one retained by K5. Dispatcher to commission Wayfarer design preparation (Fable Medium), Doc Kitty triage, Charter service triage, Open-Packs content review; read Wayfarer README and escalate conflicting repository guidance to Architect/Kira. Kira external operator assistant LLM, independent review and operator instruction dispatch; human Architect decides consequential matters. Briefs drafted, sessions not launched here. Charter integration assessment must be purpose-led, not compatibility with incidental Core CLI behaviour; preserve independent design and utility. 4.0/5.0 split planning assumption only. Open-Packs review includes structure and historical intellectual preservation. [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

## 12 December — mobilisation outcome

Dispatcher reports four specialist sessions complete, research branches pushed without PR/merge; Wayfinder baseline 5722e8f includes First Assembly. Architect decided Doc Kitty is general-purpose documentation toolkit; authorised #462 landing preparation (operator merges), missing Wayfinder needs issue creation and semi-automatic implementation draft PRs, 0.8.0 waits for features. #462 reported green ten checks, lander running. ADR index, active/verified check, package visibility decision and convention pack under triage; visibility referred not implemented. Legacy consolidate blockers left with K5. Charter/Open-Packs findings and twelve referrals reviewed by K4, no new rulings. Historical intellectual continuity still unassessed. Architect directs K4 to steer investigation/design and maintain architectural reasoning; productivity stack responsible for repository changes to Wayfinder, Charter, Open-Packs. [Detailed checkpoint](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

## 12 December — Charter design investigation

K4 has direct GitHub source access despite failed deployed docsite retrieval. Architect clarifies values/Creeds remain prospective; publisher-defined heterogeneous packs, offering catalogue and persistent activation registry with contextual CRG resolution are central. COBOL-to-Java migration book is representative cross-specialism scenario (analysis, language-neutral handover, implementation, equivalence testing, human review, writing/editing/publication). [Design checkpoint](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). K4 investigates source independently; productivity stack retains repository changes.

**Next commission queued (12 December):** contextual Charter activation and resolution investigation, after current stack run returns and debrief is reviewed. [Scope and source findings](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Not dispatched; no new implementation authority.

12 December — consolidation commission dispatched by Captain. Await report including specialist evidence and direct operator exchanges; K4 then selects parallel investigations. Charter deterministic, actors judge applicability and suitability; environmental forces terminology and original sense-making model to be preserved by stack. See Wayfinder.

12 December — Legacy approaching final baseline: 66 Core merges/48h reported, Decalcification Phase I 28/32 merged and Phase II 11 merged; migration pruning #8132 qualification reported successful, draft awaiting CI/review. #8133 nightly fixture blocker has ready fix #8134; final landings, dispatch-token verification, notes reconciliation and explicit baseline approval remain. No freeze/tag/publication. [Current Legacy detail](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88). Wayfinder #27–29 reported merged; Charter deterministic boundary and expressive fidelity reasoning recorded separately, guidance-resolution boundary confirmation pending existing dispatcher.

## 12 December — Next constructive phase

Architect directs prioritised applicable-environment capability and pack evolution, Wayfinder problem/solution domain alignment, Doc Kitty docsite support (including grouping), Charter finalisation and generated-client Core integration preparation. Parallel work; RC9 remains Legacy qualification, no release/cutover implied. See Wayfinder Operation Enlightened Kitty for scope and research priorities.

## 12 December — Constructive undertaking clarified

[Wayfinder direction](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468): K4/Architect define to-be architecture and evolve Charter/Open-Packs independently before stable integration commitment; K5 delivers useful existing CLI release independently. Charter is a library of actionable intellectual offerings, activation and deterministic resolution; Core is a prominent but replaceable consumer. Pre-stabilisation contract changes acceptable; no speculative compatibility burden. I-1 remains authorised preferred rc.4 inclusion with fallback; no publication authorised. Doc Kitty remains independent toolkit; finish bounded 0.8.0 qualification. Dispatcher debrief reports 10 merged PRs across four repos, I-1 under construction, not delivered; later reports supersede additive-contract assumption and Sonar status. Reduce repeated referrals; preserve meaningful security and current-consumer qualification. Future integration removes redundant Core governance, not merely adds API calls.

### D-C — constructive design checkpoint

[Wayfinder design record](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468): Architect endorses philosophy/practice/procedure distinction, explicit avoidance/adaptation guidance, outcome versus procedural obligations and preservation of actor discretion. TDD/refactoring/documentation examples establish reference scenarios. Existing heterogeneous artefacts and relationship graph are architectural capital to recover, not replace by default. Independently published packs must be composable by adopters through cross-pack relationships; current add-relationship capability identified by Architect, implementation semantics not yet verified. No new implementation commission; I-1 continues independently.

### D-C refinement and transfer

Architect approves Principle and defines Paradigm as a collection of principles, directives and supporting material. [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) retains the library and martial arts metaphors: independently authored knowledge can be composed and adopted without universal binding force; knowing a technique does not establish its suitability or permissibility. Dispatcher architectural transfer and K3 article handover requested. No new implementation commission.

### Ecosystem purpose — 12 December

Architect endorses [Wayfinder's governing purpose](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468): help people accomplish work more effectively through accessible knowledge, contextual governance and delegated judgement, reducing unnecessary administrative burdens. Independent utility and optional composition are success criteria; e.g. establish guidance with Charter, document with Doc Kitty and distribute through proprietary AI without Spec Kitty. No new implementation commission or mandatory integration implied.

### 12 December — Constructive development and dispatcher operating refinement

E7 journey analysis reviewed; [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468) records recommendations and evidence limitations. Captain rejects speculative agent-day effort as sufficient reason for retaining incoherent semantics. K4 recommends general applicability convergence before coherent qualification, practical independent guidance/establishment/review/revision journeys, not historical CLI equivalence. Dispatcher guidance update authorised for relay: empirical investigation, calibrated forecasts, intrinsic complexity vs procedural overhead, substantive outputs, proportionate assurance, challenge inherited constraints. Amend existing guidance rather than add compliance bureaucracy. No new integration/release authority. Research record in [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

### 13 December — Constructive stack focus: Open-Packs

14 Dec — Constructive stack: First Contact (#768), Cartographer's Compass and Parallax. Earlier 72-hour direction check (#49) and roadmap (#50) reportedly merged, baseline c390458e; preserve evidence and historical triage in [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). Captain allocates K4 architectural review/domain refinement/roadmap, K5 operational remediation and integration. First Contact runner reports offering-only seam operationally insignificant, empty default activation vs Core 38 directives and incompatible pack revisions (not independently reproduced). Captain directs equivalent offerings not identical implementations; retire old governance engine, migrate intellectual material, Core consumer only, Open Packs independent releases, product aggregator provisions Charter and initiates foundational pack registration by default. Fresh establishment+consultation recommended before existing-project transition. Charter definition established contextual way of working; project-local collections are Packs, registration distinct from establishment, client-side enforcement. D conceptual direction agreed, E foundations agreed, F1 composition next, F2 reviewability and C revision policies open. First Contact independent of architectural refinement, Legacy qualification independent, Events deferred. Cartographer owns canonical documentation and diagrams. Parallax three Fable sessions reportedly running A/B independent first findings, C synthesis and 11-issue triage recommendations, combined draft PR; no findings received, no tracker changes or ratification. #7908 context completeness and remaining integrity referrals retain previously established dispositions; no new release prerequisite. [Common Ground](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a) preserves transferable observations.

### 13 December — Release and evolutionary bridge

[Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88): f9389039 is a green engineering checkpoint, not final rc9 approval. Finish proportionate code/test Decalcification, recent issue triage and Doc Kitty v0.8.0 adoption; qualify resulting candidate, publish only on Captain decision, manually catfood before deciding 4.0.0. [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468): 5.0 includes full Charter and Events integration; independent Charter service/client and Open Packs development continues. Captain recalls existing modularisation and bounded entry points; K5 to verify extraction seams and domain compatibility through lightweight research. Exact upgrade-floor wording requires reconciliation (previously 3.2.7, latest briefing “3.7x”). No successor integration prerequisite for rc9.

## 13 December — parallel Legacy and laboratory work

[Custodian Remediation](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88): RC9 final remediation and release ownership restoration; lab investigates historical emergent domains, extraction intent, dependency and verification entanglement concurrently. Coordinate merge order; structural changes not allocated to RC9/RC10/4.0 yet. [Common Ground](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a) retains transferable findings. Navigator receives next-round evidence for independent Wayfinder updates.

## 13 December — revised parallel allocation

Legacy handles RC9 integrity and migration remediation. Custodian lab actively implements module disentanglement and verification cleanup, investigates migration/placement and records recommendations without competing fixes. Separate environments coordinate via issues/PRs and Captain relay; merge order coordinated, release allocation distinct from implementation authority. See Custodian Remediation and Common Ground for evidence and rulings.

## 13 December — ratified cross-domain direction

Captain ratifies ordinary unforced rejection (Option A #8177) with Events compatibility review and continuity protection. Legacy retains RC9 integrity, #8176 and migration; lab continues disentanglement/verification, receives #7155. #8166/#8167 intended RC9 after qualification. Navigator receives evidence and decisions for independent Wayfinder reconciliation. See Legacy and Common Ground for detailed findings; no release publication authorised. K5 handover received: abandoned parallel implementations largely disproved, useful modularisation survives, weak governance removal estimates withdrawn from decision weight. Distinguish domain legality, actor authorisation, event admissibility; selection vs authority, logical destination vs placement vs storage, utility vs distribution. Upgrade floor confirmed 3.2.7 in handover. Navigator commission prepares evidence-grounded current Wayfinder corrections, retaining negative findings and returning unresolved decisions to Captain; Open Book remains independent. Evening correction: #46 reports Option A alone insufficient; unforced stale rejection also bypasses fold continuity, Events lists four rejection edges vs Core three. Exact lifecycle semantics and exceptional continuity pending; Events integration deferred, draft and compatibility only. Second Watch transfers relinquished Legacy obligations to lab, two workers remain; no duplicated work. Captain priorities RC9 qualification, Core restoration, Charter progression; qualified PR readiness no longer needs individual permission, acceptance/merge/release authority unchanged. K5 integrity-scope recommendation pending ratification. See Wayfinder evening watch.

## 13 December — execution environment transition

Legacy cloud at reported 95% utilisation; controlled retirement initiated by Captain's direction. Existing workers finish or preserve and transfer; no new Legacy undertakings. Custodian laboratory is successor environment for remaining Legacy responsibilities, with handover and merge coordination. RC9 qualification and publication authority unchanged.

## 13 December — laboratory qualification checkpoint

Phase II D complete, evidence committed and posted to existing issues. Real 3.2.7 floor and two-hop verified; #8096 confirmed silent history loss; #8180/#8152/#8172 residual gaps to Legacy handover. A–C continue disentanglement/verification, #7155 allocated A/C, #8181 reviewed pending nits/CI; #8166/#8167 awaiting landing as reported. K4 aligned, no new dependency. Last Watch retirement not yet confirmed; successor laboratory takes remaining responsibilities through explicit handover.

## 13 December — Second Watch and revised priorities

Captain commissions progressive Legacy responsibility transfer to Custodian laboratory. Two Legacy workers remain (#8168/#8162); final handover pending. #8164 ready, new CI queued; #8183/#8187 draft continuation, #8180/#8171/#8172 residual obligations transfer. See [Operation Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88). Priorities RC9/Core cleanup and disentanglement/Charter progression; Events integration deferred unless material evidence changes ruling, Option A draft only. Standing readiness delegation across repositories after ordinary closeout and green CI, not merge/release authority. Architectural restoration reports #8181/#8189 reduced upward imports, #8182 shared status types, #8190 shared tier walk, #8194 honest ledgers, #8195 manifest removal authorised after review; no landing implied. Research evidence and limitations in [Emerging Patterns & Experiments](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a). K4 SISMAIL prepared for relay; Wayfinder remains Navigator's reconciliation responsibility. No release publication authorised.

Navigator update: Wayfinder #45/#46 landed in order, c915394 per Lander, corroborated by live GitHub merged listings; Clear Bearings delivered, candidate decisions remain open. Option A insufficient for stale reopening; #8164 describes existing CLI for_review rejection, relevant evidence but not intended legality. Events integration remains deferred. #8176/#8128 lab ownership now resolved per dispatcher; consequence-based integrity and duplicate protection preserving retries ratified, modest RC9 delay accepted for substantive quality. Open Book design package #762 directly retrieved; next joint design sequence agreed. No new cross-environment dependency.

Second Watch rulings ratified by Captain: quality over premature RC9 publication, modest delay accepted for bounded meaningful improvements. Integrity and mature restoration candidates proceed; #8128 lab ownership subject to confirmation. #8196/98 allocation pending summaries; Events integration remains deferred. No release freeze/tag/publication authorised. See Legacy and Common Ground for detailed decisions.

## Operation Pawl and Claw — commissioned 13 December 2026

Bounded Second Watch assessment of architectural and operational ratchets, allocated by dispatcher to existing Stream A after closeout. Core first, #8198 first candidate, relevant Open Packs and evidence-led other repositories. Seek actual benefits, obstruction, compensation, adjustment asymmetry and interaction evidence including counterexamples. Synthesis `custodian-lab/pawl-and-claw/synthesis.md`; no new registry/gate/audit, no RC9 prerequisite. See [Emerging Patterns & Experiments](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

Second Watch update: #8176/#8128 lab ownership confirmed by dispatcher; #8188 local fix under verification, #8128 green draft awaits reassembly. #8177 recorded, Events deferred. #8196/#8198 recommended RC9 additions subject to qualification; no shrink-only budget ratchet. See [Operation Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88). No freeze/tag/publication authorised.

## Current engineering disposition — 13 December 2026, evening

Last Watch concluded; Legacy laboratory retired. Second Watch consolidated dispatch delivered and incorporated without new sessions. #8164 landed dd47899d; #8170/8168 with Core lander, #8171/72 green queued, #8180 requires rebase and current-head real-install verification. #8051 allocation attempted but runner acceptance uncertain; #8184 preserved. See [Legacy / Custodian Remediation](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) for detailed status, open decisions and qualification.

Paw and Claw follow-up authorised and underway in Stream C: retire compensatory ceilings/ratios/executable burndowns, recognise public-interface verification, preserve compelling guarantees; #8198/8202 reworked, #8194 stands. No replacement bureaucracy. See [Common Ground](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

Drawbridge concluded; dispatch implements B, RC9 restoration without Charter service adoption, then consumable Charter release and authoritative consultation cutover retiring superseded reads. Distribution separate, Events independent. Status-to-Charter product decoupling assigned Stream C; Mission reader waits #8162/8188, ownership unresolved. See [Wayfinder](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468). No freeze/tag/publication. Last qualified f9389039 nightly #140, not current main. Repository status dispatcher-reported.

Captain explicitly ratifies Drawbridge disposition, 13 December 20:34 CET: conclude investigation, continue RC9 restoration and qualification without Charter service adoption as prerequisite; obtain a semi-stable release, progress Charter design in parallel, then coherent CLI integration and usable integrated product baseline, retire superseded mechanisms when responsibility actually transfers. Only afterwards explore direct Charter consumption versus mediated/coordinated arrangements; no comparative experiment, further research programme or packaging redesign prerequisite. Spec Kitty is principal aggregation/distribution product (convenient single installation); Core operational coordinator/tooling, Charter independently useful governance capability; distribution unity does not require interaction centralisation. Deployer retains deployment discretion, no mandatory Core mediation. Concrete implementation obstacles may warrant bounded inquiry. Events integration remains independent and deferred. Release qualification/publication authority unchanged; no freeze or tag authorised by this decision. Next joint discussion #762 D.1/P-1 Principle and Paradigm; independent identity and embedded expression coexist as candidate, not ratified representation.

## Current delivery summary — 14 December 2026

Second Watch restoration substantially landed; latest reported Core main 0fa2c449. Allowlist Policy 1.11.0 and size-ratchet retirement, status-to-Charter disentanglement, consolidation recovery/history protection and most upgrade work landed. #8183 and #8188 remain mandatory before RC9 candidate. Captain endorses ordinary integration of qualified discretionary contributions while mandatory work proceeds; eligibility is not a release prerequisite. No candidate/freeze/tag/publication yet. Dependabot removed from RC9 per dispatcher, full alert list still unverified. See [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) for detailed queue and decisions. Drawbridge B remains: Charter service adoption after RC9, Mission reader relocation deferred; generic access distinct from Mission semantics. [Common Ground](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a) records release-scope entanglement lesson. Earlier snapshots are historical.

## First Contact commissioned — 14 December

Architect ratified Wayfinder roadmap #50, Core #8039 and Charter #768. Supersedes earlier Drawbridge sequencing restriction on commissioning: Legacy release and successor integration independent; preparation may proceed now, authoritative transfer requires qualified reproducible baseline and consequential contract decisions. K5 operational realisation/qualification, K4 architecture/domain refinement, Captain ratification/publication. First Contact commission prepared for relay with custodian-handover-2026-12-14.md; dedicated runner authorised in proposed dispatch, allocation not confirmed. First increment authoritative offering reads via Core CLI, Charter #13/#73/#76; transfer callers and retire superseded mechanisms, no shadow/fallback. #452 later establishment. RC9 Captain requires #8239 and completion of triage review before final candidate; see Legacy for severity referrals. No publication or integration completion claimed.

## Current First Contact direction — 14 December

Runner active; original offering seam proved inadequate. Captain directs decisive replacement of legacy governance implementation: equivalent intellectual offerings, not identical structures/interfaces. Open Packs independently released/distributed; Core CLI neither ships nor resolves packs. Spec Kitty aggregator pulls remaining CLI, bundles released Charter service, spawns it and initiates registration from Open Packs release locations; Charter retrieves/stores locally and makes offerings available. Foundational pack only default; Core development registers internal, Python and other needed packs. See Wayfinder for A–F discussion and outstanding semantic questions. K5 recommends fresh establish/consult journey and separate successor branch; these are recommendations pending explicit ratification, not new release gates. Legacy main 55a30704 reported, four mandatory PRs #8251/#8246/#8249/#8252 remaining; no candidate. Parallel dispatch and K4 consultation prepared; no direct delivery claimed.

## Decision B — single evolving product line

Captain's explicit decision B (14 December): reject separate long-lived successor integration branch. Release RC9 and progress to a sufficiently stable release first; then explicitly decide whether to incorporate Charter service. If adopted, commit to the direction rather than maintain parallel long-lived branches. This supersedes K5's earlier branch recommendation and any implication that commissioning preparation constitutes adoption. K5 recommends continuing independently useful Charter/Open Packs improvements and bounded consumer experiments, not accumulating a parallel Core implementation; ordinary short-lived contribution branches remain distinct. No new Legacy release prerequisite or publication approval.
