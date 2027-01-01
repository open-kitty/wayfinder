# Contributing to Wayfinder

Wayfinder holds architectural knowledge, not code. Contributions are questions,
proposals, corrections and evidence. This page says how each enters the
repository and what each does — and does not — mean.

Start with the knowledge base itself: [docs/README.md](docs/README.md).

How contributors work in Wayfinder (who decides what, evidence, decisions,
challenge, language, writing, traceability and attribution) is set out in the
[ways of working](docs/operations/ways-of-working.md). This page covers the
mechanics.

## Four different things

This applies [ADR-0001](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md)
§7, which is authoritative where the two differ.

| Thing | Where | What it means |
|---|---|---|
| **An issue** | GitHub issues | A request for architectural consideration. A conversation, not a decision. |
| **A proposed knowledge artefact** | A pull request adding or changing pages (`doc_status: draft`) or ADRs (`## Status` *Proposed*) | A candidate for approval. Proposed knowledge is not authoritative. |
| **An approved knowledge artefact** | A page or ADR on `main` carrying the approval marker of [ADR-0001](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md) | Authoritative within Wayfinder's scope: ecosystem-level intent, quality attributes, invariants, acceptance criteria and their allocation. |
| **Delegated implementation work** | The component's own repository and tracker | Work that a component does under its own governance. Wayfinder does not track it and does not own component contracts. |

> **No label, closed issue or merged pull request confers architectural
> authority by itself.** Only the explicit approval act defined in ADR-0001
> does.

## Raising an issue

Pick the form that fits; a blank issue is always available for anything else.

| Form | Use it for |
|---|---|
| Architectural proposal | A direction or structural change you want considered |
| Architectural decision | A decision that needs to be made, with its constraints and alternatives |
| Quality attribute and guarantee | A quality or guarantee the ecosystem should uphold |
| Architectural deviation | A difference between approved architecture and what is built |
| Architectural question | Something unclear or unstated |
| Knowledge maintenance | A page that is wrong, stale, duplicated or broken |

You do not need a solution, an exhaustive analysis or formal evidence to open an
issue. Enough context to understand the concern is enough.

