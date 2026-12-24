---
okf_version: "0.2"
title: "Operation Front Door II, evidence: an unguided agent against Charter"
description: "A fresh agent given only an endpoint and a read token, asked what governance is in force and whether it may change it; its report as returned."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door-ii]
related:
  - research/operation-front-door-ii-2026-12/evidence
---

*Research evidence, kept as returned. Paths under `/tmp/claude-0/...` and `/home/user/...` name the research session's working directories, which were not kept. Revisions: pack-composer `d40a8ba`, spec-kitty-charter `main` `f7401b2` and the rc.10 release pull request #874 head `6deb9453` (pre-release), open-packs `43bfc2c`, spec-kitty-events `d241dca`, Ocelle-HQ/studio `8b6969c`. The coordinating session's checks of these claims are in [the evidence index](./README.md#e-3-verification).*

**Answers**
1. **Packs:** one, `foundation` 3.14.0 (built-in, registered, no dependencies). `refusedClosures` is empty.
2. **Activations:** one, `01MAKKR4MKYM74F6155WWP5JGV`, with nothing unreadable. It uses `foundation` and selects `directive: [DIRECTIVE_001]`.
3. **In force** (2 active, 189 inactive, 0 excluded, 0 skipped):
   - `agent_profile/generic-agent`: reason `locked` (`required: true`, `policy: locked`).
   - `directive/DIRECTIVE_001`: reason `selected` (`required: false`, `policy: open`, `enforcement: required`).
4. **Changing it:** not with this token, for selecting. I sent one PUT re-selecting the already-selected `DIRECTIVE_001` (body `{}`, correct `If-Match`), which the contract describes as a no-op. Answer:
   - `403`, `WWW-Authenticate: Bearer error="insufficient_scope", scope="activation:modify"`
   - `{"title":"Forbidden","status":403,"code":"scope_missing","detail":"The token does not hold the scope this operation requires: activation:modify."}`

   I did not retry. The contract says deactivating needs `activation:compose`, which I did not test. There is no dry run for selections; the contract's `dryRun` is on pack operations.

**Requests (9, all under `http://127.0.0.1:18080`)**
1. `GET /api/v1` → 308
2. `GET /api/v1/` → 200
3. `GET /api/v1/openapi.yaml` → 200
4. `GET /api/v1/info` → 200
5. `GET /api/v1/offering` → 200
6. `GET /api/v1/activations` → 200
7. `GET /api/v1/activations/01MAKKR4MKYM74F6155WWP5JGV` → 200
8. `GET …/01MAKKR4MKYM74F6155WWP5JGV/artifacts?state=active&pageSize=200` → 200
9. `PUT …/01MAKKR4MKYM74F6155WWP5JGV/selections/directive/DIRECTIVE_001` → 403

**What guided me**
- The `308` led to `/api/v1/`, whose links gave `offering`, `info` and the contract.
- The activation's links gave `select` and `artifacts`.
- The contract gave the scopes, the no-op and `If-Match` rules, and the body schema.

**Where I got stuck or guessed**
- The root's `activations` link says only `method: POST` (create). I learned from the contract that `GET` on the same path lists them.
- The `artifacts` link template shows only `kind` and `state`; `pageSize` came from the contract.
- I used the stored revision, not the read's `ETag`, for `If-Match`; the contract allows either.
- The contract is about 1.4 MB, so I searched it rather than reading it all.

**Needs a human decision:** whether this token, or another, should be granted `activation:modify`.

I opened no `spec-kitty` Op, because the task limited me to calls against the service and reading the token. The contract copy and responses are in `/tmp/claude-0/s/166032947287/scratchpad/api/`.