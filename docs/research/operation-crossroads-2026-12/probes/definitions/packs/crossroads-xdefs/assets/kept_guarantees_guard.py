"""guard/1 implementation (Charter ADR-0054 decision 4): one JSON object on stdin; exit 0 pass,
1 fail, 2 could not evaluate; {verdict, findings} on stdout.

The stdin key names are this experiment's reading of the ADR's prose list; the published contract
does not name them (a contract gap, see ../../../../README.md).
"""
import json
import sys
from pathlib import Path


def finish(code: int, message: str) -> None:
    verdict = {0: "pass", 1: "fail", 2: "indeterminate"}[code]
    print(json.dumps({"verdict": verdict, "findings": [{"message": message}]}))
    raise SystemExit(code)


try:
    request = json.load(sys.stdin)
    root = Path(request["repository_root"])
    unit = request["work_unit_id"]
    config = request.get("config") or {}
except Exception as error:  # noqa: BLE001 - any unreadable request is "could not evaluate"
    finish(2, f"unreadable guard/1 request: {error}")

item = root / "retirement" / "liabilities" / f"{unit}.md"
if not item.is_file():
    finish(2, f"no liability file for {unit}")
lines = [line for line in item.read_text(encoding="utf-8").splitlines() if line.startswith("guarantee:")]
uncovered = [line for line in lines if "keep" in line and "check=" not in line]
if uncovered:
    finish(1, f"{unit}: kept guarantee(s) without a check: {uncovered[:3]}")
finish(0, f"{unit}: {len(lines)} guarantee(s) characterised")
