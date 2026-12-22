[Added on publication] Paths under /tmp/claude-0/... and /home/user/... are the research session's
scratch space and read-only checkouts. They are not kept. Files this text names that are not beside
it (source worktrees, virtual environments, work directories, large raw outputs) were not kept
either. See the README.txt at the top of probes/.

# X-B phase 1 — a minimal non-preconfigured executor (spike)

Experiment code for Operation Crossroads. Not a proposal, not a product, not for
publication. The record of the spike is `RECORD.md`; read that first.

Python 3.11+ standard library only (run here on 3.13). Nothing is installed; nothing in
any Core checkout is imported or copied.

## Layout

| Path | What |
|---|---|
| `xb/executor.py` | The executor. Interprets one resolved definition document. Holds no state between calls |
| `xb/ledger.py` | Stand-in ledger: append-only JSON lines; integrity, idempotence, continuity over string states; no legality |
| `xb/capabilities.py` | The host's side: registry of performers, guard implementations, provisions, authorities; the pack-code runner, off unless granted |
| `scenarios/hosts.py` | The only file that knows the definitions' identifiers: scripted performers, the host's reading of the five `builtin:` guards, stub provisions |
| `scenarios/run.py` | The scenarios |
| `tests/test_boundary.py` | 39 tests at the executor's boundary and the ledger's (8 of them phase 1b) |
| `scenarios/own_copies.py`, `own-definitions/` | Phase 1b: this spike's own copies of the control, built in memory and written out with a `.CHANGES.txt` each. The supplied definitions are never edited |
| `tools/check_no_identifiers.py` | Fails if an identifier from any definition appears in the executor's source |
| `tools/events_bridge.py` | Optional probe of released `spec-kitty-events` 12.0.0 over this spike's records |
| `runs/` | Output of the last scenario run: per scenario `record.jsonl`, `transcript.txt`, `work/`; `ALL-TRANSCRIPTS.txt`; `EVENTS-BRIDGE.txt` |

Inputs (read, never edited): `../definitions/resolved/*.definition.json` and the guard
scripts under `../definitions/packs/crossroads-xdefs/assets/`.

## Run everything from a clean shell

```sh
cd /tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b

python3 tools/check_no_identifiers.py          # exit 0: executor, ledger, capabilities are clean
python3 -m unittest discover -s tests -v       # 39 tests, about 20 s
python3 -m scenarios.run list                  # the 31 scenario names
python3 -m scenarios.run all                   # every scenario; rewrites runs/
python3 -m scenarios.run a-straight            # a prefix runs every scenario that starts with it
python3 -m scenarios.run f-interrupt:retirement
```

Each scenario wipes and rewrites its own directory under `runs/`, so a run is repeatable.
Transcripts are identical between runs; records differ only in timestamps and therefore in
digests.

Optional, needs the X-C virtualenv (the spike itself does not):

```sh
../x-c/venv12/bin/python tools/events_bridge.py runs/b-loop__retirement/record.jsonl \
    runs/h-record-breaks__competing-writes-raced/record.jsonl
```

## Scenarios

| Letter in the brief | Scenario name | Definitions |
|---|---|---|
| (a) straight run to the definition's own outcome | `a-straight:<id>` | all three |
| (b) loop / back-edge | `b-loop:<id>`; `b2-residue-adds-a-unit:retirement` (stuck as written, then an amended copy) | research, retirement |
| (c) a guard refuses, then passes | `c-guard:<id>` | all three |
| (c) pack-supplied guard code, not granted then granted | `c2-pack-code-not-granted:<id>` | research, retirement (the control has no asset guard) |
| (d) illegal moves refused | `d-illegal:<id>` | all three |
| (e) authorised override; closing by decision | `e-override:<id>`; `e2-close-by-decision:architectural-research` | all three; research |
| (f) process killed mid-step, resumed from the record alone | `f-interrupt:<id>` | all three |
| (g) definition file changed after establishment | `g-definition-continuity:<id>` | all three |
| (h) missing predecessor, torn tail, competing writes (sequential and raced), duplicate | `h-record-breaks` | research record; the ledger is definition-blind |
| (i) dependency between work units | `i-dependencies:software-delivery` (stuck under one host reading, runs under another) | the control: the only definition that mentions dependencies |
| extra: rework in the control | `j-rework:software-delivery` (stuck as written) | control |
| extra: a declared capability the host lacks | `k-capability-missing:retirement` | retirement |
| phase 1b: rework over a declared back-edge | `l-rework-v2a:software-delivery` | own copy of the control |
| phase 1b: declared dependencies (two readings, with rework, a cycle) | `m-declared-dependencies:software-delivery` | own copies |
| phase 1b: a per-unit position | `n-per-unit-position-v2b:software-delivery` | own copy |

## What the executor's boundary is

`Executor.establish(document, ledger=, host=, actor=, undertaking_id=, accept_uninterpreted=)`,
`Executor.resume(ledger=, host=, current_document=)`, then `status()`, `available_moves(unit)`,
`move(unit, to, actor=)`, `override(unit, to, actor=, authority=, reason=)`,
`advance(actor=)`, `run_step()`, `run(max_ticks=)`, `judge(actor=)`,
`close(outcome, actor=, authority=, reason=)`. Every call folds the record; there is no
second store.

## Phase 2 (reuse probes against Core B1)

`phase2/`: `adapters/` (six adapters, 332 lines), `probes/` (closure, why-import, race, and the
per-capability runs), `site/sitecustomize.py` (installs the adapter named in `XB_ADAPTER`),
`consumer/` (a byte-identical copy of `xb/`, `scenarios/`, `tests/`, `tools/` so that phase-2
runs do not overwrite `runs/`), `venv/` (B1 `e7ad884e` installed from a wheel built in
`phase2/src/`), `out/` (outputs). The record is the "Phase 2" section of `RECORD.md`.

```sh
cd /tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/consumer
XB_ADAPTER=locked_ledger PYTHONPATH=../site:..:. ../venv/bin/python -m unittest discover -s tests
XB_ADAPTER=workspace     PYTHONPATH=../site:..:. ../venv/bin/python -m scenarios.run a-straight:retirement
../venv/bin/python -I ../probes/closure.py specify_cli.status.store
../probes/run_tests_all.sh        # the 39 tests once per adapter (about 8 minutes)
```

Adapters: `locked_ledger`, `status_store`, `definition_freeze` (needs `XB_MISSION_TYPES`, a copy
of the pack's `missions/` directory), `dependency_graph`, `workspace`, `builtin_guards`.
