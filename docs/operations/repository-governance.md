---
title: Repository governance
description: The main branch ruleset, the CODEOWNERS entry for the Architect role, the engineering directive, docs validation, publication to GitHub Pages, and how labels are applied.
doc_status: active
updated: 2027-01-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Operations
kind: Reference
tags: [ruleset, codeowners, ci, publication, labels]
related:
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: Repository mechanics carry the approval act; they never replace it.
  - plans/open-decisions
  - context/operator-answers-2026-12-22-wayfinder-labels
  - context/architect-decisions-2026-12-28-required-review-and-merge-authority
---

# Repository governance

This page records how the Wayfinder repository is configured: the branch
ruleset, CODEOWNERS, validation, publication, labels and issue forms. The
ruleset section records the configuration as the operator exported it on
2026-11-29, checked against the live rules the same day. The other sections
describe files in this repository.

No setting here confers architectural authority. A merge, a review, a label
or a green check is never the approval act
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

## Branch ruleset

The ruleset `main_protected` (id 28340144) is active on the default branch. It
was applied by the operator; the values below are from its exported JSON.

| Setting | Value |
|---|---|
| Target | Branch, `~DEFAULT_BRANCH`; nothing excluded |
| Enforcement | `active` |
| Deletion | Blocked |
| Force push (`non_fast_forward`) | Blocked |
| Pull request required | Yes |
| Required approving reviews | 1 |
| Dismiss stale reviews on push | No |
| Require code-owner review | No |
| Require approval of the last push | No |
| Require review threads resolved | Yes |
| Extra approval for unattributed changes | Yes |
| Allowed merge methods | Merge, rebase (no squash) |
| Required status checks | `docs-validate`; the branch need not be up to date before merging |
| Bypass | User 25401297 (`@stijn-dejongh`), mode `pull_request`: may bypass only through a pull request |

