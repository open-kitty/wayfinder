[Added on publication] Paths under /tmp/claude-0/... and /home/user/... are the research session's
scratch space and read-only checkouts. They are not kept. Files this text names that are not beside
it (source worktrees, virtual environments, work directories, large raw outputs) were not kept
either. See the README.txt at the top of probes/.

# Operation Crossroads — undertaking definitions for experiments X-A and X-B

Experiment inputs. Not proposed artefacts, not for publication, not Charter's or Open Packs'
intended shape. Authored by a delegate of the Crossroads research session (profile
`python-pedro`), 21 December 2026.

Both experiments must run the same three definitions. Each definition has two layers, kept
apart so that what is valid today cannot be mistaken for what the D8 model would need:

| Layer | Where | Standing |
|---|---|---|
| Contract-valid | `packs/crossroads-xdefs/` (one scratch Charter pack) | Valid against Charter's released pack contract `contract-packs-v0.1.0-rc.4`, checked by Charter's own released validator |
| Extension | `extensions/<id>.d8-extension.yaml` | Outside the contract. Written as Keystone D8 would need it. Every key is a contract gap (list below) |
| Joined, for executors | `resolved/<id>.definition.json` | `{contract: {mission_type, lifecycles, guards, assets}, extension: {...}}`: the one document an executor experiment reads |

Rebuild: `python3 ../tools/build_definitions.py .` (reads the Open Packs checkout at `d62f6a7`).

## How the contract-valid layer was validated

Charter's released whole-pack check, `pack-doctor 0.1.0-rc.7`, the jar Open Packs pins
(`open-packs` `charter.lock.yaml` at `d62f6a7`: `release_tag: service-v0.1.0-rc.7`,
`pack_doctor_sha256: c03f057c…3090`). Downloaded from the release asset URL into
`../tools/`; its SHA-256 equals the pin. Run offline, Java 25:

```
LC_ALL=C.UTF-8 java -jar ../tools/pack-doctor-0.1.0-rc.7.jar validate \
  --pack packs/crossroads-xdefs --round-trip --full
```

Result: exit 0; checks `PACK, CLOSURE, REFERENCES, RELATIONS, ROUND_TRIP`; 0 violations,
0 warnings (`pack-doctor-report.yaml`). This is the validator of the release Open Packs is
pinned to. Core pins the earlier service `service-v0.1.0-rc.6` with client `0.2.0rc6`; the
pack-format difference between the two (`requirement_kinds`, skill `expands_to`, agent-profile
`excluding`) is not used by these definitions, but they were not run through an rc.6 validator.

What "valid" does and does not mean here:

- It means the files are well-formed pack artefacts: closed schemas, a well-formed state
  machine per lifecycle (a terminal state exists, every state reachable, deterministic,
  nothing leaves a terminal state), every guard reference and guard implementation resolves,
  every guard entry's `config` fits the guard's `config_schema`, every step is an action node
  its mission type `requires`.
- It does not mean the pack was registered with a running Charter service, activated, or
  read back over the API. Not done.
- It does not mean anything binds the lifecycles to the mission types. Nothing in the
  contract can: the pack passes although its three lifecycles are referenced by no mission
  type. That binding exists only in the extension layer.

`contract-probes.log` records 25 single-change mutations of this pack run through the same
validator (`../tools/probe_contract.py`): which D8 fields the closed schemas refuse, and which
lifecycle and guard rules are enforced.

## The three definitions

### 1. `software-delivery` — the control

| | Contract-valid today | Extension |
|---|---|---|
| Steps | The shipped `software-dev` steps, copied from `open-packs` `packs/foundation/missions/software-dev/software-dev.mission-type.yaml` at `d62f6a7`: `discovery, specify, plan, tasks, analyze, implement, review, accept`, plus the on-demand steps; roles, expected input and output artefacts with `blocking` | — |
| Progression | The list order ("the list order is the run order") | The same order as explicit `progression.transitions` ending in `end` |
| Lifecycle | `lifecycles/work-package.lifecycle.yaml`, copied byte for byte from `packs/foundation/lifecycles/` | `work_unit_lifecycle` binds it to the mission type; `decomposition` says the `tasks` step creates one unit per `tasks/WP*.md` |
| Guards | The five shipped guard files, byte for byte, all `builtin:` | `steps.*.work_unit_moves` (which step performs which move) |
| Actions | `prompt_path`, `role`, substeps with their `command` strings | `steps.*.action` (kind, per unit or per mission, needed capability such as `isolated-workspace`) |
| Completion | Blocking expected outputs | `steps.*.completes_when`, `completion`, `terminal_outcomes` (`merged`, `cancelled`) |

Trimmed from the shipped file so the pack stands alone without the foundation pack in its
closure: `guidelines_path`, `template_path`, and each substep's `delegates_to` (its candidates
are foundation artefacts). Step ids, order, roles, artefact conditions and commands are kept.
The id is `software-delivery`, not `software-dev`, so that an executor that special-cases the
shipped id is exposed rather than satisfied.

### 2. `architectural-research`

Frame question → investigate → challenge findings → (more evidence → investigate | sufficient →
publish). No step is named `implement`, `review`, `specify`, `plan` or `tasks`.

