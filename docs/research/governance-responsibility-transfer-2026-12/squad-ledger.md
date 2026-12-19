---
okf_version: "0.2"
title: "Completing the responsibility transfer: squad ledger"
description: "The five lenses cast for the retirement proposal, what each returned, and the disposition of every finding, 17 December 2026. Evidence, not a decision."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, open-packs, governance, retirement, squad]
related:
  - research/governance-responsibility-transfer-2026-12
  - research/governance-responsibility-transfer-2026-12/proposal
---

# Completing the responsibility transfer: squad ledger

> [!NOTE]
> **Evidence, not a decision.** View: logical architecture. The record of
> how the [proposal](./proposal.md) was reached, under
> `procedure:adversarial-squad-deployment` (Spec Kitty 4.0.0rc9). Five
> read-only delegates, started and briefed by the research session. Each
> loaded its own profile with `spec-kitty agent profile show` and
> `spec-kitty charter context --action … --profile …`. **They are not
> independent of the session or of each other**: same brief, same record.
> The delegates' reports are summarised here, not quoted in full.

## Cast

| Lens | Profile | Question | Model tier |
|---|---|---|---|
| Architect, the responsibility boundary | `architect-alphonso` | Map Core's governance-adjacent subsystems to the five responsibilities, with a disposition each | Top |
| Architecture scout, ownership leaks and accommodations | `paula-patterns` | Shadow resolvers, fallback, duplicated authorities, accommodations, leaks in both directions | Middle |
| Researcher, prior findings | `researcher-robbie` | What is settled, open, stale or conflicting in the Wayfinder record | Middle |
| Implementer, dependencies and call paths | `python-pedro` | What concretely obstructs retirement, measured, with an ordered graph | Middle |
| **Opposed**, the incumbent's defender | `reviewer-renata` | What the incumbent genuinely provides that consumers rely on; concede what is obsolete | Top |

## Dispositions

**Adopted** means the finding is in the proposal as stated. **Adopted,
corrected** means it is in with a correction made against the source.
**Recorded as evidence** means the fact stands and the recommendation does
not. **Offered as review input** means it concerns an in-flight pull
request this work must not block. **Checked first-hand** marks the
claims the session verified itself.

