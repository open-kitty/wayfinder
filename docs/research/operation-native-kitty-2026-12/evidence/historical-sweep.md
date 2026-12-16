---
okf_version: "0.2"
title: "Operation Native Kitty: the historical sweep of Core"
description: "A read-only comparison of Spec Kitty Core at ten releases, September 2025 to December 2026: harness support, what is provisioned, its independent utility, and governance growth."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, core, harness, native-kitty]
related:
  - research/operation-native-kitty-2026-12
---

# Operation Native Kitty: the historical sweep of Core

*Research evidence, 16 December 2026. The report of a research agent started
by the squad session, kept as it was returned except for this heading and the
note below. Evidence, not architecture and not a decision. The squad's reading
of it, and the claims it checked for itself, are on the
[findings page](../README.md).*

Read-only. Revisions: `open-kitty/spec-kitty` (Core) at `341cb19158`, six
files beyond the tag `v4.0.0rc9` (`5876f31f3a`) and treated as the same
snapshot; `open-kitty/open-packs` at `ce51f84`; `open-kitty/spec-kitty-charter`
at `6ce345d`. Nothing was executed. Paths are in Core unless another
repository is named, and each is given with the tag or commit it was read at.
"wayfinder/..." paths are this repository's.

Hypothesis under test: "Spec Kitty's native harness adaptation capabilities
have atrophied in recent months, whilst its internal governance, coordination
and enforcement machinery has expanded."

Marking: **[O]** = observed in the repo at the cited revision. **[I]** = my interpretation.

## 0. Short answer

- (a) "Harness adaptation atrophied": **not supported as stated.** The delivery mechanism is
  broader, more native and more actively maintained at HEAD than at any earlier snapshot.
  What did decline is narrower and older: the *independent utility* of what is delivered.
  Commands, skills, orientation blocks and profiles are increasingly pointers into the
  `spec-kitty` CLI and its governed lifecycle. That thinning was mostly decided on purpose in
  Jan–Apr 2026 (ADRs), not drifted into in Jun–Dec 2026.
- (b) "Governance machinery expanded": **supported**, strongly, with real counter-movements
  (SaaS sync, dashboard, Team Kitty, old migrations removed; content moved to Open Packs).
- (c) "The two are related": **partly supported, in a different sense from the hypothesis.**
  Not crowding-out; rather capture. Harness delivery now depends on the charter/pack machinery
  to produce anything.

## 1. Snapshots

| Tag | Date | Commit | Tracked files | `src/**/*.py` (KB) |
|---|---|---|---|---|
| v0.0.20 | 2025-09-08 | 7d8200d0b9 | 40 | single file |
| v0.5.0 | 2025-11-13 | 7e0741dc79 | 403 | 274 |
| v0.9.3 | 2025-12-17 | d9a07fc041 | – | – |
| v0.13.1 | 2026-01-25 | 78b4b4ea2a | – | 1,568 |
| v2.0.0 | 2026-02-24 | f68a9d9790 | 1,674 | 2,738 |
| v3.0.0 | 2026-03-30 | d441754ee5 | 2,230 | 3,159 |
| v3.2.0 | 2026-06-16 | 40e5209a57 | 9,285 | 9,678 |
| v4.0.0rc1 | 2026-09-13 | d4c5af7d8f | 19,171 | 15,720 |
| v4.0.0rc5 | 2026-10-02 | cc58393e0a | 24,446 | 18,268 |
| v4.0.0rc9 / HEAD | 2026-12-16 | 5876f31f3a / 341cb19158 | 43,362 | 22,447 |

Sizes are `git ls-tree -r -l <tag> -- src`, summed blob bytes of `.py` files. Bytes, not lines.

## 2. Harness-support matrix over time

Source of the list at every snapshot: `AI_CHOICES` and `AGENT_COMMAND_CONFIG`
(`src/specify_cli/__init__.py`@v0.0.20; `src/specify_cli/core/config.py` from v0.5.0), plus
`AGENT_SKILL_CONFIG` (same file, from v3.0.0), `skills/_agent_roster.py` (from v3.2.0),
`session_presence/writers/registry.py` and `tool_surface/profiles/capability_matrix.py` (v3.2.0). **[O]**

