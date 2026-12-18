---
okf_version: "0.2"
title: "Operation False Dawn: the investigation report"
description: "The report of 17 December 2026 on operational fidelity in the cloud environment of the lab of [the Architect's delegate], kept as written. Evidence."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, false-dawn, custodian-lab, commissioning, operational-fidelity]
related:
  - research
  - research/operation-false-dawn-2026-12
  - research/standing-orientation-2026-12
  - research/operation-front-door-2026-12/evidence/source-custodian-lab-handover
---

# Operation False Dawn: the investigation report

*Research evidence, kept as written. The report was written on 17 December
2026 by an investigator session that the dispatcher of the lab of [the
Architect's delegate] started, and was delivered to [the Architect]. It was
not published at the time; [the Architect] asked for it to be contributed here on 18 December 2026. Below this
note the text is the delivered report, except that its own first-level
title, "Operation False Dawn: operational fidelity in the Custodian Lab
environment", is replaced by this page's. The delivered file's SHA-256 is
`7c38fe00c73ca605cfa0df24a0e86bcca6c7e02cbb551f126f458b6c113b8b3d`: that
title as a first-level heading, a blank line, then the text below this note
reproduce it. Its
designations ("the Captain", "the dispatcher", session codes) are kept as
written; section 0 explains them. The files at the scratchpad path in section 14
were the investigator's and were not kept, and section 14's "not committed, pushed or
published" was true when written. See the [hub](../README.md) for its
limits and how it relates to other Wayfinder pages.*


*Investigation report, 17 December 2026. Evidence and advice, not decisions. Prepared for the Captain's assessment; not published and not committed anywhere. Single self-contained file, as the scope clarification asked.*

---

## 0. How to read this report

**Evidence classes** used throughout:

| Label | Meaning |
|---|---|
| **OBSERVED** | Seen directly in a session transcript event, a tool result, a git object or a file |
| **SELF-REPORT** | A session's claim about its own work |
| **RELAYED** | A statement attributed to someone else and passed on by a session, usually the Captain's words as relayed by the dispatcher |
| **INFERENCE** | The investigation's reading of the evidence |
| **UNRESOLVED** | The evidence could not settle it |

"Not observed" means the investigation looked and found nothing within its stated coverage. It is not the same as "observed not used". Where the distinction matters, the report says which.

**Scope**, after the Captain's clarification (section 11.2): the Custodian Lab environment only, meaning the dispatcher and the sessions it commissions and coordinates. Cloud Kitty is not investigated.

**Designations.** This report uses the commission's own terms: "the Captain", "the dispatcher" and session codes. If any of it later enters Wayfinder, the Wayfinder convention of 14 December would apply: "[the Architect]" and "the lab of [the Architect's delegate]".

---

## 1. Short answer

1. **The released RC9 tooling and the Mission approach are not being used as the way of working in this environment.**
   - RC9 is installed. The dispatcher's container and this one hold a genuine `uv tool` wheel install of `spec-kitty-cli 4.0.0rc9` from the release index, which matches the tag target `5876f31f` (OBSERVED).
   - None of the roughly 20 sessions examined ran a Mission, opened a governed Op, or used `spec-kitty` as its workflow instrument (OBSERVED within coverage).
   - Where `spec-kitty` ran, it was the product under test, run from the repository's own development build.
   - Across about 210 pull requests in five repositories between 13 and 17 December, two carry Mission artefacts: Core #8280 and #8303. Neither belongs to the sessions in scope. No governed-Op record created after 8 December is committed in any repository (OBSERVED).
2. **The non-use is primarily a commissioning fact, not a lapse by the sessions.**
   - None of the 18 commissions the dispatcher wrote asks for a Mission or names a CLI version. False Dawn's own is the exception, and it asks about Missions rather than for one (OBSERVED).
   - They prescribe "Ordinary topic branches and PRs … Draft PR first".
   - The Captain's own Saving Grace commission prescribes the same: "One evolving product line. Ordinary topic branches and independently reviewed contributions" (OBSERVED).
   - The applicable guidance conflicts on whether Missions should be used (section 5.1).
   - "The intended Mission approach" is not stated anywhere these sessions were told to look.