| | Finding | Lens | Disposition |
|---|---|---|---|
| 1 | A supplied definition shadows the built-in pack's definition of the same id (`mission_creation.py:671-678`) | Architect, scout, implementer | Adopted; checked first-hand. Proposal §4.2, R-2 |
| 2 | `dispatch` and `charter context` resolve locally whatever the provider state | Architect, scout | Adopted; checked first-hand (`invocation/executor.py:679`, `context.py:231`). X-4, A2 |
| 3 | Missions created before a pointer run on local tiers in a governed project | Scout | Adopted, inferred from the code path, not run. A2 |
| 4 | The lifecycle is Core's and Events' execution semantics; remove the Open Packs file | Architect | **Recorded as evidence, recommendation not adopted.** It contradicts the ratified Event Horizon disposition (D-1, D-4). The `Lane` enum fact was checked first-hand. Proposal §4.1, R-1 |
| 5 | Two lifecycle authorities; the pack mirrors Core | Scout | Adopted. §4.1 |
| 6 | Slash commands are rendered from the pack I-2 retires | Architect | Adopted; checked first-hand (`command_installer.py:99`). X-3, A5 |
| 7 | 8 migration modules import `charter` at top level, and supersession cannot help | Opposed | Adopted; checked first-hand. G-1, R-4 |
| 8 | Every migration breaks through `base.py` | Implementer | **Corrected**: `base.py:69` imports `charter.resolution` lazily, inside a function. X-9 |
| 9 | An incumbent-governed project with no pointer would read as ungoverned | Opposed | Adopted. G-2, A3 |
| 10 | Project-local material has no route into Charter | Opposed, researcher | Adopted (existing release condition 4). G-3 |
| 11 | Org required floors: guarantee to preserve, enforcement unshown | Opposed | Adopted as Unknown. G-4 |
| 12 | Pack instructions name `spec-kitty charter …`; `pack asset path` resolves executable assets | Opposed | Adopted; the count of 84 was reproduced first-hand. G-5 |
| 13 | A reviewable record of what was in force | Opposed | Adopted as a proposal; offline loss put to [the Architect]. G-6, R-5 |
| 14 | Gate bindings through the DRG | Opposed | Adopted as Unknown. G-7 |
| 15 | The Op trail must survive with no provider | Opposed, architect | Adopted. G-8, A7 |
| 16 | "40 KB" overstates; 8,741 characters after first load | Opposed | Adopted, corrected wording. §4.4 |
| 17 | Narrow fail-closed re-raises are worth keeping | Opposed | Adopted. G-12 |
| 18 | Three expressions of the mission-type shape in Core | Scout | Adopted. §4.6 |
| 19 | Parsed fields with no consumer; linear chain only | Scout | Adopted. §1, A6 |
| 20 | The `on_unavailable` key is Core's policy in a Charter-owned pointer; the default acts as a blanket gate | Scout | Adopted as interpretation. §4.7, R-3 |
| 21 | #8334: `except Exception` maps defects to `NO_ANSWER`; every 4xx becomes a refusal; a possible provenance race between two reads | Scout | Offered as review input to #8334; not a blocker. §4.8 |
| 22 | #8331 leaves directive citations dangling | Scout | Corrected and checked first-hand: `charter.md` and `AGENTS.md` still cite it, `CLAUDE.md` does not. Offered as review input. §4.9 |
| 23 | `CLAUDE.md` and `charter.md` describe the obsolete seam plan | Scout | Adopted. §2.4 |
| 24 | `BUILTIN_TYPE_CAPABILITIES` is authored fact held in code | Scout | Adopted. §2.4, A6 |
| 25 | Import census: 132 files, 591 statements; ~77 on the execution path | Implementer | Adopted as measured by the delegate. The method differs from BDtH's, so deltas are noise. §Short answer |
| 26 | `src/charter` is 77,560 lines, not ~65k | Architect, implementer | Adopted with the caveat that the counting method differs from BDtH's |
| 27 | The build hook imports `charter.offering.packs` | Implementer, scout | Adopted; checked first-hand (`hatch_build.py:56`). X-1 |
| 28 | Merge order: #8331 and #8332 share a trivial registry conflict; #8334 needs #8333 in practice | Implementer | Recorded. Not this work's to act on |
| 29 | Release condition 2 is narrowed, not met | Researcher | Adopted. §1 |
| 30 | D-1b "Core's code for now" is superseded by the Event Horizon disposition | Researcher | Adopted; disposition read first-hand. §1 |
| 31 | No Wayfinder research on moving the internal pack's doctrine | Researcher | Adopted, with the observation that Open Packs is already its source. §4.9 |
| 32 | The recipe-revision rule and I-1 are one guarantee in two places | Researcher | Recorded; G-6 extends I-1 toward it. Not decided here |
| 33 | Dispatch profile routing is selection | Architect, opposed | Adopted. §2.2, R-7 |
| 34 | Glossary pipeline stays as an executor check | Architect, opposed | Adopted. §2.1 |
| 35 | Retrospective policy is an obligation, so its source is the provider | Architect | Adopted in substance; not given its own row |
| 36 | Interview and synthesis: preserve the outcome | Opposed | Adopted. G-11, R-6 |
| 37 | Agent-profile projection with no provider | Opposed | Put to [the Architect]. R-7 |
| 38 | `spk-*` skills may belong in Open Packs' internal tier | Scout | Recorded as hypothesis; §4.10 classifies the skills by function instead, not per file |

## Concessions recorded by the lenses

- **Opposed:** the following are obsolete mechanisms:
  - the DRG, layering, cascade, presets and `activation.yaml` as an authority;
  - `doctor charter-packs` and pack pin, vendor and sync as consumer guarantees;
  - model and profile routing;
  - the bundle-staleness gate;
  - incidental prompt wording;
  - catch-all fallbacks;
  - the `org-charter.yaml` list format;
  - fresh-project parity.
- **Scout:** the D-3 typing in #8317 is clean. I-1 recording is sound. #8334 has no cache and no local fallback.
- **Architect:** the D-1b reasoning rests on contract coupling, not product intent.
- **Implementer:** "critical" and "swallowed" come from reading code, not running it.

## Squads of 18 December 2026

After [the Architect]'s correction (proposal §9), two more squads ran:

- **Correction squad.** `implementer-ivan` (demolition first),
  `reviewer-renata` (opposed: each prerequisite must name its guarantee)
  and `architect-alphonso` (vertical slices after the deletion). It
  produced the verdict table in proposal §9.3.
- **Installer squad.** `architect-alphonso`, `researcher-robbie` and
  `reviewer-renata` (opposed). It validated [the Architect]'s answer on
  Mission Type provisioning (proposal §9.4).

Every finding of both squads, and of the post-spec squad on the Mission's
first specification, is dispositioned in the Mission's record:
`kitty-specs/core-consumes-only-01MA3P9W/research/post-spec-squad.md` on
Core branch `kitty/mission-core-consumes-only-01MA3P9W` (as observed;
revision not pinned). One finding was rejected after a first-hand check:
the claim that Open Packs has no `documentation` Mission Type (it is in the `writing` pack).