| Harness | v0.0.20 | v0.5.0–v2.0.0 | v3.0.0 | v3.2.0 | HEAD |
|---|---|---|---|---|---|
| claude | cmd | cmd `.claude/commands` md | cmd + skills `.claude/skills` | + CLAUDE.md block, SessionStart/Stop hook, `.claude/agents`, plugin bundle | same |
| copilot | cmd | `.github/prompts` `.prompt.md` (+`.vscode/settings.json`) | + skills | + `copilot-instructions.md`, `.github/agents/*.agent.md`, bundle | same |
| gemini | cmd | `.gemini/commands` toml `{{args}}` | + skills | + `GEMINI.md` | same |
| cursor | – | `.cursor/commands` | + skills | + `.cursor/rules/spec-kitty.mdc` | same |
| qwen | – | `.qwen/commands` toml | + skills | orientation: NullWriter stub | same (stub) |
| opencode | – | `.opencode/command` | + skills | + AGENTS.md | same; honours `$OPENCODE_CONFIG_DIR` |
| codex | – | `.codex/prompts` | + skills | skills-only (`.agents/skills`), `.codex/agents/*.toml`, AGENTS.md, Codex bundle | same; `$CODEX_HOME` helper added 2026-11-20 |
| windsurf | – | `.windsurf/workflows` | + skills | + `.windsurf/rules` | same |
| kilocode | – | `.kilocode/workflows` | + skills | NullWriter stub | same (stub) |
| auggie | – | `.augment/commands` | + skills | + `.augment/agents`; orientation stub | same |
| roo | – | `.roo/commands` | + skills | **removed** (vendor shut down 2026-05-15) | removed |
| q (Amazon Q) | – | `.amazonq/prompts` | wrapper-only | legacy; `~/.aws/amazonq/cli-agents`; orientation stub | same |
| kiro | – | – | – | `.kiro/prompts`, `.kiro/steering` | same |
| antigravity | – | – | `.agent/workflows` | same | **moved to skills** 2026-10-21 after vendor change of 2026-10-19 |
| vibe | – | – | – | skills + `.vibe/config.toml` `skill_paths` | same |
| pi, letta | – | – | – | skills-only | same |
| llxprt | – | – | – | – | **added** 2026-09-04: `.llxprt/commands` toml, `LLXPRT.md` |
| Count | 3 | 12 | 13 | 16 | 17 |

**[O]** Count grew 3 → 12 → 13 → 16 → 17. One removal, with a stated reason
(`core/config.py`@HEAD: `# "roo" was removed — Roo Code shut down on 2026-05-15 (C-007)`).
Two vendor-side changes tracked within days: Codex prompt deprecation
(ADR `docs/adr/3.x/2026-04-14-2-agent-skills-renderer-for-codex-and-vibe.md`) and Antigravity
(ADR `docs/adr/4.x/2026-10-20-1-command-skills-use-spec-conformant-names.md`, commit `8078451928`).

## 3. Findings by topic

### 3.1 Supported harnesses and how each is adapted

- **[O]** v0.0.20 is the upstream spec-kit shape: three agents, three commands
  (`templates/commands/{specify,plan,tasks}.md`), bash scripts, `templates/agent-file-template.md`.
- **[O]** v0.5.0–v2.0.0: one table drives all 12 agents: directory, extension, argument token
  (`AGENT_COMMAND_CONFIG`, `core/config.py`@v0.5.0 lines 41–54). Identical at v0.13.1 and v2.0.0.
  The list stagnated for about five months (Nov 2025 – Mar 2026).
