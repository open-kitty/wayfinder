---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: pre-4.0 mechanisms that could overwrite or delete user-authored material"
description: "A delegate's trace of mechanisms in Core before 4.0 that could overwrite, move or delete material a user authored, with release ranges and code sites. Evidence, as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, upgrade, data-loss, migrations]
related:
  - research
---

> [!NOTE]
> **Research evidence, kept as returned, on a transfer branch.** A session
> writing a risk disclosure for Core's 4.0 upgrade guide asked the
> Operation Ancestral Debt research session which mechanisms before 4.0
> could overwrite or corrupt material a user authored. One delegate of the
> research session traced the answer on 22 December 2026, read-only, in
> about forty minutes. Its text is unchanged; only the front matter and this
> note are added.
>
> The research session spot-checked at source: the upgrade floor constant;
> that Core `v3.2.7` still deletes a file it classifies as superseded and
> renames onto the overrides directory; that `v4.0.0rc5` routes the same
> step through the destructive guard; the timestamped backup writer from
> rc5; and the existence and titles of four of the issues cited. Nothing
> else here was verified or reviewed. Release ranges are repository tags,
> not proof of publication. Nothing was run. The delegate shares the
> session's harness and model family: not independent corroboration.
>
> This file is not part of any pull request. It is published on a branch so
> that the asking session can read it at a fixed address. Whether it belongs
> in Wayfinder's research section is for the Operator.

# Pre-4.0 mechanisms that could overwrite, move, delete or corrupt user-authored material (Spec Kitty Core)

Read-only trace for Operation Ancestral Debt, 22 December 2026. Core repository
`/home/user/open-kitty/spec-kitty`; base `eacde182`, result `e7ad884e`. Roles, not names.

## Scope, method, limits

