---
okf_version: "0.2"
title: "Operation Front Door: architect lens, fit and delivery"
description: "Where a Receptionist sits in Wayfinder's architecture, how native delivery works today, whether Open Packs is a home, and a candidate shape. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door]
related:
  - research
  - research/operation-front-door-2026-12
---

# Operation Front Door — Squad delegate C (Architect lens): architectural fit and delivery

*Research evidence, 17 December 2026. The report of one delegate of the
Front Door research squad (architect lens, profile architect-alphonso), kept as it was returned, except for the
front matter and this note. The delegate was started by the coordinating
session with a written brief and is not independent of it (same session,
same model family). Paths under `/home/user`, `/opt` and `~` are in the
research container. The coordinating session's reading of it, and which
claims it checked for itself, are on the [findings page](../README.md).*

Scope items 3 and 4 of the commission. Read-only. Evidence pinned to Wayfinder `b11e4bd`, open-packs `4e4b2c2`,
released RC9 `4.0.0rc9` at `/opt/spec-kitty-cli`, SDD original `141d273`. Labels: **[O]** observation, **[I]** interpretation, **[P]** proposal.
Severity: HIGH / MEDIUM / LOW / INFO.

## 0. Profile loading (as applied)

- `spec-kitty agent profile show architect-alphonso` (run in doc-kitty, RC9 4.0.0rc9). Applied: initialization ("design ... blueprints and
  decision records ... I do not write implementation code"), primary focus (component boundaries), avoidance boundary (no implementation,
  no project management), handoff to planner/implementer, canonical verbs (evaluate, model, specify), mode analysis/review.
- `spec-kitty charter context --action plan --profile architect-alphonso --json --no-mark-loaded`. Applied directives: DIRECTIVE_001
  (each component one stated responsibility; explicit boundaries), DIRECTIVE_003 (decisions documented: here, as questions for the
  Architect rather than decided), DIRECTIVE_031 (use the context's ubiquitous language: Wayfinder's vocabulary, no "Manager"/"Handler"
  names). Tactics listed (dependency-hygiene, supply-chain-install-safety, development-bdd): supply-chain-install-safety informed the
  distribution section; the others did not apply.
- Honesty note: the charter context is **doc-kitty's** charter (a docs-site charter: Astro/Starlight, `docs/_meta/sections.yaml`), and
  it reported itself INCOMPLETE (8 of 16 policy bullets). Its project policy did not help this lens at all; only the profile-cited
  directives, which are built-in doctrine, were useful. This is itself a small Front Door datum: guidance resolved "for the repo you
  happen to be in" is not guidance for the undertaking you hold.

## 1. What Wayfinder already says (orientation, entering vs resuming, ownership)

- [INFO][O] `docs/research/architectural-coherence/README.md:52-54@b11e4bd` — the working hypothesis: locally rational decisions produce
  undesirable outcomes "when contributors lack sufficient architectural context, responsibility boundaries, or strategic orientation".
  `:223-224`: "Wayfinder provides architectural orientation. Charter provides applicable governance. Engineering judgement remains
  essential." `:226-227`: "Do not respond to ... excessive procedural complexity by introducing excessive procedural complexity." The
  model at `:102-125` is explicitly "not a proposed runtime integration or deployment topology". — This is the strongest existing
  statement, and it is **research, draft, not a decision**. — Treat as motivation, not mandate.
- [INFO][O] `docs/research/architectural-coherence/00-synthesis.md:157,159@b11e4bd` — "Orientation may help a reviewer more than an
  author" [OBSERVED]; 80 of 120 Wayfinder pages draft, "a contributor cannot tell from a draft page whether it binds". — The Receptionist
  must carry standing (draft/decided) whenever it points into Wayfinder.
- [INFO][O] Other uses of "orientation" are different senses: Creed = "intellectual orientation" (`docs/architecture/domain/charter-domain.md:704`);
  a profile carries an actor's "orientation" (`docs/context/glossary.md:210`); establishment through interview starts "from an operator's
  intellectual orientation" (`docs/architecture/domain/guidance-collaborations.md:284`). — The word is already overloaded in Wayfinder; a
  Receptionist must not borrow the Creed/profile sense.