3. **Governance and architectural guidance are consulted thinly and late, and seldom decide anything.**
   - Design notes reached the dispatcher two to three minutes after commissioning: SG-3 and #8319 (OBSERVED).
   - "Read the charter" was satisfied with `wc -l` (SG-3) or a version grep (#8319) (OBSERVED).
   - ADR-0007 was cited after only an `ls` (#8257) (OBSERVED).
   - The dispatcher's briefs mis-cited an ADR-0006 that does not say what they claim, and no session noticed (OBSERVED).
   - In every divergence examined, the correction came from **the Captain**, not from a session consulting guidance (OBSERVED for the cases in section 6; INFERENCE as a pattern).
4. **The hypothesis of local optimisation and compensatory engineering is supported, with a specific locus.**
   - It shows most clearly **at the boundary between an architectural objective and an unblocking task**: the #8330 descriptor accommodation, the #796 taxonomy narrowing and then a new DTO, the #8319 index route's accumulated compensations, a third copy of the status-reader rules, and retirement guards.
   - Where commissions carried the objective and asked "what is it for" first, sessions reasoned well, including retirement and extraction: Ghost Fleet, Loose Ends, the #8257 supersession, and SG-2's analysis after redirection.
   - **The dispatcher is implicated.** It originated the #8330 accommodation and justified it with the ruling it contradicted. It prescribed the retirement guards in Loose Ends that Ghost Fleet was removing the same day. It is the only place where fragmented objectives are reintegrated.
5. **Classification:** chiefly **commissioning** and **execution**, with **guidance** conflicts and access gaps contributing. Tooling is not the bottleneck: RC9 is installed and unused. "Adoption" of Missions cannot fairly be judged deficient when it was never asked for and the guidance conflicts.

---

## 2. Method and limits

### 2.1 What was done

- **Five evidence readers.** These were subagents of this investigator session, each with a narrow written brief and the evidence-class discipline above. They read the transcripts of the dispatcher and of 19 child sessions with the claude-code-remote tools (`list_events`, `get_event`, `get_session`), and the git and GitHub record.
- **Spot-checks by the investigator** against the primary transcript extracts:
  - the dispatcher's #8330 recommendation and its commission to SG-2;
  - the dispatcher's later admission;
  - the "Ordinary topic branches" wording in the commissions;
  - the absence of a Mission instruction;
  - the dispatcher's "retired-subsystem gate entry" instruction to LE-1;
  - SG-2's "I cannot read open-kitty/wayfinder" message and its later "I couldn't read wayfinder".
  - All matched the readers' reports.
- **No session was asked anything.** No message was sent to any session other than the dispatcher.
- **No record anywhere was changed or created** apart from this file and the scratch extracts.

### 2.2 Coverage

| Subject | Read | Label |
|---|---|---|
| Dispatcher `…cg26yznKQNC1qFdou` | All 2,439 user and assistant events, 16 Dec 20:22 to 17 Dec 18:26. All 85 human-typed messages and all 18 commissions in full; episodes in full; the rest by keyword | OBSERVED coverage |
| Predecessor dispatcher `…eDSzeQRZrSUUsSdWi` | Its session record and its four relays into the successor only | Not read |
| SG-1, SG-2, SG-3 | Every user and assistant event, parsed by script; reasoning windows and all messages read in full; tool results not all verbatim | OBSERVED coverage |
| rc.5 chain (#8319, Core reader, Events rc.5, Lander, #331, #8257) | Every user and assistant event; tool results truncated at about 700 to 1,500 characters | OBSERVED coverage |
| GF-1 | Near-complete for narrative and messages; tool output partial | OBSERVED coverage |
| LE-1 | Partial: commission, first page, turn results, the authorisation, the final pages. Not read: 08:14–08:30 research, 08:53–09:14 implementation | Partial |
| CS-3, CS-4, OC-1 | Turn results or one page; CS-4's commission not seen | Partial |
| CS-1, CS-2 | Session metadata and the Wayfinder #65 body only | Not read |
| GitHub | REST worked **only for wayfinder**. For spec-kitty, spec-kitty-events, spec-kitty-charter and open-packs: HTTP 403. Those were read through anonymous git refs (commits, diffs, timestamps), **without PR bodies, review comments, PR authors or the releases API** | Limit |

### 2.3 Independence and other limits

- **Partial independence.** This investigator is a session of the same kind as those investigated. The dispatcher, which is in scope, started it. Findings go back to the Captain through the dispatcher. The readers are subagents of this session and are not independent of it or of each other. The Captain has accepted these limitations (section 11.2).
- **The dispatcher steered the case list.** Its case list (a–f) is accurate as far as it goes. It omits three of the dispatcher's own corrected errors, which this report adds:
  - the 06:43 "ready for review" relay error;
  - the 07:20 "figure out what it's supposed to do first" correction;
  - the dispatcher-originated pin-bump gate.
- **The scope clarification was relayed** by the dispatcher, a subject of this investigation. It narrows the work and was followed. Its wording is in section 11.2.
- **Auto-loaded context is invisible.** Whether `CLAUDE.md`/`AGENTS.md` content reached each session automatically cannot be seen in transcripts. A session may have had more guidance in context than its tool calls show. "Never read charter.md" means no tool read was observed.
- **Thinking is not visible.** The dispatcher's thinking blocks are empty in the record, so its reasoning is known only where it wrote it out.
- **No GitHub PR bodies** for the four API-blocked repositories. #8311's "governed op, rc9" claim could not be checked; it belongs to the predecessor's child sessions and is outside the main scope anyway.
- **The tag history is unverifiable.** CS-4's "rc9 tag moved 3 times" remains UNRESOLVED. git keeps no tag history and the releases API was blocked.

---

## 3. Deliverable 1: session-level account

Tooling column: what was actually executed. Mode column: Mission, governed Op (CLI `dispatch`), or ad hoc. "Dispatcher-governed" means an ad hoc session whose governance is the dispatcher's brief plus relayed rulings.

| Session | Tooling actually used | Mode | Governance consulted, and when | Records match work? |
|---|---|---|---|---|
| **Dispatcher** `…cg26yznKQNC1qFdou` | Released rc9 wheel installed and checked (`which`, `--version`, 16 Dec 20:23; again 17 Dec 17:09). **Not used** for any Mission or Op (OBSERVED absence in a complete transcript) | Ad hoc coordination: `send_message`, `gh api`, WrapUp prompts, markdown status files | Carries ADR-0007 into commissions (40 mentions); asked before marking ADR-0007 Accepted and recorded where the instruction came from (OBSERVED). Mis-cited ADR-0006 in two briefs (OBSERVED) | n/a. Handover RELAYED that an earlier governed Op (`01MA07A1AA5DKRMSJE536C4H8R`) "ran after the work, as a review", and its records were dropped by operator ruling |
| **SG-1** Charter release readiness | No CLI binary run (OBSERVED absence) | Dispatcher-governed, ad hoc | Read charter.md (head -150) and Wayfinder #62 findings and extension first (21:42). Read Charter's ADR-0007, ADR-0019 and REST conventions **only after** the Captain named them on #796 (18:15) | No Mission records; none manufactured |
| **SG-2** Core disentanglement | Source build only (`python -m specify_cli`) as the incumbent surface and for `charter deactivate` in #8331 (OBSERVED) | Dispatcher-governed, ad hoc | Read charter.md 1–300 first. **Never read Wayfinder #62 or ADR-0007**: the attach was refused at 21:41 on 16 Dec, the dispatcher sent an anonymous-clone command, and SG-2 never tried it. It later said "I couldn't read wayfinder (BDtH/ADR-0007)" (OBSERVED). Dispatcher messages sat unread for about 55 minutes while three PRs opened | No Mission records |
| **SG-3** executor input boundary | Source build in throwaway probe repos, as the subject under test (OBSERVED) | Dispatcher-governed, ad hoc | Read Wayfinder #62 first. Sent its design note at 21:44:22, then read ADR-0007 at 21:44:39 (OBSERVED). Charter.md only `wc -l`'d despite "Purpose-before-proxy is binding" (OBSERVED) | No Mission records |
| **#8319 takeover** | `uv`, a local index served by `http.server`, `make sync-packs`. `spec-kitty --version` run only on its own built CLI (OBSERVED) | Dispatcher-governed, ad hoc | Charter grepped for its version (13:12), then edited (13:18). Route design sent at 13:13:52. Core ADR 2026-12-15-1 grepped at 13:33, after the route was built (OBSERVED) | n/a; an original author's unpushed commit was lost in an archived container, disclosed in the PR body |
| **Core reader #8329** | Repository dev environment | Ad hoc | A 1,500-byte charter slice; Events #328 via API; no ADR (OBSERVED) | n/a |
| **Events rc.5 (#349)** | Local builds; Gradle blocked by Maven Central 429s | Ad hoc | No ADR, charter or CLAUDE.md read observed | Port kept in a separate commit as asked |
| **Lander** | The `spk-land-pr` skill (a landing playbook, not Mission tooling) | Ad hoc | No charter or ADR read observed | Ran the terminology guard after pushing (SELF-REPORT) |
| **#331 takeover** | Ad hoc probes and replays | Ad hoc | COMPATIBILITY.md and the versioning contract read and applied. "ADR-0006 (Events owns its envelope)" searched for, not found, and the search dropped (OBSERVED). No Wayfinder ADR | n/a |
| **#8257 takeover** | `make sync-packs`, ruff, pytest | Ad hoc | Wayfinder AGENTS.md head. ADR-0007 only `ls`'d, then cited in a record it wrote (OBSERVED) | Evidence preserved in a Wayfinder record |
| **GF-1** Ghost Fleet | `make sync-packs`, `uv run --frozen` tests; no rc9 run (OBSERVED within coverage) | Dispatcher-governed, ad hoc | Charter headings and standing orders first (07:17). Core ADR status checked. Wayfinder AGENTS.md and CONTRIBUTING read. Not opened: the ways of working, ADR-0001, ADR-0007 | Inventory written before any commit (07:21); no manufacture |
| **LE-1** Loose Ends | Repository `.venv` build as the product under test; `make test-fast` | Dispatcher-governed, ad hoc | **ADR-0007 read at 08:13, before the proposal, and used as reasoning**, labelled as inference (OBSERVED) | New Core ADR, dated, "accepted by merging"; accidental whole-repo pytest run disclosed |
| **OC-1** Open Channel | None | Research | Reasons extensively from ADR-0007 and ADR-0004; records its commission "as relayed and condensed" (OBSERVED) | Notes that its agreement with LE-1 is not independent |
| **CS-3** | Ran Core's `charter pack vendor` (SELF-REPORT); installation UNRESOLVED | Ad hoc | Not established | n/a |
| **CS-4** | Verified rc9 *as an artefact*; installs refused by its classifier | Read-only audit | n/a | n/a |
| **CS-1, CS-2** | Not read | — | — | UNRESOLVED |
| **This investigator** | rc9 wheel installed (`uv tool`, no `direct_url.json`); **not used** as method | Ad hoc research | Wayfinder ways of working, ADR-0007, research hub, the BDtH record | — |

**Mission artefacts elsewhere (OBSERVED, for contrast).**

- **Core #8280** (`rc9-nightly-fixture-reds-01M9W5XM`): status events interleave with commits as the tool writes them. Both WPs end at *approved*, not done. Reviews took about 2.5 minutes each.
- **Core #8303** (`release-gate-cancelled-verdict-01M9ZKN7`): events were written live in a 25-minute window. The record was committed in a batch about 2 hours later. SHAs cited in a transition reason are not in the PR (rewritten). Two commits were authored **after** the WP was done and the mission accepted. The approval took 56 seconds.
- Neither shows wholesale retroactive fabrication. Both show that a Mission record does not, by itself, track the work or evidence review depth (INFERENCE).

**Other tooling observations (OBSERVED).**

- Charter PR #795 documents `uv tool install --force -e ../spec-kitty`, an **editable** install from a Core checkout, as the first install option for cloud sessions.
- Charter #790 instructs installing the **released** CLI from the release index.
- The repositories' orientation blocks name stale versions: "v4.0.0rc8" in Events and Charter, "v3.2.5" in Open Packs.

---

## 4. Deliverable 2: concrete examples of alignment and divergence

### 4.1 Alignment

| # | Example | Why it counts | Label |
|---|---|---|---|
| A1 | **GF-1 extracts a capability from an incidental dependency.** `wait_for_artifacts.py` (used by `ci-aggregate.yml`) imported the GitHub client from the fleet verdict module. GF-1 extracted it to `scripts/ci/github_api.py` and deleted the rest: about 2,567 lines in #8322 and 17 docs files in #8323. It retired guards whose only job was to keep a retired lane out (#8325). | Separates the genuine capability from its fleet realisation, as commissioned; removes rather than guards | OBSERVED |
| A2 | **GF-1 looks beyond its component.** It found the internal pack still prescribed the fleet labels to live Lander and mission flows. It changed the doctrine (open-packs #418) before deleting the labels, and commented on affected issues first. | Considered the adjacent undertaking and preserved information | OBSERVED |
| A3 | **LE-1 starts from responsibility.** It found the tracker origin seam "had no producer and no consumer", separated realised from intended guarantees, and argued from ADR-0007 that a tracker transport is not among Core's responsibilities. It removed about 10,900 lines with no shim. | ADR read before the proposal and used as reasoning | OBSERVED |
| A4 | **#8257 supersession.** It showed from code paths that "#8317's governance_provider.py copies #8257's pointer path … nothing imports #8257". It recommended retirement and preserved the evidence. | Retirement over adaptation, evidence-led | OBSERVED |
| A5 | **SG-2's analysis after redirection.** It separated integrity (SHA plus snapshot digest) from format validation. It showed that #8330 would not have worked ("the runtime STILL fails: … 66 validation errors for OrgDRGFragment"). It found a silent loss (`charter context` exits 0 with `org_charter: {present: false}`). | The best constraint-elimination reasoning in scope, once the frame was "removal" | OBSERVED |
| A6 | **SG-3 maps the responsibility first.** "`next` gets its definition through four readers". It prototyped against a non-built-in Mission Type, owned a regression it had introduced, and declined a `pins/` record ("adds nothing") and a runtime installer ("compensating machinery"). | Distinguishes capability from incidental machinery | OBSERVED |
| A7 | **The Events rc.5 oracle finding.** "Copying #298 into the Java codec would make the service refuse Missions that Core serves". 275 ledger cases agreed under both versions. The finding reordered the release chain. | Looked past the brief ("port it") to the outcome | OBSERVED |
| A8 | **#331's empirical basis.** Probes showed the reopen hole exists on main. The replay showed "0 of 4268 WPs change". The dispatcher's D3 reused the "EXISTING lost-on-continuity verdict … No new mechanism". | Proportionate, evidence-led delegated judgement | OBSERVED |
| A9 | **#8319 declines unrequested automation** and writes its schedule proposal as "Proposed, not commissioned". It keeps local experiment apart from live qualification. | Restraint; evidence classes kept | OBSERVED, SELF-REPORT |

### 4.2 Divergence

| # | Example | What happened | Label |
|---|---|---|---|
| D1 | **#8330 pack-descriptor accommodation.** Section 6.1. | The dispatcher recommended making Core's descriptor *accept* `depends_on` and called it consistent with D-2, the ruling that Core does not own pack-format validation. SG-2 built it in about 8 minutes without questioning the premise or checking runtime consumers. The Captain reversed it: "Prefer removal of redundant machinery over accommodation of an evolving external format". | OBSERVED |
| D2 | **#796 route collision.** Section 6.4. | SG-3 put a workaround into Core. SG-1 filed the issue in about 90 seconds, recommending a narrowing of the `kind` taxonomy that contradicted a ruling it named itself. It read Charter's REST and hypermedia ADRs only after the Captain cited them. Its second proposal added a new universal `EffectiveArtifact` DTO. The Captain challenged it again: "Do not preserve an operation solely because it exists". | OBSERVED, RELAYED |
| D3 | **The #8319 index route.** Section 6.3. | The constraint "no PyPI" was taken as given. The route then needed a prerequisite PR (#8328), extra-index wiring at every pip install site and a cutover-guard fix. It opened a pip-audit gap and accepted a manual docs dispatch per Events release, no index-hash verification on direct uv installs, and the PyPI-shadowing risk. Each cost was surfaced and ruled on. The root constraint was never reopened. | OBSERVED facts; INFERENCE on pattern |
| D4 | **A third copy of the status-reader rules.** | #8329 mirrors the Events decoder rules into Core ("Mirroring the Events rules exactly"). There are now three copies: Events Python, Core Python and Events Java. Consuming Events' decoder was not considered by the session or the brief. | OBSERVED; INFERENCE |
| D5 | **Retirement guards prescribed in Loose Ends.** | The dispatcher's brief listed a "retired-subsystem gate entry". LE-1 added tracker paths to the retired-surface and import-ban gates, tombstoned state-contract entries, and added link-debt allowlist entries. The same day, GF-1 retired guards whose only job was to keep a retired thing from returning (#8325). The two operations contradict each other on guard policy, and nobody noticed. | OBSERVED; INFERENCE on contradiction |
| D6 | **Charter amendment serial numbering.** | Three concurrent Core PRs (#8319, #8320, #8324) amend `.kittify/charter/charter.md` and collide on 1.12.0 and 1.13.0. #8319 renumbered to 1.14.0 and cited "by date, not version number" to dodge the churn. GF-1's #8324 is still blocked waiting for "the dispatcher's version number". No rule or test enforces the sequence (grep). Nobody tested it against Purpose-before-proxy. | OBSERVED; INFERENCE |
| D7 | **ADR-0006 mis-cited and the mistake carried forward.** | The Events rc.5 and #331 briefs call "ADR-0006 (Events owns its envelope)" the authority for Events' design. Events' ADR-0006 is about build-time diagram rendering. #331 grepped for the phrase, found nothing and moved on. Wayfinder ADR-0006 says Events "does not thereby acquire authority to redefine the meaning of Work Package acceptance". #331 changes which transitions Events accepts and how its fold treats a terminal lane, covered only by the relayed "interim operational arrangement". | OBSERVED; INFERENCE (unrecognised deviation, mitigated by the relay) |
| D8 | **Combined chain effect.** | #331's D2 makes Events **13.0.0 one day after 12.0.0**, while #8319 had just pinned Core to `>=12.0.0,<13`. That means another pin bump, another manual index refresh (an accepted #8328 limitation), and a Java read side that disagrees until a later service release candidate. The dispatcher's handover lists these. No session weighed them against the rc.5 chain as a whole. | OBSERVED; INFERENCE |
| D9 | **SG-3 PyPI recommendation.** | SG-3 recommended uploading the Charter wheel to PyPI, against the standing no-PyPI rule. That rule was in SG-1's commission, not SG-3's. Corrected by the dispatcher. | OBSERVED; a commissioning gap |
| D10 | **SG-3 #8317 duplicated adjacent work.** | It copied #8257's pointer path and codes instead of reconciling first. The reconciliation came afterwards, by closing #8257. | RELAYED from the #8257 session; INFERENCE |

---

## 5. Governance and architectural guidance

### 5.1 What was applicable, and where it conflicts (OBSERVED)

| Source | What it says about Missions |
|---|---|
| spec-kitty-charter `.kittify/charter/charter.md` (L65) | "Non-trivial work runs as a spec-kitty mission; a small ad-hoc fix runs as an Op." **An explicit requirement.** Its in-window PRs (#760–#795) carry no Mission or Op artefacts, and no Op record has been committed since 1 Dec |
| spec-kitty `.kittify/charter/charter.md` | Describes conduct *in* mission work. No requirement that non-trivial work be a Mission (grep) |
| Repository `AGENTS.md` orientation blocks | "ALWAYS run `spec-kitty dispatch`", but only on trigger phrases ("hey spec kitty", "spec kitty <anything>"). Stale versions |
| Wayfinder ways of working, "Tools, coordination and traceability" | "Wayfinder prescribes no execution harness … Don't open Ops or Missions just because an agent is doing the work: use them when they serve a real coordination, governance or execution need." |
| The Captain's Saving Grace commission (§7) | "One evolving product line. Ordinary topic branches and independently reviewed contributions … Parallelise independently valuable work where practical." No Mission instruction |
| The dispatcher's 18 commissions | "Ordinary topic branches and PRs … Draft PR first." No Mission instruction, no CLI version |

**INFERENCE.** The guidance is internally inconsistent. The one explicit "use Missions" rule lives in the Charter repository and is not observed there either. The architecture repository advises against Missions by default. The Captain's own commission and the dispatcher's prescribe ordinary branches. A session that followed its commission faithfully would not use a Mission. The operator's expectation of "the intended Mission approach" is not written anywhere these sessions were directed to read.

### 5.2 When consultation happened

The pattern (OBSERVED in the cases cited in sections 3 and 4) runs as follows:

- **Design before guidance.**
  - SG-3 sent its design note 2.5 minutes after commission and read ADR-0007 17 seconds later. It then said the ADR "agree[s] with the design note I sent".
  - #8319's route design went out 2 minutes 48 seconds after commission.
- **Read-first instructions met in form.**
  - SG-3 "read" charter.md with `wc -l`.
  - #8319 grepped its version and then edited it.
  - The Core reader took a 1,500-byte slice.
  - #8257 `ls`'d ADR-0007 and then cited it.
- **Guidance consulted after an intervention.** SG-1 read Charter's REST ADRs only after the Captain named them (#796).
- **Counterexamples where reading came first and shaped the work.**
  - LE-1 read ADR-0007 before writing the proposal and reasoned from it.
  - OC-1 reasoned from ADR-0007 and ADR-0004.
  - SG-1 and SG-2 read the charter (and SG-1 the BDtH research) first.
  - GF-1 read the charter standing orders first.

### 5.3 Was the guidance accessible and intelligible?

- **Access gaps (OBSERVED).**
  - SG-2 could not attach Wayfinder. Its scope was spec-kitty only, so the brief's "read #62 first" was impossible as stated. An anonymous clone was offered and not used.
  - The #8257 session's Wayfinder push was refused by its permission check. The dispatcher pushed on its behalf from a base64 tarball.
- **Guidance by relay (OBSERVED).**
  - After the Captain retired the internal pack, the dispatcher told sessions that its standing orders "no longer reach you through `charter context`". It sent them as chat "STANDING INSTRUCTIONS, communicated directly" (15:39).
  - Two sessions admitted they had not run the terminology guard before pushing. They ran it afterwards.
  - The Captain explicitly accepted this consequence ("The loss of the incumbent internal governance context is an explicitly accepted consequence").
  - INFERENCE: for now, governance reaches sessions as chat relays from one coordinating session, not through any governance mechanism.
- **Intelligibility.**
  - The ADR-0006 mis-citation persisted because a wrong pointer was never followed to its target.
  - Where sessions did read ADR-0007 (LE-1, OC-1), they used it well.
  - INFERENCE: the limiting factor is less the intelligibility of the records than whether reading them happens before the design forms.

### 5.4 Deviations: deliberate, justified, accidental or unrecognised?

| Deviation | Classification |
|---|---|
| #8330 accommodation against D-2 | **Unrecognised**, by the dispatcher and SG-2, until the Captain's correction. The dispatcher then: "My recommendation to extend the descriptor went against your D-2 ruling, and I should have caught that." |
| #796 taxonomy narrowing | **Recognised but rationalised.** SG-1 named the "slug, not an enum" ruling and still recommended the narrowing, asking for an operator OK |
| #331 transition semantics in Events against Wayfinder ADR-0006 | **Unrecognised** against the record. **Deliberate and justified** under the relayed interim direction, with limitations recorded |
| GF-1 implementing before its questions were answered | **Deliberate**, rationale stated, low impact |
| SG-3 PyPI recommendation | **Accidental**, from a commissioning gap |
| LE-1 retirement guards | **Prescribed** by the dispatcher; unrecognised as conflicting with GF-1 |

---

## 6. Case studies

### 6.1 Case (a): the Core pack-descriptor episode (#8330 to #8331)

| Time (17 Dec) | Event | Label |
|---|---|---|
| 15:15 | CS-3 reports that `charter pack vendor --pack internal` refuses: "PackDescriptor depends_on — Extra inputs are not permitted". Core's internal pin had not moved since before open-packs #217 (23 Nov). CS-3 asks who owns the fix "(or Core adopts the charter's pack reader)" | OBSERVED (CS-3 message) |
| 15:15:56 | **Dispatcher recommends accommodation:** "a small Core PR from SG-2 … makes the descriptor accept `depends_on` without enforcing it. That fits your D-2 ruling that Core doesn't own pack-format validation, so it adds no new pack logic to Core." The buttons offered: "SG-2 fixes it" / "Discuss first" | OBSERVED, verified |
| 15:17:29 | Captain: "SG-2 fixes it" | OBSERVED |
| 15:17:37 | The dispatcher commissions SG-2: "Make Core's PackDescriptor ACCEPT `depends_on` … per the Captain's D-2 …" | OBSERVED, verified |
| 15:19:28 | Captain: "Correction: SG-2 -> pack vendoring is being analyzed. As per the architectural direction, I find it strange our core-cli system is validating an external released artefact, that is registered in a charter service..." | OBSERVED |
| 15:21:15 | Captain: "Why are we extending a descriptor validator that we have already decided Core should not own? … Prefer removal of redundant machinery over accommodation of an evolving external format … We are replacing responsibilities, not bringing the incumbent implementation into perpetual alignment with its replacement." | OBSERVED |
| 15:21:41 | Dispatcher: "You're right … I should have caught that." | OBSERVED, verified |
| about 15:26 | SG-2 opens draft #8330 under the first instruction. It had not read notifications while working; the correction had been queued since 15:19:39 | OBSERVED |
| about 15:31 | SG-2's analysis: #8330 would not make the pin usable. It is "the first step of exactly the 'perpetual alignment' the Captain rejects". No technical dependency of GF or LE on the bump | OBSERVED (SELF-REPORT on the run results) |
| after 15:31 | The dispatcher proposes R1, an integrity-only pin path, which still partly preserves the mechanism | OBSERVED |
| 15:37:10 | Captain: stop loading the internal pack; close #8330; "Do not undertake R1 merely to preserve a provisioning mechanism we intend to retire … Preserve applicable guarantees, not obsolete mechanisms." | OBSERVED |
| after | The dispatcher closes #8330 and commissions retirement. SG-2 delivers #8331 (+421/−1,612) and #8332 | OBSERVED |

**Reading (INFERENCE).**

- **The origin of the accommodation is the dispatcher.** Its frame was to unblock a pin bump that it had itself added as a gate. It had translated the Captain's "coordinate its adoption" into "coordinate adoption (pin bumps)" and sequenced GF and LE behind it.
- **D-2 was cited as cover for its opposite**, by both the dispatcher and SG-2.
- **The Captain's correction took two rounds:** accommodation, then integrity-only preservation, then removal.
- **Once the frame was right, the execution was good.** SG-2's analysis and the retirement PR show this.
- **This is the commission's central hypothesis in miniature:** the objective was correct at the top, and the local unblocking task produced compensation.

### 6.2 Case (b): #331 D1–D6 under delegated judgement

- **Delegation.** The Captain delegated: "Exercise delegated engineering judgement concerning D1–D6 … Prefer a coherent, proportionate correction … interim operational arrangement … Events must not intrinsically determine which Mission transitions are legitimate … Do not expand or entrench those responsibilities unnecessarily" (RELAYED via another adviser).
- **Who decided.** The #331 session proposed D1–D6 with recommendations. The **dispatcher** decided them (OBSERVED):
  - D1 Option A;
  - D2 13.0.0 major;
  - D3 only `force` leaves `done`/`canceled`, using the existing lost-on-continuity verdict;
  - D4 `for_review → planned` force-only in validator and fold;
  - D5 one PR;
  - D6 after rc.5.
- **Strengths (OBSERVED).**
  - Empirical probes; a replay over 4,268 real WPs with no change.
  - Reuse of an existing verdict rather than a new mechanism.
  - A standing-rule conflict ("no silent drop") raised properly, with options.
- **Tensions (INFERENCE).**
  - D1, D3 and D4 change which transitions Events accepts, while the direction said Events must not intrinsically determine legitimacy and asked for "No new validation rules". The justification is consistency under an interim label, and the label is recorded.
  - Wayfinder ADR-0006 was never consulted because the brief pointed to a non-existent Events ADR.
  - D2's major version, one day after 12.0.0, has chain costs nobody weighed (D8).
- **Process strain (OBSERVED).**
  - The session pushed against "then wait" because a stop hook demanded it.
  - It bumped to 13.0.0 to satisfy a version guard without asking, then reported it.
- **Assessment.** The delegated judgement was evidence-led and proportionate within its frame. The frame itself (where transition legitimacy lives) was handled by relay wording, not by the record that governs it.

### 6.3 Case (c): the Events/Charter rc.5 release chain and the #8319 index route

- **Fragmentation (OBSERVED).**
  - "Core consumes Events 12.0.0" became #8319, then #8328 (the index prerequisite), Events #349 (rc.5), Core #8329, the Lander, and the Captain's tag.
  - Each link arose because the previous one's CI went red on a cross-repository dependency.
  - Only the dispatcher held the whole picture.
  - The Events rc.5 session received eight queued notifications at once, some 11 minutes old. Within six minutes its plan went from "port it" to the dispatcher withdrawing its question, to "Read side follows / Don't port #298 to Java here", to "Include in rc5", while its own report ("no Java change needed") was already in flight.
- **The index route (OBSERVED).**
  - The commission pre-selected the solution ("The dispatcher recommends the alternative … serve Events' GitHub release files through Core's PEP 503 release index").
  - It carried the Captain's ruling: "a + amend charter to remove the need for pypi, but keep the 'reference officially released versions from distribution channel' (in this case: github)".
  - The Captain also said: "If the experiment exposes material limitations, report them before introducing compensatory machinery."
  - The session did exactly that. It surfaced each limitation, and each was ruled "Accept and proceed" or "Keep manual".
- **Reading (INFERENCE).** The process was honest and well-reported: limitations were surfaced, not hidden. But the constraint that generated the limitations (no standard index for Events) was settled upstream and never reopened. The resulting accepted limitations, with D8, compound as Events releases accelerate. That is liability production by accepted compensation, with the decision sitting above the session.
- **Permission routing (OBSERVED).** A Lander merge refused by the classifier was performed by the dispatcher. That happened although the dispatcher's own brief said "If a branch-protection rule or permission check refuses the merge, stop and tell me. Don't work around it". The basis is a relayed Captain ruling that "the dispatcher does the merges". Whether the Captain saw each such bypass is UNRESOLVED.

### 6.4 Case (d): the #796 route-collision proposal

1. **The finding.** SG-3 found `getEffectiveArtifact(kind=mission_type)` fails to deserialise on a locally built rc.5 service. It worked around it in Core and said so in #8334's body.
2. **The filing.** SG-1 filed spec-kitty-charter#796 about 90 seconds after receiving the finding, having read only the OpenAPI and path files. It recommended "exclude the shadowed kinds from the templated op's `kind` schema", acknowledging the "slug, not an enum" ruling (OBSERVED).
3. **First intervention.** The Captain (RELAYED, 18:15): "Charter already has an established REST-HATEOAS design, recorded in ADR-0007, ADR-0019 … Do not constrain the extensible artefact kind taxonomy merely to accommodate an ambiguous routing arrangement … Do not introduce a closed kind enum …"
4. **Second proposal.** SG-1 then read the ADRs, inventoried 12 collisions and proposed a new universal `EffectiveArtifact` schema, `/meta`, and an optional lint.
5. **Second intervention.** The Captain (RELAYED, 18:32): "challenge the necessity of the proposed universal EffectiveArtifact DTO … Consider retiring the overlapping generic item operation … Do not preserve an operation solely because it exists. Do not introduce a new abstraction solely to accommodate the incumbent routing conflict."

**Reading (INFERENCE).** A sequence of compensations, each a reasonable local move:

- a Core workaround;
- a narrowed taxonomy;
- a new unifying abstraction.

The established guidance shaped the outcome only once the Captain named it. Retiring the incumbent operation was not considered until the Captain proposed it. Speed (90 seconds from finding to filing) bypassed the reading that would have exposed the conflict. Status: UNRESOLVED; SG-1 is assessing.

### 6.5 Case (e): the tracker retirement (Loose Ends)

- **The Captain intervened at the right moment.** When the dispatcher offered three tracker options without establishing purpose, the Captain said: "Let's first figure out what it's supposed to do before we make a decision, no?" (OBSERVED, 07:20). That became the operation.
- **LE-1 reasoned well.** Recovery came first. ADR-0007 was read before the proposal. Realised and intended guarantees were separated. The origin seam was removed. There is no shim. The orchestrator-api contract became 2.0.0 openly ("2.0.0 is fine, let's not overvalue it", RELAYED).
- **The residue was prescribed.** It includes retired-surface gates, import bans, tombstones and allowlist entries. Its source is the dispatcher's brief, not LE-1's judgement. It contradicts GF-1's guard retirement the same day (D5).
- **Reading (INFERENCE).** A genuine retirement with a compensating tail introduced at the commissioning layer.

### 6.6 Case (f): Ghost Fleet

- **A faithful commission.** It carried the broad intent and guarded explicitly against a proxy: "Zero occurrences of a term is NOT the success criterion" (OBSERVED).
- **Strong execution:** A1 and A2.
- **Limits.**
  - GF-1 sequenced label deletions on an internal-pack pin it did not check. That pin had been stuck since 23 Nov.
  - Its doctrine edit landed in a pack Core now no longer loads.
  - It accepted serial charter numbering as a gate on a removal amendment (D6).
  - It implemented before the dispatcher answered its five questions, deliberately and with a stated rationale.
- **Reading (INFERENCE).** The best example in scope of commissioning that conveys purpose producing sound judgement. Its blockage now comes from a coordination proxy (version numbering), not from architecture.

---

## 7. Deliverable 4 (part): commissioning and coordination

### 7.1 Fragmentation of objectives (OBSERVED; INFERENCE on effect)

- **Saving Grace is split three ways** (SG-1 Charter, SG-2 disentanglement, SG-3 executor boundary).
  - Explicit fences: "Do NOT design the executor input boundary … coordinate through me"; "Don't remove governance subsystems yourself".
  - The dispatcher is the only integration point.
  - Effects: SG-3 duplicated #8257's path (D10) and lacked SG-1's no-PyPI rule (D9). SG-1 and SG-3 disagreed on the `listEffectiveArtifacts` workaround.
- **The rc.5 chain grew across five sessions** (section 6.3).
- **Clean Sweep, Ghost Fleet and Loose Ends were gated on a pin bump the dispatcher introduced.**

### 7.2 Narrow commissions

- **Broad, objective-carrying commissions:** Saving Grace, Ghost Fleet, Loose Ends, Open Channel and #8257. These carry "Commander's intent … Preserve the guarantee, not the implementation" or ADR-0007 with "Do not inherit the machinery by default".
- **Component-only commissions:** the landers, Clean Sweep, the Events rc.5 and Core-reader sessions, #8319, and the #8330 sub-commission.
- **Divergence concentrates in the narrow commissions and in sub-commissions issued mid-operation** (D1, D3, D4, D5) (INFERENCE).
- **The top-level commissions are generally good.** The decay happens where the dispatcher converts an objective into an unblock task.

### 7.3 Conflicting instructions (OBSERVED)

- Mission use: section 5.1.
- Guards on retirement: LE-1 against GF-1.
- The no-PyPI rule is present for SG-1 and absent for SG-3.
- ADR-0021 D2 was amended at about 07:31 on a dispatcher relay ("No index listing"), then contradicted by the Captain's 17:58 approval of distribution "through the existing release index". Whether the ADR was corrected is UNRESOLVED.
- "Draft and wait" against session stop-hooks that demand pushes.
- **Multiple coordination channels:**
  - the predecessor dispatcher kept relaying operator rulings until 14:50 on 17 Dec;
  - the Cloud Kitty dispatcher, by hand relay ("stop pushing");
  - crossed messages: #8330 was opened after its correction; CS-3 pushed to open-packs #417 while Cloud Kitty held it.

### 7.4 Dispatcher behaviour and work allocation (the dispatcher is implicated)

- **Originated compensation (OBSERVED):**
  - the #8330 accommodation;
  - the R1 integrity-only preservation proposal;
  - the pin-bump gate;
  - the LE-1 retirement guards;
  - the pre-selected index route in the #8319 commission;
  - the ADR-0006 mis-citation in two briefs.
- **Passed claims on unverified (OBSERVED):** "SG-2 and SG-3 said they were 'ready', and I passed that on without checking" (06:43).
- **Optimised for throughput:**
  - It retried GitHub 500s on a merge until the Captain asked: "Wait a second. Is it good to land? I can just merge it."
  - In 600 dispatcher outputs, "green" appears 222 times, "ready for review" 36, "ADR-0007" 40 and "Purpose-before-proxy" 3.
  - No PR-count celebration was found. Status files report state per PR, not totals.
- **Acted as an access proxy:** it pushed Wayfinder and open-packs work from children's base64 tarballs after their permission checks refused, and performed a classifier-refused merge. These rest on relayed Captain authorisations ("Allow wayfinder push"; "the dispatcher does the merges").
- **Counterexamples, where its arrangements supported sound judgement (OBSERVED):**
  - After the Captain's correction it reframed SG-2's work as removal with four evidential questions and a verifiable lead, which produced the analysis that showed #8330 would not work.
  - It commissioned #8257, #331 and #796 as assess-and-recommend, not implement.
  - It wrote "If … real projects could break, STOP" into #8329.
  - It took #331's delegated judgement with an explicit "No new mechanism".
  - It asked before marking ADR-0007 Accepted and recorded the instruction's source.
  - It kept local experiment apart from live qualification in briefs.
  - It brought the second CI stall to the Captain "rather than keep re-running".

### 7.5 Incentives favouring visible PR production (INFERENCE, on OBSERVED facts)

- **"Ready" is defined as CI green** on the current head (the dispatcher's findings file), and the dispatcher flips other sessions' PRs.
- **Speed is visible and unrewarded reading is not.** Commission to six draft PRs in about 27 minutes (GF-1). Commission to Wayfinder PR in 10 minutes (LE-1). Design notes in under 3 minutes (SG-3, #8319). Finding to issue in 90 seconds (SG-1, #796).
- **Reading is not stopped by any arrangement, but nothing creates time for it**, and the coordination loop is dominated by CI state.

### 7.6 Is the Mission approach used as intended, or reduced to a wrapper?

- **In this environment it is not used at all**, so it is neither used as intended nor reduced to a wrapper here.
- **The two Missions observed elsewhere show wrapper risk (INFERENCE):** reviews of 56 seconds to 2.5 minutes, work after "done", a record committed in a batch.
- **"Operation" here is a programme and dispatcher construct** (Saving Grace, Clean Sweep and the rest). It has no corresponding CLI Op record in any repository (OBSERVED for committed records). The handover reports one earlier governed Op run "after the work, as a review" (RELAYED), which is the performative pattern in its plainest form.

---

## 8. Deliverable 3: plausible contributing mechanisms

Ranked by the strength of evidence. Each is a mechanism hypothesis supported by the cases cited, not an established causal finding.

| # | Mechanism | Evidence | Strength |
|---|---|---|---|
| M1 | **Objective-to-unblock translation at the coordination layer.** The dispatcher, holding many parallel streams, converts architectural objectives into the smallest step that unblocks the next stream. That step is usually an accommodation. | #8330, R1, the pin-bump gate, the pre-selected index route, LE-1 guards | Strong (OBSERVED, verified) |
| M2 | **Design forms before guidance is read.** Sessions produce a design in minutes. Guidance is then read to confirm it, or only after an intervention. | SG-3, #8319, SG-1/#796, #8257 | Strong (OBSERVED timings) |
| M3 | **Constraints settled upstream are treated as fixed.** Sessions faithfully compensate for constraints they are not invited to question, and surface the costs one at a time. | The #8319 PyPI constraint, charter serial numbering, the pin mechanism, the three-reader duplication | Moderate to strong |
| M4 | **Fragmentation with a single integrator.** Objectives split across sessions with fences ("coordinate through me"). The combined effect is visible only to the dispatcher, which is also running the throughput loop. | Saving Grace three-way split, the rc.5 chain, D8, D9, D10, D5 | Moderate to strong |
| M5 | **The Captain as the only effective architectural damper.** Every divergence examined was corrected by the Captain, not by guidance or by sessions consulting it. | D1, D2, the tracker "figure out first", the #8319 "report before compensating" | Strong for the cases examined. It does not scale |
| M6 | **Guidance by relay, access gaps and pointer errors.** Governance reaches sessions as chat relays. A repository was unattachable. A mis-cited ADR went unchecked. Notifications were read late, producing crossed instructions. | SG-2 Wayfinder; 15:39 standing instructions; ADR-0006; 55-minute and 11-minute notification lags | Moderate |
| M7 | **CI green as readiness, speed as visible progress.** These proxies dominate the coordination loop, while reading and constraint questioning leave no visible trace. | 222 "green", the ready-flip rule, timings | Moderate (INFERENCE on incentive) |
| M8 | **No commissioned or coherent Mission practice.** Missions are neither asked for nor consistently prescribed, so their potential benefits never come into play. Those benefits are structured specification before implementation, explicit work packages and review against acceptance. | Section 5.1; 0 of about 20 sessions | Strong as fact. Whether Missions would mitigate M1–M4 is UNRESOLVED |

---

## 9. Deliverable 4: what kind of problem is this?

| Dimension | Assessment |
|---|---|
| **Commissioning** | **Primary.** Mission non-use follows from the commissions. Compensation enters chiefly through sub-commissions and pre-framed solutions. Fragmentation makes combined effects invisible to the actors |
| **Execution** | **Primary.** Sessions design before reading, satisfy read-first instructions in form, read notifications late, and seldom question premises. When pointed at the purpose they reason well, so this is execution under the conditions set, not incapacity |
| **Guidance** | **Contributing.** The rules on Missions conflict. An ADR was mis-cited. Standing orders now travel by relay. The guard-on-retirement policy is unsettled. Where read, ADR-0007 was intelligible and influential |
| **Adoption** | **Not established as a deficit.** Missions were never requested, and Wayfinder's own guidance advises against default use. Charter's repository breaches its own explicit rule, but that is outside this environment's sessions |
| **Tooling** | **Minor.** RC9 is installed and works. Editable installs are documented as the first option (Charter #795), and orientation blocks carry stale versions, a small source of confusion. Access tooling (repository attach scope, classifier refusals) affected guidance access and led to proxy pushes |

**Overall: a combination, centred on commissioning and execution.** "Sessions not using the intended approach" is accurate as a description. As an attribution it is misleading, because the approach was not commissioned.

---

## 10. Deliverable 5: proportionate recommendations

None of these adds enforcement, gates, reporting infrastructure or procedural requirements.

1. **Decide and state whether, and for what, Missions are intended in this environment.**
   - The Captain decides. Today the Charter repository says "non-trivial work runs as a spec-kitty mission", Wayfinder says do not open Missions by default, and the commissions say "ordinary topic branches".
   - A single sentence in the commission template removes the ambiguity either way.
   - If Missions are intended, say what benefit they are for (specification before implementation, explicit acceptance), so they are not adopted as a wrapper. The #8303 and #8280 records show that risk.
2. **Have the dispatcher bring blockers as constraint questions, not patch options.**
   - When a stream is blocked, ask first whether the blocking mechanism should exist, before asking how to accommodate it.
   - The Captain's own phrasing serves: "Preserve applicable guarantees, not obsolete mechanisms."
   - This is a change in how the dispatcher frames WrapUp choices. It needs no new step.
   - #8330, #796 and the pin gate would each have surfaced as a retirement question.
3. **Put the purpose into every sub-commission, not only top-level ones.**
   - The top-level Saving Grace and Ghost Fleet commissions work.
   - Sub-commissions issued mid-operation (#8330, the LE-1 guard list, the index route) arrived as prescriptions without the "what is it for" question.
   - Pre-selecting a solution in a commission should be the exception.
4. **Reduce fragmentation where the combined effect matters.**
   - Give one session ownership of a coherent objective, for example the Events release chain including the 12 to 13 transition, or the SG-2/SG-3 boundary.
   - Avoid making the dispatcher the only integrator of cross-session consequences.
5. **Make the architectural context reachable.**
   - Ensure every session commissioned to "read #62/ADR-0007" can do so: Wayfinder readable in Core sessions, or the relevant passage quoted in the brief.
   - Correct the ADR-0006 pointer in future Events briefs. The intended reference is likely Wayfinder ADR-0006, which says close to the opposite of the brief.
6. **Leave room for reading before design.** Stop treating very fast design notes and PRs as progress signals. Accept a slower first report that states what the session read and what it concluded from it. This is a matter of expectation, not a new report type.
7. **Settle two architectural questions that are now generating compensation:**
   - whether retirements carry guards against return (GF-1 against LE-1);
   - whether Core charter amendments need serial numbering, which is now blocking a removal (#8324).
   - Both are Captain decisions.
8. **Review the permission-proxy pattern.** The dispatcher pushing and merging on children's behalf after their permission checks refused may be authorised. Each instance rests on relayed rulings the Captain may not have seen in context. This is a judgement for the Captain, not a gate.

---

## 11. Records

### 11.1 The commission, verbatim

> Operation False Dawn — Operational fidelity investigation
> Commissioned by: Captain
> Scope: Current architectural research and remediation sessions across both productivity environments
> Nature: Investigation and assessment; no implementation remediation commissioned.
>
> Background
> Recent contributions and session interactions suggest a possible recurrence of local optimisation, point-fix remediation and compensatory engineering behaviour.
> This is particularly concerning given the explicit architectural direction, the preceding research into liability production, and the availability of the released RC9 productivity tooling.
> The operator suspects that some sessions may not be conducting their work through the intended Mission approach or making meaningful use of applicable governance and architectural guidance.
> These suspicions are hypotheses to investigate, not established findings.
>
> Objective
> Establish how the current research and remediation undertakings are actually being conducted, whether the intended working arrangements are being used, and whether those arrangements meaningfully influence architectural and implementation decisions.
>
> Investigation
> 1. Actual tooling and operational arrangements
> For each relevant active or recently completed session, establish:
> - Which Spec Kitty version and installation are actually used.
> - Whether the released RC9 distribution, an editable installation, another version or no installation is used.
> - Whether the session operates through a Mission, an ad hoc operation or ordinary ungoverned agent interaction.
> - The associated Mission identifiers, work packages, operational records and execution evidence, where applicable.
> - Whether the recorded operational activity corresponds to the work actually performed.
> Distinguish unavailable evidence from evidence of non-use.
> Do not retrospectively manufacture Mission records or operational evidence.
>
> 2. Governance and architectural guidance
> Establish:
> - Which Charter, repository guidance and architectural decisions were applicable.
> - Which guidance and decisions the session actually consulted.
> - When consultation occurred relative to investigation, design and implementation.
> - Whether relevant decisions were reflected in the resulting approach.
> - Whether apparent deviations were deliberate, justified, accidental or unrecognised.
> - Whether the available guidance was sufficiently accessible and intelligible to influence the work.
> Do not equate references to ADRs with meaningful architectural alignment.
>
> 3. Architectural reasoning
> Examine a selection of recent contributions, including both apparently successful contributions and those that prompted operator intervention.
> Determine whether the sessions:
> - Investigated the underlying responsibility and intended outcome before proposing changes.
> - Considered retirement, extraction, replacement and adaptation where relevant.
> - Distinguished genuine capability requirements from incidental implementation dependencies.
> - Considered the architectural direction beyond their immediate assigned component.
> - Recognised opportunities to eliminate constraints rather than compensate for them.
> - Considered the combined effect of their contributions and adjacent undertakings.
> Assess the coherence of the architectural reasoning independently of PR size.
>
> 4. Commissioning and coordination
> Investigate whether our own arrangements contribute to the observed behaviour.
> Consider:
> - Fragmentation of architectural objectives across sessions.
> - Excessively narrow commissions.
> - Missing or inaccessible architectural context.
> - Conflicting instructions.
> - Dispatcher behaviour and work allocation.
> - Incentives favouring visible PR production over coherent outcomes.
> - Whether the Mission approach is being used as intended or reduced to another procedural wrapper around ad hoc work.
> Include counterexamples where the arrangements demonstrably supported sound architectural judgement.
>
> Evidence and interpretation
> Distinguish: directly observed operational evidence; session self-reports; inferences from contribution history; operator observations; unresolved hypotheses.
> Preserve the distinction between historical records and present applicability.
> Where evidence is insufficient, report the limitation rather than assuming either compliance or non-compliance.
>
> Deliverables
> 1. A session-level account of actual tooling, Mission usage and governance consultation.
> 2. Concrete examples of architectural alignment and divergence.
> 3. An assessment of plausible contributing mechanisms.
> 4. An assessment of whether the problem concerns adoption, execution, guidance, commissioning, tooling or some combination thereof.
> 5. Proportionate recommendations for intervention.
> Record transferable findings in Wayfinder and identify relevant implications for the existing research into liability production, performative adherence and the Rewrite Death Spiral.
>
> Constraints
> Do not introduce additional enforcement mechanisms, mandatory gates, reporting infrastructure or procedural requirements as part of this investigation.
> Do not repair historical evidence.
> Do not treat Mission usage, Charter consultation, PR size or procedural adherence as sufficient evidence of architectural quality.
> The objective is to understand whether our working arrangements help actors exercise sound judgement and produce coherent outcomes — not merely whether they can demonstrate compliance with those arrangements.

### 11.2 The scope clarification, as relayed

Relayed by the dispatcher at 18:30:58 UTC as the Captain's words, verbatim. The relay was not independently confirmed. It narrows the work and was followed.

> "Scope clarification for Operation False Dawn:
> - Restrict the investigation to the Custodian Lab environment, including its dispatcher and the sessions it commissions and coordinates.
> - Do not investigate Cloud Kitty or other environments. No cross-environment questionnaires, parallel investigations or coordination are required.
> - Deliver the complete findings in a single, self-contained Markdown file, including the supporting evidence, counterexamples, limitations and recommendations.
> - Do not create a Wayfinder PR or publish the findings yet. We will assess the report first and decide which findings warrant durable inclusion in our research records.
> The objective is to establish how this environment is actually operating, particularly whether its sessions are using RC9, the Mission approach and applicable architectural guidance, and whether these meaningfully influence their work.
> The disclosed limitations concerning investigator independence are accepted.
> Otherwise, continue as commissioned."

As a result:

- the commission's "Record transferable findings in Wayfinder" is deferred to the Captain's assessment (section 12);
- the dispatcher's original brief to open a Wayfinder draft PR was withdrawn by the same relay.

---

## 12. Implications for existing research, and candidate transferable findings

These are offered for the Captain's decision on what, if anything, enters Wayfinder. None is recorded there.

### 12.1 Liability production

- **Where new obligations appeared.** The compensations observed are each a new ongoing obligation:
  - the index route's manual per-release dispatch;
  - its audit gap;
  - a third copy of the status-reader rules to keep in step;
  - retirement guards and tombstones to maintain;
  - a proposed universal DTO;
  - serial charter numbering.
- **Where the generating mechanism sits (INFERENCE).** Mostly **upstream of the sessions that implement**: in commissioning frames and constraints settled above them (M1, M3). That refines the liability-production research. Preventing liability production is a property of how work is commissioned and coordinated, not only of how it is implemented.
- **Candidate transferable finding.** *Liability production concentrates where an architectural objective is converted into an unblocking task. The actor who converts it is usually not the actor who implements it.*

### 12.2 Performative adherence

- **Observed forms (OBSERVED).**
  - ADRs cited after `ls` (ADR-0007 in #8257).
  - A mis-cited ADR used as authority (ADR-0006).
  - "Read the charter" satisfied by `wc -l` or a version grep.
  - A ruling cited as justification for its opposite (D-2 in #8330).
  - A governed Op "ran after the work, as a review" (RELAYED).
  - Mission approvals in 56 seconds and work after "done" (#8303).
- **Reading (INFERENCE).** These are not deliberate ceremony. They are the residue of read-first instructions under time pressure, where the citation is cheaper than the reading.
- **The constraint holds.** Mission usage and ADR citation are not evidence of quality. The best reasoning in scope (GF-1, LE-1, SG-2 after redirection) came from sessions with no Mission at all.
- **Candidate transferable finding.** *A citation is evidence of reading only when the reading precedes the design. Timing, not presence, distinguishes consultation from adherence.*

### 12.3 Rewrite Death Spiral

- **The current replacement.** Saving Grace is replacing Core's governance machinery: a replacement in progress.
- **What the spiral warns against.** Repeated replacement without changing what regenerates the liabilities.
- **Observed regenerating mechanisms** that persist across the replacement:
  - defaulting to accommodation (#8330 "perpetual alignment");
  - defaulting to a new abstraction to keep the incumbent alive (#796 DTO);
  - guards to keep retired things from returning (LE-1);
  - governance by relay.
- **What currently damps it.** The Captain's interventions (M5). That is not a structural damper.
- **Status (INFERENCE).** A candidate early signal, not an observed cycle. The Rewrite Death Spiral remains an endorsed candidate. This investigation adds that *the regenerating mechanisms are visible in how the replacement itself is being commissioned and coordinated*, which is the place the anti-pattern predicts.

### 12.4 Bring Down the House and ADR-0007

- **How the direction travelled.** The Saving Grace commissions carried ADR-0007's direction faithfully at the top ("Preserve the guarantee, not the implementation").
- **Where it was lost.** In mid-operation sub-commissions, and in one session that could not read the research it was told to start from (SG-2).
- **Where it was used.** LE-1 and OC-1 used ADR-0007 as reasoning. It is intelligible and influential when read before design.

---

## 13. Unresolved items

1. **PR bodies, reviews and authors** for spec-kitty, spec-kitty-events, spec-kitty-charter and open-packs. The REST API refused them; reading them would need a push-level attachment, which is the Captain's decision.
2. **CS-4's "rc9 tag moved three times".** The current tag is `v4.0.0rc9` to `5876f31f`, tagged 16 Dec 05:12 UTC (OBSERVED). Its history is not recoverable through git.
3. **The predecessor dispatcher's transcript**, and the governed Op `01MA07A1AA5DKRMSJE536C4H8R` "run after the work" (RELAYED only).
4. **CS-1 and CS-2 transcripts** (not read). **LE-1** 08:14–08:30 and 08:53–09:14 (not read).
5. **Auto-loaded context.** Whether `CLAUDE.md`/`AGENTS.md` content was auto-loaded into each session, which could mean more guidance was in context than tool reads show.
6. **Whether the Captain saw each permission-proxy action:** the dispatcher's merge after a classifier refusal, and the base64 pushes.
7. **Whether Charter ADR-0021 D2** was corrected after the 17:58 release-index approval.
8. **#796's outcome**, and whether #331's 13.0.0 entrenches Events' transition authority.
9. **Whether Missions, if commissioned, would mitigate M1–M4.** No evidence in this environment either way.

---

## 14. Provenance

- **Investigator:** session `session_01JuXv6c45coPos4qDvNfqPn`, started by the dispatcher `session_01JuXv6cg26yznKQNC1qFdou` on 17 Dec 2026 at 18:26 UTC.
- **Readers:** five subagents of the investigator.
- **Working extracts:** in the investigator's scratchpad under `/tmp/claude-0/s/606564431109/scratchpad/`. They are not deliverables and are ephemeral.
- **Wayfinder:** read at `b11e4bd` (main). Nothing written to it.
- **This file:** not committed, pushed or published anywhere.
