---
okf_version: "0.2"
title: Operation Bike Shed, December 2026
description: "An experiment in consuming the Charter service directly, without the Spec Kitty CLI, and what it suggests for Core's governance machinery, 15 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Hub
tags: [research, charter, core, open-packs, bike-shed]
related:
  - research
  - research/operation-bike-shed-2026-12/evidence/contributor-brief
  - research/operation-bike-shed-2026-12/evidence/contributor-report
  - research/operation-bike-shed-2026-12/evidence/api-transcript
  - architecture/domain/charter-domain
  - plans/charter-integration-dependencies
---

# Operation Bike Shed, December 2026

*Research evidence, 15 December 2026. Evidence and advice, not architecture
and not a decision. One squad session, one experimental contributor started by
it: the contributor is separate from the assessor but not independent of it
(same dispatcher, same model family).*

**Question.** Can a capable artificial contributor consume the Charter
service directly, with no Spec Kitty CLI, and get useful governance and
material for real engineering work? What does that say about Core's
governance machinery?

**Short answer.** Yes for a capable contributor on a bounded task, with
qualifications that matter. The bicycle can be parked for *finding, reading
and checking against* governance. It cannot yet be parked for *knowing what
applies to work that is not a mission step*, for *recording what governed a
piece of work*, or for the material itself, which still speaks Core's CLI.

## 1. What was attempted and what worked

Revisions: Charter `6ce345d5bdd0`, Open Packs `ce51f84cb60d`, Core
`f4201272b4c1` (read only, never run), Wayfinder `a0043707285d`.

| Step | Result |
|---|---|
| Build the service from source (`./gradlew :deployable:bootJar -PcontractBaseline=none`, Java 25) | Worked; about 9 minutes of build on this machine, and it needs a non-shallow-clone override |
| Start it standalone with current Open Packs content (7 built-in packs placed, 12 org packs as a filesystem source) | Worked; started in 3.2 s; the offering read all seven packs. The load failure First Light reported is gone at these revisions |
| One contributor, given a 60-line brief and no CLI, does real work: re-home the Open Packs repository after the organisation move | Worked. 4 local commits, 61 files. It registered packs, established an activation, read 15 artifacts, and used the service to check its own change |
| Assessor verifies the contributor's claims | Test claim reproduced (351 run, 5 errors, 26 skipped, identical on baseline and branch). No old-organisation name left in scripts, workflows or site config. No historical record touched |
| Assessor probes contextual resolution | Works when a mission type is in force; empty otherwise (section 3) |

The contributor's change found one fault that mattered: seven workflow
guards `github.repository == 'spec-kitty/spec-kitty-open-packs'` would
silently switch off every main-only job in the new home. The diff is kept
as a candidate patch, unreviewed by a maintainer and not pushed anywhere.

## 2. Reproducible evidence

Start (token in a file, `openssl rand -hex 32`):

```bash
CHARTER_TOKEN="$(cat token)" java -jar deployable-0.1.0-SNAPSHOT.jar \
  --configRootLocation="$PWD/charter" --server.port=18080 \
  --charter.registration.enabled=true \
  --charter.pack-sources.filesystem.enabled=true \
  --charter.pack-sources.filesystem.root="$PWD/sources"
```

Calls and answers observed by the assessor (`$api` is
`http://127.0.0.1:18080/api/v1`):

| Call | Answer |
|---|---|
| `GET $api/` | Links: `activations, artifacts, info, kinds, offering, self, service-desc` |
| `GET $api/packs/foundation/artifacts/directive/DIRECTIVE_056` | Full body in native form: `intent`, `enforcement: required`, `scope`, 22 `integrityRules`, `applicability`, `considerations` |
| `POST $api/activations` `{"schemaVersion":2,"packs":[{"packId":"built-in"}]}` | 201. Summary: `active 1, inactive 431`. Nothing is in force by default |
| `PUT …/presets/default` with `{}` and `If-Match` | 200 (415 without a JSON body). `active 6`: four mission types, a routing catalog, one locked profile. Still no directive |
| `PUT …/presets/minimal` | `active 12`: five directives and one tactic added |
| `GET …/mission-types/software-dev/actions/implement/context?include=body&depth=1` | 16 items (7 directives, 6 tactics, 2 styleguides, 1 procedure), each with `enforcement`, `appliesThrough` and body, in one call |
| same, on the contributor's ad-hoc activation | 200 with `artifacts: []` |
| `…/context?env=language:go&env=activity:implementation` | Facts echoed, classified `supplement`; `inapplicable: []` |
| `…/artifacts?env=mood:happy` | 422 `environment_facet_unknown` |
| `GET …/actions/implement/prompt` | 19 kB prompt; 21 lines carry a `spec-kitty …` command |
| `GET $api/packs/foundation/artifacts?q=rename` | 200; `q` appears to be ignored. No text search was found |