- [MEDIUM][O] No architecture page, invariant, glossary entry or open decision names **orientation of an actor entering work** as a
  responsibility, nor distinguishes **entering from resuming** (grep of `docs/architecture`, `glossary.md`, `open-decisions.md` for
  orient/rehydrat/resum/entering: only work-package resume after interruption, e.g. `docs/architecture/domain/work-packages-and-execution.md:365`,
  UCap-24 in `capabilities-and-realisations.md:111`). — The gap is real; it is **not** to be filled by inference from incumbent code or
  from this squad. — Bring back as a question (section 6).
- [MEDIUM][O] `docs/plans/open-decisions.md:1821@b11e4bd` "How applicable expectations reach an actor invoked directly" and `:1817`
  "Selecting and activating a Charter, and activation per context" are **left to solution design**; `:1772` "Delivery into a native form
  is unexercised as a collaboration" (X-81, X-82, UCap-29 never walked). — The Receptionist is the first natural exercise of X-81/X-82
  without a Charter. — Frame the pilot as evidence for that collaboration, not as its design.

## 2. Responsibility and boundaries

**Statement in Wayfinder's vocabulary [P]:** *The Receptionist is an authored operational skill (D1) whose subject is orientation: it
helps a performer, on entering, find its undertaking, the instruments and native forms present in its harness and environment, where the
authoritative material and applicable guidance can be consulted, and who may decide what — and it says plainly what is absent,
unavailable or undetermined. It decides nothing, establishes nothing, coordinates nothing, places nothing.*

- [HIGH][I] `docs/architecture/logical-architecture.md:55-63@b11e4bd` (ten candidate responsibilities) — Orientation fits **no new row**
  and should not become one. The **act** of orienting is the performer's own (row *Performing work*: decides "whether a decision is its own
  to make", `:57`). The **skill** is authored material (D1) in a native form; producing that form is *Delivering guidance to the performer*
  = harness adaptation (`:58`, `:251-252`, `:300`), which "decides nothing" and "produces derived" representations. — Recommendation: model
  the Receptionist as **D1 dual concern** (intellectual material about how to orient + a native delivery asset), most of it **pointers**
  (D2), sized proportionately (D4). Do not propose an "Orientation" logical responsibility; ask the Architect only whether "orientation"
  deserves a glossary term distinct from the Creed/profile senses.
- [MEDIUM][I] *Awareness and presentation* (`logical-architecture.md:63`) "tells a named addressee what they need to know" — superficially
  similar, but it concerns operational standing (state of work), derived from records. — The Receptionist should not report operational
  state; where state exists it points to the awareness/rehydration route.
- Test against the commission's distinct responsibilities [I]:

| Kept apart | Boundary for the Receptionist | Risk seen in evidence |
|---|---|---|
| Environment provisioning (D3) | May say an instrument/skill/hook is missing and where provisioning is described; never installs, repairs or offers an editable dev install. Its own placement in `~/.claude/skills` *is* provisioning. | Lab "editable recovery" (context obs. 2) blurred this. |
| Governance establishment | Never creates a Charter or `.kittify`. | [O] RC9 `dispatch` creates `.kittify` + `kitty-ops` in a repo lacking them (context, source doc 2): a Receptionist that reflexively says "run dispatch" causes establishment-like side effects. State the side effect. |
| Governance adjudication / resolution | Never computes what applies; points to Charter consultation (`charter context` in a governed repo) and otherwise says "not established here" or "undetermined" (G-K5, `guidance-collaborations.md:880`). | Fixed precedence in SDD `bootstrap.md:13-27` is a resolution rule smuggled into orientation; contradicts `contextual-governance.md:217-221` "Neither rigid inheritance nor last-writer-wins is presumed". |
| Operational coordination | May surface the choice of unit (Mission / Op / ad hoc) with its source and force; does not choose for the coordinator or open one. | `session_presence/content.py:75` "ALWAYS run spec-kitty dispatch ... do NOT answer directly" = compulsory mediation (D2 objection). |
| Undertaking execution | Does no work, writes no record. | SDD bootstrap step 2-3 (`bootstrap.md:49-54`) starts work and logs it universally. |
| Rehydration | Entering ≠ resuming. Receptionist tests "is there a record of an undertaking I am continuing?" and hands off (pointer) if yes. | SDD keeps them as two files (`bootstrap.md:9` vs `rehydrate.md:9`) — good precedent; keep it. |
| D3 harness adaptation / environment provisioning / product composition | Authoring the SKILL.md = harness adaptation of authored material; placing it = provisioning; bundling it with RC9 or a Cloud Kitty setup = product composition. All three may share an implementation; none needs building now. | — |