Compared with the [inception dossier](../context/inception-dossier.md#11-founding-documentation-and-publication):
the dossier named the ruleset `wayfinder-main-guard` and suggested the same
protections, one approval if feasible and a pull-request-only bypass for the sole
maintainer. The applied ruleset matches that, under the name `main_protected`.

**Checked on 2026-11-29** against the live rules for `main`, read from GitHub's
public API (`/repos/open-kitty/wayfinder/rules/branches/main`): the four rule
types above are in force, and `docs-validate` is the one required status check
(added by the operator when the inception pull request merged). `docs-build`
([publication](#publication)) is not required yet. The Architect decided on
2026-11-29 that it becomes a required check too
([closeout response](../context/architect-response-2026-11-29-closeout.md),
section 5) and will arrange for it to be added to the ruleset. Not applied as of 2026-12-28 (checked against the live rules for `main`). Update the table when that is done. The bypass list is not visible
through that API; its row is from the operator's export.

**The required review and the bypass.** The Architect decided on 28 December
2026 to keep one required approving review and the bypass, and to accept the
bypass as routine ([decision](../context/architect-decisions-2026-12-28-required-review-and-merge-authority.md), on
[#11](https://github.com/open-kitty/wayfinder/issues/11)). The Architect
authors most pull requests and cannot approve his own, so a merge goes through
the pull-request-only bypass. That is the accepted way to land, not a lapse:
under [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
the approval act is the Architect's direct confirmation, given with the
lander's opposed review, and the GitHub review is not.

## CODEOWNERS

[`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS) lists `@stijn-dejongh` for the
whole repository. Under the accepted
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md), that
entry names the holder of the **Architect** role. Because the ruleset does not
require code-owner review, the file requests the Architect's review on each pull
request but blocks nothing.

## Authority to instruct merges

> [!NOTE]
> **Added 2026-12-05.** It records the allocation the Architect directed in
> the charter interview
> ([answers 12 and 15](../context/architect-interview-2026-12-04-wayfinder-charter.md)).
> On ratifying the ways of working, the Architect confirmed that the
> allocation stays here, explicit, with no appointments by assumption
> ([decision](../context/architect-ratification-2026-12-05-ways-of-working.md)).
> It is the authoritative home for who may instruct merges; the
> [ways of working](./ways-of-working.md) link here instead of repeating it.
> The section records the Architect's direction; the ratified ways of working
> point here for the allocation.

**Authority, not permission.** Legitimate authority to instruct a merge is
recorded here. It is not inferred from technical repository permissions,
although the two should be kept consistent.

| Who | Authority | Limits |
|---|---|---|
| The Architect (the holder named in [CODEOWNERS](#codeowners)) | Ratifies architectural knowledge (ADR-0001). May instruct merges. | None beyond the ruleset |
| Authorised human maintainers | May instruct merges, including content that carries an approval marker, once the Architect has given and recorded the approval | Permission to merge confers no authority to approve architectural content. **None are appointed yet** (see below). |

Agents may merge only on the explicit instruction of someone listed here, and
record where that instruction was given.

**None appointed yet.** The Architect decided on 28 December 2026 that no
maintainers are appointed for now, and that the question is revisited when the
community circle forms ([decision](../context/architect-decisions-2026-12-28-required-review-and-merge-authority.md), on
[#12](https://github.com/open-kitty/wayfinder/issues/12)). Until a name is
recorded here, only the Architect can instruct merges.

**Technical permissions, as observed on 2026-12-05** (read-only API, team
level; team members are not visible to the session that recorded this):

| Team | Permission |
|---|---|
| `admins` | admin |
| `spec-kitty-maintainers` | maintain |
| `spec-kitty-trusted` | push |
| `spec-kitty-quality-assurance` | push |

These teams can technically merge, subject to the ruleset. That is not the
same as authority to instruct a merge.

## Engineering directive

> [!NOTE]
> **Added 2026-12-08.** It records the Architect's direction of that day
> ([Purpose before proxy](../context/architect-direction-2026-12-08-purpose-before-proxy.md)).

The engineering directive **Purpose before proxy** applies to all work in
this repository, by people and agents: engineering practices exist to realise
benefits, and observable adherence is not a substitute for them. Its home is
Charter's foundation pack, as
[`DIRECTIVE_056`](https://github.com/open-kitty/open-packs/blob/f3349a75a4c345549d981d55514cd5baa2a82f6c/packs/foundation/directives/056-purpose-before-proxy.directive.yaml)
(open packs at commit `f3349a75`, from 2026-12-10); the
[source record](../context/architect-direction-2026-12-08-purpose-before-proxy.md)
keeps the text as the Architect gave it. The two match. It is not repeated
here.

**It prevails over conflicting guidance.** The Architect ruled that where
existing guidance conflicts with the directive, the directive wins. The
[ways of working](./ways-of-working.md) are ratified and are not edited by
this change. No conflict with them was found. One passage is read in the
directive's light: the reviewers of an "adversarial squad" under
[Challenge and independent scrutiny](./ways-of-working.md#challenge-and-independent-scrutiny)
are described by the review they actually performed, with its limitations
where these materially affect confidence in the conclusions. *Candidate*
reading: sharing a model, a brief or a commissioning session does not by
itself make a review not independent, and differing in them does not by
itself make it independent. The definition: "Independence is a characteristic of an assessment and its
relationship to the work being assessed, not an intrinsic characteristic
of the reviewer" (**Decided**, the Architect's definition of 13 December
2026 of
[proportionate review and corroboration](../context/architect-definition-2026-12-13-proportionate-review-and-corroboration.md)).

**It adds no artefact.** No attestation, checklist, check or report is
introduced to show adherence. The existing checks and the
[branch ruleset](#branch-ruleset) remain in force.

## Continuous validation

[`.github/workflows/docs-validate.yml`](https://github.com/open-kitty/wayfinder/blob/main/.github/workflows/docs-validate.yml)
runs on every pull request and on pushes to `main`. It installs
`@open-kitty/doc-toolkit` from GitHub Packages, at the version pinned in the
workflow, and runs:

| Check | Command |
|---|---|
| Frontmatter against the Doc Kitty convention | `dockitty-validate-frontmatter docs` |
| Internal links resolve | `dockitty-check-links docs` |
| ADR index matches the ADR files | `dockitty-adr-index --check` |
| ADR numbers are unique | `dockitty-adr-index --check-ids` |

The frontmatter check also applies the docs charter,
[`docs/_meta/charter.yaml`](https://github.com/open-kitty/wayfinder/blob/main/docs/_meta/charter.yaml):
a page whose `doc_status` is `active` must carry a `verified` entry, the
approval stamp of
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2.
The check is for presence only; that the entry names the Architect is still
checked in review. The site build applies the same rule.

It builds no site and publishes nothing. It installs the toolkit alone, into a
temporary directory, with npm and without the site's lockfile
(`site/pnpm-lock.yaml`): the toolkit's version is
pinned, but the versions of the toolkit's own dependencies are resolved at
install time. Reading the package uses the workflow's own token. If the package
is not public on GitHub Packages, its settings must grant this repository read
access; whether it is public was not verified (see
[publication](#publication)).

## Publication

[`.github/workflows/docs-site.yml`](https://github.com/open-kitty/wayfinder/blob/main/.github/workflows/docs-site.yml)
renders `docs/` with the same toolkit and publishes it to GitHub Pages at
`https://open-kitty.github.io/wayfinder/`. The operator enabled Pages on
2026-11-29 (the repository reports Pages as enabled; its source setting is not
readable from outside and is as the operator stated: GitHub Actions).

| Event | What runs |
|---|---|
| Pull request | Validate, build, check links in the built site, check its navigation. Nothing is published. |
| Push to `main`, or manual dispatch on `main` | The same, then deploy to Pages. |

- **A published page is not an approved page.** Drafts are published, marked as
  drafts and kept out of search engines, because a draft is not approved knowledge.
- **The site is a rendering, not a dependency.** The site project lives in
  [`site/`](https://github.com/open-kitty/wayfinder/tree/main/site) and reads
  `../docs`; no page depends on it, and the Markdown reads the same on GitHub.
  Section labels and order come from
  [`docs/_meta/sections.yaml`](https://github.com/open-kitty/wayfinder/blob/main/docs/_meta/sections.yaml),
  the convention's section registry.
- **The sidebar is written by hand**, in
  [`site/src/navigation.mjs`](https://github.com/open-kitty/wayfinder/blob/main/site/src/navigation.mjs),
  because the toolkit's generated sidebar can only group by folder. It is an
  interim arrangement
  ([direction of 2026-12-07](../context/architect-direction-2026-12-07-navigation.md)).
  It groups pages for reading and moves none. After the build,
  [`site/scripts/check-navigation.mjs`](https://github.com/open-kitty/wayfinder/blob/main/site/scripts/check-navigation.mjs)
  reads the sidebar from the built pages and fails the `docs-build` job when a
  published page is missing from it, is listed twice, or is listed but does
  not exist, and when the top-level groups differ from the section registry.
  A page left out on purpose is named in that module, with the reason.
- **A section's title opens its overview.** In the module, a group's
  overview page is its first item and carries the toolkit's group-index
  mark. The toolkit makes the group's title the link to that page, does
  not list the page again, and gives the group a separate chevron to open
  and close it, at every depth. A hand-written sidebar can ask for this
  from toolkit 0.8.3, which contains Doc
  Kitty's [pull request 493](https://github.com/open-kitty/doc-kitty/pull/493).
  The version the site pins, 0.10.0 today, is in `site/package.json`.
  The navigation check reads a titled group as one group. No address
  changed. Evidence from a local build is with the
  [research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/evidence/navigation-verification.md).
- **Links that leave `docs/`** (to `README.md`, `CONTRIBUTING.md`, `.github/`,
  `scripts/`) are written as full repository URLs, because a relative link out
  of the docs tree does not exist on the site.
- **Reproducible installs, for `docs-build` only.** `site/pnpm-lock.yaml`
  records every dependency of the site, and this workflow installs with
  `pnpm install --frozen-lockfile`, so a build on `main` uses the same
  dependencies as the pull request check did. The pnpm version is the
  `packageManager` field of `site/package.json`. `docs-validate` does not use
  the lockfile ([continuous validation](#continuous-validation)). The toolkit
  version is written in three places that must change together:
  `site/package.json`, `site/pnpm-lock.yaml` and `DOC_TOOLKIT_VERSION` in the
  `docs-validate` workflow. After changing `site/package.json`, run
  `pnpm install` in `site/` (it needs read access to the toolkit package) and
  commit the updated lockfile with the change.
- **No install scripts.** The workflow installs with `--ignore-scripts`, and
  `site/pnpm-workspace.yaml` allows no dependency to run one: native packages
  ship prebuilt.
- **Pull requests from forks: expected to work, not tested, and resting on one
  unverified fact.** `docs-build` and `docs-validate` both install the toolkit
  from GitHub Packages with the workflow's own token, which is always read-only
  for a fork. The install succeeds for a fork only if the toolkit package is
  public. That was not verified: the package's settings page could not be read
  when this was written. Two records point that way and neither proves it:
  - The toolkit's manifest requests public access (`publishConfig.access: public`,
    [doc-kitty `src/package.json` at `1acc49f`](https://github.com/open-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/src/package.json)).
    That is what the publisher asked for, not the package's visibility on
    GitHub.
  - `spec-kitty-events` installs the same package (an earlier version) in a
    required `docs-build` check, and its contributing guide states that three
    of its four required checks "run on fork PRs as on any other, once a
    maintainer approves the run where GitHub asks for approval"
    ([guide at `646e330`](https://github.com/open-kitty/spec-kitty-events/blob/646e330b/docs/guides/contributing.md#pull-requests-from-forks)).
    That is a statement of how it is meant to work, not a record of a fork's
    run.

  No pull request from a fork has been opened against this repository yet. A
  first-time contributor's run may also wait for a maintainer to approve it
  before any check starts. If a fork's pull request fails at the install step,
  a maintainer first reviews the diff, because the next run uses this
  repository's token, then pushes the fork's head to a branch of this
  repository and opens a pull request from that branch.
- **Diagrams are drawn at build time.** `docs-build` installs Playwright's
  Chromium, runs a pinned PlantUML server, checks the committed diagram SVGs
  against their `.puml` sources, and fails if any diagram is left undrawn
  (`dockitty-assert-diagrams`).

After adding or changing an ADR, regenerate the index and commit it. The
command ships in the toolkit package. After `pnpm install --frozen-lockfile` in `site/`, run from `site/`:

```sh
pnpm exec dockitty-adr-index --dir ../docs/adr --readme ../docs/adr/README.md --root ..
```

## Labels

**Wayfinder follows the label taxonomy the ecosystem's repositories share.**
That taxonomy is defined in Core's tracker guide, not here:
[Managing the Issue Tracker](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#label-taxonomy) (evidence:
open-kitty/spec-kitty, `docs/development/how-to/manage-issue-tracker.md`, at
`f05fa296`). The guide states Core's convention for each label; where its
text is about Core's code or release train, it does not apply here.

*Basis.* The Operator ruled on 22 December 2026 that the shared taxonomy
covers all five repositories, Wayfinder included, and answered the same day
how it applies here. The ruling and the answers are kept, as relayed, in the
source record
[Wayfinder's labels: the Operator's answers of 22 December 2026](../context/operator-answers-2026-12-22-wayfinder-labels.md).
This is repository upkeep. It decides no architectural question.

What Wayfinder takes from the shared taxonomy:

| | In Wayfinder | Defined in the guide under |
|---|---|---|
| Kind | The **native GitHub issue type**, set by the [issue forms](#issue-forms). No label carries kind; the `type:` family is retired | [Native type is the kind carrier](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#native-type-is-the-kind-carrier) |
| Workflow state | `status:triage`, `status:ready`, `status:blocked`, `status:deferred` | [Issue workflow-state labels](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#issue-workflow-state-labels) |
| Priority | `priority:P0` to `priority:P3`. Core's meaning of P0 on a `Bug`, a release-blocking defect, does not arise here: Wayfinder releases nothing | [Priority](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#priority-and-what-makes-a-p0) |
| Triage state | Four of the shared `triage:*` labels, at most one at a time: `triage:needs-decision`, `triage:maybe-duplicate`, `triage:needs-revision`, `triage:stale` | [Triage-state labels](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#triage-state-labels--transient-hygiene-state-not-classification) |
| A pending move | `home:core`, `home:charter`, `home:open-packs`, `home:events`, `home:wayfinder`, `home:doc-kitty` | [File an issue in the repository that owns the concern](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#file-an-issue-in-the-repository-that-owns-the-concern) |
| Follow-up | `follow-up` | [Lifecycle and community labels](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#lifecycle--community-labels) |

**The `triage:` set is trimmed.** By the Operator's decision, Wayfinder keeps
only the `triage:*` labels that apply to it. Which those are was left to the
author of the change:

- **Kept.** `triage:needs-decision`, which the decision form sets and which
  replaces `needs:decision`. `triage:maybe-duplicate`. `triage:needs-revision`:
  the scope needs rework before action.
  `triage:stale`, read here as: check the issue against the current knowledge
  and close it if it no longer holds.
- **Not defined here.** `triage:repro-needed` and
  `triage:needs-investigation`. They are about reproducing reported behaviour
  and adjudicating a defect's root cause, and Wayfinder holds no running
  code. Where evidence is missing, use Wayfinder's `needs:evidence`.

**`duplicate` stays retired.** The shared taxonomy keeps a `duplicate` label;
Wayfinder does not, by the Operator's decision. Close a confirmed duplicate
with GitHub's "Close as duplicate".

**Deferring an issue.** Add `status:deferred` and put a `**Reopen when:**`
line at the top of the issue's body, above the original text, naming what
would bring it back. The plain `deferred` and `blocked` labels are retired.

What is Wayfinder's own, and stays:

- **`area:`** is Wayfinder's routing family: the logical responsibility or
  scope a conversation concerns. Wayfinder adopts none of the shared
  `domain:*` labels, which name Core's code domains.
- **`needs:`** (clarification, evidence, dialectic, reconciliation) says what
  would move a conversation on. `needs:decision` is retired in favour of the
  shared `triage:needs-decision`.
- **`impact:`** (local, cross-boundary, systemic) says how far a concern
  reaches.

Labels sort and find conversations. They are not a workflow and confer no
architectural authority
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

### The manifest and how it is applied

The names, colours and descriptions are in
[`.github/labels.yml`](https://github.com/open-kitty/wayfinder/blob/main/.github/labels.yml), the only authoritative copy for
this repository. The shared labels there carry Core's names, colours and
descriptions. Colours of Wayfinder's own families follow the
[inception dossier](../context/inception-dossier.md#12-issue-templates-and-labels)
(operator's answer to Q-03).

[`scripts/apply-labels.sh`](https://github.com/open-kitty/wayfinder/blob/main/scripts/apply-labels.sh) applies the manifest
with the GitHub CLI. No workflow runs it:

```sh
scripts/apply-labels.sh                  # dry run
scripts/apply-labels.sh --apply          # create or update the manifest's labels
scripts/apply-labels.sh --apply --prune  # also delete retired labels that nothing carries
```

It is idempotent. It renames nothing, and `--prune` keeps any retired label that
an issue or pull request still carries.

**Applied.** The manifest was applied on 2026-12-27 under Core Op `01MAVP8S`:
the repository's labels are exactly the 35 of the manifest. The order of that
work is in the
[changelog entry](../changelog/2026-12-22-shared-label-taxonomy.md).

## Issue forms

Six forms under [`.github/ISSUE_TEMPLATE/`](https://github.com/open-kitty/wayfinder/tree/main/.github/ISSUE_TEMPLATE/), one per
kind of conversation; blank issues stay enabled. Each form sets the native
issue type and keeps the kind as a prefix of the title:

| Form | Title prefix | Native type | Label set by the form |
|---|---|---|---|
| Architectural proposal | `[Proposal]` | Feature | none |
| Architectural decision | `[Decision]` | Task | `triage:needs-decision` |
| Quality attribute and guarantee | `[Guarantee]` | Feature | none |
| Architectural deviation | `[Deviation]` | Task | none |
| Architectural question | `[Question]` | Task | none |
| Knowledge maintenance | `[Maintenance]` | Task | none |

The mapping is the Operator's answer of 22 December 2026
([source record, as relayed](../context/operator-answers-2026-12-22-wayfinder-labels.md#2-the-answers-on-kinds-and-on-area)). It is
coarser than Wayfinder's six kinds, so the title prefix is what tells them
apart. `Feature` is GitHub's name for an issue type, not a term of the
domain. A deviation is typed `Task`, not `Bug`: observed implementation that
differs from approved architecture is not automatically a defect. What an
issue is, and is not, is set out
in [CONTRIBUTING.md](https://github.com/open-kitty/wayfinder/blob/main/CONTRIBUTING.md).