- **[O]** Newer native features and their adoption at HEAD:
  - Agent Skills (`SKILL.md`): adopted for all harnesses with a skill root
    (`AGENT_SKILL_CONFIG`, `core/config.py`@HEAD); spec-conformant names enforced
    (`skills/command_skill_names.py`, ADR 2026-10-20-1).
  - Subagents / named agents: adopted for five harnesses only (claude, copilot, codex, auggie, q);
    twelve declared "no native agent primitive" (`tool_surface/profiles/capability_matrix.py`@HEAD).
  - Hooks: Claude Code only, `SessionStart` and `Stop` in `.claude/settings.json`
    (`session_presence/hooks/claude_code_hook.py`@HEAD). No tool-use hooks.
  - Plugins: staged bundles for Claude Code, Codex, Copilot CLI, VS Code
    (`tool_surface/bundles/*.py`@HEAD; `spec-kitty plugin build`, `cli/commands/plugin.py`).
    Deliberately never installed or published (scope guard FR-016/C-006 in every bundle module;
    ADR `3.x/2026-06-15-1-marketplace-descriptor-vs-publish.md`).
  - Rules / instruction files: Cursor `.mdc`, Windsurf rules, Kiro steering, Copilot instructions,
    `GEMINI.md`, `LLXPRT.md`, `AGENTS.md`, `.claude/CLAUDE.md` (`writers/registry.py`@HEAD).
  - MCP: a `.mcp.json` *slot* in plugin bundles (`bundles/codex.py`@HEAD lines 47–51, 267–270).
    No Spec Kitty MCP server found in `src` (grep for `mcp` outside `tool_surface` returns only
    mission metadata). Mission-level `mcp_tools` metadata exists since `mission.py`@v0.5.0.
  - Settings/permissions: only the hook entries above; v0.5.0 copied a `.vscode/settings.json`
    for Copilot (`template/asset_generator.py`@v0.5.0 lines 40–45).
- **[I]** Stale edges: four orientation stubs (qwen, kilocode, auggie, q) and the profile
  capability matrix are essentially unchanged between v3.2.0 and HEAD
  (`git diff v3.2.0 HEAD -- .../capability_matrix.py`: 3 lines, both for new/moved harnesses).
  Some "no native agent primitive" verdicts (opencode, gemini, cursor) look out of date against
  what I know of those tools; that is outside knowledge, not verified here.
- **[O]** For the 12 slash-command agents, commands are still legacy command files; moving them
  is explicitly deferred ("#6471 owns that", ADR 2026-10-20-1).

### 3.2 What is provisioned, and by what machinery

| Snapshot | Artefacts | Machinery |
|---|---|---|
| v0.5.0 | 13 command files per agent in the project; `.kittify/AGENTS.md`; scripts; `.vscode/settings.json` | one generic renderer, `template/asset_generator.py` (md/toml, arg token) |
| v0.13.1 | same + `spec-kitty agent config` (list/add/remove/sync; `cli/commands/agent/config.py`, first `b74536b345` 2026-01-23); migrations per release | generic renderer + per-release migrations; bundled orchestrator with 9 per-harness invokers (`orchestrator/agents/*.py`) |
| v3.0.0 | thin shims for CLI-driven commands (`shims/generator.py`, first 2026-03-30); 8 skills (`src/doctrine/skills`, first `024f5089e1` 2026-03-21) | shims + skills installer |
| v3.2.0 | commands global in `~/.<agent>/` (ADR 2026-04-07-1); command skills in `.agents/skills`; 53 skills; orientation blocks + hook; 17 built-in profiles projected to native agents; plugin bundles | `tool_surface/` (first `3aaf618fd0` 2026-06-14) with seven providers; `session_presence/` (first `82bdc60c04` 2026-06-07) |
| HEAD | as v3.2.0 + pack skills (`skills/pack_skill_renderer.py`, 2026-10-04), LLxprt, Antigravity skills, user-global config-root resolution (`core/config.py` `agent_user_config_root`) | same; `doctor tool-surfaces --fix`, `doctor skills`, `agent config sync`, `upgrade` |

- **[O]** One generic renderer until v3.0.0. From v3.2.0 a provider model with a protocol and
  per-pattern writers: "19 harnesses collapse into four structural patterns"
  (ADR `3.x/2026-06-07-2-session-presence-multi-harness-architecture.md`). Per-harness code exists
  only where formats differ (`profiles/{codex,amazon_q,augment}_renderer.py`, `bundles/{claude,codex,copilot,vscode}.py`).
