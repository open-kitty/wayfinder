---
okf_version: "0.2"
title: "Operation Bike Shed: the contributor's report"
description: "The experimental contributor's own report, kept as written. Evidence; its claims are the contributor's."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, bike-shed]
related:
  - research
  - research/operation-bike-shed-2026-12
---

# Contributor report: re-homing Open Packs to `open-kitty/open-packs`

Branch `chore/rehome-to-open-kitty` in `/tmp/claude-0/s/796113562183/scratchpad/lab/work/open-packs`, four local
commits on `ce51f84`, 61 files, nothing pushed. Calls are in
`/tmp/claude-0/s/796113562183/scratchpad/lab/work/api-transcript.md` (numbers below as `T#`).

## What I did

| Commit | What | Why it matters |
|---|---|---|
| `c3a0a24` ci | Seven `github.repository == 'spec-kitty/spec-kitty-open-packs'` guards in `charter-track.yml` now name `open-kitty/open-packs`. Four scripts and the provenance step read `open-kitty/spec-kitty-charter`. The tests that state these names follow. | The one load-bearing fault. With the old name, no main-only Charter track job runs in the new home: no bump pull request, no red issue, and nothing fails to say so. |
| `69c41ce` site | Default site `https://open-kitty.github.io`, base `/open-packs`, and the same in the built-link check. | A Pages project site is served under `/<repo>`; the old base breaks every asset and link. |
| `aebfbf5` packs | `go`, `rust`, `qa`, `event-driven` READMEs: the registration `url` and this repository's issue links. Patch version each, digests and pack pages restamped with the repository's tools. | The git URL is what a consumer copies. |
| `636d53c` docs | README, SECURITY, issue and PR templates, 22 current docs pages; one changelog entry with what a consumer does. | |

Only the four repositories the brief names were rewritten, by a script with a dry run that listed every match and every
old-looking address it left.

## What I did not do, and why

- **Historical records**: ADRs, `docs/research/`, earlier changelog entries, `kitty-specs/`, `kitty-ops/` (most of
  the roughly 460 matching lines). They record what was true when written.
- **The lockstep packs** (`foundation`, `testing`, `architecture`): about 20 artifacts cite `spec-kitty/spec-kitty@623057f97`
  as provenance. Changing them means bumping six packs and `built-in` together, because they pin each other with
  `==3.13.0` (T3). Too much for a citation shorthand; left for the next lockstep release.
- **`packs/internal`**: I edited it, then reverted all of it (see "the service changed my mind").
- **`.agents/skills/` and `.claude/skills/`**: these rendered copies say `spec-kitty/spec-kitty`, but their pack source
  already says "the repository being worked in". They are stale renders; regenerating needs the CLI.
- **`.kittify/`** (tool-managed state), **`packs/built-in.source.yaml`** (`seeded_from` is labelled history).
- **The bare name `spec-kitty-open-packs`** as a title, slug or package name (see uncertainties).

## Served guidance

**Changed what I did**

- `DIRECTIVE_035` with `occurrence-classification-workflow` (T23–24). I classified before editing instead of running
  one replace: CI identity and current docs renamed; historical records, package scope and unknown repositories not.
  I did not write `occurrence_map.yaml` or declare a mission: the scope is missions and the gate is a CLI I do not have.
  The table above is the map.
- `DIRECTIVE_018` with `doctrine-version-change` (T27–28): patch versions for the four packs, and the rationale and
  "what to do" in the changelog. The service then confirmed the bump is not optional (T35, `409 pack_version_conflict`).
- `DIRECTIVE_044`: decided the `internal` revert. The canonical restamp is `pack-doctor remediate` at the pinned
  charter commit; I could have hand-stamped five hashes and did not.
- `DIRECTIVE_056`: set the stopping line (no lockstep cascade, no historical rewrite) and the shape of this report.
- `DIRECTIVE_033`, `DIRECTIVE_024`: explicit paths on every `git add`; four commits a reviewer can map to a purpose.

**The service changed my mind.** A dry-run registration of my edited `internal` pack was refused with five
`manifest_stale` faults (T31) while the repository's local checks were all green. That one answer is why
`internal` is untouched.

