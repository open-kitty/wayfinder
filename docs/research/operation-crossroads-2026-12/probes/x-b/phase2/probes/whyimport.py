"""Why does importing <module> load <target>? Prints the chain of importing source lines.

    venv/bin/python -I probes/whyimport.py <module> <target-prefix>
"""
from __future__ import annotations

import importlib
import sys
import traceback


class Spy:
    def __init__(self, target: str) -> None:
        self.target = target
        self.reported = False

    def find_spec(self, name, path=None, target=None):  # noqa: ANN001, ANN201
        if not self.reported and (name == self.target or name.startswith(self.target + ".")):
            self.reported = True
            frames = [f for f in traceback.extract_stack() if "site-packages" in f.filename and "importlib" not in f.filename]
            print(f"first request for {name!r}; importing chain (outermost first):")
            for f in frames:
                short = f.filename.split("site-packages/")[1]
                print(f"  {short}:{f.lineno}: {f.line}")
        return None


sys.meta_path.insert(0, Spy(sys.argv[2]))
importlib.import_module(sys.argv[1])
