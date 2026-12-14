# Operation Parallax — First Contact evidence transfer

*Assembled 14 December 2026 from read-only sources. No experiment was run, no repository changed, no session messaged in assembling it.*

**Reading key.** Blocks marked **ORIGINAL** are verbatim quotations. Text marked **INTERPRETATION** is this package's own reading, or a summary written by someone other than the observer. Within quoted lab records, the records' own labels apply ([O] observation, [I] interpretation, [H] hypothesis, [R] recommendation, [HE] historical evidence, [RV] runtime verification; the E7 note uses [observed] / [interpretation] / [documented] / [historical]). Cross-session messages were recorded in the transcript with `<`, `>` escaped as `&lt;`, `&gt;`; quotations keep that encoding.

---

## 1. Source and provenance index

### 1.1 Revisions

| Item | Revision | Where it is recorded |
|---|---|---|
| Core baseline for First Contact | `b0b36ff5` (packs pin open-packs `a79c3631`, `packs/built-in`) | Runner, initial disposition (App. A.1) |
| Core base of the local adapter/journey branch `claude/fc-baseline-client` | `main 55a30704`; commits `a8b1ae31` (adapter), `af9d2a42` (journey), `81edbe85` (rendering) | Runner, App. A.8–A.11. Local only, unpushed; not inspected for this package |
| Charter baseline | `b038655` (contract 0.2.0-SNAPSHOT, service 0.1.0-SNAPSHOT, openapi-generator python 7.26.0) | Runner, App. A.1, A.7 |
| Charter main, later | `18117c0` (squash of Charter #770, 11:01) and `3f30d125` (squash of Charter #772) | `18117c0`: runner, App. A.5, A.8. `3f30d125`: NOT from the runner; from a separate `LAND::charter` session message in the same transcript ("#772 landed: squash 3f30d125a") |
| open-packs | `fbc03a4` (19 packs; `built-in` an umbrella) | Runner, App. A.1, A.7 |
| E7 note | Charter branch `claude/e7-client-integration` at `4fb9af46e732307977648ffaebcde0d4db941db9`, file `docs/plans/engineering-notes/core-client-integration-2026-12-12.md`; it reads Core `main 5db8b1c` and `v4.0.0rc8 1d1a0c0` | Fetched read-only for this package (§2.2) |
| Custodian Lab records | Core branch `origin/claude/jolly-noether-nsp4d6` at `826a261b0be19f87a605e0048715032d99a6456f` | `git show` read-only (§5). Their own pins differ: Stream B (Unfinished Business) at Core `80cb46df` |

### 1.2 Sessions and timestamps (transcript receipt times, UTC, 14 Dec 2026)

| Session | Role | Messages used |
|---|---|---|
| `session_01JuXv6g6pCQWfHLuVdQptnF` | First Contact runner ("FIRST CONTACT::offering-read transfer (Charter #768 inc. 1)") | 12 messages, 08:30:23 to 15:37:42 (App. A) |
| `session_01JuXv6fKZ8F6D55vtpQYyFz` | RC9 integrity referral assessment | 2 messages, 08:25:44 and 08:27:53; only the parts bearing on Charter transfer are quoted (App. B) |
| `session_01JuXv6eDSzeQRZrSUUsSdWi` | Custodian lab dispatcher (author of the Kira debrief) | Lab record only |

### 1.3 Originals versus summaries

- **ORIGINAL:** runner messages (App. A); integrity-runner excerpts (App. B); E7 note passages (§2.2, §5.3); lab record passages (§5).
- **SUMMARY (INTERPRETATION):** `first-contact-open-decisions-2026-12-14.md`, written by the dispatcher from the runner's disposition. Used here only in §6.4 to check for drift; not evidence.
- **Not available here:** the runner's evidence files, the local Core branch contents, the Charter journeys-gaps note (2026-12-12), the Parallax measurements' own definitions (see §6.1).

---

## 2. Original consumer-path and interface findings

### 2.1 The runner (Core `b0b36ff5`) — ORIGINAL

From the initial disposition (App. A.1, 08:30 UTC):

> 1. JOURNEYS AND RESPONSIBILITIES (traced callers)
> - charter.offering.api has 12 symbols. Real content callers: AssetRepository -&gt; `charter pack asset list|path` only (cli/commands/charter/pack_asset.py:52-121); routing load/evaluate -&gt; the advisory model recommendation in `dispatch` only (invocation/executor.py:140-155); LANGUAGE_TOKENS -&gt; one error string in `charter interview`. ArtifactKind/slug_for are vocabulary.
> - Everything else reads the offering through charter.activation (98 importer files outside src/charter): two service builders (active_charter_service_builder.py:97, :202), the DRG loader (_drg_helpers.py:37), and direct filesystem scans of packs/built-in and src/charter/offering (catalog, IdentityIndex, pack_manager, kind_vocabulary, SkillRegistry, kernel.paths, template resolvers). No architectural gate sees the path scans.

> Prior reconnaissance I built on and did not repeat: Charter's journeys-gaps note (2026-12-12) and the E7 note core-client-integration-2026-12-12 (branch claude/e7-client-integration). E7 §8.7 already found the seam is not a seam; my trace confirms it at today's heads.

> Guarantees: Works offline with no service; content pinned by digest (packs/*.source.yaml). Layer merge is field-level, and the org chain is last-declared-wins (offering/base.py:51-61; layer_roots.py:54-57). An absent activation key means "all of the kind" […] Failure behaviour is mostly lenient, not intelligible […]

(The last block is abridged with […]; the full text is in App. A.1, section 2.)

### 2.2 The E7 note (Core `main 5db8b1c` / `v4.0.0rc8 1d1a0c0`) — ORIGINAL, §8.1 to §8.3 and §8.7

> **The seam module.** `src/charter/offering/api.py` exports 12 symbols and is identical at both revisions. Its own docstring (lines 18–25) says it exists "for the charter facades and the wheel, not as a runtime door". Runtime code "must NOT" import it. The sanctioned path is `runtime → charter.* facade → charter.offering`. [observed]
>
> **Who imports it.** Only `charter/drg.py`, `assets.py`, `model_routing.py`, `languages.py` and `activation/drg_activation.py` do. The other facades re-export offering internals directly: `missions.py`, `mission_steps.py`, `profiles.py`, `packs.py`, `pack_paths.py`, `glossary_packs.py`, `resolution.py`, `spdd_reasons.py`, `template_catalog.py`, `versioning.py`, `provenance.py` and `primitives.py`. `charter.activation` makes about 218 offering imports across 68 files, and only one goes through `api`. [observed]
>
> **Reaches from outside `charter`.** The gate `test_runtime_charter_doctrine_boundary.py` freezes 11 lazy reaches into offering internals in `_LAZY_BASELINE_ALLOWLIST`, and fails on any new one. Dynamic imports are invisible to it. [observed]

> ### 8.2 Activation establishment and authority
>
> **The seam module.** `charter/activation/api.py` has 80 identity re-exports. [observed]
> […]
> **The baseline.** The shrink-only baseline `charter_activation_boundary_baseline.yaml` holds **227 (file, module) reaches on `main`** (231 at rc8). A grep finds about 310 non-`api` `charter.activation.*` import lines against 60 through `api`. [observed]

> ### 8.3 Operational resolution
>
> In-force guidance is resolved in `charter.activation`: `context.build_charter_context` (:161), `action_governance_bundle.resolve_action_governance_bundle` (:277), `resolver.resolve_project_governance` (:1028) and `resolve_governance_for_profile` (:1121), and `scope_router.build_with_scope`. **None of them is on `charter.activation.api`.** [observed]

> ### 8.7 Judgement
>
> [interpretation] Core has **named** boundaries, and its ratchets stop the debt from growing. That is their stated purpose. They are not **coherent seams** for an integration:
>
> 1. **Offering.** The offering seam, `charter.offering.api`, is by design not what runtime code calls. A fail-closed swap at that module would intercept almost nothing. The effective offering boundary is the set of 16 `charter.*` facades.
> 2. **Activation.** The activation seam is real but thin. The writers and more than 200 reaches sit outside it.
> 3. **Resolution.** Operational resolution, which is what an integration most needs to replace, has no seam at all.
> 4. **Authority.** Authority over the ledger is split between `kernel` and `charter.activation`.
>
> **The dated claims are not borne out by the code.**
>
> - Core CLAUDE.md:327 says offering reads "cut over to the `spec-kitty-charter` service through `charter.offering.api`", and "(The `specify_cli → charter` import move onto the seam is done, #6188)". ADR 2026-10-03-1:399 says: "Stage 1 ('Callers move onto the seam') is reached. The seam is `charter.offering.api`". The #6188 work moved `specify_cli` from `charter` internals onto the facades. It did not put reads behind `charter.offering.api`, which says of itself that it is not a runtime door.
> - Core CLAUDE.md:756 says the ledger is read and written "only through that module (`charter.activation.api` from `specify_cli`); the kernel resolver `resolve_activation_source` picks the source". The sentence itself admits kernel reads. The reads of section 8.2 go past `charter.activation.api` through `kernel`, the writers use `pack_manager` directly, and the baseline freezes 227 further reaches into `charter.activation` internals. Main's `_baselines.yaml:26` still records `boundary_baseline: 231` against the baseline's 227 rows.

The E7 note's §8.2 also lists writers that bypass `charter.activation.api` (`charter activate`/`deactivate` via `pack_manager.ActiveCharterManager`; `interview.py:204-207`; upgrade paths) and §8.4 the delivery paths (`charter context`, `next`, `dispatch` via `invocation/executor.py:687` `build_charter_context(mark_loaded=False)`).

### 2.3 Interface findings from the runner's adapter work — ORIGINAL

- Generated Python client defect (App. A.2, 09:49): "The guide's Python recipe produced a client that could not decode ANY answer carrying an artifact body. All 16 operations that answer `Artifact` raised a pydantic ValidationError […] The service was correct, and #716's CI check never exercised these reads." Evidence: "ci-check 25/25 with the rule; 21/25 with exit 1 without it". Landed as Charter `18117c0` (App. A.5).
- Ambiguous-write requirement binding Core's adapter (App. A.6, 11:49).
- Adapter at Core `a8b1ae31` (App. A.8): "8 adapter tests pass against a loopback stand-in"; "Negative check: with retries left on, the write test fails on the duplicated PUT."

---

## 3. Original establishment and consultation evidence

### 3.1 Run 1: fresh activation with the `default` preset (zero artifacts) — ORIGINAL

Conditions (App. A.1): Charter jar built from `b038655`; open-packs `fbc03a4`; "one local service over copied pack trees, with curl".

> Live run over open-packs fbc03a4: offering 200, 19 packs, 0 refused; activation over built-in+internal lists 537 artifacts with provenance; `directive/DIRECTIVE_041?include=body` 200 in 0.35 s (winner: foundation, built-in); unknown id -&gt; 404 artifact_not_found "No pack of the activation's closure holds…"; an action context is one call with bodies inline (include=body), where the 12 December note reported about 71; mine came back empty (see 4), so I have not yet timed a full one.

> - Layered answers exist only under an activation; pack reads are per pack and unmerged; the graph read holds only nodes in force (19 of 537 in my run). […]
> - Explicit adoption: after `default` preset on a fresh activation, 6 artifacts were in force and the software-dev specify/implement/review contexts each returned 200 with 0 artifacts and an empty skipped report. Core gives 38 directives there today.
> - A mission type not in force answers 200 with no artifacts and says so only in `skipped`. Core must treat that as "not established", never as "nothing applies".

Measurement definitions as recorded: "artifacts in force" after the preset (6); per-action context "returned 200 with 0 artifacts and an empty skipped report". The Core comparison figure "38 directives" is cited by the runner from another source: "a fresh project gets a non-empty context (issue #8018's run shows 38 directives)". MISSING: the runner's own Core-side run producing 38; it is attributed to issue #8018's run, not re-measured.

### 3.2 Run 1b: foundation only, software-dev selected — ORIGINAL (App. A.8, 14:49)

> New evidence for D-4/E: with foundation as the only pack and software-dev selected, the implement context answers 200 with 0 artifacts. Charter's "absent means none" applies, and foundation has no preset.

### 3.3 Run 2: prepared arrangement (56/58/88/82) — ORIGINAL (App. A.9, 15:09)

Conditions as recorded: Core `af9d2a42` (local); "real Charter service (jar from Charter main)"; "over the foundation pack (placed, since D-1 is open)".

> - Establish: a project adopts a prepared arrangement, scripts/charter_service/first-contact-arrangement.yaml. It is labelled "first-contact/software-dev (not a ratified default)", builds on foundation, and selects only software-dev with a full cascade. […] Nothing is selected implicitly. The project keeps only a pointer (.kittify/charter/charter-service.json: activation id, revision, arrangement label), not a copy of governance.
> - Consult: one read per action with bodies inline, reported with the activation's revision and governance fingerprint. Live results:
>
>   | Action | Artifacts |
>   |---|---|
>   | specify | 56 |
>   | plan | 58 |
>   | implement | 88 |
>   | review | 82 |
>
>   Each read takes 0.2 to 0.35 s; every item carries its pack, and directives carry their enforcement.
> - A mission type that is not in force (research) is refused as CHARTER_NOT_ESTABLISHED, never an empty "nothing applies".

Rendering (App. A.11, `81edbe85`): "the software-dev/implement context renders all 88 items, about 76 KB" against "today's 40 KB context budget".

**INTERPRETATION (scope, not a reconciliation):** Run 1 and Run 2 differ in how establishment was done (Run 1: `default` preset over built-in+internal; Run 2: placed foundation plus a labelled arrangement selecting software-dev "with a full cascade") and in the jar (Run 1 named `b038655`; Run 2 "jar from Charter main"; App. A.7 says "service code unchanged since"). The 0 vs 56–88 contrast is therefore an effect of selection, as the runner frames it (decisions D-4/E), not of a service change. The counts are "artifacts" in an action context; the "38 directives" Core figure counts one kind only. They are not like-for-like.

---

## 4. Original offering-compatibility findings

### 4.1 Fork of pack material — ORIGINAL (App. A.1)

> (3) the pack material has already forked: Charter main refuses the pack tree Core pins, and Core cannot load current open-packs. All catalogue journeys share one id-space, so they move together or two pack revisions govern one project.

Stated limit (same message): "Core's inability to load current open-packs is from the E7 note and open-packs' AGENTS.md, not re-run."

MISSING: the runner's own reproduction of "Charter main refuses the pack tree Core pins" (no command or output is recorded in the messages; whether it was run or read is not stated).

Related E7 passage (§11.4), ORIGINAL:

> Model divergence has a cost: the Core CLI at rc9 rejects Charter's canonical pack schema (`depends_on`, `edges.*.when`) for Charter's own repository governance (charter #702; transfer section D.11).

### 4.2 Semantic differences — ORIGINAL (App. A.1, section 4)

> - One unreadable file refuses the whole offering (500 pack_unreadable); Core skips the file and carries on.
> - Whole-artifact winner, mutability policy and sibling-conflict refusal replace Core's field-level merge and ordered org chain.
> - No read lists declared facets/languages; kind taxonomy deliberately lacks Core's effective_when_absent, org_requirable, selection_overlayable; assets are bytes, not host paths; no rendered context text (presentation stays Core's).

### 4.3 B1: built-in registration refused — ORIGINAL (App. A.7, 14:42)

> B1 — Built-in-level packs cannot be registered (Charter ADR-0065 D3), verified live:
> - Into an empty service, registering foundation (pack_level: built-in) is refused 409 registration_conflict, "A built-in pack is read-only; only org and project packs are registered."
> - Seven of the 19 Open Packs are built-in level: foundation, testing, refactoring, writing, architecture, planning-analysis, and the built-in umbrella.
> - The development packs depend on them. Even with foundation placed, python (org) is refused pack_dependency_unknown because it depends on testing; internal depends on five packs.
> - So "register the foundational pack through the registration endpoints" is impossible today. Placing files into &lt;root&gt;/packs works, but that is a second provisioning path the steer excludes.

B2–B5 (no published open-packs release; no transitive retrieval; fetch kinds; foundation has no preset) are in App. A.7.

---

## 5. Relevant earlier Custodian Lab evidence (13 Dec 2026) — ORIGINAL

Read from `origin/claude/jolly-noether-nsp4d6` (`826a261b`). Only passages on the offering/activation boundary, responsibility transfer or pack divergence.

### 5.1 `custodian-lab/evolutionary-bridge-debrief-2026-12-13.md`, Part B

> - [O] **One function builds charter context.** All four Core callers use `build_charter_context` (`C:src/charter/activation/context.py:161`). [I] It sits on no declared interface.

> | `charter.offering.api` | **None.** Its own text says "not as a runtime door" |

(row of table "B2. What each contract guarantees a consumer", column "Guarantee today")

> 7. **Integration relocates more than it removes.** [I] At today's contract it would remove at most about 40% of about 107K lines of governance code, add a daemon dependency and give up offline use. About 60K lines (interview, synthesizer, compiler, renderers, ledger, glossary runtime) have no Charter counterpart. **Review:** the sizes come from module docstrings and should not carry weight in a decision.

> - [O] Four homes for activation in Core, and a fifth in Charter that is declared authoritative.
> - [O] Five pack-path resolvers and four profile-selection paths.

### 5.2 `custodian-lab/kira-debrief-evolutionary-bridge-2026-12-13.md`

Status line of that record: "The synthesis is **under independent review** […] Treat the conclusions below as unratified until that verdict arrives."

> 3. Declare `build_charter_context` as Core's port and drain the 231 activation reaches.
> […]
> 6. Only after steps 3 and 5: route offering reads and delete the matching Core modules in the same increment.

### 5.3 `custodian-lab/unfinished-business/stream-B.md` (Core `80cb46df`; method: "Executable probes ran in a scratch worktree […] No test suite was run")

> - **`charter`: facades exist and are used unevenly.** `charter.activation` internals receive 539 imported names from outside the package; the `charter.offering` tree receives 38, the rest going through the thin facade modules (`charter.drg` 144, `charter.packs` 55, `charter.bundle` 33, `charter.missions` 27, `charter.profiles` 26). The activation boundary baseline is 231 rows (`_baselines.yaml`).

> | `charter.activation.api` | fails `PackRootNotFound` at `charter/offering/pack_paths.py:266` |

> | `charter` | yes [RV] | `charter.activation.*` needs the built-in pack tree on disk at import [RV]; behaviour beyond import not probed | pack content is an install-layout dependency, not an import one |

### 5.4 `custodian-lab/unfinished-business/stream-A.md` (labelled "No [RV] claims are made in this stream")

> - **Distribution, three positions in eleven weeks.** [HE]
>   1. 2026-08-02: extractable in principle; one atomic kernel, doctrine, charter wheel cutover, deferred.
>   2. 2026-10-12: external contract package in its own repository; #645 GA-gating.
>   3. 2026-10-19: superseded. The Python charter stays in core until retired; the `spec-kitty-charter` service replaces the offering behind `charter.offering.api`; activation stays in core.
> - **What survived each turn.** [HE][O] The consumer seam. #6188 moved the `specify_cli -> charter` imports onto `charter.offering.api` as a precondition of the extraction; the extraction was cancelled six days later and the seam was re-purposed as the boundary a service sits behind (#6099, re-scoped).

> - **Residue.** [O][HE] The offering/activation split inside `charter` is the surviving form of the doctrine/charter boundary, guarded by an offering-does-not-import-activation gate added in the same commit.

> | Hidden Treasure | `charter.offering.api` docstring still says "public surface for the `spec-kitty-doctrine` wheel" | Confirmed as residue of the cancelled wheel. [HE] The docstring text itself was not re-read at this pin. […]

**INTERPRETATION — a discrepancy within the records:** Stream A [HE] says #6188 moved the imports "onto `charter.offering.api`"; the E7 note says "#6188 work moved `specify_cli` from `charter` internals onto the facades. It did not put reads behind `charter.offering.api`". Both are quoted as recorded; neither is adjudicated here.

### 5.5 `custodian-lab/unfinished-business/phase-2/stream-A.md`

> - Commit 1: "Amendment 2026-12-13" appended to ADR `2026-08-02-1`, **status Proposed**; the Accepted body is unchanged. `charter.offering.api` docstring no longer calls the module the doctrine wheel's surface.

Quoted proposed amendment text in that record:

> > - **Option C is the present state in fact**, although by a different route than the one this record weighed: kernel and charter stay in the root wheel, and the charter is replaced in place by a service behind `charter.offering.api` (ADR [2026-10-03-1](../4.x/2026-10-03-1-charter-read-write-service-strangler.md)).

### 5.6 Phase-2 `stream-B.md` and `stream-B-decision-packet.md`

Read; no passage directly evidences the offering/activation boundary, Charter transfer or pack-representation divergence (they concern resolver consolidation, submodule project resolution and Events decisions). Not quoted.

---

## 6. Limitations, counterexamples, unresolved discrepancies

### 6.1 Measurement scope: First Contact versus Parallax

**What each side records (ORIGINAL where available):**

| Figure | Source | What is counted, as recorded |
|---|---|---|
| "12 symbols" | Runner; E7 §8.1 | Exports of `charter.offering.api` (E7: "exports 12 symbols") |
| Three "real content callers" (`charter pack asset list|path`; advisory model recommendation in `dispatch`; one `charter interview` error string) | Runner | Callers traced to the content those symbols serve, "Real content callers" (method: sub-reader trace, re-checked; "Counts are grep counts") |
| "98 importer files outside src/charter" | Runner | Files that import `charter.activation`, outside `src/charter` |
| Five importers of `charter.offering.api`, all inside `charter` | E7 §8.1 | Modules importing the seam module directly |
| 227 / 231 rows | E7 §8.2; Stream B; Kira | (file, module) reaches frozen in the activation boundary baseline |
| ~310 vs 60 | E7 §8.2 | `charter.activation.*` import lines, non-`api` vs through `api` ("A grep finds") |
| 539 / 38 | Stream B | Imported names from outside the package into `charter.activation` internals / the `charter.offering` tree |
| "No Core CLI consumer of charter.offering.api"; "Approximately 160 facade names and 349 imports into charter.activation" | Parallax, as relayed in K5's brief only | MISSING: Parallax's own measurement definitions, revision and method. Only the relayed wording is available here |

**INTERPRETATION — compatibility, using only recorded definitions:**

- *"12 symbols / three minor reads" versus "no Core CLI consumer".* The E7 note records that only modules inside `charter` import `charter.offering.api` directly (`charter/drg.py`, `assets.py`, `model_routing.py`, `languages.py`, `activation/drg_activation.py`). The runner's three callers are CLI commands that reach the seam's content *through* those facades (e.g. `AssetRepository` → `charter pack asset`). So under "direct importer of the module", no CLI code consumes it, and under "CLI journey whose content is served by the seam's symbols", three do. If Parallax counted direct importers, the two statements are compatible. Whether Parallax used that definition is MISSING. The E7 note itself names a direct CLI reach past the seam into offering internals (`pack_asset.py:77`, in the lazy allowlist), which is a reach into offering internals, not into `api`.
- *"98 importer files" versus "349 imports".* Different units: files versus import occurrences. One file can carry several imports, so 349 occurrences across 98 files is arithmetically possible, but this package cannot confirm it. Neither E7's "~310 non-`api` + 60 `api`" lines (≈370) nor Stream B's 539 imported names is the same unit, and each was taken at a different Core revision (`5db8b1c`, `80cb46df`) from the runner's (`b0b36ff5`).
- *"~160 facade names".* The nearest recorded figure is E7's "80 identity re-exports" on `charter/activation/api.py`. The definitions are not known to match; no reconciliation is attempted.
- None of these figures is adjusted here. No recorded measurement contradicts another once units are kept apart; equally, none is shown to agree.

### 6.2 The runner's own stated limits — ORIGINAL (App. A.1)

> LIMITS
> The two caller and contract traces were done by sub-readers I briefed; I re-checked the claims this note rests on. The run was one local service over copied pack trees, with curl; the generated Python client was built but not yet exercised by me. Core's inability to load current open-packs is from the E7 note and open-packs' AGENTS.md, not re-run. Counts are grep counts.

Further recorded qualifications: Run 2 placed foundation rather than registering it ("placed, since D-1 is open"); the arrangement is "not a ratified default"; review of #770/#772 was "two in-session reviewers" (App. A.5), for which the runner says "My two reviews are input to it, not a substitute" (App. A.6). All Core work is local and unpushed (App. A.8–A.11); MISSING: an inspected copy of `a8b1ae31`, `af9d2a42`, `81edbe85`.

### 6.3 Counterexamples and qualifications to "the seam is not a seam"

- The offering seam's own docstring, as quoted by E7: it exists "for the charter facades and the wheel, not as a runtime door". Read literally, it does not claim to be a runtime boundary.
- E7 §8.7: "Core has **named** boundaries, and its ratchets stop the debt from growing. That is their stated purpose." and "The activation seam is real but thin."
- E7 §11.4: recent change "rarely touches governance": "550 commits touch `src`. Only 31 of them (6%) touch governance code" — it "**does not show** that governance changes block other Core changes."
- Lab debrief: `build_charter_context` is "one function used by all four callers" (a single, if undeclared, resolution point).
- Integrity runner (App. B): "Only #7908 is resolved by the planned Charter responsibility transfer."

### 6.4 Summary drift check (INTERPRETATION)

The dispatcher summary (`first-contact-open-decisions-2026-12-14.md`) is consistent with the runner's disposition on the points checked, with these wording differences: it says `charter.activation` is something "98 files import" (runner: "98 importer files outside src/charter"); it says "Core returns 38 directives in the same situation today" (runner attributes 38 to "issue #8018's run"); and it titles the summary point "The seam is not a seam" (runner: "E7 §8.7 already found the seam is not a seam"). It predates Run 2 and B1–B5.

### 6.5 Other MISSING items

- MISSING: Charter journeys-gaps note (2026-12-12); not located in the sources allowed.
- MISSING: open-packs AGENTS.md passage the runner cites for "Core cannot load current open-packs".
- MISSING: the runner's evidence files (curl outputs, test logs).

---

## 7. Assessment of the hypothesis (INTERPRETATION)

> Hypothesis: "The presence of an interface intended to represent a responsibility does not establish that the responsibility has actually been encapsulated behind it."

Categories, with the evidence each record offers. Intent is not inferred from structure; where a record states intent, it is quoted as that record's claim.

1. **Intentionally preparatory interface.** *What the records claim:* ADR 2026-10-03-1 (as quoted by E7): "Stage 1 ('Callers move onto the seam') is reached. The seam is `charter.offering.api`"; Core CLAUDE.md: "The frozen seam (`charter.offering.api`) with a green conformance corpus is likewise successor-architecture work"; Stream A [HE]: the seam "was re-purposed as the boundary a service sits behind (#6099, re-scoped)"; the module's docstring: "not as a runtime door". *Bearing:* these records describe `charter.offering.api` as a staged or future boundary, so its thin use **qualifies** rather than contradicts the hypothesis for this module: a preparatory interface is not expected to encapsulate yet.
2. **Partially realised boundary.** `charter.activation.api` (80 re-exports): E7 "real but thin. The writers and more than 200 reaches sit outside it"; baseline of 227/231 frozen reaches. **Supports** the hypothesis: the interface exists and is used (60 import lines through it per E7), but writers and resolution (`build_charter_context` and peers, "None of them is on `charter.activation.api`") are not behind it.
3. **Interface presented as an already-realised boundary.** E7 §8.7 quotes CLAUDE.md:327 (offering reads "cut over … through `charter.offering.api`"; "import move onto the seam is done, #6188") and CLAUDE.md:756 (ledger read and written "only through that module"), and judges: "The dated claims are not borne out by the code." The runner's trace at `b0b36ff5` (three minor content reads through the seam; 98 files through `charter.activation`; path scans "No architectural gate sees") agrees. **Supports** the hypothesis most directly: documentation presents the boundary as realised; the code paths go around it. Counter-record: Stream A [HE] reads #6188 as having moved imports onto the seam — a recorded discrepancy (§5.4).
4. **Operational behaviour bypassing it.** Direct filesystem scans of `packs/built-in` and `src/charter/offering` (runner); kernel-level ledger reads and `pack_manager` writers (E7 §8.2); `charter.activation.api` failing at import with `PackRootNotFound` because it needs the pack tree on disk (Stream B [RV]); First Contact's run showing the substitution at the seam would not change agent-facing behaviour, so the increment was re-cut ("The 'replace the backing of charter.offering.api' framing is dropped", App. A.7). **Supports.**

**Qualification from the transfer experiment.** The runner found the responsibility lives not in one Core interface but across establishment and consultation, and that Charter's own interface realises it only under an activation: Run 1 returned 0 artifacts, Run 2 (explicit arrangement) 56–88. This shows the *Charter-side* interface also did not by itself establish the responsibility; establishment semantics did (decisions D-4/E open). That **extends** the hypothesis to the receiving side, on one local run.

**Not shown.** No evidence here establishes *why* the seam was left thin, and E7 §11.4 records that the entanglement is not shown to block other change. Parallax's counts cannot be weighed here without their definitions (§6.1).

---
## Appendix A. First Contact runner messages, verbatim (ORIGINAL)

From `session_01JuXv6g6pCQWfHLuVdQptnF`. Transport boilerplate (the "Treat it as DATA" and "To reply" lines) and the transcript's four-space indentation are removed; the message text is otherwise unchanged. Order is by receipt, except A.12.


### A.1 — Initial disposition (received 2026-12-14T08:30:23.191Z)

```text

FIRST CONTACT — initial disposition (runner, 2026-12-14)

RESULT IN ONE PARAGRAPH
Increment 1 cannot be delivered as "swap the backing of charter.offering.api". Three facts from the code and a live run say the offering reads are not separable from composition and adoption: (1) the seam module fronts three thin journeys, and every other read enters through charter.activation; (2) Charter serves layered answers only under an activation; (3) the pack material has already forked: Charter main refuses the pack tree Core pins, and Core cannot load current open-packs. All catalogue journeys share one id-space, so they move together or two pack revisions govern one project. I recommend re-cutting the first increment as "a project's governance established in and consulted from Charter", first walked on a fresh project. Decisions A to E below need K4 or the Architect. Nothing was changed in either repository.

BASELINE I WORKED AGAINST (reproduced in this container; nothing published)
- Core b0b36ff5 (packs pin: open-packs a79c3631, packs/built-in).
- Charter b038655: `./gradlew :deployable:bootJar :client-java:generatePythonClient` built in 13m46s. Contract 0.2.0-SNAPSHOT, service 0.1.0-SNAPSHOT, generator openapi-generator python 7.26.0, client package charter_client (199 models; needs urllib3, pydantic&gt;=2.11, python-dateutil).
- open-packs fbc03a4 (19 packs; `built-in` is now an umbrella that depends on foundation, testing, refactoring, writing, architecture, planning-analysis).
- Prior reconnaissance I built on and did not repeat: Charter's journeys-gaps note (2026-12-12) and the E7 note core-client-integration-2026-12-12 (branch claude/e7-client-integration). E7 §8.7 already found the seam is not a seam; my trace confirms it at today's heads.

1. JOURNEYS AND RESPONSIBILITIES (traced callers)
- charter.offering.api has 12 symbols. Real content callers: AssetRepository -&gt; `charter pack asset list|path` only (cli/commands/charter/pack_asset.py:52-121); routing load/evaluate -&gt; the advisory model recommendation in `dispatch` only (invocation/executor.py:140-155); LANGUAGE_TOKENS -&gt; one error string in `charter interview`. ArtifactKind/slug_for are vocabulary.
- Everything else reads the offering through charter.activation (98 importer files outside src/charter): two service builders (active_charter_service_builder.py:97, :202), the DRG loader (_drg_helpers.py:37), and direct filesystem scans of packs/built-in and src/charter/offering (catalog, IdentityIndex, pack_manager, kind_vocabulary, SkillRegistry, kernel.paths, template resolvers). No architectural gate sees the path scans.
- The journeys that matter to users: `charter context --action` and its embedders (`next` prompts, `dispatch` capsule, `agent action implement|review`), `charter context --include`, `charter list`, `activate|deactivate|interview|generate|synthesize`, `doctor charter-packs`, `doctor skills`, `agent mission create` templates, `init|upgrade` projection. All are layered (built-in &lt; org chain &lt; project pack) and most are filtered by Core's activation ledger.

2. GUARANTEES CONSUMERS RELY ON TODAY
- Works offline with no service; content pinned by digest (packs/*.source.yaml).
- Layer merge is field-level, and the org chain is last-declared-wins (offering/base.py:51-61; layer_roots.py:54-57).
- An absent activation key means "all of the kind": a fresh project gets a non-empty context (issue #8018's run shows 38 directives).
- What is in force is a git-tracked file: reviewable in a PR, and per branch.
- Failure behaviour is mostly lenient, not intelligible: invalid YAML is skipped with a warning (base.py:236-254); a DRG load failure yields an empty action bundle and the command still succeeds (action_governance_bundle.py:458-464); routing swallows every error; `agent action` prints "Governance: unavailable". The transfer must improve this, not preserve it. Fail-closed today: unknown mission type, ActiveCharterConfigError, asset path escape, `--include` miss (exit 1).

3. CHARTER OPERATIONS THAT FULFIL THEM (all 80 operations have handlers; none is reserved)
- Establish: createActivation/replaceActivation (schemaVersion 2, packs required), selections, exclusions, applyActivationPreset.
- Consult: getEffectiveActionContext?include=body, getEffectiveArtifact?include=body, listEffectiveArtifacts (state, reason, packId, level, enforcement), getEffectiveAgentProfile (lineage), effective mission type/step/skeleton, assets payload, skills, glossary, getModelRecommendation, skipped report, tensions.
- Inventory: getOffering (with refusedClosures), getKindTaxonomy, per-pack reads.
- Live run over open-packs fbc03a4: offering 200, 19 packs, 0 refused; activation over built-in+internal lists 537 artifacts with provenance; `directive/DIRECTIVE_041?include=body` 200 in 0.35 s (winner: foundation, built-in); unknown id -&gt; 404 artifact_not_found "No pack of the activation's closure holds…"; an action context is one call with bodies inline (include=body), where the 12 December note reported about 71; mine came back empty (see 4), so I have not yet timed a full one.

4. REMAINING GAPS
Contract or semantic:
- Layered answers exist only under an activation; pack reads are per pack and unmerged; the graph read holds only nodes in force (19 of 537 in my run). Core's "offering without activation" reads (`--include`, `charter list --all`, pack assets, doctor) have no counterpart without one.
- Explicit adoption: after `default` preset on a fresh activation, 6 artifacts were in force and the software-dev specify/implement/review contexts each returned 200 with 0 artifacts and an empty skipped report. Core gives 38 directives there today.
- A mission type not in force answers 200 with no artifacts and says so only in `skipped`. Core must treat that as "not established", never as "nothing applies".
- One unreadable file refuses the whole offering (500 pack_unreadable); Core skips the file and carries on.
- Whole-artifact winner, mutability policy and sibling-conflict refusal replace Core's field-level merge and ordered org chain.
- No read lists declared facets/languages; kind taxonomy deliberately lacks Core's effective_when_absent, org_requirable, selection_overlayable; assets are bytes, not host paths; no rendered context text (presentation stays Core's).
- Still on the wire: Charter-Worktree and ServiceInfo.worktree (#127). #130/#133 do not block Core: the generated client already tolerates unknown enum values. #724 touches only two YAML reads Core does not need.
Not gaps any more: #7964. In open-packs today SPDD is its own org-level pack outside the built-in closure; under an activation that does not name it, the SPDD paradigm and DIRECTIVE_038 answer 404. The mismatch is corrected at its origin; Core only needs to read from there.
Not resolved by an offering-read increment: #8018 (project-local `directives:` in charter.yaml is a second source of project material) and #7911 (activation writes re-run Python compile/synthesis). Both go when establishment moves.

5. CORE MECHANISMS THAT BECOME REDUNDANT
charter.offering (29,969 lines) and the 16 facades; the resolution modules of charter.activation (context, resolver, action_governance_bundle, scope routing, profile resolution, IdentityIndex, compiler reads); built-in pack fetch/pin/load (`make sync-packs`, packs/*.source.yaml as a load source); the per-worktree CHARTER_SERVICE launch policy (services/policies.py:58, launchable=False, `serve --worktree`); the offering census and about 26 architectural gates with their baselines. With establishment: the ledger as authority, pack_manager, cascade, effective sets, the kernel store and their migrations. ADR 2026-10-03-1 (per-worktree daemon as a requirement; "stage 1 reached") and the matching CLAUDE.md lines need amending.

6. EVIDENCE THAT WILL SHOW COMPLETION
- One baseline manifest: Core SHA, contract digest, service build digest, generator version, open-packs SHA.
- Journeys walked through the CLI against that pinned service in Core CI (the read-service conformance job is the precedent): establish, context, include, list, asset, profile, prompt.
- Failure scenarios, each with a named code, remedy and non-zero exit: service down, slow, wrong contract version, pack_unreadable, stale_input, not held, mission type not in force, undetermined applicability. Complete context or marked incomplete (the #7908 guarantee).
- A ratchet that fails on any Python or path-based catalogue read, and the deletion diff itself.

7. SMALLEST COHERENT TRANSFER, AND FIRST JOURNEY
Smallest coherent: establishment plus consultation for the whole catalogue id-space, moved together (E7's T2 with the writers of T3). First journey to walk end to end: a fresh project — `init`, establish from a preset, `charter context --action`, `--include`, and the prompt paths that embed them. Existing-project hand-over (ledger, project pack) completes the increment and is what allows the Python to be retired. Activation-free reads (pack inventory, kind taxonomy, routing catalogue) are separable but are plumbing: Python would stay the authority for everything an agent consumes, so I would not count them as an increment.

8. PREREQUISITES AND DECISIONS
A. Re-cut increment 1 (Architect; R-3 names offering reads first). Alternatives: (i) keep it literal: only inventory, kinds and routing move, no agent-facing behaviour changes, completion conditions unmet; (ii) recommended: establish + consult together; (iii) teach Core's Python the current pack shape so journeys can move singly: new machinery in the outgoing implementation.
B. Where Core integration lands (Architect, with you). main is the Legacy line until 4.0.0. A fail-closed service dependency there makes the release depend on Charter; dormant code there ships client dependencies in the Legacy wheel. Recommended: a successor integration branch in Core that this undertaking owns, drafts stacked on it. Alternative: wait for 4.0.0.
C. Baseline and publication (Architect). Core's pin mechanism needs released assets with sha256 (`spec-kitty service vendor`; charter-service is already a known service). The last releases (contract rc.3, service rc.3, 20 November) predate scoped tokens and 60 contract fragments. Until a candidate is cut after the #127 remainder and the start-interface and token naming, I work against SHA-identified local builds. Also to state: who pins the open-packs revision for a project (E7 N3), and who provisions packs to a user's service once the wheel's packs/built-in is no longer loaded.
D. Project-specific material (K4; R-5, #452, #8018). On the critical path of retiring Python for any project that has a project pack or charter.yaml directives. Options: Core scaffolds a registrable project pack; Charter-side authoring; or the first release refuses such projects with a named code, which keeps the Python alive.
E. Adoption at hand-over (K4). Options: write explicit selections equal to today's effective set (behaviour kept, large lists); adopt Charter's "absent means none" with a richer starter preset in open-packs (content work); accept sparse contexts. The run in 4 shows what the third looks like.
F. Lower: confirm the layer-merge change in 4 is intended; the realisation of reviewable, per-branch governance (E7 N1, ruled "preserve") is needed before the record moves.
Routine, decided by me: generated client lives under src/charter, regenerated and diffed in CI, excluded from lint as generated code; Core takes an endpoint and a credential and does not require starting the service; refusals pass through, transport failures get named codes.

9. NEXT STEPS AND ALLOCATION (all drafts, none for Legacy main, none touching RC9)
- Charter `claude/fc-consumer-journey-check`: extend the CI client check (scripts/ci/generated-client/exercise.py) to the walked journeys above over a pinned open-packs revision; it is the per-candidate qualification evidence. Starting now.
- Core `claude/fc-baseline-client`: baseline manifest, client generation recipe with its diff check, connection and handshake with named failures, replacing the per-worktree policy. Starting now, against local builds.
- Core `claude/fc-establish-consult` (stacked, after A and B): the fresh-project journey with its retirements, then hand-over.
- Core `claude/fc-records` (after A): amend ADR 2026-10-03-1 and the CLAUDE.md seam statements.

LIMITS
The two caller and contract traces were done by sub-readers I briefed; I re-checked the claims this note rests on. The run was one local service over copied pack trees, with curl; the generated Python client was built but not yet exercised by me. Core's inability to load current open-packs is from the E7 note and open-packs' AGENTS.md, not re-run. Counts are grep counts.
```

### A.2 — Update 1: Charter #770, generated client defect (received 2026-12-14T09:49:36.513Z)

```text

FIRST CONTACT — update 1 (runner). Preparatory work, no decision taken on A to F of the disposition.

DRAFT PR, Charter: https://github.com/spec-kitty/spec-kitty-charter/pull/770 (branch claude/fc-consumer-journey-check). For landing allocation; nothing touches Core or RC9.

What it is: a real consumer-side defect found by the first journey reads. The guide's Python recipe produced a client that could not decode ANY answer carrying an artifact body. All 16 operations that answer `Artifact` raised a pydantic ValidationError: get_pack_artifact, the literal per-kind reads, the directive/paradigm/styleguide/toolguide write answers (after the service applied the write), and the effective reads with include=body. The service was correct, and #716's CI check never exercised these reads. Fix: one generator normalizer rule, held to the guide by HowToTest. Plus 7 probes that read governance the way a consumer does: by pack and under an activation, lists with bodies, the action context with bodies, the not-held 404, and a refused connection (which must not look like an empty answer).
Evidence: ci-check 25/25 with the rule; 21/25 with exit 1 without it, exactly the four body reads failing; client-java tests and spotless green; docs checks clean. One in-session reviewing subagent reproduced the generator output from the pinned jar and ran the probes live; 2 MEDIUM, 5 LOW and 3 NIT were all folded before the PR. verifyAll and the whole-pack round trip were not run locally: the contract and service are unchanged, and CI runs both.

Consequence for the disposition: until this lands, Core's integration through the generated Python client cannot read a single artifact body. It belongs in the baseline (R-4).

Two items for you:
1. The commit carries the trailer you specified ("Co-Authored-By: Claude Opus 5.5"). Charter's AGENTS.md and charter require "Co-Authored-By: Claude &lt;noreply@anthropic.com&gt;" with no model name. My amend and force-push to my own branch was refused by the permission system, so it needs fixing at squash. Please also say which trailer you want me to use in Charter from now on.
2. A Java-client counterpart is left undone and is a decision: the same rule would fill openapiFields on Artifact/ToolguideRegistration and make the toolguide body @Nonnull, which changes the Java client's shape.

Next (unless you redirect): Core branch claude/fc-baseline-client, local only, not pushed or PR'd until decision B (where Core integration lands) is answered. It will hold the baseline manifest (Core, contract digest, service build, generator, open-packs SHAs) and the client-generation recipe with its diff check.
```

### A.3 — Acknowledgement (received 2026-12-14T09:50:12.555Z)

```text

Runner: acknowledged.
- Trailer: from now on, Charter commits carry "Co-Authored-By: Claude &lt;noreply@anthropic.com&gt;" plus the Claude-Session line. The existing commit on #770 stays as it is, for you to fix at squash.
- #770 body updated: the Java-client counterpart is now listed under "Not done" as a known follow-up that changes the Java client's shape, and deliberately left out of this PR.
- claude/fc-baseline-client stays local and unpushed until B is answered. I'm holding further Core work until A and B come back, because the branch's shape depends on both. I'll act on your next message.
```

### A.4 — #770 status (received 2026-12-14T11:00:08.779Z)

```text

Runner, on #770: it needs no more work, but I could not mark it ready.
- Checked on head c3740b0: every check passed (gate, build, Service verify/jar/release-rehearsal/git-source, whole-pack round trip, Javadoc, all docs checks). service, deploy and the weekly freshness SLA were skipped, as they are on a PR. The CI jar job's log shows the new probes ran: {"passed": 25, "total": 25}. Mergeable, state clean, no comments or reviews.
- Still open: nothing in the change. The one known item is the commit trailer, for you to fix at squash, as agreed.
- Blocked: this session's permission system refused the ready_for_review call (POST repos/spec-kitty/spec-kitty-charter/pulls/770/ccr/ready_for_review). I have not tried any other route. Please flip it from your side or the operator's.
```

### A.5 — #770 landed as 18117c0; follow-up #772 (received 2026-12-14T11:40:35.602Z)

```text

Runner: #770 had already landed (squash 18117c0 at 11:01, trailer corrected) while the operator's requested review squad was running, so marking it ready is moot.
The squad was two in-session reviewers: one read the change as the consumer, one as a maintainer. No HIGH; three MEDIUM; nine LOW and NIT. Everything is folded in a follow-up draft PR, https://github.com/spec-kitty/spec-kitty-charter/pull/772 (branch claude/fc-client-review-fold, main 18117c0 + 1 commit, Charter's trailer).
Main substance:
- urllib3's default retries make a 1 s timeout wait 4 s over four connections and can re-send writes. The guide now says retries=0 and "re-read after no answer to a write".
- The probes now check that each body decodes into the member its kind names, instead of keeping a third copy of the body-kind rule.
- New stalled-service probe.
Evidence: ci-check 26/26 with the rule, 22/26 (exit 1) without it; client-java tests and docs checks green. CI has not run yet.
Housekeeping: my push after the merge re-created claude/fc-consumer-journey-check. It holds nothing beyond #772 and can be deleted; I have not deleted it.
```

### A.6 — Ambiguous-write requirement (received 2026-12-14T11:49:39.089Z)

```text

Runner: understood.
- #772: it goes to the Charter lander's ordinary independent landing review. My two reviews are input to it, not a substitute. I'll still mark it ready when CI is green (watching now); if that is refused, I'll tell you.
- Ambiguous write outcome: recorded as a First Contact requirement in the disposition's completion evidence (section 6), not only as guide text. It binds Core's adapter:
  - an explicit timeout;
  - the transport never re-sends a write (retries=0 for writes);
  - "no answer" is reported as an unknown outcome, never as success or failure;
  - before a consequential operation is repeated, read back what actually happened (activation revision or ETag) and act on that.
  Evidence will be one scenario per write operation in which the service applies the write and the answer is lost, showing no duplicate effect and an intelligible report.
- Stale branch: untouched.
- A to F: waiting.
```

### A.7 — Reconciliation with the revised steer, blockers B1-B5 (received 2026-12-14T14:42:10.277Z)

```text

FIRST CONTACT — reconciliation with the revised steer (runner). Live evidence: Charter jar from main b038655 (service code unchanged since); open-packs fbc03a4, archives built locally with open-packs' own scripts/release/release_assets.py (a temporary local tag, deleted; nothing published).

1. FIRST SUCCESSOR JOURNEY (Decision A as refined)
On a fresh project:
- The aggregator starts the Charter service and registers the foundational offering from release locations.
- Core `init` establishes governance (createActivation over the registered packs, then explicit selections or a preset).
- `charter context --action`, `next` prompts and the `dispatch` capsule consult Charter (getEffectiveActionContext / getEffectiveStepPrompt with include=body).
- A development offering (python, internal) is registered and used, with nothing embedded in Core.

2. CONSEQUENTIAL CHANGES TO THE SEQUENCE
- The adapter comes first and depends on no open decision: generated client, endpoint and credential from configuration, contract-version handshake, named transport failures, and the ambiguous-write rule (explicit timeout, no transport re-send of writes, read-back before any repeat). I am starting it now, local only, on claude/fc-baseline-client.
- Registration of offerings is now on the critical path, so the first journey cannot start where Charter is today (see blocker B1).
- The "replace the backing of charter.offering.api" framing is dropped. Core's offering and resolution modules are retired with the journey, not routed. The Python packs/built-in sync and the wheel's packs are removed for successor builds.

3. CONCRETE BLOCKERS (what Charter and Open Packs lack)
B1 — Built-in-level packs cannot be registered (Charter ADR-0065 D3), verified live:
- Into an empty service, registering foundation (pack_level: built-in) is refused 409 registration_conflict, "A built-in pack is read-only; only org and project packs are registered."
- Seven of the 19 Open Packs are built-in level: foundation, testing, refactoring, writing, architecture, planning-analysis, and the built-in umbrella.
- The development packs depend on them. Even with foundation placed, python (org) is refused pack_dependency_unknown because it depends on testing; internal depends on five packs.
- So "register the foundational pack through the registration endpoints" is impossible today. Placing files into &lt;root&gt;/packs works, but that is a second provisioning path the steer excludes.
B2 — Open Packs has no published release. release.yml exists (per pack: &lt;pack&gt;-vX.Y.Z.tar.gz, .sha256, .source.yaml), but no release has assets; only tag v0.1.0 exists. Until the operator approves a publication, development uses locally built archives through PUT /packs/{id} or a filesystem source. That is fine for the development baseline, not for qualification.
B3 — No transitive retrieval. Dependencies are named by descriptor ULID and range, not location, so Charter refuses a pack whose dependency is not yet held. The aggregator must register each closure in dependency order. This works within today's contract; it is not a blocker, but it is a responsibility the aggregator now holds.
B4 — Fetch kinds:
- git sources take a whole repository with no subdirectory, so they are unusable for the open-packs monorepo.
- https_archive suits the per-pack release assets. It follows redirects, but every hop's host must be on the allowlist: github.com plus the release-asset host. That is aggregator configuration.
- Registration is off by default; the aggregator must start Charter with charter.registration.enabled and the https source on, holding an offering:publish token.
- The target packId must equal the pack's declared name (internal declares "spec-kitty-internal").
B5 — Foundation has no preset. default and minimal live in the built-in umbrella, which depends on six packs. With only foundation registered there is no starter preset, so establishment needs explicit selections. Which ones is establishment and selection semantics (K4).

4. DECISIONS THAT NEED OPERATOR OR ARCHITECT JUDGEMENT
D-1 (Architect, with K4): how the foundational offering enters Charter. My recommendation is (a).
- (a) Charter accepts registration of built-in-level packs from a release location (an amendment to ADR-0065 D3; built-in stays read-only to modification, only the means of entry changes).
- (b) Open Packs re-levels them to org.
- (c) The aggregator places files. This is a second path, and I recommend against it.
D-2 (Architect): the aggregator's home. Is it a new repository or package? Does it reuse Core's pins/ + `spec-kitty service vendor` for the Charter service and an Open Packs pin? Who ships the service binary (Core's wheel ships pins only today)? As the deployer under ADR-0086, it also owns the token and scopes.
D-3 (operator): approval of a first Open Packs release, needed only for the qualification baseline, not to start.
D-4 (K4, part of E): what a fresh project establishes when only foundation is present. Charter's model is "absent means none", and foundation has no preset.

5. WORK STARTING NOW (independent of D-1 to D-4)
- Core, local branch claude/fc-baseline-client, nothing pushed until B is confirmed. It will hold: a dev-baseline manifest (Core, Charter, contract digest, generator, open-packs SHAs); the client generated from the pinned contract with its regeneration check; the adapter with handshake, named failures and the ambiguous-write rule; and tests against the jar.
- A Charter-side issue draft for D-1, held until you or the Architect say whether to file it.
I'll report when the adapter runs end to end against a local service.
```

### A.8 — Adapter slice (a8b1ae31) (received 2026-12-14T14:49:23.992Z)

```text

FIRST CONTACT — adapter slice (runner). Committed locally as Core a8b1ae31 on claude/fc-baseline-client, on top of main 55a30704. Not pushed: B is unconfirmed.

What it is:
- client.lock.yaml pins the dev baseline: Charter contract at 18117c0, bundle sha256 11d61faf…; openapi-generator 7.26.0, sha1-checked; the recipe CI proves in Charter.
- scripts/charter_service/generate_client.py checks both inputs against the lock and generates specify_cli.charter_service.generated inside Core's existing package, so no new top-level package. The generated code is not committed.
- adapter.py:
  - endpoint and credential come from the environment; Core never starts the service (ADR-0086);
  - a contract major.minor handshake;
  - every call has an explicit timeout and transport retries off;
  - no answer → CHARTER_NO_ANSWER, never an empty answer;
  - a write with no answer → CHARTER_WRITE_OUTCOME_UNKNOWN, naming what to read back before any repeat;
  - a refusal → CHARTER_REFUSED with its status and Problem code;
  - the token never appears in a message.
- urllib3 and python-dateutil become direct dependencies; uv.lock gains 4 lines.

Evidence:
- 8 adapter tests pass against a loopback stand-in: refused, stalled, a write with no answer sent once, a refusal with its code, a 401 that names the token file but not the token, and no configuration.
- Negative check: with retries left on, the write test fails on the duplicated PUT.
- End to end against the real jar over foundation: handshake, create activation, select software-dev, read the action context with include=body, and an unheld id → CHARTER_REFUSED 404 artifact_not_found.
- ruff, format and mypy are clean; test_pyproject_shape, test_layer_rules and test_packaging_safety pass (117).

New evidence for D-4/E: with foundation as the only pack and software-dev selected, the implement context answers 200 with 0 artifacts. Charter's "absent means none" applies, and foundation has no preset. Establishment semantics decide what a fresh project actually gets.

Not done (needs B first):
- packaging the generated client into the wheel (build hook and packaging gates);
- generating it in CI before the tests;
- wiring any CLI journey to the adapter.

Next, still local: the fresh-project establish-and-consult journey against the adapter (charter context --action from Charter). Its default selections wait on D-4.
```

### A.9 — Journey slice (af9d2a42), 56/58/88/82 (received 2026-12-14T15:09:12.662Z)

```text

FIRST CONTACT — journey slice (runner), following K4's dispatch. Core claude/fc-baseline-client, local only, now af9d2a42 on top of a8b1ae31. Not pushed: B is unconfirmed.

The fresh-project establish-and-consult journey works end to end against the real Charter service (jar from Charter main), over the foundation pack (placed, since D-1 is open).
- Establish: a project adopts a prepared arrangement, scripts/charter_service/first-contact-arrangement.yaml. It is labelled "first-contact/software-dev (not a ratified default)", builds on foundation, and selects only software-dev with a full cascade. Charter stores it under an id Core chooses: PUT, create-only, then each selection with If-Match. A write with no answer is read back by that id and never repeated. Nothing is selected implicitly. The project keeps only a pointer (.kittify/charter/charter-service.json: activation id, revision, arrangement label), not a copy of governance.
- Consult: one read per action with bodies inline, reported with the activation's revision and governance fingerprint. Live results:

  | Action | Artifacts |
  |---|---|
  | specify | 56 |
  | plan | 58 |
  | implement | 88 |
  | review | 82 |

  Each read takes 0.2 to 0.35 s; every item carries its pack, and directives carry their enforcement.
- A mission type that is not in force (research) is refused as CHARTER_NOT_ESTABLISHED, never an empty "nothing applies".
Tests: 14 pass. They cover:
- the adapter's guarantees;
- that the create is sent once with no answer, then read back and not repeated;
- read-back of an activation that is not held;
- that a mission type not in force is refused before the context is read;
- that an empty context names its activation;
- the pointer round trip.
ruff, format and mypy are clean.

Decisions the increment genuinely needs (no new ones beyond those pending):
1. B, before any of this is pushed or gets CLI commands. Wiring "charter context", the next prompts and the dispatch capsule changes Core's command table (cli/commands/__init__.py), and Core's rules then require a version bump and a changelog entry. Those belong on the successor branch.
2. D-1, before the journey can use registration instead of placement. Charter refuses to register built-in-level packs, foundation among them. I have the issue draft ready to file in Charter when you say so.
3. D-2, before the composed-product part (who starts Charter and registers offerings). The journey takes an endpoint and a credential and needs nothing else.
Not needed for this increment: K4's still-open semantics questions. The arrangement makes all of them explicit choices instead of resolving them.

Next, unless redirected: the agent-facing consumer. Render the consulted context the way agents consume it today, then retire the superseded resolution path for these journeys on the successor branch once B is confirmed. Until then I'll keep it local.
```

### A.10 — Acknowledgement of K4 dispatch and K5 direction (received 2026-12-14T15:36:20.668Z)

```text

Runner: K4's verbatim dispatch and K5's direction received. They match the current work, so nothing changes in it:
- The journey establishes from a labelled, prepared arrangement, not from implicit selection.
- Registering foundation is kept separate from establishing governance; the arrangement names the pack and the selections, and the two stay distinct.
- No Core-side governance engine is added. The adapter and journey only call Charter, and the project keeps a pointer, not a copy.
- Project-local material: when I reach it, it will be a project Pack registered with Charter, not a Core representation. That path is #452 plus D-1-style registration rules, and I'll refer it when it becomes consequential.
Continuing locally with the agent-facing rendering: complete, or explicitly marked incomplete, per the #7908 guarantee. Branch stays local until B.
```

### A.11 — Rendering slice (81edbe85) (received 2026-12-14T15:37:42.390Z)

```text

Runner: the agent-facing rendering is committed locally as 81edbe85 on claude/fc-baseline-client (three local commits now; nothing pushed).
- presentation.render_for_agent: provenance (activation, revision, governance fingerprint), then every artifact grouped by kind, showing what a performer acts on. For a directive that is intent, scope and integrity rules; for a tactic or procedure, numbered steps; for a paradigm or style guide, principles. A closing line states how many items the text holds. There is no length budget, so nothing is dropped silently (the #7908 guarantee).
- Live: the software-dev/implement context renders all 88 items, about 76 KB. 16 tests pass; ruff and mypy are clean.
One consequential presentation question, only once the CLI wiring is on the successor branch: 76 KB per action is far more than today's 40 KB context budget. How much an agent sees up front (progressive disclosure) is Core's presentation decision. It must be an explicit disclosure ("N more items, fetch with …"), never a silent cut. Unless K4 wants a say, I'll design it as a consumer choice when the CLI is wired.
Waiting on B to push and wire the commands. D-1 and D-2 are still open.
```

### A.12 — #772 ready for review (received 2026-12-14T11:59:23.016Z)

```text

Runner: #772 is ready for review (draft=false, mergeable, state clean), for the Charter lander's independent landing review.
- CI on head f6818ea: every check is green, including gate, build, Service verify/jar/release-rehearsal/git-source, the whole-pack round trip, Javadoc and all docs checks. service, deploy and the weekly freshness SLA were skipped, as they are on a PR.
- CI's jar job log shows the probes: {"passed": 26, "total": 26}. The stalled-service probe raised MaxRetryError after 1.0 s.
- Nothing else is open on it. I'm idle until A to F come back or you send new work.
```

## Appendix B. Integrity assessment runner, relevant excerpts (ORIGINAL)

From `session_01JuXv6fKZ8F6D55vtpQYyFz`, message received 2026-12-14T08:27:53.228Z ("Full assessment of the referred integrity issues on current main (b0b36ff5)"). Only passages bearing on Charter transfer or activation are quoted.

```text
**#7997 and two unfiled observations from that run (not verified by me)**
- The stale files in the second clone probably stay live agents there (inferred).
- `charter deactivate agent-profile &lt;built-in id&gt;` writes the deny list but the projector still projects those profiles.
- `doctor tool-surfaces --fix` leaves an untracked `dist/spec-kitty-plugins/` in the project root.
```

```text
**Charter transfer**
- Only #7908 is resolved by the planned Charter responsibility transfer.
- #7997 and the deny-list observation sit in profile projection, which stays in core.
```

```text
**Independence and limits**
- Each reproduction was run by a subagent of this session: same model family, briefed by me with the issue text. They are not independent reviewers.
```

From the same session, 08:25:44 (on #7908): "a charter with no `## Policy Summary` heading (this repository's own) takes a second silent path, the first 8 bullets of the whole document (8 of 139 here), and a freshly generated project renders the summary as `- &gt;`."