## 3. Native delivery today (Claude Code primarily)

- [INFO][O, documented capability, not re-verified against vendor docs here] Claude Code: user-scope `~/.claude/CLAUDE.md` (always loaded);
  `~/.claude/settings.json` hooks incl. `SessionStart` (stdout injected as context); skills at `~/.claude/skills/<name>/SKILL.md` (user) or
  `.claude/skills/` (project) with frontmatter `name` + `description` — description always in context, body loaded on invocation, bundled
  reference files read on demand (three-layer progressive disclosure); plugins bundle skills/hooks/commands and are installable from a
  marketplace repo. Other harnesses: `AGENTS.md`/`.agents/skills` (Codex and others), `GEMINI.md`. RC9 knows 17 harnesses (Native Kitty §3).
- [O] This container: `~/.claude/settings.json` installs RC9 `session-start`/`session-stop` at user scope; `~/.claude/skills/` holds only
  `session-start-hook` and `synced` — no Spec Kitty skill is installed at user scope. From `/home/user`, `spec-kitty session-start` printed
  nothing (rc 0) and `spec-kitty charter context` returned `"Unable to locate repository root (missing .git or .kittify)"`.
- [HIGH][O] `/opt/spec-kitty-cli/lib/python3.13/site-packages/specify_cli/skills/installer.py:1148` "Pack skills are project-root only (ADR
  2026-09-27-1): never user-global." and `:1302-1306` `project_pack_skills` "Project-only"; projected only for agents configured in the
  project (`:1279-1287`). — A team/org pack skill reaches a harness through Core **only inside an RC9 project where the pack is in force**,
  never in `/home/user`. — The Core route cannot meet the commission's consumer constraint or its "must not require Core/Charter". Do not
  rely on it; do not ask RC9 to change (not authorised).
- [HIGH][O] `specify_cli/skills/pack_skill_renderer.py:1-8,84-88` — a rendered pack skill is "a thin entry point" whose preamble instructs
  `spec-kitty charter context --include <urn>` before acting and "never inlines the procedure text". — Even where installed, it fails
  without Core + a resolvable repo. A Receptionist authored as `*.skill.yaml` would, when Core renders it, become exactly the
  Core-dependent artefact it must not be.
- [MEDIUM][O] `charter/offering/skills/spk-start-here/SKILL.md` (2,412 bytes, RC9 built-in) is prior art: "Start here for Spec Kitty.
  Orient CLI users and supported agent-harness users". It orients to **operating the product**, routes every case to `spk-*` skills or
  commands, and is not installed at user scope here. — Evidence of the "orientation = product router" pattern Native Kitty §4 calls
  hollowing. — The Receptionist should orient to the **ecosystem and the undertaking**, and may point to `spk-start-here` as "how to
  operate the instrument, when present".
- [MEDIUM][I] The existing user-scope CLAUDE.md "standing orientation" block already *is* a native orientation artefact. Adding a skill
  creates two native forms of overlapping guidance. — Risk of competing copies (INV-03, G-K11 `guidance-collaborations.md:888`). — One
  authored source; the CLAUDE.md block shrinks to a pointer ("on entering, use the receptionist skill") plus the few obligations that must
  never be missed (D4: consequential obligations not silently omitted).
