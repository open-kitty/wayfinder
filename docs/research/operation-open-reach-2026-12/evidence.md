---
okf_version: "0.2"
title: "Operation Open Reach: evidence register and squad ledger"
description: "What Operation Open Reach ran and read: the Doc Kitty MCP demonstration against the live sites, existing assets at pinned revisions, and the squad's verified findings."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, open-reach, mcp, distribution, doc-kitty, charter]
related:
  - research/operation-open-reach-2026-12
  - research/operation-open-reach-2026-12/commission
---

# Operation Open Reach: evidence register and squad ledger

*Research evidence, 19 December 2026. Everything here is evidence about
existing implementations and published sites. None of it is intended
architecture
([ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md)).*

Labels: **Run** means the research session ran it and saw the result.
**Read** means it read the source at the pinned revision. **Relayed** means
a squad delegate reported it and the session did not re-check it.
**Hypothesis** means nobody checked it.

## Revisions read

| Repository | Revision |
|---|---|
| `open-kitty/wayfinder` | `de00e2f` (main, 19 December 2026) |
| `open-kitty/doc-kitty` | [`ff28f40`](https://github.com/open-kitty/doc-kitty/tree/ff28f408e67bc7af323e5ccd0195de415680f757) |
| `open-kitty/spec-kitty-charter` | [`956ec71`](https://github.com/open-kitty/spec-kitty-charter/tree/956ec7184b01d8a7f8870b68bd0c58df82a4d906) |
| `open-kitty/open-packs` | [`89c5503`](https://github.com/open-kitty/open-packs/tree/89c55035a2fc82d2b3e41edd9dda04d70259c5c8) |
| `open-kitty/spec-kitty` | [`75752b6`](https://github.com/open-kitty/spec-kitty/tree/75752b60d233d7e14ef4e8f5f1f97b05c974bd49) |
| `open-kitty/spec-kitty-events` | [`bacc8df`](https://github.com/open-kitty/spec-kitty-events/tree/bacc8dfa45dd33e279d67b92fddff53f02718442) |
| `open-kitty/.github` | [`a2ba79b`](https://github.com/open-kitty/.github/tree/a2ba79b33611c173e028158a5c1cd500f99004dc) |
| `open-kitty/open-kitty.github.io` | [`c79ee7b`](https://github.com/open-kitty/open-kitty.github.io/tree/c79ee7bc77f976b7ff946a49ceed4cd8ce041e4d) |
| Live sites under `https://open-kitty.github.io/` | Fetched 19 December 2026, about 19:50 to 20:10 UTC |

## E-1 The Doc Kitty MCP server, run against the live sites

**Run.** The session copied doc-kitty at `ff28f40` into a scratch
directory, installed only the MCP package's dependencies with install
scripts disabled, and built it with `tsc`. A 40-line client spoke MCP over
stdio to the built server (`doc-kitty-mcp --site <url>`): `initialize`,
`tools/list`, each tool, and `resources/list`. Nothing was published, and
no repository was changed.

| Site | Start | Pages loaded | Page retrieval | Search |
|---|---|---|---|---|
| `/wayfinder/` | Degraded: `PAGES_LINKS_GATED`, "13 of 13 records carry no `_links.self`" | `pageCount: 0` | Refused: `get_page` returns the `PAGES_LINKS_GATED` error | "harness adaptation", "MCP" and "Agentic Reasoning Scaffold" (the glossary's name for the pattern the commission calls the Agentic Learning Scaffold) return nothing |
| `/open-packs/` | Clean, about 0.5 s | 59 | Works: `guides/contribute-a-pack`, 7,523 characters with its Markdown | "review": one hit |
| `/spec-kitty-charter/` | Clean, about 3.4 s | 357 | Works | "resolution": two hits, one of them ADR-0088 |

**What the server is** (**Read**, `mcp/README.md`, `mcp/src/cli.ts`,
`mcp/src/surface/tools.ts` at `ff28f40`):

- generic: one server for any published Doc Kitty corpus;
- one site per process, chosen at launch by `--site <url>` or `--dir <path>`;
- read-only, a pass-through projection of the site's published artefacts;
- stdio only, with no HTTP listener "by design";
- a snapshot at start, refused when the corpus is torn across two builds;
- seven named errors, among them an unknown contract major;
- one exact-pinned runtime dependency and no install scripts;
- `"private": true`, version `0.0.0`, published to no registry (Doc Kitty
  #408).

**What the server drops** (**Run** and **Read**). The published page
record for Open Packs' `guides/contribute-a-pack` carries `doc_status:
wip`, `kind: How-To` and `updated`. The server's `list_pages` returns
`{id, section, title, description, keywords, uri}` and its `get_page`
returns `{id, title, description, links, uri, markdown}`. The page's
standing reaches the agent nowhere. The snapshot loads `docStatus`, and
no tool returns it (architecture delegate, confirmed by the session in
`tools.ts`).

**Search** matches titles, descriptions and keywords, never the page body
(**Read**, the tool's own description).

## E-2 What Wayfinder publishes for machines

**Run and Read.**

- `https://open-kitty.github.io/wayfinder/api/index.json`, `llms.txt` and
  the sitemap list **13 pages**. They are exactly the 13 pages with
  `doc_status: active` in `docs/`. Outside `docs/research/`, the
  repository holds **226 drafts**, among them the logical architecture,
  every domain page, the candidate realisations, the roadmap, the open
  decisions and the Architect's source records. Counting `docs/research/` as well, there
  are 425 drafts at `de00e2f`.
- The HTML site publishes the drafts. Wayfinder's site workflow sets
  `DK_PUBLISH_DRAFTS: 'on'` (`.github/workflows/docs-site.yml`). The
  machine surfaces leave them out by Doc Kitty's rule: a page is
  agent-discoverable only if it is published, and a draft is not
  (doc-kitty `src/lib/metadata.ts` and `CHANGELOG.md`, at `ff28f40`).
- No record in Wayfinder's index has a `_links.self`, and the per-page JSON
  it names returns 404. The other three sites carry one on every record.
  The cause is in Wayfinder's own site: `site/src/pages/api/` holds only
  `index.json.ts`, whereas Open Packs' site also mounts
  `api/pages/[...slug].json.ts` (open-packs `site/src/pages/api/pages/` at
  `89c5503`). The index still names each page's `source`, which is why the
  links point at pages that are not there.
- `docs/research/` is not built into the site, by the Architect's decision
  of 1 December 2026 (`site/astro.config.mjs`). Research is reached on
  GitHub.

## E-3 Existing assets that bear on access

| Asset | Where | What it is | Label |
|---|---|---|---|
| Generic Doc Kitty MCP server | doc-kitty `mcp/` | See E-1 | Run |
| `links.mcp` pointer | doc-kitty `src/lib/routes/agent-index.ts` | A site may advertise the MCP launch line in `_links.mcp` and `llms.txt`. Only Charter's site does. Its link names the former owner, `github.com/spec-kitty/doc-kitty` | Read; live |
| `doc-kitty-find` native skill | doc-kitty `src/skills/doc-kitty-find/SKILL.md` | A skill that reads the agent API directly and treats the MCP server as optional. Doc Kitty's own assessment of 19 December finds its skills do not reach consumers in usable form (`kitty-specs/native-skills-delivery-01MA6E1P/research/assessment-2026-12-19.md`, F3) | Relayed |
| Agent indexes and `llms.txt` | Every Doc Kitty site, and the org site | Public, static, unauthenticated. The org site's `llms.txt` does not link to the component sites | Run |
| Charter REST contract | spec-kitty-charter `contracts/charter/openapi.yaml`, 0.2.0-rc.6 | About 80 operations. Reads are scoped by token. `GET /activations/{id}/context` consults without a Mission (ADR-0088). Answers carry a standing: `applicable`, `in_force`, `in_force_elsewhere`, `available` and others (`schemas/ArtifactStanding.yaml`) | Read |
| Charter's planned MCP transport | spec-kitty-charter `docs/api/service-contract.md`, "Transports"; `docs/adr/0007-rest-hateoas-contract-of-record.md` | "MCP, for agent harnesses, after its authorization decision… Both call the same read application. Neither implements resolution on its own." ADR-0007 defers MCP | Read |
| The Operator's R4 for Charter | spec-kitty-charter `docs/plans/open-questions.md`, question 7 | "a minimal read-only agent script and real usage come before an MCP adapter, which is decided after use". The script (`scripts/first-light/`) does not exist at `956ec71` | Read |
| Core's harness adaptation | spec-kitty `src/specify_cli/core/config.py`; `src/specify_cli/tool_surface/` | 17 harnesses. Plugin bundles for Claude Code, Codex, Copilot CLI and VS Code, each with a slot for MCP configuration; Core generates no MCP configuration into it | Read; relayed counts |
| Core's Claude Code marketplace | spec-kitty `src/specify_cli/tool_surface/bundles/claude.py` | The generated `marketplace.json` names a `git-subdir` source at `dist/spec-kitty-plugins/claude-code`. `dist/` is ignored by git, and no workflow commits or publishes the bundle. An install from it would fail (**hypothesis**: not run) | Read |
| Core's plugin wrapper | spec-kitty `src/specify_cli/tool_surface/bundles/claude_wrapper.py` | Falls back to `uvx --from "spec-kitty-cli==<version>"` with no `--index`, so it resolves from PyPI. Core's README: "versions after 4.0.0rc8 are not published to PyPI" | Read |
| Core's install guide for the plugin | spec-kitty `docs/guides/how-to/installation/install-claude-code-plugin.md` | `claude plugin marketplace add https://github.com/spec-kitty/spec-kitty`, the former owner | Read |
| Core's one-line install | spec-kitty `README.md` | `uv tool install --prerelease=allow --index https://open-kitty.github.io/spec-kitty/simple/ spec-kitty-cli`. RC9 takes two dependencies from PyPI as an accepted interim exception | Read |
| Events read service | spec-kitty-events `service/README.md` | `mission-status-api`: read-only HTTP, loopback only, with a Host and Origin guard and redaction | Relayed; README read |
| Charter's deployment | spec-kitty-charter ADR-0034, 0061, 0086, 0087, 0090; `docs/guides/run-the-service.md`; `run-in-a-container.md` | Local or self-hosted. One replica. Static bearer tokens. A token reads every activation the service holds. Java 25, no bundled runtime. "No container image is published yet" (Charter #234) | Read in part; the rest relayed |

## E-4 The hosting environment

**Run.** The only hosted environment visible from this session is GitHub
Pages under `open-kitty.github.io`. It serves the org site, the component
sites, their agent indexes, and Core's package index at
`/spec-kitty/simple/`. Neither the org site's source nor Core's site
declares a custom domain.

**Relayed, from repository text.** Older domains appear in the
repositories: `docs.spec-kitty.ai`, and the former SaaS surfaces
`team.spec-kitty.ai`, `app.spec-kitty.ai` and `api.spec-kitty.com`, which
Core removed. No infrastructure-as-code was found, apart from Charter's
example compose file and an Events build file.

**Missing:**

- which DNS name the Operator means;
- who runs the hosted environment, and on what: static hosting or
  containers;
- TLS, any identity provider, budget, on-call and data residency;
- whether it is the former `spec-kitty.ai` estate.

The session did not probe beyond public pages.

## E-5 The squad

Five delegates, cast by the procedure `adversarial-squad-deployment`.
Each loaded its profile with `spec-kitty agent profile show` and
`spec-kitty charter context`, and worked read-only. They were started by
this session and given one shared brief, so they are **not independent
corroboration**. They are five lenses over the same material.

| Lens | Profile | Verdict in one line |
|---|---|---|
| Agent and human consumer experience | `analyst-annie` | The problem is "reach and correctness of the surfaces it already has, not missing interfaces"; journeys in the [README](./README.md#1-consumer-journeys-and-demonstrated-needs) |
| Responsibility and capability allocation | `architect-alphonso` | "An MCP interface" is three things. The justified surface is the existing Doc Kitty server, once it carries standing, and Charter's planned transport, gated |
| MCP and native integration | `researcher-robbie` | "What is missing is distribution, not interfaces" |
| Deployment, distribution, security | `reviewer-renata` | Keep public material on what already runs; any MCP is optional and local; "fix the channels before adding surfaces" |
| Opposed: the necessity of new interfaces | `randy-reducer` | Every recorded failure of access comes from resolution, CLI-bound material or acquisition defects, none from a missing protocol |

`charter context` gave two delegates the generic software-development set
rather than one fitted to their profile. Front Door's catfooding page
reports the same behaviour.

The opposed delegate's profile prefers removal. Its verdict was weighed
against that bias. Where it says "not justified", the session kept the
claim only if another lens or the source agreed. It conceded the generic
Doc Kitty server and the publication of Core's bundle, and the session
kept those concessions.

## E-6 Findings, their verification and disposition

**Verified** means the session re-read or re-ran the source.

| # | Finding | Lens | Verified | Disposition |
|---|---|---|---|---|
| F-1 | The Doc Kitty MCP server cannot serve Wayfinder: 13 records, no per-page JSON, because Wayfinder's site does not mount the per-page route | Allocation; consumer; opposed; the session | Run (E-1) and read (`site/src/pages/api/`). The consumer delegate inferred a refusal at load; the run shows a degraded start instead | Accepted. README section 7, step 0: a Wayfinder-owned fix |
| F-2 | The server drops `doc_status` and `kind` | Allocation | Run and read | Accepted. Step 0: a Doc Kitty referral |
| F-3 | Drafts are absent from every machine surface, silently: `llms.txt` does not say anything is left out. 226 of the 239 pages outside research are drafts | Allocation; consumer; opposed | Run (live) and counted (`docs/`, excluding research) | Accepted. Question Q-1 |
| F-4 | The server is one site per process and has no remote transport | Integration | Read | Accepted. It is configured once per site; no multi-site server |
| F-5 | doc-kitty-mcp is unpublished. The channel ruled for it, GitHub Packages, needs a token even for public installs. The package scope is `@spec-kitty`; Doc Kitty's quickstart names `npx -y @spec-kitty/…` as its future form, while its README and ADR-0073 say that form is never advertised | Integration; deployment; corrected by the adversarial review | Read. Scope ownership on any registry is a **hypothesis** | Accepted, as corrected. Raised for the Operator and Doc Kitty |
| F-6 | Charter's MCP is planned in its own contract, deferred by its ADR-0007, and held by the Operator's R4 until a read-only script and real usage exist; the script does not exist | Integration; allocation | Read | Accepted. It decides the Charter row |
| F-7 | Charter's site advertises the MCP under the former owner | Integration | Run (live index) | Accepted. A Charter referral |
| F-8 | Core's marketplace points at a path git ignores | Integration | Read; the install failure is a **hypothesis** | Accepted. A Core referral |
| F-9 | Core's plugin wrapper resolves from PyPI, against the documented channel | Deployment | Read | Accepted. A Core referral, security-relevant |
| F-10 | Install pointers name the former `spec-kitty` owner | Deployment | Read | Accepted. A Core and Doc Kitty referral; the repojacking risk is a **hypothesis** |
| F-11 | The org `llms.txt` does not link the component sites | Integration | Run: no match | Accepted. README section 7, step 1 |
| F-12 | A hosted, shared Charter is not ready to operate: one replica, static tokens, no tenancy, no image, contract before 1.0, and off the roadmap | Deployment | Read in part (roadmap, #234, ADR-0007); the rest relayed | Accepted |
| F-13 | Events exposure beyond loopback waits on disclosure authority, which Open Channel left open | Allocation; deployment | Read (Open Channel findings) | Accepted. Linked, not re-opened |
| F-14 | In the records read (Front Door, Bike Shed, Native Kitty, Open Channel), the failures of access are failures of reach, resolution and acquisition, not of protocol | Opposed; narrowed by the adversarial review | Read (Front Door README: "What fails is **reach**"; Bike Shed) | Accepted, narrowed to the records read. Wayfinder holds more research than was read |
| F-15 | Core's release index cannot satisfy an index-only install of RC9 | Opposed | Read (Front Door README, relayed there) | Accepted as already referred by Front Door |
| F-16 | A Core MCP would duplicate the CLI for consequential acts | Allocation; integration; opposed | Reasoned from Event Horizon and ADR-0007 | Accepted |
| F-17 | No Open Kitty `curl \| sh` installer exists; its own artefacts ship checksums and attestations | Deployment | Relayed | Accepted. Recommendation against such an installer |
| F-18 | Prompt injection travels with the corpus, not the transport; untrusted reads should not share a session with write scopes | Deployment | Reasoned | Accepted as a trust boundary |
| F-19 | The squad brief called ADR-0010 proposed; it is accepted | Allocation | Read | Corrected. The brief was the session's error |
| F-20 | Claims about Gemini CLI, Codex, Cursor, VS Code and the MCP registry could not be checked: their hosts are not reachable from this session | Integration | — | Recorded as unverified. Nothing here rests on them |
| F-21 | The org site offers no "start here" or "use one part" page for people, and no way in to the components for agents | Consumer | Run (org `llms.txt`); read (`src/navigation.mjs` at `c79ee7b`) | Accepted. README section 7, step 1 |
| F-22 | Outside Cloud Kitty, nothing tells an agent to consult Wayfinder. An MCP server is pulled, not pushed, so it does not change that | Consumer | Read (Front Door README, sections 2.2 and 2.3) | Accepted |
| F-23 | Reading all of Wayfinder without MCP works today through a clone or raw GitHub files; standing is visible only in frontmatter | Consumer | Relayed (HTTP 200 on raw files) | Accepted |
| F-24 | A consumer without a shell may be on record: the Architect's delegate, whose work reaches sessions as screenshots and pasted text | Adversarial review | Read (`docs/context/sense-making-meta-model.md`; `architect-direction-2026-12-05-charter-undertaking.md`). Whether it lacks a shell is not recorded | Accepted. Q-3 reframed as confirming the case |
| F-25 | Core's quick start does not install RC9: resolving against the release index fails, because RC9 needs `spec-kitty-events<12` and the index serves 12.0.0 | Adversarial review | Relayed: the reviewer ran `uv pip compile --index …/simple/`; this session did not repeat it | Accepted, labelled relayed |
| F-26 | The recommended single MCP server cannot reach Wayfinder's research, which is not built into the site | Adversarial review | Read (E-2) | Accepted. Stated in the short answer and in Q-1 |
| F-27 | Desktop chat applications may run a local stdio MCP server; only web and mobile chat need a remote one | Adversarial review | **Hypothesis** | Accepted as a hypothesis; Q-3 split accordingly |

## E-7 Review before presentation

Three reviewers, each loaded with a profile, reviewed the draft before
presentation. They were started by this session and read the same
material. Each asked for changes, and none found a blocker.

| Review | Profile | Main findings | Disposition |
|---|---|---|---|
| Architectural | `architect-alphonso` | (1) Q-3 called the commission and a roadmap omission "decided"; the roadmap says omission "decides nothing". (2) Q-2's reading was made to forbid more than Q6 and D3 do. (3) The "three things" table merged harness adaptation and environment provisioning, which D3 keeps distinct. (4) Core was made "the single place" for pointers to other components, against D2 and independent utility. (5) Q-6 put to the Architect a realisation Q6 delegates to engineering. Also: Q-5 and Q-4 were matters for the Operator; the diagram drew Core calling Charter, which Core does not do; step 4 prescribed internals; the path diagram chained independent steps | All accepted. Section 8 now separates decided, given and open. Q-2 rules out only a server that answers for or reinterprets the domains. The table has four rows. Core is one carrier, with component-owned plugins as peers. The entry-point question asks only whether it is a responsibility distinct from the aggregator. The Operator's matters moved to their own list. The diagram dots the intended Core-to-Charter path. Step 4 is stated as decided guarantees. The path diagram was redrawn |
| Adversarial | `reviewer-renata` | Re-checked 21 claims and found them right. (1) A consumer without a shell may be on record (F-24), and desktop and web chat differ (F-27). (2) Labels used were undeclared, and relayed claims were labelled demonstrated. (3) "No failure … in Wayfinder's research" was universal over unread pages. (4) The one server cannot serve research (F-26). (5) The `@spec-kitty` scope claim misread Doc Kitty's records (F-5). (6) The path had no measure of success. Premortem: the path delivers access, not prompting; referrals land in the RC crunch; search does not read page bodies; there is no baseline | All accepted. The label key was extended and lines relabelled. The claim was narrowed to the records read. Research added to Q-1. F-5 corrected. An observable added to each step, with a baseline to record first. Prompting stated as a separate matter in section 1. The hosting availability row reconciled with the candidate |
| Editorial | `curator-carla` | Checked every link, anchor and quotation. (1) The label legend did not match use. (2) "Decided" was given to the commission and to Doc Kitty's README. (3) The Front Door quotation had an editorial bracket. (4) A quotation was attributed to Native Kitty rather than the Architect's disposition. (5) D2 and D4 were paraphrased more strongly than their words. Also: absolute links between research pages, bare issue numbers, missing `audience`, undefined identifiers, row order, diagram legends and the changelog's heading | All accepted and applied |

`charter context` returned no Charter for two reviewers in this
repository, and the generic set for a third. The reviews applied their
profiles and Wayfinder's ways of working.

## E-8 Revision of 20 December 2026

**The shared record.** The Operator wrote in the Root Dispatcher's
session on 20 December 2026: "Use Wayfinder #97 as the shared Open Reach
record". The Dispatcher relayed it with the background that the
Architect's disposition of 19 December, section F, places Open Reach
under coordination across both environments. The Operator confirmed the
instruction as theirs in the session that prepared this record, on
20 December 2026, by answering a structured question. A note on the
README records it.

**Reconciled with Wayfinder pull request 95.** That pull request landed
on `main` at `01ab24c` after this research's first draft, which was based
on `de00e2f`. It records the Architect's disposition and answers of
19 December on provisioning and product composition, and proposes
ADR-0011. The revision:

- reads "an MCP interface" against the four logical responsibilities
  (product composition, provisioning, service operation, capability
  consumption), with Native Kitty's D3 refined;
- places Core's own plugin bundles in the spec-kitty repository's first
  role, and a catalogue of other components' plugins in its second;
- adds the composition manifest (C8) as a candidate;
- notes that Charter's standard installation journey should register the
  foundation pack (B5);
- states that Open Reach's subjects do not gate Core 4.0.0 (F);
- updates Q-2, Q-4 and Q-5 to what is now decided.

The findings and the evidence are unchanged. The revisions read for the
other repositories are those of 19 December, and were not re-read.

The revision was made in a second Op, `01MA953K8Y51WAT0BYKWFV7MHQ`, and
was not reviewed again by the squad or the reviewers.

## Limits

- **One session and five delegates it started.** Not independent
  corroboration.
- **Not run.** No plugin was installed. Neither the marketplace failure
  nor the npm scope was tested. No agent was timed or compared using MCP
  against plain web fetch.
- **The hosting environment** the Operator mentions was not visible.
- **Vendor harness mechanics.** Only Claude Code's documentation was read,
  by the integration delegate. Every other vendor claim is unverified.
- **Scratch work.** The demonstration's build and client stayed in the
  session's scratch directory and were not kept.