**Deviations are not automatically defects.** A deviation may be resolved by
changing the implementation (in the component's repository), by revising the
architecture (a proposal here), or by accepting it explicitly.

## Proposing knowledge

1. Branch from `main` and open a pull request.
2. Follow the [Doc Kitty convention](https://github.com/open-kitty/doc-kitty/blob/349610bd6e1da1c7b13dde281c1c0b6f3bd7d01a/docs/context/convention.md):
   the section tree, kebab-case file names, one concern per file, full
   frontmatter, relative links inside `docs/`, and links to other repositories
   pinned to a commit.
   The convention's guide to split files over about 300 lines is advice here,
   not a limit: keep a page whole when splitting it would cost coherence
   ([answer Q-14](docs/plans/open-decisions.md#settled-earlier)).
3. New or changed pages are `doc_status: draft`. New ADRs start from
   [the template](docs/adr/template.md) with status *Proposed*.
4. Name the page's architectural view in its opening note (for example domain
   decomposition, bounded context, logical architecture). Every page describes
   the intended architecture, so do not state a scope. Its authority, candidate
   or ratified, is shown by its metadata, not by the note; a new page is a
   candidate
   ([ADR-0003](docs/adr/0003-wayfinder-scope-authority-and-views.md), decisions
   1 and 3).
5. Keep one authoritative home per item. Link to it; do not copy it
   ([ways of working](docs/operations/ways-of-working.md#one-authoritative-home)).
6. Cite evidence by repository, path and commit, and mark it as evidence
   ([ways of working](docs/operations/ways-of-working.md#evidence-and-intent)).
7. Do not mark your own work approved
   ([ways of working](docs/operations/ways-of-working.md#authority-and-participation)).
8. Add a new page to the navigation, in the same pull request
   ([navigation](#navigation)).

### Navigation

The site's sidebar is written by hand in
[site/src/navigation.mjs](site/src/navigation.mjs). It groups pages for
reading and moves none. It is an interim arrangement, accepted by the
Architect's
[direction of 2026-12-07](docs/context/architect-direction-2026-12-07-navigation.md)
until the toolkit can group pages independently of folders.

- **A new page** gets one line in that module, in the group it belongs to,
  with a short label. The label is presentation only; the page keeps its
  title. A page in a folder that the module generates a group from needs
  no line; no group is generated today.
- **A group's overview page** is the first item of its group, written with
  `overview(...)`. Selecting the group opens it, and it is not listed again
  as a child
  ([repository governance](docs/operations/repository-governance.md#publication)).
- **Its hub** (the `README.md` of its section) lists it under the same
  heading and in the same place, so that a reader on GitHub sees the same map.
- **A new source record** is therefore entered in three places: the
  [Context hub](docs/context/README.md),
  [source records](docs/context/founding-sources.md) and the module. Dated
  direction records and changelog entries go in newest first.
- **A page left out on purpose**, such as a template, goes in the module's
  `excludedFromNavigation` list with the reason, and is linked from a hub.
- **A new section** is added to `docs/_meta/sections.yaml` and to the module,
  with the same label and in the same order.

The `docs-build` job checks this after the build. `pnpm run check:navigation`
reads the sidebar from the built pages and fails when a published page is
missing from it, is listed twice, or is listed but does not exist. To run it
locally, from `site/`:

```sh
pnpm run build
pnpm run check:navigation
```

### Validation

The `docs-validate` workflow checks every pull request with Doc Kitty's toolkit,
`@open-kitty/doc-toolkit`: frontmatter, internal links and the ADR index
([repository governance](docs/operations/repository-governance.md#continuous-validation)).
To run the same four checks locally, install the toolkit through the `site/`
project (it is published to GitHub Packages; reading it needs a GitHub token in
`~/.npmrc`) and run them from `site/`. The site installs with
[pnpm](https://pnpm.io/installation); its version is the `packageManager`
field of `site/package.json`:

```sh
cd site
pnpm install --frozen-lockfile
pnpm run validate
pnpm exec dockitty-adr-index --dir ../docs/adr --readme ../docs/adr/README.md --root .. --check
pnpm exec dockitty-adr-index --dir ../docs/adr --readme ../docs/adr/README.md --root .. --check-ids
```

The knowledge base carries no build or package dependency: `docs/` is plain
Markdown. The `site/` project only renders it for GitHub Pages
([publication](docs/operations/repository-governance.md#publication)); to preview
locally, run `pnpm run build` in `site/` after the install above.

### Diagrams

Mermaid and PlantUML diagrams are drawn at build time, as inline SVG
(Doc Kitty's build mode). PlantUML goes to a self-hosted PlantUML server, never
to `plantuml.com`, which the toolkit refuses. The `docs-build` job runs the server
as a service container pinned by digest. To build locally, start the same image
and install Playwright's Chromium, from `site/`:

```sh
docker run -d --name plantuml -p 127.0.0.1:8091:8080 \
  -e PLANTUML_SECURITY_PROFILE=SANDBOX \
  plantuml/plantuml-server:jetty-v1.2026.9@sha256:065c66adc6728ba6dd353a29d4ada73f8358b68549a0f710c4bf46b43c103618
pnpm exec playwright install --with-deps chromium
DK_DIAGRAM_BUILD_RENDER=build DK_PLANTUML_SERVER_URL=http://localhost:8091/svg/ pnpm run build
```

Without Chromium or the server, set `DK_DIAGRAM_BUILD_RENDER=client` instead.
Mermaid then renders in the browser, and a PlantUML block shows as code.

There are two routes for a PlantUML diagram. A ```` ```plantuml ```` block in a
page is drawn at build, and GitHub shows it as code. A diagram that should also
display on GitHub is kept as a file: a `.puml` source with its generated `.svg`
beside it, under the page's `assets/` folder. The page embeds the SVG and links
the source on GitHub. The site does not publish the `.puml` file. The `.puml` is
the authoritative source. To regenerate its SVG with the server above:

```sh
curl -sf --data-binary @diagram.puml http://localhost:8091/svg -o diagram.svg
```

Mermaid has no such pair: its blocks stay in the page. `docs-build` renders every `.puml` with the pinned server and
fails when the committed `.svg` differs, or when a generated `.svg` has no
source. The fresh renders are uploaded as the
`rendered-diagrams` artifact, so a changed source can be re-rendered without a
local server.

### Reading the knowledge base from an assistant

An assistant working in another repository can read the published site
through Doc Kitty's generic MCP server, `@open-kitty/doc-kitty-mcp` on GitHub
Packages. It needs the same `read:packages` token as the toolkit. Point the MCP
client at `doc-kitty-mcp --site https://open-kitty.github.io/wayfinder`, or at a
local build with `doc-kitty-mcp --dir site/dist`; the
[MCP server quickstart](https://github.com/open-kitty/doc-kitty/blob/349610bd6e1da1c7b13dde281c1c0b6f3bd7d01a/docs/guides/mcp-server-quickstart.md)
has the client configuration. The server is not a dependency of this
repository, and a page read through it is no more approved than its
`doc_status` says. In a checkout, the Markdown under `docs/` is the same
content.

### Working with Spec Kitty

The repository is initialised for Spec Kitty (`.kittify/`), so a contributor
who uses it can open governed Ops and Missions here. It is optional: nothing
in `docs/` depends on it, and the checks above do not use it
([ways of working](docs/operations/ways-of-working.md#tools-coordination-and-traceability)).

- Open an Op on a topic branch (`spec-kitty dispatch "<request>"`), commit
  its record `kitty-ops/<id>.jsonl` with the work, and close it with the
  real outcome.
- The Spec Kitty files that are committed are the project configuration in
  `.kittify/`, `.claude/CLAUDE.md` and `.gitattributes`. `.claude/CLAUDE.md`
  starts with an import of `AGENTS.md`: Claude Code reads `AGENTS.md` only
  when no `CLAUDE.md` exists, so without the import the repository's own
  agent guidance would stop reaching it. Keep the import above Spec Kitty's
  marked block, which `init` rewrites. Generated agent
  surfaces and runtime state are ignored (`.gitignore`). The session hooks
  are not set at project level; install them in your own environment if you
  want them, so that contributors without Spec Kitty get no failing hook.
- If you use Claude Code without Spec Kitty, the orientation in
  `.claude/CLAUDE.md`'s Spec Kitty block ("run `spec-kitty dispatch`")
  does not apply to you; `AGENTS.md`, which it imports, does.

## Who approves

Approval belongs to the **Architect** role; the holder is listed in
[.github/CODEOWNERS](.github/CODEOWNERS). The rules are in
[ADR-0001](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md). A
review or merge by the Architect is not approval by itself; the approval marker
in the page or ADR is.

## Labels

Wayfinder follows the label taxonomy the ecosystem's repositories share. It is
defined in Core's
[tracker guide](https://github.com/open-kitty/spec-kitty/blob/f05fa296/docs/development/how-to/manage-issue-tracker.md#label-taxonomy);
[repository governance](docs/operations/repository-governance.md#labels) says
what Wayfinder takes from it and what is Wayfinder's own. The manifest,
[.github/labels.yml](.github/labels.yml), is authoritative for names, colours
and descriptions.

| | Values |
|---|---|
| Kind | The native issue type, set by the issue form: Feature or Task. The form's title prefix (`[Proposal]`, `[Decision]`, `[Guarantee]`, `[Deviation]`, `[Question]`, `[Maintenance]`) keeps the kind. No label carries it |
| Shared families | `status:` (triage, ready, blocked, deferred), `priority:` (P0 to P3), `triage:` (needs-decision, maybe-duplicate, needs-revision, stale; one at a time), `home:` (a pending move), and `follow-up` |
| `area:` (Wayfinder's own) | mission-engine, charter, events, workspace, harness, execution, presentation, ecosystem, wayfinder |
| `needs:` (Wayfinder's own) | clarification, evidence, dialectic, reconciliation. A pending decision is `triage:needs-decision` |
| `impact:` (Wayfinder's own) | local, cross-boundary, systemic |

To defer an issue, add `status:deferred` and put a `**Reopen when:**` line at
the top of its body.

Labels help find and sort conversations. They are not a workflow and they
approve nothing. A maintainer applies the manifest with [scripts/apply-labels.sh](scripts/apply-labels.sh)
(dry run by default; `--apply`, and `--prune` to delete retired labels that
nothing carries).

## Licence

Contributions are made under the repository's [MIT licence](LICENSE).
