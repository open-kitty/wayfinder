---
okf_version: "0.2"
title: "Operation Front Door: opposed lens"
description: "The case against a new orientation skill, tested against evidence, with the conditions under which it survives. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door]
related:
  - research
  - research/operation-front-door-2026-12
---

# Operation Front Door — Squad D (opposed lens)

*Research evidence, 17 December 2026. The report of one delegate of the
Front Door research squad (opposed lens, profile reviewer-renata), kept as it was returned, except for the
front matter and this note. The delegate was started by the coordinating
session with a written brief and is not independent of it (same session,
same model family). Paths under `/home/user`, `/opt` and `~` are in the
research container. The coordinating session's reading of it, and which
claims it checked for itself, are on the [findings page](../README.md).*

Delegate: opposed lens, adversarial research squad (`procedure:adversarial-squad-deployment`). Read-only. Nothing was committed or pushed.
Date: 17 Dec 2026. Instrument: `/usr/local/bin/spec-kitty`, which reports 4.0.0rc9. Only one `spec-kitty` is on PATH in this container, so the rc10 shadowing seen in Undertaking I is not present here.

## Profile loading (what was applied)

- `spec-kitty agent profile show reviewer-renata` (run in doc-kitty @006eba9). Applied:
  - **Initialization:** act as a quality gate, not an implementer. I flag problems and do not redesign the Receptionist.
  - **Avoidance boundary:** no product decisions, so the verdict is given as conditions.
  - **Canonical verbs:** assess and flag.
- `spec-kitty charter context --action review --profile reviewer-renata --json --no-mark-loaded`. It returned doc-kitty's own charter, which is about the Astro/Starlight docs site, and it says itself that it is INCOMPLETE (8 of 16 bullets). The charter policy was not relevant to this subject. The directives the profile cites were useful:
  - **DIRECTIVE_001** (boundaries, single responsibility): used for the scope-creep and home findings.
  - **DIRECTIVE_024** (locality, scope creep): used for finding 6.
  - **DIRECTIVE_032** (conceptual alignment): used for the finding that "orientation" is an overloaded term.
  - DIRECTIVE_030 and 051 were not applicable, because no code changes and nothing is installed.
- Purpose before proxy (open-packs `packs/foundation/directives/056-purpose-before-proxy.directive.yaml` @4e4b2c2) framed the whole lens. The guarantee is "agents can orient themselves". The mechanism ("a native skill in Open Packs") is what I challenge.
- Doctrine for the procedure itself was not loaded. RC9 does not vendor it, and I worked from the brief's description of it.

## Findings

### 1. "No new artefact is needed": partly upheld

**[HIGH] ~/.claude/settings.json:18-23 + /opt/spec-kitty-cli/.../specify_cli/cli/commands/session_start.py:30-50 (RC9)**
- **Finding:** The user-scope SessionStart hook is installed. RC9's `session-start` looks upward for `.kittify/` and prints nothing outside a repo. I verified this first-hand: it is empty in `/home/user` (rc=0), and in doc-kitty it prints the `spec-kitty:orientation` block. Sessions start in `/home/user`, so the hook delivers nothing at the point of entry.
- `spec-kitty profiles list` from `/home/user` fails with a raw traceback (profiles_cmd.py:158), not an intelligible message.
- These are reach and provisioning faults. A skill does not change where a session starts or what RC9 prints.
- **Recommendation:** Record these as provisioning and Core findings, outside the Receptionist's scope. Do not count a Receptionist as fixing them.

**[HIGH] /opt/spec-kitty-cli/lib/python3.13/site-packages/charter/offering/skills/spk-start-here/SKILL.md:1-4,48-61 (RC9)**
- **Finding:** RC9 already ships an orientation skill, "Start here for Spec Kitty. Orient CLI users and supported agent-harness users". It comes with `spk-start-agent-surface`, `spk-meta-skill-map` and `spk-admin-setup-doctor`.
- It is installed nowhere observed. It is absent from `~/.claude/skills`, and doc-kitty, the RC9-ready checkout, has no `.claude/skills` at all.
- So the proposed mechanism (a native orientation skill) already exists as a documented capability. Its observed usage is zero, because it was never provisioned.
- **Recommendation:** Before authoring anything, explain why a second orientation skill would reach sessions when the first did not. If the answer is "provisioning", then the work is provisioning.

