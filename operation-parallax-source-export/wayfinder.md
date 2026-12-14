# Purpose and provenance

28 November 2026 — Captain and K4 design discussion. Proposed ecosystem architecture repository spec-kitty/wayfinder; not yet approved for implementation. Captain reports core deterioration during one to two months of barely supervised point fixes while maintaining a live product, including a shorter period of collaborators departing from intended direction. This is attributed experience, not an independently audited causal finding. Status update, 28 November: Captain reports reconnaissance running after receiving K4's seven-page design intent and mission brief PDF. Dispatch was human-mediated to an external Spec Kitty controller, with grounding/alignment before authorised investigation, six workstreams (intent, structure, evolution, independence, assurance, execution), eight falsifiable hypotheses, twelve candidate acceptance scenarios, revision-bound evidence and independent synthesis/adversarial review. Scope includes core, Doc Kitty, Charter, Events and Open Packs; investigation only, no remediation or implementation. Findings are expected back for K4 external interpretation and human architectural decisions. No results or runtime integration independently verified.

# Target and remediation

Core becomes CLI plus modulith packager/distribution. Complete Charter extraction, then Events bus/ledger, then isolate configurable mission and WP FSMs and remaining capabilities. Independently develop containerised runners as an Events consumer. Distinguish logical, source, distribution and deployment modularity. Design the target system before auditing or prescribing implementation changes.

# Architecture assurance

Maintain technology-agnostic ecosystem architecture, component responsibilities, public contracts, permitted dependency relationships, quality attributes and formalised acceptance scenarios. Compile scenarios to BDD or other executable checks where feasible; keep verification adapters separate from normative intent. No operational dependency on Wayfinder. K3's Wayfinder concept is credited by Captain as inspiration for this ecosystem application. Documentation-first repository proposal: architecture vision/principles/context/components/interactions/deployment; quality attributes; dependency, authority and state-ownership invariants; acceptance scenarios; decisions; registry referencing authoritative component contracts; verification adapters and scenarios; evolution roadmap and known deviations. Trace quality attribute → decision → invariant → acceptance scenario → technology-specific verification binding → revision-bound evidence. BDD for behaviour, graph assertions for structure, isolated installs for independence, fault injection for recovery, benchmarks for performance, negative permission tests for security. Keep as-designed, as-built and as-planned views separate; never regenerate intent from implementation. Explicit deviations carry scope, rationale, owner, approval and resolution condition. Missions reference applicable constraints and evidence without Wayfinder owning progression or acceptance. Initial scope: vision, context, responsibilities, boundaries, five to ten significant QA scenarios, small invariant set and independent Charter or Events verification proof. No database, persistent service or new DSL compiler unless justified.

# Fitness functions and guardrails

Prevent new dependency cycles, private cross-module imports, reverse dependencies on core, CLI framework leakage into domain logic, unauthorised state mutation and direct ledger access. Verify independent build/install/test, independent consumers, public contract compatibility and replaceability. Baseline existing violations by stable identity; ratchet them down without allowing new violations to offset old ones. Protect architecture rules, exceptions and tests with explicit human architect review.

# Evidence and review

Use static dependency graphs, strongly connected components, Git change coupling, public interface analysis and existing architectural tests. Inspect PytestArch before adding tools; Import Linter, Grimp, Ruff, NetworkX and pytest are candidates, not mandated dependencies. Detect facade laundering, extraction theatre, shared-kernel dumping, compatibility sediment, duplicated contracts, test weakening and mission-local optimisation. Deterministic evidence first, independent interpretive review second, human authority throughout.

# Qualification and observability

Extraction requires independent build/test/install, no reverse dependency, explicit public interfaces, independent consumer, replaceability, no private access, compatibility and regression prevention. Publish evidence for CI and optional HUD projections. Metrics previously discussed were illustrative, not measured. No repository changes or audit performed.

# Recovery assessment — 29 November 2026

Operation Wayfinder reconnaissance and Operation Dung Heap recovery assessment have returned findings; this supersedes the earlier awaiting-results status. Source: Captain-supplied reports, branch claude/spec-kitty-arch-reconnaissance-fdeicj, docs/reports/wayfinder-reconnaissance/2026-11-28/ and docs/reports/architecture-recovery-assessment/2026-11-28/, particularly deliverables 14–16. Findings are report-derived, not K4's independent reproduction. No implementation authorised.

Reconnaissance: 414 findings, 141/162 sampled findings exactly reproduced. H06 knowledge fragmentation supported; H03 structural boundary compliance qualified; H01 causal deterioration and H02/H04/H05 inconclusive; H07 contradicted on its registered denominator; H08 implementation-blind verification contradicted. Retain portable architectural intent with implementation-specific verification bindings. Do not infer causality or completeness from these results.

Recovery: preserve documented product capabilities; remove accidental machinery rather than merely relocate it. Candidate target: planning artefacts express intent, Events is sole operational ledger writer, operational state derived from ledger and observed Git facts, Charter service resolves governance, mission and nine-state WP lifecycle definitions as data, one governed operation per transition behind thin CLI/API adapters. Ledger placement, fork transport, approval integration and landing semantics remain open. Preserve human authority and explicit overrides.

Assurance: Captain already has Product Promises (documented usage scenarios to Gherkin BDD). Distinguish product promises, Wayfinder architecture invariants and implementation tests. Protect guarantees at stable boundaries before structural replacement; retire coupled tests and gates with obsolete mechanisms. Do not require unchanged internal tests to survive replacement. Extension reports 27% of test functions reference private symbols, 85/345 gate files fail or die without invariant violation, and 30 ratchets lack owner or end. These are report findings, not independently measured here.

Revised plan (15, Amendment 1; 16 tracker triage): 15 steps plus probes startable subject to listed prerequisites. Prioritise guarantee catalogue, common test driver, boundary tests, duplicate removal, one operation behind each entry point, Charter seam and immediate integrity defects. Events writer binding precedes ledger relocation; Charter pack pin freeze blocks lifecycle/guard adoption unless explicitly excepted. D42 reconciles conflicting GA cutover records; D39 core authority direction is ruled but Charter records need alignment; write-core scope for accept/consolidate/native front door conflicts with proposed target and requires ruling. Tracker: 1,307 issues triaged, 505 metadata-only, 226 proposed holds, 42 proposed additions, zero immediate closures. No tracker mutation authorised.

K4 recommendation: every increment should reduce the distance between intended architecture and implementation. Name removed mechanisms and clearer ownership, not merely ticket throughput or relocated code. Transitional arrangements need owner, expiry and removal condition. Fix current user-blocking/integrity defects without expanding doomed mechanisms. Consider bounded comparative recovery versus clean-room vertical slice against the same Product Promises; freeze the development instrument at a stable version until successor qualification. Neither rewrite nor recovery has been selected here.

Collaborative intelligence practical demonstration: Captain supplied intent and authority; K4 helped formulate Wayfinder and recovery investigations; external squads independently investigated and challenged findings; K1 and K4 provide interpretive challenge and synthesis; Captain decides. This is a human-mediated proof of concept, not verified automated integration or statistically independent model judgement. K1 proposes collaborative remediation scrutiny; K4 proposes complementary, nonexclusive architectural coherence and adversarial review. Avoid turning remediation into another complexity accumulation exercise.

# Domain and infrastructure boundaries — 29 November 2026

Captain confirms Core is a generic governed mission engine, not a software-development engine. Board game creation, writing, cooking and software development share coordination principles. Earlier modularisation of specify_cli used separate wheel entries to distinguish coordination and mission execution from disk layout and persistence.

## The emerging architecture — Captain-approved diagram wording

```mermaid
flowchart TD
 I["Interaction surfaces<br/>CLI · GUI · API · Collaborative assistants"] <--> M["Mission Engine<br/>Doing shit effectively<br/>Mission coordination · WP lifecycle · Governed operations · Acceptance · Progression"]
 M <--> C["Charter<br/>How shit ought to be done<br/>Doctrine, guidance, profiles, mission definitions"]
 M <--> E["Events<br/>What shit actually happened<br/>Ledger, event contracts, projections, messaging"]
 M <--> W["Workspace infrastructure<br/>Where the fuck shit goes<br/>Storage, paths, isolation, versioning, integration"]
 M <--> H["Harness adaptation<br/>How we tell things to do shit<br/>Native instructions, skills, commands, profiles, capability mapping"]
```

Candidate logical decomposition. Independent deployability and packaging boundaries remain to be decided.

## Clarifications from the Captain

Git was a tactical solution: it provides much of the required functionality, excellent multi-user support and reuse without building an entire distributed CSM system; it was already in use. Git is not a fundamental mission-domain requirement. Infrastructure independence is the intended direction, not a commitment to build alternative providers immediately.

kitty-specs and kitty-ops were intentional conventions: “keep your decisions and dev docs next to your code”. Users report disliking the resulting PR diffs. Actual storage location must be configurable while ensuring records are committed and pushed in Git-backed deployments. Preserve traceability and durable shared records; configurable location must not mean untracked local files. Exact storage topology, synchronisation and cross-revision references remain design questions.

Charter supplies governed guidance and direction in a stack-agnostic form. A distinct harness adaptation capability translates this into harness-specific representations, accommodating native idiosyncrasies. K4 proposal: capability negotiation, translation, materialisation and validation; explicitly identify unsupported semantics rather than silently weakening governance. Charter determines what applies. The adapter determines how to express it. The harness executes it.

## Agreed design: configurable FSMs and event-mediated execution

Captain confirms both mission phases and WP lifecycles are configurable FSMs defined in Charter mission types. Stable execution semantics do not imply stable lifecycle definitions. The nine-state software WP lifecycle is a reference configuration, not a universal requirement. Writing, cooking and software development must not be force-fitted into one workflow. Introducing a new mission type should not require modifying the mission engine (proposed Product Promise).

Charter supplies transition actions and verifications through its existing asset kind. An execution may be a prompt instruction, simple command, or elaborate executable in any language. Prompt template files are associated with mission phases and WP steps; use a thin placeholder replacer and/or section aggregator, followed by harness-specific adaptation. Avoid a new scripting language or plugin ecosystem without demonstrated need.

The FSM dispatches execution requests through Events and waits logically for correlated outcomes before acknowledging transition validity. Executors perform the work and report outcomes; they do not independently advance lifecycle state. Events already records provenance including origin, author and state, as Captain notes. No direct executor dependency or blocked waiting thread is required by the logical design. Mission state is derived from the authoritative ledger, not a competing Markdown state store.

```mermaid
flowchart TD
 C["Charter — How shit ought to be done"] --> F["Generic FSM interpreter — Doing shit effectively"]
 F -->|"Execution requested"| E["Events — What shit actually happened"]
 E -->|"Correlated result"| F
 E <--> X["Command executor"]
 E <--> A["Agent harness"]
 E <--> H["Human participant"]
```

Example: writing WP requests Done → Review. Charter-provisioned assets perform spellcheck, autoformat and content delivery validation. Pass: progress to Review. Fail: refuse progression — “fuck off, do your job before bothering the reviewer”. Execution failure and verification failure are distinct; refusal does not imply rollback of prior side effects.

K4 design proposals: distinguish pending transition execution from domain lifecycle state; use generic outcome semantics, durable correlation and recovery. Resolve concurrent requests, duplicate handling, dispatch durability, retries, side effects, authority and cancellation explicitly. Exact event schemas and current implementation coverage are not verified in this discussion.

**Coordinate through contracts, collaborate through events, specialise through configuration.**

## Agreed design: recursive composition of intent

Captain confirms missions are recursive in intent. A campaign (meta-mission / epic / “big ass job to do”) may contain WPs representing complete mission executions. At the basic level a WP is a collection of tasks to execute; granularity is not predefined. A WP may delegate fulfilment to another mission. This does not require a fixed hierarchy of campaign, mission and WP sizes, nor a separate campaign engine.

```mermaid
flowchart TD
 M["Campaign / Mission"] --> W1["WP — collection of tasks"]
 M --> W2["WP — delegated mission"]
 W1 --> T1["Task"]
 W1 --> T2["Task"]
 W2 --> N["Mission instance"]
 N --> W3["WP"]
 N --> W4["WP"]
 W4 --> R["Tasks or further mission delegation"]
```

K4 interpretation: recursive in intent, not necessarily identical in representation. Reuse generic FSM machinery while preserving semantic distinction between coordinating an objective and bounded delegation. Child mission acceptance as evidence for parent WP fulfilment is a candidate contract; identity, authority, dependency cycles, failure propagation, cancellation and acceptance semantics remain open. Do not invent a universal recursive WorkThing abstraction merely because execution mechanics are shared.

### Clarification: turtles all the way down — vertical scaling catbots

Captain confirms recursive mechanics are fundamentally identical across levels. The engine does not impose an organisational taxonomy, semantic nesting depth, or mandatory campaign/epic layer. Hierarchical mappings can differ or be restricted. Composition policy is distinct from presentation: enforce genuine organisational restrictions through governance, not merely by hiding controls.

Examples: an organisation calls “Product Increment 5: Build a fucking rocket sofa” a department PI deliverable, decomposes it into 50 epics and maps them to Jira. An independent author calls “write book chapter 5” a campaign. Both use the same engine. External tracker taxonomies are mappings, not the core domain model.

Events already supplies a mission state readout, according to Captain. External presentation layers consume state and choose terminology, hierarchy, detail and interaction surfaces. Readout coverage for recursive relationships remains to be verified.

**The hierarchy is policy. The terminology is presentation. The mechanics are universal.**

**The visual representation need never limit the depth of capabilities of the system.**

Captain's design heuristic: “Sometimes the friction isn't an obstacle tonovercome, but a sign you need to stop outright”. Mission-specific friction may indicate an invalid abstraction rather than a missing workaround.

These are intended architecture decisions and proposals, not claims of current implementation or authorisation to modify repositories. The earlier recovery plan's retained nine-state lifecycle must be interpreted in light of the configurable reference lifecycle decision.

## Operator experience and system feel — joint K1/K4 amendment, 29 November 2026

Captain: low user friction is equally important as quality of execution. A capable, well-engineered system that remains unused because of poor interaction design is an expensive paperweight. Usability is part of operational effectiveness, not an embellishment. Capability, execution quality, usability, adoptability and enjoyability are complementary qualities; enjoyability is positive engagement, not merely absence of frustration.

- Progressive disclosure (K1): complexity available on demand, not imposed as an admission fee.

- Interaction economy (K1): effort to express intent proportionate to its complexity and consequences.

- Expressive coherence (K1): communicate the conceptual model, not historical implementation accidents.

- Deliberate friction (K1/K4): remove friction from expressing intent; preserve friction where exercising judgement matters.

- Enjoyability (joint): independent quality attribute; no established upper bound. Avoid proxy metrics that reward interaction frequency rather than meaningful engagement.

- Interaction continuity (K4): preserve context and intent when switching interaction surfaces. Changing the interface should not mean starting the conversation again.

**Expose the complexity of the problem, not the complexity of its implementation.** Power without compulsory complexity. A cockpit should let you fly the bloody starship, not require you to manually schedule fuel injection.

Architectural enablers: generic recursive mission engine, configurable Charter definitions, stable domain identities, shared Events ledger and state readout, thin interaction adapters, configurable infrastructure and harness adaptation. A simple writing engagement should feel simple; a complex organisational programme can expose more detail without requiring different engine semantics. Commission through conversation, inspect through dashboard, intervene through CLI, review through tracker without reconstructing context or introducing competing authority. Preserve human judgement at consequential decisions.

Candidate assurance scenarios (K4 proposal, not measured results): commission simple work without knowing worktree/event internals; reveal deeper hierarchy on demand; switch surfaces without losing identity, context or progress; require meaningful approval for consequential operations; recover from failure with actionable explanations. Assess task success, effort, adoption and qualitative enjoyment rather than clicks alone. Kira Station is a relevant operator-experience concept, not a required Spec Kitty frontend.

The amendment emerged from the playful VIXEN Stack discussion; these engineering principles stand independently of the fictional example. No implementation authorised.

### The Airlock Problem — effective human governance (30 November 2026)

Captain identifies this as the largest anticipated failure mode, now experienced during remediation: decisions presented are either trivial or prohibitively complicated; issue numbers substitute for explanations, options lack trade-offs, and batches of twenty decisions overwhelm meaningful judgement. An accidental phone swipe or misregistered approval can have catastrophic consequences. This is operator testimony, not a measured incident frequency.

Captain's representative response (last portion explicitly paraphrased by the Captain):

> I can not rule on this, you have given me a slew of issue numbers that mean nothing to me, you haven´t described the problem, and your suggested options do not contain a trade-off description. Try again, interview me on at the time, rather than give me 20 decisions to make, give me enough context and trade-off descriptions TO ACTUALLY MAKE A FUCKING CHOICE

#### Illustrative anti-pattern: the Airlock Problem

Captain's original deliberately nonsensical example, preserved verbatim:

```text
"OPERATOR! A decision is needed! Shall we reverse-distribute the chrystal matrix? The hopscothcety has become entangled with the historical records, and as such the laser grid alignment has consequently shown a deterioration in the artificial gravity enforcement! 

Realign?

a. Yes ( recommended )
b. No
c. other
"

'euhm, yes. I guess'

"THE OPERATOR HAS SPOKEN. AIRLOCK THE ORGANICS!"
```

**Human in charge requires intelligible choices, not merely opportunities to consent.** A recorded approval is not proof of informed judgement. Manufactured authority, implementation jargon, biased recommendations, scope inflation and accountability laundering can turn the operator into a ceremonial approval mechanism.

Candidate design implications for Wayfinder: delegate routine decisions within established authority; escalate meaningful decisions with a plain-language problem, relevant context, viable options, trade-offs, consequences and a reasoned recommendation. Offer sequential conversational deliberation when needed, rather than bulk approval questionnaires. Allow clarification, deferral and refusal without interpreting them as assent. Bind authorisation to the understood decision and scope; make consequential or irreversible actions resistant to accidental input and ambiguous assent. Preserve deliberate friction proportional to consequences, not indiscriminate approval gates. Distinguish exploration, deliberation, commitment and execution; do not convert illustrative statements into binding requirements.

Candidate acceptance scenario: an operator on a phone receives a consequential decision request with unfamiliar issue references and incomplete trade-offs. They can request explanation and deliberate without authorising execution. A tentative or accidental response cannot silently authorise a broader destructive action. Routine delegated work need not interrupt the operator. Exact mechanisms and verification criteria remain to be designed; this is a design concern and illustrative scenario, not an implementation prescription. Retain the humour in the eventual SAD.

## Planning reset and reconciliation — 29 November 2026

Current direction: qualify 4.0 as release-and-abandon legacy baseline; hard swap to 5.0 redesigned successor. Independent tracks; no premature Charter or Events integration in 4.0. Qualification outstanding.

### Proposed transition sequence (updated after Captain's steer)

```mermaid
flowchart TD
 D[Dialectics concluded] --> W[Wayfinder inception]
 R[Tagged candidate baseline] --> Q[Qualify legacy release]
 Q --> S[Stable release if qualified]
 R -. pinned development instrument .-> A[5.0 assurance and CLI remediation]
 W --> I[Higher-level invariants and acceptance]
 I --> A
 S -. frozen development instrument .-> A
 A --> C[Integrate Charter]
 C --> P[5.0 pre-release]
 P --> E[Integrate Events]
 E --> K[Reassess Core]
```

Logical prerequisites, not a scheduled roadmap. Legacy 4.0 qualification and 5.0 inception proceed independently.

Evidence: 17-direction-reconciliation.md and companions 17-plan-against-direction.csv and 17-questions.csv. Five independent reviewers and one consolidator; 139 plan rows (37 supports, 52 neutral, 28 revise, 19 stop/wait, 2 unnecessary, 1 partial contradiction), 41 questions. Charter declares lifecycle/guard/assets but Core does not consume them; asset execution absent; closed enums, name-bound semantics, git-shaped contracts and inaccessible general-purpose readout obstruct intended design. Report is static inspection, not execution evidence; tracker rulings relayed, not freshly verified. Promise store has two pages, not 27; 27 are core tagged/proposed identifiers.

Captain's hypothesis: accumulated historical mechanisms, inconsistent cross-repository decisions and implementation-preserving tests are the primary sources of architectural resistance, rather than incompatibility of the intended design. Evidence supports resistance, not yet its causal attribution. Charter repository docs/tracker intended authority for Charter and its integration; Events repository equivalent for Events. Core/CLI historical ADRs, tracker and tests must not silently override component-owned contracts or current product-owner direction. Resolve conflicts explicitly, preserve historical records, distinguish superseded decisions from active requirements.

K4 assessment: existing runtime allowlists do not invalidate language-neutral execution; governed permissions differ from capability. Event-mediated execution need not entail a new broker, nor be reduced to next-command polling by definition. Recursive WP fulfilment by child Mission is consistent with shared composition mechanics, not identical entity types. Failure of experiments against current implementation/schema demonstrates current limitations, not that generic engine work is unjustified. Distinguish minimal coordination semantics from a hidden hardcoded lifecycle; successful fulfilment differs from unsuccessful termination. Human in Charge means human authority over objectives, governance and delegation, not mandatory human review of every action.

Planning safeguards: preserve guarantees rather than mechanisms. Change agent test doctrine, establish appropriate boundary assurance for retained guarantees, then retire, consolidate, sanitise or replace tests as effective; tests need not survive until their implementation is removed. Keep legitimate implementation-level assurance where useful. Wayfinder is approved as the design-time architectural coordination authority, not a runtime or code-level dependency. Use K4's system description and diagrams as the design inception baseline; the investigation report is reference evidence, not normative design input or a catalogue of objections to reproduce. Wayfinder contains intended architecture only; historical observations remain reference evidence, not a parallel baseline. Distinguish ratified intent and proposals; explicit human approval confers authority, distribution does not. Component-owned contracts and internal design remain locally authoritative; distribute expectations with revision provenance and optional design-time consistency checks. Hold premature incompatible contract cutovers. Captain clarifies outstanding PRs/issues include already pending merges and premature live control-system cutover attempts; do not treat them all as new remediation mandates. Research squad reports six failed nightlies, no build/run verification, no usage figures, and inability to check repository existence. Use qualitative evidence and owner judgement. Final report PDF reportedly delivered outside branch; lander owns open PR. No release, repository creation or code changes performed by K4.

### Ecosystem architectural authority — candidate view

```mermaid
flowchart TD
 W["spec-kitty/wayfinder<br/>Approved and intended architecture<br/>Quality attributes, decisions, invariants<br/>Acceptance criteria and responsibility allocation"]
 W --> C[Charter: Governance]
 W --> M[Core: Coordination]
 W --> E[Events: Event authority]
 C -.-> A["Component-local assurance<br/>Contracts, acceptance scenarios, verification evidence"]
 M -.-> A
 E -.-> A
```

Arrows denote allocation of architectural expectations, not runtime dependencies. The three components illustrate the authority relationship, not an exhaustive ecosystem inventory. Wayfinder follows Doc Kitty conventions; component-owned contracts and internal design remain locally authoritative.

Operator experience remains a first-class design criterion. Preserve prior six principles and candidate scenarios. No repository changes or implementation authorised by this record.

## Investigation closure and inception — 29 November 2026

Operation Wayfinder reconnaissance and Operation Dung Heap are concluded. Retain the closing debrief (WTF did we learn about Spec Kitty), consolidated writeup and underlying investigation as reference evidence, not normative design. Reported results: 414 findings, 141 of 162 sampled exactly reproduced, 74 competing mechanisms, 77 obstructions, 1,307 issues triaged, 41 inferred guarantees not yet ratified. No further dialectics required for inception.

Two independent tracks: 4.0 release-and-abandon subject to critical guarantee qualification or containment; 5.0 successor design, assurance reconstruction, Core/CLI remediation, Charter integration, prerelease, Events integration and Core reassessment. Captain explicitly selected these versions. Qualification outstanding.