| | Contract-valid today | Extension |
|---|---|---|
| Steps | `frame-question, investigate, challenge-findings, publish-findings` | — |
| Progression | List order only | The back-edge `challenge-findings → investigate` on `more_evidence` and the branch to `publish-findings` on `sufficient`, each with a `when` over work-unit states |
| Lifecycle | `research-inquiry`: `proposed → investigating → challenged → accepted | rejected`, loop `challenged → investigating`, and `proposed → rejected` (out of scope). Five states, two terminal; shares no state name with the nine-lane machine | Binding to the mission type; unit noun "line of inquiry"; units created by `frame-question` and addable during challenge |
| Guards | `opposed-review-recorded` on both exits from `challenged` to a terminal state (config `min_opposed`, checked against a `config_schema`); `evidence-cited` on `investigating → challenged`. Asset-backed, runtime `python`, `guard/1`. The scripts run (`assets/*.py`) | Step moves; the stdin key names the scripts read (see gap G9) |
| Actions | Prompt, role | `performer_must_differ_from_step: investigate` for the challenger |
| Completion | Blocking output `output.findings.published` | Every line `accepted` or `rejected`, the output present, `end` reached; outcome `published`. A run in which every line is rejected still completes. Terminal outcomes `published`, `inconclusive` |

### 3. `retirement`

Inventory → characterise guarantees → remove → qualify absence. Remediation in the manner of
Saving Grace.

| | Contract-valid today | Extension |
|---|---|---|
| Steps | `inventory, characterise-guarantees, remove, qualify-absence` | — |
| Progression | List order only | Back-edge `qualify-absence → characterise-guarantees` on `residue_found` |
| Lifecycle | `liability`: `identified → characterised → removed → absent`, with `characterised → retained` (kept on purpose) and `removed → characterised` (residue found). Terminal: `absent`, `retained` | Binding; unit noun "liability" |
| Guards | `absence-demonstrated` on `removed → absent` (a probe that must find nothing); `kept-guarantees-covered` on `characterised → removed`. Asset-backed, scripts run | Step moves |
| Actions | Prompt, role | `qualify-absence` is `kind: deterministic` and runs a guard as its action |
| Completion | Blocking output `evidence.absence.report` | Fulfilment is absence: every liability `absent` or `retained`, and `absence-demonstrated` re-evaluated at completion (`guards_hold_now`). Outcomes `liability-absent`, `partly-retained`, `abandoned`. Nothing is "merged" |

## Contract gaps (every extension key, and what refuses it today)

"Refused" cites a probe in `contract-probes.log`. "Decided, not built" means a Charter ADR
is accepted and names the field, and the released schema does not have it.

| # | What a definition needs | Extension key | Standing in Charter | Today |
|---|---|---|---|---|
| G1 | The mission type names its work-unit lifecycle | `work_unit_lifecycle.lifecycle` | ADR-0089 decision 1, accepted 2026-12-18: `work_package_lifecycle`. Decided, not built | Refused `unknown key` (P01) |
| G2 | Mission-level branches and back-edges | `progression.transitions` | ADR-0050 decisions 8–11, accepted 2026-11-02: step `transitions`. Decided, not built | Refused (P02); also no `depends_on` (P05) |
| G3 | A condition on a mission-level transition over work-unit states | `progression.transitions[].when` | No decision found | No field |
| G4 | Which step performs which work-unit move | `steps.<id>.work_unit_moves` | ADR-0089 decision 4: `work_package_moves`. Decided, not built | Refused (P03) |
| G5 | Step completion over work-unit states | `steps.<id>.completes_when` | ADR-0089 decision 5. Decided, not built | Refused (P04) |
| G6 | What a terminal state means | `terminal_outcomes.work_unit` | ADR-0089 decision 12: "favoured direction", field and vocabulary await a ruling | Refused (P10) |
| G7 | The undertaking's own terminal outcomes | `terminal_outcomes.undertaking` | No decision found; Wayfinder lists it as open (Keystone research Q10) | No field |
| G8 | The undertaking's completion condition | `completion` | Only blocking expected outputs (ADR-0050 decision 13) | Refused (P06) |
| G9 | The facts a guard receives | (the `guard/1` stdin keys the scripts read) | ADR-0054 decision 4 lists them in prose; no key names published; a guard cannot declare what it needs (P34) | Unspecified |
| G10 | What a step or transition entails, beyond prompt text | `steps.<id>.action` (`kind`, `per`, `needs_capability`, `runs`) | ADR-0050 decisions 15–16: `on_enter`/`on_exit`/`on_transition`, emit only. Decided, not built; execution kind and capability need: no decision | Refused (P11, P12) |
| G11 | How work units come to exist, and their dependencies | `decomposition` | No decision found ("decomposition is contextual" is direction, not a field) | No field |
| G12 | A constraint between performers | `performer_must_differ_from_step` | No decision found (a step names a role only) | No field |
| G13 | A non-`builtin` guard not written in Python; a new built-in | — (not used) | Closed lists: six `builtin:` ids, runtime `python` | Refused (P30, P33) |
| G14 | Reusing another pack's lifecycle or guard | — (avoided by copying) | ADR-0089 decision 10, accepted. Decided, not built | Refused (P20) |
| G15 | Obtaining the lifecycle and guards from Charter at run time | — (executors read the files) | ADR-0089 decision 11, accepted. Decided, not built | No read serves a lifecycle or a guard |

Naming note (interpretation): the extension says "work unit" where ADR-0089's proposed fields
say "work package". The research and retirement units are not work packages in any incumbent
sense, and the neutral noun keeps an executor from matching on the word.

## Known limits of these inputs

- The extension vocabulary (`when`, `work_units_in`, `any_work_unit_in`, `step_reached`,
  `artifact_present`, `guards_hold_now`, `outcome_when_met`) is the smallest I could write the
  three cases in. It is an experiment's notation, not a proposal for a condition language.
- The guard scripts read conventions of their own (a `stance: opposed` line, an
  `absent-pattern:` line). They exist so the experiments have real pass, fail and
  could-not-evaluate verdicts to handle, nothing more.
- Step prompts are stubs.
- Probe P07 (a step named `end`) is inconclusive: it was refused for a missing prompt file,
  not for the reserved id.
