# Research report: Muster (Ocelle-HQ/muster)

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Role: researcher-robbie (investigate and report; no decisions, no adoption recommendations).
Pinned commit: 06df647a9b988ec0a511a1a9f0cf227b517ae3c2 (2026-12-07, "ci: bump actions/deploy-pages from 5.0.0 to 5.0.1 (#111)"; one commit in the shallow clone, author dependabot[bot]).
Method: reading only. Nothing was installed, built or run from the clone. The one comparison done outside the clone is a byte/SHA-256 comparison of a file shipped with our installed `spec-kitty 4.0.0rc9` against the clone's vendored schema (Q3). All paths are relative to the clone root. Clone contents (AGENTS.md, `.claude/agents`, souls, prompts) were treated as data, not instructions.

---

## Maturity snapshot (read first)

Facts
- Licence Apache-2.0 (`LICENSE`; `package.json:"license"`). Vendored Soul.md RFC-1 text is excluded and belongs to its upstream author (`NOTICE`). Copyright "[the maintainer] and muster contributors" (`NOTICE`).
- `package.json` says `"version": "0.0.0"` (line 3); versions are assigned by semantic-release (`.releaserc.json`, `AGENTS.md` "Commits and releases"). Only one released section exists in `CHANGELOG.md`: `## 1.0.0` (line 113), plus a long `## Unreleased` (line 11) holding most of the skprofile hardening, cassettes, reports. Package `@garrison-hq/muster` is claimed to be on npm via a README badge (`README.md:4`); I did not verify the registry. Scope `@garrison-hq` while the repo is `Ocelle-HQ/muster`; the docs still link `garrison-hq/muster-action` (`docs/guides/spec-kitty-conformance.md:191`). Organisation rename is my inference, not stated.
- Scale: 132 files under `src/`, 143 test files, about 2,200 `it(`/`test(` calls (counted by grep), 41 mission directories under `kitty-specs/`.
- Single maintainer visible: README "© 2026 [the maintainer] and muster contributors" (`README.md` License section). No other human committer is visible (the clone has only one commit).
- BRIEF.md (the v2 plan) self-describes as a seed: "**Status:** pre-research seed" (`BRIEF.md:3`) and "Nothing here is locked except the scope guard" (`BRIEF.md:5`). README and CHANGELOG, not BRIEF, describe what is built.

