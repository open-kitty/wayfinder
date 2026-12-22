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

note = root / "research" / "evidence" / f"{unit}.md"
if not note.is_file():
    finish(1, f"no evidence note for {unit}")
if "source:" in note.read_text(encoding="utf-8"):
    finish(0, f"evidence note for {unit} cites a source")
finish(1, f"evidence note for {unit} cites no source")
