---
okf_version: "0.2"
title: "Operation Front Door: toolguide and practical-knowledge inventory"
description: "What practical knowledge exists on acquiring, installing and operating Open Kitty instruments, how it is reached, whether it is accurate, and the gaps. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door, toolguide, inventory]
related:
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/evidence/source-toolguide-amendment
---

# Operation Front Door: toolguide and practical-knowledge inventory

*Research evidence, 17 December 2026. The report of a delegate started by
the coordinating session for the toolguide amendment (curator lens, profile
curator-carla), kept as it was returned, except for the front matter and
this note. It is not independent of that session. Paths under
`/home/user` and `/opt` are in the research container. The coordinating
session's reading, and the claims it checked, are on the
[design page](../design.md#11-artefact-kinds-and-toolguides).*

*Gap inventory, 17 December 2026. Read-only; nothing authored, nothing changed in any repository.
Unit of work: ad hoc read-only investigation commissioned by the Front Door coordinating session (no Op opened by this delegate; the coordinator holds the unit).*

## 0. Guidance applied

- `spec-kitty agent profile show curator-carla` (RC9 4.0.0rc9, built-in layer): role curator; verbs catalog, organize, classify, audit; avoidance boundary includes "architectural design"; DIRECTIVE_018 (versioned doctrine, no metadata drift). Applied as: classify every source by kind and home, audit accuracy, flag drift; propose no design.
- `spec-kitty charter context --action plan --profile curator-carla --json --no-mark-loaded` in doc-kitty: returned doc-kitty's **docs-site charter**, self-reported INCOMPLETE (8 of 16 policy bullets). Only DIRECTIVE_018 and the generic reference list (DIRECTIVE_028 Efficient Local Tooling, plain-language styleguide) bore on this task. Recorded as a data point: the governed repo's charter is about its docsite, not about this undertaking.
- Charter's definitions of the artefact kinds (spec-kitty-charter @ 8739ebf):
  - **Toolguide**: `docs/glossary/charter/README.md` §Toolguide (l.1016) "tool-specific operational guidance, syntax, and constraints … used by agents and contributors during execution"; §Guide (toolguide) (l.1132) fixes the companion `<id>.guide.md` with H2s Overview / When to use / Setup / Usage / Cautions / Known limitations / References. Schemas: `contracts/packs/schemas/toolguide.schema.json`, `toolguide-guide.schema.json`.
  - **Procedure**: same glossary §Procedure (l.524), a bounded playbook used inside a step; `docs/context/conceptual-model.md` §Procedures.
  - **Styleguide**: glossary §Styleguide (l.914).
  - **Agent profile**: `docs/glossary/governance/README.md` §Profile (l.186).
  - **Skill**: *no glossary entry of its own*. It appears only as a member of the "resources are used" family (glossary l.778; conceptual-model l.167) and as a contract schema `contracts/charter/schemas/Skill.yaml` (pack `skills/<id>.skill.yaml`, prompt or wrapper skill). The product-side definition is RC9's `charter/offering/skills/README.md` ("product-operation layer … how do I operate Spec Kitty"), which separates shipped `spk-*` skills from pack skills.

## 1. Revisions read

| Source | Path | Revision |
|---|---|---|
| Open Packs | /home/user/open-kitty/open-packs | 4e4b2c2 (2026-12-17) |
| Core | /home/user/open-kitty/spec-kitty | 5bac8703 (2026-12-17, shallow) |
| Charter | /home/user/open-kitty/spec-kitty-charter | 8739ebf (2026-12-17) |
| Doc Kitty | /home/user/open-kitty/doc-kitty | 006eba9 (2026-12-17) |
| RC9 installed | /opt/spec-kitty-cli/lib/python3.13/site-packages | spec-kitty-cli 4.0.0rc9 (events 11.5.0, tracker 0.5.2) |
| Wayfinder | /home/user/wayfinder | 63fa17c (2026-12-17) |
| Historical SDD quickstart | /home/user/sddevelopment-be/quickstart_agent-augmented-development | 141d273 (2026-02-14) |

No extra repositories were cloned. Live checks (read-only HTTP): the release index `open-kitty.github.io/spec-kitty/simple/`, PyPI JSON, the three GitHub Pages sites, `git ls-remote --tags` on charter, doc-kitty, open-packs. `gh` REST/GraphQL was refused in this session (GraphQL blocked for Claude Code sessions; repos not attached), so release *assets* were not inspected; tags only.

## 2. Inventory: instrument × need

Legend for discovery: **F** = plain file in a checkout / GitHub; **S** = published site; **C** = needs Core (RC9) to resolve; **Ch** = needs a Charter project/activation; **P** = needs a governed project at a compatible version. Accuracy: **OK** observed correct; **X** observed wrong; **~** partly; **R** relayed only; **U** unverified.

### 2.1 spec-kitty CLI (Core)

| Need | Source (repo:path) | Kind | Discovery | Accuracy |
|---|---|---|---|---|
| Acquire / where published | spec-kitty: `README.md` l.22-31, l.88-107 ("Where Spec Kitty is published"); `docs/guides/how-to/installation/install-spec-kitty.md` l.47 | product doc | F, S (open-kitty.github.io/spec-kitty) | ~ see below |
| Install (pipx / pip, `--extra-index-url`) | same + `install-linux.md`, `install-macos.md`, `install-windows.md`, `install-and-upgrade.md` | product doc | F, S | OK-ish: a merged-index resolve of `spec-kitty-cli==4.0.0rc9` succeeds (deps events 11.5.0 and tracker 0.5.2 from PyPI). Not executed end-to-end. |
| Install (uv, `--index`) | README l.25, l.105; install-*.md; `upgrade-cli.md` l.30, 68, 74 | product doc | F, S | **X observed**: `uv pip compile --prerelease=allow --index <release index>` for rc9 fails: index has only `spec-kitty-events 12.0.0`, RC9 needs `>=11.5.0,<12`; uv's first-index strategy will not look at PyPI. Confirms relayed A.a. |
| Release-index contents | live index | — | S | Observed: packages `spec-kitty-cli` (0.10.8 … 4.0.0rc9 incl. 3.2.7), `spec-kitty-services` (4.0.0rc9 only), `spec-kitty-events` (12.0.0 only); no `spec-kitty-tracker`. Relayed A.a said services "12.0.0"; observed 4.0.0rc9 (minor discrepancy in the relay). PyPI: cli latest 3.2.7 (4.0.0rc3-rc8 present, no rc9), events 11.5.0, tracker 0.5.2. |
| Install from source / git | `install-spec-kitty.md` l.96-106 | product doc | F, S | **X**: points to `github.com/spec-kitty/spec-kitty.git` (former org). Not fetched. |
| Upgrade the CLI | `upgrade-cli.md`, `install-and-upgrade.md` l.68-82 | product doc | F, S | ~ (pipx/pip rows carry the index; uv rows fail as above) |
| Upgrade the CLI (in-product hint) | RC9 `specify_cli/compat/upgrade_hint.py` l.78-100 (`pipx upgrade spec-kitty-cli`, `uv tool install --force spec-kitty-cli`, `brew upgrade spec-kitty-cli`) | product behaviour | C | **X**: no index in any hint, so they resolve from PyPI where nothing after rc8 exists; brew name disagrees with docs (`spec-kitty`). |
| Upgrade a project | `upgrade-project.md`; `install-and-upgrade.md` l.92-125 | product doc | F, S | U (not run; relayed A.c: 3.2.7 `upgrade --yes` exited 1 yet stamped the project) |
| Upgrade floor (<3.2.7) | `docs/migrations/upgrade-floor.md`; RC9 refusal text (observed in open-packs) | product doc + refusal | F, S, C | **X** step 3 `pipx install --force --pip-args=--pre spec-kitty-cli` has no index → PyPI → rc8 at best, not rc9. Steps 1-2 (`==3.2.7`) resolve from PyPI. Relayed A.a: index-only 3.2.7 install unsatisfiable (needs events 6.x). |
| Diagnose / repair install | `diagnose-installation.md`, `tool-surface-upgrade-and-repair.md`; RC9 `spec-kitty doctor`, `verify-setup` (present) | product doc + command | F, S, C | commands exist (observed `--help`) |
| Same, as agent skill | RC9 `charter/offering/skills/spec-kitty-setup-doctor/SKILL.md` + `references/agent-path-matrix.md`, `common-failure-signatures.md`; `spk-admin-setup-doctor`, `spk-admin-upgrade` | native skill + references | C (installed into a project's skill roots by init/upgrade); readable as F inside site-packages | **X**: SKILL.md l.78 `pipx install spec-kitty-cli` (no `--pre`, no index → 3.2.7); description says "Spec Kitty 2.0.11+"; `common-failure-signatures.md` l.214 pins `spec-kitty-events>=6,<7` (RC9 needs 11.x). `spk-admin-upgrade` is 20 lines, no commands. |
| Orientation / which command or skill | RC9 skills `spk-start-here`, `spk-start-command-map` (+ `references/command-map.md`), `spk-meta-skill-map` | native skill | C, P (project skill roots); not installed at user scope (Front Door squad B) | content plausible; reach is the defect (design.md) |
| Operate: Op / dispatch, profile-invocation complete | Core docs (not exhaustively checked); standing orientation (CLAUDE.md); Wayfinder research | product doc / orientation | F | commands exist in RC9 (observed) |
| Operate: execution lanes / worktrees | Open Packs `packs/foundation/toolguides/execution-lanes.toolguide.yaml` + `.guide.md` (tool: spec-kitty) | **toolguide (ecosystem)** | F, S (listed by filename only on open-kitty.github.io/open-packs/packs/foundation/); **not vendored in RC9** | U |
| Harness specifics | spec-kitty `docs/guides/how-to/harnesses/*.md` (claude-code, codex, …) | product doc | F, S | U |

### 2.2 Charter service

| Need | Source | Kind | Discovery | Accuracy |
|---|---|---|---|---|
| Acquire | charter `docs/guides/run-the-service.md` l.27-36 (jar from a `service-v<ver>` release, or `./gradlew :deployable:bootJar`; Java 25) | product doc | F, S (open-kitty.github.io/spec-kitty-charter, 200) | ~ tags `service-v0.1.0-rc.1…rc.5` exist; assets not checked |
| Container | `docs/guides/run-in-a-container.md` | product doc | F, S | states no image is published (#234) — honest |
| Build | `docs/guides/service-build.md` | product doc (contributor) | F, S | U |
| Consult without a mission | `docs/guides/consult-a-charter-without-a-mission.md` | product doc | F, S; needs a running service + token | U |
| Pin packs contract | `docs/guides/pin-the-packs-contract.md` | product doc | F, S | tags `contract-packs-v0.1.0-rc.1…rc.3` exist (matches doc) |
| Charter via Core (the usual path) | Open Packs `docs/guides/use-a-charter-pack.md`, `getting-started.md`; RC9 skills `spk-charter-governance` (+ `charter-command-map.md`), `spk-charter-profile-load` | product doc / native skill | F, S / C | commands `charter fetch`, `doctor charter-packs`, `charter activate --pack --preset`, `charter pack list|validate` exist in RC9 (observed) |
| Toolguide for Charter | — | — | — | **absent** |

### 2.3 Doc Kitty toolkit

| Need | Source | Kind | Discovery | Accuracy |
|---|---|---|---|---|
| Acquire / install `@open-kitty/doc-toolkit` | doc-kitty `README.md` l.46-81; `docs/guides/consumer-setup.md`; `example/docs/guides/install.md` | product doc | F; S only for the example's install page (open-kitty.github.io/doc-kitty/guides/install/); doc-kitty's own `docs/guides/*` are **not published** (adopting/, ops/releasing/ → 404) | U (needs a GitHub token with `read:packages`; not tried) |
| Operate (scaffold, write, find, convert) | `agents/doc-kitty-*/SKILL.md` | native skill (repo-local, plain files) | F only; not installed anywhere | self-declared interim: "retired once open-packs ships `kitty-variation`"; that pack is **not** in open-packs (grep: none) |
| Docs lint | Open Packs `packs/writing/toolguides/common-docs-structural-lint.*` | toolguide (pack asset tool) | F, S; asset path resolution needs C | U |
| Release | `docs/ops/releasing.md`, `ci-cd.md` | product doc (maintainer) | F | U; tags v0.5.0…v0.8.3, src/package.json 0.8.3 (consistent) |
| MCP server | `docs/guides/mcp-server-quickstart.md`, `mcp/` | product doc | F | U |
| Toolguide for Doc Kitty | — | — | — | **absent** |

### 2.4 Open Packs itself

| Need | Source | Kind | Discovery | Accuracy |
|---|---|---|---|---|
| Consume a pack | open-packs `docs/guides/getting-started.md`, `use-a-charter-pack.md` | product doc | F, S (open-kitty.github.io/open-packs) | ~ commands exist in RC9; `getting-started.md` l.27 "If you are on 3.x, run `spec-kitty upgrade` first" conflates project upgrade with CLI upgrade |
| Author / validate / publish / compose | `author-a-charter-pack.md`, `validate-a-pack.md`, `publish-a-pack.md`, `compose-packs.md`, `contribute-a-pack.md`; `packs/pack-authoring` pack | product doc + pack | F, S | U |
| Read guidance without Core | pack YAML + `.guide.md` in a checkout | — | F | readable, but "advice without force"; the site lists toolguide **filenames** without rendering or linking them |
| Governed work in open-packs | `.kittify` at 3.2.5 | — | P | **X observed**: RC9 refuses every governed command there ("works only on projects at 3.2.7 or later") |
| README docs link | open-packs `README.md` l.9, l.78 → `spec-kitty.github.io/spec-kitty-open-packs/` | — | S | U (host blocked in this session); likely stale org (current site is open-kitty.github.io/open-packs) |
| Releases | tags v0.1.0, v0.2.0, v0.2.1 | — | — | U assets |

### 2.5 git / GitHub workflow

| Need | Source | Kind | Discovery | Accuracy |
|---|---|---|---|---|
| Worktrees, stash, force-with-lease, fork PR | Open Packs `packs/foundation/toolguides/git-worktree-pr-workflow.*`; RC9 vendored `GIT_WORKTREE_PR_WORKFLOW.md` | toolguide (third-party: git) | F, S-list; C (vendored copy, `charter context`) | two copies, formats differ (see §4) |
| Commit signing for automation | `git-agent-commit-signing.*` (foundation; RC9 vendored) | toolguide (git) | as above | U |
| GitHub issues / tracker | `github-tracker.*` (foundation; RC9 vendored) | toolguide (gh + GraphQL) | as above | **X in Cloud Kitty**: GraphQL refused in this session (observed); the vendored RC9 copy also advises `unset GITHUB_TOKEN`, which open-packs has since revised |
| Landing PRs | Open Packs `packs/internal/procedures/landing-contributor-prs.procedure.yaml`; pack skill `packs/internal/skills/land-pr.skill.yaml`; projected copies `open-packs/.claude/skills/kitty-land-pr/`, `.agents/skills/kitty-land-pr/` | procedure + pack skill | F; pack skills only project-root; internal pack not vendored by RC9 | U; relayed C: a Lander session did not find it |
| Spec Kitty-managed git | RC9 `spk-admin-git-workflow`, `spec-kitty-git-workflow` (+ `references/git-operations-matrix.md`) | native skill | C, P | U |
| Readable PRs, squad | foundation `procedures/readable-pr-preparation`, `adversarial-squad-deployment` | procedure | F, C (foundation vendored?) | U |
| Cloud session coordination | `packs/internal/procedures/cloud-session-dispatch.procedure.yaml` | procedure | F only (RC9 neither vendors nor resolves internal) | U |
| Cloud-environment facts (proxy, gh limits) | harness `/root/.ccr/README.md` | harness doc | F (environment-only) | outside the ecosystem |

### 2.6 Local tooling (cross-cutting)

| Need | Source | Kind | Discovery | Accuracy |
|---|---|---|---|---|
| rg/fd/jq/yq usage, uv isolation | foundation `efficient-local-tooling.*` (RC9 vendored copy too); DIRECTIVE_028 | toolguide (third-party) | F, S-list, C | U; has no installation/fallback section |
| Installing those tools, fallbacks | historical `doctrine/directives/013_tooling_setup.md` (tool table, versions, apt/brew installs, fallbacks) | historical directive | F (not in ecosystem) | dated (Feb 2026); **not recovered** |
| Tool adoption / review | historical `doctrine/approaches/tooling-setup-best-practices.md`, `templates/checklists/tool-adoption-checklist.md`, `quarterly-tool-review.md` | historical approach / template | F | not recovered; no current analogue found |
| Environment-specific override ("LOCAL_ENV.md bypass check") | historical `doctrine/directives/001_cli_shell_tooling.md` | historical directive | F | pattern not recovered; nearest today is the standing orientation and harness README |
| PowerShell | foundation `powershell-syntax.*` | toolguide | F, C | guide differs heavily between RC9 and open-packs (195 diff lines) |

## 3. Ecosystem vs third-party toolguides (question 2)

All 28 Open Packs toolguides (plus 18 vendored in RC9) were classified.

- **Ecosystem capability**: only `execution-lanes` (tool: spec-kitty) concerns an ecosystem instrument, and it is about one operating mode, not acquisition. Pack-shipped scripts that need Core to resolve: `qa-carrier-lint`, `qa-result-ingest`, `qa-promise-trace-lint` (qa), `common-docs-structural-lint` (writing), `test-quality-triage`, `branded-document-generation` (internal, maintainer-only), `terminology-guard` (internal, "the repository's vocabulary check").
- **Third-party tools**: git ×2 (`git-worktree-pr-workflow`, `git-agent-commit-signing`), gh (`github-tracker`), local tooling, PowerShell, Gherkin, Mermaid, PlantUML, Contextive, SonarQube, mutmut, Stryker, language quality stacks (go, maven, python, rust, drupal), supply-chain stacks (python, java, javascript).
- **No toolguide exists** for: the spec-kitty CLI (acquire/install/upgrade/operate), the Charter service, the Doc Kitty toolkit, Open Packs as a consumed artefact, or the release index.

## 4. Genuine gaps (question 3)

**Absent (exists nowhere):**
1. A toolguide-shaped, instrument-independent account of **acquiring the ecosystem's instruments**: which instrument comes from where (release index vs PyPI vs GitHub release jar vs GitHub Packages npm), with what credential, and what to do when a route is unsatisfiable. Product docs cover each instrument separately; nothing covers the set, and nothing covers the index's dependency gap.
2. Any **toolguide for spec-kitty, Charter or Doc Kitty**. Their product docs exist; no toolguide points at them, so a Charter-aware consumer (or a Receptionist that lists toolguides) finds nothing for the ecosystem's own instruments.
3. **Honest statement of the uv/index failure**: no doc says the uv route is currently broken or that the CLI's own dependencies must be allowed from PyPI with a merged index.
4. A **glossary entry for "skill"** in Charter (only the contract schema and RC9's README define it).
5. Installation/fallback guidance for local tools (historical 013 not recovered); minor.

**Exists but unreachable:**
- RC9 orientation and install skills (`spk-start-here`, setup-doctor) reach only a project where init/upgrade projected them; none observed at user scope (Front Door squad B).
- Open Packs internal procedures and pack skills (`cloud-session-dispatch`, `landing-contributor-prs`, `land-pr`): plain files only; RC9 does not vendor the internal pack; pack skills are project-root only; open-packs itself refuses RC9 (3.2.5). Relayed C shows the consequence.
- Toolguides on the Open Packs site: listed by filename, not rendered or linked.
- Doc Kitty's own guides (`docs/guides`, `docs/ops`) are not on its site; only the example's install page is.
- `execution-lanes` toolguide: in Open Packs foundation, not in RC9's vendored set.

**Exists but inaccurate:**
- Core README and install/upgrade guides: uv route (observed failure).
- Core `upgrade-floor.md` step 3: no index (resolves to PyPI, not rc9).
- Core `install-spec-kitty.md` git install URLs: old `spec-kitty` org.
- RC9 upgrade hints (`upgrade_hint.py`): no index; brew formula name.
- RC9 `spec-kitty-setup-doctor` skill: PyPI install, "2.0.11+", events 6.x in references.
- RC9 vendored `github-tracker` guide: older auth advice; GraphQL unusable in Cloud Kitty.
- Open Packs `getting-started.md`: "run `spec-kitty upgrade`" for a 3.x CLI.
- Open Packs README docs badge/link: old host (unverified).
- Doc Kitty `agents/README.md`: interim status tied to a pack that has not shipped.

## 5. Duplication and disagreement (question 4)

| Topic | Copies | Disagreement |
|---|---|---|
| Install/upgrade spec-kitty | Core README; `install-spec-kitty.md`; `install-and-upgrade.md`; `upgrade-cli.md`; per-OS guides; `upgrade-floor.md`; RC9 `upgrade_hint.py`; RC9 setup-doctor skill; RC9 refusal text; Open Packs `getting-started.md` | Index present (docs) vs absent (hints, skill, floor step 3); uv `--index` vs pip `--extra-index-url` behave differently; brew `spec-kitty` vs `spec-kitty-cli`; "pipx is preferred" consistent |
| Five foundation toolguides | Open Packs `packs/foundation/toolguides/*` vs RC9 `packs/built-in/toolguides/*` | Format (RC9 UPPER_CASE.md with `packs/built-in/...` guide_path vs `<id>.guide.md` H2 form); substance drift in `github-tracker` (auth) and `powershell-syntax` (large); yaml diffs 8-46 lines each. RC9 is the copy `charter context` serves |
| Land-PR / triage / semi-auto skills | `packs/internal/skills/*.skill.yaml`; projected `open-packs/.claude/skills/kitty-*` and `.agents/skills/kitty-*` | not diffed; projections tracked in repo |
| Spec Kitty operating skills | RC9 `charter/offering/skills/*` vs open-packs `.agents/skills/spk-*`, `spec-kitty-*` (3.2.5-era projections) | not diffed; relayed A.b says command skills have drifted |
| Doc Kitty operating guidance | `agents/doc-kitty-*` vs `doctrine/kitty-variation/` (staged, unshipped) | self-declared transitional |
| Local tooling | historical 001/013 vs DIRECTIVE_028 + `efficient-local-tooling` | recovered in part; install/fallback dropped |

## 6. Limits

- Install routes were checked by dependency resolution (`uv pip compile`), not by installing; nothing was installed.
- Release assets (Charter jar, pack archives, Doc Kitty package) not inspected: GitHub API unavailable here; tags only.
- `spec-kitty.github.io` host blocked; old-org links unverified.
- Core docs were sampled (installation, migrations, harness list), not read in full; Op/dispatch documentation in Core not audited.
- Projected skill copies in open-packs were not diffed against RC9 or their pack sources.
- Relayed items (A.a-A.c, B, C) are marked; A.a was reproduced for RC9 only (3.2.7 index-only not re-run), with one discrepancy (services version).
- Timebox ~30 min; one curator lens, no opposed lens.
