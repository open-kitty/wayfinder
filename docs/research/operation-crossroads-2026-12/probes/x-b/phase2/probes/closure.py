"""Import closure of one module, measured in a fresh interpreter.

    venv/bin/python -I probes/closure.py <module> [--list]

Prints: modules newly in sys.modules after the import, split first-party (the B1 wheel's
top-level packages) / third-party / standard library; source lines of the first-party ones;
whether specify_cli.cli or any command module, typer, rich or click came with it; wall time
of the import. Run once per module so nothing is already loaded.
"""
from __future__ import annotations

import importlib
import json
import sys
import sysconfig
import time

FIRST_PARTY = ("specify_cli", "kernel", "runtime", "mission_runtime")


def main() -> int:
    name = sys.argv[1]
    before = set(sys.modules)
    started = time.perf_counter()
    try:
        importlib.import_module(name)
    except Exception as error:  # noqa: BLE001 - the probe reports any failure
        print(json.dumps({"module": name, "error": f"{type(error).__name__}: {error}"[:300]}))
        return 1
    elapsed = time.perf_counter() - started
    new = sorted(set(sys.modules) - before)
    stdlib = sysconfig.get_paths()["stdlib"]
    first, third, std = [], [], []
    lines = 0
    for mod in new:
        top = mod.split(".")[0]
        path = getattr(sys.modules[mod], "__file__", None) or ""
        if top in FIRST_PARTY:
            first.append(mod)
            if path.endswith(".py"):
                with open(path, encoding="utf-8", errors="replace") as handle:
                    lines += sum(1 for _ in handle)
        elif "site-packages" in path:
            third.append(mod)
        elif path.startswith(stdlib) or not path:
            std.append(mod)
        else:
            third.append(mod)
    by_package: dict[str, int] = {}
    for mod in first:
        key = ".".join(mod.split(".")[:2])
        by_package[key] = by_package.get(key, 0) + 1
    report = {
        "module": name, "import_seconds": round(elapsed, 3),
        "first_party_modules": len(first), "first_party_lines": lines,
        "third_party_modules": len(third), "third_party_distributions": sorted({m.split(".")[0] for m in third}),
        "stdlib_modules": len(std),
        "pulls_specify_cli_cli": any(m == "specify_cli.cli" or m.startswith("specify_cli.cli.") for m in first),
        "command_modules": [m for m in first if ".commands" in m][:8],
        "pulls_typer": "typer" in sys.modules, "pulls_rich": "rich" in sys.modules, "pulls_click": "click" in sys.modules,
        "first_party_by_package": dict(sorted(by_package.items(), key=lambda kv: -kv[1])),
    }
    print(json.dumps(report, indent=1))
    if "--list" in sys.argv:
        print("\n".join(first))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