- Evidence classes used: **code** (I read the function that performs the write at the named
  revision), **record** (an issue, Mission spec, Op record or commit message that reports the
  damage, quoted), **docstring** (the migration module's own contract text).
- Verdict per mechanism: **CERTAIN** = code read, or a record that reports the damage being
  reproduced; **INFERRED** = follows from the design, no code site or report read.
- "Release range" uses `git tag --contains <commit> --sort=creatordate | grep '^v[0-9]' | head -1`.
  Tags are the repository's; whether every tagged version was published to an index is not
  established. There is **no `v2.0.6` tag**; commit `1d917d2449` is titled "Release 2.0.6 …".
- Time-boxed (~40 min). Depth went to template overrides (A), charter write paths (B) and
  upgrade migrations (D). Many items under "Other" are from issue text only.
- Two findings that change how every "fixed in rc5" line below should be read:
  1. **The upgrade floor is 3.2.7** (`src/specify_cli/upgrade/floor.py:34` at `v4.0.0rc9`:
     "Migrations for older projects were removed; such a project upgrades through this release
     first"; removal commit `b5ad5b5cd8`, first tag `v4.0.0rc9`). `v3.2.7` (2026-09-10) does
     **not** contain the ownership guard (`728ce970ca`, first tag `v4.0.0rc5`;
     `git merge-base --is-ancestor 728ce970ca v3.2.7` is false) and still carries the unguarded
     code (`m_3_1_1_charter_rename.py:195 shutil.rmtree(constitution_dir)`,
     `runtime/migrate.py:195 path.unlink()`, `:202 path.rename(dest)` at `v3.2.7`). So a project
     older than 3.2.7 that reaches rc9 or 4.0 by the required hop runs the **unguarded** old
     migrations; only a direct upgrade with rc5–rc8 ran the guarded ones. [code]
  2. **A prior record already assessed most charter items on released rc9**: Op
     `01MA95B0JF84A3GWHXEP62QPQY` ("Clear Bearings — integrity issue analysis", commit
     `733bc3c5ea`, 2026-12-20, `.kittify/evidence/01MA95B0JF84A3GWHXEP62QPQY/evidence.md`): 28
     issues checked, with its own legend (R reproduced, C code, U unverified). Its conclusion:
     "Damaged files persist and become the re-authoring source … G1, G2 and #5321/#5335 damage
     made under rc9 is permanent if uncommitted." The upgrade guide's section 4 and
     `incumbent_notice._CAVEAT` descend from it ("RC9 integrity class 1").
- The umbrella record for the class is epic **#4915** (open): "an ordinary Spec Kitty command
  mutates or destroys user-authored / project files with no backup, reports success (exit 0),
  and never warns." Its sub-issue list is saved in `gh/sub-4915.json`.

---

## A. Template override tier and the `migrate` / consistency-sweep classification

### A1. `spec-kitty migrate` and the `2.0.6_consistency_sweep` upgrade step deleted a customised shared file as "superseded"

1. **What / when.** Bare `spec-kitty migrate` (and `spec-kitty upgrade` on a project still
   needing migration `2.0.6_consistency_sweep`, which calls the same `execute_migration`).
   Behaviour introduced by `df5d3b3bce` (2026-03-11, "prevent stale overrides from upgrade
   version-skew (#285)"), earliest tag **v2.0.7**; fixed by `f2eb08cc88` + `c3655464e4`
   (2026-09-26), earliest tag **v4.0.0rc5**. Shipped **v2.0.7 … v4.0.0rc4** (and in v3.2.7, the
   floor release).
2. **Material / how.** Any file under `.kittify/templates/`, `.kittify/missions/`,
   `.kittify/scripts/`, `.kittify/command-templates/` (and `.kittify/AGENTS.md`) that has a
   package counterpart and differs from it: classified `SUPERSEDED` and **deleted**, not moved.
   Code: `src/specify_cli/runtime/migrate.py` at `v4.0.0rc4`, `classify_asset` ("File has a
   package counterpart but differs — it's an outdated default … NOT a user customization" →
   `SUPERSEDED`) and `execute_migration` lines 190–195 (`path.unlink()`).
3. **Tell / recover.** No backup written (issue #4961: "no backup is made"; the code has no
   backup call). If the file was committed, `git log --diff-filter=D -- .kittify/templates/`
   shows the deletion; otherwise not recoverable by any means the code provides. Symptom named
   in the issue: "every later mission silently reverts to package defaults". Re-run finds
   nothing further (the file is gone).
4. **Source.** #4961: "`migrate --force` … `1 files superseded (outdated defaults) -- removed` …
   the customised template is **deleted**. It is not moved to `overrides/`, no backup is made".
   Mission `kitty-specs/asset-preservation-migrate-fetch-*` (commit `5b765c9f6a`, not read).
5. **CERTAIN** — code read at v4.0.0rc4 and v3.2.7, and #4961 reports a reproduction.

### A2. The same sweep overwrote an existing override with the stale legacy copy

1. **What / when.** `migrate --force` / the 2.0.6 sweep: a `CUSTOMIZED` file is moved with
   `path.rename(dest)` onto `.kittify/overrides/<rel>` with no destination check. Present since
   the command's introduction (`e09055269f`, 2026-02-09; earliest numbered tag **v2.0.0**);
   fixed `ad32601004` (2026-10-16), earliest tag **v4.0.0rc8**. Shipped **v2.0.0 … v4.0.0rc7**.
2. **Material / how.** A newer file already at `.kittify/overrides/{templates,missions,scripts,
   command-templates}/…` is replaced by the older same-named legacy-tier copy.
   Code: `runtime/migrate.py:197–202` at `v4.0.0rc4`.
3. **Tell / recover.** No backup; reported as `kept` (issue). git history only.
4. **Source.** #5450 (re-verified on released rc5): "The override is replaced by the legacy
   draft, no backup is written, the override is listed as `kept`, exit 0."
5. **CERTAIN** — code read; issue reports reproduction on a released wheel.

### A3. Shipped (not user-edited) files were moved into `.kittify/overrides/`, where a stale copy then outranked newer shipped content

1. **What / when.** Two causes, both in the sweep. (a) Version skew in the build of commit
   `1d917d2449` ("Release 2.0.6 upgrade consistency sweep"): files compared against an
   already-updated `~/.kittify/`, so "every managed file from the older version differed and
   was misclassified as CUSTOMIZED, then moved to `.kittify/overrides/`" (docstring,
   `m_2_0_7_fix_stale_overrides.py`). Both that commit and its fix first appear in tag v2.0.7,
   so **(a) never shipped in a tagged release of this repository** (a 2.0.6 build outside the
   tags is not established either way). (b) A wrong path join meant "`2.0.6_consistency_sweep`
   of an older build classified every file under `.kittify/missions/<mission>/` as CUSTOMIZED
   and moved it into `.kittify/overrides/missions/<mission>/` — including files the package
   ships" (docstring, `m_4_0_0rc8_repair_historical_sweep_overrides.py`, #6548); classification
   corrected and repair shipped in `e01ee64df8`, earliest tag **v4.0.0rc8**; start v2.0.7.
2. **Material / how.** No user edit is lost. The effect is the reverse risk the candidate
   asked about: an old shipped template or mission file sits at resolution tier 1 and silently
   wins over newer content. Also, `0.12.0_documentation_mission` and
   `0.9.2_research_mission_templates` copied older fork templates into projects, which the
   sweep then moved into overrides (docstring, `m_4_0_0rc8_retire_stale_mission_template_forks.py`).
3. **Tell / recover.** `config --show-origin` named the tier (pre-4.0). Repairs: `2.0.7_fix_stale_overrides`
   removed overrides byte-identical to the current package default (but, per the rc8 docstring,
   "finds no counterpart even for a byte-identical override" under `missions/`);
   `4.0.0rc8_repair_historical_sweep_overrides` removes byte-identical mission overrides and
   **keeps and names** differing ones ("it still overrides the shipped file. Delete it to use
   the shipped version"); `4.0.0rc8_retire_stale_mission_template_forks` removes/replaces only
   the 15 documentation/research template names whose bytes hash to a released version. None
   of the three is carried into 4.0.0 (retired with the tier; `m_4_0_0_remove_pack_rendered_commands.py`
   docstring: "`.kittify/overrides/` (ruling (b): the retired stale-fork cleanup is not carried)").
   In 4.0 the tier is not read, so a leftover stale override is inert and is listed under
   `overrides_no_longer_read`; **a file listed there may be a stale shipped copy, not a team's
   customisation** — the notice checks existence only.
4. **Source.** `df5d3b3bce` message; the three migration docstrings at `eacde182`; #6548, #5280.
5. **CERTAIN** for the mechanism (migration contract text and repair code read); **INFERRED**
   that any given project's override files are stale copies rather than edits (no way to tell
   from existence).

### A4. Could a genuinely edited template be deleted as a "stale fork" (commit `8bf146f703`)?

Qualified **no**, on the code's contract: a file is removed/replaced only if its bytes (CRLF
folded) hash to a version that file had in a released build (`KNOWN_FORK_SHA256`), through
`guard_destructive_removal` / `guard_destructive_overwrite`; "A file whose hash is not in the
set is treated as the operator's edit: it is kept and named in a warning"
(`m_4_0_0rc8_retire_stale_mission_template_forks.py` at `eacde182`, lines 1–55, 371–378).
Shipped only in **v4.0.0rc8–rc9**. Residual, **INFERRED**: a team that deliberately pinned an
unmodified older shipped template in `overrides/` had that choice removed (the bytes are a
released file, so nothing authored is lost). I did not run the migration.

---

## B. Charter write paths (all removed in 4.0.0; all still live in v4.0.0rc9)

### B1. `charter interview` re-run replaces `answers.yaml`

1. **What / when.** `spec-kitty charter interview` (default `--profile minimal`), also with
   `--defaults --selected-directives`. Reported on `7ff43479c` (2026-09-22), re-reported on
   `7d4680135` (rc9 build), reproduced on released rc9 by the Op record. Never fixed; removed in
   4.0.0. Start of the behaviour not established.
2. **Material / how.** `.kittify/charter/interview/answers.yaml`: answers outside the current
   profile deleted, hand-edited answers reset to defaults, `selected_*` lists emptied. Code at
   `v4.0.0rc9`: `src/charter/activation/interview.py` `write_interview_answers` (shallow
   `{**existing_data, **new_data}` then `path.open("w")`), called without
   `fail_closed_on_regression` at `src/specify_cli/cli/commands/charter/interview.py:482`;
   default profile at `:287`.
3. **Tell / recover.** No backup ("exit 0, no `--force`, no warning, no backup"). If the file was
   committed, `git log -p -- .kittify/charter/interview/answers.yaml` shows the narrowing
   (`charter generate` stages charter files with `git add --force`, `generate.py:92–124` at
   rc9; whether `answers.yaml` is in that staged set was not verified); uncommitted edits are
   unrecoverable. Same-profile re-run is a no-op; a narrower re-run
   compounds.
4. **Source.** #4909: "11 → 7 answers; canary reverted; `selected_directives: []`; no backup
   file"; Op record: "**Yes. Data loss** of hand edits and `selected_*`; no backup; exit 0 … R
   (me too)".
5. **CERTAIN** — code read at rc9; two independent reproductions recorded.

### B2. `charter synthesize` overwrites a user-authored project artifact

1. **What / when.** `charter synthesize` (and the `/spec-kitty.charter` agent flow feeding it).
   Reproduced on released **v4.0.0rc5** (#5452) and **rc9** (Op record). Project artifact layer
   exists from 3.2.7 (spec: "the 3.2.7–rc5 project doctrine layer … `charter new`, `charter
   synthesize`"). Never fixed; removed in 4.0.0.
2. **Material / how.** A `charter new` artifact under `.kittify/doctrine/<kind>/…` (3.2.7–rc5)
   or `.kittify/charter-packs/<kind>/…` (rc6+) whose **name** (#5452) or **filename** (#7292
   case 1: "A hand-written `PROJECT_777` saved at the file name a target writes to is
   overwritten with exit 0") matches a synthesis target is replaced by generated text and its
   provenance relabelled `generated`; result says `conflicts: []`. Site per #5452:
   `src/charter/activation/synthesizer/write_pipeline.py:562-563` (`_replace_one_artifact`) at
   `v4.0.0rc5` — I did not re-read that function.
3. **Tell / recover.** No backup. #5452: "It can be restored from git only if it was
   committed"; tell-tale is `provenance` / `synthesis-manifest.yaml` showing `generated` for a
   file the team wrote, and `git diff .kittify/doctrine/` (or `charter-packs/`).
4. **Source.** #5452, #7292, Op record rows ("Yes. Data loss").
5. **CERTAIN** — records report reproduction on released builds (code site taken from the issue).

### B3. `charter synthesize` / `charter activate` reset curated graph labels and re-stamp provenance

1. **What / when.** Full `charter synthesize`; `charter activate` even when it prints "already
   in force". rc9 (labels reproduced; re-stamping of every sidecar "not reproduced (needs rc8
   sidecars)" per the Op record).
2. **Material / how.** `.kittify/charter-packs/graph.yaml` node `label` values replaced by
   slug-derived names (#7828: "The 32 curated labels become names derived from the file slug");
   provenance sidecars and `synthesis-manifest.yaml` rewritten (#7911).
3. **Tell / recover.** git diff only; no backup. Labels are metadata; artifact `title` fields are kept.
4. **Source.** #7828, #7911; Op record ("Yes for curated labels, which are metadata").
5. **CERTAIN** for labels (reproduced on rc9 by record); the provenance re-stamp is reported
   by #7828 on one project and not reproduced by the Op record.

### B4. `migrate charter-encoding --yes` rewrote a legacy-encoded charter with the wrong code page

1. **What / when.** `spec-kitty migrate charter-encoding`. Fixed `8f605c6326` (2026-09-27),
   earliest tag **v4.0.0rc5**. Introduction not traced. Shipped at least in v4.0.0rc4 (issue
   reproduced on `229ef6c5f`).
2. **Material / how.** `.kittify/charter/charter.md` (Windows-1252) decoded as cp1250/cp775
   and overwritten in place: "'José Peña' becomes 'José Peńa'"; "The second run reports the
   file as `already_utf8`, so the corruption is locked in." Site per issue:
   `src/charter/activation/_io.py:215–229`.
3. **Tell / recover.** "Exit 0, `result: success`, no backup." git history only. Tell-tale:
   wrong accented characters in an otherwise valid UTF-8 file.
4. **Source.** #4962 (and sibling #4968 for `accept --normalize-encoding` on `spec.md`, #4896
   for `validate-encoding --fix`).
5. **CERTAIN** — record reports reproduction; I did not read the code.

### B5. `charter fetch` (git source) deleted or hard-reset a hand-authored org pack

1. **What / when.** `charter fetch` / `doctrine fetch` with a git-sourced org pack. Fixed
   `08d12b5d78` (2026-09-26), earliest tag **v4.0.0rc5**. Introduction not traced.
2. **Material / how.** The pack directory at the configured `local_path` (documented default
   `~/.kittify/org/<name>/`, **outside the project repository**): `shutil.rmtree(local_path)`
   when `git clone` fails (#4960); `git reset --hard` on every run, discarding locally
   committed and uncommitted directives (#4989).
3. **Tell / recover.** For #4989 the clone's reflog shows `reset: moving to origin/HEAD`, so
   committed local work is reachable through `git reflog` in that clone (issue evidence);
   uncommitted edits and the #4960 deletion have no backup.
4. **Source.** #4960, #4989.
5. **CERTAIN** — records report reproduction; code not read.

### B6. `charter generate` and `charter.md` — what I could and could not establish

- At `v4.0.0rc9`, `generate.py:187–210` states that `charter.md` is "NEVER a charter-resolving
  input, and `charter generate` NEVER overwrites" it (seeded only if absent); `--force`
  "Overwrite existing charter bundle" applies to the compiled `charter.yaml`. [code, headers only]
- `generate --from-interview --force` compiles `selected_*` to `[]` (#4617, Op record: "Yes,
  integrity"), and #7911 notes `activate --resynthesize` runs it, "so the directive just
  activated can silently drop out of the compiled charter". This is a re-render of derived
  state from damaged inputs, not a loss of authored text.
- **Not established:** which release-candidate tool overwrote `charter.md` itself, as the 4.0
  guide's section 4 says ("such as `.kittify/charter/charter.md`"). I found no code site or
  issue showing an rc-era overwrite of `charter.md`; the guide's wording follows the Op
  record's class-1 caveat. Earlier (2.x/3.x) `generate`/`sync` writers of `charter.md`,
  `governance.yaml`, `directives.yaml`, `metadata.yaml` were **not examined**.

---

## D. Upgrade migrations that rewrote or removed project state

### D1. `3.1.1_charter_rename` deleted governance files it reported as "Skipped"

1. **What / when.** `spec-kitty upgrade` crossing 3.1.1 on a project with a legacy
   constitution layout. Introduced `e4a1c75bac` (2026-04-05), earliest tag **v3.1.0a2**; fixed
   `0993007625` (2026-09-22), earliest tag **v4.0.0rc5**. Shipped **v3.1.0a2 … v4.0.0rc4**,
   including the floor release v3.2.7. Migration removed from the tree in rc9 (`b5ad5b5cd8`).
2. **Material / how.** `_normalize_layouts` at `v4.0.0rc4` (lines ~123–210): (a) when both
   `.kittify/constitution/` and `.kittify/charter/` exist, a same-named file is left in
   `constitution/`, warned "Skipped … (already exists in charter/)", then destroyed by
   `shutil.rmtree(constitution_dir)`; (b) every `.kittify/missions/<m>/constitution/` is
   `rmtree`'d unconditionally; (c) `.kittify/memory/constitution.md` is unlinked as "stale" when
   `charter/charter.md` exists, without comparing content.
3. **Tell / recover.** No backup before rc5 (#4862: "no backup under `.kittify/` contains the
   source bytes"). git history if committed; the upgrade output carried the "Skipped" warning.
   From rc5 the guard preserves or archives (`backup_parent = kittify`; archive directory
   pattern `.kittify/.backup-<UTC-ts>/`, `template/manager.py:50,103–109` at rc9).
4. **Source.** #4862; Mission `kitty-specs/ownership-boundary-preservation-01M32KEN/spec.md`
   and `data-model.md` (census rows 9, B1).
5. **CERTAIN** — code read at v4.0.0rc4 and v3.2.7; issue reports reproduction.

### D2. Retirement migrations deleted by name, without ownership proof

1. **What / when.** `spec-kitty upgrade`. Sites per the Mission census (routed through the
   guard in `0993007625`, earliest tag v4.0.0rc5): `3.2.0rc45_retire_standalone_skill_surface`
   (introduced `2146506bdc`, 2026-06-15; #4859), `0.10.0_python_only`
   (`.kittify/scripts/bash/*.sh`, `powershell/*.ps1`, `scripts/tasks/`, and
   `.worktrees/*/.kittify/scripts/bash/*.sh`), `0.10.2_update_slash_commands`
   (`.kittify/commands/*.toml`), `2.0.11_remove_clarify_command` (`spec-kitty.clarify*`),
   `2.1.2_remove_release_skill` (`.claude/skills/release`), `2.2.0` and `3.2.0rc43`
   (`spec-kitty.profile-context.md`), `0.6.7_ensure_missions` (an incomplete required mission
   directory `rmtree`'d then re-copied).
2. **Material / how.** A user-authored file or directory whose **name** collides with a retired
   shipped asset is deleted. #4859: "recursively deletes a user-authored
   `.claude/skills/spec-kitty.advise/` even when neither ownership manifest lists that skill".
   Spec: `m_0_10_0` "even *warns* 'custom scripts will be removed' then deletes them".
3. **Tell / recover.** No backup before rc5. Agent directories such as `.claude/` are
   git-ignored by the generated `.gitignore` (#4907 cites `.gitignore:2`), so for those there
   is normally **no git history**. From rc5: preserve in place or archive, with a warning naming
   the path.
4. **Source.** #4859; Mission spec and `data-model.md` census rows 2–8, 10, B2, B3; commit
   `0993007625`.
5. **CERTAIN** for #4859 (record of reproduction); for the other sites **CERTAIN by Mission
   census record only** — I did not read each migration's pre-rc5 body.

### D3. `init` on a project without `.kittify/config.yaml` deleted project directories

1. **What / when.** `spec-kitty init` when `.kittify/` exists but `config.yaml` does not (a
   reset, a failed init, a legacy layout). `copy_package_tree` → `shutil.rmtree(dest)` dates
   from `e0630cb9a5` (2025-11-11, earliest tag v0.4.9). Fixes: `.kittify/missions/` and
   `.kittify/memory/` in `ed6d34e755` (earliest tag **v4.0.0rc4**, #4759);
   `.kittify/command-templates/` in `0993007625` and `.kittify/templates/` in `12ffce664e`
   (both earliest tag **v4.0.0rc5**, #4861, #4931).
2. **Material / how.** Custom mission definitions, memory notes, user-authored command
   templates and templates: recursive delete, "no prompt, no backup, exit 0 'project ready'".
3. **Tell / recover.** No backup before the fixes; afterwards `.kittify/.backup-<ts>/`. git
   history if committed.
4. **Source.** #4759, #4861, #4931, epic #4792.
5. **CERTAIN** — records report reproduction on rc4; I did not read `init.py` at rc4.

### D4. `3.2.5` gitignore backfill untracked a team's committed `.agents/skills/**`

1. **What / when.** `upgrade` of a pre-3.2.5 project. From the 3.2.5 migration (#3393) a staged
   deletion; in **v4.0.0rc6** the upgrade auto-commit recorded it (`46178e1e26`); fixed
   `c68703be39`, earliest tag **v4.0.0rc7**.
2. **Material / how.** Team-authored skills under `.agents/skills/`: `git rm --cached -r` plus
   a new ignore rule; after push, "every teammate's ordinary `git pull` deletes the files from
   their disk". The upgrader keeps a local, now-ignored copy.
3. **Tell / recover.** `git log --diff-filter=D -- .agents/skills/`; the commit subject is
   `chore: apply spec-kitty upgrade changes (…)`. "The content can be recovered from history."
4. **Source.** #5964.
5. **CERTAIN** — record reports reproduction on rc5 and rc6; code not read.

### D5. `4.0.0rc6_charter_pack_cutover` — a rewrite that did keep content (counterexample), with one caveat

- Moves `.kittify/doctrine/**` into `.kittify/charter-packs/` "file by file, each source removed
  through the ownership guard only once a byte-identical copy exists"; refuses when both hold a
  path with different content; rewrites config keys and path references; "user-chosen path
  values are never rewritten" (docstring at `v4.0.0rc9`). No damage report found.
- It is **retired in 4.0.0**. A project at 3.2.7–rc5 that upgrades straight to 4.0 keeps its
  project layer at `.kittify/doctrine/`, which the 4.0 notice lists (added after the Op record
  flagged the gap). No loss; no move.
- Its step 6 resets activation choices: see E3.

### D6. `m_unify_charter_activation_finalize` (3.2.7 hop) — absent languages became `[]`

Record only: #5335, "`languages=[… (references_data.get("languages") or [])]`" at
`m_unify_charter_activation_finalize.py:253`; an absent field ("admit everything") is written as
`catalog.languages: []` ("admit none"), so language-scoped styleguides, toolguides and five
language profiles drop out silently. Op record: reproduced via 3.1.x → 3.2.7 → rc9; "the `[]`
persists in user files". This is a mis-rewrite of derived configuration, not of authored text.
**CERTAIN** by record; the line was not re-read.

### Backups: what exists

- Before `728ce970ca` (rc5) the migrations examined wrote **no backup** of user files.
- From rc5: `guard_destructive_removal` preserves in place, or archives verbatim under a
  timestamped `.kittify/.backup-<UTC-ts>[-n]/` (`template/manager.py` `_BACKUP_DIR_PREFIX`).
- `4.0.0rc8_retire_antigravity_workflows` archives to `.kittify/backups/antigravity-workflows/`
  (the only `.kittify/backups/` writer I found; `git grep -n -i backup b5ad5b5cd8^ --
  src/specify_cli/upgrade`).
- `.kittify/.migration-backup/` belongs to the 3.0 canonical-context migration; its rollback
  mis-copied `kitty-specs-backup/` into `.kittify/` (#4763, duplication not loss).
- The 4.0 guide's "look in `.kittify/backups/`, where present" therefore matches one rc8
  migration; the general guard archive is `.kittify/.backup-<ts>/`.

---

## C. Agent-profile, skill and command projection

- **C1. `doctor tool-surfaces --fix` overwrites a user-edited projected profile.** #5677
  (open, reproduced on released v4.0.0rc5): "overwrites a user-edited
  `.claude/agents/<profile>.md` with the regenerated projection. No backup, no consent prompt,
  exit 0"; `upgrade --yes` on the same edit preserves it. Site per issue:
  `tool_surface/providers/agent_profiles.py:478-484` at rc5; at rc9 `repair()` still documents
  "Re-project missing/drifted profiles" (`:449–461`). Files are git-ignored, so an uncommitted
  edit has no history. **CERTAIN** for rc5 by record; rc9 not re-run.
- **C2. `agent config remove <agent>` / `agent config sync`** removed an agent's command
  directory (e.g. user-authored `.claude/commands/**`) by `rmtree`, "gitignored, so
  unrecoverable" (#4907, #2691); fixed `f4a2e63edb`, earliest tag v4.0.0rc5. **CERTAIN** by record.
- **C3. `agent config sync --sync-hooks`** replaced a non-UTF-8 `.claude/settings.json` with a
  lint-only file (#4940, title only read). **CERTAIN** by record title; body not read.
- **C4. Deactivated profile still projected** (#8243, rc9): choice not honoured, see E2.
- Managed copies installed read-only (0444) and the drift-policy test from the PR body:
  **not examined** beyond #5677; ADRs 2026-07-19-2 and 2026-04-08-3 not read.

---

## E. A user's choice silently reverted (not file corruption)

- **E1. Explicit empty selections expanded to shipped defaults.** `charter generate` compiled
  `selected_paradigms: []`, `selected_directives: []`, `available_tools: []` as "apply all
  defaults". Removed by `cd3dc46edb` (earliest tag **v3.1.3**; diff of `src/charter/compiler.py`
  drops `default=sorted(catalog.directives)` and returns `[]`). Present at v3.1.2; start not
  traced. ADR `docs/adr/3.x/2026-04-15-2-…`: "the compiler treated explicit empty selections as
  'apply all shipped defaults'. That behavior is wrong." **CERTAIN** (diff read).
- **E2. Deactivation did not persist.** `charter deactivate` (CLI from `5b594562e1`, earliest
  tag v3.2.0rc32) until the activation ledger (`afff50d447`, earliest tag **v4.0.0rc8**). ADR
  `docs/adr/4.x/2026-10-19-1-…`: "A user who runs `spec-kitty charter deactivate directive D`
  expects D to stay gone. Today it does not" — cascade re-activates, "the one-time rc6 cutover
  reset turns a list equal to the default back into 'absent'", interview and promotion writers
  append ids, org `required_<kind>` overrides silently. Residual on rc9: #8243 (profiles still
  projected). **CERTAIN** by ADR record; the four paths were not each read in code.
- **E3. rc6 cutover resets.** `4.0.0rc6_charter_pack_cutover` step 6
  (`_charter_pack_cutover_resets.py` docstring at rc9): an explicit `activated_<kind>: []` "is
  reset and a warning names the file and the key to set back to `[]`"; a list set-equal to a
  released default list is reset; the released kind gates are reset. First application only.
  Shipped v4.0.0rc6–rc9. The warning is the only trace; `git diff` of `charter.yaml` /
  `config.yaml` at the upgrade commit shows removed keys. **CERTAIN** (module contract read;
  write function not stepped through).
- **E4. Invalid project override silently replaced by the built-in** (#5760, rc9, Op record
  "R (me too)"): the file is untouched, but the built-in is served "under a `source: project`
  label". Choice ignored, not overwritten. **CERTAIN** by record.

---

## F. Glossary

**Looked for, not established.** `glossary.scope.save_seed_file` rewrites
`.kittify/glossaries/<scope>.yaml` (terms re-sorted, only header comments and listed metadata
fields kept; `src/glossary/scope.py:182–230` at rc9), but `git grep "save_seed_file(" ` finds
**no caller** in `src/` at v3.0.0, v3.2.0 or v4.0.0rc9. `glossary resolve` appends events
(`cli/commands/glossary.py:726–740`). No issue in #4915's children concerns glossary files.

---

## G. The 4.0.0 upgrade as landed (`e7ad884e`)

- One migration: `src/specify_cli/upgrade/migrations/m_4_0_0_remove_pack_rendered_commands.py`.
  It **deletes** only (a) command-skill copies of commands Core no longer renders (e.g.
  `.agents/skills/spec-kitty-charter/SKILL.md`) and (b) projected agent-profile files
  (`.claude/agents/<id>.md`, `.codex/agents/<id>.toml`, …), and only when "its manifest records
  it **and** its bytes still hash to the recorded hash", via `guard_destructive_removal`.
  "Any other copy — edited, recorded by no manifest, behind a link, not a regular file — is kept
  untouched and reported as a warning."
- It **never touches** `.kittify/charter/`, `.kittify/charter-packs/`, `.kittify/glossaries/`,
  `.kittify/doctrine/`, `.kittify/overrides/`, `.kittify/config.yaml` (module docstring).
- `incumbent_notice.py`: "checks **existence only** … writes no file and records no
  acknowledgement"; no write or delete call in the file (`grep` for unlink/rmtree/write_text/
  open( returns nothing).
- Commit `5758a51e82` (2026-12-21): the migration "(new on this branch; not in v4.0.0rc9)
  unlinked a proven copy with a raw `target.unlink()`" and was routed through the guard. It is
  an ancestor of `e7ad884e`, not of `eacde182`, and in no tag: **that defect never shipped**.
- Retired-skill and dropped-guide copies ("an edited copy … is kept and reported as a warning",
  spec round 12): stated in the spec and guide; the skills-installer code was **not read**.
- `in_flight.py` not read.

---

## Other records in epic #4915 (outside governance; issue titles/bodies only, code not read)

Fixed in rc5 unless noted: `intake` overwrote a hand-authored `.kittify/mission-brief.md`
(#4910); `research --force` truncated a user-authored `research.md` to 0 bytes (#4926);
`implement` overwrote an existing `.git/hooks/pre-commit` (#4895); `validate-encoding --fix`
mojibaked mixed-encoding Markdown and rewrote binaries (#4896); `safe_commit` moved staged
changes into a stash (#4888); `merge` discarded uncommitted edits to files named `meta.json`
(#4933, rc5/rc6); `consolidate` overwrote or deleted ignored local files (#5392, #5400), removed
a coordination worktree over uncommitted review files (#5965, #5966); `upgrade` of a 2.x
project committed all uncommitted work (#5443); `spec-kitty review` overwrote
`mission-review-report.md` (#7753, fixed `42b1a2338d`). Open at fetch time: #5677, #5871
(consolidate overwrites a customised merge driver), #5905, #3874.

## Looked for and not established

- **The writer behind #5544** (`charter.yaml` "silently rewritten to a 4-line stub"): "The
  writer was not identified"; Op record: "Unverified: no truncating writer found".
- **Any rc-era overwrite of `.kittify/charter/charter.md`** (see B6).
- **A stale-fork deletion of an edited template** (A4): the code refuses it; no report found.
- **Glossary seed or event-log damage** (F).
- **Damage from the rc6 cutover's file move or the rc8 activation-ledger migration**: no issue
  or fix commit found; `m_4_0_0rc8_activation_ledger.py` not read.
- **#7977** (stale direct-write manifest entry): Op record "Unverified".

## Not examined

- 2.x/3.x `charter`/`constitution` `generate` and `sync` writers (`governance.yaml`,
  `directives.yaml`, `metadata.yaml`, `references.yaml`, library files) and their `--force`
  semantics; `charter resynthesize`; `m_4_0_0rc8_promote_interview_selections`,
  `m_3_2_0rc35_strip_selection_config`, `m_4_0_0rc8_project_intent_directive_rename`,
  `_retired_activation.py` (#5321, code-only in the Op record).
- `.gitignore` backfill migrations other than D4 (#6474, #6589 titles only).
- Skill installer drift policy, 0444 installs, ADRs 2026-07-19-2 / 2026-04-08-3.
- Config-key rewrites (`2.0.1_tool_config_key_rename` and later).
- `in_flight.py`; Windows legacy state move under bare `migrate`.
- Whether each tagged version was published; the PyPI release list in
  `_charter_pack_cutover_snapshots.py` says "174 releases from 0.2.20 to 4.0.0rc5".

## Commands (reproduction)

```bash
cd /home/user/open-kitty/spec-kitty
git log eacde182 -i --grep='overwrit\|clobber\|data loss\|destroy\|wipes\|hand-edit\|user-authored' --format='%cs %h %s'
git show 733bc3c5ea:.kittify/evidence/01MA95B0JF84A3GWHXEP62QPQY/evidence.md
git show eacde182:kitty-specs/ownership-boundary-preservation-01M32KEN/{spec.md,data-model.md}
git show v4.0.0rc4:src/specify_cli/runtime/migrate.py            # A1, A2
git show v4.0.0rc4:src/specify_cli/upgrade/migrations/m_3_1_1_charter_rename.py   # D1
git show v3.2.7:src/specify_cli/runtime/migrate.py | grep -n 'path.unlink()\|path.rename(dest)'
git merge-base --is-ancestor 728ce970ca v3.2.7; echo $?          # 1: guard absent at the floor
git show v4.0.0rc9:src/specify_cli/upgrade/floor.py | sed -n 33,36p
git show b5ad5b5cd8^:src/specify_cli/upgrade/migrations/m_2_0_7_fix_stale_overrides.py
git show eacde182:src/specify_cli/upgrade/migrations/m_4_0_0rc8_{retire_stale_mission_template_forks,repair_historical_sweep_overrides}.py
git show v4.0.0rc9:src/specify_cli/upgrade/migrations/{m_4_0_0rc6_charter_pack_cutover,_charter_pack_cutover_resets}.py
git show v4.0.0rc9:src/charter/activation/interview.py | sed -n 440,520p        # B1
git show cd3dc46edb -- src/charter/compiler.py                    # E1
git show e7ad884e:src/specify_cli/upgrade/migrations/m_4_0_0_remove_pack_rendered_commands.py   # G
git show e7ad884e:src/specify_cli/upgrade/incumbent_notice.py
git show -s 5758a51e82; git tag --contains 5758a51e82             # no tag
for c in df5d3b3bce f2eb08cc88 ad32601004 e4a1c75bac 0993007625 728ce970ca c68703be39 afff50d447 cd3dc46edb; do
  echo $c $(git tag --contains $c --sort=creatordate | grep '^v[0-9]' | head -1); done
# issues (saved under /tmp/claude-0/s/180076782443/scratchpad/gh/):
#  4909 5452 5544 7911 7977 4617 7828 4834 4859 4861 4862 4792 3347 4759 4763 4915(+sub_issues)
#  4961 5450 4962 4960 4989 5677 4931 5964 7292 5335 5321 4907 8243
```
