---
title: "Operation Independent Lives: common brief for every researcher"
description: The common brief every researcher of Operation Independent Lives followed - sources, baselines, evidence labels, constraints and output format.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 20
  label: "Common brief for researchers"
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The brief the
> coordinating session gave to every researcher. Paths in it are those of the
> research machine. Kept as written.

The working branch named below, `research/independent-lives`, later became `cartography/domain-architecture`. Local paths are those of the research machine; the scratch directory is shortened to `<scratchpad>/`.

# Operation Independent Lives: common brief for every researcher

You are one researcher in a bounded, READ-ONLY investigation commissioned by the Architect of Spec Kitty. Your report is research evidence. It is not architecture, not a decision and not a remediation plan. An independent adversarial reviewer will check it against its sources.

## The commission

Read it first, in full: `<wayfinder checkout>/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md`, sections 3 to 9. Your individual assignment names your work package.

The hypothesis under test is an adviser's, and the commission says it "is supported by historical incidents but is not established as the universal cause of execution-layer defects". The Architect "expects that existing capabilities may align with the intended architecture more closely than initially apparent". Test both. Look as hard for counterevidence as for support.

## Sources (read-only; cite as repo@short-sha path:line)

Paths below are placeholders. The research sandbox used `/home/user/...` paths for these checkouts.

| Repository | Path | Baseline |
|---|---|---|
| open-kitty/spec-kitty (Core: the existing implementation) | `<spec-kitty checkout>/spec-kitty` | `831a3271` (origin/main, 2026-12-05), checked out detached. History is shallow (about 400 commits). |
| spec-kitty/spec-kitty-planning | `<spec-kitty-planning checkout>` | `2bd1229` (2026-12-01) |
| open-kitty/spec-kitty-events | `<spec-kitty checkout>/spec-kitty-events` | `14a1ec4` |
| open-kitty/spec-kitty-charter | `<spec-kitty checkout>/spec-kitty-charter` | `5999af1` |
| open-kitty/wayfinder (intended architecture; branch `research/independent-lives`, stacked on the Cartography draft) | `<wayfinder checkout>` | working tree |

Public issue and pull-request pages of `open-kitty/spec-kitty` can be read on the web at `https://github.com/open-kitty/spec-kitty/issues/<n>` if you have a web-fetch tool. The `gh` CLI has no access to that repository. If you cannot read an issue, say so; do not reconstruct it.

Records named "Operation Legacy", "L0–L2", "D1/D2" and "repair treadmill" were not found in these checkouts when the squad was briefed. If you find them, cite them. If you do not, say "not found in the sources available" and work from what is there. Never reconstruct a record from its name.

Useful starting points in Core (not exhaustive, verify each): `docs/reports/architecture-recovery-assessment/2026-11-28/`, `docs/plans/engineering-notes/2026-11-06-lane-worktree-friction-research.md`, `docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md`, `docs/guides/how-to/recovery/`, `docs/changelog/unreleased/`, `docs/reports/tracer-friction-recon/`, and `git log 538f41c..831a3271`.

## What the intended architecture already says

Wayfinder's candidate domain pages are in `<wayfinder checkout>/docs/architecture/domain/` (start with `README.md`; then `operational-coordination.md`, `collaborative-execution.md`, `work-context.md`, `operational-awareness.md`, `interaction-semantics.md`, `questions.md`). The glossary is `docs/context/glossary.md`. They are candidates. Do not treat them as established, and do not bend evidence to fit them. An existing implementation informs the design; it does not define it.

## Evidence discipline: label EVERY substantive statement with exactly one of

- **[OBSERVATION]** something you read or ran, with a precise reference. State the baseline it was observed at.
- **[INTERPRETATION]** what you conclude from observations. Say which.
- **[HYPOTHESIS]** a possible explanation not yet supported well enough to conclude.
- **[DECISION]** something an authority has already decided: an accepted ADR, or a direction of the Architect recorded in Wayfinder. Cite it and state its status.
- **[RECOMMENDATION]** what you suggest be looked at next. Never a design.

Rules:

- Extract facts before interpreting them. Keep what a source says apart from what you conclude.
- "Do not describe historical defects as current defects without verification." For every defect say: observed at which commit; whether the code at the baseline still behaves so; verified how (read, or ran what). If you did not verify, say "not verified at baseline".
- Quote sparingly and exactly. A quotation in quotation marks must be verbatim.
- No invented numbers. "Do not invent quantitative productivity or causal-strength measurements."
- "Do not generalise Git-specific guarantees into universal domain invariants."
- Conflicting sources are evidence. Report both.
- An honest "unresolved" or "not found" is a valid result.

## Constraints

- READ-ONLY on every repository except your one output file. Do not commit, push, open issues or pull requests, run destructive git commands, or change any checkout's branch. You may run read-only commands (`git log`, `git show`, `grep`) and, in a scratch directory of your own under `<scratchpad>/`, small read-only probes. Do not install or run Spec Kitty against a real project.
- Propose no replacement architecture, migration roadmap, implementation programme, service decomposition, lifecycle state, entity, schema or API.
- Do not name any AI system, model, or adviser designation. Refer to "an adviser's hypothesis" and "the commission".
- Do not include personal data, credentials or private material. The dossier is public.

## Output

Write exactly one Markdown file, at the path your assignment gives, under `<wayfinder checkout>/docs/research/independent-lives/`. Do not touch any other file.

Frontmatter (copy the shape exactly; `description` at most 180 characters, with no colon followed by a space inside it):

```yaml
---
title: "<work package id>: <short title>"
description: <one sentence>
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: <given in your assignment>
related:
  - research/independent-lives
---
```

Then this note, then your report:

```markdown
> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Report <id> of
> Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.
```

Report structure: a one-paragraph scope statement with baselines; **Findings** (numbered, each labelled); **Counterevidence and limits** (what would weaken your findings, what you could not verify); **Open questions**; **Sources read** (a table: source, revision, what it was read for).

Link to files in other repositories by full GitHub URL pinned to a commit (`https://github.com/open-kitty/spec-kitty/blob/<40-char-sha>/<path>#L<n>`; the Core baseline sha is `831a32710f591b9620091d799cbade1046bcab43`). Link to Wayfinder pages outside `docs/research/` by `https://github.com/open-kitty/wayfinder/blob/main/docs/...`, and to sibling research files relatively (`./file.md`). Mermaid diagrams are welcome where they help; caption each "Exploratory. Not a design."

Plain UK English, short sentences, written for a reader who was not there. Aim for 250 to 450 lines. Depth over breadth.

When done, reply to the coordinator with: the file path, the five most important findings in one line each, the strongest counterevidence you found, and anything you could not verify. Do not paste the report.