- **[O]** Ownership and safety are explicit: manifests (`.kittify/command-skills-manifest.json`,
  `skills-manifest.json`, profile manifest), drift detection, copies not symlinks
  (ADR `3.x/2026-07-19-2`), only Spec Kitty's own files ignored in agent folders (#6474, 2026-10-22),
  no action on agent folders a project never had (CHANGELOG #6890/#6501).

### 3.3 Consumer journey

- **[O]** v0.0.20: `specify init <name> --ai claude|gemini|copilot` (`README.md`@v0.0.20 lines 147–151).
- **[O]** v0.5.0: `spec-kitty init --ai <12 keys>`; project receives rendered commands and scripts.
- **[O]** HEAD: `spec-kitty init my-project --ai claude` (`README.md`@HEAD line 113), then
  `spec-kitty next --agent claude --mission <slug>` (line 134). Also `spec-kitty agent config
  add|sync`, `spec-kitty upgrade`, `spec-kitty doctor tool-surfaces|skills`, `spec-kitty plugin build`.
  A project may state `agents.available: []` so that "a harness or plugin supplies the commands,
  skills and profiles" (`cli/commands/init.py`@HEAD lines 276–281; CHANGELOG #6894/#6493).
- **[O]** Prior research ran this: unmodified `init --ai claude --non-interactive` commits 199
  project files (`wayfinder/docs/research/unencumbered-kitty/findings.md` §3.2).
- **[I]** The journey got richer in artefacts and more recoverable, and it also acquired a
  second half: nothing useful happens after init without entering a Mission or `dispatch`.

### 3.4 Independent utility of the provisioned artefacts

Commands, sampled (`spec-kitty <verb>` occurrences counted by `grep -c -E 'spec-kitty [a-z]'`):

| Path @ revision | Bytes | CLI call lines | Character |
|---|---|---|---|
| `templates/commands/specify.md`@v0.0.20 | 1,012 | 0 | short prompt + script |
| `templates/commands/specify.md`@v0.5.0 | 15,948 | 2 | authored guidance (discovery gate, section and success-criteria guidelines), 10 script refs |
| `…/software-dev/command-templates/specify.md`@v0.13.1 | 16,840 | 2 | same |
| `…/command-templates/specify.md`@v3.0.0 | 20,491 | 6 | same, more lifecycle |
| `packs/foundation/missions/software-dev/steps/specify.prompt.md`@open-packs ce51f84 | 49,633 | 32 | guidance retained (lines 783–823) inside mission, branch, decision and charter protocol |
| `templates/commands/implement.md`@v0.5.0 | 14,138 | – | authored workflow |
| `…/software-dev/command-templates/implement.md`@v0.13.1 | 2,178 | shim | "Run this command to get the work package prompt… `spec-kitty agent workflow implement $ARGUMENTS --agent <your-name>`" |
| `shims/generator.py`@HEAD | – | shim | "No workflow logic is embedded in command files"; maps to `spec-kitty agent action implement {args} --agent {agent}` |

- **[O]** The implement/review thinning dates from v0.11–v0.13 (Jan 2026), not from recent months.
  Formalised by ADR `3.x/2026-03-09-1-prompts-do-not-discover-context-commands-do.md`: "Legacy slash
  commands remain supported, but they become thin wrappers around command-owned context resolution
  instead of free-form workflow guides." Six of 14 consumer commands are CLI-driven shims
  (`shims/registry.py`@HEAD `CLI_DRIVEN_COMMANDS`).
- **[O]** Skills: stated purpose is product operation, not practice. "Shipped skills that teach
  agents how to operate Spec Kitty correctly… Skills should **not** become a second source of truth
  for mission behavior" (`src/charter/offering/skills/README.md`@HEAD). 45 `SKILL.md` at HEAD:
  about 11 long operating manuals (e.g. `spec-kitty-implement-review` 43.6 KB, 61 CLI call lines)
  and about 34 `spk-*` routers of 0.7–3.8 KB. Example, `spk-run-next/SKILL.md`@HEAD: "Query state
  with `spec-kitty next --mission <handle> --json`…".
- **[O]** A few skills are usable with no Mission: `spk-practice-show-me` (diagram choice guidance),
  `spk-practice-bulk-edit`, `spk-practice-semantic-compression`, `adversarial-squad`,
  `spec-kitty-git-workflow` in part. Even `show-me` routes its depth through
  `spec-kitty charter context --include ...`.
- **[O]** Orientation block (all harnesses): "**ALWAYS run `spec-kitty dispatch "<request
  verbatim>"` - do NOT answer directly.** … Skipping it produces ungoverned, untracked responses"
  (`session_presence/content.py`@HEAD).
- **[O]** Native agent profiles are a stub of the source profile: frontmatter `name`,
  `description`, `roles`; body = purpose, primary focus, avoidance boundary, "Projected from Spec
  Kitty agent profile… do not edit by hand" (`tool_surface/profiles/_render_helpers.py`@HEAD).
  No tools, model, directives or tactics. The source `implementer-ivan.agent.yaml` is about 5 KB
  (`packs/built-in/agent_profiles/`@v4.0.0rc5).
- **[O]** Corroboration from prior research: the Charter-served `implement` prompt "mentions
  `spec-kitty` 21 times"; "No prompt usable without the Spec Kitty CLI" (`findings.md` §6);
  rendered copies were found stale by a contributor (`operation-bike-shed-2026-12/README.md` line 199).
- **[I]** Independent utility peaked around v0.5.0–v0.9 (every command a self-contained authored
  workflow, runnable with only bundled scripts) and has fallen since. The native *form* improved
  while the native *substance* moved behind the CLI.

### 3.5 Coupling of harness delivery to governance machinery

- **[O]** Import lines from harness-delivery code (`skills/`, `tool_surface/`, `session_presence/`,
  `shims/`, `runtime/agent_{commands,skills}.py`) into `charter`/`doctrine`/`kernel`:
  v3.0.0 = 0; v3.2.0 = 12; v4.0.0rc5 = 42; HEAD = 60 (plus one into `specify_cli.invocation`).
- **[O]** Command rendering reads mission-step prompts from the charter offering/packs and applies
  SPDD blocks and the project charter pointer (`skills/command_renderer.py`@HEAD lines 3, 331, 402–443).
  Profiles are resolved through `charter.profiles` and the active pack context
  (`providers/agent_profiles.py`@HEAD imports).
- **[O]** Skill source location followed the governance packages: `src/doctrine/skills` (2026-03-21)
  → `src/charter/offering/skills` (`58105021db`, 2026-08-29).
- **[O]** Prior research measured the consequence: with the charter package cut, `init` "commits 6
  files. Skills, slash commands, agent profiles, mission templates… are absent", and every command
  fails at start-up in the per-invocation refresh of agent commands (`findings.md` §3.2). It judged
  the 45 skill directories "Core's own distribution asset, not governance content".
- **[O]** Timeline of coupling in the content: worktrees/lanes and `move-task` in prompts by
  v0.13.1 (Jan 2026); status event log `specify_cli/status` first `6d0d108564` 2026-02-08;
  `spec-kitty next` first `767ca9131c` 2026-02-17 (ADR `2.x/2026-02-17-1`); charter context
  bootstrap and decision protocol in prompts by HEAD (specify prompt lines 262–415).

### 3.6 Classification (summary; ledger in section 4)

- **[I]** Lost outright: nothing significant found.
- Deliberately retired, with stated intent **[O]**: bash/PowerShell scripts (`00c018c73d`,
  2025-12-18; ADR `3.x/2026-04-08-5`); bundled orchestrator with per-harness invokers
  (`6add9af9a9`, 2026-02-18, "remove bundled orchestrator… now dead code", CI guard added);
  `/spec-kitty.clarify` (ADR `2.x/2026-03-20-1`); project-local command copies (ADR `3.x/2026-04-07-1`);
  preferred agent roles (ADR `3.x/2026-04-08-7`); Roo; Antigravity workflows; symlinked skills;
  self-contained workflow prompts for implement/review (ADR `3.x/2026-03-09-1`).
- Relocated **[O]**: built-in agent profiles and mission-step prompts to Open Packs
  (`packs/built-in.source.yaml`@HEAD pins `spec-kitty-open-packs` `a79c363`; ADR `3.x/2026-08-16-2`;
  first `873832aa12` 2026-08-01). 34 profile files across 14 packs at open-packs `ce51f84`.
  Skills did **not** relocate: Open Packs carries five `packs/internal/skills/*.skill.yaml`
  (org tier, never in the wheel) and no built-in skills; Charter has a skills read API
  (`service/artifacts-edge/.../SkillsController.java`@6ce345d) with nothing built-in to serve.
- Neglected **[I]**: profile projection depth; orientation for four harnesses; hooks beyond
  session start/stop; MCP; commands-as-skills for the 12 slash-command agents; independent
  practice content in skills.

### 3.7 Growth of governance, coordination and enforcement machinery

Approximate share of `src/**/*.py` bytes. "Harness" = `skills`, `tool_surface`, `session_presence`,
`shims`, `template`, `agent_utils`, `runtime/agent_{commands,skills}.py`, agent config, `init.py`,
`plugin.py`, orchestrator invokers. "Gov/coord" = `charter`, `doctrine`, `kernel`, `runtime`,
`mission_runtime`, `glossary`, and `specify_cli/{status,lanes,coordination,consolidation,merge,review,
acceptance,retrospective,next,missions,charter_*,policy,decisions,invocation,sync,auth,tracker,
orchestrator_api,git,workspace,dashboard,…}`. `cli/` (largest package, 4.9 MB at HEAD) and `upgrade/`
are in neither bucket, so both shares are understated.

| Snapshot | Total KB | Harness KB (%) | Gov/coord KB (%) | Harness-related test KB / files |
|---|---|---|---|---|
| v0.5.0 | 274 | 61 (22%) | 59 (21%, all dashboard) | 15 / 6 |
| v0.13.1 | 1,568 | 148 (9%) | 156 (9%) | 62 / 20 |
| v2.0.0 | 2,738 | 126 (4%) | 1,218 (44%) | 82 / 34 |
| v3.0.0 | 3,159 | 171 (5%) | 1,414 (44%) | 226 / 65 |
| v3.2.0 | 9,678 | 571 (5%) | 5,757 (59%) | 940 / 270 |
| v4.0.0rc5 | 18,268 | 915 (5%) | 11,061 (60%) | 1,751 / 333 |
| v4.0.0rc9 | 22,447 | 1,150 (5%) | 14,053 (62%) | 2,230 / 385 |

- **[O]** Harness code doubled in absolute terms v3.2.0 → HEAD (571 → 1,150 KB) while holding a
  flat 5% share. Governance/coordination went 5.8 → 14.1 MB over the same period.
- **[O]** New since June 2026: `specify_cli/consolidation` (first 2026-09-27; 1,979 KB at HEAD),
  `kernel` 107 → 387 KB (rc1 → HEAD), `lanes` 194 → 768 KB, `coordination` 144 → 742 KB,
  `status` 332 → 901 KB, `charter` 822 → 3,314 KB (v3.2.0 → HEAD).
- **[O]** Enforcement: `tests/architectural` files 0 (v3.0.0) → 60 (v3.2.0) → 434 (HEAD).
  Project-level gate: below upgrade floor 3.2.7, only read-only commands run (CHANGELOG #8132).
- **[O]** First appearances: `status` 2026-02-08, `next` 2026-02-17, `doctrine` 2026-02-22,
  `kernel` 2026-03-30, `lanes`/`policy` 2026-04-04, `charter` 2026-04-05, `invocation` 2026-04-21,
  `coordination` 2026-05-28, `mission_runtime` 2026-06-08, `consolidation` 2026-09-27.
- **[I]** The inflection is v2.0.0 (Feb 2026), not June. Recent months continued an established slope.

## 4. Capability ledger

| Capability | Earliest seen | State at HEAD | Class | Evidence |
|---|---|---|---|---|
| Supported-harness list | 3 @v0.0.20 | 17 keys; tracked to vendor changes | improved | `core/config.py`@HEAD; `8078451928` |
| Slash commands in native dir/format | v0.0.20 | 12 agents, global install; 6 of 14 commands are shims | form unchanged, substance retired | `shims/registry.py`@HEAD; ADR 2026-03-09-1, 2026-04-07-1 |
| Self-contained workflow prompts (implement, review) | v0.5.0 (14 KB) | thin CLI shims | retired (deliberate) | `…/implement.md`@v0.13.1; ADR 2026-03-09-1 |
| Authored planning prompts (specify, plan, tasks) | v0.5.0 | present, 3× larger, CLI-bound; source in Open Packs | relocated; independent utility reduced | `steps/specify.prompt.md`@open-packs ce51f84 |
| Bash/PowerShell helper scripts | v0.0.20 | gone | retired | `00c018c73d`; ADR 2026-04-08-5 |
| Agent context file from plan (`update-agent-context.sh`, `agent-file-template.md`) | v0.0.20 | script gone; template still shipped (`src/charter/offering/templates/agent-file-template.md`) | retired with scripts; residue | `120aca75da` 2025-12-18 |
| Shared rules file `.kittify/AGENTS.md` | v0.5.0 | present (`offering/templates/AGENTS.md`) | unchanged | `init.py`@v0.5.0 line 533 |
| Per-harness instruction/rules injection | v3.2.0 | 13 of 17 harnesses; 4 stubs | improved, edges neglected | `writers/registry.py`@HEAD |
| Hooks | v3.2.0 | Claude SessionStart/Stop only | improved (new), narrow | `hooks/claude_code_hook.py`@HEAD |
| Agent Skills delivery | v2.1.0 (`024f5089e1`) | all skill-capable harnesses; manifests, drift, spec names | improved | `skills/*`@HEAD; ADR 2026-10-20-1 |
| Skill content as standalone practice | v3.0.0 (8 skills) | 45 skills, mostly CLI operation/routing | neglected (by stated boundary) | `offering/skills/README.md`@HEAD |
| Team/pack-authored skills | none | `skill` doctrine kind, charter-activated | improved (new) | ADR 2026-09-27-1; `pack_skill_renderer.py` |
| Native agent profiles / subagents | v3.2.0 | 5 harnesses; stub bodies | improved (new), shallow | `_render_helpers.py`, `capability_matrix.py`@HEAD |
| Plugin bundles (Claude, Codex, Copilot, VS Code) | v3.2.0 (`3aaf618fd0`) | build + validate; no install/publish | improved (new), bounded on purpose | `bundles/*.py`@HEAD; CHANGELOG #7386 |
| MCP / tool configuration | metadata @v0.5.0 | bundle slot only; no server | neglected | `bundles/codex.py`@HEAD |
| Settings / permissions | `.vscode/settings.json` @v0.5.0 | Vibe `skill_paths`, Claude hook entries | unchanged / marginal | `providers/native_config.py`@HEAD |
| Headless per-harness invocation (orchestrator) | v0.13.x (`848912162e`) | gone from Core; `orchestrator_api` contract remains | retired / externalised | `6add9af9a9` |
| Agent config management | v0.13.1 | add/remove/sync, empty list = plugin-owned | improved | `agent/config.py`; CHANGELOG #6894 |
| Repair and diagnosis of surfaces | migrations @v0.9 | `doctor tool-surfaces/skills --fix`, manifests | improved | `tool_surface/repair.py`@HEAD |
| Built-in agent profile definitions | `623057f978` 2026-03-30 | in Open Packs, pinned | relocated | `packs/built-in.source.yaml`@HEAD |

## 5. Counterexamples to the hypothesis

Harness adaptation improved recently **[O]**:

- LLxprt added 2026-09-04; Antigravity moved to skills two days after the vendor change (`8078451928`, 2026-10-21).
- Command-skill names made spec-conformant so Copilot, Cursor and OpenCode stop dropping them silently (ADR 2026-10-20-1).
- Plugin manifests brought to Claude, Codex/OpenAI and Copilot directory requirements (CHANGELOG #7386, #6479); wrapper works with only `uv` (#6476).
- Pack skills: teams can ship their own entry points to every configured harness (ADR 2026-09-27-1).
- User-global config roots (`$CLAUDE_CONFIG_DIR`, `$OPENCODE_CONFIG_DIR`, `$LLXPRT_CONFIG_HOME`, Codex home) honoured (2026-11-18/20).
- Stopped spraying the home folder and touching folders of unconfigured agents (#6890, #6501, #6474).
- Activity since 2026-06-16 on harness paths: `skills` 126 commits, `tool_surface` 99, `session_presence` 37, `runtime/agent_commands.py` 27. By subject prefix across those paths: 122 `fix`, 51 `feat`, 22 `refactor`.
- Harness-related tests grew 940 KB / 270 files → 2,230 KB / 385 files (v3.2.0 → rc9).

Governance or coordination machinery removed or simplified **[O]**:

- Legacy CLI→SaaS sync transport and 22 subcommands removed in the Convergence (CHANGELOG line 1856; `specify_cli/sync` 0 files at HEAD).
- Bundled dashboard removed (`3d5c85d09c`, 2026-10-01, #5530; ADR `4.x/2026-10-01-2`).
- Team Kitty surfaces hidden/retired (ADR `4.x/2026-10-06-1`; four `spk-team-*` skills retired, `skills/retired.py`@HEAD).
- `upgrade` package 140 → 71 files (rc5 → rc9) with the 3.2.7 upgrade floor; shim registry and `doctor shim-registry` removed (CHANGELOG line 48); dead-code removal (line 416).
- Built-in doctrine content moved out of Core to Open Packs; Charter service is a separate repository.

## 6. Verdict

| Sub-claim | Verdict | Confidence | Why |
|---|---|---|---|
| (a) Native harness adaptation atrophied in recent months | **Not supported** as worded. **Partly supported** if restated as "independent utility of the delivered artefacts declined, and depth of native adoption lags breadth" | High for the first; medium for the restatement | Mechanism, coverage, tests and responsiveness all improved Jun–Dec 2026. The decline in standalone substance is real but dates mainly from Jan–Apr 2026 and is documented as intent |
| (b) Governance, coordination and enforcement machinery expanded | **Supported** | High | 5.8 → 14.1 MB since v3.2.0; architectural tests 60 → 434 files; new consolidation package; despite real removals |
| (c) The two are related | **Partly supported** | Medium | No evidence of starvation: harness share is a steady 5%. Clear evidence of capture: harness delivery imports charter/kernel (0 → 60 lines), sources its content from packs, and its artefacts instruct the agent to enter the governed lifecycle |

**[I]** A more accurate statement than the hypothesis: *Spec Kitty has become better at putting
things into harnesses in their native form, and what it puts there has become less able to stand
on its own. Harness adaptation is now a delivery channel for the governed lifecycle rather than a
product capability in its own right.* "Atrophy" misdescribes an area with this much recent,
careful work; "subordination" or "hollowing of content" fits the evidence better.

## 7. Limitations

- Static reading only. No command was run; no rendered project was inspected. Whether delivered
  artefacts actually load in each harness today is not shown. Prior research ran `init` once for Claude only.
- Sampled, not exhaustive: one prompt family (specify/implement/review, software-dev) and about ten
  of 45 skills were read. Research and documentation mission prompts were not compared.
- Size figures are blob bytes of `.py` files with path-pattern buckets I chose; `cli/` and `upgrade/`
  are unclassified and large. Treat percentages as proportion, not measurement. Test bucket is by
  filename match.
- Intermediate tags between snapshots (about 280) were not read; first-seen dates come from
  `git log --diff-filter=A` on paths and may miss renames. Some early commits sit on a parallel
  1.x/2.x lineage.
- "Stale" verdicts on harness capability (subagents in opencode, Gemini, Cursor; rules for Qwen,
  Kilo) rest on outside knowledge with a June 2026 cutoff and were not checked against vendor docs.
- Open Packs and Charter were read at shallow HEAD only; relocation dates come from Core's history
  and ADRs, not theirs.
- Commit-subject counts are a signal of attention, not of capability.
- Prior research limitations respected: Bike Shed is one squad session with a non-independent
  contributor; Unencumbered Kitty's cut-tree results describe a probe, not a design.