- [MEDIUM][I] SessionStart hook vs skill: a hook *pushes* every session (works outside repos if the command prints something); a skill is
  *pulled* by description match. The Lab finding (guidance existed but did not reach sessions) argues for a **one-line pointer pushed** by
  CLAUDE.md or a hook, and the **content pulled** by the skill. Which push mechanism is used is provisioning, out of scope.

## 4. Home: Open Packs?

- [O] Open Packs skills are authored as `packs/<pack>/skills/<id>.skill.yaml` + `body_path` markdown (e.g.
  `packs/internal/skills/report-debrief.skill.yaml@4e4b2c2`, fields `triggers`, `form: prompt`, `parameters`, `invocation.side_effects`),
  not as native `SKILL.md`. `docs/guides/author-a-charter-pack.md:40` lists `skills/`; `packs/README.md` canonical layout omits it (LOW
  documentation inconsistency). `packs/internal` is `pack_level: org` with `depends_on` built-in ranges (`packs/internal/pack.yaml`).
  Glossary: "Registering one makes material available and establishes nothing" (`docs/context/glossary.md:200@b11e4bd`); INV-13
  "Distribution confers no authority".
- [O] The Captain's ruling that dispatcher/runner doctrine moves to "its own entry in the new Open Packs structure" is **not found** in
  open-packs or Wayfinder at these commits; it is relayed only. Treated as unverified direction.
- [HIGH][I] Open Packs is a defensible **authoring** home (it is where reusable intellectual material lives; D1 allows the skill to be both
  material and native asset in one artefact, "do not require separate ... storage locations"). It is **not**, today, a distribution home for
  this consumer: its distribution path is pack registration → Charter → Core rendering into project roots, all of which the Receptionist
  must not require. — Recommendation: if housed in Open Packs, author it as a **native skill directory** (`SKILL.md` + `references/`) that
  is usable by plain copy, in its own entry outside the pack component model (or alongside, declared as a native asset), and do **not**
  also ship a `*.skill.yaml` variant that Core would render with a charter-context preamble — that yields two divergent native forms.
  Question for the Captain: may an Open Packs entry hold a harness-native asset that is not a Charter pack component? (Validators may
  refuse it; not tested.)
- [I] Distribution without Core, classified:

