---
okf_version: "0.2"
title: "Operation Front Door: curator lens, existing material and gaps"
description: "Inventory of orientation-related material in RC9, Open Packs, Doc Kitty, Wayfinder and the user-scope harness, with gaps and duplication risks. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door]
related:
  - research
  - research/operation-front-door-2026-12
---

# Operation Front Door - Squad delegate B (Curator lens): inventory of existing equivalents and orientation gaps

*Research evidence, 17 December 2026. The report of one delegate of the
Front Door research squad (curator lens, profile curator-carla), kept as it was returned, except for the
front matter and this note. The delegate was started by the coordinating
session with a written brief and is not independent of it (same session,
same model family). Paths under `/home/user`, `/opt` and `~` are in the
research container. The coordinating session's reading of it, and which
claims it checked for itself, are on the [findings page](../README.md).*

Read-only. No repository changed (doc-kitty `git status` clean after the charter-context probes, which used `--no-mark-loaded`).
Unit of work: delegate inside the coordinator's research squad (procedure:adversarial-squad-deployment); not an Op of my own.

## 0. Profile loading (what I applied, honestly)

- `spec-kitty --version` -> 4.0.0rc9 (`/usr/local/bin/spec-kitty`, the only one on PATH; no shadowing observed in this container).
- `spec-kitty agent profile show curator-carla` (run in doc-kitty@006eba9): role curator; verbs catalog/organize/classify/maintain/audit; mode defaults audit/maintenance/classification; avoidance boundary "architectural design, product implementation, delivery timelines"; directive ref DIRECTIVE_018.
- Applied: the **audit/classification** mode (inventory, classify by orientation need, identify and prioritise gaps); the **avoidance boundary** (I do not design the Receptionist; I report what exists and where a new skill would duplicate an authoritative home); **DIRECTIVE_018** spirit (record versions/commits for every item, flag version drift between open-packs and RC9's vendored copy); handoff to researcher/planner.
- `spec-kitty charter context --action plan --profile curator-carla --json --no-mark-loaded`: succeeded, but the context is **doc-kitty's own charter** (Astro/Starlight docs policy, ADR-0001..3, `docs/context` and `docs/adr` authority paths) plus generic plan doctrine (SPDD/REASONS, DIRECTIVE_025, mutation-testing styleguide). It reported itself INCOMPLETE (8 of 16 policy bullets). **It did not help** with this question beyond confirming DIRECTIVE_018; the useful guidance came from reading open-packs directly. This is itself evidence for the commission: profile + charter context is project-shaped, not ecosystem-shaped.

## 1. Observed instrument behaviour (verbatim, short)

| Where | `spec-kitty session-start` | Notes |
|---|---|---|
| `/home/user` (no repo) | *(no output)*, exit 0 | `session_start.py:53-55` returns silently when no ancestor has `.kittify/` |
| doc-kitty | `<!-- spec-kitty:orientation -->` `**Spec Kitty v4.0.0rc9** - project: doc-kitty (healthy)` ... "Two usage patterns" ... `**ALWAYS run spec-kitty dispatch "<request verbatim>" - do NOT answer directly.**` ... | 17 lines, identical to `doc-kitty/.claude/CLAUDE.md` |
| open-packs (.kittify 3.2.5) | same block, `project: spec-kitty-open-packs (healthy)` | **but** `spec-kitty profiles list` there: "This project was last upgraded by Spec Kitty 3.2.5; this CLI works only on projects at 3.2.7 or later, so this command cannot run." |

- `spec-kitty profiles list` from `/home/user`: Rich traceback ending `TaskCliError: Unable to locate repository root (missing .git or .kittify).` exit 1. From doc-kitty: 26 built-in profiles.
- `spec-kitty charter context --action plan --json` from `/home/user`: `{"error": "Unable to locate repository root (missing .git or .kittify).", ...}`.
- In doc-kitty: `charter context --include procedure:cloud-session-dispatch` -> `No procedure found for selector 'procedure:cloud-session-dispatch'.`; `--include procedure:adversarial-squad-deployment` -> success.

## 2. Inventory

Orientation needs: U = undertaking, I = instruments, A = authoritative material, G = applicable guidance, D = decision boundaries, W = ways of working. "Indep." = works with no Core / no `.kittify` / no Charter.

### 2.1 Released RC9 (`/opt/spec-kitty-cli/lib/python3.13/site-packages`, spec-kitty-cli 4.0.0rc9)

| Item | What it does | Needs | Indep.? | Documented / implemented / observed |
|---|---|---|---|---|
| `specify_cli/cli/commands/session_start.py:50-68` + `session_presence/content.py:49-84` | Prints the orientation block + open-Ops section when cwd is inside a `.kittify` project; swallows all errors | I, W (Op vs Mission, dispatch, close Op) | **No** - silent outside `.kittify` | Implemented; observed silent at `/home/user` (where Cloud Kitty sessions start) and printing in both repos |
| `session_presence/manager.py:62-107` health | `healthy / upgrade-available / migration-required` | I (readiness) | n/a | Observed **"healthy" in open-packs although every other command refuses that project** - false readiness signal |
| `content.py:73-79` trigger lines | Lightweight dispatch triggered by phrases "hey spec kitty" etc.; "ALWAYS run dispatch - do NOT answer directly" | W, D | No | Phrase-triggered; does not encode DIRECTIVE_053 trigger questions, nor the "trivial edit nobody asked to govern" allowance (DIRECTIVE_053 explicit_allowances) |
| `charter/offering/skills/spk-start-here/SKILL.md` (55 lines) | "Start here": access model (CLI vs harness), three layers (commands/skills/doctrine), first-route table to other `spk-*` skills, "state the route, load only the routed skill" | I, W | Partly - text is repo-neutral, but every route ends in a Mission/setup skill | Shipped; **not projected into any Claude skill root here** (doc-kitty has none; open-packs has it only under `.agents/skills`, the Codex root); not in this session's skill list -> observed usage nil |
| `spk-start-agent-surface`, `spk-start-command-map`, `spk-meta-skill-map` | Harness/command routing maps | I | Text yes; commands no | Same projection status |
| `spec-kitty/SKILL.md` (190 lines) | Standalone Op invocation: dispatch, profiles list, close Op | W, I | No (dispatch needs a repo at >=3.2.7) | Same |
| `spk-charter-profile-load`, `adversarial-squad` | Load a profile; run a squad | G, W | No (profile catalogue needs repo root) | Same |
| `spk-admin-setup-doctor`, `spk-admin-upgrade` | Install/repair | provisioning, **not orientation** | - | Out of scope per commission (provisioning) |
| Vendored doctrine `packs/built-in/` | Has DIRECTIVE_053, `op-or-mission-selection`, `adversarial-squad-deployment`, `deployable-skill-authoring`, `onboard-external-agent-to-pack`, 26 profiles | G, W | Files readable without Core; resolvable only via a repo | **Not vendored:** `cloud-session-dispatch`, `semi-auto-delivery`, `DIRECTIVE_056`, `agent-self-declaration`, `context-dump-skill` anti-pattern |

### 2.2 open-packs (`/home/user/open-kitty/open-packs` @4e4b2c2)

Tiers (`packs/README.md:1-54`): `built-in` is a distribution pack aggregating `foundation`, `writing`, `testing`, `refactoring`, `architecture`, `planning-analysis` (shipped in the wheel); opt-in org bundles (`pack-authoring`, `python`, ...); topical packs; `internal` is **org-tier, never shipped** (`packs/internal/README.md:1-19`), loaded only where a repo registers it under `charter_packs.org.packs` (open-packs itself does, `.kittify/config.yaml:31-37`; doc-kitty does not). **#8331 is not mentioned anywhere in the repo** (grep: only a hash collision); the repo documents instead a "Core gap" (`packs/internal/README.md:115-120`): Core cannot render the internal `kitty-*` skills and does not apply `must_have` items. The claim that Core is "ceasing to load" internal is therefore relayed, not verifiable here.

| Item | What it does | Needs | Indep.? | Doc / impl / observed |
|---|---|---|---|---|
| `foundation/directives/053-choose-op-or-mission-before-starting.directive.yaml` | Unit-of-work choice; explicit allowance for ungoverned trivial edits; several Ops per session | D, W | Text yes | Vendored in RC9; cited by Cloud Kitty CLAUDE.md; Lab: unit selection "partial" |
| `foundation/tactics/op-or-mission-selection.tactic.yaml:6-44` | One-sentence test, 5 Mission triggers, squads not a third unit, close every Op | D, W | Text yes | Vendored |
| `foundation/procedures/op-or-mission-lifecycle.procedure.yaml` | Lifecycle of the chosen unit | W | Text yes | Vendored? (not checked individually) |
| `foundation/directives/056-purpose-before-proxy.directive.yaml` | Governing engineering directive; prevails over conflicting doctrine | G, D | Text yes | **Not in RC9**; cited by Wayfinder `AGENTS.md:15-21` pinned to open-packs@f3349a7 |
| `foundation/procedures/agent-self-declaration.procedure.yaml` | Declare role, scope, hard constraints before work; confirm at end | U, D | Yes | Not in RC9 |
| `foundation/procedures/adversarial-squad-deployment.procedure.yaml` | Profile-loaded squads | W | Text yes | Vendored; exercised in this squad |
| `foundation/procedures/canonical-source-discipline.procedure.yaml` | One canonical source per concept; unify split-brain | A | Yes | Directly constrains the Receptionist (see duplication) |
| `foundation/procedures/version-freshness-check.procedure.yaml` | Confirm version read, state unconfirmed freshness | A | Yes | Relevant to "make incompleteness intelligible" |
| `foundation/procedures/local-tooling-selection.procedure.yaml` | Prefer efficient tools; record availability in `.kittify/memory/available_tooling.md` | I | **No** (writes into `.kittify`) | Closest existing "instrument discovery"; tooling, not ecosystem instruments |
| `foundation/agent_profiles/generic-agent.agent.yaml`, `human-in-charge` | Fallback profile; operator role | G, D | Text yes | Vendored |
| `internal/procedures/cloud-session-dispatch.procedure.yaml:5-53` | Dispatcher procedure; step "Write the dispatch prompt" (l.44) binds runner doctrine by reference via `charter context --include procedure:semi-auto-delivery` | W (coordination) | **No**: by-reference binding fails in any repo not registering `internal` (observed in doc-kitty) | Lab: never loaded; operational coordination - **out of Receptionist scope** |
| `internal/procedures/semi-auto-delivery.procedure.yaml:11-13` "Orientation gate before anything else" | Sync env, read AGENTS.md/CLAUDE.md and charter in full, load charter context per phase; charter overrides brief | U, A, G | No (Charter + Core) | The only step in the ecosystem *named* orientation; runner-side, mission-bound, and "read in full" conflicts with progressive disclosure |
| `internal/skills/*.skill.{yaml,md}` | Thin entry-point skills (`kitty-land-pr`, ...) that point at a procedure | pattern only | No | **Pattern precedent**: "thin entry point; leave the rules to the procedure it requires" (`internal/README.md` "Pack skills") - Core can no longer render them (Core gap) |
| `pack-authoring/styleguides/deployable-skill-authoring.styleguide.yaml:1-40` | Description = routing contract; SKILL.md on common path; progressive-disclosure package; scripts for deterministic steps; host portability | authoring rules | Yes | Vendored in RC9 - **the authoring standard a Receptionist must meet** |
| `pack-authoring/anti_patterns/context-dump-skill.anti-pattern.yaml:1-7` | "A skill that loads all reference material up front defeats progressive disclosure" (severe) | authoring rules | Yes | Not in RC9 - directly answers the SDD "minimal|full" question |
| `pack-authoring/procedures/onboard-external-agent-to-pack.procedure.yaml` | Bring an externally built agent into a pack as typed artifacts | - | No | **False friend**: "onboard" = pack ingestion, not agent orientation. Relevant only as the route for importing SDD `bootstrap-bill` material into a pack |
| `.claude/skills/kitty-*` (5), `.agents/skills/*` (72 incl. `spk-start-here`, `spk-doctrine-profile-load`, `ad-hoc-profile-load`) | Projected skills | I, W | No | Generated/committed; `spk-start-here` not in the Claude root |

### 2.3 doc-kitty (`/home/user/open-kitty/doc-kitty` @006eba9)

| Item | What it does | Needs | Indep.? | Doc / impl / observed |
|---|---|---|---|---|
| `AGENTS.md:1-94` | Start at `docs/README.md`; sections from `docs/_meta/sections.yaml`; skills in `agents/`; repo conventions (changelog fragments, ADR numbering, CI) | A, W (repo-local) | Yes | Mentions neither Spec Kitty Op/Mission nor Wayfinder |
| `.claude/CLAUDE.md:1-17` | Static copy of RC9 orientation block (writer `session_presence/writers/claude_code.py`) | I, W | Loaded by Claude only in this repo | Frozen health string "(healthy)" |
| `.claude/settings.json` | Project-scope SessionStart/Stop hooks (`spec-kitty session-start/stop`) | I | Only when the session starts in doc-kitty | Does not fire for sessions starting in `/home/user` |
| `agents/doc-kitty-{find,scaffold,write,convert}/SKILL.md`, `agents/README.md:9-16` | Docs-tree skills; **retiring** in favour of `doctrine/kitty-variation` pack handed to open-packs | A (find) | Yes | `doc-kitty-find` (metadata first, agent-API, report the gap) is the best existing "find the authoritative page" pattern |
| `docs/context/convention.md:252-266, 317-320` | `agent: {discoverable, priority, keywords}` frontmatter; generated `llms.txt`, `/api/index.json`, `/api/pages/<id>.json`; repo-root AGENTS.md must point at `docs/README.md` | A | Yes (static files) | Implemented in toolkit (`src/tests/llms-*`); usage by agents not observed |
| `mcp/README.md` | Read-only MCP server over a published DocKitty corpus | A | Yes (Node >=22) | Exists; not configured in this harness |

Wayfinder (`/home/user/wayfinder` @b11e4bd, Doc Kitty convention): `AGENTS.md:1-27` is a short, by-reference orientation (start at docs/README; ways-of-working; approval belongs to the Architect; DIRECTIVE_056 pinned by commit; "these points summarise governance, they are not independent sources of authority"). This is the **best existing model** of the binding style the commission wants. `docs/research/architectural-coherence/d-orientation-and-governance.md` (draft research) is prior thinking on orientation - another lens should read it.

### 2.4 User-scope harness (this container)

| Item | What it does | Needs | Indep.? | Observed |
|---|---|---|---|---|
| `~/.claude/CLAUDE.md:11-30` (CLOUD_KITTY block) | Standing orientation: instrument check, unit choice, guidance commands, squads, Wayfinder, purpose-before-proxy, coordination, authority | I, A, G, D, W (all six, compressed) | **Yes** - only orientation material that reaches a session started in `/home/user` | Delivered to this delegate. Environment-specific (Cloud Kitty); restates DIRECTIVE_053/tactic triggers inline (l.16-20) |
| `~/.claude/settings.json` SessionStart/Stop | Runs RC9 `session-start`/`session-stop` at user scope, guarded by `command -v` | I, W | Guarded | Fires, but cwd is `/home/user` -> prints nothing |
| `~/.claude/skills/` | Only `session-start-hook` (Anthropic) and synced generic Anthropic skills | - | - | **No Spec Kitty / Open Kitty skill installed at user scope** |

## 3. Gaps (orientation needs no existing material serves, or serves only inside a Kitty project)

1. **No orientation outside a `.kittify` repo.** Every Core surface (session-start, profiles list, charter context, dispatch) is silent or errors at `/home/user`. Only the environment-specific CLAUDE.md block serves there. Need: I, G, W.
2. **No repository/environment map.** Nothing tells an agent which checkouts exist, which is which (Wayfinder = intent, open-packs = how we work, Core = instrument), and which are governed / refused / uninitialised. Need: I, A.
3. **No readiness truth.** session-start reports "healthy" in a project RC9 refuses; nothing distinguishes "instrument present", "project usable by this instrument", "doctrine resolvable". Need: I (and making incompleteness intelligible, Disposition D4).
4. **Unvendored doctrine is unreachable by reference.** `cloud-session-dispatch`, `semi-auto-delivery`, DIRECTIVE_056, `agent-self-declaration`, `context-dump-skill` exist only as open-packs files; `charter context --include` fails for them outside open-packs, and open-packs itself is refused by RC9. Need: G.
5. **Entering vs resuming not distinguished.** Only orientation step in doctrine (`semi-auto-delivery` "Orientation gate") is runner/mission-bound; no rehydration-vs-bootstrap separation exists in current material (it exists only in SDD history). Need: U.
6. **Decision boundaries scattered.** Authority rules live in Wayfinder ADR-0001/AGENTS.md, the CLAUDE.md block, cloud-session-dispatch ("runner never merges") and DIRECTIVE_053 allowances; no single pointer set. Need: D.
7. **Unit selection for read-only research is under-specified.** DIRECTIVE_053's "trivial edit nobody asked to govern" allowance vs the CLAUDE.md "read-only investigation -> Op" mapping diverge; and an Op is impossible where RC9 refuses. Need: D, W.
8. **Shipped orientation skills are not projected for Claude.** `spk-start-here` exists but no harness root used here carries it. Need: I.

## 4. Duplication risks (a new skill would restate material with an authoritative home)

- Op/Mission triggers and lifecycle -> DIRECTIVE_053 + `op-or-mission-selection` (already restated by both `content.py:69-82` and `~/.claude/CLAUDE.md:14-20`: **three** paraphrases already, slightly divergent).
- Purpose before proxy -> DIRECTIVE_056 (restated in CLAUDE.md:26 and Wayfinder AGENTS.md:15-21; Wayfinder does it correctly, pinned by commit and disclaimed).
- Squad method -> `adversarial-squad-deployment` + RC9 `adversarial-squad` skill.
- Dispatcher/runner conduct -> `cloud-session-dispatch` / `semi-auto-delivery` (coordination; keep out of the Receptionist).
- Product command/skill routing -> `spk-start-here` / `spk-start-command-map` (Core-owned; point, do not copy).
- Docs-tree finding -> `doc-kitty-find` and the `kitty-variation` pack being handed to open-packs.
- Architectural intent and authority -> Wayfinder docs/ADR-0001; Wayfinder is explicit that its AGENTS.md summaries are not independent authority.
- Skill authoring constraints -> `deployable-skill-authoring` + `context-dump-skill` (use them as the acceptance standard, not restate them).

## 5. Findings

- [HIGH] specify_cli/cli/commands/session_start.py:53-55@rc9 - session-start is silent outside `.kittify`; Cloud Kitty sessions start in `/home/user`, so the installed user-scope hook delivers nothing - The Receptionist must not depend on session-start for entry; treat Core's block as a repo-local supplement it can point to.
- [HIGH] specify_cli/session_presence/manager.py:78-102@rc9 - reports "(healthy)" for open-packs (3.2.5) while `profiles list` refuses the project - Orientation should report readiness by observation (run one cheap command) and state incompleteness, not relay health strings; raise to Core as a question, not a patch (RC9 changes not authorised).
- [HIGH] packs/internal/procedures/cloud-session-dispatch.procedure.yaml:44@4e4b2c2 - binding by reference via `charter context --include` fails wherever `internal` is not registered (observed in doc-kitty) - Reference unvendored doctrine by repository path@commit (as Wayfinder AGENTS.md does), not by Core selector.
- [MEDIUM] ~/.claude/CLAUDE.md:11-30 - the only orientation that reaches a `/home/user` session; environment-specific and restates DIRECTIVE_053 - This is the de facto Receptionist precursor; the skill should absorb its pointers and let the block shrink to "load the Receptionist" plus environment facts.
- [MEDIUM] packs/pack-authoring/styleguides/deployable-skill-authoring.styleguide.yaml:6-40@4e4b2c2 and anti_patterns/context-dump-skill.anti-pattern.yaml:4@4e4b2c2 - existing authoritative answer to SDD's binary minimal|full modes - Adopt as the Receptionist's authoring standard; replace modes with need-routed references.
- [MEDIUM] packs/internal/README.md:155-163@4e4b2c2 - "thin entry point that requires a procedure" skill pattern exists but Core cannot render it (Core gap l.115-120) - Author the Receptionist as a native SKILL.md that does not need Core rendering; place it in a pack tier that ships (not `internal`), subject to the authority holders.
- [MEDIUM] charter/offering/skills/spk-start-here/SKILL.md:37-55@rc9 - existing product orientation routes only to Mission/setup skills and is not projected into Claude roots here - Point to it for product routing; do not duplicate.
- [MEDIUM] packs/foundation/directives/053-choose-op-or-mission-before-starting.directive.yaml:18-21@4e4b2c2 vs ~/.claude/CLAUDE.md:17,20 - divergent treatment of read-only investigation and refused repos - Bring back as a question to the Captain/Navigator; the Receptionist should cite DIRECTIVE_053, not interpret it.
- [LOW] packs/pack-authoring/procedures/onboard-external-agent-to-pack.procedure.yaml@4e4b2c2 - "onboard" is pack ingestion, a false friend - Name the skill to avoid confusion; this procedure is the route if SDD material is to become pack artifacts.
- [LOW] packs/internal/README.md (whole)@4e4b2c2 - #8331 not referenced; the documented issue is the Core rendering gap - Treat "Core ceasing to load internal" as relayed until read from the issue.
- [LOW] doc-kitty AGENTS.md:1-50@006eba9 - repo orientation good for docs but silent on Spec Kitty units and Wayfinder - Receptionist should rely on each repo's AGENTS.md for repo-local rules (pointer), not restate them.
- [INFO] wayfinder AGENTS.md:1-27@b11e4bd - best existing binding style (short, pinned references, explicit "not independent authority") - Use as the model.

Concessions: I did not assess demonstrated effectiveness (no transcripts examined beyond this container), did not read SDD bootstrap/rehydrate material or the Wayfinder disposition documents in depth (other lenses), and did not verify `op-or-mission-lifecycle` vendoring individually.

## 6. Verdict

The ecosystem already holds most of the *intellectual* material a Receptionist needs (unit selection, purpose before proxy, self-declaration, canonical source, version freshness, squad method, skill-authoring standard with an explicit anti-context-dump rule, a by-reference AGENTS.md model in Wayfinder). What is missing is a **delivery path that works before a `.kittify` project, Core resolution or a Charter exists**, an **honest readiness/landscape picture**, and **reference-by-path for doctrine Core does not vendor**. A new skill is justified only as a thin, need-routed index into those authoritative homes; any restated rule text would be the fourth paraphrase of DIRECTIVE_053 and should be refused.