"""Phase 2: install one incumbent-backed adapter into the unchanged phase-1 consumer.

Put this directory on PYTHONPATH and name the adapter(s) in XB_ADAPTER (comma separated).
Child processes started by the scenarios inherit both, so they run with the same adapter.
"""
import importlib
import os

for _name in filter(None, os.environ.get("XB_ADAPTER", "").split(",")):
    importlib.import_module(f"adapters.{_name}").install()