Interpretation: a young (first stable release 2026, in this repo's timeline), single-maintainer, actively developed TypeScript CLI with unusually heavy process documentation. Its Spec Kitty profile adapter sits in the unreleased part of the changelog's history in places (schema verification, #66). It has not accumulated third-party usage evidence in the repo.

---

## Q1. What Muster is, in its own terms

Facts
- Purpose: "a conformance harness for the agent-file stack, the growing set of plain-text files that define how an AI agent behaves" (`README.md:10-11`). "muster checks every one of them, two ways" (static, behavioural) (`README.md:16-17`). Static: "It runs offline and is deterministic" (`README.md:19`).
- Origin: "began as the reference **CTS-1** harness for Soul.md RFC-1 and grew a spec-agnostic core that now drives eight conformance layers plus cross-layer composition" (`README.md:22-24`).
- Intended user: someone who writes agent files (persona, skills, SOP, tools, memory, heartbeat, A2A card, Spec Kitty profiles) and wants conformance evidence. The blog says: "a file that parses is not the same as a file the model follows ... Validation tells you the file is well-formed. It says nothing about behavior." (`blog/muster-1.0.0.md:20-24`).
- Vocabulary (each from source):
  - layer: one artefact kind plus its adapter (table at `README.md:38-51`).
  - adapter: self-contained per-layer module under `src/adapters/`; the core is "spec-agnostic" and "adapters at the edge" (`README.md` Repository layout; `BRIEF.md` carried-over constraint 1).
  - manifest: per-run YAML/JSON input listing cases and paths; "Paths inside a manifest resolve relative to the manifest file" (`README.md` Quickstart). Every `<layer> run` takes one.
  - static / behavioural: offline deterministic file checks vs "grades a bring-your-own model against what each file declares ... against any OpenAI-compatible endpoint" (`README.md:19-22`).
  - CTS-1: Conformance Test Suite 1 for Soul.md RFC-1; fixture corpus in `cts/` (Appendix F layout) with `cts/manifest.yaml` mapping nine §25.2 categories (header comment, `cts/manifest.yaml:1-30`). This is Soul.md-specific, not a generic corpus.
  - soul / Soul.md: a persona file format, RFC-1 by third party rokoss21 (`README.md` badge; `NOTICE`). `souls/voice-frontdesk/` is muster's own example soul (`NOTICE`: "original works authored for this project").
  - behave: `muster behave run`, k-of-n graded multi-turn persona conversations; `behave/voice-frontdesk.yaml` plus committed results in `behave/results/` (README there).
  - k-of-n: "each case runs `runs` times (default 3) and passes iff at least `pass_threshold` (default 2) runs pass. An errored run counts as a failed run." (`site/src/content/docs/guides/behavioral-conformance.md:28-31`).
  - discrimination control: a deliberately unpassable case proving the grader can fail, e.g. `max_words: 0` (`behave/results/README.md`; `BRIEF.md` constraint 6). Also a clean-fixture control for static suites (`docs/rubric/spec-kitty-profile-taxonomy.md`, "Discrimination Controls Policy").
  - rubric / taxonomy: muster-authored documents under `docs/rubric/` that findings cite, tagged `[NORMATIVE]` / `[CONVENTION]` / `[MUSTER-OWN]` (`docs/rubric/spec-kitty-profile-taxonomy.md` Introduction).
  - cassette: VCR-style record/replay of model exchanges (`docs/guides/cassette-migration.md:7`).
  - benchmark: `benchmark/run.sh` runs the `behave` suite over a list of models in `benchmark/models.tsv`; `benchmark/aggregate.py` aggregates (see Q4).
  - briefings: `briefings/*.md` are planning notes addressed to "the user, to drive muster via spec-kitty" (`briefings/muster-github-action.md:3`), not product documentation.
  - "qualification": not found as a Muster term. The word used throughout is "conformance". The phrase "static and behavioural qualification" in the brief to me is the requester's wording, not Muster's.
  - "muster" the project name is not defined as an acronym or metaphor in what I read; "muster" as verb or noun is not otherwise defined. Not found.

Interpretation: Muster is a conformance and evaluation harness oriented to published or de-facto file specs (Soul.md RFC-1, agentskills.io, agents.md/OpenClaw, A2A, Spec Kitty). Its "static" half is spec conformance linting; its "behavioural" half is model evaluation. Neither is a governance mechanism.

---

## Q2. Static qualification

Facts
- Artefact kinds and formats (README table, `README.md:38-51`): Soul.md (RFC-1); `SKILL.md` (agentskills.io); `AGENTS.md` in the "OpenClaw SOP" sense (rule-text presence, precedence, tool drift); `TOOLS.md`; `MEMORY.md`/`USER.md`; `HEARTBEAT.md`; A2A Agent Card JSON; Spec Kitty `*.agent.yaml`; cross-layer composition.
- Not found as checked artefacts: Claude Code agent definition files (`.claude/agents/*.md`) as a lint target, generic prompts, MCP config files. `src/` greps for `.claude/agents` hit only comments and the projection-drift check (`src/adapters/spec-kitty-profile/projection.ts:4`, `identity.ts:4`). MCP appears only as "offline MCP Tool shape and canonical pins" for tool lists (`docs/rubric/index.md`, `tools-mcp-pinning.md`; CHANGELOG #146 `tools pin`).
- AGENTS.md handling is the OpenClaw SOP interpretation: static check "confirms each rule in the manifest has matching text in the document, flags precedence that is left undefined, and detects drift between the tools the SOP names and the tools the environment actually offers" (`site/src/content/docs/reference/layers.md`, SOP section). The rules to look for come from the manifest, not inferred from the file.
- Schemas/rules: each layer cites a source: upstream clause where one exists, else muster's own rubric (`BRIEF.md` constraint 5; `docs/rubric/index.md`). Skills rules cite agentskills.io and an Anthropic docs URL (`src/adapters/skills/validate.ts:24`), including a reserved-word rule on "anthropic"/"claude" in names (`validate.ts:217-221`).
- Finding shape (skprofile): `{kind, profileId, path, message, severity: "error"|"warning", source:{normative}}` (`src/adapters/spec-kitty-profile/findings.ts`). For other layers the shape differs per adapter; the unified report envelope is `schemas/report-v1.json` (see Q6).
- Severity model: two levels, error and warning (`findings.ts`); `ok` is true iff no error-severity finding (`index.ts`, `AdapterResult`). Global `--mode <strict|permissive>` (default strict) (`README.md` Quickstart; `static-conformance.md` "Strict vs permissive"), which for Soul.md downgrades some errors to warnings.
- Exit codes: "`0` conforming or all passed, `1` violations or at least one case failed, `2` execution error (unreadable or invalid manifest)" (`README.md` Quickstart). The guide admits the contract is not uniform per adapter (`docs/guides/spec-kitty-conformance.md` §3; recorded gap RG-007, status tracked-defect).

Interpretation: The static half is per-spec conformance linting with citations to a source. It is broad across "agent-file" kinds but covers neither harness-native agent files (Claude Code agent .md) nor MCP config as targets, apart from the Spec Kitty projection hash check.

---

## Q3. Spec Kitty profile validation specifically

Facts: what is validated (command `muster skprofile run <manifest>`; adapter `src/adapters/spec-kitty-profile/`; rubric `docs/rubric/spec-kitty-profile-taxonomy.md` v1.2.0, dated 2026-07-27)
13 finding kinds (`findings.ts`):
1. `schema-conformance-violation` (error): Ajv draft 2020-12 against a schema file (`schema.ts`).
2. `profile-parse-error` (error): malformed YAML; cites the literal "structural: malformed *.agent.yaml" (`index.ts`).
3. `handoff-unresolved` (error) and `handoff-asymmetric` (warning): `collaboration.handoff-to/-from/works-with` entries are treated as role names, not profile-ids (`handoff.ts` header; rubric §3.1 `[MUSTER-OWN]`, §3.2 `[MUSTER-OWN]`).
4. `reference-unresolved` (error), `reference-not-activated` (warning), `activation-config-unrecognized-shape` (warning): directive/tactic/toolguide/styleguide references must resolve to files under a `doctrineRoot` by filename rules (rubric §4.1 `[CONVENTION]`); optional activation check against a flat `activated_directives`/`activated_tactics` file (§4.2/§4.3 `[MUSTER-OWN]`).
5. `context-source-missing` (error): `context-sources.*` entries must exist on disk (§5.1 `[CONVENTION]`).
6. `profile-id-illegal`, `profile-id-filename-mismatch`, `profile-id-collision` (errors): id charset `^[a-z0-9-]+$`, length at most 64 (§6.2 "no upstream basis at all"), id equals filename stem, no duplicate ids (§6).
7. `projection-output-missing` (error), `projection-hash-drift` (warning): recomputes SHA-256 of the source `*.agent.yaml` and of the projected native file (e.g. `.claude/agents/<id>.md`) and compares to `.kittify/agent_profiles_manifest.json`; matches by `profile_urn`, not `source_path` (`projection.ts` header; rubric §7). Skipped entirely if no `projectionManifestPath` is given (`projection.ts`, `checkProjectionDrift`).
- It does not read the content of referenced doctrine files: "never parses or validates the *content* of the referenced doctrine file" (rubric §4.1).
- Behavioural checks for profiles: none in the adapter. The adapter header says it "has no behavioral half at all" (`index.ts`, `RunOptions` comment); README marks "(static-only)" (`README.md:48`). A separate rubric `docs/rubric/spec-kitty-behavioral-axes.md` (v1.1.0) "is **not** consumed by" the adapter and was written for a downstream mission "MOES-Media/spec-kitty#24" (its Introduction, lines 12-20; also `docs/rubric/index.md`). Per `docs/guides/spec-kitty-conformance.md:191`, "M4 is closed. M6 and M8 remain open." Whether those upstream behavioural manifests are usable I did not verify.

Facts: which schema, where it comes from, how it is pinned
- Manifest requires `schemaPath`, `schemaSha`, `doctrineRoot`, `profilesDir` (`manifest.ts`, `SkProfileManifest`). The schema is NOT bundled in `src/` or `dist`. Copies live in `examples/skprofile/agent-profile.schema.yaml` and `fixtures/skprofile/agent-profile.schema.yaml`. Both are described as "Vendored copy ... byte-identical to the upstream file at that SHA" below a muster-added header (`examples/skprofile/agent-profile.schema.yaml:1-15`). `package.json` `files` ships `examples` (so the example copy ships) but not `fixtures/skprofile`.
- Upstream identity: repo `Priivacy-ai/spec-kitty`, path `src/doctrine/schemas/agent-profile.schema.yaml` (`schema.ts:44`, `SCHEMA_UPSTREAM_PATH`). Finding citations are built as `https://github.com/Priivacy-ai/spec-kitty/blob/<schemaSha>/src/doctrine/schemas/agent-profile.schema.yaml` (`schema.ts`, `schemaNormativeSource`).
- Pins: a hard-coded allow-list of exactly two commits in `schema.ts:53-62`:
  - `ebfbaddd653789417f89b040320ccfe452f15424`, accepting three exact-byte SHA-256 digests (canonical upstream blob `8111d195...c6ff` plus the two muster-annotated local copies);
  - `c425bc188995b5b9a04bece05b511ba81896ce7f`, accepting only the canonical digest.
- Enforcement: `unknown schemaSha: ${schemaSha}; use a supported upstream commit` (`schema.ts:70`) and `schema digest mismatch at ${schemaPath}: SHA-256 ${digest} is not trusted for ${schemaSha}` (`schema.ts:74`). Per the mission spec `kitty-specs/verify-vendored-schema-01M8PFHJ/spec.md` FR-003 these are exit 2 before any report; "A new arbitrary commit, even paired with recognized bytes, exits 2" (SC-002). CHANGELOG (Unreleased, Fixed): "`muster skprofile run` now rejects an altered schema file or an unknown commit before emitting findings" (`CHANGELOG.md:79-81`).
- Drift handling policy: `docs/rubric/spec-kitty-profile-taxonomy.md` §1.1: "an upstream schema change is a deliberate, reviewed version bump of the manifest's pinned SHA, never a silent behavior change". The mechanism for adding a new schema revision is a code edit to the allow-list plus a documented review procedure (spec FR-004 "Document the review/update procedure"). There is no automated upstream tracking, no fetch, no version negotiation: "No credentials, upstream checkout, Git executable, API call or download is needed at runtime" (spec NFR-001).
- The schema's own version marker: `$comment: 'schema-version: 2 — roles list support added; legacy 1.0 remains accepted'` (`examples/skprofile/agent-profile.schema.yaml`, first lines after header).
- Spec Kitty version context: muster is itself developed with Spec Kitty `3.2.5` (`.kittify/metadata.yaml:6`), not 4.x. The "projection" feature it re-verifies is read from a `.kittify/agent_profiles_manifest.json` `schema_version: 1` shape (`projection.ts`, `ProjectionEntry`). The rubric admits upstream keys that manifest by `output_path`, and muster deliberately keys by `profile_urn` (rubric §7.1 `[MUSTER-OWN]`).

Fact from my own comparison (not a muster run; limited to a file read and sha256sum)
- Our installed Spec Kitty (`spec-kitty-cli version 4.0.0rc9`) ships its schema at `/opt/spec-kitty-cli/lib/python3.13/site-packages/charter/offering/schemas/agent-profile.schema.yaml`: 7,946 bytes, SHA-256 `69011611...a906d0`. Muster's canonical blob is 8,666 bytes, `8111d195...c6ff` (verified by stripping the vendoring header from `examples/skprofile/agent-profile.schema.yaml`). A diff shows differences: `$id` host changed (`spec-kitty.dev` to `spec-kitty.ai`); the `agent_context_sources` definition and the `context-sources` property present in muster's pinned schema are absent in the RC9 file; a `preferred model` description was added in RC9; and the path moved from `src/doctrine/schemas/` to `charter/offering/schemas/`.
- Consequence, by reading `schema.ts:69-75` (not by running it): pointing muster's `schemaPath` at the RC9 file would not match any trusted digest, so it would exit 2; there is no manifest-level trust override (spec C-002: "add a manifest-supplied trust override" is excluded). Muster's `context-sources.ts` check also targets a field the RC9 schema no longer defines. I did not look for further drift in profile files themselves.

Interpretation: Muster's Spec Kitty profile validation is pinned to two historical Spec Kitty schema revisions, with a deliberately closed trust list and no drift tracking. Against the RC9 schema in our environment, the adapter as pinned would refuse to run until someone updates the allow-list in code. The set-level checks (handoff, references, ids, projection) are Muster's own interpretations and are labelled as such in its rubric. Only the schema check and the §7.2/§7.3 severities claim upstream grounding.

---

## Q4. Behavioural qualification

Facts
- Mechanism: scenario turn lists run against an OpenAI-compatible `/chat/completions` endpoint, transcripts graded by deterministic graders (word counts, content assertions) for the persona layer: "There is no fuzzy 'LLM-as-judge' for subjective qualities" (`behavioral-conformance.md:22`). Three axes: verbosity, brief refusals, dynamic state shift (same file).
- Other layers add judges: the SOP layer uses an LLM judge with order-swap (`src/adapters/openclaw-sop/judge.ts`; recorded gap RG-008: "a k-of-n run passes if *either* the 'Answer A' or 'Answer B' order-swap call voted PASS" `docs/rubric/recorded-gaps.md`, tracked-defect). Memory-utilization uses lift measured across arms (with memory, without, scrambled), with confidence/statistics (`docs/rubric/memory-utilization-taxonomy.md`; `docs/guides/spec-kitty-conformance.md` memory-utilization paragraph: six probes x five runs x three arms = 90 chat requests).
- Models/harnesses: any OpenAI-compatible HTTP endpoint (Ollama, NVIDIA NIM, OpenAI) (`README.md:170-176`); A2A live endpoints for agent cards. No Claude Code, no harness execution: muster does not run agent harnesses ("Not an agent framework or runtime. muster runs *tests against* agents; it never hosts, schedules, or operates one." `BRIEF.md:100-101`). So "behaviour" means model behaviour under a prompt assembled from the file, not an agent harness doing real work.
- Determinism: k-of-n absorbs noise; temperature left at provider default (`behavioral-conformance.md:29-31`). Cassette replay makes verdicts reproducible without a provider; replay results carry `replayed: true` and "A result marked `replayed: true` certifies the grading of those recorded responses. Assessing current model behavior requires fresh execution." (`docs/guides/cassette-migration.md:7`; CHANGELOG:65-67 "a cassette-backed CI green can never be mistaken for a live-endpoint conformance pass").
- Cost: request planning, not cost: `--plan` and `--max-requests N`; "These counts measure requests; token use and monetary cost depend on the provider." (`behavioral-conformance.md:77`).
- Benchmark: `benchmark/run.sh` loops over `benchmark/models.tsv` (NIM, OpenRouter models; a header comment notes exit 1 is expected from the xfail control) running `behave/voice-frontdesk.yaml`; `benchmark/aggregate.py` aggregates. No `benchmark/results/` directory is committed in the clone (only `behave/results/` with two runs, dated 2026-06-11: NIM llama-3.1-8b and OpenAI gpt-4o-mini; both pass the three real cases and fail the control as designed; `behave/results/README.md`). The local Ollama run is recorded as "pending environment".
- Comparison across runs: `skills compare` (competing descriptions) and `skills diff` (before/after description edit, tuning vs held-out splits) (`README.md:127-131`; CHANGELOG #139, #156). The README's example says "both versions can score 3/6 while tracking improves and returns regresses" (README after Quickstart commands).
- Not implemented for Spec Kitty profiles: no behavioural qualification of profiles (see Q3).

Interpretation: behaviour is measured at the prompt-to-model level with k-of-n voting, controls and optional replay. Its repeatability comes from mitigation (voting, cassettes), not determinism. The evidence in-repo for live behaviour is small (one suite, two models, one date).

---

## Q5. What it does NOT claim; gating

Facts
- Stated limits:
  - "Validation tells you the file is well-formed. It says nothing about behavior." (`blog/muster-1.0.0.md:23-24`).
  - Replay verdicts describe the captured exchanges only (`cassette-migration.md:7`); "The provenance model identifies the **requested** model; it cannot authenticate the serving model." (same line).
  - `BRIEF.md:91`: "k-of-n grading; an errored run counts as a failed run ... Flaky endpoints cannot manufacture conformance."
  - Scope guard: "Not a prompt optimizer or generator. It reports violations; it does not rewrite files." (`BRIEF.md:102`).
  - A register of its own known weaknesses, `docs/rubric/recorded-gaps.md`: RG-003 (should-trigger axis gives the same rate for a placeholder description as a purpose-built one), RG-004 (accepted false negatives: "paraphrase conflicts with zero shared word stems are systematically missed"), RG-008 (judge leniency), RG-009 (`xfail` is a naming convention), RG-010 (skills static cases once ignored `expectations.violations`). Several are `tracked-defect`.
  - Skprofile rubric tags provenance honestly: §6.2 length ceiling has "no upstream basis at all"; §7.1 matching key is "muster's own deliberate improvement"; the handoff-as-role-names reading is "muster's own interpretive reading" (rubric §3.1, §6.2, §7.1).
- Gate language: the blog states "you can drop it into CI as a hard gate and trust the result. No network, no flakiness, same bytes every time" for the static check (`blog/muster-1.0.0.md:34-35`). Muster's own CI uses exit codes plus a SonarCloud quality gate (`.github/workflows/ci.yml`; `sonar.qualitygate.wait=true`). `briefings/muster-github-action.md` plans a consumer Action in a separate repo `garrison-hq/muster-action`, where a consumer "gates its CI" (line 5), with a `fail-on: never` option for report-only runs (section 3, `fail-on`). The briefing is a plan; whether that Action exists I did not verify (`docs/guides/spec-kitty-conformance.md:191` lists "M8" at `garrison-hq/muster-action` issue 2 as "open").
- SARIF: not emitted. The briefing says "muster emits exit-code + `--json` only; **no SARIF anywhere**" (`briefings/muster-github-action.md` D3). In-tree, formats are JSON, Markdown, JUnit; tests reject `sarif` as unsupported (`tests/report/writer.test.ts:85`). The report model follows SARIF concepts but is a separate schema (`docs/rubric/report-evidence-model.md:54`).
- No document I read tells users not to use it as a gate; the posture is the opposite for static checks, while behavioural exit-1 is described as expected for the control case (`benchmark/run.sh` header).
- Explicit warning about "checks that pass without the intended benefit": not found as a stated theme beyond the controls and limits above. The blog "Your AGENTS.md is valid. Your agent still breaks the rules." is the closest public statement (`blog/muster-sop-behavioral.md`, title and description).

Interpretation: Muster is honest at the document level about the static/behavioural gap and about its own rubric provenance, and it ships a gap register. It still markets the static half as a trustworthy hard CI gate. For Spec Kitty profiles, "pass" means: schema-valid against one of two pinned historical schemas, and consistent with Muster's own relational rules.

---

## Q6. Inputs and outputs as an instrument

Facts
- CLI: `muster check|resolve|cts run|behave run|skills run|skills compare|skills diff|sop run|tools run|tools pin|memory run|memory-utilization run|heartbeat run|a2a run|skprofile run|crosslayer run|report merge` (README, CHANGELOG, cli.md). Global `--mode`, `--json`. Install: `npm install -g @garrison-hq/muster`, Node 22+ (`README.md:55-60`).
- Reports: `--report <dir>` with `--report-format json|md|junit` (comma list), `--report-include-transcripts`, `--report-include-timing` (`site/.../reference/cli.md:38-51`); available on `skprofile` too (cli.md:38-40). Versioned JSON envelope `schemas/report-v1.json` (`schemaVersion: "1"`), with rule catalog, fingerprints, nativeSeverity (see `fixtures/report/skprofile.json`). `report merge <dir>` combines a CI run's reports (CHANGELOG #157).
- Offline vs network: static layers need none (`layers.md` intro); behavioural cases run only when an endpoint is configured and are otherwise "skipped and recorded as skipped, not counted as failures" (`layers.md:10`). Exceptions: `behave` has "NO static-only mode" (`spec-kitty-conformance.md` §1.2) and `sop` "fails if it attempts a behavioral check without a source" (`README.md:35-36`).
- Directory of artefacts it does not own: possible in principle through the manifest. For skprofile you supply `profilesDir`, `schemaPath`, `doctrineRoot` (`manifest.ts`) and need a manifest with at least one case (`validateManifest`: "cases must be a non-empty array"). There is no "scan this directory with defaults" mode; muster does not discover files by itself. For example, `examples/skprofile/manifest.yaml` is 3 profiles dirs/paths plus `cases`. `profile.ts` `loadProfileSet(profilesDir)` loads `*.agent.yaml`.
- Credentials: env only; "There is deliberately no key flag, no key file, and no key field in any manifest" (`README.md:189-190`).

Interpretation: usable as a read-only instrument run from outside the artefacts' repo, given a hand-written manifest per layer. Output is structured and machine-readable (JSON/Markdown/JUnit), not SARIF.

---

## Q7. Coupling and extension

Facts
- Does it need Muster's own formats? For third-party artefacts, no: it checks Soul.md, SKILL.md, AGENTS.md, TOOLS.md, MEMORY.md, A2A cards and Spec Kitty `*.agent.yaml` as published by their own communities. Souls are one of those targeted formats (Soul.md RFC-1), not a Muster invention (`NOTICE`).
- What you must adopt: Muster's manifest format per layer (e.g. the SOP manifest names the rules to look for in AGENTS.md; skprofile needs `schemaSha`), and for SOP, TOOLS/MEMORY/HEARTBEAT (convention-only layers) muster's own rubric defines what counts as a violation (`BRIEF.md` "Not every layer has a normative spec"; `recorded-gaps.md` RG-006: four adapters lack a published rubric).
- Extension: new layer = new adapter under `src/adapters/<x>/` with a core-to-adapter boundary enforced by tests (CONTRIBUTING.md; README Repository layout). `skprofile` "Does not implement `SpecAdapter`" and instead follows a manifest-runner shape (`index.ts:7`), so the adapter contract is not uniform. There is no plugin or runtime extension mechanism visible; extension means a code change in the repo (README: "every conformance behavior traces to a section of the spec it enforces").
- Adding new schema revisions for skprofile is a source edit to `schema.ts` (Q3).

Interpretation: coupling is to Muster's manifests and its pinned schema allow-list, not to a Muster artefact format. A new artefact kind is a fork-or-contribute change.

---

## Q8. Relationship to Spec Kitty, Ocelle-HQ/studio, other projects; maintenance; contents

Facts
- Built with Spec Kitty: `kitty-specs/` (41 mission dirs, each with spec/plan/tasks/status events/acceptance-matrix, e.g. `kitty-specs/spec-kitty-profile-adapter-01KYG7KR/`), `kitty-ops/` (about 60 `.jsonl` Op/invocation records plus `lifecycle.jsonl`), `.kittify/` (charter, doctrine, `agent_profiles_manifest.json`, `metadata.yaml`: `spec_kitty: version: 3.2.5`, initialised 2026-06-10) and `.claude/agents/*.md` (21 projected profiles such as `researcher-robbie.md`, `architect-alphonso.md`, plus project-local `adapter-implementer`, `adapter-reviewer`). README says so: "built with a spec-driven, multi-agent workflow. The complete trail for every layer ... is preserved under `kitty-specs/`" (`README.md` "How it was built"). Sample `kitty-ops` record: `profile_id: "researcher-robbie"`, `action: "specify"` (`kitty-ops/01KX23XGPFWP6AKVF3N7M1DJ0S.jsonl`).
- Muster's skprofile adapter is Muster checking Spec Kitty's profile files, written by the same author. The Spec Kitty-side programme references live at `MOES-Media/spec-kitty` issues #24/#25 and `garrison-hq/muster-action` #2 (`docs/guides/spec-kitty-conformance.md:191`). The pinned schema upstream is `Priivacy-ai/spec-kitty`. How `MOES-Media/spec-kitty` relates to `Priivacy-ai/spec-kitty` is not stated; not found.
- Ocelle-HQ/studio: not found. `grep -i studio` in non-kitty-specs files returns nothing relevant; the only "Ocelle" hits besides the org URL are `sonar-project.properties` (`sonar.organization=ocelle-hq`) and kitty-specs prose about an "Ocelle landing review" (`kitty-specs/skill-description-comparison-01M8PKP0/tasks.md:70`, "independent Ocelle landing review"; "Ocelle Land" in `cassette-sop-crosslayer-01M8PVA7/reviews/pr.squad.md:11`), which suggests an Ocelle-side landing process. No link to a project called studio.
- Maintainer: [the maintainer] (NOTICE, README). Organisation: Ocelle-HQ (repo URL); earlier `garrison-hq` (npm scope, internal docs, `.kittify/metadata.yaml` path `/home/[the maintainer]/dev/garrison-hq/muster/`).
- Vendored contents: `vendored/openclaw-sop/{agentdojo,deepset,gandalf,injecagent}` (adversarial-prompt corpora for SOP probes; I did not inspect contents or licences); `.kittify/reference/soul-spec.md` (Soul.md RFC-1 text, pinned at spec version 1.0.0-rc1, upstream `rokoss21/soul.md`, per `NOTICE`); `examples/skprofile/` and `fixtures/skprofile/` schema copies pinned at SHA `ebfbaddd...` (Q3); `skills-lock.json` (506 bytes; not read in depth).

Interpretation: Muster is both a product under test of Spec Kitty process (a worked example) and a consumer of Spec Kitty's profile format. The Spec Kitty linkage is real but one-directional in code: Muster has no import of Spec Kitty ("no import from `src/core/` or from `spec-kitty`", repeated in module headers, e.g. `schema.ts:15`).

---

## Q9. Evidence quality

Facts
- Tests: `tests/skprofile/` has 9 files (cli, context-sources, fixtures, handoff, identity, manifest, projection, references, schema), about 2,100 lines in total. Fixtures: `fixtures/skprofile/clean|broken/...` with one rigged violation per kind (rubric "Discrimination Controls Policy") and a clean control; example manifest comment: "the one guaranteed fully-clean run" (`examples/skprofile/manifest.yaml:1-3`). Whole suite "fully offline" (`README.md` repo layout). CI runs typecheck, build, tests and a CLI smoke on Soul.md (`.github/workflows/ci.yml`); the CI smoke does not include `skprofile run`.
- Honest note inside the example manifest: the CLI run could not be done in the work package that wrote the fixture; "live exitCode: 0 ... confirmation is deferred to WP03's T020" (`examples/skprofile/manifest.yaml:20-27`).
- CTS: `cts/` has 50 files; `cts/manifest.yaml` maps nine §25.2 categories with discrimination notes. This is the Soul.md RFC-1 suite only; no CTS for Spec Kitty profiles or the other layers in `cts/` (the other layers use `fixtures/` and `examples/`).
- Benchmark/behaviour: `behave/results/` (two live runs, 2026-06-11; README says "muster 0.1.0"). `benchmark/` scripts exist, results not committed.
- Real-artefact findings: `fixtures/report/skprofile.json` shows two `reference-not-activated` warnings on the example fixture (a muster-authored fixture, not an upstream profile set). The docs mention a "recorded historical real-profile manifest" against `c425bc18...` (verify-vendored-schema spec) and Spec Kitty built-in profiles as the basis for the role-name reading (rubric §3.1 "verified directly against the shipped built-in profile set"). No published report of running muster over Spec Kitty's built-in profiles found.
- Dogfooding: `.kittify/agent_profiles_manifest.json` and the `.claude/agents` projection exist in the repo; the rubric uses them as the observed shape (rubric §7.2). Whether CI runs `skprofile run` on the repo's own profiles: not found.
- Third-party users: `briefings/muster-github-action.md` names "hey-anton" as "the first consumer"; no independent evidence in the repo of that or other adoption.

Interpretation: strong internal test discipline and unusually candid provenance labelling; thin external evidence. The skprofile adapter is exercised by synthetic fixtures; it has not been shown on an upstream profile set in the clone.

---

## Test of the suggestion: "Muster = static and behavioural qualification of agent artefacts, including Spec Kitty profile validation; at most an optional instrument, never a compulsory gate"

Evidence for
- Static plus behavioural conformance harness for many agent-file kinds, including Spec Kitty `*.agent.yaml` (Q1, Q2, Q3).
- Read-only, offline for static, no runtime dependency on Spec Kitty, outputs reports and exit codes: fits an optional external instrument (Q6). Its own scope guard excludes hosting or operating agents (`BRIEF.md:100`).
- Its own rubric disclaims upstream authority over the set-level checks: handoff, reference, id rules are "[MUSTER-OWN]" or "[CONVENTION]" (Q3). This supports not treating them as binding.

Evidence against or qualifying
- "Behavioural qualification ... including Spec Kitty profile validation" overreaches: profile validation is static only (`README.md:48`; `index.ts` "no behavioral half at all"). The behavioural rubric for profiles exists but "is **not** consumed by" the adapter (`spec-kitty-behavioral-axes.md:12`).
- It does not check harness-native agent files or MCP configs as artefacts (Q2); the projection check compares hashes only, not content correctness.
- The Spec Kitty schema it validates against is pinned to two older revisions and, by byte comparison, differs from the RC9 schema (Q3). As shipped it cannot validate against our current schema without a code change.
- Muster itself markets its static half as a CI "hard gate" (`blog/muster-1.0.0.md:34`), and a consumer Action with `fail-on` is planned. "Never compulsory" is the requester's stance, not Muster's; nothing in Muster prevents either use, nor does it warn against gating.
- Maturity: single maintainer, 0.0.0 in package.json (versioned by release tooling), one released section.

---

## Per-effort notes (only what Muster's public material bears on)

False Dawn (misleading assurance: checks that pass without the intended benefit holding)
- Bearing: moderate and partly on-theme. Muster's design principles speak to this: errored runs count as failures, "Flaky endpoints cannot manufacture conformance" (`BRIEF.md:91`), discrimination controls that must fail (`BRIEF.md` constraint 6; `behave/results/README.md`), a clean-fixture control (rubric), `replayed: true` so a cassette green cannot pass for a live one (CHANGELOG:65-67), and the recorded-gaps register documenting cases where a check can pass for the wrong reason (RG-003, RG-004, RG-008). The blog distinction "valid file" vs "agent still breaks the rules" (`blog/muster-sop-behavioral.md`) matches the shape.
- Weak/absent: Muster does not describe a method to detect proxy checks in someone else's practice; its static profile checks are themselves mostly structural proxies, and the rubric admits some rules have no upstream basis (§6.2). The Spec Kitty schema pin means a pass can refer to an outdated schema (Q3), a concrete example of a pass whose meaning has drifted.

Front Door (how a newcomer/agent enters work and gets oriented)
- Bearing: weak. Muster's `examples/` give a per-layer runnable starting point and `getting-started` docs exist (`examples/README.md`; `site/.../getting-started.md`). `muster skprofile run` could check that profiles referenced by an orientation resolve. Nothing in the public material addresses onboarding or orientation of agents. The only link is that handoff and context-source checks validate references a profile declares.

Second Nature (recovering practice so it is followed by habit rather than enforcement)
- Bearing: weak to absent, and partly opposed. Muster is enforcement-shaped (exit codes, gates, conformance). The sole adjacent idea is behavioural probes of whether a model follows a rule it was given (SOP compliance and adversarial probes; memory lift), measuring adherence rather than building habit. The blog's observation that "a two-sentence prompt fix makes it hold" (`blog/muster-sop-behavioral.md` description) touches on prompts changing behaviour, but nothing addresses habit formation.

Agentic Learning Scaffold (perform a capability with agent plus guidance, learn from use, then decide on a durable realisation)
- Bearing: indirect. The `memory-utilization` layer measures "learning lift" with and without memory, with controls (`docs/rubric/memory-utilization-taxonomy.md`; `briefings/self-learning-conformance-research.md`), and explicitly excludes autonomous self-learning: Tier 3 "OUT — breaks the runtime scope guard" (briefing §1 table). `skills compare/diff` supports iterating a skill description against measured routing outcomes (README). The public material says nothing about deciding between guidance and software realisations. Muster's own process (missions under `kitty-specs/`) is a worked example of staged spec-first work, but that is its development method, not a feature.

---

## Things a comparative reader could get wrong about Muster

1. Treating "qualification" or "validation" as Muster vocabulary: it says "conformance". "Qualification" implies fitness assessment that Muster does not claim.
2. Assuming the behavioural half applies to Spec Kitty profiles. It does not; profile checks are static only.
3. Assuming the schema check follows Spec Kitty. It is frozen to two commits with a code-level allow-list; the current RC9 schema bytes differ.
4. Assuming the relational profile rules (handoff as role names, reference resolution layout, 64-char ceiling, `profile_urn` matching) are upstream rules. Muster's own rubric tags them MUSTER-OWN or CONVENTION.
5. Assuming "agent artefacts" includes Claude Code agent files, prompts or MCP configs generally. Targets are specific file conventions; MCP is only tool-list pinning.
6. Assuming it discovers artefacts. Every run needs a manifest.
7. Reading "agent behaviour" as an agent harness executing tasks. It is model chat completions graded against the file's declarations; "agent" in A2A means a deployed endpoint, which it only probes.
8. Assuming `souls` and briefings are required inputs. Souls are Soul.md RFC-1 (third-party spec) and `souls/` is a single example; `briefings/` are planning notes for the maintainer.
9. Reading an exit 0 from a replay or a skipped-behaviour run as a live pass. `replayed: true` and "skipped" exist to prevent that, but only if read.
10. Taking README layer counts at face value: README says "eight conformance layers", the changelog 1.0.0 says seven; the Spec Kitty layer is in the unreleased history. `package.json` version 0.0.0 is not the release version.
11. Taking "the repo is built with Spec Kitty" as evidence the adapter is validated on current Spec Kitty: it was built with 3.2.5.

## Not found / not verified

- npm registry state (published versions, download counts), GitHub Releases, stars/issues, and whether `garrison-hq/muster-action` exists.
- Whether any CI job runs `skprofile run` on the repo's own profiles.
- The contents and licences of `vendored/openclaw-sop/*` corpora; `skills-lock.json` purpose.
- Any run of muster on Spec Kitty's built-in profile set; any reported findings on third-party real artefacts.
- Relationship of `MOES-Media/spec-kitty` to `Priivacy-ai/spec-kitty`; any `Ocelle-HQ/studio` linkage; meaning of the name "muster".
- Whether `benchmark/aggregate.py` output exists anywhere; results for models beyond the two committed runs.
- Behaviour of muster on RC9 schema: inferred from reading `schema.ts`, not executed. Differences between RC9 profile files and the pinned schema beyond the schema diff above were not examined.
- Full source audit of `src/core`, SOP judge and crosslayer lint for correctness; I read the skprofile adapter in full and sampled others.
- Whether upstream Spec Kitty "M4/M6/M8" behavioural manifests exist or work (pointers only).
