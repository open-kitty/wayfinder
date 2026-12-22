#!/usr/bin/env python3
"""Census of hard-coded lane names, step ids and Mission Type ids in a Core source tree.

Usage:  python3 -I name_census.py <tree-root-containing-src/> [--json OUT.json] [--label LABEL]

Reads every ``src/**/*.py`` with ``ast`` (never imports or runs the code) and counts

* string constants exactly equal to a lane name, a step id or a Mission Type id;
* ``Lane.<MEMBER>`` attribute uses;
* references to upper-case names containing ``LANES`` (derived lane sets) and to
  Mission-Type constants (``MISSION_TYPE_*``, ``DEFAULT_MISSION_KEY``, ``_DEFAULT_MISSION_TYPE``).

Each occurrence is classified by its syntactic context:

  deciding  : compare   - operand of an ast.Compare (==, !=, in, not in, is), also through a
                          tuple/list/set literal that is itself the operand
              match     - a ``case`` pattern value
              dict_key  - key of a dict literal (dispatch / lookup tables)
              set_member- element of a set literal or of frozenset(...)/set(...) literal argument
  vocabulary: seq_member- element of a tuple/list literal that is not a compare operand
              literal_type - inside typing.Literal[...]
  other     : default_arg, call_kwarg, call_arg, assign, return, subscript, dict_value, other

Limits (state them when citing the numbers):
  * exact-string match: common English words that are also step ids or lane names
    (``plan``, ``review``, ``done``, ``blocked``, ``approved``, ``output``, ``design``, ``tasks``,
    ``accept``, ``charter``, ``research``, ``validate``, ``generate``, ``audit``, ``publish``) are
    counted even when the string is a JSON key, a command name, a verdict or a decision kind.
    ``research`` and ``plan`` are both step ids and Mission Type ids and are reported as their own
    family ``type_or_step``.  Tokens are reported individually so a reader can discount them.
  * context is syntactic and local: a name bound to a constant and compared later
    (``X = "implement"`` ... ``if step == X``) is counted as ``assign`` at the definition and its
    later uses are not seen; derived-set references (``TERMINAL_LANES``) are counted but not
    classified; f-strings, regexes, docstrings, comments, YAML/JSON/Markdown assets are not read.
  * ``dict_key`` includes payload/JSON construction dicts, not only dispatch tables.
  * ``Lane.X`` in a ``compare`` includes identity/equality and membership tests; ``Lane.X`` as
    ``call_arg`` (e.g. ``to_lane=Lane.DONE``) is a write of a name, classed ``other`` here though it
    hard-codes a target state.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LANES = ["planned", "claimed", "in_progress", "for_review", "in_review", "approved", "done", "blocked", "canceled", "genesis", "uninitialized"]
LANE_MEMBERS = {name.upper() for name in LANES}
STEP_IDS = [
    "discovery", "specify", "tasks", "tasks-outline", "tasks_outline", "tasks-packages", "tasks_packages",
    "tasks-finalize", "tasks_finalize", "analyze", "implement", "review", "accept", "retrospect", "charter",
    # the other keys of runtime_bridge_cores.STEP_GUARDS (former research / documentation types)
    "scoping", "methodology", "gathering", "synthesis", "output", "discover", "audit", "design", "generate",
    "validate", "publish",
]
TYPE_IDS = ["software-dev", "documentation"]
TYPE_OR_STEP = ["research", "plan"]

FAMILY = {}
for token in LANES:
    FAMILY[token] = "lane_str"
for token in STEP_IDS:
    FAMILY[token] = "step"
for token in TYPE_IDS:
    FAMILY[token] = "type"
for token in TYPE_OR_STEP:
    FAMILY[token] = "type_or_step"

DECIDING = ("compare", "match", "dict_key", "set_member")
VOCAB = ("seq_member", "literal_type")
LANES_NAME = re.compile(r"^_?[A-Z0-9_]*LANES?(_[A-Z0-9_]+)?$")
TYPE_CONST = re.compile(r"^(MISSION_TYPE_[A-Z_]+|DEFAULT_MISSION_KEY|_DEFAULT_MISSION_TYPE|_MISSION_TYPE)$")
SET_CALLS = {"frozenset", "set"}
SEQ_CALLS = {"tuple", "list", "sorted"}


def bucket(rel: Path) -> str:
    parts = rel.parts
    if parts[0] == "specify_cli":
        if len(parts) == 2:
            return "specify_cli/" + parts[1]
        if parts[1] == "cli":
            if len(parts) > 3 and parts[2] == "commands":
                if len(parts) > 4:
                    return "specify_cli/cli/commands/" + parts[3]
                return "specify_cli/cli/commands/(modules)"
            return "specify_cli/cli/(other)"
        return "specify_cli/" + parts[1]
    if parts[0] == "runtime" and len(parts) > 2:
        return "runtime/" + parts[1]
    return parts[0]


def call_name(node: ast.Call) -> str:
    func = node.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return ""


def classify(node: ast.AST, ancestors: list[ast.AST]) -> str:
    containers: set[str] = set()
    cur = node
    stop: ast.AST | None = None
    for parent in reversed(ancestors):
        if isinstance(parent, (ast.Tuple, ast.List)):
            containers.add("seq")
        elif isinstance(parent, ast.Set):
            containers.add("set")
        elif isinstance(parent, (ast.Starred, ast.BinOp, ast.IfExp)):
            pass
        elif isinstance(parent, ast.Call) and call_name(parent) in SET_CALLS and cur in parent.args:
            containers.add("set")
        elif isinstance(parent, ast.Call) and call_name(parent) in SEQ_CALLS and cur in parent.args:
            containers.add("seq")
        elif isinstance(parent, ast.Compare):
            return "compare"
        elif isinstance(parent, (ast.MatchValue, ast.MatchOr, ast.MatchSequence, ast.MatchClass, ast.MatchAs, ast.match_case)):
            return "match"
        elif isinstance(parent, ast.Dict):
            if cur in parent.keys:
                return "dict_key"
            stop = parent
            break
        else:
            stop = parent
            break
        cur = parent
    if isinstance(stop, ast.Subscript):
        value = stop.value
        name = value.id if isinstance(value, ast.Name) else (value.attr if isinstance(value, ast.Attribute) else "")
        if name == "Literal":
            return "literal_type"
        if "set" not in containers and "seq" not in containers:
            return "subscript"
    if "set" in containers:
        return "set_member"
    if "seq" in containers:
        return "seq_member"
    if isinstance(stop, ast.Dict):
        return "dict_value"
    if isinstance(stop, ast.arguments):
        return "default_arg"
    if isinstance(stop, ast.keyword):
        return "call_kwarg"
    if isinstance(stop, ast.Call):
        return "call_arg"
    if isinstance(stop, (ast.Assign, ast.AnnAssign)):
        return "assign"
    if isinstance(stop, ast.Return):
        return "return"
    return "other"


class Visitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.stack: list[ast.AST] = []
        self.hits: list[tuple[str, str, str, int]] = []  # family, token, context, lineno
        self.refs: list[tuple[str, str, int]] = []  # kind, name, lineno

    def generic_visit(self, node: ast.AST) -> None:
        self.stack.append(node)
        super().generic_visit(node)
        self.stack.pop()

    def visit_Constant(self, node: ast.Constant) -> None:
        if isinstance(node.value, str) and node.value in FAMILY:
            self.hits.append((FAMILY[node.value], node.value, classify(node, self.stack), node.lineno))

    def visit_Attribute(self, node: ast.Attribute) -> None:
        if isinstance(node.value, ast.Name) and node.value.id == "Lane" and node.attr in LANE_MEMBERS:
            self.hits.append(("lane_attr", "Lane." + node.attr, classify(node, self.stack), node.lineno))
            return
        if LANES_NAME.match(node.attr):
            self.refs.append(("lane_set_ref", node.attr, node.lineno))
        elif TYPE_CONST.match(node.attr):
            self.refs.append(("type_const_ref", node.attr, node.lineno))
        self.generic_visit(node)

    def visit_Name(self, node: ast.Name) -> None:
        if LANES_NAME.match(node.id):
            self.refs.append(("lane_set_ref", node.id, node.lineno))
        elif TYPE_CONST.match(node.id):
            self.refs.append(("type_const_ref", node.id, node.lineno))


def census(root: Path) -> dict:
    src = root / "src"
    per_bucket: dict[str, Counter] = defaultdict(Counter)
    per_token: dict[str, Counter] = defaultdict(Counter)
    per_file: dict[str, Counter] = defaultdict(Counter)
    refs_bucket: dict[str, Counter] = defaultdict(Counter)
    deciding_sites: list[str] = []
    files = parse_errors = 0
    for path in sorted(src.rglob("*.py")):
        rel = path.relative_to(src)
        files += 1
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            parse_errors += 1
            continue
        visitor = Visitor()
        visitor.visit(tree)
        b = bucket(rel)
        for family, token, context, lineno in visitor.hits:
            cls = "deciding" if context in DECIDING else ("vocabulary" if context in VOCAB else "other")
            per_bucket[b][f"{family}:{cls}"] += 1
            per_bucket[b][f"{family}:{context}"] += 1
            per_token[token][cls] += 1
            per_token[token][context] += 1
            per_file[str(rel)][f"{family}:{cls}"] += 1
            if cls == "deciding":
                deciding_sites.append(f"{rel}:{lineno}\t{family}\t{token}\t{context}")
        for kind, _name, _lineno in visitor.refs:
            refs_bucket[b][kind] += 1
    return {
        "files": files,
        "parse_errors": parse_errors,
        "per_bucket": {k: dict(v) for k, v in sorted(per_bucket.items())},
        "per_token": {k: dict(v) for k, v in sorted(per_token.items())},
        "per_file": {k: dict(v) for k, v in sorted(per_file.items())},
        "refs_bucket": {k: dict(v) for k, v in sorted(refs_bucket.items())},
        "deciding_sites": deciding_sites,
    }


FAMILIES = ("lane_str", "lane_attr", "step", "type", "type_or_step")


def render(result: dict, label: str) -> str:
    out: list[str] = []
    out.append(f"## Census {label}: {result['files']} files under src/, {result['parse_errors']} unparsable\n")
    head = "| package | " + " | ".join(f"{fam} D/V/O" for fam in FAMILIES) + " | deciding total | lane-set refs | type-const refs |"
    out.append(head)
    out.append("|---|" + "---|" * (len(FAMILIES) + 3))
    totals: Counter = Counter()
    rows = []
    for b in sorted(set(result["per_bucket"]) | set(result["refs_bucket"])):
        counts = result["per_bucket"].get(b, {})
        refs = result["refs_bucket"].get(b, {})
        cells = []
        deciding = 0
        for fam in FAMILIES:
            d, v, o = counts.get(f"{fam}:deciding", 0), counts.get(f"{fam}:vocabulary", 0), counts.get(f"{fam}:other", 0)
            deciding += d
            totals[f"{fam}:d"] += d
            totals[f"{fam}:v"] += v
            totals[f"{fam}:o"] += o
            cells.append(f"{d}/{v}/{o}" if d or v or o else "-")
        totals["deciding"] += deciding
        totals["lane_set_ref"] += refs.get("lane_set_ref", 0)
        totals["type_const_ref"] += refs.get("type_const_ref", 0)
        rows.append((deciding, f"| `{b}` | " + " | ".join(cells) + f" | {deciding} | {refs.get('lane_set_ref', 0) or '-'} | {refs.get('type_const_ref', 0) or '-'} |"))
    for _deciding, row in sorted(rows, key=lambda item: (-item[0], item[1])):
        out.append(row)
    out.append(
        "| **total** | "
        + " | ".join(f"{totals[f'{fam}:d']}/{totals[f'{fam}:v']}/{totals[f'{fam}:o']}" for fam in FAMILIES)
        + f" | {totals['deciding']} | {totals['lane_set_ref']} | {totals['type_const_ref']} |"
    )
    out.append("\n### Per token (deciding / vocabulary / other; then deciding split compare, match, dict_key, set_member)\n")
    out.append("| token | deciding | vocabulary | other | compare | match | dict_key | set_member |")
    out.append("|---|---|---|---|---|---|---|---|")
    for token, counts in result["per_token"].items():
        out.append(
            f"| `{token}` | {counts.get('deciding', 0)} | {counts.get('vocabulary', 0)} | {counts.get('other', 0)} | "
            f"{counts.get('compare', 0)} | {counts.get('match', 0)} | {counts.get('dict_key', 0)} | {counts.get('set_member', 0)} |"
        )
    out.append("\n### Files with most deciding occurrences (all families)\n")
    file_rows = []
    for name, counts in result["per_file"].items():
        deciding = sum(v for k, v in counts.items() if k.endswith(":deciding"))
        if deciding:
            file_rows.append((deciding, name, counts))
    out.append("| file | deciding | lane_str | lane_attr | step | type | type_or_step |")
    out.append("|---|---|---|---|---|---|---|")
    for deciding, name, counts in sorted(file_rows, key=lambda item: (-item[0], item[1]))[:40]:
        out.append(f"| `{name}` | {deciding} | " + " | ".join(str(counts.get(f"{fam}:deciding", 0)) for fam in FAMILIES) + " |")
    out.append(f"\nFiles with at least one deciding occurrence: {len(file_rows)}")
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    root = Path(argv[1])
    label = argv[argv.index("--label") + 1] if "--label" in argv else str(root)
    result = census(root)
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(json.dumps(result, indent=1, sort_keys=True), encoding="utf-8")
    sys.stdout.write(render(result, label))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