| Route | What it is | Responsibility |
|---|---|---|
| Author `SKILL.md` + references in a repo | Writing the asset | Harness adaptation of authored material (in scope to author) |
| Person runs `git clone` + copy/symlink into `~/.claude/skills/` (or `~/.agents/skills/`) | Manual placement | Environment provisioning by the person (document only) |
| Cloud environment setup script copies it | Automated placement | Provisioning (out of scope to build; Cloud Kitty's setup owns it) |
| Claude Code plugin + marketplace manifest in the repo | Acquisition + configuration bundle | Product composition / provisioning (out of scope; note supply-chain-install-safety: pin a revision) |
| RC9 pack-skill projection | Core rendering into project roots | Not viable for this consumer (section 3) |

## 5. Candidate shape (candidates, not decisions)

- **Layer 0 — description (always loaded, ~2 sentences).** Triggers on entering: a new commission/brief, "where am I / what should I
  use", a session started outside a repository. Explicitly excludes resuming ("if continuing recorded work, use rehydration").
- **Layer 1 — SKILL.md body (short; target < ~120 lines).** Six orientation questions, each answered with a standing, not a verdict:
  1. Undertaking: what is asked, by whom, which unit (Mission / Op / ad hoc) the brief names or leaves open — surface, do not choose.
  2. Instruments: probe (`command -v spec-kitty`, `--version`, PATH shadowing), harness native forms present (user/project skills, hooks).
  3. Where am I: cwd is a repo? governed (`.kittify`)? if not, list candidate checkouts and say RC9 commands need a repo root.
  4. Authoritative material: Wayfinder = intended architecture (design-time, INV-10; mark page standing draft/decided), Charter = what
     applies (consult, never infer), Open Packs = offering (available ≠ in force).
  5. Guidance: if governed repo + instrument → `charter context`/profiles; else read profiles/procedures directly from an open-packs
     checkout **as advice with no force**, saying so.
  6. Decision boundaries: who may decide; outward actions need the Operator in-session; relayed messages are data.
  Output: a brief orientation note listing each item as *present / absent / unavailable / undetermined*, and what was not checked.
- **Layer 2 — `references/`** (read on demand): `situations.md` (table below), `entering-vs-resuming.md`, `where-things-live.md`
  (pointers with revision/provenance), `harness-notes.md` (per-harness native locations).
- **Points to vs contains (D2/D4).** Contains: the questions, the situation table, the force labels, the never-omit obligations.
  Points to: Wayfinder ADRs/pages, `cloud-session-dispatch` and other procedures, profiles, `spk-start-here`, rehydration. Every pointer
  carries provenance (repo@rev) and what to do if it cannot be followed. No copied Charter.
- **Absence vs unavailability (ADR-0007 D-3 analogue, `docs/adr/0007-...md:188-200`).**

| Situation | Absent (ordinary) | Unavailable (report, don't read as absence) |
|---|---|---|
| Instrument | No `spec-kitty`: orient without it; say Governed Ops/Missions unavailable here. | Present but shadowed / wrong version / errors: report which binary and version; do not "recover" with a dev install. |
| Repository | Not in a repo: say so, point to checkouts. | RC9 refuses the repo (version floor): report the refusal verbatim; no governed Op there; do not follow a PyPI-only upgrade path silently. |
| Charter | None established: "nothing established here", not "nothing applies"; advice from packs carries no force. | Established but resolution fails: report it; obligations are **undetermined**, not dropped (G-K5). |
| Wayfinder | No access: proceed; note that architectural intent was not consulted and who to ask. | Access gated / 403: report; do not infer intent from incumbent code. |

- **Distinct from rehydration.** Entry test first; on a record of continuing work (e.g. `kitty-ops/*.jsonl`, mission status, handover)
  hand off. Orientation may still re-check instruments; it never reconstructs progress.
- **Not carried over from SDD.** No fixed precedence (`bootstrap.md:13-27` vs `contextual-governance.md:217-221`); no binary
  `minimal|full` (`bootstrap.md:41-44`) → proportion to risk and circumstance (D4); no mode aliases; no universal progress log
  (`bootstrap.md:49-51`) — records only where the chosen unit of work keeps them. `assemble-agent-context.sh` is unqualified evidence, not
  a capability to reproduce.

## 6. Questions for the Architect / Captain (not patched)

1. Is "orientation (of a performer entering work)" a glossary concept distinct from Creed/profile orientation, and is the Receptionist
   correctly read as a D1 authored operational skill rather than a new logical responsibility?
2. Is entering vs resuming an architectural distinction Wayfinder should record (it currently records none)?
3. May an Open Packs entry hold a harness-native asset outside the Charter pack component model, and is the relayed Captain ruling the
   basis for that?
4. Should the pilot be recorded as the first walk of X-81/X-82 (delivery without a Charter), per `open-decisions.md:1772`?

## 7. Where my lens does not apply (concessions)

- Whether orientation measurably improves outcomes (demonstrated effectiveness) — a behavioural experiment, not architecture; the
  coherence synthesis itself warns no intervention is presumed effective.
- Recovery fidelity of the SDD protocol and its history — other delegates.
- Vendor-level verification of Claude Code skill/plugin semantics — stated as documented capability, not re-verified here.
- Editorial authority over Open Packs structure — Captain/K4::Navigator.

## Verdict

Architecturally sound **as a D1 authored operational skill, mostly pointers (D2), proportionate (D4), honest about absence vs
unavailability (ADR-0007 D-3 analogue)** — and *not* as a new responsibility, service or Core-mediated asset. Delivery must be native and
Core-free: RC9's pack-skill path is project-only and charter-context-bound, so it cannot serve a session in `/home/user`. Open Packs is
acceptable as the authoring home only if it may hold a native `SKILL.md` entry usable by plain copy; all placement (copy, setup script,
plugin) is provisioning and stays out of scope. Proceed to a candidate draft after questions 1 and 3 are answered; the remaining gaps go
back as questions, not patches.