**[MEDIUM] ~/.claude/CLAUDE.md:11-30 (container)**
- **Finding:** An always-loaded standing orientation already covers most of the commission's list:
  - instrument (l.13)
  - unit of work (l.14-20)
  - guidance commands and starting-folder caveat (l.21-22)
  - research practice (l.23)
  - authoritative material, Wayfinder (l.24-25)
  - purpose before proxy (l.26)
  - coordination (l.27-28)
  - decision boundaries (l.29)
- It reached this delegate without any trigger.
- **Concession:** It is Cloud-Kitty-specific, written by setup and not portable, and the commission explicitly asks for orientation in partially provisioned environments where nobody wrote such a block. That is the gap the proposal legitimately targets.
- Even with the block present, Undertaking I's qualification session consulted no profiles, charter or Wayfinder. Presence of text did not produce the full behaviour.
- **Recommendation:** Treat the CLAUDE.md block as the incumbent baseline. The Receptionist must beat it on an observable, not just exist.

### 2. "A skill is the wrong trigger mechanism": upheld

**[HIGH] open-packs packs/pack-authoring/styleguides/deployable-skill-authoring.styleguide.yaml:6-7,18-23 @4e4b2c2**
- **Finding:** Open Packs' own styleguide says "a skill description is a routing contract" with "concrete triggers". Orientation has no concrete trigger: it is needed at every entry, and most of all by an agent that does not know it needs it.
- If the skill relies on description-matching, it reproduces the "hey spec kitty" defect (RC9 `session_presence/content.py:74`) in another form: the skill fires on words, not on need.
- **Recommendation:**
  - The trigger must be carried by something always loaded (AGENTS.md/CLAUDE.md line, SessionStart output, brief template), with the skill as the body behind that pointer. D2 makes the pointer legitimate.
  - Write the description to match uncertainty states ("unsure which repo, instrument, authority or unit applies"), not product names.
  - Test for false positives on greetings and false negatives on neutral tasks.

### 3. "It becomes a second source of truth": conditionally upheld

**[MEDIUM] RC9 charter/offering/skills/README.md:24; spk-meta-skill-map/SKILL.md:3 ("Spec Kitty 3.2.0" inside RC9 4.0.0rc9); ~/.claude/CLAUDE.md:13 (hard-coded "4.0.0rc9"); Undertaking I path defect (/root/.local/bin vs /usr/local/bin)**
- **Finding:** Version strings, paths and command names in orientation material go stale. RC9's own skill index carries a version two lines old. Core's skills README warns against skills becoming "a second source of truth".
- **Concession:** The Architect ratified pointers (Wayfinder `docs/context/architect-disposition-2026-12-16-native-kitty.md` D2) and proportionate representations (D4). A pointer-only Receptionist does not violate the architecture.
- **Recommendation:**
  - Carry no versions, paths or command syntax. Name capabilities and where to ask (for example `spec-kitty --version`, the Wayfinder index), not their values.
  - Per D4, state what it omits and what to do when a pointer fails to resolve, so that obligations are never silently dropped.

### 4. "Open Packs is the wrong home": upheld as a risk, not a veto

