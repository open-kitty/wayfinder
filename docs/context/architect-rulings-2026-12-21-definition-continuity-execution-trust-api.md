---
title: "Definition continuity, execution trust and API semantics: the Architect's rulings of 21 December 2026"
description: "Running work keeps its recorded definition; executable-asset trust and authority kept apart; partial resolution reported truthfully; shared HTTP conventions. Confirmed first-hand."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, rulings, definitions, executable-assets, trust, governance-resolution, http, api]
authors:
  - The Operator
  - K4::Navigator
related:
  - context/founding-sources
  - context/architect-commission-2026-12-21-wayfinder-reconciliation
  - context/architect-handover-2026-12-21-keystone-consolidated
  - plans/open-decisions
---

# Definition continuity, execution trust and API semantics: the Architect's rulings of 21 December 2026

> [!NOTE]
> **Source record.** "Wayfinder — Architectural reconciliation:
> definition continuity, execution trust and API semantics", dated 21
> December 2026, from "direct Operator/architectural deliberation with
> K4::Navigator" ([the Architect's delegate]). It supplements the
> [consolidated Keystone
> handover](./architect-handover-2026-12-21-keystone-consolidated.md).
>
> **How it reached Wayfinder.** The Operator supplied it to the Cloud
> Kitty Root Dispatcher's session (`session_019C2Tk4FVcpEaNNTZmcgAVV`)
> with the [commission of the same day](./architect-commission-2026-12-21-wayfinder-reconciliation.md).
> The Root Dispatcher relayed its text by session message to the session
> that made this record (`session_019C2Tk5ocvaE42HzYaVq9jL`, Spec Kitty Op
> `01MACWECNXWFMSRZ57HXSTW22M`). No hash of the original exists. The text
> below is the relayed text, inside a fenced block so that its headings
> and diagrams stay as written; between the fences, with one trailing
> newline, it hashes to SHA-256 `e9a1bbedbd50519052bfbc33078a33fba8cd5975d026ba52ee202c69b97c7494`.
>
> **Confirmation.** In the recording session on 21 December 2026, the
> Operator, who also holds the Architect role, answered a question
> asking whether sections 2 to 5 of this record are the Architect's
> direction, to be recorded as Decided and reconciled into the
> reference, with field names, diagrams and examples kept illustrative.
> The answer was "Yes, all §2–§5".
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2), for sections 2 to 5. Section 1 is reconciliation method; section
> 6 names questions that stay open; section 7 is references. The record
> accepts no decision record and ratifies no page. "The diagrams and
> concrete field names are K4 illustrations rather than prescribed
> interfaces." Not edited to track later decisions.
>
> **Where it is applied.** [Definition-driven
> execution](../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)
> (section 2); [executable
> assets](../architecture/logical-architecture.md#executable-assets-trust-and-authority)
> (section 3); [incomplete
> resolution](../architecture/logical-architecture.md#incomplete-resolution)
> (section 4); [shared interface
> conventions](../architecture/logical-architecture.md#shared-interface-conventions)
> (section 5 and the HTTP representation of section 4); the [open
> decisions](../plans/open-decisions.md) entries the record names.

<!-- rulings: begin -->
````markdown
# Wayfinder — Architectural reconciliation: definition continuity, execution trust and API semantics

Date: 21 December 2026
Source: direct Operator/architectural deliberation with K4::Navigator.
Standing: Operator-endorsed direction, supplied as a handover for reconciliation under Wayfinder ADR-0001. Not a claim that the repository already records these rulings as Accepted; not an implementation commission or a new release prerequisite.

## 1. Starting point and reconciliation method

Recover the current Wayfinder reference, including the consolidated Keystone material from [#123](https://github.com/open-kitty/wayfinder/pull/123), the Clockwork and Event Horizon records, ADR-0007 and ADR-0008, and [the open-decisions register](https://github.com/open-kitty/wayfinder/blob/main/docs/plans/open-decisions.md). Check their current revisions before editing. The handover below supplements rather than replaces those records.

Consolidate the current direction in the domain descriptions and cross-cutting architectural guidance. Qualify superseded ADR statements with dated pointers; preserve their original historical context. Retain the distinction between intended architecture, incumbent behaviour, and consciously transitional arrangements. Do not equate merge, publication, implementation, or qualification with architectural acceptance.

The Operator's previous dispositions remain in force: a pack is a pack; dependency-chain specificity rather than provenance or organisational tiers; authors may protect material (locked, extension-only, overridable); explicit pack identity and dependency version; availability is not adoption; activation-specific governance; contextual applicability; consumer-controlled adoption, often automatic; no fallback resolver or substitute governance in Core.

## 2. In-flight executable definitions

**Agreed:** an underway undertaking ordinarily continues under the executable definition and referenced lifecycle revisions recorded when established. Adoption of updated governance or availability of new definitions does not silently replace those recorded execution semantics.

An authorised decision may deliberately move existing work onto a different executable definition if operational integrity, legitimate existing outcomes, relevant obligations and revision provenance can be preserved. Historical facts and decisions are not rewritten to pretend that the undertaking always used the new definition. New undertakings may use the newly adopted revision.

The principle applies to both the undertaking definition and referenced work-package lifecycle definitions. Live applicable guidance and recorded execution semantics are distinct.

```mermaid
flowchart TD
  A[Recorded definition and referenced lifecycles] --> B[Running undertaking]
  C[New governance or definition revision] --> D[Adoption policy]
  D --> E[New undertakings]
  D --> F[Current applicable guidance]
  F --> B
  D -. does not silently replace .-> A
  G[Authorised definition change] --> H{Operational integrity preserved?}
  H -->|Yes| I[Deliberate revision change; historical facts retained]
  H -->|Not established| J[Retain existing definition or refer decision]
  I --> B
```

**Rationale:** repeatable interpretation and continuity are valuable; permanently prohibiting deliberate adaptation is unnecessary.

**Deferred:** mechanisms, compatibility mapping, representation and implementation of a definition change. Do not introduce a generic migration framework, salvage automation, or additional release prerequisite. This is separate from transitional upgrade safety and salvage in Saving Grace.

## 3. Executable assets: trust and authority

**Agreed:** reusable executable assets are legitimate pack material. Registration, adoption, trust, authorisation and actual execution are conceptually distinct: one does not intrinsically confer the next.

- Open Packs or other authors provide material, including executable assets.
- Charter establishes applicable governance, exposes requirements and provides authored definitions; this does not confer authority to execute an asset.
- Operational coordination determines which action or check is needed given applicable definitions and governance.
- Execution authority is established in the consuming context. Appropriate instruments invoke capabilities within their granted permissions and isolation.
- Explicit and standing authorisation are legitimate. Trust may be scoped to an author/source, pack, revision or asset as appropriate; these are possible arrangements, not four mandatory policy engines.
- Reuse established environment permission, security and isolation mechanisms where adequate. Do not prescribe a universal runner, runtime/language, bespoke sandbox, or compulsory dependency on Core or Charter.
- If a required guard cannot execute, truthfully distinguish unavailable, unauthorised, failed and passed; apply established consequences or refer to an authorised actor. No false assertion that the check passed. Discretionary guidance may have different consequences.
- The prospective organisational domain may later support delegated authority and organisational trust policies. It is not a prerequisite for the above.

```mermaid
flowchart TD
  P[Pack authors and executable assets] --> C[Charter: established guidance and definitions]
  C --> O[Coordination: determines required capability]
  A[Consuming context: execution authority] --> X[Execution instrument]
  O --> X
  X --> R[Actual outcome or reason execution unavailable]
  R --> O
  R --> E[Events: record applicable facts]
```

**Operator addition — Open Packs publishing direction:** aim to include cryptographic hash checksums of shipped scripts in their asset descriptions and a per-pack SBOM as part of each pack release. Associate both with the released pack identity/revision.

Checksums verify correspondence to expected bytes, not safety or authorisation. An SBOM describes included components/dependencies, not a safety certification. K4 favours standard mechanisms (e.g. SHA-256, CycloneDX or SPDX) and existing release tooling; exact algorithms, descriptor fields, formats, scope and automation are realisation choices, not separate architectural mandates. Inspect existing metadata and release capabilities before proposing additions. This is a publishing direction for our own Open Packs, not compulsory registration/adoption criteria for third-party packs; do not introduce built-in/organisation/personal pack semantics or a central trust service.

Relevant prior material: Charter ADR-0054, ADR-0077 and ADR-0089; Charter #157 and #815; Wayfinder open decision on trust of executable pack assets.

## 4. Incomplete governance resolution

**Agreed:** when meaningful partial resolution is possible, return available material and explicitly report partial success, unresolved material and reasons insofar as known. Distinguish:
- no applicable governance (complete result, possibly empty);
- established provider unavailable;
- incomplete resolution;
- complete resolution;
- outright failure to produce a meaningful result.

Charter owns truthful resolution. Consumers determine sufficiency in the intended operation under established obligations and legitimate authority. Do not present material whose applicability depends on unresolved precedence/overrides as definitively applicable. Do not report adherence where required information could not be obtained.

No substitute governance, fallback resolver, or additional release prerequisite. This qualifies KD13 and the incomplete-governance decision, without reversing the explicitly transitional Core #8334/Saving Grace FR-017 behaviour for 4.0: continuation under report is not evidence of adherence.

### HTTP representation (agreed direction)

Use HTTP 200 for a successfully produced meaningful resolution result, with an explicit mandatory machine-readable completeness/outcome and structured unresolved reasons. Use appropriate HTTP 4xx/5xx for an actual request failure or inability to produce a meaningful result. Names below are illustrative; recover existing contract vocabulary first.

```json
{
  "activationId": "project-alpha",
  "resolutionStatus": "PARTIAL",
  "guidance": [
    {"id": "procedure:review-code", "source": "foundation@2.1.0"}
  ],
  "unresolved": [
    {"packId": "java-engineering", "version": "1.4.0", "code": "PACK_UNAVAILABLE"}
  ]
}
```

| Example outcome | HTTP status | Domain result |
|---|---|---|
| Fully resolved | 200 | Complete |
| Meaningful partial result | 200 | Partial, with diagnostics |
| No applicable guidance | 200 | Complete, empty result |
| Requested activation not found | 404 | Not found |
| Temporary service failure preventing meaningful result | 503 | Unavailable |
| Unexpected internal failure | 500 | Failed |

206 is intended for range requests under RFC 9110 §15.3.7, not semantic partial success. 207 Multi-Status derives from WebDAV RFC 4918 §13 for multiple resource outcomes, not the preferred design here.

## 5. Cross-cutting architectural API guidance

The Operator endorsed a preference for shared HTTP conventions across the ecosystem.

- Use standard semantics of HTTP methods, status codes, headers and content negotiation. Distinguish transport success from domain outcome. See [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html).
- Prefer resource-oriented REST interfaces. Facilitate discovery of related resources and available interactions through documented links or equivalent hypermedia where useful; do not require consumers to infer unrelated URIs from server implementation details. Use stable resource identities and standard link relations when suitable.
- Prefer consistent, machine-readable error/problem descriptions inspired by [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html). Typical fields: type, title, status, detail, instance when useful, contextual extensions. Use application/problem+json for conformant standalone HTTP error responses. Embedded structured diagnostics in successful partial responses are domain information, not contradictory top-level HTTP errors.
- Publish accurate collaboration contracts; do not prescribe a new central registry.
- Separate API read/presentation endpoints from underlying business services and data access. Multiple endpoints may delegate to the same domain/business service. Endpoint topology need not mirror storage or imply duplicated implementations.
- Other transports, including potential MCP interfaces and native clients, retain independent utility. Preserve domain semantics when adapting interfaces.
- Apply these preferences proportionately. Recover existing vocabulary and tooling. No mandatory common library, central error/discovery service, compulsory hypermedia framework, uniform URI grammar, or retrospective redesign of working APIs.

## 6. Open questions and sequencing

The rulings above should be reconciled now. Do not wait for or infer answers to the remaining questions:

- Accountability and acceptance authority: identify accountable party, authority and relevant disposition without mandatory separation or new organisational machinery. Defaults and delegation still to be discussed.
- Recursive coordination, generic execution and technical selection: coordinate with Clockwork and Crossroads.
- Reconciliation events and progression conflicts: distinguish record consistency from lifecycle legality and decision authority; existing interim risk disposition is not the final design.
- Open Reach (MCP and knowledge accessibility): separate undertaking.
- Keystone residues such as release identity/proof, unresolved ADR reconciliation, and any remaining pack relationship/adoption questions should be checked against already-landed decisions before being escalated.

No new implementation or 4.0.0 release gates are implied. Crossroads' new research must assess potential implications for 4.0 separately, not silently convert prior deferred work into a gate. See the accompanying Crossroads/SG handover.

## 7. References

- [Wayfinder #123](https://github.com/open-kitty/wayfinder/pull/123): consolidated Keystone direction
- [Wayfinder #124](https://github.com/open-kitty/wayfinder/pull/124): separate Common Ground research catalogue
- [Open decisions](https://github.com/open-kitty/wayfinder/blob/main/docs/plans/open-decisions.md)
- [Recorded-definition continuity](https://github.com/open-kitty/wayfinder/blob/main/docs/plans/open-decisions.md#whether-work-in-flight-keeps-its-definition)
- [Executable asset trust](https://github.com/open-kitty/wayfinder/blob/main/docs/plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted)
- [Incomplete governance](https://github.com/open-kitty/wayfinder/blob/main/docs/plans/open-decisions.md#governance-that-is-incomplete-or-cannot-be-read)
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html), [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)

The source of the new rulings is the Operator's direct agreement in the K4 design discussions on 21 December. The diagrams and concrete field names are K4 illustrations rather than prescribed interfaces.
````
<!-- rulings: end -->