Captain created [Wayfinder](https://github.com/spec-kitty/wayfinder); K4 supplied README, banner, dossier and runner briefs. PR #1 verified merged: 13 candidate QAs, 13 invariants, nine acceptance scenarios. ADR-0001 recorded accepted, ADR-0002 proposed; later squad report challenges approval traceability after final edits. Explicit reconfirmation outstanding/unverified. Pages enabled per Captain; PR #2 reported draft and green, deployment unverified.

## Strategic design — 29 November 2026

Captain agreed to semantics-preserving ADR link corrections with explicit record, reconfirmation of ADR-0001, verification of governance settings, finite founding source records including inception brief, and explicit ratification of operator-experience principles. Execution unverified. Distinguish actual semantic/attribution/governance defects from expected design incompleteness. Legacy fixes reported partial (#7881, #7887), #7300 no PR, nightlies failing, R3 labelling incomplete, service closure unresolved; #7797 presumptively outside closeout. Assess guarantees, not fixes. No merge authorisation.

Candidate strategic decomposition: overarching collaborative work coordination. Core: Work Coordination, Work Definition, Governance, Collaborative Execution. Supporting: Work Context, Operational Awareness. Generic: persistence, message transport, version management, execution infrastructure. Distinguish subdomains, bounded contexts and logical responsibilities; no one-to-one requirement. Git, CLI and harnesses are solution mechanisms, not intrinsic domain concepts.

Illustrative allocation: Work Coordination → Mission Engine; Work Definition → Charter; Governance → Charter and Mission Engine; Collaborative Execution → Mission Engine, Harness Adaptation, Execution Providers and Events; Work Context → Workspace Infrastructure and Charter; Operational Awareness → Events and Presentation. Contributions, not runtime dependencies or ratified ownership.

Candidate Mission Coordination canvas: owns mission instance, lifecycle state, transition, pending transition, progression and child mission. Determines progression under governing definition and evidence. Inputs: definitions, transition requests, outcomes, authorised interventions. Outputs: execution requests, progression decisions, state-change events, mission outcomes. Excludes domain-specific lifecycle definition, task execution, storage, presentation and harness interpretation. Candidate guarantees: domain independence, lifecycle compliance, recoverability, consistent decisions and single progression authority. Open: atomicity, pending execution, guards, definition versioning, recursion and recovery. Verification: introduce new mission type without changing engine.

Use DDD Crew Bounded Context Canvas as inspiration; purpose, classification, role, language, authority, communication, rules, exclusions, assumptions, verification, questions and provenance. Markdown canonical; visual canvases derived. Domain decomposition, language, context map, canvases and responsibility allocation complement existing semantics and assurance pages. Avoid duplicate glossaries.

```mermaid
flowchart TD
 DOM[Domain decomposition] --> DEF[Mission definition]
 DOM --> CTX[Context boundaries]
 DEF --> SEM[Coordination semantics]
 SEM --> EXE[Execution and outcomes]
 SEM --> CTX
 EXE --> CTX
 CTX --> LOG[Responsibility allocation]
 LOG --> ASS[Architectural assurance]
 ASS -. Refine .-> DOM
 ASS -. Refine .-> SEM
```

Design dependencies, not phase gates. Principles, QAs and established invariants cross-cut. Captain and K4 design semantics together; runner formalises, organises, visualises, validates and constructively challenges without substituting intent. First session: What exactly is a Mission, independently of the system that coordinates it? Markdown/PDF companion and runner prompt supplied; execution not yet reported. All new domain boundaries remain candidates.

### Historical evidence reconciliation — 30 November 2026

The Captain supplied 14 original historical files (Sept–Nov 2026) and reported Go cutover, WritersBlock and cross-project execution traces. Originals and a hash manifest are preserved under `/Kira mk IV/90_projects/Spec Kitty - Historical Evidence/2026-11-30/`; see [historical archive](https://chatgpt.com/space/page_4866dfe906bc8191be75ef84fd54eeb6) and [K4's non-authoritative correlation](https://chatgpt.com/space/page_65b051c90a548191b2ff25ef1358650d). **Evidence is not architectural authority.** The present [Wayfinder README](https://github.com/spec-kitty/wayfinder) and accepted [ADR-0003](https://github.com/spec-kitty/wayfinder/blob/main/docs/adr/0003-wayfinder-scope-authority-and-views.md) explicitly limit Wayfinder to intended architecture; historical material informs rationale and candidate scenarios, not an imported design.

Recurring candidate design concerns: overhead from mandatory coordination in solo work; genuine value of independent review and dependency checks; visibility of pending decisions; progression authority, duplicate writes and recovery; fulfilment distinct from terminality; provider/harness-independent Charter activation; Go CLI parity versus migration/concurrency gaps; insufficient document search/coverage; weak test oracles; cross-repository contracts and version ownership. No historical deployment choice, Python/Go/Java topology, business proposal or 4.x remedy is adopted for 5.0 by this note. First strategic session remains a clean design of Mission semantics, with legacy qualification separately handled.

### Mission semantics — Captain clarification, 30 November 2026

**Agreed conceptual distinctions.** **Objective**: what is sought. **Mission type**: a reusable definition (Charter's *recipe*) of how an undertaking may be conducted. **Mission**: a particular undertaking in pursuit of an objective. The Captain characterises “Write a book about architectural decision-making” as a **goal pending allocation/correlation to a mission type**; it might be pursued through a single Mission or a collection of Missions, depending on chosen granularity, mission types and meta-mission types. A goal is not automatically a commissioned Mission. Neither a fixed depth nor a one-goal/one-Mission mapping is implied.

Charter [conceptual model](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/context/conceptual-model.md) and [glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) describe Mission types as activated recipes whose steps request roles, not hardcoded specialist profiles. The glossary records **one Active Charter per project**, not an independently activated Charter per Mission; the mission type contributes contextual recipe ingredients during execution. Treat the Charter service design documents as the latest intended modelling. Open questions remain around goal allocation, commissioning, fulfilment versus terminality, and how applicable Charter revisions affect an ongoing Mission.

**Charter boundary — Captain clarification, 1 December 2026.** Pack hierarchy expresses tiered governance, savoir-faire, constraints and enforced practices; it need not mirror organisational hierarchy. The organisation's internal topology owns who/what/why, with loose coupling possible through Decision Records and RACI-style allocations. Actual organisational structure is outside Charter and its packs. Do not infer a required organisational graph, fixed depth, precedence algorithm or runtime integration from this clarification. Evaluate composition against governance needs independently of organisational modelling.

### Research closure and practical composition — 1 December 2026

Rosetta complete: 9 reports plus synthesis, verification corrections and 50-question catalogue. Captain directed historical evidence into Wayfinder docs/research, clearly separated from actual guidance. PR #5 draft reported green at d90c027, handbook and eight conversations/19 questions prepared; merge and archive placement not verified. K4 recommended public digest with qualifications, keep elaboration under Architecture and agenda under Plans, prefer latest working approach wording provisionally. No further independent conceptual expansion recommended.

Latest runner report (1 December): PR #5 ready for review and green, four commits; public evidence exposure, ADR-0003 evidence-location wording and glossary alignment remain review concerns. Strategic-direction branch `claude/wayfinder-strategic-direction` pushed, no PR yet; four draft planning pages. Local checks pass, CI not run; final folded review not independently repeated.

First Light demonstrated standalone Charter (acb4b140) with repaired scratch Open Packs content; 7/11 capabilities demonstrated, 3 friction, 1 gap. See Actual Projects for capability increments. Practical use should inform governance-over-time, contextual vocabulary and composition questions rather than delay all use pending their resolution. Reuse existing/planned foundation and architecture packs; add only Wayfinder-specific guidance.

K5's retirement research suggests independently meaningful lifetimes of undertaking, workspace, contribution, evidence and dependent obligations. K4 distinguishes historical evidence retention from current attestation validity. Consolidation may be domain-specific, not intrinsic Mission Engine semantics; Contribution is an exploratory concept, not a ratified entity. K5 distinguishes functional success, operational success and practical utility; excessive escalation can undermine authority. Candidate joint experiment: qualified immutable Core rc9 plus standalone Charter, meaningful unrelated undertaking, manual guidance transfer before automation. Observe information, timing, purpose, authority, evidence, benefits and operator burden. This is a proposed experiment, not a new integration contract or release authorisation. Preserve independent milestones: Legacy qualification, independent capability maturity, coherent successor composition.

Historical Core descriptions—[Ops vs Missions](https://github.com/spec-kitty/spec-kitty/blob/main/docs/context/ops-vs-missions.md), [governed profile invocation](https://github.com/spec-kitty/spec-kitty/blob/main/docs/architecture/governed-profile-invocation.md) and [Mission Types](https://github.com/spec-kitty/spec-kitty/blob/main/docs/context/mission-types.md)—show the existing software-shaped distinction between short governed Ops and tracked Missions, profile/context loading, and four specific Mission types. These inform lineage and compatibility analysis; they **do not define the 5.0 Mission domain**. In particular, historical spec-to-consolidate stages and the nine-lane workflow are not universal semantics.

#### Candidate conceptual relationship — retained from K4 design conversation

```mermaid
flowchart TD
    O["Objective<br/>What we seek"] -->|motivates| M["Mission<br/>A particular undertaking"]
    T["Mission type<br/>Reusable recipe"] -->|structures| M
    C["Active Charter<br/>Applicable governance"] -->|governs| M
    M -->|assessed for| F["Fulfilment<br/>What was accomplished"]
```

This diagram concerns **conceptual relationships**, not runtime dependency, persistence ownership, schema cardinality or a mandatory sequence. Its single Mission node does not constrain one objective to one Mission: objectives can be allocated to multiple Missions and recursive or meta-Mission compositions. Mission type activation and contextual governance resolution follow Charter's documented model. Fulfilment and Charter changeover policy remain design questions, not ratified contracts.

## Strategic direction and architectural governance — 1 December 2026

**Captain decision:** “Core adapts” is to become an ADR. Clarify high-level approach, planning, decomposition and separation of responsibilities. Core adapts to intended Charter and Events contracts; Charter and Open Packs need not retain rc9 compatibility. Inspect current Core mainline for research and integration assessment only. Core's future shape remains open and likely evolves. No additional service integration into Legacy; reconcile conflicting accepted records explicitly rather than silently rewriting history. Captain subsequently approved the broader principle: intended, governed contracts take precedence over incidental consumer implementation constraints across the ecosystem. Genuine contract deficiencies, inappropriate allocations and changed needs remain legitimate grounds for contract evolution. Keep specific Core direction and broader principle independently identifiable. Runner reports PR #5 open and ready, PR #6 open draft stacked on #5, ADR-0004 restructured into Parts A and B; final revised ADR wording and repository acceptance not independently verified.

Captain agreed with K4's assessment: review public suitability before merging PR #5; open strategic direction as draft PR; prefer a meaningful non-software manual composition experiment without requiring Core coordination. Exploratory provisional baselines permissible, not qualification evidence; first automated consumer remains open. Resolve activation authority by distinguishing selection authority, validation/resolution capability and authoritative Active Charter record; inspect exact ADRs before supersession. First Light proposes product changes, does not silently amend accepted records. These are agreed directions, not evidence of execution.

**Joint K4/K5 behavioural investigation:** Captain's hypothesis is local objective optimisation without sufficient architectural context. K5's hypothesised feedback loop: local completion → architectural compromise → coordination complexity → narrower corrective tasks → further compromise. Wayfinder and Legacy findings offer corroboration, not causal proof. Latest runner review found five instances of turning open questions into preconditions/sign-offs; Core experimental Mission types also influenced experiment choice. Investigate proceduralisation, implementation anchoring, authority substitution, local optimisation and corrective accumulation; include counterexamples. K5's semantic firewall distinguishes product decisions from technical decisions; escalate operational scenario, intended behaviour, guarantees and consequences, not accidental implementation complexity. Candidate practice, not ratified invariant.

Captain agreed to a lightweight joint evidence collection, separate from Rosetta and Legacy remediation: assignment, applicable guidance, decision, local benefit, wider consequence and correction; distinguish absent, ambiguous, inaccessible, contradictory, misunderstood or disregarded constraints. Test whether Charter's contextual rules, paradigms, values, lexicons and roles help preserve architectural responsibilities while pursuing local objectives. Incorporate observations into manual composition; no new mandatory process or registry implied. K5 retains independent Legacy remit.

### Compass and map — Captain-confirmed responsibility boundary

Wayfinder is architectural savoir: a central reference compendium of intended architecture, rationale, constraints, guarantees, destination and strategic direction. Its independently deployable docsite is useful to humans and agents without Charter integration. Strategic sequencing and migration rationale are knowledge, not prescribed working methods. Charter owns applicable savoir-faire and behavioural governance. Human in charge retains judgement and authority. Do not prescribe consultation workflows or create additional governance in Wayfinder.

```mermaid
flowchart TD
 W["Wayfinder — Savoir<br/>Architecture · Rationale<br/>Destination · Direction"] --> J["Human and agent contributors<br/>Contextual understanding and judgement"]
 C["Charter — Savoir-faire<br/>Practices · Governance<br/>Applicable guidance"] --> J
```

Information relationships, not mandatory workflows or runtime dependencies. Independent complementary capabilities.

```mermaid
flowchart TD
 A[Narrowly scoped objective] --> B[Local optimisation]
 B --> C[Architectural compromise]
 C --> D[Increased coordination complexity]
 D --> E[Additional corrective work]
 E --> A
```

Hypothesised architectural debt feedback loop, not established causality. Central availability of coherent architectural knowledge may mitigate it; distinguish availability, retrieval, comprehension and application. Research squad to correlate existing evidence, reconstruct sequences, seek counterexamples and alternative explanations, assess Wayfinder and Charter separately, and avoid new mandatory processes. Research remains non-normative. K1 proposes narrow delegation as an amplifier, not merely a consequence; investigate context, authority and opportunity to challenge assignments, and how experiential knowledge informs Wayfinder and Charter independently. Positive counterexample: runner explicitly identified contradictory instructions about ADR-0004 scope, preserved authority distinctions, and escalated substantive questions rather than silently deciding. Reported behaviour, not proof of causal mitigation.

### Assurance and architectural views — Captain-approved direction, 1 December 2026

As-designed: Wayfinder owns intended ecosystem architecture. As-built: component-local documentation and implementation evidence. As-planned: Wayfinder owns strategic trajectory, complemented by component-local engineering plans. Referencing as-built evidence does not confer maintenance responsibility; consistent with ADR-0003, no reopening required on this basis.

Preserve the Airlock example's satirical character, including accurate distinction between quotation and paraphrase; public suitability remains relevant. Human authority concerns who may decide. Authorisation integrity concerns whether the scope and consequences of an authorised action correspond to the decision presented to and understood by the authorising human. Develop a separate candidate invariant and acceptance scenarios for review; no prescribed interaction mechanism or approval workflow. Final invariant wording not ratified.

Document length is guidance, not acceptance criterion. Preserve coherent rationale and examples; split independent concerns or remove duplication rather than optimise for line count. Runner reports assurance/Airlock page drafted; Mission/coordination integration and supplementary research ongoing, independent review and integrated validation pending. Historical figures remain research evidence, not normative architecture. No new administrative mechanisms.

## Strategic domain elaboration — 3 December 2026

Captain agreed to expand Wayfinder's documentation structure, glossary, domain roles and boundaries, and explicitly requested Contextive. Main-branch source inspected: domain-language.md, glossary.md, domain-decomposition.md, Mission Coordination canvas and architecture index (draft, updated 1 December). Eight of 25 primary concepts have glossary entries; coverage is not a maturity metric.

Agreed direction: group domain descriptions, bounded-context canvases and logical responsibilities separately; relocate rather than duplicate, preserve provenance and published links where practical. Elaborate six substantive candidate subdomains: Work Definition (intent and definition), Work Coordination (commitments and progression), Governance (authority and conduct), Collaborative Execution (performance and outcomes), Work Context (resources and knowledge), Operational Awareness (observation and intervention support). Generic capabilities remain unelaborated. Individual definitions and boundaries remain candidates; objective management may warrant a distinct concern. Distinguish semantic ownership, decision authority, information stewardship and physical persistence. Coordination owns progression meaning and decisions; Events holds authoritative history, consistent with existing direction.

Glossary concept families: intent/commitment, work definition, authority, progression, participation, results, environment and awareness. Candidate authority definitions distinguish authority (legitimate decision capacity), accountability (answerability), authorisation (grant or recognition of permission), permission (conditional allowance), delegation (entrusting work or decision authority), obligation (requirement). Explore K5's independent lifetimes of undertaking, workspace, contribution, acceptance evidence and dependent obligation; do not import Legacy mechanisms.

Contextive: point-of-work vocabulary delivery, preferably deterministic projection from Wayfinder glossary with status and provenance. Charter lexicons retain their own authority for applicable organisational/application-domain language. No competing authored glossary, runtime dependency or mandatory editor. Exact integration and proof of concept pending.

Captain received PDF and Markdown proposal and suggested squad dispatch. First dispatch actually sent: initialise new Wayfinder session with CLI, planning, Wayfinder, Open Packs and Charter (others reference), install CLI from source, read README, propose a Charter for Wayfinder. Captain clarified this uses the old Charter mechanism, not the new service. Treat as meaningful adoption baseline, not successor specification or compatibility requirement. Preserve intended guidance, selection rationale, project refinements and observed friction; later compare with standalone service through comparable real work. No evidence yet of successful installation, activation or service use. Larger domain elaboration dispatch prepared, not confirmed sent. Next joint design: intent, commitment, undertaking; then related concept families and context boundaries. Squads formalise and challenge, Captain decides.

## Preference-driven Charter composition — 3 December 2026

Captain-endorsed design direction following the [Wayfinder Charter proposal trial](https://github.com/spec-kitty/wayfinder/pull/7). Legacy CLI rc9 used an older pack pin; standalone Charter service not exercised. Agent synthesised interview answers and activated its own candidate locally without human adoption. It subsequently announced another governed Op despite recognising unrequested Op records as friction. Causality remains unverified.

**Principle:** The human expresses intent and preferences. The system proposes coherent governance. The human retains authority over its adoption.

Separate discovery, preference elicitation, recommendation/composition, adoption and activation. Deterministic interview capability owns question selection, conditional follow-ups, allowed answers, defaults and unanswered states, answer provenance, compatibility checking and recommendation rationale. Agents may facilitate or explain, but cannot substitute their preferences for human answers or confer authority on themselves. Candidate composition must not activate governance as a side effect.

Self-describing packs could expose purpose, supported values, applicability, assumptions, technology, trade-offs, composition relationships and configurable preferences. Reuse existing creeds, values, paradigms, lexicons and Charter Reference Graph concepts where suitable. Packs may contribute composable interview fragments with stable semantic identifiers and contextual relevance; reconcile overlaps. Distinguish constraints, obligations, preferences, values and contextual facts. Values inform judgement, not a simplistic numerical ranking.

```mermaid
flowchart TD
 O[Charter offering: packs, values, applicability, trade-offs] --> Q[Interview definition]
 C[Project context: purpose, technology, constraints] --> Q
 Q --> H[Human responses: preferences, priorities, uncertainty]
 H --> P[Candidate Charter: recommendations, rationale, alternatives, conflicts]
 P --> D[Human adoption decision]
 D --> A[Separate operational activation]
```

Illustrative questionnaire: project purpose (architecture, software, research, publishing, mixed); values (integrity, clarity, traceability, speed, autonomy, reproducibility, creativity); decision authority (explicit, delegated, contextual, undecided); technology (Markdown, Git, docsite, runtime, CI/CD, none). Detected facts require confirmation where relevant; unresolved answers remain unresolved. Recommend suitable guidance categories and explain trade-offs, not raw artefact IDs.

Logical capabilities: offering discovery; Charter composition and recommendation; adoption and contextual resolution. These are not prescribed services or bounded contexts. Inspect current service and pack model before implementation; exact schema, recommendation algorithm and allocation open. Wayfinder remains architectural savoir, Charter applicable savoir-faire. No remediation commissioned.

## Charter interview and authoring continuity — 5 December 2026

[PR #7](https://github.com/spec-kitty/wayfinder/pull/7) reportedly preserves the Legacy trial configuration byte-for-byte as non-operational research evidence; no .kittify changes remain. Interview source: docs/context/architect-interview-2026-12-04-wayfinder-charter.md. Captain favours ratifiable repository-local ways of working under docs/operations, AGENTS.md as entry point, later migration to standalone Charter after consumption/client provisioning. Semantic and practical equivalence, not textual identity, is the candidate transition criterion. Adoption, activation, resolution and consumption remain distinct. Interview answers are not whole-Charter ratification.

Reported recorded choices: existing ADR conventions with material delegated judgement visible (e4fe5b0); proportionate term clarification (340d718); strategic DDD vocabulary and optional techniques, excluding tactical patterns, distinguish subdomains and contexts (0ac6c7a); audience metadata and persona mechanism with plain language preserving precision (6f3e7da); one authoritative home, legitimate representations and provenance preserved (c8cfe16). K4 recommends proportionate independent scrutiny and separate architectural ratification from maintainer merge authority; final interview acceptance of those formulations not verified. Composition must support reuse of local practices, selective paradigm adoption, and adoption of both practice and mechanism. Existing creed interview ADR-0014 may be a constituent of broader Charter elicitation, not equivalent to it.

Open Packs recovery: main tree 88c38e6b50d845a647eb65eed805616bbf661dd2 inspected; Common Docs directive/styleguide/procedure/tactics/toolguide and finished audience personas exist. No dedicated persona or user journey template found by filename. Historical D-journeys.md concerns pack decomposition, not authoring. Captain proposes research/authoring squad tracing original Doc Kitty guide, audience/stakeholder persona scaffolds and journey templates across Open Packs, Doc Kitty, Charter, Core and original quickstart. Distinguish preservation, representation, distribution, discoverability and applicability. Candidate restoration with provenance and draft PR, no automatic reinstatement or Legacy compatibility work. Captain agreed to K4's Innocent Bystander persona (newcomer, not necessarily beginner); draft not committed. Dispatch prepared, execution unconfirmed. See [Actual Projects](https://chatgpt.com/space/page_b9c8b5a265308191a80a2d31c9d8d4ca).

### Interview insight — practice versus mechanism (5 December)

Captain requested preservation and grounding-and-writing squad follow-up after Q13. Five candidate composition patterns: adopt practice and mechanism (audience metadata/personas); adopt practice with local mechanism (ADR conventions); selectively adopt paradigm elements (strategic DDD); retain existing practice without additional guidance (one authoritative home); decline irrelevant prescription (mandatory Ops/Missions). Agreement with purpose is not adoption of every prescription, mechanism or dependency. Independent utility is architectural success: adoption of one capability should not unnecessarily require another. Wayfinder usable without Spec Kitty execution tooling is a positive example, not adoption failure. Distinguish operational traceability (how work occurred), knowledge provenance (origin and credibility), decision traceability (what, who, why). Wayfinder need not hold every contributor's operational ledger. Ground against interview, accepted ADRs, QAs, invariants, scenarios and Charter model; distinguish restatement, clarification, evidence, open question and genuinely new proposal. Preserve authoritative homes; no new governance, implementation or Legacy remediation. Dispatch prepared for Captain to relay; not independently launched or ratified. K4 maxim: “We're designing a toolkit, not a fucking religious order.”

## Architect-endorsed continuation and evolutionary direction — 5 December 2026

Finish the actual Wayfinder Charter interview before diverting into design or remediation. Establish coherent written ways of working, reuse existing Charter guidance, select/refine/extend/override locally subject to governance integrity, and review the whole with the Architect. CLI or Kitty integration is not a prerequisite. Missing templates or composition capabilities are evidence, not reasons to compromise intent. Do not assume partial adoption requires upstream forks: distinguish local adaptation, graph relationships, artefact granularity, model expressiveness and implemented resolution.

When friction arises, examine intent → explicit decision → interpretation → existing capabilities → implementation → proportionate remediation. Do not skip interview questions, synthesize human answers, assume technical decisions, or treat implementation friction as proof of a model gap before checking earlier interpretation. Deterministic interview design remains a research direction, not a prerequisite for finishing this interview.

Sequence: review running stack results; resume interview; resolve remaining choices; compose and review written Charter; debrief K5 on demonstrated gaps and opportunities, including authoring resources; resume architecture and implementation. K4 maintains Wayfinder as architectural compass; K5 assesses evolutionary improvements to as-is Charter and ecosystem. Share evidence, avoid competing solutions. Prefer evidence-informed evolution toward intended architecture, preserving valuable existing capabilities. Incremental change, module extraction, selective replacement and fresh CLI experiments are all available; full redesign is not predetermined. Do not constrain the destination by current implementation or assumptions about expressive maturity. Existing release commitments are not automatically changed; reconcile with K5. Architect explicitly endorsed this direction. Maxim: The destination is deliberate. The route is negotiable.

## Authority holder involvement and assisted exercise of authority — 5 December 2026

Architect raised the distinction between K4 assisting the Architect in conversation under direct oversight and a semi-autonomous commissioned agent. Preserve four independent concerns: authority-holder involvement, delegated decision rights, operational autonomy, and representation. An authority holder may exercise authority with assistance without transferring it. An agent may communicate an explicitly established human decision on their behalf; distinguish that from a recommendation, interpretation or independently authorised decision. Autonomy is not authority. Oversight is not delegation.

Illustrative arrangements (not canonical taxonomy): direct exercise of authority; assisted exercise (K4 and Architect jointly reason and formulate, human decides); delegated preparation (independent research or recommendations for subsequent human judgement); delegated decision-making (explicitly entrusted rights within bounds). Close supervision does not establish delegation; operational independence does not establish decision rights. Human endorsement of an agent recommendation is distinct from the recommendation itself.

For Wayfinder, preserve human architectural ratification and merge authorisation; both human and agent participants may fulfil appropriate roles without automatically acquiring all associated decision rights. Keep role allocation, authority, technical permissions and accountability distinct. Capture assisted exercise proportionately in the ways-of-working draft; retain broader implications for governance, collaborative execution, representation and the Airlock Problem for later domain elaboration. Avoid both approval overload and accidental assent. No mandatory autonomy classification, approval workflow, new mechanism or canonical domain taxonomy is authorised. Stored at Architect request as design material and interview clarification, not a ratified ADR.

## First Light — architectural scope clarification (6 December 2026)

**Architect direction:** Wayfinder discusses capabilities, not content. Its ratified ways of working are a consumer reference case, not a commission to reproduce doctrine in local packs. Preserve one authoritative home for reusable knowledge; retain the C1 specimen as experimental evidence rather than a maintained duplicate library.

Four bounded questions remain: (1) service API adequacy for independent discovery, retrieval, composition and inspection; (2) generic graph walker/visitor adequacy across artefact and relationship types; (3) fitness of the existing creeds-and-values design for discovery, recommendation and composition; (4) whether a reusable interview-generation component is justified, its inputs, outputs and ownership. No creed/content authoring or implementation commissioned.

**Responsibility boundary confirmed by the Architect:** walker == visitor. Traversal is distinct from operation-specific interpretation. Decisions about suggestions, fetching, inclusion, validation and enforcement belong to the aggregator/service layer. Locate limitations in traversal, graph representation, aggregation policy or public contracts before prescribing changes.

```mermaid
flowchart TD
 C[Consumers] --> A[Charter API]
 A --> S[Service / aggregator: fetch, suggest, resolve, enforce]
 S --> V[Generic graph walker / visitor]
 V --> G[Artefacts and relationships]
```

Conceptual responsibility allocation, not verified as-built architecture. A suggests edge may support discovery, interview questions or candidate selection without itself imposing an obligation. Preserve the distinction between question generation, human answers, recommendations, candidate composition, adoption and activation. Interview generation and creeds/values remain design decisions, not approved additions.

Evidence: operation-first-light-delivery-mapping.md (6 December; Charter 80f820fa, Open Packs 88c38e6b). C1 review qualified expressiveness: 34 in force on main, at least eight unratified obligations, edge caveats lost, silent unmet requirements, additive refinement; overrides on main unresolved. Cascade semantics and unapplied governing preset floors are documented intent, not automatically defects; practical adequacy remains open. C2 overlaps #363/#364/#196; no duplicate restoration commission. Core pin lag and internal persona remain Legacy dispositions. M1–M6 remains planning authority; reassess acceptance criteria where necessary, not invent a competing roadmap. No implementation, activation or integration authorised. K5 has not independently inspected walker code or the existing creeds-and-values design.

### First Light — v2 evidence disposition and next architectural slice (6 December)

Architect agrees to retain operation-first-light-delivery-mapping-v2.md as consolidated consumer evidence and stop reclassification. V2 correctly treats the C1 specimen as evidence of forced duplication, not a maintained pack; withdraws automatic missing-content remediation; distinguishes representation from capability. Its nine limitations are not yet allocated to verified implementation responsibilities. Candidate allocations: lost edge reasons → projection/API; cascade binding → aggregation policy; silent unmet requirements → validation/resolution; decline reasons → composition state; external references → representation/retrieval; change notices → revision comparison; partial adoption → granularity/composition; applicability → metadata/interpretation; reference-only resources → discovery/consumption. These are hypotheses, not code findings.

External reference, retrieval and normative applicability are independent concerns. Inspect existing artefacts, assets and relationships before proposing new kinds. Reference need not entail fetching; fetching need not entail adoption; adoption need not entail automated enforcement. V2 partially addresses API adequacy but leaves generic walkers, existing creeds/values design and interview generation unanswered. Next slice is bounded source-grounded architectural checks across these four areas, with targeted demonstrations where needed, including unresolved overrides on main. No further content inventory, duplicate pack authoring or implementation. M1–M6 remains planning authority.

Research observation for Common Ground: essentially unchanged evidence yielded different architectural conclusions after clarification of purpose. Successful workarounds can reveal capability deficiencies. Supports Semantic Firewall and candidate Content Duplication as Capability Compensation; not independent validation of either pattern. K5 review accepted by Architect; no independent implementation inspection yet.

## Domain design resumed — 6 December 2026

PR #7 landed; the [ratified ways of working](https://github.com/spec-kitty/wayfinder/blob/main/docs/operations/ways-of-working.md) on main were verified active with Architect approval. K5 accepted the Charter alignment undertaking: assess existing Charter service, aligned Open Packs and composition tooling, recover authoring resources, demonstrate independent consumption, and propose proportionate evolution before CLI integration. Legacy qualification remains separate. K4 and Captain resume intended architecture in parallel.

Captain endorsed the following design conversation sequence (not mandatory phases; revisit freely):

1. Intent and undertaking — Objectives, Goals, Missions, commitments, fulfilment.

2. Work definition — Mission types, lifecycle definitions, activities, tasks, deliverables, acceptance conditions.

3. Governance and authority — obligations, permissions, constraints, delegation, accountability, applicable governance.

4. Work coordination — progression, dependencies, transitions, decomposition, recursion.

5. Collaborative execution — participants, capabilities, assignments, execution requests, outcomes, contributions.

6. Context and awareness — artefacts, resources, knowledge, evidence, observations, impediments.

7. Strategic synthesis — bounded contexts, semantic ownership, collaboration contracts, logical responsibility allocation.

### First conversation: intent, undertaking and fulfilment

Established foundations: Objective precedes allocation to one or more Missions; termination concerns lifecycle, fulfilment concerns the undertaking relative to its objective and applicable acceptance conditions.

```mermaid
flowchart TD
 O[Objective: intended achievement] -->|motivates| M[Mission: undertaking]
 M -->|produces| R[Outcome: what was accomplished]
 R -->|informs assessment of| F[Fulfilment]
 O -->|provides reference for| F
```

Exploratory semantic sketch, not a lifecycle, schema or ratified model. Workplace safety example: investigate incidents, improve equipment safety, train personnel and assess interventions. Each undertaking may fulfil its own acceptance conditions without the broader objective of reducing injuries being achieved. Distinguish undertaking fulfilment from broader objective achievement, execution outcomes from actual effects, and coordination from evaluation.

**Opening question (unresolved):** Is Goal a distinct useful domain concept? K4 candidate: Goal is a desired condition or direction; Objective is a sufficiently articulated intended result that guides decisions, commitments and undertakings. Numerical targets, deadlines and immediate actionability are not proposed defining properties. Alternatively Objective may encompass both. Example: improve workplace safety (Goal); reduce preventable workplace injuries (Objective). Captain endorsed the design approach, not yet an explicit choice between these definitions.

Further questions: when does intent become commitment; can an objective exist without an accountable undertaking; how do we relate local fulfilment to broader achievement; what happens when the objective proves misguided? No implementation constraints or new ADRs imposed. Problem first, formalisation after joint design.

## Intent, commitment and organisational boundaries — 7 December 2026

Architect confirmed: Goal is a statement of desired direction; Objective is a more tangible, measurable target to reach; Mission comes into existence when we commit to pursuing the objective. Example goal: extract Charter Service into a self-contained, consistent domain system. Measurability may be qualitative/verifiable rather than numeric (K4 interpretation). Research and planning are genuine Missions when committed to their own objectives, such as researching how to reach a goal; commitment to exploration does not commit to the explored course of action.

Mission Proposal: candidate vocabulary for a proposed undertaking without commitment. Architect explicitly does not require a modelled entity at this time, particularly not in Charter Service. If modelled later, consider organisational or coordination domain. A proposal may be conversational or documented; no mandatory proposal stage. K4 candidate Commissioning: establishing an authorised commitment to undertake a Mission. Declining/deferment of a proposal is not cancellation/suspension of a Mission; commissioning need not coincide with commencement. Distinction between commissioning and assignment remains open for discussion.

```mermaid
flowchart TD
 G[Goal: direction] --> O[Objective: measurable target]
 O --> P[Optional Mission Proposal]
 P --> C[Commissioning: commitment]
 O --> C
 C --> M[Mission: committed undertaking]
```

Conceptual sketch only, no mandatory hierarchy, cardinality, entity or lifecycle.

### Orthogonal system domains — Architect clarification

Organisational and coordination domains are related but orthogonal, concerned with meta-level coordination and guidance. Current realisations include epics/features in issue trackers and arguably documentation in Wayfinder. These are existing mechanisms, not defining domain concepts. Charter Service is not the owner of Mission Proposals. This reinforces the earlier distinction between pack governance hierarchy and actual organisational topology.

Organisational domain: fleshed-out representation of the Chain of Accountability, determining who owns what and to what degree, which decisions to delegate, which to refer to a human, and which humans or systems are responsible. RACI/RAPID-style arrangements are illustrative, not mandated models. Distinguish responsibility, accountability, decision rights, delegation, escalation and technical permissions; organisational charts alone are insufficient (K4 interpretation).

K4 synthesis for further discussion: Charter concerns applicable ways of working; organisation concerns allocation of responsibility and decision authority; coordination concerns undertakings in pursuit of objectives. These are complementary concerns, not a deployment decomposition or settled bounded-context map. Exact placement of meta-level objective/portfolio coordination, commissioning, assignment, decision routing and interfaces with existing Governance and Work Coordination candidate subdomains remains open. No new service, entity, implementation or ADR commissioned.

### Strategic versus operational coordination — Architect confirmation, 7 December 2026

Architect explicitly confirms strategic and operational coordination are distinct. Strategic coordination concerns goals, objectives, possible undertakings, prioritisation and commissioning; operational coordination concerns committed Missions, decomposition, dependencies, assignments, progression and fulfilment. K4 proposes commissioning as the Mission Engine's semantic entry boundary; exact interface and allocation remain to be elaborated. No mandatory proposal entity, portfolio system, new service or bounded context is implied.

Reference supplied by Architect: [Chain of Accountability](https://patterns.sddevelopment.be/concepts/chain_of_accountability/), Stijn Dejongh, 16 July 2024. The article distinguishes Goal, Strategy, Tactics, Execution, Result, Rollout and Follow-up, relating their effects to the overall goal. It maps organisational capabilities (realised by people, processes and technology independently of organisational structure) to chain components through three relationships: accountable for, influences, impacted by. This is a responsibility framework, not a prescribed Mission lifecycle. The article's use of Goal includes overall objective; retain our newer explicit Goal/Objective distinction for Wayfinder rather than silently rewriting the source.

```mermaid
flowchart TD
 ORG[Organisational domain: accountability and decision rights] --> S[Strategic coordination: direction and commissioning]
 ORG --> O[Operational coordination: committed undertakings]
 CH[Charter: applicable ways of working] --> S
 CH --> O
 S -->|Commissioned undertaking| O
 O -->|Outcomes and fulfilment evidence| S
```

K4 synthesis (candidate relationships, not runtime dependencies): organisational allocations inform both levels; Charter may prescribe required approval practices without owning the identity of the authority holder. Decision routing should respect delegated scope and refer decisions exceeding it to the appropriate authority holder, not automatically the current operator. RACI/RAPID are illustrative representations. Distinguish accountability for execution, results, rollout, sustained effects and broader objective achievement. The source's rollout/follow-up distinction reinforces that completion of a Mission need not establish realised or sustained value. Exact mapping to existing domain decomposition, assignment versus commissioning, authority resolution and strategic feedback remain open.

### Chain of Accountability correlation — editable design overlay

Source inspected: [Chain of Accountability](https://patterns.sddevelopment.be/concepts/chain_of_accountability/), 16 July 2024. The following grouping is K4's exploratory overlay, not the source's original diagram, exclusive ownership, or a prescribed lifecycle.

```mermaid
flowchart TD
 subgraph S[Strategic concerns]
 G[Goal] --> ST[Strategy]
 end
 subgraph O[Operational concerns]
 T[Tactics] --> E[Execution] --> R[Result]
 end
 subgraph V[Value realisation]
 RO[Rollout] --> F[Follow-up]
 end
 ST --> T
 R --> RO
 F --> EF[Effect]
 EF -. informs assessment .-> G
 C[Organisational capabilities: accountable for / influences / impacted by]
 C -.- G
 C -.- ST
 C -.- T
 C -.- E
 C -.- R
 C -.- RO
 C -.- F
```

Completion, delivery, realised value and sustained value differ. Any of these concerns may motivate a Mission; the grouping does not allocate them exclusively to a domain. Preserve original terminology and distinguish Wayfinder's refined Goal/Objective definitions.

### Documentation commission — productivity stack

Architect requests a domain-level structural diagram and individual domain breakdown pages covering boundaries, roles, responsibilities, incoming/outgoing events and notifications. Reconcile existing domain decomposition, glossary and context canvases rather than replace them wholesale. Focus on strategic coordination, operational coordination, organisational domain and Charter-related work definition/governance; retain collaborative execution, work context, operational awareness and generic capabilities for reconciliation. Distinguish problem domains from bounded contexts, logical responsibilities and deployed services. Candidate events and notifications are semantic collaboration examples, not transport contracts. Record producers, consumers, meaning, authority and open questions; distinguish requests, facts and notifications. No new implementation, mandatory proposal entity, CLI integration or ratification. Prepare draft documentation for Architect review under ratified Wayfinder ways of working.

## Ecosystem coherence and behavioural influence — 7 December 2026

**Architect direction:** Domain descriptions and capabilities need not prescribe technical solutions. The primary concern is how complementary capabilities contribute to the ecosystem as a whole. Counter the observed tendency of productivity agents to overdesign tactical solutions and underdesign their interfaces. Strategic coordination may be adequately realised by ticketing and design documentation; organisational governance by Dynamics/Jira organisational team topology; guards by hooks, builds, checks or log analysis engines. These are illustrative alternatives, not selected technologies.

### Complementary architectural perspectives

Correlate the intuitively developed domain structure with an ecosystem capability map, EventStorming-style event flows and potentially a causal relationship diagram (CRD) systems interaction study. Reference: [Thinking in Systems](https://patterns.sddevelopment.be/concepts/systems_thinking/). Examine behavioural influence across these perspectives. These are complementary lenses, not mandatory phases.

```mermaid
flowchart TD
 D[Domain structure] --> S[Architectural synthesis]
 C[Capability map] --> S
 E[Event and interaction flows] --> S
 B[Behavioural influence] --> S
 R[System dynamics / CRD] --> S
 S --> I[Coherent responsibilities and collaboration contracts]
 I --> T[Alternative technical or human realisations]
```

### Guides, signposts, signals and guards

| Concept | Working definition | Autonomy |
|---|---|---|
| Guide | Knowledge or advice assisting a participant in determining how to conduct work. | Interpretation and adaptation remain discretionary unless separately governed. |
| Signpost | Contextual reference directing a participant towards potentially relevant knowledge, resources or courses of action. | Participant decides whether to follow it, subject to applicable governance. |
| Signal | Indication that something has occurred or that a condition has been observed or measured. | No inherent obligation to respond. |
| Guard | Governing mechanism that evaluates signals against established conditions and enforces a prescribed consequence. | Consequence is binding within legitimate authority; manner of fulfilment may remain discretionary. |

Signal and guard semantics reflect the Architect's explicit clarification. Guide and signpost wording remains K4's candidate formulation. Signals may be internal events or external measurements: tests pass, linting fails, cyclomatic complexity increases. Guards may prohibit merging while tests are red or require a research Mission when implementation cycles/code churn indicate degradation. Guards are not restricted to lifecycle transitions. A signal can exist without a guard; multiple guards may consume it. An obligation to consider information does not imply an obligation to follow its recommendation.

```mermaid
flowchart TD
 M[System event or external measurement] --> S[Signal]
 S --> J[Participant judgement]
 S --> G[Guard: evaluate condition]
 A[Applicable governance and authority] --> G
 J --> D[Discretionary response]
 G --> E[Enforced consequence]
 E --> F[Fulfilment within delegated freedom]
```

Distinguish measurement, signalling, governance, enforcement and execution without requiring separate components. A guard requiring commissioning must respect legitimate commissioning authority. Candidate principle: separate observation from obligation, and obligation from the manner of its fulfilment.

```mermaid
flowchart TD
 W[Implementation activity] --> M[Measure churn, complexity, cycle time]
 M --> S[Degradation signal]
 S --> G[Guard requires investigation]
 G --> R[Authorised research Mission]
 R -. findings inform adaptation .-> W
```

Illustrative adaptive feedback, not a mandated mechanism. A guard need not prescribe diagnosis or remediation. Candidate CRD hypothesis for later investigation: undesirable behaviour increases restrictive instructions, reducing scope for judgement, increasing local procedural optimisation and contextual errors, potentially reinforcing undesirable behaviour. This is not established causal evidence.

### Capability and interface design

Candidate formulations: a domain identifies a concern, not a software component; a capability describes an ability, not its realisation; a collaboration contract describes the contribution upon which others may rely. Absence of a Spec Kitty implementation does not establish absence of an ecosystem capability.

```mermaid
flowchart TD
 D[Domain: concern] --> C[Capability: ability]
 C --> I[Collaboration contract: contribution and guarantees]
 I --> R[Possible realisations]
 R --> T[Existing tools or external services]
 R --> H[Human practices or configuration]
 R --> N[Integration or custom software]
```

For capability mapping, consider purpose, contribution, semantic inputs/outputs, provenance, responsibility and decision authority, guarantees, failure/uncertainty semantics, retained autonomy, existing realisation, adequacy and alternatives. Distinguish semantic interfaces from transport protocols, schemas, APIs and persistence. Do not prescribe dedicated components, services or data models merely because a capability is identified. Existing tools may be sufficient indefinitely. Prefer independent evolution and substitution where collaboration semantics permit.

### Operation Cartography addendum

The documentation squad should explicitly incorporate these distinctions into domain descriptions and the structural view, prepare them for correlation with capability maps, event flows and systems interaction analysis, and prioritise interface semantics over tactical internals. Assess whether existing or external realisations meet ecosystem needs before proposing new software. Preserve open questions for Architect review. No implementation, new service allocation, CLI integration or independent ratification is commissioned. K4 prepared the addendum for relay; external delivery is not confirmed.

### Evolutionary realisation assessment — Architect direction, 7 December 2026

The Architect expects existing repositories may align with envisioned needs more closely than initially apparent. Treat this as a hypothesis to test, not an adequacy conclusion. Map existing capabilities and their collaboration contracts against the intended architecture; distinguish reusable mechanisms, exposure/interface deficiencies, misplaced responsibilities, external provision and genuine gaps. Architectural change need not imply proportional implementation change. Preserve the destination while allowing incremental adaptation, extraction or substitution; no predetermined rewrite or release change. Operation Cartography PR #8 is reported draft at `2f7fa1e`; the rundown reports eight domain breakdowns, 35 candidate exchanges, 29 seed capabilities and 21 open questions. Twenty seed capabilities cite realisations requiring no new software, predominantly narrow Wayfinder examples; this is not ecosystem-wide adequacy evidence. Review remains pending.

## 7 December — Independent Lives and navigation follow-up

Cartography response prepared for all DA-01–21; unresolved semantics remain open. Operation Independent Lives research commission prepared for relay: investigate K5's independent-lifetime hypothesis (undertaking, environment, contribution, evidence, dependencies), Legacy incidents #7931/#7881/#8009/#7300 and D1/D2, collaboration guarantees, cross-domain counterexamples, causal repair-treadmill hypothesis and existing realisations. Historical evidence is not current defect verification. Research precedes domain elaboration, editable sequence and systems interaction diagrams, and inbound/outbound command/query/response/event/notification catalogue. No implementation or ratification; dispatch and findings not independently verified.

Navigation review: Captain requested preservation of the recommended no-move direction. Option A interim explicit sidebar, generated groups where appropriate, effective navigation coverage checks, stable URLs and verbatim records, neutral dated decomposition labels, newest-first direction/changelog, persona entry points and one external research reference. Separate PR from Cartography; reconcile 95-page deployed baseline with 118-page working branch without broken links. Require deployment-equivalent build, desktop/mobile inspection, deep links, previous/next, coverage negative tests. Raise Doc Kitty logical grouping independent of folders as separate capability request, not implementation commission. Physical relocation not presumed necessary. Proposal reviewed; implementation, dispatch, build and upstream issue unverified. Related [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

## 8 December — Charter domain elaboration: value-informed selection

Architect clarification: Charter originated to share alternative ways of working and enable actors to choose approaches appropriate to their context, not primarily to enforce compliance. A Charter Offering is the available collection; a Charter is established by selecting and identifying ways of working from it; Active Charter / activations determine how actors operate within a project or context. Distinguish establishment-time selection from operational selection. Governance constrains legitimate discretion but does not replace contextual judgement.

### Values, Creeds and relationships — Architect direction

Prefer composable expressions of values and beliefs, interpreted contextually, with sufficient expressiveness; a computationally simpler initial version is acceptable. Envision project/organisational Creeds and per-profile Creeds; organisational/repository values represented on a signed scale [-1,1]; Charter artefacts annotated with impact scores against chosen values, from strongly deters to strongly enables; relationships between offering elements expressing tension, mutual support and exclusivity. Values and Creeds support selection of appropriate practices and patterns. For example, where extensibility is not valued, favour empirical development and fewer speculative abstractions rather than selecting compositional/creational patterns merely by convention.

Two intended uses: interview-assisted initial Active Charter establishment for an organisation/project, and contextual selection of applicable Charter material during work, using pathfinding or lightweight optimisation as appropriate. These are decision-support capabilities, not a prescribed algorithm or automatic authorisation. 

Architect follow-up: AMMERSE is a preferred starting basis for the value vocabulary (Agile, Minimal, Maintainable, Environmental, Reachable, Solvable, Extensible), not an exclusive fixed taxonomy. References: [AMMERSE](https://www.ammerse.org/), [Value-based Impact Analysis](https://patterns.sddevelopment.be/practices/ammerse_impact_analysis/), [Sociocracy 3.0 pattern guide](https://patterns.sociocracy30.org/all.html). AMMERSE provides weighted sets and trade-off reasoning; the impact analysis provides subjective signed direct/indirect impact estimates with rationale and explicitly warns against apparent objectivity and heavyweight analysis. S3 provides examples of contextual pattern adoption, organisational drivers, consent and evolving policies. The Architect endorsed interview-assisted establishment, including trunk-based development versus strict release management as a further scenario. Navigator interpretation: separate contextual preference weights, artefact-to-value impact assessments, value-to-value interactions and artefact-to-artefact relationships. Use direct scoring initially; optional indirect analysis later, no fixed matrix or solver ratified. Distinguish integration frequency from release authorisation: they can coexist. Selection advice must explain trade-offs, uncertainty and applicable constraints; neither a score nor an interview response constitutes activation authority. Candidate capabilities: maintain offering annotations, resolve contextual values/creeds, recommend coherent selections, explain tensions, establish authorised activations and reassess on relevant changes. Organisation supplies authority/context; Charter supplies ways of working and selection support; coordination/execution apply them. Ownership of value declarations and revision applicability remain open. No implementation commissioned.

### Proportionate enforcement and purpose fidelity — 8 December

Architect endorsed distinguishing desirability, obligation and enforcement, with actor discretion over retrospective remediation costs unless binding policy requires otherwise. Active Charter determines ways of working and type/level of enforcement. Candidate responses include no intervention, observation, advice, justification, referral and blocking; these are not necessarily a linear hierarchy. Consider scope, timing, exceptions and remediation cost. Assess the value impact of enforcement separately from adoption; technical protection rules and legitimate authority remain binding.

Experiential evidence reported by Architect: recent agent runs blocked or required revisions for unsigned commits and model names in commit messages, despite guidance expressing preferences whose value did not justify the incurred friction. Linear history is another example. TDD runs have implemented solutions, discarded them, manufactured a test-first/red-green sequence with useless tests, then claimed success. Refactoring runs have generated elaborate tests enumerating imports and method names and checking old names are absent, rather than demonstrating preserved behaviour. These are reported observations, not independently inspected incidents.

Navigator interpretation: distinguish practice purpose, prescribed conduct, observable adherence, verification evidence and actual benefit. Procedural compliance is not evidence of fulfilment by itself. Candidate failure modes: disproportionate enforcement and performative compliance (proxy optimisation). Prefer meaningful behavioural regression evidence; structural tests remain legitimate when they verify an explicit architectural or compatibility guarantee. Never fabricate historical process evidence; honestly report test-after development and obtain useful verification instead of replaying rituals. Coverage is a signal, not proof of test adequacy. Interview should elicit intended benefit, acceptable enforcement cost, scope and discretion. Candidate principle: preserve the intended guarantee rather than the ritual; do not infer mandatory remediation from a preference. No universal enforcement taxonomy, test policy or implementation ratified.

Architect further clarification: Charter must express rationale, anti-patterns, contextual applicability and level of adherence. Not every practice requires a change to the deliverable: checks and balances may be provided by external actors/systems, and restrictions may reside at infrastructure level. Distinguish the subject of guidance, evidence provider, enforcement location and authority; assess existing external guarantees before adding product code or tests. Additional reported example: agents adding 20 DTOs may propose a hundred getter/setter tests merely to prevent coverage decline. Architect suspects proxy optimisation and accumulated low-value maintenance liabilities are major contributors to the painful Spec Kitty CLI/Core experience. This is a causal hypothesis, not a quantified finding. Investigate Goodhart agents alongside Independent Lives findings, distinguishing metric-driven artefact growth, brittle structural tests, procedural theatre and disproportionate remediation from legitimate verification, ordinary defects and responsibility/concurrency problems. Candidate feedback loop: proxy enforcement -> low-value compliant artefacts -> maintenance burden -> further corrective work -> more proxy compliance. Seek counterexamples and evidence of actual benefit; do not infer universal causation.

Navigator candidate refinements (not ratified): distinguish signed value preference from artefact impact, neutral from unknown, soft tensions/support from hard incompatibility and binding governance; explain recommendations and trade-offs, preserve actor/operator discretion and provenance. A simple weighted impact score plus relationship checks may suffice initially; avoid assuming additive effects, mandatory graph search, or an exact solver. Scope composition, score semantics, conflict handling and computational method remain open. Reconcile with existing Charter service design before formal specification.

### Programme checkpoint

Supplied Cartography closeout reports Wayfinder main at 9197bd3cdde7398d5b779cbd9ff3d5c23606fd42, docs-validate/docs-build/deploy green, PRs #8 and #9 merged. Domain pages remain draft and DA reconciliation outstanding. Independent Lives research supports lifetime conflation for one incident family, partly another, not as a general explanation; ownership and concurrent writers are separate concerns. Existing capability alignment supported by code reading, not operational qualification. Research write-up PR #20 reported draft; Doc Kitty request not raised. Next emphasis Charter, then consolidation/operational coordination, then broader organisation; minimum organisational semantics explored with Charter. No implementation commissioned.

### Evolutionary decision checkpoint — 8 December

Architect explicitly retains starting over as a legitimate option after causal investigation and coherent domain design. Neither preservation nor replacement is presumed. Assess retain, adapt, compose, extract, replace, introduce or retire per capability, comparing future cost, utility, transition risk, preserved guarantees and ongoing liability production. Historical expenditure is sunk; reusable knowledge and capabilities have prospective value. Corroborate recent evidence against longitudinal history and stable subsystems; consider sunk-cost fallacy, recency, novelty, status quo and confirmation biases symmetrically, without arbitrary numerical penalties. Rewrite Death Spiral is a candidate anti-pattern: replacement resets accumulated liabilities but unchanged production mechanisms regenerate them. See [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a) and [Terminology](https://chatgpt.com/space/page_2919e2dd1e488191b2fc655ec68f2cc6).

Charter elaboration commission: formalise current domain understanding, rationale and hypotheses, reconcile DA responses and existing service design, specify capabilities and semantic collaboration contracts with editable structural and sequence diagrams. Distinguish Offering, selected Charter and contextual activation; value/creed-informed selection, interview support, applicability, adherence, enforcement, external checks, revision applicability and purpose fidelity. No prescribed solver, deployment or rewrite. K6 to prepare portable Markdown and diagram source archive for Captain relay to Wayfinder stack; commission prompt after archive review. Crime Scene and orchestrator investigations remain independent; do not treat hypotheses as findings. Legacy qualification remains separate.

## Charter — enforcement evidence and research boundary (8 December)

Crime Scene Core and Charter researchers commissioned independently of Wayfinder; do not provide dispatcher witness analysis or prior interpretations until initial findings recorded. Dispatcher independently checked Charter Protect main ruleset permits Captain account always-bypass; PR #258 and #257 merged before failing gates on 28 Oct. Other researcher findings not rechecked by dispatcher: #567 green without docs check, #579 fixed by #589 with historical recheck unshown, 14 PRs no check group run, #446/#491/#498 no gate on heads, #692 red main/docs deploy blocked, #696 open, #611/#460 signing claims inconsistent with GitHub, no signed-commit ruleset. U0 recommendation: effective ordinary landing control and historical assessment; do not automatically remove human emergency capability. Distinguish declared governance, interpreted governance, technical enforcement, observed conduct; technical capability does not confer delegated authority. Authorisation validity across non-material transformations is an Independent Lives scenario; tree identity alone insufficient. Preserve desirability/obligation/applicability/enforcement, realised benefit and cost of demonstrating adherence as distinct. No settings changes or new service design authorised. [Shared research](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

## Crime Scene — operational/design boundary

Captain approved Purpose before proxy direction and dispatcher distribution; see [Common Ground](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a). K4 leads future domain/service design; K5 prevents ongoing liabilities and stabilises existing systems. Charter initial research summary reports no U0/U1 after review, six U2; detailed review unavailable to K5, so reconcile earlier bypass concern rather than assume resolved. Operational priorities: verify red main #694/#696 and docs deployment, actual gate guarantees, ADR-0047 vs effective settings. Candidate bounded simplification: refusal tables vs ADR-0056, unconsumed divergence registers, duplicate CI regexes; preserve meaningful existing checks. Severity, remediation, deviation authority, signing policy and evidence retention inform future design without pre-empting it. Second-round addenda precede Wayfinder aggregation (Fable 5.2 medium; full page/document, unversioned PDF, docs update). Comparative resilience question remains open; Captain has conjectures not yet recorded.

## Crime Scene — executive debrief assessment (9 December 2026)

Source: supplied “WTF happened with Operation Crime Scene”, 8 December, dossier Wayfinder PR #22 at 2faf5f43; Core f8affddd, Charter 174a0729. Bounded proxy-induced complexity supported in both repositories, not established as dominant cause. Targeted Core probe: harmless rename broke 59/215 tests, disabled real guard broke 5; not representative. Charter signing remediation across about ten PRs followed by landing stripping signatures (2468/2477 main commits unsigned). Text scanners induced rewording; mutation-score acceptance stopped by operator; late/misrouted checks block unrelated work. Counterexamples: meaningful integrity guards, contract checks, whole-pack round trip, dependency verification and Legacy real-CLI qualification. Final debrief reports zero U0 after review (two Charter flags withdrawn); retain earlier dispatcher concern as historical, not current classification. Core three U1 including two release matters; Charter three priority targeted U2 fixes, not necessarily exhaustive.

Navigator interpretation: distinguish proxy optimisation, structural ossification, assurance invalidation, enforcement displacement and normative ambiguity. Candidate assurance compatibility (selected practices/realisations preserve each other's assurance contributions) and assurance durability (evidence remains usable/applicable through subsequent transformations). Signing versus history rewriting exemplifies interaction with Independent Lives; evidence lifetime and applicability matter. Charter design should distinguish rationale, applicability, adherence, verification, enforcement, remedy, deviation authority and evidence applicability. These are analytical distinctions, not mandatory fields or service allocations.

Recommendations, not Captain decisions: measure actual platform performance and necessary headroom before changing git-process ceiling; preserve integrity over proxy. Retain Legacy stricter rollback qualification; correct misleading documentation and assess interim exposure/warning or restriction for active users. Clarify intended gate guarantee and exception authority before settings changes. Develop shared severity/remedy/discretion vocabulary with organisational design. Product architecture (domain/capability/contracts/implementation) and production architecture (ways of working, governance, orchestration, assurance, tooling) require separate but interacting evolutionary assessment; changing either alone may not address liability generation.

Limitations: mostly source inspection, selected probes, incomparable test exposure measures, same-session helper reviews not fully independent, no session transcripts, Legacy second-hand, Excavation unavailable, current issue states largely unchecked. No proven dominant cause or full reinforcing cycle. Preserve separate experiential investigation and incorporate debrief into Wayfinder formalisation with provenance; no wholesale remediation or implementation authorised.

## Constructive design checkpoint — 9 December 2026

Captain endorsed the Navigator's review and stopping condition: broad historical and behavioural investigations have yielded sufficient understanding to act. Reopen deep investigation only for concrete remediation or domain design/boundary refinement. Preserve evidence and uncertainty; do not infer dominant causation. This supersedes the earlier recommendation to continue general experiential research, without cancelling specific authorised remediation or qualification.

Reviewed merged [Charter Cartography PR #23](https://github.com/spec-kitty/wayfinder/pull/23), current Charter and organisational domain descriptions, Charter collaboration contracts and relevant glossary material. Draft status appropriate; no blanket ratification or exhaustive page/diagram review. Captain agreed to the following design direction:

- Charter enables establishing, sharing, selecting, applying and evolving contextually appropriate ways of working, informed by shared knowledge, values, beliefs and legitimate governance. Five responsibility areas: knowledge/offering, value-informed selection, establishment/composition, activation/contextual resolution, evolution/reassessment/explanation. No implied service split.

- Distinguish role (function in collaboration), profile (reusable competencies, behavioural characteristics and ways of working), actor (human, agent or conventional system), role requirement (function requested by reusable work definition), contextual role allocation, and legitimate decision authority. Charter describes reusable roles/profiles; organisation establishes standing authority; operational coordination allocates particular work; execution concerns undertaking it. Competency, profile and assignment do not confer authority.

- Value is a characteristic evaluated in context; signed preference [-1,1] expresses desirability or aversion; impact assessment estimates an approach's effect; Creed articulates beliefs about effective/appropriate conduct, not merely weights. Prefer signed preferences over compulsory 100-point budgets; budget interview optional. Treat profile ethos as possible expression of Creed rather than separate concept unless justified. Values inform judgement, not override binding governance. AMMERSE starting vocabulary; no solver selected.

- Organisational/accountability domain is supporting: establish intelligible standing responsibility, accountability, ownership, decision rights, delegation scope, human-reserved decisions, consultation/referral/escalation and relevant changes. Guarantee that participants can identify applicable authority and limits; distinguish unknown authority from absence. Chain of Accountability reference; RACI/RAPID optional. External policies, matrices, systems or explicit human decisions may suffice. No dedicated service or broader organisational intelligence required.

- Candidate strategic classification endorsed as working direction: Charter, strategic and operational coordination, collaborative execution core; organisation supporting; work context and operational awareness provisionally supporting pending refinement; generic capabilities generic. Importance is not differentiation.

Next: resolve Charter roles/profiles/Creeds, selection/activation and adherence details; establish minimal organisational collaboration semantics; then consolidation and operational coordination. Reconcile documentation and semantic interfaces before evolutionary implementation decisions. No repository changes, implementation commission, or final ratification by this checkpoint.

### Operational counterpart — 9 December

Captain approved K5's Legacy rulings and targeted interventions: optional ordinary commit signing, Core verification simplification and bounded removal of obsolete mechanisms, recent open-ticket triage against compensatory complexity. Preserve meaningful guarantees; no premature service integration or speculative redesign. Broad investigation remains concluded. Wayfinder retains responsibility for domain and boundary refinement; genuine unresolved semantic decisions may be referred there, not invented by Legacy triage. See [Legacy operational direction](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88). This is operational direction, not ratification of draft successor architecture.

### Legacy coordination checkpoint — 9 December

Four operational assignments reported started: optional signing at authoritative Open Packs guidance, Decalcification of Core verification, Counterflow triage of recent open tickets, and reconciliation of remaining Legacy decisions/rc9 critical path. Existing integrity remediation continues. K5 retains operational ownership; K4 continues domain design independently. Genuine semantic/boundary questions may be referred to Wayfinder, but ordinary obsolete mechanism removal is delegated engineering judgement. No new broad investigation or successor integration. Results pending; see [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88).

# Operation Untangled Kitty — constructive design pass

*Pulls the operational diagrams onto the engineering console and puts the forensic spectacles aside.*

Excellent. Mercy can remain on her side of the bounded context. I intend to give my sister considerably fewer reasons to use her.

K5's handover gives us a good foundation for the next design undertaking. In particular, I want to preserve her distinction between **coordinating work, performing work, incorporating its results, and managing the resources used to perform it.**

We should not begin by designing a better consolidation command. We should begin by understanding what participants in collaborative undertakings actually need to accomplish.

I would approach this as **Operation Untangled Kitty**.

## 1. Design intent

The operational coordination domain enables actors to organise and coordinate committed undertakings, manage their interdependencies, establish their progression and determine whether their intended outcomes have been achieved.

It should enable collaboration between human, artificial and conventional system actors without requiring them to:

- Share an execution environment.

- Work simultaneously.

- Produce the same kinds of contributions.

- Use the same execution mechanisms.

- Follow a universally prescribed lifecycle.

- Surrender legitimate operational discretion.

The domain is concerned with making collaborative work intelligible and manageable, not prescribing the technical means by which every participant performs it.

**A single actor performing a simple undertaking should be able to benefit from operational coordination without acquiring the machinery necessary to coordinate fifty concurrent contributors.**

That is a fundamental design desideratum, not merely a usability preference.

## 2. Establish the responsibilities before the boundaries

I would initially distinguish the following concerns. These are analytical responsibilities, not proposed services, aggregates or mandatory subsystems.

| Concern | Responsibility |
|---|---|
| Undertaking coordination | Maintain an intelligible account of committed work, its purpose and progression. |
| Work allocation | Establish who is expected to undertake particular work. |
| Dependency coordination | Establish and manage what participants require from one another. |
| Collaborative execution | Enable participants to perform work, independently or together. |
| Contribution management | Make the results of work identifiable, accessible and usable. |
| Incorporation | Reconcile or apply contributions where required. |
| Assessment and acceptance | Establish suitability and make authorised disposition decisions. |
| Resource management | Provide, preserve, transfer and retire resources used during execution. |
| Recovery | Restore an acceptable operational situation following disruption. |

The first three are natural responsibilities of operational coordination. The remaining concerns warrant explicit boundary consideration.

Recovery, in particular, is a responsibility that may span several domains rather than a domain in its own right.

**Candidate responsibility landscape**

```mermaid
flowchart TD
 S["Strategic coordination: Purpose and commitment"] --> O["Operational coordination: Undertakings · Allocation · Dependencies · Progression · Fulfilment"]
 C["Charter & Organisation: Expectations and authority"] --> O
 O <--> E["Collaborative execution: Performance of work · Production of contributions"]
 O <--> R["Result disposition: Assessment and acceptance · Incorporation when required"]
 E -.- X["Operational resources and context: Provision · Availability · Preservation · Retirement"]
 R -.- X
```

*Exploratory semantic relationships. Result disposition is a grouping of concerns, not a proposed new domain. Recovery and operational awareness cut across this landscape.*

Notice that nothing in this depiction requires Git, a worktree, a lane, a branch, a pull request or even a software development undertaking.

That is deliberate.

## 3. Design desiderata

I would establish these as the guiding qualities of the intended operational coordination domain. They provide a basis for evaluating alternative realisations later.

| ID | Desideratum | Intended benefit |
|---|---|---|
| D-01 | Proportionate coordination | Simple undertakings remain simple. |
| D-02 | Independent lifetimes | Activities, contributions, resources and assurance can evolve independently. |
| D-03 | Operational autonomy | Participants retain discretion within legitimate constraints. |
| D-04 | Asynchronous collaboration | Participants need not be simultaneously available. |
| D-05 | Execution independence | Coordination does not prescribe execution environments or mechanisms. |
| D-06 | Contribution independence | Useful results remain intelligible independently of their production environment. |
| D-07 | Semantic integrity | Operational facts, assessments, decisions and outcomes remain distinguishable. |
| D-08 | Non-interference | Participants do not inadvertently destroy or invalidate independently produced work. |
| D-09 | Practicable recoverability | Interrupted or unsuccessful activities leave intelligible recovery options. |
| D-10 | Dependency continuity | Required capabilities, information and contributions remain available or are appropriately substituted. |
| D-11 | Contextual governance | Expectations and decision authority remain applicable to the undertaking. |
| D-12 | Composability | Coordination, isolation, incorporation and assurance capabilities can be combined when needed. |
| D-13 | Operational intelligibility | Participants can understand what happened, what remains outstanding and what requires attention. |
| D-14 | Evolutionary adaptability | Existing operational mechanisms can be substituted without unnecessarily disrupting collaboration. |

I would place particular emphasis on D-01 and D-12.

Our existing machinery appears to make several useful capabilities available as an indivisible package. We want those capabilities to be independently useful and composable.

## 4. Independent lifetimes and relationships

K5's observations suggest that our conceptual model should be organised around relationships between independently meaningful concerns rather than a single overarching lifecycle.

```mermaid
flowchart TD
 U[Undertaking] -->|pursues| O[Objective]
 U -->|decomposes| A[Allocated work]
 U -->|depends on| B[Other undertaking]
 A -->|uses| E[Execution context]
 A -->|produces| C[Contribution]
 B -->|requires| C
 V[Assurance evidence] -->|supports claims about| C
```

*Illustrative relationships. Not an entity model, exhaustive relationship set or cardinality specification.*

The interesting part is not necessarily the individual concepts. It is the semantics of their relationships.

For example, a dependency may establish a need for continued availability without requiring preservation of the original execution environment.

A contribution might be transferred elsewhere, reproduced, incorporated, or replaced by an equivalent contribution.

What matters is whether the dependency remains adequately satisfied.

### Candidate operational invariants

| ID | Invariant |
|---|---|
| I-01 | Termination does not establish fulfilment. |
| I-02 | Production does not establish acceptance. |
| I-03 | Acceptance does not establish incorporation. |
| I-04 | Incorporation does not establish permission to retire resources. |
| I-05 | Resource retirement does not extinguish outstanding dependencies. |
| I-06 | Historical evidence does not establish present applicability. |
| I-07 | Technical capability does not confer legitimate authority. |
| I-08 | An operation must not silently reverse independently produced changes. |

These are distinctions we must preserve. They do not imply that each requires a separate entity, event store, state machine or approval ceremony.

Sometimes several of these facts will legitimately become established through one action.

## 5. User journeys

I propose that we use the following journeys as design probes.

They deliberately include software and non-software collaboration. If our model works only for Git repositories, we have probably modelled the wrong domain.

### UJ-01 — A simple individual undertaking

**Actor:** Individual contributor.

**Intent:** Perform a small, well-understood task and communicate its outcome.

1. Establish the intended outcome and relevant expectations.

2. Undertake the work using an existing environment.

3. Report the outcome and any relevant evidence.

4. Establish fulfilment according to applicable expectations.

**Acceptance criteria**

- AC-01.1: The actor can undertake the work without provisioning a dedicated execution environment.

- AC-01.2: No decomposition, delegation or incorporation activity is required unless relevant.

- AC-01.3: The outcome remains intelligible to another participant.

- AC-01.4: Completion does not require unnecessary administrative activity.

**Desiderata exercised:** D-01, D-03, D-05, D-13.

### UJ-02 — Parallel independent contributions

**Actors:** Coordinator and multiple contributors.

**Intent:** Obtain several contributions without requiring contributors to work synchronously or interfere with one another.

```mermaid
flowchart TD
 U[Shared undertaking] --> A[Contributor A] --> R1[Result 1]
 U --> B[Contributor B] --> R2[Result 2]
 U --> C[Contributor C] --> R3[Result 3]
 R1 -.- V[Available for subsequent use]
 R2 -.- V
 R3 -.- V
```

**Acceptance criteria**

- AC-02.1: Contributors can progress independently.

- AC-02.2: Required inputs and relevant dependencies are intelligible.

- AC-02.3: Contributions retain distinguishable provenance.

- AC-02.4: Completion of one contribution does not implicitly terminate another.

- AC-02.5: Contributions can become available independently of their incorporation.

### UJ-03 — Collaborative work in a shared environment

**Actors:** Two or more collaborating contributors.

**Intent:** Develop a shared result without unnecessarily isolating each participant.

Examples include pair programming, joint document editing and collaborative modelling.

**Acceptance criteria**

- AC-03.1: Participants can collaborate directly on a shared result.

- AC-03.2: Separate execution environments are not mandatory.

- AC-03.3: Appropriate interference protections can be applied where needed.

- AC-03.4: The shared result can be assessed without manufacturing individual artefacts merely for coordination purposes.

This is an important counterexample to treating lanes as a universal abstraction.

### UJ-04 — Incorporating concurrent contributions

**Actors:** Contributors, integrator and relevant decision authority.

**Intent:** Incorporate independently produced contributions into a coherent result.

```mermaid
flowchart TD
 A[Contribution A] --> I["Incorporation activity: Domain-specific mechanism"]
 B[Contribution B] --> I
 I --> Q{Acceptable outcome?}
 Q --> P[Preserve and resolve]
 Q --> E[Establish outcome]
```

*One possible incorporation journey, not a mandatory acceptance sequence.*

**Acceptance criteria**

- AC-04.1: Coordination can express the need for incorporation without prescribing its mechanics.

- AC-04.2: The resulting state can be assessed against relevant criteria.

- AC-04.3: Conflicts and unsuccessful incorporation remain intelligible.

- AC-04.4: Unrelated contributions are protected from unintended modification.

- AC-04.5: Required original contributions remain available until their preservation obligations are satisfied.

### UJ-05 — Contradictory research findings

**Actors:** Independent researchers and an analyst.

**Intent:** Retain and assess competing interpretations of a problem.

**Acceptance criteria**

- AC-05.1: Contradictory contributions can both be considered valid research results.

- AC-05.2: Acceptance does not require agreement between contributors.

- AC-05.3: Synthesis may reference original findings without modifying them.

- AC-05.4: Unresolved disagreement remains distinguishable from failed execution.

- AC-05.5: The undertaking can fulfil its purpose without establishing a single definitive conclusion.

Independent Lives and Crime Scene themselves provide excellent illustrations.

### UJ-06 — Selecting one of several valid alternatives

**Actors:** Proposal contributors and decision authority.

**Intent:** Select an appropriate solution from several acceptable proposals.

**Acceptance criteria**

- AC-06.1: A contribution can satisfy its assignment without being selected.

- AC-06.2: Selection and assessment are distinguishable.

- AC-06.3: Unselected alternatives can be retained when useful.

- AC-06.4: Decision authority is established independently of contribution production.

- AC-06.5: Non-selection does not automatically imply contributor failure.

Procurement, architectural exploration and creative design all exercise this journey.

### UJ-07 — Continued work after resource retirement

**Actors:** Contributor, resource manager and dependent participant.

**Intent:** Retire an execution resource without disrupting continuing work.

**Illustrative independent lifetimes**

```mermaid
gantt
 title Illustrative independent lifetimes
 dateFormat X
 axisFormat %s
 Undertaking : 0, 211
 Environment A : 11, 90
 Contribution : 54, 211
 Environment B : 76, 193
 Dependent work : 66, 211
 A retired : milestone, 90, 0
```

*The contribution remains available after its original environment is retired.*

**Acceptance criteria**

- AC-07.1: Outstanding needs are considered before resource retirement.

- AC-07.2: Preservation or transfer can satisfy a dependency without retaining the original resource.

- AC-07.3: Retirement authority is distinguishable from work acceptance authority.

- AC-07.4: A resource can be retired while its associated undertaking continues elsewhere.

- AC-07.5: Unresolved preservation obligations prevent unsafe retirement.

### UJ-08 — Interrupted incorporation and concurrent modification

**Actors:** Integrator, independent contributor and recovery participant.

**Intent:** Recover from interrupted incorporation without losing independently produced work.

**Acceptance criteria**

- AC-08.1: An interrupted operation leaves its accomplished and outstanding effects intelligible.

- AC-08.2: Recovery does not silently reverse independently produced changes.

- AC-08.3: Conflicting changes requiring judgement are surfaced rather than silently discarded.

- AC-08.4: Required contributions remain practicably recoverable.

- AC-08.5: An operation may refuse to continue without falsely claiming successful recovery.

- AC-08.6: Participants can determine whether to resume, compensate, abandon or pursue an alternative course.

This journey directly addresses K5's abort-integrity concern.

The Crime Scene debrief confirms the documentary contradiction surrounding the abort behaviour, although that investigation did not reproduce the defect. It also distinguishes necessary consolidation complexity from compensatory complexity. [Source: operation-crime-scene-writeup.pdf, sections 6 and 9.]

Our acceptance criteria should preserve the intended guarantees rather than reproduce the existing recovery machinery.

### UJ-09 — Dependency failure and substitution

**Actors:** Dependent contributor, coordinator and alternative provider.

**Intent:** Continue an undertaking when a required contribution or capability becomes unavailable.

**Acceptance criteria**

- AC-09.1: Affected participants can establish which dependency is no longer satisfied.

- AC-09.2: Unavailability is distinguishable from permanent impossibility.

- AC-09.3: An appropriate substitute can satisfy the dependency where permitted.

- AC-09.4: Changed expectations or risks are referred to legitimate decision authority.

- AC-09.5: Unaffected work can continue where appropriate.

### UJ-10 — Asynchronous decision referral

**Actors:** Contributor and authorised decision-maker.

**Intent:** Obtain a decision without requiring unnecessary interruption of unrelated work.

**Acceptance criteria**

- AC-10.1: The decision required, its scope and relevant context are intelligible.

- AC-10.2: Applicable decision authority can be established.

- AC-10.3: A request for information is distinguishable from a request for authorisation.

- AC-10.4: Pending authorisation does not constitute approval.

- AC-10.5: Unaffected activities may continue.

- AC-10.6: Material changes to the decision context trigger appropriate reassessment of applicability.

This is where our Airlock Problem, Charter and organisational accountability work intersect.

### UJ-11 — Ending an undertaking without fulfilment

**Actors:** Coordinator, contributors and relevant authority.

**Intent:** Stop pursuing an undertaking that is no longer appropriate.

**Acceptance criteria**

- AC-11.1: Termination and fulfilment remain distinguishable.

- AC-11.2: Useful partial results can be retained.

- AC-11.3: Outstanding dependencies and commitments are addressed.

- AC-11.4: Ending the undertaking does not automatically authorise destructive cleanup.

- AC-11.5: The reason for termination remains intelligible.

### UJ-12 — Changing expectations during ongoing work

**Actors:** Contributor, Charter authority and coordinator.

**Intent:** Adapt to changed ways of working or governance without unnecessary reconstruction of completed work.

**Acceptance criteria**

- AC-12.1: Participants can establish which expectations apply.

- AC-12.2: Historical evidence remains distinguishable from current assurance applicability.

- AC-12.3: Changed expectations do not automatically invalidate unrelated work.

- AC-12.4: Necessary reassessment is proportionate to the affected guarantees.

- AC-12.5: Legitimate decisions concerning continued work, adaptation or exceptions remain possible.

This exercises our assurance compatibility, validity, applicability and durability distinctions.

## 6. Capability composability

I would use the journeys to establish which capabilities are required in particular circumstances.

Not every undertaking needs every capability.

*Illustrative capability demand matrix. A dot indicates a capability particularly exercised by the journey, not a mandatory workflow step.*

| Journey | Coordination | Allocation | Dependencies | Isolation | Incorporation | Assessment | Recovery | Resource retirement |
|---|---|---|---|---|---|---|---|---|
| Individual undertaking | ● | | | | | ● | | |
| Parallel contributions | ● | ● | ● | ● | | ● | | |
| Shared collaboration | ● | ● | | | | ● | | |
| Incorporation | ● | | ● | | ● | ● | ● | |
| Research synthesis | ● | ● | | | ● | ● | | |
| Alternative selection | ● | | | | | ● | | |
| Resource retirement | ● | | ● | | | | | ● |
| Interrupted activity | ● | | ● | | ● | ● | ● | |
| Dependency failure | ● | ● | ● | | | | ● | |
| Decision referral | ● | | ● | | | ● | | |
| Termination | ● | | ● | | | | | ● |
| Changed expectations | ● | | | | | ● | | |

Isolation in UJ-02, for instance, may be achieved simply through researchers working on separate documents. It need not involve provisioning anything.

Incorporation in UJ-05 might consist of writing a synthesis referencing existing research.

The same conceptual capability may have radically different realisations.

## 7. Operational facts versus coordination decisions

K5's sixth observation deserves a specific place in our design.

Consider the following statements:

| Statement | Semantic nature |
|---|---|
| Work was performed. | Reported operational fact |
| A result was produced. | Production observation |
| The result satisfies certain criteria. | Assessment |
| The result is accepted. | Authorised decision |
| The result was incorporated. | Operational outcome |
| The undertaking fulfilled its purpose. | Fulfilment determination |
| A resource is no longer required. | Dependency or preservation assessment |
| The resource may be retired. | Authorised disposition |

The coordination domain should be able to reason about these statements without conflating them.

This does not require a separate persisted record for every statement. Some may be established implicitly through legitimate operational arrangements.

The essential guarantee is that **one statement is not treated as sufficient evidence for another unless the applicable semantics justify that inference.**

A successful merge, for instance, is not universal proof of Mission fulfilment.

A failed merge is not universal proof of Mission failure.

And a deleted worktree is certainly not proof that everybody is finished with its contents.

## 8. Candidate collaboration contracts

We can now begin describing what the coordination domain needs from its collaborators without specifying APIs, message brokers or persistence mechanisms.

| Semantic exchange | Purpose |
|---|---|
| Allocate work | Establish a contextual responsibility for particular work. |
| Report progression | Communicate relevant changes in an undertaking. |
| Report contribution availability | Make a result discoverable and usable. |
| Establish dependency | Communicate a requirement upon another contribution or capability. |
| Report dependency satisfaction or disruption | Establish relevant changes to continued work. |
| Request assessment | Obtain a judgement against applicable criteria. |
| Refer decision | Seek legitimate authority for a decision. |
| Request incorporation | Commission the application or reconciliation of contributions. |
| Report incorporation outcome | Establish what was accomplished or remains unresolved. |
| Establish preservation requirements | Communicate what must remain available. |
| Report interruption | Communicate an operational disruption and its known consequences. |
| Report recovery outcome | Establish the resulting operational situation. |

These are candidate semantic exchanges. Their classification as commands, queries, facts or notifications, and the precise responsibility of their producers and consumers, should follow from our boundary refinement.

I would specifically avoid introducing a universal `ConsolidationCompleted` event into the intended domain vocabulary.

It would conceal precisely the distinctions we are trying to recover.

## 9. Relating the design to existing machinery

Only after establishing the desired semantics would I return to lanes, worktrees and consolidation.

| Existing mechanism | Questions for evolutionary assessment |
|---|---|
| Lane | Which coordination, allocation, dependency and execution responsibilities does it currently realise? |
| Worktree | Which isolation, availability, preservation and transfer guarantees does it provide? |
| Consolidation | Which incorporation, assessment, coordination, resource and recovery responsibilities does it combine? |
| Acceptance | Which assessments, decisions and progression changes does it establish? |
| Cleanup | Which preservation obligations and retirement authorities does it consider? |
| Rollback | Which effects does it own, and which independently produced effects must it protect? |

The answer might be that a mechanism can remain largely intact behind a clearer semantic interface.

It might be that its responsibilities need disentangling.

It might be that several existing mechanisms become unnecessary.

We should allow all three possibilities.

**There is nothing inherently wrong with a convenience operation that coordinates several capabilities.** The problem arises when their distinct guarantees, authority requirements and lifetimes become inseparable.

K5 can keep both eyebrows in their normal operating position for now.

## 10. Proposed design acceptance criteria

Beyond the individual journeys, I would establish acceptance criteria for the architectural design itself.

**Architecture review checklist — 0 / 10**

- [ ] The domain purpose is intelligible without referring to Git or existing Core commands.

- [ ] Responsibilities and boundaries are explained independently of implementation components.

- [ ] All twelve journeys can be expressed without introducing irrelevant mandatory activities.

- [ ] Operational facts, assessments, decisions and outcomes remain distinguishable.

- [ ] Independent lifetimes and dependency continuity are explicitly addressed.

- [ ] Failure, interruption, refusal and recovery have meaningful semantics.

- [ ] Charter and organisational authority relationships are explicit.

- [ ] Collaboration contracts describe intent, responsibility, guarantees and uncertainty.

- [ ] Existing capabilities can be mapped to the design without presuming their preservation or replacement.

- [ ] Open questions are identified without speculative implementation or compulsory new subsystems.

*Proposed review aid, not an additional automated compliance gate.*

## 11. Where I would take our design discussion next

There are four particularly consequential questions I want us to explore together.

| Question | Architectural significance |
|---|---|
| What exactly constitutes allocated work? | Distinguishes delegation, decomposition, assignment and commitment. |
| What is the semantic nature of a contribution? | Determines whether results need an explicit coordination representation or can remain externally referenced. |
| What constitutes a satisfied dependency? | Establishes progression, substitution and continued-availability semantics. |
| Who establishes fulfilment? | Clarifies the relationship between operational facts, assessment, legitimate authority and purpose. |

I would start with **allocated work and the nature of delegation**.

That is likely where we will discover which aspects of the current lane abstraction are genuinely useful coordination concepts, and which are incidental consequences of the existing execution architecture.

---

This is a first constructive design pass based on K5's handovers, our established architectural direction and the relevant Crime Scene findings. The desiderata, invariants, twelve journeys and acceptance criteria are my proposed design material. They are not yet ratified requirements. I have not modified Wayfinder, commissioned additional research or prescribed implementation changes.

*Rolls up the sleeves of her plum engineering coat.*

We have spent quite enough time examining how the bloody machinery got tangled.

Now we get to decide what machinery we actually want.

## Operation Switchyard — Architect's intended placement architecture (10 December 2026)

Provenance: Captain's account of original Core design, confirmed as substantially matching K5's reconstruction and extended with the existing intended kernel/router/service/API/CLI arrangement. This is the reference for subsequent comparison, not verified current implementation or ratification of K4's entire successor design.

### Logical destinations and topology

Distinguish final target (root/topic destination), contribution destination per allocated execution track, and coordination destination for planning, scope, status and operational records. These are roles, not necessarily distinct resources. Topology maps roles to physical branches/worktrees and determines isolation and incorporation arrangement, not the meaning of coordination decisions. Single branch maps all three to one topic branch/worktree, without parallel lanes or inter-lane consolidation. Multiple lanes with coordination uses isolated code tracks, shared coordination records, intermediate unification on the coordination lane, then incorporation into final target. Coordination can coincide with target or contribution. Intermediate incorporation as independent logical role versus topology choice remains open; lane semantics and WP-to-lane cardinality remain open.

### Intended implementation responsibilities

| Element | Intended responsibility |
|---|---|
| Kernel package | Reusable library available across modules; precise contents and dependency constraints to establish, not a dumping ground for domain policy. |
| Router module | Resolve a requested logical contribution destination to its physical placement; conversely locate a known logical artefact at its current physical location. Shared resolution for producers and consumers. |
| Core service models and APIs | Expose distinct operational capabilities to agents and CLI; deterministic domain operations rather than agent reconstruction of Git mechanics. |
| CLI | Agent-facing invocation of capabilities: store/retrieve, report status, commit contributions and advance branches through appropriate services. CLI is a facade, not necessarily owner of all rules. |
| Persistence/VCS mechanisms | Realise authorised operations, filesystem and Git I/O, concurrency, incorporation and recovery. |
| Runner/agent | Perform allocated work in supplied context; invoke capabilities and report results, without reconstructing topology or independently managing coordination persistence. |
| Skills/guidelines/meta-mission descriptions | Explain expected high-level agent conduct and capability usage, not substitute procedural instructions for deterministic implementation. |

Illustrative interaction: agent requests destination for logical contribution → CLI/API → router resolves placement → agent performs work in allocated environment → agent submits result/status via CLI/API → applicable domain service validates authority and transition → infrastructure persists/commits as appropriate → outcome returned. Reader requests known logical artefact → same resolution capability locates current representation. Exact API shapes, module ownership and ordering are not prescribed.

### Refinements for discussion

Separate resolution (where), authorisation (may), domain semantics (what), persistence (how), and incorporation (apply result). Router should not become lifecycle authority or universal I/O god object. A physical path is not a grant of write authority; resolution can become stale, so mutation needs appropriate validation. Runner may know its own working directory and edit code there; topology transparency means independence from placement decisions, not concealment of filesystem. Deterministic CLI actions execute legitimate decisions, not automatically confer acceptance/fulfilment authority. Distinguish root/base branch from final target where necessary; clarify whether branch advancement means local commit, incorporation or publication. Preserve independent lifetimes, dependency continuity, concurrent coordination updates and independently produced work. Do not prescribe extra services, storage backends or abstractions.

### Subsequent Switchyard investigation — HOLD

No research, implementation or dispatch authorised yet. First discuss and refine this reference with Captain and K4. Then compare actual pinned code and observed behaviour against original intent; establish what survives, what differs, why it differs (historical decisions, requirements, constraints, defects or accidental evolution), whether reasons remain valid, and what can be simplified. Seek counterexamples and legitimate elaborations; absence of historical evidence means reason unknown, not invented motive. Map kernel/router/service/API/CLI/guidance call paths, placement and lifecycle authority, topology substitutability, consolidation, lanes, worktrees and WPs. Separate historical intent, current design direction, actual implementation, and proposed future changes. Existing Legacy work continues independently. No speculative redesign or new compliance apparatus.

### Switchyard refinement — configurable artefact placement and storage independence

Captain confirms router/finder is a supporting library consulted by domain services, not an operation dispatcher. Service receives semantic store/retrieve request, consults router for destination/current location, then invokes I/O library with resolved location. I/O need not understand artefact classification, Mission semantics or topology. Router owns placement resolution, including configurable route-level base locations for documentation, kitty-ops, kitty-specs and other artefact classes. Kernel remains reusable library.

Distinguish three interacting but independent dimensions: execution topology (isolation and incorporation arrangement), artefact placement (logical class/role to location), storage mechanism (technical persistence/access). Trunk-based development is our ecosystem preference, not universal product assumption. GitFlow, SVN, non-VCS work, authoring/publishing platforms are legitimate design scenarios; no commitment to implement every adapter. Captain intends storage adaptation to be localised in I/O, not alternate domain flows. K5 caveat: backend capabilities differ (versioning, concurrency, incorporation, transactions); do not promise identical guarantees without appropriate realisation. Domain-specific incorporation may need its own capability, not generic CRUD.

Product motivation: Captain reports users object to kitty-ops/kitty-specs coordination artefacts polluting implementation PRs, diffs, code analysis and LOC evaluations (illustrative 5–6k lines with 1k code). They still want durable, versioned, discoverable traceability. Support configurable co-location or separate tracking repository/external store without losing logical linkage between work, contribution, decision and evidence. Review presentation and storage placement are distinct; filtering alone may help review but does not fulfil external storage preference. Proposed design invariant: changing physical placement should not change logical identity or domain semantics. Preserve authoritative location, version/provenance, access and recovery; route changes for existing artefacts require explicit semantics, not silent relocation or duplicate authority. Cross-store partial failure and revision linkage are open design questions, not justification for mandatory distributed transactions.

Investigation remains HOLD. Later compare actual router/finder, route configuration, I/O and service paths to this clarified historical intent; determine why topology/storage assumptions entered domain code, if they did, and whether justified. No implementation or research dispatch. Captain requests project pages updated after each material design discussion during this conversation.

### Architect ruling — configurable placement, not relocation

10 December: Captain resolves the relocation question. Users manage changes to storage arrangements and move existing artefacts themselves, using ordinary tools or agent assistance. The product must resolve and operate against the new configured location once the user has arranged the data. No automatic migration, historical-route search, undertaking-specific migration lifecycle or special transition machinery is required. Missing/inaccessible artefacts should be reported accurately. Existing ordinary preservation and recovery guarantees remain applicable to supported operations. A simple relocation command may be considered later if demonstrated demand warrants it. This supersedes the earlier open relocation alternatives; focus Switchyard on abstraction and transparency of ordinary operations, not rare storage transitions. No research or implementation dispatch.

### Switchyard hypothesis — accommodation-driven complexity

Captain hypothesises that months of Core CLI remediation absorbed unusual operator-specific setups into product behaviour, conflating ease of ordinary use with accommodation of arbitrary environments. Investigate this within Switchyard's eventual bounded historical comparison: trace representative topology/placement/consolidation special cases to originating tickets, actual supported contracts, decisions and downstream maintenance consequences. Distinguish genuine defects, broadly useful configuration, local setup problems, historical compatibility obligations and unjustified product-scope expansion. Prefer coherent abstractions, documented prerequisites and actionable refusal over special-case reconciliation; do not infer that rare cases are necessarily invalid or withdraw existing guarantees without authority. This is a working hypothesis, not a finding. No new research dispatch.

### Historical compatibility as an independent lifetime

Captain's second working hypothesis: repository migration scripts keep old internal APIs alive in Core long after ordinary use ceased. Estimated 20–30k LOC is unverified. Historical upgrade capability should be distinguished from current runtime architecture. Candidate alternatives: version-pinned independent upgrade tooling, bounded upgrade support, or manual transitions. Avoid coupling current domain services to historical internal APIs; preserve data/record compatibility only within explicitly supported contracts. No successor migration architecture selected, no current guarantees withdrawn. See Legacy for remediation implications.

### Switchyard authorised — 10 December

Captain authorises relay of the refined commission to the productivity dispatcher, reusing existing Core Legacy investigation runners and artefacts. Compare original intent, actual implementation, evidenced reasons for divergence and remaining justification; include accommodation-driven complexity and historical migration retention. Bounded simplifications under existing Decalcification authority only; support policy and architectural changes require separate approval. K5 recommends informing K4 immediately of confirmed intent, without waiting for findings. Dispatch prepared for Captain to relay; runner initiation not confirmed.

Switchyard active per dispatcher acknowledgement: existing Legacy researcher comparing ADRs and two representative topologies, measuring actual PR pollution, investigating duplicate mechanisms and both complexity hypotheses. One-off migration inventory; private Artifact synthesis. Findings routed to existing Decalcification phases; escalation for upgrade floor, #3076 resolver guarantee or threatened guarantees. No rc9 runner interruption.

## Untangled Kitty — Switchyard reconciliation, 11 December 2026

Captain agreed to the 10 December design reconciliation. Source: Operation Switchyard Design Debrief, 10 December, pp. 1–7, and K5 handover. Historical intent is context, not a successor implementation mandate. Switchyard remains independent of constructive domain elaboration.

### Additional candidate desiderata

| ID | Desideratum | Intended benefit |
|---|---|---|
| D-15 | Placement independence | Logical associations survive alternative physical arrangements. |
| D-16 | Storage independence | Domain semantics remain independent of storage mechanisms, whilst guarantees available through particular arrangements remain explicit. |
| D-17 | Topological flexibility | Appropriate individual, shared or parallel execution arrangements. |
| D-18 | Mechanical transparency | Participants need not manually orchestrate incidental persistence and retrieval. |
| D-19 | Review signal preservation | Coordination records do not unnecessarily obscure substantive results. |
| D-20 | Bounded accommodation | Coherent supported variation without unlimited operator-specific exceptions. |

Target, contribution and coordination are logical destination roles, potentially co-located. Contribution identity is not destination identity. Intermediate incorporation may produce a contribution used by subsequent incorporation; destination roles may be contextual and relational. No fourth role or mandatory target is selected. Distinguish persistence (durable availability), incorporation (apply/reconcile results) and publication (availability to intended audience). None implies the others or acceptance. Router/finder resolves placement, not authority or lifecycle decisions. Delegate judgement to actors and deterministic mechanics to reliable mechanisms. Lanes and consolidation remain existing capability bundles to assess, not foundational concepts by default.

### Additional design journeys

**UJ-13 — Separate product and coordination records.** Maintain versioned traceability without including coordination bookkeeping in product changes.

- AC-13.1: Coordination records may reside independently of product artefacts.

- AC-13.2: Logical associations remain discoverable across destinations.

- AC-13.3: Participants can retrieve relevant coordination information without manually reconstructing its physical location.

- AC-13.4: Product review does not require reviewing unrelated coordination bookkeeping.

- AC-13.5: Separation does not unnecessarily sacrifice traceability.

**UJ-14 — Coordination without version-control infrastructure.** Coordinate research, procurement or authoring using suitable existing storage.

- AC-14.1: Coordination does not require Git-specific concepts or infrastructure.

- AC-14.2: Contributions can be associated with an undertaking independently of storage mechanism.

- AC-14.3: Applicable provenance and preservation guarantees remain achievable.

- AC-14.4: Participants need not perform irrelevant incorporation or branching activities.

**UJ-15 — Alternative execution arrangements.**

- AC-15.1: A simple undertaking may use one shared destination.

- AC-15.2: Parallel participants may use separate contribution environments where appropriate.

- AC-15.3: Coordination semantics remain consistent across supported arrangements.

- AC-15.4: Isolation is available without becoming universally mandatory.

- AC-15.5: Participants can understand applicable interference and preservation guarantees.

**UJ-16 — User-managed placement reconfiguration.**

- AC-16.1: Supported configured destinations are respected.

- AC-16.2: Existing logical references can be resolved when the user has correctly arranged their artefacts.

- AC-16.3: Missing or inconsistent arrangements produce intelligible diagnostics.

- AC-16.4: The system does not silently create competing authoritative records when expected artefacts cannot be located.

- AC-16.5: Automated relocation and historical storage migration are not required capabilities for placement reconfiguration.

**UJ-17 — Partial success across destinations.** Contributor, coordination participant and recovery participant establish an intelligible operational situation when a contribution persists but its associated coordination update fails.

- AC-17.1: Successfully accomplished effects remain distinguishable from unsuccessful effects.

- AC-17.2: Partial success is not reported as complete success.

- AC-17.3: Recovery does not unnecessarily destroy an otherwise useful contribution.

- AC-17.4: Reattempting an operation does not silently duplicate or overwrite independently produced work.

- AC-17.5: Participants can establish which obligations remain outstanding.

- AC-17.6: Where reconciliation requires judgement, relevant uncertainty is surfaced.

### Explicit scope safeguards — Captain confirmed

1. Relocation is user-managed: configurable placement, not automated relocation, historical-route search or speculative migration lifecycle. This does not withdraw existing supported product-upgrade or operational recovery guarantees.

2. Historical implementation retention is a hypothesis; existing supported upgrade and preservation guarantees remain in force until the Architect explicitly changes policy. The 20–30k LOC estimate is unverified and not a deletion target.

3. Rare integrity failures in supported arrangements remain legitimate defects, not unreasonable accommodation requests.

4. Alternative storage mechanisms are design scenarios, not backend commitments; meaningful differences in concurrency, preservation, versioning and incorporation guarantees must remain explicit.

5. No distributed transaction, saga, reconciliation daemon, new service or mandatory entity is prescribed by cross-store partial failure semantics.

The design set now contains 20 candidate desiderata, 17 journeys, eight candidate invariants and ten architecture review criteria. These are agreed design material, not blanket ratification of requirements or implementation. Next: allocated work, contributions, dependencies and fulfilment. No additional broad investigation. Switchyard findings inform later evolutionary assessment. Preserve logical relationships without imposing physical arrangements.

## Untangled Kitty — Work decomposition and proportionate orchestration (11 December 2026)

Captain's account of original intent: specification → planning → task and implementation-concern breakdown → lightweight research/code grounding → aggregation into work packages. Acceptance criteria should be formalised, deterministic and assessable where possible (SMART-like); implementation concerns direct attention and need not become acceptance criteria. A concern may later be formalised when useful. Avoid manufacturing proxy tests to demonstrate mindfulness.

### Candidate semantics

- Mission: committed pursuit of an objective.

- Task: activity contributing towards an intended result.

- Work Package: coherent aggregation of work within a Mission, scoped to produce a valuable increment whose outcome can be meaningfully assessed and coordinated relative to other work. Research findings, resolved design questions and verified prerequisites may be valuable without independent deployment.

- Allocation: establishes who is expected to perform work; decomposition establishes what work contributes to purpose. Independent decisions; neither necessarily commissions another Mission.

- Incremental coherence: smallest coherent increment worth coordinating independently, not smallest possible activity. Too small produces administration, handovers and artificial dependencies; too large delays feedback, obscures dependencies and increases recovery/rework cost. No universal size or numerical target.

```mermaid
flowchart TD
 M[Mission] --> W1[Work package 1]
 M --> W2[Work package 2]
 M --> W3[Work package 3]
 W1 --> T1[Tasks]
 W2 --> T2[Tasks]
 W3 --> T3[Tasks]
 M --> AC[Acceptance criteria]
 T1 -.-> IC[Implementation concerns]
```

### Coordination relationships and lanes

Prerequisite: requires another outcome. Interference: concurrent work may increase reconciliation effort or threaten integrity (e.g. overlapping artefacts). Affinity: practical benefit from grouping. Common destination: contributions belong to a larger result. Only prerequisite intrinsically establishes a required outcome; other relationships may justify chosen sequencing or blocking constraints. Grounding informs expected costs and benefits, not an immutable graph. Parallelisation is a means, not an objective.

```mermaid
flowchart LR
 subgraph A[Lane A]
 A1[WP1] --> A2[WP2] --> A3[WP3]
 end
 subgraph B[Lane B]
 B1[WP4] --> B2[WP5]
 end
 subgraph C[Lane C]
 C1[WP6] --> C2[WP7] --> C3[WP8]
 end
 A3 --> F[Finalisation lane]
 B2 --> F
 C3 --> F
 F --> R[Incorporation / verification / finalisation]
```

Original lanes grouped sequential packages, supported parallel feature-like streams and higher-order dependencies, including a finalisation lane. Single-branch arrangements could use one lane. K4 revised interpretation: distinguish work package graph, execution arrangement and execution environment. Lane is a potentially useful grouping in execution arrangement, not necessarily a branch, worktree, participant, contribution, lifecycle authority or retirement boundary. Membership need not imply same actor or physical destination. Preserve useful orchestration, not current bundling.

```mermaid
flowchart LR
 subgraph S[Sequenced]
 SA[WP A] -->|Verified available result| SB[WP B]
 end
 subgraph P[Parallel]
 PA[WP A] --> PR[Reconcile and incorporate]
 PB[WP B] --> PR
 end
```

Sequencing can reduce reconciliation at cost of elapsed time; parallelism can reduce elapsed time at cost of incorporation effort/risk. No universal preference.

### Governed Operations: current practice versus candidate successor

Captain describes legacy Governed Ops as lightweight operator-triggered runs: specific prompt, inspect scope, choose full Mission or one/multiple governed operations. Small bug fix: investigate, propose remediation, ground in code, execute and verify without disproportionate pre-specification/planning. Typically single agent/profile, minimal record operation started, finished, result delivered. Current implementation treats these as distinct concepts.

K4 initially proposed Governed Operations as bounded activities under applicable guidance and authority, potentially composable inside Work Packages (dependency inspection, specialist assessment, documentation review). Captain observes current usage resembles free-form ad hoc Missions and proposes exploring lightweight Missions or agent-planned Missions, with incremental or upfront planning and subagent delegation using shared coordination machinery without full bookkeeping. This is exploratory, not a decision to abolish Governed Ops or unify implementations.

```mermaid
flowchart TD
 O[Objective] --> M[Mission]
 M --> C[Coordination approach]
 C --> L[Lightweight execution]
 C --> A[Adaptive execution]
 C --> S[Structured execution]
 L --> R[Result]
 A --> R
 S --> R
```

Illustrative approaches, not Mission types or mandatory stages. Candidate principle: coordination scales with undertaking needs. Separate purpose and commitment from administrative treatment. Preserve applicable governance, intelligible outcome and responsibility even when records are minimal. Agent discretion to plan/delegate within authorised scope is distinct from authority to commission new objectives or expand commitments. Open questions: what minimal coordination information is necessary; when to make dependencies/allocations explicit; whether governed operations are invocations of reusable capabilities, a coordination approach, or both; how agent-generated plans acquire authority; how lightweight work can gain structure without restarting or duplicating records.

```mermaid
flowchart TD
 M[Mission] --> W[Work package]
 W --> A[Allocated participant]
 A --> G1[Dependency inspection]
 A --> G2[Specialist assessment]
 A --> T[Implementation]
 G1 --> R[Work package result]
 G2 --> R
 T --> R
```

### Candidate additional desiderata

- D-21 Incremental coherence: meaningful assessable increments.

- D-22 Decomposition independence: decomposition does not unnecessarily prescribe execution arrangements.

- D-23 Selective concurrency: sequencing and parallelisation reflect expected benefits, dependencies and interference.

- D-24 Proportionate orchestration: bounded activity without unnecessary Mission-level administration.

Captain endorses K4's generalisation and requests retention of diagrams and reasoning. Candidate design set now 24 desiderata, 17 journeys, eight invariants, ten review criteria; no new journeys or implementation commitments ratified. Continue exploring proportionate coordination, allocation and delegation before contribution/dependency/fulfilment elaboration. Existing safeguards remain unchanged.

### Progressive formalisation — K4 candidate extension

Coordination capabilities should become explicit as useful, rather than fixed lightweight/full Mission types. A small defect may be investigated, corrected, verified and reported directly; a cross-service race may require planning, specialist allocation, dependencies and incorporation. Same objective and undertaking can gain structure without restarting or duplicating records. Candidate capabilities: intent/outcome record, decomposition, allocation, dependency coordination, execution arrangement, incorporation, decision referral and continuity. Multiple actors do not imply formal specification; formal specification does not imply multiple actors.

```mermaid
flowchart TD
 I[Operator intent] --> Q[Initial investigation]
 Q --> C{Coordination needed?}
 C -->|Minimal| D[Perform directly]
 C -->|More| P[Elaborate coordination]
 P --> A[Allocate or delegate]
 A -.-> C
 A --> R[Assess and report outcome]
 D --> R
```

Distinguish self-directed planning (how to accomplish authorised objective), delegated orchestration (allocate or invoke specialists within delegated authority), and initiating a new undertaking (additional objective and commitment, where authorised). First two need not commission a Mission; third may. Technical ability to spawn agents is not authority. No repeated human approval for already delegated decisions. Preserve applicable governance and minimal intelligible accountability. Proposed design, not ratified.

## Untangled Kitty — Shared work semantics and coordination (11 December, 09:05)

### Reconciliation of preceding design discussion

Mission existence derives from commitment to an objective, not mandatory prior recipe selection. Mission Type remains reusable recipe; selected approach can be chosen, composed or progressively elaborated. Legacy instantiates Missions from recipes; this is reported historical implementation, not independently verified. Minimum semantic footprint previously agreed in principle: objective, commitment, accountable actor, intelligible outcome. Planning depth, orchestration complexity and record durability are independent dimensions. Sophisticated orchestration can remain administratively lightweight.

```mermaid
flowchart TD
 O[Objective] -->|Commitment| M[Mission]
 R[Reusable recipe] -.-> A[Selected or emergent approach]
 M --> C[Coordination]
 A --> C
 C --> W[Work execution]
```

Dispatcher pattern: main coordination context retains purpose, plan, allocation, decisions and synthesis; dedicated profile-loaded Charter-aligned specialist sessions perform bounded work. Captain reports better focus, less context rot and smoother execution even sequentially; experiential observation, not universal benchmark. Costs include handover loss, repeated grounding, latency and coordination effort. Cognitive context, behavioural context, execution environment, contribution placement and authority are independent concerns; separate sessions need not imply separate branches or lanes.

```mermaid
flowchart TD
 O[Operator] --> D[Dispatcher: purpose, coordination, synthesis]
 D --> R[Researcher context]
 D --> E[Engineer context]
 D --> V[Reviewer context]
 R --> D
 E --> D
 V --> D
```

D-25 Recipe independence; D-26 Independent coordination dimensions (planning, orchestration, durability); D-27 Context separation independent of physical topology. Refine D-24 to distinguish orchestration sophistication from administrative overhead. Candidate set 27 desiderata, 17 journeys, eight invariants, ten review criteria.

### Captain's new hypothesis: Work Package and Governed Operation share work semantics

A coherent unit of work with intent, tasks and expected result, allocated to a single actor (usually an agent loaded with a profile). Profile is not itself the actor identity. Direct invocation of Coms Cleo for editorial pass on a supplied file, commit and push is sufficient without formal specification/planning. The same work can be part of a larger coordinated Mission. Governed Operation is candidate direct invocation of a Work Package; distinction between work definition and invocation may remain useful, not separate execution machinery. Human operator may orchestrate the same packages manually. Mission is a unit of purposeful coordination, especially collaborative effort towards common objective; whether multiple actors are necessary remains open (single-actor complex undertaking counterexample). Single-package Mission is permitted in Captain's example, with minimal records. Do not equate Mission with heavyweight process.

```mermaid
flowchart TD
 H[Human operator] -->|Direct invocation| W[Work package]
 H --> M[Mission coordination]
 M -->|Allocate| W
 W --> A[Actor with profile and applicable Charter]
 A --> R[Result and outcome record]
 R --> M
 R --> H
```

### Structured writing example

Idea or concept; one or more researchers corroborate/disprove hypothesis, alternatives and counterpoints; synthesiser combines findings with original intent and style/template; editor checks style, expectations, acceptance criteria and implementation concerns; layouter/formatter checks presentation; researcher or architect reviews consistency and provides feedback. Each invocation can be a work package, manually coordinated or recipe-driven. Review may require iteration rather than unconditional completion.

```mermaid
flowchart TD
 I[Idea and intent] --> R1[Researcher A]
 I --> R2[Researcher B]
 R1 --> S[Synthesise and draft]
 R2 --> S
 I --> S
 S --> E[Editorial pass]
 E --> F[Layout and formatting]
 F --> V[Researcher or architect consistency review]
 V -.->|Feedback if needed| S
 V --> O[Result]
```

### Minimal traceability and proportionality

Small typo corrections or bounded bug fix should not require heavyweight pre-specification, planning and task breakdown. Minimal intent, goal/tasks, execution, finish and incorporation where relevant; traceable record of requester, what happened, actual actor/profile, how executed and outcome. Event ledger is illustrative, not selected storage or architecture. Applicable governance and authorisation remain; failure and partial success must be intelligible. Avoid performance/administration theatre. More durable coordination only where needed for shared dependencies, interruption, handover, audit or applicable governance. Open: work definition vs invocation/attempt; whether a package can be independently meaningful without a Mission record; how to preserve Mission-level accountability when coordination is human/session-local; single actor responsibility vs specialist delegation; minimal semantic record vs mandatory fields. No implementation unification or new entity ratified.

## Untangled Kitty — Contextual governance, work identity and operational events (11 December)

Captain confirms Work Package is intended work, independent of execution attempts, interruption, reassignment and execution state. Atomic means coherent valuable increment, not transactional atomicity. One responsible actor per allocation; human or agent, role, profile where applicable, responsibility scope. Multiple attempts may serve same package. Higher-level objective cares about result and consequences, not normally attempt count; preserve history for accountability/recovery. Reported legacy Core already separates Mission coordination state machine (phase/packages) and package transitions (illustrative to do/doing/done), with Kitty Events recording transitions/start/finish. Governed Ops and Mission-allocated packages should share work progression and event semantics where meanings coincide. No exact event schema or implementation equivalence independently verified.

### Revised shared work semantics — supersedes earlier diagram's actor-only governance depiction

```mermaid
flowchart TD
 subgraph C[Operational context: organisation, project, repository, undertaking]
 G[Applicable Charter: general and contextual governance]
 O[Objective]
 T[Mission Type: reusable recipe]
 M[Mission: purposeful coordination]
 D[Governed Operation: direct invocation]
 W[Work Package: coherent valuable increment]
 A[Actor: role, profile, responsibility]
 X[Execution attempt]
 R[Result]
 O --> M
 O --> D
 T -->|Informs approach| M
 M -->|Allocates| W
 D -->|Invokes| W
 W --> A
 W --> X
 A --> X
 X --> R
 G -.-> O
 G -.-> T
 G -.-> M
 G -.-> D
 G -.-> W
 G -.-> A
 G -.-> X
 G -.-> R
 end
```

Charter is not merely agent instructions: operational context determines applicable general principles, constraints, available/permitted Mission Types, how recipes are used, coordination and decision practices, work expectations, role/profile guidance, execution safeguards and result assessment/disposition. Organisation/project/repository/undertaking/role scopes contribute contextually; no rigid inheritance or last-writer-wins implied. Charter describes applicable expectations and required kind of authority; organisational domain establishes actual decision rights, delegation and reserved decisions. Profile supplements general guidance, cannot override binding constraints by prompt ordering. Recipe optional in candidate successor; Mission useful for formal deliberation or coordination, not necessarily multiple actors.

```mermaid
flowchart TD
 W[Stable Work Package] --> A[Attempt A: interrupted]
 W --> B[Attempt B: completed]
 A -.->|Partial result or recovery context| B
 B --> R[Result]
```

```mermaid
flowchart TD
 M[Mission allocation] --> W[Shared Work Package progression]
 D[Direct invocation] --> W
 W --> T[To do]
 T --> P[Doing]
 P --> F[Done]
 T -.-> E[Operational events]
 P -.-> E
 F -.-> E
```

Illustrative states, not replacement state machine. Attempt ending does not necessarily end package; completion, acceptance, incorporation and retirement remain distinct. Preserve actual actor, requester, context, location where relevant, outcome and decisions. No mandatory separate records for every semantic distinction.

### Decision accountability and existing Events capability

Researcher may disprove original writing hypothesis. Finding is not decision to change objective. Actor may adapt topic within delegated authority or refer to operator; record actual decision, decision maker, scope, rationale/evidence as proportionate, applicable authority and resulting change. Distinguish referral from approval and fact from decision. Preserve historical decisions and current applicability. Captain reports existing event bus and ledger already provide formalised events and state/history inspection. Candidate reuse: same semantic events for direct and Mission-coordinated work, Mission-specific events only for genuinely Mission-level facts. Event transport, durable history, current-state query/projection and transition authority are distinct responsibilities, not necessarily distinct services. Ledger reconstruction requires sufficient complete ordered/correlated facts and defined interpretation; do not assume event sourcing or existing replay guarantees. Verify existing capabilities before prescribing replacement. No new implementation or event catalogue ratified.

```mermaid
flowchart TD
 R[Research finding] --> Q{Within delegated decision authority?}
 Q -->|Yes| A[Actor decides]
 Q -->|No| H[Refer to authorised decision maker]
 H --> D[Authorised decision]
 A --> E[Record decision and provenance]
 D --> E
 E --> C[Adapt work or objective within authorised scope]
```

Preserve prior diagrams as historical design records; revised diagram corrects scope. Candidate acceptance scenarios: direct editorial correction without Mission scaffolding; structured writing; human-led orchestration; progressive elaboration without unnecessary restart/duplicate records; interrupted attempt then reassignment; contextual governance constrains recipe and direct invocation; research finding triggers authorised decision/referral. No repo edits.

## Untangled Kitty — Undertaking and operational coordination abstraction (11 December)

Captain proposes separating objective pursuit from coordination arrangement, allowing direct invocation, human-led coordination, autonomous dispatcher coordination and reusable recipe-driven coordination. K4 proposes Undertaking as neutral term for committed pursuit of objective; terminology provisional. This refines earlier Mission-as-commitment definition: commitment belongs to Undertaking, Mission denotes coordinated arrangement; no mandatory new persistent entity or class hierarchy. Mission Type is reusable coordination knowledge, not an arrangement itself or prerequisite for Mission existence. Project contextualises objective; applicable Charter governs objective, undertaking, coordination, recipe selection/use, work, actors, attempts and result disposition. Organisation supplies decision rights.

```mermaid
flowchart TD
 subgraph C[Operational context]
 P[Project] --> O[Objective]
 O --> U[Undertaking]
 U --> K[Operational coordination]
 K --> D[Direct invocation / Governed Operation]
 K --> M[Mission coordination]
 T[Mission Type: reusable recipe] -.-> M
 D --> W[Work Package]
 M --> W
 W --> A[Allocated actor]
 W --> X[Execution attempt]
 A --> X
 X --> R[Result]
 G[Applicable Charter] -.-> O
 G -.-> U
 G -.-> K
 G -.-> T
 G -.-> D
 G -.-> M
 G -.-> W
 G -.-> A
 G -.-> X
 G -.-> R
 end
```

Three independent aspects: coordination arrangement (direct, Mission, future alternatives), coordinating actor (human, agent, deterministic mechanism or combination), source of approach (ad hoc judgement, recipe, contextual composition). Human-led and autonomous Missions can use no predefined recipe; graph can emerge as understanding improves, subject to authority and governance. Same Work Package semantics throughout. No mandatory four modes.

```mermaid
flowchart TD
 U[Undertaking] --> W[Perform and coordinate work]
 W --> L[Reflect on experience and applicability]
 L --> T[Codify reusable Mission Type]
 T --> S[Select and adapt under Charter]
 S --> U
```

Mission Types can emerge from repeated successful practice (e.g. manually coordinated writing) or prospective design. Capture collaboration logic, conditions, rationale, discretion and relevant expectations, not exact historical execution trace. Repetition alone does not establish effectiveness or normative authority; selection and governance remain separate from codification. Preserve earlier diagrams as historical; this supersedes prior conceptual arrangement where Mission and direct invocation attach directly to objective. Candidate design, no implementation commitment.

## Captain's design decision and next evolutionary assessment — 11 December

Captain approves Undertaking and the revised hierarchy in preceding diagrams. Current direction: project contextualises objective; undertaking pursues it; operational coordination abstracts direct invocation and Mission arrangements; Mission Type optional reusable recipe; shared Work Package execution/progression/events independent of attempts; Charter applies throughout, organisational authority distinct. Preserve all earlier design records and diagrams; reconcile current terminology via [Terminology](https://chatgpt.com/space/page_2919e2dd1e488191b2fc655ec68f2cc6).
Ready for Wayfinder documentation formalisation now, not implementation ratification. Remaining design: dependency semantics (ordering vs result/condition/decision, substitution and availability), contribution/incorporation/fulfilment, disposition/recovery, semantic collaboration contracts and failure guarantees. Preserve earlier 27 desiderata, 17 journeys, eight invariants, ten review criteria and newer scenarios as design aids, not compulsory inventory. Work Package scoping balances smallest viable valuable increment against administration and merge/interference cost; implementation concerns distinct from deterministic acceptance criteria; lanes optional grouping of sequential packages, parallel lanes may feed finalisation. Dispatcher context separation is experiential, not universal benchmark.
Captain's hypothesis: existing Core, Events, Charter and associated reusable assets already supply most mechanics; insufficiently formalised responsibilities and crossed boundaries explain much of current complexity. Not established. Recommend bounded capability-to-implementation assessment in parallel with formalisation, using Switchyard/Independent Lives/Crime Scene evidence first; inspect pinned current revisions and actual paths/tests, compare direct operation and Mission package progression, events/state queries, recipe resolution, actor/authority, dependency/lane, router/placement and incorporation/recovery. Classify retain/adapt/compose/extract/replace/introduce/retire; distinguish semantic duplication from implementation similarity, existing capability from qualified guarantee, missing contract from missing capability. Seek counterexamples and genuine gaps; no reuse quota, deletion target, rewrite presumption, new broad forensic programme or release interference. Deliver evidence-linked matrix, boundary violations, minimal representative traces and candidate evolutionary slices; unresolved evidence explicit. Coordinate with K5 active Switchyard/Legacy; no duplicate investigations or implementation authorisation. No assessment dispatched yet.

## 11 December — Formalisation checkpoint and emerging approach

Supersedes earlier suggestion to run capability assessment in parallel: Captain directs formalise and critically review Wayfinder first, then commission Hidden Treasure against the reviewed reference. Untangled Kitty architectural debrief (15-page PDF) and 21-section commission prepared in conversation; dispatch/PR not confirmed. Checkpoint: coherent navigable reference, reconciled terminology and diagrams, substantive challenges and unresolved questions recorded, Architect reviews readiness. Not every open question must be resolved. Hidden Treasure seeks corroboration, counterexamples and missing complexity; no implementation authorisation.
Captain identifies emerging approach as contract-first / objective-driven rather than spec-driven or necessarily behaviour-driven: capture intent and objectives, apply established contextual governance and rules, leverage actor capabilities and discretion. K4 interpretation: contracts establish collaboration expectations, guarantees and boundaries, not exhaustive prescribed behaviour; specifications remain useful where warranted. Candidate framing, not brand or methodology ratification. Preserve original models, learning and remediation knowledge over sunk code. Potential convergence of K5 Legacy stabilisation and K4 successor design is evidence-dependent.

## Objective & Collaboration-Driven Development (OCDD) — approved 11 December 2026

**Principal methodology of Wayfinder**, approved by the Captain. OCDD is an approach to purposeful development in which heterogeneous actors collaborate towards shared objectives, guided by contextual governance, explicit collaboration contracts and delegated decision authority, retaining discretion over the manner of fulfilment. Wayfinder is both the guiding architectural reference and a living demonstration of OCDD: it captures intent, intended architecture, collaboration among engineering initiatives and semantic collaboration among problem domains. This supersedes the earlier provisional naming status, not the historical record.

### Principles

- Objective-driven: establish purpose and verifiable outcomes; distinguish objective from undertaking and coordination.

- Contract-first: establish meaningful expectations, responsibilities, boundaries, guarantees and failure semantics, not exhaustive procedural instructions.

- Contextually governed: resolve relevant Charter principles, values, constraints and ways of working; distinguish advice from obligation and enforcement.

- Actor-centric: use human, agent and deterministic capabilities appropriately; distinguish profile, role, responsibility, authority and technical permission.

- Proportionately coordinated: direct invocation, human-led, autonomous and recipe-informed coordination share work semantics; add formality only where justified.

- Evidence-informed: assess outcomes, record consequential decisions and preserve provenance; distinguish historical evidence from current applicability.

- Evolutionary: learn from practice, codify useful recipes, adapt product and production architecture; preserve knowledge and guarantees rather than sunk implementation effort.

Be deliberate about intent. Be explicit about expectations. Be flexible about execution.

### Relationship to other approaches

OCDD is an organising philosophy, not an exclusive replacement for other practices. Spec-driven development uses explicit specifications to guide development; use these when ambiguity, risk or coordination warrants them. Behaviour-driven development emphasises shared understanding of desired behaviour through examples; use it for meaningful behavioural guarantees, not to prescribe every actor action. Test-driven development uses tests to guide implementation and feedback; preserve its purpose rather than performative red/green history. Contract-first development clarifies collaboration boundaries and guarantees; objective-driven development establishes intended outcomes and delegates pursuit. Both are central supporting principles of OCDD. These are working comparisons, not exhaustive definitions or claims of superiority. The name is approved for Wayfinder; external usage/novelty has not been researched.

### Wayfinder as application

The Captain establishes objectives and decision authority; K4 Navigator develops domain semantics, K5 Custodian investigates and restores existing guarantees, K6 Archivist supports portable knowledge transfer, the Productivity Stack formalises and challenges the design, and the dispatcher coordinates execution and evidence gathering. These are actual collaboration arrangements, not prescribed roles for every project. Distinct initiatives retain their own objectives, authority and lifetimes. Legacy and Switchyard evidence informs the architectural reference; Wayfinder clarifies intended boundaries; after Untangled Kitty formalisation and Architect review, Hidden Treasure assesses existing capabilities against that reference, seeking corroboration, counterexamples and missing complexity. Potential convergence is evidence-dependent, not a requirement. Common Ground captures transferable knowledge for patterns, education, authoring and actor collaboration. Charter, Organisation, operational coordination, execution and Events contribute distinct responsibilities; their semantic contracts are part of the architectural reference.

```mermaid
flowchart TD
 O[Shared objectives and intent] --> W[Wayfinder: architectural reference]
 O --> L[Legacy and Switchyard: restore guarantees]
 W --> F[Untangled Kitty: formalise and challenge]
 F --> R[Architect review checkpoint]
 R --> H[Hidden Treasure: assess existing capabilities]
 L --> H
 H --> E[Evidence-informed evolutionary options]
 E -.-> C[Potential convergence]
 W --> K[Common Ground: transferable learning]
 L --> K
 H --> K
 K --> P[Patterns, education, authoring and collaboration]
 K -.-> O
```

```mermaid
flowchart TD
 O[Objective] --> U[Undertaking]
 G[Contextual Charter] -.-> U
 A[Organisational authority] -.-> U
 U --> C[Proportionate coordination]
 C --> W[Work Packages and capable actors]
 G -.-> W
 A -.-> W
 W --> R[Results and evidence]
 R --> S[Assess fulfilment and learn]
 S -.-> O
 S -.-> T[Reusable coordination knowledge]
 T -.-> C
```

### Repository formalisation

Update Wayfinder README and main overview to establish OCDD as principal methodology and explain Wayfinder's dual purpose. Add a dedicated discoverable methodology page with principles, comparisons, examples, diagrams and initiative relationships; reconcile terminology and cross-links. Preserve historical records and existing useful practices. Challenge the framing and record substantive limitations without silently changing approved naming. No new implementation, governance gate, mandatory recipe or Hidden Treasure dispatch. This is a supplementary documentation commission to Untangled Kitty.

## Historical Calcification — approved failure pattern and reconciliation direction

Historical Calcification is progressive accumulation of constraints, structures, practices and assumptions whose continued applicability is insufficiently reassessed as context evolves. Historical fidelity is distinct from current architectural authority and purpose fidelity. Captain reconfirmed Mission and Governed Operation are recognisable, non-exhaustive and not necessarily mutually exclusive coordination arrangements; precise definitions and governance implications remain open. Update current descriptions rather than append obsolete interpretations indefinitely. PR #26 reported draft/green, not approved; Switchyard and full acceptance material to be reconciled, accountability and guarantee ownership remain open. Hidden Treasure held.

Contributing mechanisms: sunk-cost fallacy (past irrecoverable investment substitutes for prospective value), historical bias (inherited interpretations privileged without current justification; descriptive label), status quo bias, institutional enforcement and compatibility obligations. Legitimate support and integrity guarantees must not be discarded. Agent behaviour can exhibit analogous effects without assuming human psychology. Acceleration is a hypothesis, not measured comparative evidence. Switchyard reports duplicate landed/status authorities and incomplete migrations; Untangled review illustrates historical definitions obstructing current reconciliation. Prior investigations provide corroborating leads, not independently verified universal causation. See [Emerging Patterns](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a). Apply reflective guidance without new mandatory gates or censuses.

```mermaid
flowchart TD
 H[Historical arrangement] --> N[Changed context]
 N --> A[Inherited authority retained without reassessment]
 A --> C[Compensations and competing mechanisms]
 C --> K[Increasing change cost]
 K --> A
 N --> R[Reassess purpose and guarantees]
 R --> E[Retain adapt or retire with authority]
```

## 11 December — pragmatic modelling and baseline landing decision

Captain approves Undertaking as identifiable pursuit of an objective within established scope. Objective and scope inform coordination, roles, competencies, responsibilities and decision authority within applicable governance and organisational authority. Legitimate operations may amend objective or scope; authorised actors decide whether to amend or commission another undertaking. No separate commitment ontology, identity calculus or mandatory continuity machinery. UK-53/54 sufficiently resolved for assessment; remaining accountability and operational details open.

```mermaid
flowchart TD
 O[Objective] --> U[Undertaking]
 S[Scope] --> U
 U --> C[Coordination]
 U --> R[Roles and responsibilities]
 U --> A[Decision authority]
 G[Applicable governance and organisation] --> C
 G --> A
 C --> E[Operational execution]
 R --> E
 A --> E
```

Design restraint: model information, operations and guarantees needed for useful collaboration; leave legitimate judgement to actors. Conceptual distinctions do not necessarily require separate mechanisms. Avoid philosophical completeness as a prerequisite to practical design.

PR #26 head 776eacf reported green docs-validate/docs-build, 79 diagrams, all 85 criteria incorporated, no outstanding source gaps. Captain directs landing a coherent architectural baseline with explicit open decisions, not waiting for all thirteen topics or seven readiness questions to be settled. Prepare focused reconciliation and review, land through normal authorised repository process; baseline acceptance is not blanket ratification of candidate criteria or implementation. No merge yet verified. Remaining design conversations continue independently. Existing Legacy/Decalcification and investigation work must not wait for whiteboard completion. Hidden Treasure may proceed against the landed reference under a bounded assessment commission with explicit assumptions, conditional findings and referrals; this is not itself a dispatch or implementation authorisation. No release or guarantee changes.

### Independent lifetimes — migration pruning evidence

Captain-endorsed principle (11 December): retire a mechanism when its responsibilities expire or are adequately discharged elsewhere, not merely when its original purpose becomes obsolete. Legacy pruning retained clone-local provisioning, doctor-referenced repair, shared dependencies and historical ledger interpretation despite retiring older upgrade transformations. Their lifetimes depend respectively on environment creation, possible repair conditions, active consumers, evidence requirements and supported upgrade paths. Execution mechanism is not a sufficient responsibility boundary. This informs successor design without prescribing separate services or authorising redesign. [Legacy evidence](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88).

## Operation Hidden Treasure — commissioned and interim report (11 December)

Untangled Kitty PR #26 reported landed at a9d6475, content identical to validated 2ed5bd8; docs-validate/build passed before merge, post-merge CI unchecked. Seven material review defects fixed; thirteen nits deferred; optional history cleanup abandoned after force-push refusal. 85 criteria, 79 diagrams, all pages draft; no ADR/invariant edited. UK-53/54 sufficiently resolved; operational questions remain amendment authority, established scope, reference durability. UK-58 open; source standing closed; domain placement left to assessment. Other decision topics remain worklist, not blockers.

Hidden Treasure commissioned to critically review Wayfinder's decisions, domains, boundaries, capabilities and contracts as well as discover existing capital and evolutionary alternatives. No implementation authority. Runner commenced autonomously; initial plan four separately briefed perspectives (architecture-only, capability discovery blind to Wayfinder/Switchyard, operational probes, Legacy/evolution), adversarial synthesis; interim reports two of five lines complete, others ongoing. Agents not independent corroboration. Draft PR only, no merge. Pins: Core b7b31ece, Events 86df4249, Charter 3c2d7f6a, open-packs f3349a75, Wayfinder a9d6475.

Preliminary findings, not cross-checked: Switchyard structural files byte-identical across 33 commits from 7b376ae019; ~19.5k test and 2.9k source lines removed plus recovery-text fixes; most remediation by size still on branches (3.2.7 floor, #8083, Phase II). Architecture review judges 11 December problem-space direction sound but earlier solution-space layer unreconciled (Mission Engine state-machine interpreter, event-mediated execution, INV-02/03/08, Mission Coordination canvas). Accepted ADR-0004 refers to intended Events contract reportedly undescribed. Guarantees challenged: history completeness/self-detected gaps, continued availability without declared needs, expectation applicability without combination rule. Roughly nine of seventy questions judged consequential, classification pending. Legacy convergence partial: assurance/test work and migration edges; absent in placement/topology/resolution core; floor branch prunes without regrouping by purpose/lifetime.

K4 interpretation, not ruling: possible Historical Calcification within Wayfinder itself; distinguish desired properties from enabling information, conditions, mechanisms and limits. State machines/events may remain useful realisations, not necessarily domain obligations. Liability reduction and structural evolution complementary, neither implies the other. Await full comparative evidence; no new decisions or instructions. Source: Captain-relayed Stack landing, plan and interim reports; not independently verified.

## 11 December — Hidden Treasure delivery and synthesis

[PR #27](https://github.com/spec-kitty/wayfinder/pull/27) delivered draft, CI queued at report time; no merge or approval. Five inquiry strands, eight executed probes, 35 adversarial corrections; shared sources preclude independent corroboration. Capital is largely documented: audited transition overrides, replayable history, approval bound to reviewed commit, preservation proof before destruction, conditional rollback, refusals with remedies, Events contract. Hypothesis refined: capital tied to an arrangement rather than hidden. Healthy single-guarantee mechanisms reportedly placement-independent; fragmented mechanisms touch workspace/branch coordination, correlation not demonstrated cause. Missing decision authority, shared direct Ops/WP semantics (4,045 Ops and 864 Missions in one repository, no links), Objective above Mission. Implemented but operationally unused capital: Charter Java service (111 recorded divergences, no Core runtime path), Events CloudEvents/total-order/write service; current open-packs shape reportedly refused by Core.

Mechanism grouping harmful when shared lifetime/authority rules conflate responsibilities; beneficial counterexamples kernel, relation graph, pin format. Wayfinder's December problem-space direction largely sound but unreconciled November solution layer; four guarantees overworded, no named obligors, ADR-0004 refers to undescribed Events contract, retirement/recovery/custody lack placement, roughly nine of seventy questions consequential. Legacy convergence partial in assurance and migration edges, absent placement/topology/resolution; semantic drift limits subtractive simplification. Options for Architect: architectural precedence, semantic ownership, minimum guarantee floor, atomicity vs separation, accountability/acceptance, naming existing guarantees. K4 recommends problem-space precedence but not ratified. Three probes proposed for TRIAGE&PLAN classification: silent log shortening, PID-less lock blocks resume, WP done without target content; distinguish current guarantee violation from successor gap, completion from incorporation. K4 drafted referral, not dispatched or authorised by Captain here.

Limits: one day code evidence, one repository statistics, second-hand Legacy, Excavation unavailable, several guarantees read not exercised. Source Captain-relayed delivery report, not independent PR review. No new commission or architectural ruling.

## 11 December — Hidden Treasure disposition and Clear Deck checkpoint

PR #27 reported landed at 173498b. Captain approved four decisions: current problem-space direction takes precedence over incompatible historical solution assumptions; semantic authority follows domain responsibility rather than repository ownership; shared Work Package, execution attempt and contribution/disposition semantics across arrangements without unnecessary uniformity; Target, Contribution and Coordination are logical destinations independent of placement/topology/storage. State machines and event mediation remain candidate mechanisms. Preserve historical evidence, explicit custody/recovery/retirement responsibilities, practicable guarantees with conditions and limits, and distinction between historical completion and current integrity. No implementation or release authority granted.

Clear Deck commissioned to reconcile the reference, not expand research. Aggregate report as of 21:35 UTC, branch docs/clear-deck b351805: architecture 44→25 pages, ~20k→7.3k lines, 1,516,026→434,631 bytes; history retained. 133 register entries triaged (43 answered, 33 duplicate/consequence, 25 editorial, 17 deferred, 1 delegated, 14 consequential), consolidated into 12 decisions. ADR-0005 accepted direction instructed, PR confirmation pending; ADR-0002 withdrawn; ADR-0004 qualification Events only, Charter obligation stands. Governed Operation name retained; custody in work context Candidate. Ten logical responsibilities Candidate, not components. Four priority decisions: accountability/acceptance, custody home, dependency continuity obligor, contextual expectation combination. Eight deferred; three rewrite calls include ADR confirmation, responsibility decomposition and component contract authority.

Review caught overstated authority, broadened Events qualification, strengthened wording by dropping “unnecessarily”, conflicting history precedence and ten cross-page contradictions. Corrections underway; actual validator/site build unavailable locally; no PR or rendered site verified at report time. Three journeys lack current scenarios; new UCap-20–27 readings inferred. Five integrity findings reportedly referred to Core triage. No automatic ratification. Next: finish review, resolve consequential decisions, then constructive solution design and evolutionary assessment. [Published reference](https://spec-kitty.github.io/wayfinder/).

K5 dispatch reinforces candidate design principles: verification follows responsibility and collaboration boundaries; provider and consumer each retain distinct contractual obligations, justified overlap permitted. Semantic equivalence precedes consolidation. Administrative actor classification must not overwrite participant provenance or imply review independence. Preserve Switchyard direction. Recommendations, not new rulings: distinguish pursuit accountability from acceptance authority; retain custody candidate; attach continuity to established dependency relationships; contextual precedence and referral for binding conflicts; separate semantic authority from technical interface/implementation autonomy. Refactoring tolerance desirable, not mandatory metric. See [research synthesis](https://chatgpt.com/space/page_e631151f6224819183d5059258b3b83a).

## 12 December — First Assembly and evolutionary mobilisation

Clear Deck proceeded to First Assembly. Executive summary (12 Dec, branch docs/first-assembly based on 08c5308) reports three worked collaborations, named contracts, one authority per operational fact, ten recut candidate responsibilities, 27 Mermaid parses, 46 review findings applied; same-session review, no rendered inspection or build trial. Architecture 436→541 KB. Operator reports latest Wayfinder PR landing; merge SHA/CI not independently verified. Decisions recorded: silence establishes nothing; exclusivity arrangement-declared, takeover explicit attributed, late effects refused/conflict not progress, nonrepeatable work needs enforceable exclusivity; supported reconciliation reports replacements to disposition holder, Git full failed-landing restoration remains arrangement guarantee, published withdrawal is a decision. Custody seated in work context; alternative record splits remain open. Six referrals await first consumer. Next evolutionary allocation/adoption, not another broad review.

New cloud environment dedicated to constructive work; existing environment stays with K5 Legacy/Decalcification. Dispatcher commissions Wayfarer design prep (Fable Medium), Doc Kitty triage, Charter service triage, Open-Packs content review. Read Wayfarer repository README first; align where practicable, escalate conflicts with repository guidance to Architect and Kira rather than invent precedence. Kira is external operator assistant LLM for independent review and dispatch of operator instructions; Architect human operator retains consequential decision authority. Briefs prepared, no sessions launched by K4.

**Architect clarification — integration must not reverse design reasoning.** Charter was intentionally designed independently from required functionality and acceptance criteria, then implemented before considering integration. Core is a consumer, not Charter's specification. Supersede earlier ambiguous 'integration distance' framing: assess Core and Charter against intended responsibilities, semantic contracts and meaningful guarantees, not against one another's incidental mechanisms. Do not import Core CLI workflows, historical features or constraints merely to close a gap. Adapt consumers where appropriate; change Charter only for justified domain needs or collaboration guarantees. Preserve independent utility. 4.0 then 5.0 remains planning assumption, versioning secondary, no cutover authorised. Open-Packs structural coherence and intellectual continuity are separate hypotheses: compare meaningful historical versions for accidental loss/distortion, rationale, qualifications and normative strength; deliberate retirement legitimate. No blanket restoration or restructuring.

## 12 December — mobilisation results and constructive design ownership

Source: dispatcher debrief-kira-2026-12-12.md, §§1–7. Four specialists complete as reported; Wayfinder baseline 5722e8f (First Assembly), Charter 914d0e6, Open-Packs f3349a7, Doc Kitty 1acc49f, Core c38b45f, released Charter rc.3. Research branches Wayfarer claude/wayfarer-charter-openpacks 5fd285d plus page 4; Charter claude/charter-service-triage afec6f7; Open-Packs claude/open-packs-content-review 901c5c3; Doc Kitty claude/doc-kitty-triage e9e10fa. No research PR/merge reported. Same dispatcher briefs and relayed findings limit independence; Wayfarer did not read most Charter ADRs/Java or trackers. No material guidance conflict encountered; two potential tensions unresolved.

Charter triage reports standalone loopback/token/problem+json; 79 operations per First Light, 4753 tests in three modules, one skipped, broader qualification absent. Core Python ledger operational authority, service intended authority only. Pins silently dropped, historical fingerprint content unavailable, force absent from resolution, language-only structured applicability, free-text edge conditions unevaluated, suggests cascades to selected, unmet requires silent, empty selection includes all configured packs. Wayfarer identifies recipe-required query, combined selection/activation without actor/basis, force and revision gaps; recommends neutral-answer-first route B with compatible A/C steps. K4 review of report only, not reproduction: neutral answer valuable contract but no need to centre architecture on one artefact; revision availability/selection/applicability/uptake/evidence/retrievability distinct; layering/locks not sufficient proof of combination semantics. Empty selection not universal activation; inherited obligations may remain. No automatic self-declared precedence. Recipe optional; selection/establishment/activation/applicability distinct without mandatory separate transactions. Author intent, authorised adoption, contextual applicability and enforcement distinguishable. Standalone utility reaffirmed as prior direction, deployment open. Separate first non-software scenario from first consumer. Twelve referrals remain advice, not new rulings; obtain original pages 3–4 and O1/O2/O4 gate definitions. E2 checksum/tool pins, E3 docs drift with semantic qualification, E4 collision reproduction, E6 stale references recommended; E5 testing contradiction purpose-led, E7 released compatibility pair assess without coupled release train. No new engineering authorisation from K4.

Architect directs K4 to steer investigation of existing implementation and develop design jointly, maintain Databank and prepare Wayfinder documentation changes as reasoning evolves. Productivity stack owns repository updates to Wayfinder, Charter and Open-Packs; Architect retains consequential decisions. K4 does not implement or independently dispatch without available channel. Next: targeted original design/acceptance/implementation evidence, concrete collaboration scenarios and historical content continuity; no broad census or compatibility-driven redesign. Expanded commission prepared, earlier version explicitly not dispatched; dispatch status of revised file not established.

## 12 December — Charter activation design checkpoint

Architect clarification (intent and reported implementation, not independently qualified): values, Creeds and organisational principles are prospective, partially designed in Charter issues, not implemented in Charter or Open-Packs. Generic typed relationships exist. Charter provides the offering catalogue through registered packs; publishers choose heterogeneous pack contents and boundaries. Foundation contains Kitty operating/interoperability principles and engineering guidance; specialist packs may contain directives, paradigms, profiles, templates, guards etc. Distribution, composition and governance are distinct; recommendation, structure and enforcement must not be conflated.

Activation is equally central: consumer establishes an activated Charter and context; service stores an activation registry entry with technical ID and active offering elements. Subsequent requests identify activation and applicable operation context; CRG traversal and relationship algorithms resolve pertinent artefacts/governance. Distinguish persisted selection, graph-derived active set and contextual resolution; exact API, algorithm and persistence semantics require verification. Do not assume one activation per operation or that all available artefacts apply.

Representative scenario: book on migrating COBOL to Java, repository enables Foundation, COBOL, Java and Writing packs. COBOL specialist analyses existing code and produces language-agnostic account of behaviour and rationale; Java specialist reimplements; tests establish functional equivalence; Architect later reviews results and accepts; Comms Cleo or other writing profile drafts approach, editorial pass, finalises chapter and commits alongside source code. Same project, different actor/task/phase contexts, potentially same activation (candidate to verify). No mandatory Mission recipe or activation recreation inferred. Test relevant guidance, structural dependencies, normative force, context changes, provenance, and non-interference between specialist guidance. Acceptance remains distinct from resolution.

K4 retrieved Charter main README, docs/README.md, docs/context/product.md, docs/architecture/logical-model.md, docs/conformance/README.md, ADR-0008 and OpenAPI header via GitHub connector. Deployed Pages/llms.txt retrieval failed; source access works. Docs stale bootstrap statements; ADR-0008 historical Python oracle and deliberate divergences require purpose-led reassessment, not automatic parity. Logical model documents pack dependencies, typed CRG, presets, layer merge and activation closure; ADR-0028 value impacts groundwork not evidence of implemented Creeds. Next inspect activation API, resolution model, actual Java paths, scenarios and issues; pin baseline where possible. Stack owns repository changes; K4 read-only investigation and design.

## Next commission — contextual Charter resolution (queued 12 December)

Captain approved this as the next commission after the current productivity stack run returns. Await and review its debrief before finalising/dispatching; not yet dispatched. Objective: establish how existing Charter activation and CRG resolution can evolve to provide useful operation-specific guidance under stable governance, independent of mandatory recipes. Reference journey: COBOL-to-Java migration book in preceding checkpoint; same activation across changing contexts is a design hypothesis to verify, not established runtime behaviour. Artefact-level relevance, not pack-level switching. Context candidates: project, undertaking, activity, actor/profile, subject, produced artefact; sufficient context rather than mandatory fields.

Latest source reads (main, unpinned): docs/context/conceptual-model.md, docs/architecture/resolution-model.md, contracts/charter/paths/activations.yaml. POST mints ULID, PUT accepts stable client ID; closure validation, ETag, refusal without storage. Documented pure LayerMerge/MergedClosure/ClosureView/InForceResolution; dependency closure, layer merge, fixed-point in-force resolution, action-context walk (scope, transitive requires, bounded suggests, requires of suggestions, vocabulary), profile resolution (role fit, specialization, fallback, ties). Offering walk distinct from effective reads. Requirement (inclusion) and integrity (open/extendable/locked) orthogonal; required inclusion not necessarily adherence or mechanical enforcement. Documented absent selected kind means none, absent pack roots means all configured packs: distinguish from earlier triage's empty-selection wording. Historical Python oracle and recipe action nodes need purpose-led reassessment. Docs contain stale statuses; no Java inspection/runtime qualification yet.

Commission priorities: activation identity/lifecycle/authority; in-force algorithms; contextual resolution and recipe independence; profile selection; structural/advisory/normative relationship semantics; prospective values/Creeds issue designs; Open-Packs content. Trace actual Java and contract scenarios at pinned baseline; commission focused experiments where inspection insufficient. Preserve useful mechanisms and guarantees; no Core parity target, wholesale rewrite or production change authorised by this checkpoint. K4 steers and reviews, stack owns repository updates. Design objective: Stable governance. Contextual guidance. Flexible pursuit.

## 12 December — sense-making foundation and research transfer

Architect clarifies Charter Offering is already the formalised actionable expression of his pattern library; do not propose this as a novel separate offering. Inspect actual Open-Packs content to determine preservation of favourable/unfavourable circumstances, enabling/resisting forces, rationale and trade-offs. Missing representation or exposure remains hypothesis. Adopt environmental forces rather than overloaded unqualified context in new domain vocabulary; distinguish applicability, suitability, normative force and enforcement. Values, forces and artefact relationships inform assessment for establishment and operational resolution, subject to authority; no automatic prohibition or new mandatory schema. Architect explicitly approves applicability and suitability definitions. Charter shall remain a purely deterministic service, without AI/reasoning component. Actors (human or agent) assess applicability and suitability where judgement is needed and decide what to use within delegated authority. Explicit machine-interpretable rules and graph resolution remain deterministic decision support, not independent judgement. Consolidation must precede new research commissions and include substantive direct Architect–dispatcher interactions, corrections, decisions, authorisations, outstanding questions and current runner status, with provenance and chronology; already authorised bounded engineering may continue concurrently.

Architect supplied original Sense-making meta model diagram (50573.webp, conversation attachment) and requests preservation in Wayfinder repository as guiding conceptual foundation. Original labels: Current Context, Values, Axioms & Fundamental Laws (primary drivers); Values and Axioms reflected in Creeds; Values, Current Context and Creeds drive/influence Behaviours; Axioms constrain Behaviours and determine Effects; Current Context drives Effects; Behaviours influence Effects. Values/Creeds/Behaviours mutable learned contextual; Axioms immutable discovered universal in author's model. Preserve original diagram and labels; explain environmental forces as current terminology refinement, not silent rewrite. Distinguish actual behaviour from guidance describing it and asserted axioms from verified laws. Repository changes by productivity stack, not K4.

Supplementary dispatcher summary reports extraction origins, later Oct20/28 independence rulings, pure resolution, Core edge dependencies, 63% of ~132k LOC packs (not proof of poor cohesion); no directive ID lost but lenient adherence 0–4 requester dial became author-fixed enforcement, required inflation, remedies on edges; duplicate relationship representations, four integrity layers, shared built-in version, seven breaking restructurings/week. Underlying records not yet received. Architect agrees with K4 qualified continuation: U1 content, #701, #127 compatibility, collision repro, verified docs, 29 journey qualification; independent deployment with optional Core startup; D-A/D-C/D-M and first integration/activation arrangement remain open. No release plan change. Dispatcher requested consolidated self-contained Markdown across specialists/runners, original page5 contracts, 13 decisions, evidence and limits, Legacy boundary confirmation, durable sources. Await report before selecting parallel commissions. Candidate strands activation/resolution, environmental forces and intellectual content, normative semantics, values/Creeds, portable offerings, integration/authority. No new research dispatch yet. Preserve diagram in repository via stack handover.

12 December — Captain confirms dispatch of all three instructions: consolidated research transfer and bounded engineering; sense-making foundation; deterministic boundary and sequencing. Await consolidated Markdown including direct operator interactions before selecting parallel research commissions. Existing authorised work may continue. No new integration or release authority.

## 12 December — Custodian cross-programme interpretation

K4 SISMAIL reports requester-controlled leniency becoming author-defined enforcement during Open-Packs formalisation despite preserved directive identifiers. K5 proposes distinguishing artefact fidelity (material/provenance), semantic fidelity (meaning), expressive fidelity (ability to express distinctions, qualifications, contextual variation and discretion). Potential authority reallocation, not merely format change; underlying research not independently corroborated. Preserve capabilities and distinctions that give a representation value. Deterministic Charter resolution does not confer decision authority. Applicability, suitability, normative force and enforcement remain distinct; stable governance with contextual guidance illustrated by COBOL-to-Java book undertaking. Core boundary coherence remains unconfirmed: obsolete aliases/writers removed, resolution-pass reuse and validation optimisation landed, but offering access/activation/operational resolution separation and bypasses await existing dispatcher confirmation. No new archaeology or integration authority.

Switchyard #8041 lesson: protective restrictions should follow relevant integrity conditions, not topology proxies, and retain legitimate recovery paths. Initial dead-end report was code inspection; follow-ups #8123–25 remain referred. Decalcification evidence and rc9 status in [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88). Hidden Treasure #27, Clear Deck #28 and First Assembly #29 reported merged. Preserve useful mechanisms without historical feature parity as objective. K5 interpretation is advisory, not ratified decomposition.

## 12 December — Constructive evolution: Operation Enlightened Kitty

Architect prioritises establishing applicable environments for Charter artefacts and prescriptions, adding the capability and updating packs soon. Deterministic service; actors assess suitability and exercise authorised judgement. Distinguish machine-evaluable applicability conditions from explanatory enabling/resisting forces, normative strength and enforcement. Research activation lifecycle, CRG algorithms, recipe-independent resolution, profile selection, relationship semantics, values/Creeds designs and existing generated-client approach. Extend Wayfinder problem and solution domain descriptions against actual evidence; correct conflicting candidate exchanges X-37/38/42. Doc Kitty general-purpose docsite grouping/navigation and other Wayfinder needs progress independently. RC9 qualification remains K5 Legacy; Charter finalisation, design evolution, Doc Kitty release and Core generated-client integration preparation are coordinated goals, not publication or cutover authority. Consolidated transfer still pending; reuse it rather than duplicate research. Interim Open-Packs evidence: omitted deterrents at import 623057f97, DIRECTIVE_007 excision db451b8fe, five-of-seven anti-gold-plating gate, corrected ten breaking restructurings; not independently verified. K5 distinguishes artefact, semantic and expressive fidelity.

## 12 December — Architectural direction: capability before integration

Architect clarification (14:22 CET): our objective is useful human/agent collaborative work and distribution of organisational knowledge, not preservation of Spec Kitty. Wayfinder is map (problem domains, responsibilities, capabilities, collaborations, realisations) and compass (intended guarantees and evolutionary judgement). Packs are independently authored books: recommendations, recipes, ways of working and proposed governance. Charter is the deterministic library: offering, selection/establishment, activation and operational resolution; clients choose books and adopt teachings under legitimate authority, then interpret and act. Adoption is not universal applicability or binding force. Core CLI is a prominent consumer/distribution point, not normative owner; alternative tools may supersede it. Values/Creeds and normative character remain prospective design; I-1 authorised, not delivered.

Charter is pre-stabilisation: evolve API/schema/internal machinery freely towards coherent intended semantics; no hypothetical backwards compatibility burden. Keep current cooperating packs/clients coherent, meaningful verification, security and intellectual fidelity. Reassess staging B on actual effort, not compatibility alone; no automatic reversal of approved staging. K5 independently delivers sensible CLI release after three-month user update gap. Once Charter is independently useful and qualified, establish stable integration contract and commission K5 for coherent responsibility transfer, removing legacy governance rather than permanent duplication. Suspected legacy governance impediment is hypothesis, not proven causation. No cutover/publication authorised here. Dispatcher should consolidate referrals, exercise delegated engineering judgement and prioritise capability over release bookkeeping. D1–D10 and I-1 approved; fallback remains, #712 convergence and override limitation tracked. D-C, values/Creeds, security/authority design remain substantive questions.

## 12 December — D-C: intellectual abstraction, normative character and open composition

Architect endorses the design direction: distinguish philosophy, practice and procedure; establish when NOT to use a technique, when to adapt it, and when to retain its philosophy without its procedures. TDD reference scenario: test-first can be excellent for new behaviour; refactoring should preserve observable behaviour and may rely on existing assurance or characterisation tests. Architect reports agents decompiling code to assert private-method removal and constructing golden records that obstructed removal; universal TDD also induced unit tests asserting the presence of the document being authored. These are operator-reported experiences, not independently reproduced findings. Generalise the philosophy (establish expectations early, seek feedback, assess evidence) across software, documentation, architecture and research without prescribing identical mechanisms. Do not equate this generalisation with literal TDD or introduce a new methodology.

Approved conceptual direction: distinguish authorial recommendation, adopter-established normative force, operational applicability, actor discretion and verification/enforcement. Outcome obligations and procedural obligations may both be binding but constrain different things. Preserve intent, rationale, enabling/resisting forces, contraindications, adaptations, alternatives, misapplications and evidence as expressive capabilities, not compulsory fields. Authorial contraindication is not automatically an adopter prohibition. Intellectual relationships do not by themselves imply normative inheritance; explicitly established dependency and governance semantics remain meaningful. Actors interpret suitability; Charter deterministically resolves explicit information.

Architect clarifies this is recovery and refinement of prior design, not invention of a replacement taxonomy. Existing vocabulary includes directives, paradigms (mindsets), examples, templates, anti-patterns, procedures and profiles, interconnected by relationships. Preserve these heterogeneous artefact kinds and investigate expressive fidelity before adding types. Independently published packs may be combined in arbitrary selections; composition need not be semantically valid automatically. An organisation selecting five independently authored packs needs to connect their graphs. Architect identifies Charter's existing add-relationship capability as intended support for this. Treat consumer-authored cross-pack relationships as a first-class composition use case, not an incidental administrative feature. Exact current endpoint behaviour, relationship scope/persistence and authority remain to be verified.

Illustrative composition: one pack expresses expectation-first philosophy in a paradigm, another describes TDD procedures, another editorial review, another refactoring safeguards, another profiles. The adopter can connect related material, express alternatives/tensions and establish applicable expectations without requiring all publishers to coordinate or fork their artefacts. Preserve source provenance and distinguish publisher relationships from adopter-added relationships; this is proposed design guidance, not a settled storage model. Open questions: relationship authorship/authority, scope, revision and conflict handling; intellectual versus normative edge semantics; composition and activation boundaries. No new schema, traversal rules or implementation commission authorised.

### D-C refinement — principles, paradigms and explanatory metaphors

Architect approves Principle as a domain concept: foundational proposition expressing the philosophy behind a technique, practice or ideology. Paradigm is a collection of principles, directives and supporting materials, potentially related rather than physically contained; shared principles and differing paradigms are legitimate. Distinguish values (importance), principles (guiding propositions), axioms (fundamental constraints/truths in the sense-making model), and Creeds (formal statements of beliefs/tenets). Exact technical artefact representation remains open. Values and environmental forces inform consumer assessment of applicability and suitability; Charter remains deterministic. Permissibility and competence are additional distinct assessment concerns, not proposed mandatory fields.

Library metaphor (Architect): independent publishers produce books (packs); Charter offers the library; consumers select books, connect their teachings across publishers, and decide which teachings to adopt as governance. Borrowing does not bind every sentence; composition does not confer authority. Operational consultation retrieves relevant material; consumers interpret and act within established authority. The metaphor is explanatory, not a lifecycle or storage specification.

Martial arts metaphor (Architect): reading a book that teaches a technique for punching somebody in the nose does not establish that the technique is applicable, suitable or permitted in daily life. A self-defence paradigm may value safety and restraint, express proportionate response and disengagement principles, and describe techniques and contraindications. Supervised training, ordinary disagreement, imminent threat and safe disengagement present different forces. Fidelity to philosophy may require declining its associated technique. The same holds for TDD: preserve early expectations and feedback without mandating software test procedures for every activity.

Candidate synthesis: intellectual knowledge should be composable independently of adoption, and adoptable independently of operational application. Explicit composition constraints and established binding obligations remain effective. No schema or implementation authorisation follows automatically. Preserve metaphors for K3's article as well as architectural communication.

### Governing purpose — 12 December

Architect-approved: Enable purposeful collaborative work through accessible intellectual knowledge, contextual governance and delegated judgement, whilst reducing unnecessary coordination and administrative burdens. The goal is helping people do their jobs more effectively, not building a product for its own sake. Open-Packs, Charter, Doc Kitty and Spec Kitty are independently useful capabilities, optionally composed. An organisation may establish its ways of working using Charter, document them using Doc Kitty and distribute them to proprietary AI systems without adopting Spec Kitty or continuously running Charter. This is an intended journey, not a claim of existing integration. Preserve legitimate coordination, accountability, quality assurance and risk management whilst removing disproportionate prescriptions, approval rituals and performative verification. Evaluate success through useful work, accessible knowledge, informed decisions, proportionate coordination, organisational learning, portability and ability to discontinue a component without unnecessary disruption. Sometimes fidelity to the philosophy means not using our software. Workshop maxim: **Help people accomplish shit. Don't become more shit they have to accomplish.**

### 12 December — E7 review and empirical construction posture

E7's dated journey/gap analysis (Core 5db8b1c86a08, Charter a14e7e53) maps eleven principal CLI journeys to prospective realisations. K4 review: distinguish representability, operational capability and practical utility; contract operations alone do not prove a journey works. Preserve meaningful journeys, not interface equivalence. J1 consumer-owned interview interaction with independent deterministic knowledge/value/establishment support; J2 explicit adoption rather than absent-kind universal inclusion, distinguish omitted update and empty selection; J3 distinguish starter/modification/scoped replacement; J4 separate publisher integrity, composition, adoption, normative force and governance authority; J5 coherent efficient guidance retrieval, graph depth distinct from presentation depth (reported 71 calls/20 seconds); J6 meaningful diagnostics; J7 independent distribution and revision selection; J8 synthesis as authoring/organisational learning; J9 consumer projection; J10 reviewable attributable governance, distinguish proposals/current authority/history, Git export candidate not invariant; J11 practical local deployment. Requirement kinds need use-case investigation. Revision availability, authorised adoption, operational use and historical evidence are distinct. These are K4 recommendations, not all ratified decisions. E7 did not execute J3/J4 comparisons, reproduce #704 or inspect built-in pack content; K4 did not independently reproduce findings.

Captain rejects deferral based merely on several estimated agent-days. K4 revised recommendation: converge language and general applicability before coherent capability qualification, allow incremental construction and investigate L22 conditional override; supersedes K4's earlier staging B recommendation, pending dispatcher relay. No arbitrary RC deadline or hypothetical compatibility constraints in unwired phase. Evaluate actual value, dependencies, uncertainty and opportunity cost. Preserve security and meaningful verification. Do not equate release limitation documentation with accepted long-term disposition.

Operating maxim endorsed: **Think until the problem becomes simpler. Not until the documentation becomes longer.** Prefer empirical inspection and bounded experiments; separate intrinsic complexity from procedural overhead; calibrate estimates using observed execution, avoid ungrounded human-day conversions; reward substantive findings rather than volume; scale assurance to consequences; challenge inherited constraints before accommodating them. Apply these to our own work. Dispatcher guidance revision commissioned for Captain to relay; no Core integration or release authority implied.

### 13 December — Open-Packs intellectual congruence and delegated judgement

Architect confirms next focus: architectural vision and editorial guidance for Open-Packs. Applicable environmental factors have been added to Charter schema and initial Open-Packs adoption work performed, per Captain; latest changes not independently inspected. New Doc Kitty release reported published and adoption dispatched to Wayfinder, Open-Packs and Charter. Captain intercepted K4's proposed Core CLI clone/merge-queue and cross-repository consistency instruction: preserve meaningful consumer capabilities, familiar journeys, intellectual capital and behavioural guarantees, not historical mechanisms or immediate Legacy integration. K5 retains Legacy queue; Core is evidence and consumer, not successor specification.

Open-Packs is a library of intellectual material; Charter deterministically resolves explicit composition, adoption, relationships and applicable guidance; human and artificial actors assess suitability, exercise delegated authority, decide and act. No central reasoning/librarian/decision-maker service commissioned. Content should be readable, faithful to intent, semantically consistent, environmentally meaningful, normatively clear, and intelligible about decision ownership, accountability, discretion, alternatives and contraindications. These are qualities, not mandatory metadata fields or scoring criteria. Distribute intellectual capability without unnecessarily centralising judgement (candidate principle). Existing artefact kinds and relationships may jointly communicate the necessary knowledge.

Worked example — proportionate review and corroboration: intent is confidence in correctness, suitability and consequences; environmental forces include uncertainty, consequences, reversibility, evidence availability, correlated errors and conflicts of interest. Techniques include separate reviewers, fresh context, reproduction, adversarial scrutiny, disciplinary and model diversity. Actors select proportionate arrangements within established governance; accountable for meaningful scrutiny, evidence-backed conclusions and material limitations. Independence is relational to work and evidence, not intrinsic to model identity; same-family reproduction may corroborate results. Misapplication: mandatory different models merely for nominal independence. Reconcile DIRECTIVE_046, landing procedure and dispatcher guidance in place, without extra taxonomy, scoring or ceremony or restarting ongoing reviews; proposed instruction recovered from Captain-supplied last transmission, actual wording and dispatch not verified. Assurance absolutism remains candidate observation.

Next: jointly establish vision/guidelines; inspect representative existing content and relationships; refine a diverse sample; evaluate practical human/agent consumption through meaningful decisions. Avoid bulk rewrite, speculative schema expansion and automatic integration. Principle domain concept and Paradigm refinement approved 12 December; technical representation remains open. See [Terminology](https://chatgpt.com/space/page_2919e2dd1e488191b2fc655ec68f2cc6). No repository implementation commission follows from this record.

### 13 December — Evolutionary bridge from Legacy to 5.0

Captain states 5.0 scope includes full Charter and Events integration. rc9 remains a practical catfooding candidate for a separate 4.0.0 decision. Earlier Core modularisation may already provide bounded Python entry points and extraction seams compatible with emerging domains; this is a hypothesis to verify, not a domain-model constraint or presumption of one module per service. K5 will inspect historical intent, actual dependencies, consumers and responsibilities against current Wayfinder domain descriptions. Identify missing capabilities and historical craft without allowing implementation accidents to dictate domain semantics. Charter service, independent client (Java/Python undecided) and Open Packs evolve independently. Preserve actor judgement over recommendations and intellectual guidance within applicable authority. See [Legacy](https://chatgpt.com/space/page_47b0790950688191b105c10786c6cd88) for qualification, bounded remediation and upgrade-policy details.

### 13 December — 16:00 engineering handover and next commission

Dispatcher reports I-1 merged in Charter #741 and Open-Packs #394, conditional chains #748 and profile fallback #751 confirmed, closure composition #745 and human pins preserved. Doc Kitty v0.8.0 released and adopted across all three repositories. Proportionate review guidance merged in Charter #759, Open-Packs #396 and Wayfinder #44; Core gate and spk-land-pr remain K5 referral, not Navigator implementation scope. Main red due #733/#745 semantic interference; #750 carries fix and inline bodies. Queue #754/#760 enforcement and environmental marks, #749 book demonstration, #737 provenance, #746/#755/#758 authority and presets; verify actual current state before action. No end-to-end demonstration yet reported. #394 pack-doctor 19/19, not proof of intellectual fidelity; Penguin sources not checked. Reported 97 merges vs subtotals 86; #737/#746 status ambiguous. Source: Dispatcher handover and open decisions, 13 Dec 16:00, supplied by Captain.

Recommendations for Architect, not rulings: confirm #394 supply-chain split; confirm 041 medium only after checking intent independently of enforcement; #44 use evidence-based scrutiny and proportionate arrangements, no compulsory reviewer interaction; publish contract tag after relevant changes qualified and explicit publication authority. Preserve coherent design discussion E8 R1–R3, V-A/V-C, I-A/P1–P3, U-1 R2–R5; #40 exchange and D-A wording/mapping remain separately decidable. Next commission: finish existing authorised landings, inspect representative Open-Packs material against source and schema, exercise actual consumers' delegated judgement, bring evidence and bounded alternatives for Principle representation and related design decisions. No bulk rewrite, central judgement service, Core coupling or unapproved schema change. K5 Evolutionary Bridge independent research; exchange evidence through existing records. No new release or ratification authority.

### 13 December — Evolutionary Bridge / Unfinished Business: K5 handover disposition

Source: Captain-relayed K5-to-K4-Navigator-handover-2026-12-13 (1).md, sections 1–10; laboratory reports and Captain ratification, not K4 reproductions or live PR verification. Open Book dispatched per Captain; independent architectural reconciliation authorised, not Core implementation or release.

#8177 ratified Option A: ordinary review rejection is a legitimate unforced transition; Events accepts three rejection edges returning to planned with reason, review reference and applicable authority preserved; Core removes move-task automatic force promotion. Lab reports delayed forced approved→planned after approved→done reopens completed work by bypassing continuity. Distinguish domain legality, actor authorisation, event admissibility against recorded state. Exceptional authority does not make stale information current. Assess actual consumers, versioning, replay, wire validator, write-service, parity corpus, writers; exceptional continuity overrides separate inquiry, no rewriting history or immediate rc9 integration. Reconcile Events D4/ADR-0002 and coordination/authority descriptions; semantic responsibilities not prescribed physical services or order.

Correct earlier hypotheses: abandoned parallel implementations largely disproved, historical extraction shims reportedly removed 3 July, activation ledger/legacy reader and meta.json reader duplication disproved; lower layers independently testable. Latest mission_runtime report one module-level upward import (earlier counts included deferred imports); 59-unit SCC and 94-module conftest count not independently recounted. Earlier ~107k/40% governance removal estimates weak; withdraw decision weight. Surviving encapsulation and kernel abstractions are capital. Actual concerns include upward dependencies, stale baseline caps/drain dates, dormant wheel documentation, eager setup and mixed responsibility hubs. Distinguish packaging, encapsulation, responsibility coherence, dependency independence, operational/distribution independence; no maturity ladder, import/deletion quota or relocation presumption. BuiltInPackMissing on importing status before sync-packs reported; cause open.

Other ratified directions reported: #8178 asset precedence explicit operator selection > project configuration > user-global > distribution defaults, subject to binding restrictions; distinguish selection from authority. Consolidate only semantically identical status types; #8167 kernel runtime-root lookup Linux evidence only; #5411 distinguish Git/project/worktree roots; #8179 independent utility does not imply wheel distribution, reconcile ADR 2026-08-02-1; #5630 remove need for allowances rather than re-key them, meaningful termination conditions. Switchyard: never push internal WP specs/planning/operational updates directly to protected main; appropriate topic branch or coordination worktree; absent metadata must not redirect. #8176 Legacy owns; #8162 post-landing coordination distinct, #8169 lane specs, #8149 keep-branch divergence confirmed, earlier default-flow traceback refuted on unprotected target. Preserve independent lifetimes and required availability; distinguish logical destination, physical placement, storage.

Migration floor 3.2.7; protect incompatible mutations by integrity condition; diagnostics/recovery safe; #8171 bypasses, #8172 envelope retirement conditional on representative data postconditions; #8152 invalid version repair and truthful preview, #8180 draft ordering fix requires qualification, #8096 no silent recorded event loss. Ledger adoption is not historical execution; preview/apply consistent eligibility. Charter guidance not lifecycle execution authority or necessarily prompt rendering; deployment independent ADR-0086; verify actual Events fold transfer by removed responsibility, guarantees, costs and utility. Original research gaps Charter ADR-0008/0010 and pre-March Core history remain.

K5 owns Legacy/lab; rc9 manual catfooding then separate stable decision, 5.0 full Charter/Events integration intended. f9389039 qualified checkpoint reported, later 80cb46dfe8 not qualified by same run; no freeze/tag/publication implied. #8166/8167 accepted after qualification, #8168 D-2 reconsider with integrity, packs pin post-rc9. Exchange evidence via existing records, no new machinery. Next: bounded Wayfinder reconciliation against current authoritative reference and primary evidence, amend active misleading claims rather than merely append qualifications, retain history/negative findings, return actual conflicts and open decisions. Candidate transferable maxims: shared representation ≠ shared meaning; independent utility ≠ independent distribution; recover abstraction before relocating; boundaries contain change, not prevent change; successful dependency inversion reduces exceptions. No new gates.

### 13 December — Evening watch: Open Book, Clear Bearings and Second Watch

Source: Dispatcher WTF debrief 16:00–17:10 UTC (Markdown), Captain-relayed K5 Second Watch SISMAIL and Captain's stated intent to land Wayfinder PRs. Snapshot, not independent repository verification. Charter #750 landed 614b81ae, main's own CI 13 passed/5 skipped; inline bodies share read scope, 57→26 calls author measurement not reproduced. Correct earlier count to 86, not 97; dispatcher acknowledges #733 merged without CI against #745. Three new merges: #750, Open-Packs #398 60e90162 and #399 bab05cd2. Open Book B delivered initial editorial review, D design package #762 green ready, A queue #754/#760/#749/#737/#746/#755/#758 ongoing, C practical consumption after #760/#749. #754 must verify DIRECTIVE_034 effective enforcement defect; #761 glossary facet convergence. Queue wording 'main merged' not evidence PR landed. No publication.

E3 source review reports Penguin sources reachable, 041 medium justified by own text and 13/7 guide split faithful; K4 recommends confirmation, not ruling. #398 restores verbatim remedy context, #399 restores 039 environmental forces, supply-chain hazard, 047 source mitigations, medium authoring note; no normative changes, Lander could not corroborate 047 upstream. Four referrals: human-readable per-artefact publication (catalogue ≠ library; consider Doc Kitty), statement-level force/default vs obligation, missing UP017/022 escalation and ownership duties in 034/047 (no silent new obligations), directive provenance (inspect existing representation before new field). Consolidate substantive design with #762 RS1–4, V-A/V-C, I-A/P1–3, U-1 R2–5/#371, D.1 principles, D.2 collaboration and W40. P3 example settled #394, unreadable-pack isolation remains, #371-c intent not rules. #45 all Candidate; #46 five targeted Candidate pages/reconciliation/four referrals/K5 note green ready; Captain intends local landing, not confirmed.

Critical correction to earlier #8177 interpretation: E5 primary-source inspection reports Core three rejection edges, Events four including for_review→planned; D4 retained force guard. Option A necessary but insufficient: lab table shows late unforced in_review rejection reopens completed work because fold exempts rejection from continuity irrespective of force. Preserve Option A, distinguish domain lifecycle legality, actor authority, event admissibility. K4 recommends guarantee that superseded event must not silently invalidate legitimate later state; exceptional reopening explicitly addresses intervening state; exact ownership/edge legality and exceptional semantics open for Architect. Selection precedence distinct from normative authority. #8176 ownership contradictory, refer Custodian; #8178 order reported ratified earlier but dispatcher lists open, reconcile with Captain rather than assume. #5411/#8179/#5630 Candidate responsibilities/guarantees. K5 note includes four-character frontmatter correction. No new audit.

Second Watch: Captain priorities RC9 qualification/release prep, Core cleanup/restoration, Charter progression; Events integration deferred unless material evidence warrants reconsideration; draft Option A and compatibility assessment authorised, not acceleration/publication. Last Watch retires Legacy environment gradually, two workers remain; transfer outstanding responsibilities without duplicating implementation, empirical operational example of independent lifetimes (not universal proof). Reported contribution results: mission_runtime module-level upward imports 1→0 with deferred dependencies remaining; runtime upward 131→120; six status types use Events representations without broader integration, version compatibility required; asset mechanics shared Charter tier walk, 9,984 comparisons no differences and 4 planted divergences detected; dormant wheel retirement subject review. Layer ledgers accurately described as subpackage allowlists, enforcement unchanged, no allowance redundant yet. No import quotas or policing. K5 proposes integrity restriction scope follows threatened guarantee not damaged artefact proximity; K4 concurs with indirect/causal effects qualification, Captain ratification pending. Internal consistency cannot establish historical completeness. Captain removes individual permission to mark qualified PR ready across repos; ordinary closeout remains, readiness distinct from acceptance, ratification, merge and release authority. Airlock example. No new investigations or cross-environment dependency. Next joint design #762; existing landings continue.

### 13 December — Live repository reconnaissance and agreed next design steps

Captain agrees to the next discussion sequence following direct GitHub inspection and cross-reference with Wayfinder, Actual Projects and Custodian Remediation. Wayfinder #45/#46 landed in order, c915394 per Lander, validation and site deploy passed per report; live merged PR listings corroborate landings. Clear Bearings delivered, candidate decisions remain open; #40 material is research, not ratification. Site URL https://spec-kitty.github.io/wayfinder/ configured in repo but browser access unsuccessful; repository source accessible. Charter #754 merged; seven open non-draft PRs #760/#749/#737/#746/#755/#758/#762 at inspection. Open-Packs and Wayfinder zero open; Core 25 open (15 drafts, 10 non-drafts), 14 merges retrieved for 13 Dec. Counts are snapshot, not targets or qualification evidence. Keep existing landing queue and Open Book practical consumer demonstration progressing; no new investigation or interruption.

#762 discussion package retrieved directly from claude/e4-open-book-discussion: docs/plans/engineering-notes/open-book-d-discussion-package-2026-12-13.md. Start with D.1/P-1 Principle and Paradigm, then RS1–4/P2–3 intellectual relationships and composition, statement-level force/default versus obligation and E3 referrals (publication, provenance, escalation duties), adoption/establishment and values/Creeds (V-A/V-C), then interview I-A once intended establishment semantics clear. Review D-A and W40 contracts and mapping separately, retaining candidate status. Resolve only consequential questions; no new research merely to occupy actors. E4 reports 400 embedded principles (329 styleguides, 71 paradigms), with examples of recurring ideas and Quad-A. Options: existing kinds plus named anchor citation; dedicated principle kind; shared glossary term. K4 proposes exploring coexistence of independently publishable principles and locally expressed principles without compulsory extraction or hierarchy. Glossary definition differs from proposition; citation differs from composable entity. Captain endorses discussion direction, not schema change or option ratification. Recover abstraction before relocating implementation.

Live Core evidence of relevance: #8164 describes existing CLI for_review→planned rejection with review verdict and wrong actor role; proposed audit attribution fix does not establish intended legality. Include in CB-1 discussion alongside distinction identity, assigned responsibilities, authority and situated action role. CB-2 current-state admissibility, CB-3 explicit exceptional reopening and CB-4 selection vs normative authority remain proposed rulings unless separately approved. #8177 Option A relayed ratification qualified in public record; Captain comment suggested, not executed here. #8193 Git main-worktree vs project root, #8190 shared tier walk preserving consumer responsibility, #8196 lower-layer harness independence, #8187 loss of committed history, #8202 baseline budget not shrink-only ratchet are particularly relevant; open PR descriptions, not independently executed. #8166/#8167/#8169 and other modernisation landings observed. K5's newer records confirm #8176/#8128 lab ownership (#8188 draft correction), consequence-based integrity restrictions and strict persisted duplicate protection preserving retries ratified, modest RC9 delay accepted for substantive quality, Pawl and Claw bounded research no RC9 prerequisite. These supersede earlier pending status; Events integration still deferred, no publication. No new commission, repository write or architectural ratification by inspection.

## Drawbridge — integration sequencing, 13 December 2026

Lab concluded assessment after K4 consultation (lab commit 9ce9fd0d). Recommended B: RC9 decoupling/restoration without service adoption; then consumable Charter release, integrated baseline, direct consumption experiments. Consolidated dispatch delivered; dispatcher confirms incorporation into existing sessions. B is operational delivery direction; no separate architectural ratification inferred. Spec Kitty aggregates/distributes product; Core coordinates/tools; Charter independently establishes/consults governance; Open Packs supplies reusable intellectual assets. Integrated distribution does not imply mediation through Core.
Evidence: actual friction pin/sync, status importing ~170 Charter modules, duplicate meta.json readers, duplicated tier walks (#8190); no examined restoration PR blocked by absence of service. Charter composition/effective reads/inline bodies/enforcement/standalone startup landed on main but not in reported releases; divergence qualification outstanding. C1 intended authoritative consultation/discovery with Python read path removed, no permanent shadow/fallback; C2 establishment authority reconciles ADR-0084 and Core ledger, preserving supported upgrade obligations. ADR-0086 deployment discretion: local binary plausible, not universal contract. Pack bytes/distribution remain separate; released artefact candidate, no ratification. Mission reader kernel ownership candidate only; decide semantic responsibility before relocation. Events adoption independent. No new comparative research; concrete obstacles only. Sources: drawbridge-charter-sequencing-2026-12-13 (1).md, Navigator supplement and K5 consolidated dispatch.
Paw and Claw revised direction authorised by Captain: retire compensatory mechanisms unless compelling current guarantee; direct remediation may require prior removal of obstructive containment. Preserve negative findings and useful invariants. Public-interface verification should not require incidental direct imports. Historical measurement vs engineering budget; protective vs containment architecture and restorative engineering are candidate distinctions. No replacement bureaucracy. See Common Ground for evidence and limitations.

Captain explicitly ratifies Drawbridge disposition, 13 December 20:34 CET: conclude investigation, continue RC9 restoration and qualification without Charter service adoption as prerequisite; obtain a semi-stable release, progress Charter design in parallel, then coherent CLI integration and usable integrated product baseline, retire superseded mechanisms when responsibility actually transfers. Only afterwards explore direct Charter consumption versus mediated/coordinated arrangements; no comparative experiment, further research programme or packaging redesign prerequisite. Spec Kitty is principal aggregation/distribution product (convenient single installation); Core operational coordinator/tooling, Charter independently useful governance capability; distribution unity does not require interaction centralisation. Deployer retains deployment discretion, no mandatory Core mediation. Concrete implementation obstacles may warrant bounded inquiry. Events integration remains independent and deferred. Release qualification/publication authority unchanged; no freeze or tag authorised by this decision. Next joint discussion #762 D.1/P-1 Principle and Paradigm; independent identity and embedded expression coexist as candidate, not ratified representation.

Dispatcher update: Stream C owns product status-to-Charter decoupling; chain not yet removed. Mission reader parked until #8162/#8188, ownership unresolved. Pack-pin recommendation pending. #8190 shared tier walk and #8182/8193 ready but not landed at report.

## Release scope and independent lifetimes — 14 December 2026

Captain endorsed correction to K5/K4 convergence steer: bounded RC9 obligations do not prohibit ordinary integration of qualified contributions before candidate selection. Actual queue accumulated completed work while #8183/#8188 required further remediation; resumed landing reported (#8235 landed, other reviews progressing). Eligible discretionary contributions are not mandatory prerequisites; select exact baseline once mandatory work and readiness conditions satisfied; later main evolution does not redefine candidate. Candidate transferable principle: freeze obligations, not opportunities; a restriction governing one undertaking should not unnecessarily constrain independently progressing undertakings. Scope follows threatened guarantee, not enclosing arrangement. Experiential evidence, not universal ratified invariant. K5 SISMAIL prepared for Captain relay requesting inclusion in existing Wayfinder dispatcher steer, no new programme or gate; delivery not verified.

Mission record domain semantics do not belong in kernel; generic access/decoding may be reusable there. Defer relocation, preserve landed #8213 status-to-Charter disentanglement. K4 reports #8177 Option A confirmation via Wayfinder #47; continuity semantics unresolved and Events integration deferred, distinct decisions. Charter overlapping landers incident: #737 landed without HIGH review fixes, #765 repaired regression; explicit non-overlapping allocations and handover recommended, no new infrastructure. #765 incomplete graph semantic assessment referred to K4; subsequent report #765/766/767 landed including K4 attribution ruling, exact contract not independently inspected.

## 14 December — Direction check and integration agenda

Evidence: Wayfinder draft [#49](https://github.com/spec-kitty/wayfinder/pull/49), docs/research/direction-check-2026-12-14.md; supplied PDF, 72h ending 06:57Z, Core 4b9b2852379b, Charter b03865580a35, Wayfinder ec033e5; Charter triage Markdown (116 issues) and Core triage transmission (49 issues, 34 fully triaged, 15 awaiting rulings). Git-derived 125 Core/47 Charter PRs, no API merge-time verification; two briefed sub-readers, no builds/runs. Charter triage API read Core denied, some long issues skimmed; 5 label changes, 14 comments, no closures. Reports are evidence and recommendations, not ratifications. #49 draft green docs checks reported; local Architect landing pending.

Findings: no governance responsibility transferred, zero Core service calls; 77,521 Python Charter lines, 574 imports across 132 files (591/143 before). Most changes support direction: integrity/placement #8162/#8187/#8188/#8210, upgrade floor and retired migrations, containment removal #8212/#8215, #8213 status decoupling and #8196 harness isolation now reported landed; #8190 shared mechanics not semantic ownership. I-1 environmental context/applicability and enforcement demonstrated #749/#764; scoped authority #746 (live qualification previously outstanding), #755/#758 landed per report, generated Python client #716 exercised in CI. Core offering read-only behind charter.offering.api (#8063/#8195); Python activation optimisations useful now but outgoing. No examined change fundamentally reverses intended direction; mixed investment in legacy and latent ownership questions. Counts are observations, never quotas. Contract fragments: 60/25 breaking in pinned inspection vs dispatcher 61/26; 22/11 during window; preserve discrepancy. No named consumable baseline or owner/epic; three plans conflict, old #6/#69/#70 and cutover milestones. E7-D4/#719 retired proxy, shadow, per-operation switch; ADR-0086 deployer discretion, ADR-0084 authoritative Active Charter.

Captain directs K4 to own investigation review, Wayfinder and roadmap/domain refinement; K5 operational fire-fighting and realisation referrals. Captain wants Charter integration ASAP consistent with ratified Drawbridge: Legacy candidate qualification independent, no mandatory service adoption for RC9; preparation can proceed without blocking either undertaking. #8039 formal gate ratification recommended (not inferred from report); integration ownership/first consumer/baseline recommendations await Captain decision. No new comprehensive investigation.

Proposed roadmap: name undertaking and owner (K5 proposed), reconcile obsolete plans and epic; choose reproducible Core/service/contract/client/material baseline, not arbitrary rc.4 number; settle consequential breaking contract changes #127 worktree/fingerprint, M1 start/token naming, #130/#133/#724 rulings before applicable compatibility commitment #128; local-profile loopback/per-activation visibility assess actual guarantee, not automatically prerequisite. First coherent Core offering-read consumer via generated client, authoritative service, migrate callers and retire superseded path without shadow/fallback; next effective consultation with applicability/enforcement/considerations/provenance; establishment/activation authority ADR-0084 incl #452 when required. Combine consultation/establishment if separating would create competing authority. Do not equate connectivity with capability or historical parity with intended guarantees. Integrated baseline then direct consumption experiment; no new compatibility shims, no premature publication. #452 prerequisite only for increments needing project material; confirm actual first journey. Asset distribution separate; shared tier traversal, consumer selection and governance resolution distinct. Spec Kitty aggregates/distributes, Core coordinates, Charter independently useful, Events deferred.

Custodian handover proposed: Core #7908 silent eight-bullet truncation P0 recommendation, bounded fix now and integration acceptance guarantee; #7876 cross-Mission contamination P0 assessment, #7907 P1 provisional pending impact, #7927 harmful remedy, #7993/#8191/#8192/#8216/#8219 upgrade/doctor. #7964 default mandated design practice, #8018 active but unretrievable, #7911 reactivation provenance; prefer bounded correction or responsibility retirement. Charter #127/#452, schema/qualification as relevant; #765 option A explicit unknown attribution candidate, raw pack item read not effective read. No release scope expansion inferred. #8026 duplicate preserve regression, #7944 narrow; #7909/#7919 distinguish repo/project/checkout, #7827 lifecycle placement open; Sonar tokens operator. Tracker hygiene proposals: retire obsolete plan preserving children #45/#50/#127/#128/#130/#133/#15, integration epic #13/#452/#76/#73; #349 fixed, #696→197/#397→636, expired assess relevance, #151/#19 Open-Packs if verified, #217/#234 not prerequisites; preserve #725/#675/#676/#685 from expiry, #477 operator previously kept open. No tracker writes here.

### Next discussion — Charter domain and responsibilities

1. #762 D.1/P-1 Principle and Paradigm: already approved conceptual definitions; independent principle identity plus locally expressed principles candidate (not option 1 ratification); distinguish axioms, values, principles, Creeds; no compulsory extraction.

2. RS1–4/P2–3 intellectual relationships and composition: #720/#675/#676/#685 write/read consistency, suggestions and adoption, replacement vs specialisation, consumer-authored edges; no automatic normative inheritance.

3. D-C/#516 statement-level force, E3 editorial referrals (provenance, escalation duties, publication), #765 absent vs unknown vs known; #7908 fidelity, #7964 offering vs obligation.

4. Adoption/establishment, #452 project assets (authoring/scaffolding/registration/adoption distinct), #8190 tier precedence vs authority, V-A/V-C Values and Creeds (#725/#16); distinguish impact assessment from artefact attribution, no blanket ADR acceptance.

5. I-A interview after semantics clear; #518 glossary evaluation and #338–341 lifecycle guidance vs execution, D-M workflow kinds; Charter deterministic, actors judge suitability; Effects not necessarily Charter-owned.

6. D-A/W40 collaboration contracts and mapping separately, CB1–4 current-state admissibility and authority; #47 records Option A ratification, continuity and fourth rejection edge unresolved, Events independent. #7911 history vs current state.
Sequence is discussion agenda, not all integration prerequisites. Source #762 merged per dispatcher; actual package previously read. No new schema or authority ratified.

## Ratified roadmap / Operation First Contact — 14 December

Source: custodian-handover-2026-12-14.md, Wayfinder #49 direction check and #50 roadmap as reported. R1 Core #8039 release independence ratified; R2 Charter #768 commissioned now, K5 operational realisation and qualification, K4 intended architecture/collaboration semantics/domain refinement; R3 Core CLI first consumer, coherent authoritative offering reads #13/#73/#76; R4 reproducible contract/client/service/intellectual material baseline, exact selection/publication separate, no inherent rc.4 requirement; R5 distinguish intellectual ownership/provisioning/registration/selection/resolution, specific ownership open; R6 domain refinement concurrent, only consequential decisions precede increment. #127 deployment assumptions and #130/#133/#724 contract fragments before compatibility commitment; #452 later establishment, ownership open. No permanent shadow, competing authority or speculative integration framework. Events deferred. First Contact commission prepared for relay; no implementation or runner allocation confirmed. #7908 preserve complete or explicitly incomplete governance context at integration acceptance; #8018 offering seam, #7911 responsibility transfer rather than new Python machinery. Current integrity referrals handled by Legacy, not automatically RC9 scope. Captain retains publication authority.

## 14 December — Principle, Paradigm and Creed: conceptual agreement

Captain confirms Principle as first-class independently authorable, referenceable, composable and directly adoptable intellectual entity. Locally expressed principles remain legitimate; no compulsory extraction. Paradigms may compose principles and related intellectual material; directives, procedures, tactics and patterns may support or be informed by principles. Exact edge vocabulary, schema and activation mechanics remain open. Direct adherence to a principle does not automatically adopt every supporting practice. A Principle is a foundational proposition guiding reasoning and behaviour, expressing the philosophy underpinning practices, techniques and ideologies. Architect clarifies that Axiom is to be dropped as a distinct first-class Charter concept; retain foundational assumptions/beliefs in appropriate intellectual material, Creeds or principles without forcing semantic equivalence. Reconcile with the Sense-making meta model without deleting philosophical concepts from that model merely because Charter does not represent them independently. This supersedes earlier Axiom representation suggestions.

Captain endorses Creed expressing beliefs/tenets, values (including AMMERSE-based preferences) and principles adhered to. Distinguish Creed's intellectual orientation from Charter's established contextual operational governance. Organisation/repository/project scopes and inheritance/revision mechanics remain open. An establishment interview should elicit organisational context, values, restrictions, operational framework and principles, then assist discovery and composition rather than force artefact-by-artefact selection. Intelligent assistance is consumer-side; Charter deterministically records/resolves established information.

Worked example from Captain: organisation values flexibility and modularity; execution agent asked to apply a tactical bug fix may discover related patterns through established principles, propose bounded examination of similar failures and a more general correction, explain likely trade-offs and seek operator judgement where scope/authority warrants. A local fix may still be most suitable; generalisation is not inherently flexible. Attributed value-impact assessments support judgement, not automatic scoring or decision. New material can become discoverable without automatically becoming adopted or binding; distinguish discoverability, applicability, suitability, permissibility and obligation. No implicit approval or mandatory escalation for every alternative.

Captain explicitly adds that prescriptive governance is desirable in appropriate contexts: enforced checks, required stylesheets, adherence to application security guidelines. Principle-led discretion and concrete obligations coexist. Distinguish outcome constraints, prescribed means, defaults/recommendations and enforcement; scope restrictions to the guarantees they protect. A binding AppSec control or publication stylesheet is not optional simply because an actor identifies an alternative supporting the same principle. Exceptions require appropriate authority. Not a blanket anti-prescription or anti-enforcement architecture. Next discussion: relationship semantics and normative force; precise Creed representation, inheritance and assessment carriers remain open. No schema or implementation commissioned by this record.

## 14 December — Intellectual relationships, contextual governance and delegated decision authority

Captain ratifies the following conceptual boundary: Charter is an independently useful intellectual library and a means of representing, establishing, deterministically resolving and retrieving governance. It does not enforce how consuming actors use that governance; operational adherence, verification and enforcement are client-side responsibilities for now. This does not remove Charter's own access controls, integrity guarantees or authority over established governance records. Do not equate serving an enforcement expectation with executing enforcement. Architect explicitly directs prevention of organisational and Events responsibility leakage into Charter. A domain may express a requirement without owning its fulfilment. Charter can represent required reviews, guards, lifecycle guidance and verification expectations but does not allocate reviewers, administer organisational accountabilities, grant operational exceptions, route approvals, coordinate progression, execute checks or own operational event evidence. Distinguish governance establishment authority from operational decision authority and Charter's revision/provenance history from Events records of actual occurrences. References and consultation do not transfer information ownership; clients can independently consult other capabilities. Organisational authority, Events, Mission and higher-level coordination retain distinct intended responsibilities; event bus is transport, not domain authority. Preserve workspace/harness and wider cartography. Missing specialised capabilities may be realised manually or externally; do not absorb them into Charter as temporary convenience. Assess lifecycle declarations/guards/emits (#338–341), workflow artefacts, statement-level force, role references, activation, decision points and asset ownership against these boundaries; distinguish legitimate representation, ownership, incidental coupling and genuinely shared capabilities.

Distinguish three concerns: (1) intellectual relationships between artefacts (e.g. TDD supports empirical feedback); (2) contextual establishment and consultation (what informs or binds an actor under the established Charter); (3) organisational delegation (who may decide, act, deviate or authorise an exception). An actor supplies operational context/environment properties to enable deterministic filtering, including applicable/inapplicable/undetermined where appropriate. Declared circumstances are not self-granted authority: authoritative delegation is distinct from self-description. Authorial applicability advice, actor assessment of suitability, adopted scope and normative force must not collapse into one relation.

Captain's TDD counterexample: same intellectual material can be adopted as recommendation, default with authorised discretion, or mandatory prescribed practice. A competent actor with delegated latitude may omit TDD for a change when it adds cruft without benefit; an authority holder may deliberately prescribe TDD for all changes in an established scope, even when the actor judges it unsuitable, because reliable autonomous judgement cannot be assumed. Distinguish genuinely outside the established scope or impossible from merely unsuitable: seek clarification or exception when required; recognising an inferior decision does not confer authority to reverse it. Competence, trust, responsibility, accountability, permission and delegated discretion are distinct. Trust can inform delegation, but restrictions can also serve regulatory, integrity or coordination purposes. No trust score, competence taxonomy or compulsory escalation for routine delegated choices is decided.

### Separate organisational decision-making capability — prospective direction

Captain identifies a strong case for a separate system hosting organisational accountabilities, responsibilities, decision-making authority, delegation and operational frames, informing execution actors independently of Charter. This recovers the intended purpose of the failed Spaghetti SaaS environment (Captain's account: decision-making and delegation framework for organisations and teams), not a decision to resurrect its implementation. Distinct problem domain; exact bounded contexts, vocabulary, services, persistence and collaboration contracts remain open. No compulsory integration or immediate engineering commission. Charter may consume relevant authoritative context without owning organisational authority; clients can also consult the organisational capability directly.

### Concrete collaboration scenario — decision moment during a Mission

Captain identifies the existing Events ledger decision-point implementation as a promising tie-in (reported existing capability, not independently inspected in this discussion).

1. Actor registers Mission commencement in Events and consults Charter for established guidance using operational context.

2. Actor identifies a material tension between prescribed/default guidance and the task's circumstances, or a potentially beneficial alternative. It raises a decision moment with rationale and relevant governance/context references.

3. Actor consults organisational delegation: does this decision fall within its entrusted authority? If yes, decide, register the decision and proceed within scope; if not, escalate to the holder of the relevant accountability/decision authority and await the necessary decision before the affected action. A binding obligation requires an authorised exception, not merely an actor's preference.

4. Events records the decision and provenance; execution actor applies the decision and client/infrastructure handles any enforcement. Recording a decision is not itself granting authority, and recording a rationale is not approval. Preserve ordinary delegated execution without making every tactical choice a formal decision moment.

Candidate collaboration semantics: Mission concerns pursuit of objective; Charter what ought to inform/bind; organisational capability who is entrusted to decide/do what; Events what actually happened; execution actor/client performs work and applies governance. These are responsibilities, not mandated deployment topology or synchronous call chain. Organisational authority and event admissibility must not be conflated. Preserve Airlock concern: escalation requests should make decision, rationale, scope and consequences intelligible, not manufacture assent. Future discussion: delegation scopes, accountability versus decision authority, authority source and revision, exception scope/lifetime, proportionate decision recording and event contracts. Existing Events integration remains deferred; this scenario informs evolutionary architecture, not current Charter integration prerequisites.

### Higher-level coordination — problem-space recognition, 14 December

Captain identifies the missing perspective above individual undertakings: establishing and organising shared goals, programmes and initiatives; understanding their relationships, dependencies and competing priorities; commissioning undertakings, allocating responsibilities and maintaining oversight across repositories and teams. Objective precedes Mission; not every objective is already a commissioned undertaking. The concern exists for a solo operator with interrelated repositories and becomes more significant with ten collaborating people operating at comparable pace. Provisionally call it initiative/portfolio coordination (terminology not ratified). Distinguish deciding what to pursue and coordinating collective efforts from pursuing a particular objective (Mission), distributing authority/accountability (organisational domain), representing governance (Charter), and recording occurrences (Events); event bus transports information rather than owning objectives. Open questions: where goals/initiative relationships and commissioning decisions are maintained, how recursive undertakings relate to broader objectives, how oversight is derived and who can reprioritise or redirect work. Correlate with the existing domain map as an additional problem-space concern, not a prescribed service or fixed hierarchy. OCDD provides an organising approach through shared objectives, explicit collaboration contracts, contextual governance and delegated discretion. Coordination may be realised by people, working agreements, documentation, existing tools or future technical capabilities; no ecosystem component, new organisational method, data model, roadmap dependency or implementation is commissioned. Preserve the existing five-domain map and treat this as a conceptual extension pending future cartography reconciliation.

### Operation Cartographer's Compass — documentation commission prepared, 14 December

Architect requests new Wayfinder session with research, grounding and writing squad to reconcile today's conceptual decisions into canonical pages, glossary, collaboration views and editable rendered diagrams. Eight candidate illustrations: intellectual relationships (omit separate Charter Axiom), Creed/Charter, interview, emergent discovery, competence/discretion, contextual resolution, decision moment, extended domain correlation. Consolidate where useful. Include explicit negative responsibility boundaries and evidence-based referrals; separate decisions, hypotheses, observed implementation and suggestions. Commission and two supplementary steers prepared for Captain relay, not dispatched here. No new service, implementation, roadmap prerequisite or full archive export requested; targeted K6 recovery only for consequential missing sources. Preserve independent ongoing integration and Legacy undertakings.

## First Contact A–F — Captain's successor direction, 14 December

Source: first-contact-open-decisions-2026-12-14.md; runner traced Core b0b36ff5, built Charter b038655, ran against Open Packs fbc03a4. Existing offering API only three minor reads; 98 files import activation, direct pack scanning bypasses seam. Fresh default activation returned zero artefacts/empty skipped report vs Core 38 directives; pack revisions mutually incompatible. These challenge original increment, not the intended responsibility.

Captain explicitly rejects preserving as-is implementation: migrate intellectual content to Charter/Open Packs, equivalent offerings not identical structures/interfaces/activation or merge implementation. Open Packs releases/distributes independently. Aggregator pulls remaining CLI, packages/bundles released Charter service, spawns it and uses registration endpoints with Open Packs release locations; packs retrieved and stored locally for use. Core does not ship Open Packs. Foundational pack only registered by default; Core development registers internal, Python and other needed packs. Interfaces may change. This supersedes K5's conservative provisioning proposal.

K5 recommends A combined establish/consult, fresh journey first, existing project transition completes transfer; B separate successor integration branch, ordinary Legacy-compatible improvements may still land main; both pending explicit operator ratification. C reproducible development and integration baselines distinct from compatibility/publication commitment; consequential contract decisions before commitment, no rc number requirement. Explicit Captain direction governs C2/C3; release selection/registration contract details open. D project material: distinguish intellectual ownership/authorship, repository storage, provisioning, registration and establishment; preserve user-authored material, no permanent legacy engine. E distinguish fresh establishment from existing project transition; preserve intended intellectual investment, not absent-means-all or exact 38-directive output. F whole-artefact/mutability/sibling conflict semantics and reviewable per-branch governance guarantee require K4 advice; no historical algorithm or storage presumption. Ask K4 also about registration vs activation/selection, project pin authority, revision/provenance, consequential contract prerequisites #127/#130/#133/#724, and bounded migration of supported user material. Do not block fresh successor work on handover-only questions. #770 landed; #772 draft fixes retry timeout/write replay, actual body decoding, stalled-service probe (26/26 vs 22/26); same-session reviews not independent. Ambiguous write outcome neither success nor failure, no transport write retry, establish outcome before repeat. No publication or branch creation authorised by this record.

### 14 December — First Contact: equivalent offerings and established ways of working

K5 reports runner traced Core b0b36ff5, built Charter b038655, exercised Open Packs fbc03a4: offering API three minor reads not meaningful consumer seam; fresh default activation returned no artefacts versus Core 38 directives; pack revisions mutually incompatible. Reported evidence, not independently verified here. Captain corrects direction: equivalent offerings, not identical implementations. Retire historical governance implementation, migrate valuable intellectual material, not historical pack layouts/interfaces/activation/resolution algorithms. Core CLI coordinates and executes, consumes governance; Charter registers/retrieves offerings and establishes/resolves governance; Open Packs independently publishes releases; Spec Kitty aggregator obtains CLI, bundles/spawns released Charter and initiates registration from release locations, only foundational pack registered by default. Local retrieval/storage by Charter; Core no longer ships packs. Aggregator product composition, not domain owner. K5 recommends fresh-project establishment-and-consultation then existing-project transition, separate successor branch during Legacy qualification; branch strategy remains operational recommendation. Earlier offering-read-first assumption superseded as proposed increment by meaningful establishment+consultation, not a requirement to reproduce 38 directives. First Contact continues independently; Events deferred.

Architect confirms project-local collections use Pack concept, no distinct intellectual model by ownership or location. Repository-local authoring/review possible without external publication or separate release process. Distinguish ownership, authorship, storage, provision, registration, selection and establishment. Charter may offer authoring/validation without owning source material; Core facilitates as consumer, no duplicate governance engine.

Architect agrees definition: Charter is an established way of working pertaining to a particular organisational or operational context, made available as governance and guidance to actors undertaking work within that context. Packs offer intellectual material; Charters establish ways of working; actors put them into practice. Distinguish intellectual, normative, operational and historical concerns. Adherence, verification and enforcement client-side; organisational authority and operational event evidence outside Charter. Registration/availability not normative adoption. Foundational pack registration distinct from initial Charter establishment. Explicit selection, template adoption and interview-assisted establishment candidate realisations; template first journey Navigator recommendation, not ratified default. Preserve deliberate user choices and intellectual investment during transition, distinguish accidental defaults. Equivalent offerings distinct from equivalent deliberately established governance.

F1 composition: coherent artefacts, meaningful composition not historical field merging; RS1–4/P2–3 still open. F2 preserve reviewability, identifiable governance revisions, independent concurrent contexts, intelligible historical evidence; Git branch not fundamental concept; storage/authority/continuity mechanics open. C distinguish publish, register, select, establish, resolve and record consultation; revision adoption policy open, no automatic inference from availability. D concept settled, E foundation settled, F1 next, F2/C remaining semantics. Full Principle/Creed, interview, organisational service, Events, higher coordination not first-journey prerequisites. Dispatch prepared for relay to K5/dispatcher/Cartographer, not transmitted here. Parallax three sessions running as reported, baseline c390458e (#49/#50 merged), A/B independent first findings, C combined draft research PR and 11-issue triage recommendations, no tracker writes; Cartographer owns canonical edits.

## Decision B — single evolving product line

Captain's explicit decision B (14 December): reject separate long-lived successor integration branch. Release RC9 and progress to a sufficiently stable release first; then explicitly decide whether to incorporate Charter service. If adopted, commit to the direction rather than maintain parallel long-lived branches. This supersedes K5's earlier branch recommendation and any implication that commissioning preparation constitutes adoption. K5 recommends continuing independently useful Charter/Open Packs improvements and bounded consumer experiments, not accumulating a parallel Core implementation; ordinary short-lived contribution branches remain distinct. No new Legacy release prerequisite or publication approval.