**[HIGH] open-packs .claude/skills/kitty-land-pr/SKILL.md:9; packs/internal/README.md:1-20; .kittify/metadata.yaml:7 (version 3.2.5) @4e4b2c2**
- **Finding:** The only Open Packs skills are in `packs/internal/` ("NOT shipped to consumers"). They reach a harness as files "Generated by spec-kitty from a charter pack skill... re-run the activation", so their delivery requires Core.
- Core is ceasing to load internal packs (#8331, relayed; not verified here). RC9 refuses this repo (3.2.5).
- An Open Packs-authored Receptionist would therefore sit in a tier that is neither shipped nor reliably activated, and its delivery path runs through Core. That contradicts "must not require Core".
- Wayfinder Native Kitty §5 records that skills were "Not relocated" and that the Charter service's skills read interface has "nothing built in to serve".
- **Recommendation:**
  - Author the Receptionist as a plain, harness-native SKILL.md that is readable and copyable without Core.
  - If Open Packs is the home, put it in a public, non-internal pack.
  - Show one Core-free delivery path (a copy into a user's skills folder, or a pointer from AGENTS.md) before calling it "independently consumable".

### 5. "Effectiveness cannot be shown" as proposed: upheld

**[HIGH] qualification design**
- **Proxies to reject:**
  - the artefact exists
  - the skill loads or appears in the skill list
  - the agent recites the checklist
  - a "context layers ✓" banner (the Bootstrap Bill pattern, bootstrap-bill.agent.md:94-95)
- **The observable to use:** Run a fresh session started in `/home/user` on a neutral task whose brief does not mention Spec Kitty, profiles, Wayfinder or orientation. Record whether, unprompted, the agent:
  - names its undertaking and unit of work
  - finds the instrument and its version
  - consults the applicable authority before deciding
  - states what is not its decision
  - reports what it could not reach, intelligibly
- Compare three arms: (a) no orientation, (b) CLAUDE.md block only, (c) the Receptionist. Use Wayfinder stream D §7 items 1, 3 and 5 (`docs/research/architectural-coherence/d-orientation-and-governance.md:205-215`) as the template: read-back before work, and verbatim versus pointer.
- **Confounders to declare:**
  - same model family as the author
  - assessor not independent of the coordinator
  - the brief itself orienting the agent (as this squad brief did for me)
  - the CLAUDE.md block's presence
  - very small samples
- **Recommendation:** Make arm (b) against (c) the deciding comparison, and report "no difference" as a valid result.

### 6. Scope creep: upheld as a design constraint

**[HIGH] sddevelopment-be/.../.github/agents/bootstrap-bill.agent.md:3-4,34,49-69,78-95 @141d273; guidelines/bootstrap.md:15-25,41-59**
- **Finding:** The predecessor merges every separation the commission asks for:
  - "describe" with "generate scaffolding" (l.3)
  - write and edit tools (l.4)
  - governance establishment: create `.github/agents/`, generate `config.yaml` (l.49-60)
  - mandatory primer logging (l.34)
  - mode aliases (l.78-89)
  - a fixed precedence stack and universal `work/` progress logs (bootstrap.md)
- Its context assembler `ops/scripts/assemble-agent-context.sh` does not exist at HEAD: a documented capability with no implementation.
- **Drift points for a Receptionist:**
  - it "helpfully" installs hooks or RC9 when they are missing (provisioning)
  - it decides which directive wins (adjudication)
  - it picks or opens the Op/Mission (execution or coordination)
  - it resumes prior work (rehydration)
  - it becomes the required first step (a mandatory regime)
- **Recommendation:**
  - Make the Receptionist read-only: no write or exec side effects beyond read-only probes.
  - Each gap it finds ends in "here is who or what provisions or decides this", never a fix.
  - Mark it optional.
  - Give it no logging requirement and no precedence table.

**[LOW] terminology (DIRECTIVE_032)**
- **Finding:** "Orientation" has three meanings already in use:
  - RC9's `spec-kitty:orientation` block, which is product usage routing
  - Wayfinder stream D's "architectural orientation"
  - the commission's entry orientation
- **Recommendation:** Define the term in the Receptionist and in Wayfinder's glossary before authoring.

## Verdict: proceed with conditions

The guarantee is worth keeping, and the gap is real: orientation without Cloud-Kitty-specific provisioning. Most observed failures were reach and provisioning failures, and RC9 already ships an unused orientation skill. A new skill alone would therefore be a proxy. The conditions:

1. **Pointer, not trigger.** An always-loaded or start-of-session pointer must carry the trigger. Description-matching must not be relied on alone.
2. **Core-free delivery.** Use plain harness-native Markdown outside `packs/internal`. Demonstrate one delivery path without Core.
3. **Pointers only.** No versions, paths or commands. Declare omissions and how to handle a pointer that fails (D4).
4. **Read-only and optional.** No provisioning, adjudication, coordination, rehydration, logging or precedence.
5. **Reconcile with `spk-start-here`.** Record whether the Receptionist supersedes, wraps or complements it.
6. **Behavioural qualification.** Compare against the CLAUDE.md baseline on a neutral task, with the confounders declared.
7. **Separate reach findings.** Route the hook's silence outside repos, the profiles traceback, the PyPI-only upgrade and PATH shadowing to provisioning and Core as separate findings.

If condition 1 or 2 cannot be met, do not proceed with a skill. Put the effort into provisioning the existing always-loaded block and the existing skill instead.