---
title: Questions for the Architect on the domain architecture
description: The questions the domain architecture pages raise for the Architect, with what was assumed meanwhile, the responses of 2026-12-07 and the questions of 2026-12-08.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, domain-architecture, open-questions]
audience:
  - profile: architect
    guidance_text: Each question says what depends on it and what the pages assumed in the meantime. Recommendations are marked and are not your preferences.
  - profile: kitty-maintainer
    guidance_text: These are undecided. Do not build on an assumption listed here as if it were settled.
related:
  - research
  - architecture/domain
  - research/cartography/reconciliation
  - plans/open-decisions
  - plans/design-sessions
  - context/architect-direction-2026-12-07-operation-cartography
  - research/untangled-kitty/untangled-kitty-reconciliation
---

# Questions for the Architect on the domain architecture

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> answered questions are stated on the domain pages, and open ones are in the
> [worklist](../../plans/open-decisions.md). Only this note, the frontmatter
> and link targets have changed, and the pages it links to have been rewritten
> since.

The questions that preparing the [domain pages](../../architecture/domain/README.md) raised and could
not settle. Each says what the pages assumed in the meantime, so that a
different answer shows what to change.

*View: domain decomposition.*

> [!NOTE]
> The numbering `DA-01` onwards is local to this material. It is separate
> from the open decisions (`D-`), the rulings (`C-`), the agenda (`C1` to
> `C8`) and the composition questions (`CQ-`);
> [plans](../../plans/README.md#open-questions) says how the lists relate.
> Nothing here is answered on the Architect's behalf. Where a line begins
> **Leaning**, it is the preparing agent's recommendation and nothing more.
>
> **Responses.** On 7 December 2026 the Architect responded to all
> twenty-one questions
> ([response](../../context/architect-response-2026-12-07-cartography-and-independent-lives.md#2-responses-to-outstanding-questions)).
> Each response is given under its question, in the response's words, with
> advisers' designations replaced by neutral phrases in square brackets. The
> response says of itself that it "includes [adviser] interpretations and
> research direction. It does not constitute blanket ratification of the
> candidate domain architecture." Several responses leave the matter open or
> send it to research; the domain pages are not yet revised to follow them.

## Structure and naming

### DA-01 Domain or subdomain

Ruling C-22 says "Use subdomain consistently" for a subdivision of
collaborative work coordination. The handover says "organisational domain"
and "Charter domain", and "domain breakdown". Is the handover's wording a
change to C-22, or shorthand?

*Assumed meanwhile:* the handover's names are used as names, the set is called
"domains", and the earlier pages keep "subdomain".
**Leaning:** keep C-22 and treat "Organisational domain" and "Charter domain"
as proper names.

**Response, 7 December 2026:** Retain the distinction between domain and subdomain. The current use of “domain” in the handover is not sufficient evidence that C-22 has been superseded. No terminology migration is commissioned.

### DA-02 Strategic and operational coordination and Work coordination

Do strategic and operational coordination together replace the candidate
subdomain Work coordination, or does Work coordination remain and strategic
coordination stand beside it?

*Assumed meanwhile:* the two together cover and extend it; the proposal's
table is left as supplied.

**Response, 7 December 2026:** Strategic and operational coordination are explicitly distinct concerns. They collectively cover and extend the earlier Work coordination concern. Whether this warrants replacing the earlier decomposition remains open.

### DA-03 Where Objective sits

The proposal placed Objective under Work definition. The handover places
"Establishing and revising Goals and Objectives" with strategic coordination.
Does Objective move?

*Assumed meanwhile:* yes; strategic coordination establishes it and
operational coordination pursues it.

**Response, 7 December 2026:** Objective belongs conceptually with strategic intent and coordination. Operational coordination consumes objectives in the context of committed undertakings. This does not yet settle semantic ownership or persistence.

### DA-04 The Charter domain, Work definition and Governance

Is the Charter domain the earlier Work definition and Governance subdomains
taken together, with Objective moved to strategic coordination and authority
and delegation moved to the organisational domain? And where does
"permissions", a concern of Governance in the proposal, go, given that
decision authority and technical permission are to be kept apart?

*Assumed meanwhile:* yes to the first; "permissions" is left unplaced.

**Response, 7 December 2026:** Charter concerns applicable ways of working, including governance requirements. Organisational authority determines who is entitled to make particular decisions. Distinguish decision authority, delegated responsibility and technical access permissions. Their precise allocation remains open.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading, not a further response):* partly supported. Organisation supplies authority and context; Charter supplies ways of working and selection support; coordination and execution apply them ([Charter domain](../../architecture/domain/charter-domain.md#boundaries)). "Technical permission does not confer legitimate authority." Still open: where the allocation of technical permissions belongs, and who owns value declarations.

*Bearing of the [debrief of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md) (a reading):* the organisational domain does not "establish technical access permissions", and "technical permission … do[es] not independently confer legitimate decision authority". Permissions are now excluded from that domain explicitly; which domain, if any, establishes them is still open.

### DA-05 The organisational domain and the deferred capability

The brief of 2026-12-01 said not to "design the future organisational
intelligence capability", and the roadmap defers it. Is the organisational
domain the problem-space concern which that capability would one day serve?
How far should the domain be elaborated now?

*Assumed meanwhile:* the concern is described and no capability is designed.
No representation, entity or store is proposed.

**Response, 7 December 2026:** The organisational domain describes concerns that a future organisational intelligence capability could serve. Do not equate the domain with that capability or commission its implementation.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* partly supported. The organisational domain is explored only as far as Charter's boundaries need; broader organisational semantics come after consolidation and operational coordination. What the minimum organisational semantics are stays open.

*Bearing of the [debrief of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md) (direction, quoted):* "The domain does not require a dedicated organisational management service." "The initial capability should be proportionate to the needs of governed collaboration. Broader organisational intelligence, personnel management and organisational design remain outside the present scope."

*Reading (this page):* this largely settles the question. What a proportionate first capability includes is open.

### DA-06 Classifying the domains

The proposal classifies its subdomains as Core, Supporting or Generic
capability. The handover classifies nothing. Are classifications wanted for
strategic coordination, the organisational domain and the Charter domain?

*Assumed meanwhile:* none is proposed. The ways of working say
classifications are proposals and are not to be forced.

**Response, 7 December 2026:** Defer Core/Supporting classifications until the capability and interaction studies provide sufficient context.

*Direction, 9 December 2026 ([debrief](../../context/architect-direction-2026-12-09-organisational-domain.md)):* the organisational and accountability domain is a **supporting domain**: it "enables governed collaboration but does not constitute the primary differentiating capability of the Kitty ecosystem". The other domains are not yet classified; the response of 7 December still applies to them.

## Intent and commitment

### DA-07 What measurable means

"Measurability need not imply numerical measurement. A verifiable condition or
capability may constitute a measurable target." The handover calls this "a
design interpretation to preserve for discussion". Is it confirmed? If so, is
"verifiable" the better word in the definition of Objective?

*Assumed meanwhile:* the interpretation is used in the examples and marked as
an interpretation in the glossary.

**Response, 7 December 2026:** The [adviser]'s interpretation remains that measurable need not mean numerical. An objective should permit meaningful assessment of achievement. Retain the distinction between measurable and verifiable for further discussion; no glossary ratification.

### DA-08 Commissioning, assignment and who commits

Four connected points:

1. Is the commitment made *in* strategic coordination, or by an authority
   holder, with strategic coordination only preparing the choice?
2. Can a Mission be commissioned with no strategic coordination at all, as
   when someone simply decides to do a small piece of work?
3. The hypothesis is that "commitment to an undertaking can exist before
   responsibility for its execution is assigned". Is assignment then an act of
   operational coordination, of the organisational domain, or of both at
   different grains (a standing allocation and an assignment within one
   undertaking)?
4. Must a Mission's Objective be stated anywhere, or is it enough that there
   is one?

*Assumed meanwhile:* commissioning is drawn as an output of strategic
coordination that rests on authority located by the organisational domain;
assignment appears in operational coordination and collaborative execution
with the line between them undrawn.

**Response, 7 December 2026:** A Mission comes into existence through commitment to an objective. Commissioning, allocation and acceptance of work are candidate distinct acts. Do not assume that a dedicated strategic coordination system must participate. Investigate authority and assignment semantics in the follow-up research.

*Current position, after the direction of 11 December 2026:* the
committed pursuit is now called an Undertaking, so the response's "A Mission
comes into existence through commitment" is read of the Undertaking; a
Mission is one name for how an Undertaking may be coordinated. The direction
supports the response on point 2: an Undertaking needs no particular
coordinating actor or system. Points 1, 3 and 4 stay open. The act that
establishes an Undertaking is carried by UK-04 and UK-58 under
[Undertaking identity](../untangled-kitty/untangled-kitty-reconciliation.md#undertaking-identity); who answers for it by
UK-57 under [accountability and authority](../untangled-kitty/untangled-kitty-reconciliation.md#accountability-and-authority).
The Architect's decision of 11 December adds that "Authorised actors
determine whether to amend an existing Undertaking or establish another";
who they are stays with this question and UK-57. This question is not
replaced.

### DA-09 Mission type, Mission definition and the founding wording

The glossary has carried two open points. First, how "Mission type" and
"Mission definition" relate. Second, the founding wording of Mission, "an
intent pursued under an applicable Mission definition", against the confirmed
wording. Does the confirmation of 7 December, that a Mission exists "through
commitment", settle the second?

*Assumed meanwhile:* the glossary gives the wording of 7 December and still
records both points as open.

**Response, 7 December 2026:** Mission type describes a reusable recipe or approach. A Mission is a committed undertaking. The precise relationship between Mission type, Mission definition and applicable Charter revisions remains open.

*Current position, after the direction of 11 December 2026:* Mission
Types are reusable coordination knowledge, not prerequisites, and the
committed pursuit is the Undertaking. The response's "A Mission is a
committed undertaking" is read in that light: Mission now names a
coordination arrangement. How Mission Type, Mission definition and
applicable Charter revisions relate stays open, carried with this question
by UK-05 under
[arrangement semantics](../untangled-kitty/untangled-kitty-reconciliation.md#arrangement-semantics-mission-and-governed-operation).

### DA-10 Who assesses fulfilment

Fulfilment is "a property of the undertaking relative to its objective and
applicable acceptance conditions". "Coordination of fulfilment" is
operational; "Evaluating broader achievement" is strategic. Who judges that a
Mission fulfilled its Objective? Is that judgement a fact that follows from
stated conditions, or an authorised decision someone must make? May it be made
long after the Mission's lifecycle has ended?

*Assumed meanwhile:* the catalogue marks the fulfilment assessment as
uncertain in both producer and kind.

**Response, 7 December 2026:** Lifecycle termination, undertaking fulfilment and broader objective achievement are distinct. Their assessments may occur at different times. Fulfilment may involve mechanical evaluation, authorised judgement, or both. Investigate the relevant responsibilities and guarantees.

*Current position, after the direction of 11 December 2026:* fulfilment
belongs to the Undertaking and is distinct from the ending of any
arrangement or lifecycle, as the response says. Who establishes it stays
open. UK-14 is the same question, under
[accountability and authority](../untangled-kitty/untangled-kitty-reconciliation.md#accountability-and-authority).

### DA-11 Value realisation

The correlation groups the Chain of Accountability's Rollout and Follow-up as
"Value realisation", which is not one of the domains. Three points:

1. Where do rollout, follow-up and the observation of realised effects
   belong: in strategic coordination, in Missions of their own, or in a
   concern not yet named?
2. Who produces "realised effects" as information for strategic coordination?
3. Are the chain's three relationships (Accountable for, Influences, Impacted
   by) the organisational domain's own vocabulary, or one illustration among
   others, like RACI and RAPID?

*Assumed meanwhile:* rollout and follow-up are left unplaced; "a Mission may
concern … rollout, follow-up, or evaluation" is taken to mean they can be the
subject of ordinary Missions.

**Response, 7 December 2026:** Rollout and follow-up are legitimate concerns in the Chain of Accountability. They may motivate undertakings of their own. Do not introduce a Value Realisation domain merely because these concerns lack an exclusive home in the current decomposition.

## Collaboration

### DA-12 Binding roles to role holders

Charter holds "Roles as requested by reusable work definitions". The
organisational domain says who holds a role. Operational coordination
coordinates assignments. When a Mission's step asks for a role, where is it
settled who fills it for this undertaking?

*Assumed meanwhile:* not settled; each of the three pages says what it does
not do.

**Response, 7 December 2026:** Distinguish standing organisational responsibility, allocation of work within an undertaking, and acceptance of that work by a participant. Investigate how these cooperate rather than assigning all three to a single domain.

*Bearing of the [debrief of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md) (a reading):* "Charter expresses applicable expectations and required kinds of authority. The organisational domain establishes who holds that authority and within which limits." Role holders belong to the organisational domain; how a role requested by a definition is bound to one is still open.

*Current position, after the direction of 11 December 2026:* the direction
distinguishes responsibility, accountability, allocation, participation,
decision authority and actual attempts, as the response asks, and does not
assume a single responsible individual for all work. How a role requested
by a definition is bound to a holder is still open, with UK-29 and UK-64
under [allocation and participation](../untangled-kitty/untangled-kitty-reconciliation.md#allocation-and-participation).

### DA-13 What the dashed lines mean

The picture draws the lines from the organisational and Charter domains to
strategic coordination solid, and those to operational coordination dashed.
The handover's Mermaid diagram draws all four alike. Is a difference intended,
for example that authority and guidance reach operational coordination mainly
through what is commissioned?

*Assumed meanwhile:* the recreated diagram keeps the dashes and gives all four
lines the handover's labels.

**Response, 7 December 2026:** Do not derive normative dependency, transport or synchronisation semantics from dashed lines in an exploratory diagram. The intended relationship semantics require elaboration.

### DA-14 Requests for information

The handover distinguishes five kinds of exchange: a request to perform work,
a request for a decision, an authorised decision, a fact and a notification.
Asking what guidance applies, or asking for a resource, is none of these, and
neither is the answer. Should a sixth kind be recognised, or are these read as
requests for work? Also: is an attention request from operational awareness
ever a request for a decision?

*Assumed meanwhile:* the catalogue marks those rows as fitting none of the
five, and treats an attention request as a notification.

**Response, 7 December 2026:** Requests for information and their responses are legitimate interactions. Investigate queries, commands, events, notifications and responses explicitly. An attention request need not be a request for a decision.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* substantially supported for Charter. Its candidate commands, queries and responses, events and notifications, and the line between requests for attention and requests for decisions, are on [Charter's collaboration contracts](./charter-collaboration.md). The catalogue rows that fit none of the five kinds are not yet reworked.

## Pages and the canvas

### DA-15 Relocating the existing pages

The handover's illustrative structure has `decomposition.md` and
`domain-language.md` inside `architecture/domain/`. Both exist one level up
and are linked from many pages and from source records. Should they move, and
should the earlier decomposition page become a historical record with the hub
as the current view?

*Assumed meanwhile:* nothing is moved, so that published links keep working.
The earlier page keeps the ten candidate subdomains and points to the hub.
**Leaning:** decide after DA-02 to DA-04, since they determine what the
current decomposition is.

**Response, 7 December 2026:** Retain existing document locations and links for now. Reconsider organisation following semantic reconciliation.

### DA-16 The canvas and operational coordination

The Mission Coordination canvas was drawn before strategic and operational
coordination were distinguished. Is its boundary that of operational
coordination, or narrower? Connected to it: the proposal gives Operational
awareness the concern "intervention". Does awareness only show where
intervention may be needed, with the intervention itself an authorised
decision made elsewhere?

*Assumed meanwhile:* the canvas is unchanged; awareness shows and does not
intervene.

**Response, 7 December 2026:** Do not equate the existing Mission Coordination canvas with the entire operational coordination concern without further assessment. Distinguish observation, signalling, intervention authority and execution of interventions.

*Current position, after the direction of 11 December 2026:* the question
now covers every coordination arrangement, not Missions alone. UK-03 asks it
that way, under
[domain placement and boundaries](../untangled-kitty/untangled-kitty-reconciliation.md#domain-placement-and-boundaries),
which leaves it to a capability assessment rather than deciding it first.

## Raised by the clarification of 7 December 2026

The Architect's
[clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md)
came after `DA-01` to `DA-16` were written. It answers none of them directly.
It does bear on how they are approached: a domain needs no component of its
own, so DA-05 and DA-11 are about concerns and not about things to build.

### DA-17 The two meanings of Guard

Until 7 December Wayfinder's glossary defined a guard as "A condition a
transition requires, defined by Charter and evaluated against evidence." The clarification defines
it as "A governing mechanism that evaluates signals against established
conditions and enforces a prescribed consequence", "not restricted to Mission
lifecycle transitions". Three points:

1. Is the earlier meaning one case of the later, with nothing withdrawn?
2. Does "defined by Charter" hold for every guard, including one an
   organisation realises wholly outside any Charter content, such as branch
   protection it configured by hand?
3. Where is a guard *enforced* when it is not on a lifecycle transition? The
   clarification says not to infer separate components for measurement,
   signalling, governance, enforcement and execution.

*Assumed meanwhile:* the glossary gives the later meaning as Guard and keeps
the earlier wording as a separate entry for the transition case. That
arrangement assumes yes to the first point and can be undone. The second and
third are left unplaced.

**Response, 7 December 2026:** The earlier transition-guard meaning is a special case of the broader guard concept. Guards need not operate on lifecycle transitions, and Charter need not own every guard. Distinguish applicable governance, signal evaluation, enforcement and execution.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* points 1 and 2 supported; point 3 partly. The commission separates the subject of guidance, the intended guarantee, the evidence provider, the enforcement mechanism, the responsible authority and the actor exercising judgement ([external controls](../../architecture/domain/charter-domain.md#external-controls)). Where a particular non-transition guard is enforced is a question for each realisation, not for the domain.

### DA-18 Where signposts and signals belong

1. A signpost is "a contextual reference". Is providing signposts a concern of
   the Charter domain (contextual resolution), of work context, or of
   operational awareness?
2. Are signal, fact, observation and evidence one notion seen from different
   sides, or distinct? If a signal that a guard evaluates is evidence, the
   existing statement that outcomes are evidence and not authority would apply
   to signals too.

*Assumed meanwhile:* signposts are unplaced; any domain may originate a
signal; the catalogue's "fact" is treated as the closest kind to a signal,
and no page says they are the same.

**Response, 7 December 2026:** Signposts direct attention towards potentially relevant knowledge or resources. Signals indicate occurrences or observed conditions. Facts, observations, evidence and signals should not be treated as interchangeable merely for modelling convenience.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* point 2 answered by the response; point 1 partly. Operational selection of applicable Charter material during work is one source of signposts. That is a proposed interpretation; no direction places signposts.

### DA-19 Which perspective first

The clarification names four perspectives for later correlation: a capability
map, EventStorming-style flows, behavioural influence, and systems thinking
with causal relationship diagrams. Which, if any, should be taken up first,
and in what form? The systems-thinking source describes no diagram notation
in its text, so a causal diagram would need one chosen.

*Assumed meanwhile:* the pages are prepared for all four and none is
produced. **Leaning:** the capability map first, since its seed already
exists and it tests most directly whether anything needs building at all.

**Response, 7 December 2026:** Exercise the complementary architectural perspectives against a focused execution-coordination research vertical. Do not begin with an exhaustive ecosystem-wide capability map.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* overtaken in practice. The perspectives are now six, and the emphasis moved to Charter, then consolidation and operational coordination, then broader organisation ([perspectives](./perspectives.md)). Whether the Charter elaboration is now the vertical the response asked for is an inference, not stated.

### DA-20 Failure and uncertainty in the interactions

The clarification asks for "failure and uncertainty semantics" for each
cross-domain interaction. Across the eight
[principal interactions](./interaction-semantics.md), what is stated says
what a failure is or is not: a declined proposal is not a cancelled Mission,
a failed verification is not an infrastructure failure, a Mission can end
unfulfilled. What happens next (who is told, who may proceed, who decides) is
stated for almost none of them. The page lists thirteen such gaps, among
them: a commissioned undertaking that cannot be taken up; guidance that
cannot be resolved or conflicts; a referral that no authority holder answers;
an attention request nobody heeds; something the work needs that is
unavailable. Which of these does the Architect want settled as semantics now,
and which left to whoever realises the interaction?

*Assumed meanwhile:* each gap is recorded as not stated in any source, and
none is filled.

**Response, 7 December 2026:** Prioritise failure and uncertainty semantics corresponding to observed operational difficulties. In particular, unavailable resources, work acceptance, dependency settlement, integration, evidence applicability and recovery.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* partly supported for the three gaps that concern Charter: governance revised under work in flight, guidance that conflicts or cannot be resolved, and guidance that binds versus guidance that advises. They are elaborated as candidates on [Charter's collaboration contracts](./charter-collaboration.md). The other gaps are untouched.

### DA-21 Assessing realisations

The [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md) page
lists seed capabilities and an illustrative assessment. It judges nothing
adequate, because adequacy is the Architect's to judge. Three points:

1. Against what is adequacy judged: the listed expectations, a scenario, or
   judgement case by case? What counts as showing "the inadequacy of simpler
   alternatives"?
2. Is a capability assessed once for the ecosystem, or per scope (a
   repository, a team, an organisation)? Most realisations cited are
   Wayfinder's own practice. How much does that show?
3. Are the seed capabilities the right grain for a capability map, and does
   the map need capabilities that no single domain holds, such as guarding or
   value realisation?
4. The clarification asks for seven aspects "for each capability and
   cross-domain interaction". They are set out per interaction only. For a
   capability the page gives its purpose and candidate realisations; inputs
   and outputs, provenance, authority, guarantees, failure semantics and
   retained autonomy are not established per capability. Is that wanted, and
   at what grain?

*Assumed meanwhile:* no row is called adequate or missing; Wayfinder's
practice is cited as one small realisation; the grain follows each domain
page's responsibilities; the other six aspects are left unestablished for
capabilities and none is invented.

**Response, 7 December 2026:** Adequacy is relative to an intended contribution, its consumers, applicable guarantees and operational context. Assess realisations against these needs rather than implementation completeness. Do not populate exhaustive capability matrices without evidence.

*Bearing of the [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md) (a reading):* points 1 and 2 supported. Realisations are assessed per capability and relevant boundary, against the seven [evolutionary alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives), and the existing Charter service is now correlated with the domain model ([existing Charter correlation](./capabilities-and-realisations.md#existing-charter-correlation)). Grain and the threshold of evidence stay open.

## Raised by the commission of 8 December 2026

The [commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md)
asks for explicit decisions, proposed interpretations and unresolved
questions. These are the questions its pages raise that need the Architect's
judgement. Each page keeps its own fuller list; these are the consequential
ones. Where a page proposes a reconciliation, it is marked there and is not an
answer.

### DA-22 Selection, activation and their cardinality

The direction separates a Charter (ways of working selected from an offering)
from its activation in a context. The service does both in one write and
keeps one Active Charter per project. Must a selected Charter be identifiable
apart from its activation, who may select it, and is activation per project
or per narrower context?

*Set out on:* [Charter domain](../../architecture/domain/charter-domain.md#offering-selection-and-activation),
[glossary](../../context/glossary.md#where-definitions-disagree).
*Assumed meanwhile:* selection and activation are distinct acts; the
service's activation is one realisation of activation; cardinality is open.

### DA-23 Revision applicability under work in flight

The direction of 1 December says governance is live. The composition scenario
S6 keeps guidance as adopted until a human adopts the revision. The service
inherits live unless a pin is held, and pins were reported not honoured. The
commission says revision selection is a governance concern, with no universal
pinning or immediate adoption. Is "live" the default, with the revision in
force chosen by governance?

*Set out on:* [Charter domain](../../architecture/domain/charter-domain.md#evolution-and-applicability),
[scenario 10](./charter-scenarios.md).
*Assumed meanwhile:* the proposed reconciliation on the Charter domain page.
Existing decision [D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter) is related.

### DA-24 Does Charter determine enforcement?

The Charter domain page excluded "whether work complies". The direction says
the Active Charter determines ways of working and the type and level of
enforcement. Does Charter *express* expected adherence and enforcement while
others observe conduct and enforce, and who chooses among the candidate
enforcement responses for a given deviation?

*Set out on:* [Charter domain](../../architecture/domain/charter-domain.md#proportionate-enforcement),
[collaboration contracts](./charter-collaboration.md).
*Assumed meanwhile:* Charter expresses; others observe, judge and enforce.

### DA-25 Values, scores and who declares them

How a signed preference on [-1, 1], the service's 100-point creed budget and
an artefact impact score relate; whether effects may be added; how neutral
and unknown differ; and who may declare organisational, project and profile
values and creeds.

*Set out on:* [Charter domain](../../architecture/domain/charter-domain.md#values-and-creeds),
[glossary](../../context/glossary.md#values-and-creeds).
*Assumed meanwhile:* numbers are inputs to decision support; no number
decides or authorises. Ownership is open.

### DA-26 Exclusivity, and values against obligations

The direction asks for exclusive relationships between offering elements; the
service holds that "a paradigm is not an exclusion rule". Can exclusivity be
hard, or only contextual and advisory? Is "a value-based preference never
displaces a mandatory obligation" an intended principle?

*Set out on:* [Charter domain](../../architecture/domain/charter-domain.md#values-and-creeds),
[scenario 12](./charter-scenarios.md).
*Assumed meanwhile:* binding governance prevails over preference; exclusivity
is contextual.

### DA-27 Waiving obligations and recording deviations

Who may waive an obligation a Charter expresses, where that is recorded, and
where a practice's adherence level belongs: in the offering, the selected
Charter or an activation? May a consumer decline or override offering content
with a recorded reason?

*Set out on:* [scenarios 3 and 6](./charter-scenarios.md),
[collaboration contracts](./charter-collaboration.md).
*Assumed meanwhile:* open. The Charter investigation reports that the
doctrine "lacks a severity scale, a severity–remediation split and a named
authority to accept deviations" (loading summary only).

### DA-28 Continuity of authorisation

What does an authorisation attach to: a revision identifier, content, or
something else? Under what conditions does it survive a non-material
transformation? The record of 8 December keeps SHA authorisation in force
pending an explicit policy change and says tree equality alone is
insufficient; the reason is not recorded.

*Set out on:* [scenario 11](./charter-scenarios.md),
[glossary](../../context/glossary.md#research-vocabulary).
*Assumed meanwhile:* Wayfinder takes no position; the qualification function's recorded position (SHA authorisation, pending an explicit policy change) is noted, not ratified.

### DA-29 Guarantees provided outside Charter

How a Charter says that a practice is met by a guarantee provided elsewhere
(infrastructure, independent review, another system), and how existing
guarantees are assessed before application-level mechanisms are proposed.

*Set out on:* [Charter domain](../../architecture/domain/charter-domain.md#external-controls),
[scenario 8](./charter-scenarios.md).
*Assumed meanwhile:* the six-way distinction of the commission; no carrier
exists in the service today.

### DA-30 The perspectives and where they are exercised

Is existing capability realisation assessment a peer perspective, as the
commission lists it, or the use made of the others' synthesis, as the
archive's diagram of 7 December draws it? Does the Charter elaboration
replace or follow the execution-coordination vertical of DA-19? Which
notation should causal diagrams use?

*Set out on:* [perspectives](./perspectives.md).
*Assumed meanwhile:* a peer perspective; the question of the vertical is
open; the candidate causal models use plain flowcharts.

### DA-31 Evolutionary assessment in practice

What counts as a relevant architectural boundary for assessing the seven
alternatives; what history and which subsystems count as longitudinal and
stable evidence; whether the proposed meanings of confirmation, novelty and
status-quo bias are those intended; whether "CLI plus modulith" remains a
candidate target or only a historical framing; and whether the handbook's
three views should grow to the seven distinctions, given
[ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md).

*Set out on:* [architectural approach and evolutionary assessment](../../handbook/evolutionary-assessment.md).
*Assumed meanwhile:* the earlier sequences are historical reasoning and
possible strategies, not a target topology.

### DA-32 Research evidence to settle

What evidence should settle the Charter urgency question, and was the bypass
concern one of the two revised U0 findings? Is Excavation a separate body,
and was it carried out? Should "corrective accumulation" and Compensatory
Complexity Accumulation be one term?

*Set out on:* [research programme](../../plans/research-programme.md#charter-urgency-an-evidence-question).
*Assumed meanwhile:* both urgency assessments stand side by side; no
remediation is initiated here.

*Updated 2026-12-09, with the [Crime Scene dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md):*
the bypass concern was one of the Charter stream's two U0 flags, revised after
review to U2 at evidence level E4 (14 of about 243 merges bypassed the check,
2 ended red, none since 13 November). Both assessments therefore concern the
same object, on different bases. Which urgency to act on remains the
operator's decision; the synthesis lists it among its open decisions. The
dossier treats Excavation as a separate investigation whose report is still
unavailable. The other parts of this question stand.

### DA-33 The illustrative examples

The sources give no non-software example of proportionate enforcement or of a
value scale. The scenarios page supplies illustrative ones, marked as
proposed. Are they faithful enough to keep?

*Set out on:* [Charter scenarios](./charter-scenarios.md).
*Assumed meanwhile:* kept, marked "illustrative, proposed here".

## Raised by the commission of 11 December 2026

The Architect's
[Operation Untangled Kitty commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
and the [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
of the same day introduce Undertaking and make Mission and Governed
Operation names for recognisable coordination arrangements. The questions
they raise are numbered `UK-01` onwards and kept on the
[Untangled Kitty reconciliation](../untangled-kitty/untangled-kitty-reconciliation.md#questions-for-the-architect), grouped
into decision topics with their alternatives and consequences. They are not
copied here and no `DA-` number is given to them. Where one continues a
question above, the question above says so: DA-08
([Undertaking identity](../untangled-kitty/untangled-kitty-reconciliation.md#undertaking-identity)), DA-09
([arrangement semantics](../untangled-kitty/untangled-kitty-reconciliation.md#arrangement-semantics-mission-and-governed-operation)),
DA-10 ([accountability and authority](../untangled-kitty/untangled-kitty-reconciliation.md#accountability-and-authority)),
DA-12 ([allocation and participation](../untangled-kitty/untangled-kitty-reconciliation.md#allocation-and-participation))
and DA-16 ([domain placement and boundaries](../untangled-kitty/untangled-kitty-reconciliation.md#domain-placement-and-boundaries)).

The Architect's
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
of 11 December 2026 decided what an Undertaking is, so UK-53 and UK-54 are
sufficiently resolved. It keeps the remaining decision topics as an
[architectural worklist](../untangled-kitty/untangled-kitty-reconciliation.md#architectural-worklist),
explored independently of other work and not a blocker to a capability
assessment.

The acceptance material those questions were first asked without is now
held: the
[desiderata, invariants, journeys and acceptance criteria](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
supplied by the Architect on 11 December 2026 as "agreed design direction
and candidate criteria, not blanket ratification of implementation
consequences". It answers
[UK-12](../untangled-kitty/untangled-kitty-reconciliation.md#uk-12-material-not-received) and
refines several decision topics without closing them. Its desiderata are
numbered `D-01` to `D-27`. They are a different list from the open
decisions `D-01` to `D-16` named below.

Operation Hidden Treasure, commissioned the same day
([commission](../../context/architect-direction-2026-12-11-hidden-treasure.md)),
reviewed these pages and assessed the existing ecosystem against them. It
adds no `DA-` or `UK-` number. What it returns to the worklist is on its
[architectural feedback](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-feedback.md):
proposed refinements, the open topics its evidence narrows, the decisions
that remain the Architect's, and the questions it judges unnecessary. It is
research evidence and recommendation; nothing in it is ratified.

## What is not asked here

Existing open decisions that these pages touch are not restated as new
questions: [D-06](../../plans/open-decisions.md#left-to-solution-design),
[D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter),
[D-08](../../plans/open-decisions.md#left-to-solution-design),
[D-12](../../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001),
[D-13](../../plans/open-decisions.md#settled-earlier) and
[D-15](../../plans/open-decisions.md#left-to-solution-design).
The composition questions stay in the
[composition material](../../plans/charter-composition/questions-and-approaches.md).