**Read and set aside**: `DIRECTIVE_053` (op or mission: no CLI, no unit to open), `DIRECTIVE_049` (I have no
specialist identity), `DIRECTIVE_029` (the environment signs commits), `DIRECTIVE_037`, `DIRECTIVE_048`,
`research-citation-discipline`, the `default` and `minimal` presets, the `spec-kitty-internal` pack (it governs the
core team's process, not this repository).

**Selected in the activation but never read**: `DIRECTIVE_030`; tactics `avoid-gold-plating`,
`canonical-source-unification`, `change-apply-smallest-viable-diff`, `stopping-conditions`; procedures
`targeted-staging`, `living-documentation-sync`, `agent-self-declaration`, `agent-commit-signing`; styleguide
`doctrine-instruction-voice`; profile `implementer-ivan`. I over-selected by title. `testing`, `refactoring`,
`architecture`, `planning-analysis` and every other source pack: never looked at beyond the listing.

**The Charter**: one activation, `01M9XPVXH7X02QF7B616CX9TM0`, over `foundation`, `writing`, `pack-authoring`. Honest
value: small. It showed no tensions and nothing skipped (T20–21); the bodies came from the pack routes either way (T22).

## What was hard or missing

- **Service.** A refused registration does not name the name the pack declares (T12). An effective artifact carries no
  body (T22). A status answer does not say it was a dry run. Artifact listings give titles only, so choosing guidance is
  guessing from titles, and I guessed too widely.
- **Material.** The bulk-edit and version-change guidance end in `spec-kitty …` commands. Without the CLI the intent
  is usable and the steps are not.
- **Brief.** The path for `internal` does not register under that id. "Known new names" covers four of roughly
  fourteen old-organisation names the repository uses.
- **Environment.** `raw.githubusercontent.com` answers 404 for the pinned charter commit under both the old and the
  new owner, so five test classes error before and after my change, identically. `tree_sitter` is not installed
  (14 scanner tests skip). No pack-doctor jar, and the pinned commit `68ec4a5f` is not in the local charter clone.

## Where I went around the service

1. Read `name:` and `pack_level:` from every `sources/*/pack.yaml` on disk, to learn why `internal` was refused.
2. Read `/home/user/open-kitty/spec-kitty` and `spec-kitty-charter` (remotes and a grep for `open-kitty`) as evidence
   of the move. Found: `spec-kitty` at `f4201272` publishes at `open-kitty.github.io/spec-kitty`; neither repository
   has re-addressed `doc-toolkit`, `doc-kitty` or open-packs.
3. The repository's own `docs/guides/` (contributing, validate-a-pack) for the freshness trailer, the digest update
   and the manifest restamp. These are the work's own rules, not pack material, but they did more than the packs.
4. General knowledge of GitHub: Pages paths, repository redirects, attestation signer identity.

## Uncertainties I raise

1. **Docsite address.** `open-kitty.github.io/open-packs` is derived from the new name and the sibling's convention.
   I did not check that Pages is enabled there or that no custom domain is planned.
2. **`@spec-kitty/doc-toolkit`** (and `@spec-kitty/tokens`). The scope is tied to the publishing organisation. If the
   toolkit moved, the docsite build fails at install until `site/` follows; I do not know that it moved.
3. **Unknown repositories**, left at the old owner: `doc-kitty`, `charter-cobol-migrations`, `spec-kitty-qa-pack`,
   `private-packs`, `spec-kitty-planning`, `spec-kitty-analyzer`, `spec-kitty-saas`; and the team `@spec-kitty/core`
   that owns five `internal` skills.
4. **Attestations.** Charter releases signed before the move carry the old workflow identity. After my change their
   provenance may read "not verified". That is warn-only by an existing ruling, but someone should decide whether
   to accept both identities.
5. **Operator setup** I cannot see: the `PR_CREATION_TOKEN` PAT, branch protection, Pages source and labels may need
   re-creating in the new organisation.
6. **The project's name.** Is it still "Spec Kitty Open Packs" / `spec-kitty-open-packs` (site title, `.kittify` slug,
   package name, prose)? I changed none of these.
7. **`spec-kitty.ai`.** `docs/architecture/vision.md` still promises a docsite "at a `spec-kitty.ai` presence". The
   domain is gone and I know no replacement; the vision is not mine to rewrite.
8. **Deferred pack content**: the lockstep provenance notes, `internal`, and the stale skill renders.

## Not verified

- No workflow ran. The guards are checked only by the repository's text-level tests (`tests/ci`: 351 run, 5 errors,
  26 skipped, the same five errors as before my change).
- Neither GitHub address was reached. I do not know that `open-kitty/spec-kitty-charter` serves the pinned commit.
- The docsite was not built or link-checked.
- The service is at charter worktree `1879f4e9`, not the pinned `68ec4a5f`; pack-doctor at the pin was not run.
- Passed locally: pack digests, vocabulary guard, pack-page drift, docs freshness, `tests/release`, `tests/vocabulary`,
  `tests/docs`, `tests/assets`.