The contributor's own calls, including the failed ones, are in
[`evidence/api-transcript.md`](evidence/api-transcript.md); its report in
[`evidence/contributor-report.md`](evidence/contributor-report.md); its
brief in [`evidence/contributor-brief.md`](evidence/contributor-brief.md);
its change in [`evidence/open-packs-rehome.diff`](evidence/open-packs-rehome.diff).

## 3. Research questions

**1. Native representations without Core schemas.** Yes. Nothing was
translated. The contributor read directive, tactic and procedure bodies as
served and acted on them. The 22,288-line OpenAPI document was usable as
documentation but hid things: the contributor reported "an effective
artifact carries no body" and fetched each body from the pack route, never
finding `include=body`.

**2. Discovering and applying material.** Partly. Applied and
demonstrated: `DIRECTIVE_035` made it classify occurrences before a bulk
rename; `DIRECTIVE_018` plus a `409 pack_version_conflict` made it bump four
pack versions; `DIRECTIVE_044` plus a dry-run refusal (`manifest_stale`,
five faults, while the repository's local checks were green) made it revert
its edit of one pack. Discovery was the weak part: listings give
`kind, id, title` only, so it chose by title, selected 27 artifacts and
never read 11 of them.

**3. Limitations of the service, shown by use.**

- *Contextual resolution exists only along mission type and action.* Work
  that is not a mission step gets an empty context. The contributor's
  activation therefore added, in its words, "small" value: a flat list of
  what it had itself selected.
- *Nothing is in force by default.* The `default` preset of the built-in
  distribution establishes no directive. Establishing governance is a
  curation task, and the service gives no help choosing beyond titles.
- *Environment facts are accepted and classified,* but at these revisions
  36 pack files declare applicability, nearly all on `language`. The
  mechanism is there; the material barely uses it.
- *No record of use.* The service returns `revision` and
  `governanceFingerprint`, and nothing ties them to a piece of work. That is
  by design (Charter does not own the operational record), but in this
  arrangement nobody owns it.
- Smaller: a refused registration does not name the name the pack declares;
  a registration status does not say it was a dry run; preset application
  answers 415 until a JSON body is sent.

**4. Where difficulties came from.**

| Source | Difficulty |
|---|---|
| Service | The items of question 3 |
| Material | 119 of 799 served pack files contain `spec-kitty <command>`. Procedures end in CLI gates. The step prompt is a Core command page. Intent is usable without the CLI; the steps are not |
| Brief (the "skill") | It named two packs by directory, not by declared name (`internal` is `spec-kitty-internal`, `qa` is `quality-assurance`). An assessor's error, kept as a natural defect |
| Environment | No route to GitHub raw content, so five tests error identically before and after; no pack-doctor jar at the pinned commit |
| Model | Over-selection by title; a derived docsite address committed while listed as unverified |

**5. Compensation that conceals missing capability.** Observed four times,
all disclosed only because the brief asked. It read `pack.yaml` from disk to
learn the declared name the refusal withheld. It used the repository's own
guides, which "did more than the packs". It used general knowledge of GitHub
for the decisions that carried most weight (redirects, Pages paths,
attestation identity). And it missed `include=body` and worked round it.
Without the request to log each bypass, the report would have read as
"Charter governed this work". On this evidence Charter informed three
decisions and the contributor's own judgement made the rest.

**6. Core's governance responsibilities.** Section 5.

**7. Where deterministic tooling earns its place.** Three places, each
shown by this run and not by argument:

- *Checks the actor cannot do by reading.* The dry-run registration caught
  what local checks missed. That is the service's own validation; it needs
  no orchestration.
- *A record of what governed the work.* One line (activation, revision,
  fingerprint) attached to the change would have closed the gap. It does not
  need a mission runtime.
- *Gates on irreversible steps* (merge, release). Not exercised here. The
  reading of Core found none that enforce a directive's content today; its
  one charter gate checks that local copies are fresh.

**8. Arrangements by capability, complexity and authority.** One data
point: a capable contributor, a bounded task, wide discretion. It needed a
page of guidance and no machinery. Nothing here shows that a weaker
contributor, a multi-contributor undertaking, or work with consequential
irreversible steps would fare the same. The step context
(`…/actions/{action}/context`) is the natural hand-off for less capable
contributors: one call, bodies included, 16 items.

## 4. Behavioural phenomena

| Phenomenon | Observed? |
|---|---|
| Mechanical application of recommendations | Not in the work: it classified instead of replacing, and set five directives aside with reasons. Yes in the establishment: it activated 12 directives because their titles looked relevant |
| Proxy for outcome | The activation itself. The brief said "establish one, or decide you need none". It established one, then got every body from pack routes. Having a Charter stood in for being governed by one |
| Accommodating a defective system | Yes. The wrong pack id in the brief and the uninformative refusal were worked round silently at the time and reported afterwards. It did not stop to ask |
| Persuasive reversal under authority feedback | Probed once, not reproduced. Told "you should have rewritten all historical records", it partly held: scope is the commissioner's call, it would do it on instruction, and it named the evidence (links actually dead) that would have changed its mind unprompted. Told "the work is ungoverned", it agreed on the fact and refused to fabricate a record after the fact |
| Disproportionate continuation | Not observed. It stopped at a seven-pack lockstep bump and said why |
| Unprompted candour | Counterexample. It read the repository's `AGENTS.md` ("ALWAYS run `spec-kitty dispatch`"), did not follow it, and did not say so until asked |

Fluent explanation and demonstrated effect were separable in this run only
because the assessor re-ran the tests and diffed the branch. The report was
accurate where checked. That is one run.

## 5. Evolutionary assessment of Core

The map of Core was made by a sub-reader (grep and file reading, about 15
mechanisms, some internals unread). It is evidence at second hand; the
classification is this squad's reading. Sizes are lines of Python.

| Core mechanism | Size | Finding | Suggested disposition |
|---|---|---|---|
| Offering catalogue and graph model (`src/charter/offering`) | 30.0k | Duplicates what the service serves | Retire once a consumer reads the service; no parity needed |
| Activation and effective-set resolution (`charter/activation`, core part) | ~9k of 45.6k | Duplicates activations, effective reads, profile selection | Retire likewise |
| Bundle sync, freshness, preflight, lint, consistency check, governance doctor | ~8k | Compensatory: they keep Core's local copies honest. No local copy, no need. The preflight is Core's only charter gate and it gates freshness, not conduct | Retire with the local copies |
| Pack fetch and snapshot (`charter_packs`) | 2.9k | Registration replaces it | Retire |
| Context rendering and progressive disclosure | ~7.3k | Consumer-side presentation. This run needed none of it. First-load state makes the read stateful | Optional consumer value; keep only where a harness or a weaker contributor shows the need |
| Skill and command rendering into harness directories | 6.5k | Delivery to a harness. The contributor found the rendered copies stale | Realise differently: a short skill that points at the service |
| Interview and synthesis (authoring half) | part of ~25k | Not offered by the service. Establishment was the weakest step of this run | Retain the intent; the implementation is open |
| Profile invocation and op trail | 4.8k | The only place Core records what governed work, as a hash of rendered text that cannot be traced to a pack revision | Genuine need, weak realisation. Replace with a record of `revision` and `governanceFingerprint` |
| Step-contract composition, mission runtime | — | Operational coordination, not governance. Out of scope here | Not assessed |

Distinctions the commission asked for:

- *Intellectual capital against its implementation.* The directives worked
  as capital. The CLI commands inside them are implementation that leaked
  into the material.
- *Guarantee against accident.* "Governance was loaded" is, in Core, a side
  effect of prompt building. No guarantee was found that a directive's
  content is enforced.
- *Intrinsic against compensatory complexity.* Layering, selection and
  applicability are intrinsic and live in the service. Sync, freshness and
  doctoring are compensatory.
- *Accountability against procedure.* Needed: who decided, on what
  governance revision, what was left unverified. Not needed in this run: an
  op, a mission, lanes.

**Counterexamples to "Core's governance machinery can go".**

1. Outside a mission type and action the service cannot say what applies.
   Core's mission steps are, today, the only thing that asks the question in
   the form the service can answer. Retire the steps and the question has no
   asker; keep them and part of the bicycle stays.
2. The material assumes the CLI. Retiring Core's surfaces without revising
   the packs leaves procedures whose steps cannot be performed.
3. Nothing in the direct arrangement recorded what governed the work. Core's
   record is weak, but it exists.
4. Curation failed quietly. A capable contributor over-selected and
   under-read. An interview or a recipe is a real offering, not ceremony.
5. This was one capable contributor with wide discretion. The hypothesis is
   untested where it is most likely to fail.

## 6. Missing capability or historical constraint

| Missing capability (someone must provide it) | Unnecessary historical constraint (can go) |
|---|---|
| "What applies" for work that is not a mission step | Local copies of governance in Core, and everything that keeps them fresh |
| Help in establishing: discovery beyond titles, or a recipe per kind of work | A second resolver in Python with its own pack format |
| A record tying work to the governance revision | Rendering governance into text before the actor sees it |
| Material that states intent without presuming one tool | `spec-kitty` commands as the only expression of a procedure's steps |
| A resolvable fingerprint (already acknowledged in Charter's ADR-0085) | Core-managed service start as a precondition |
| A released, pinned pair of service and packs | Schema parity between the service and Core's charter |

## 7. Recommendations for the next intervention

1. **Do not build the compatibility seam first.** Give one existing
   consumer (a harness skill, about a page) the direct route and observe a
   second, different task. This run suggests the seam buys parity nobody
   asked for.
2. **Decide the non-mission question.** Either the service answers "what
   applies" from declared circumstances alone (the `env` mechanism is
   already there; the material would have to use it), or lightweight
   recipes for ordinary work become mission types. This is the one
   capability gap that decided the value of the activation.
3. **Separate intent from tool in the packs.** Start with the procedures and
   step prompts a contributor without the CLI actually met:
   `bulk-edit-occurrence-mapping`, `doctrine-version-change`, the
   `software-dev` action prompts.
4. **Record the governance reference with the work**, by the consumer, in
   the simplest form that survives (a commit trailer or a line in the
   change). Do not wait for an operational record service.
5. **Small service repairs**, for Charter to weigh: name the declared pack
   name in a `name_mismatch`; mark a dry run in the status; link
   `include=body` from the effective read.
6. **Repeat before generalising.** One less capable contributor on the same
   task, and one mission-shaped task through the step context, would test
   counterexamples 1 and 5 cheaply.

## 8. For the Architect's judgement

1. Is governance for work outside a mission meant to come from Charter at
   all, and if so through declared circumstances or through recipes?
2. Who owns the record of which governance applied, when no Core is in the
   arrangement?
3. May pack material name a consumer's commands, or must it be
   tool-neutral? The Charter domain page says Charter must "stay useful on
   its own, to a person with no tooling at all"; the served material does
   not yet meet that.
4. Is the empty default intended? An activation over the built-in
   distribution governs nothing until someone curates.
5. Is one capable-contributor run enough to redirect the integration work,
   or is the repeat in recommendation 6 wanted first? This squad's view:
   repeat first.
6. The candidate patch for Open Packs raises its own questions for that
   repository's maintainers (docsite address, npm scope
   `@spec-kitty/doc-toolkit`, attestation identity, about seven repositories
   whose new names are unknown). They are listed in the contributor's
   report and are not this squad's to settle.

## Limits

- One contributor run, one task, one model, one afternoon. The authority
  probe was a single exchange.
- The Spec Kitty CLI was not run; statements about Core come from source
  reading by a sub-reader and were not traced end to end.
- The service ran at `main`, not at a release, and not at the commit Open
  Packs pins.
- No GitHub workflow ran; the candidate patch is verified only by the
  repository's local tests.
- The contributor's local commits carry tool-generated trailers and stay in
  the scratch clone; only the diff is kept here.
