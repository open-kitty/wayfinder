---
title: The docs site installs with pnpm
description: The site project moves from npm to pnpm 11.22.0, so that a second checkout links its libraries from one store instead of copying them.
doc_status: draft
updated: 2027-01-01T00:00:00Z
type: Changelog
kind: Changelog
tags: [site, ci, tooling]
related:
  - operations/repository-governance
---

# 2027-01-01 — The docs site installs with pnpm

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

On the Operator's request, as relayed on 1 January 2027, that every Open Kitty
docs site install with pnpm. npm copied about 730 MB of libraries into every
checkout that built the site; pnpm links them from one store on the machine.

## Changed

- **Package manager.** `site/package.json` names `pnpm@11.22.0` in its
  `packageManager` field, the version Doc Kitty and Open Kitty Design use.
- **Lockfile.** `site/pnpm-lock.yaml` replaces `site/package-lock.json`. It
  was converted with `pnpm import`, so the resolved versions are the same.
- **Install scripts.** `site/pnpm-workspace.yaml` allows no dependency to run
  an install script, and the `docs-build` job still installs with
  `--ignore-scripts`.
- **Workflow.** The `docs-build` job sets up pnpm and runs the same steps with
  `pnpm install --frozen-lockfile`, `pnpm run` and `pnpm exec`.
- **Instructions.** `CONTRIBUTING.md`,
  [repository governance](../operations/repository-governance.md#publication)
  and the messages of the navigation check name the pnpm commands.
- **A command that failed.** The documented `dockitty-adr-index` commands now
  pass `--root ..`. Run from `site/` without it, the toolkit refuses `../docs/adr`
  as outside the project, under npm as under pnpm.

## Not changed

- `docs/` and the published pages. The toolkit and every other dependency
  keep their versions.
- The `docs-validate` job. It installs the toolkit alone with npm, into a
  temporary directory, as before.

## What to do

To build the site in an existing checkout: delete `site/node_modules`, then
run `pnpm install --frozen-lockfile` in `site/`.

## Awaiting the Architect

Two approved pages were edited and their approval stamps were not renewed:
[repository governance](../operations/repository-governance.md), for the
commands and the lockfile's name, and the Changelog hub, for one row.
