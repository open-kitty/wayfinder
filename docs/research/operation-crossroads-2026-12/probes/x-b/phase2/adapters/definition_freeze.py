"""Capability 1: the incumbent's definition record (runtime.next.mission_definition) around
the phase-1 executor's establish and resume.

At establishment the authored mission-type directory is read by the incumbent's closed-world
reader and frozen beside the record with its digest and provenance; at resume the frozen copy
is re-read, checked against its own recorded digest (the incumbent does not do that check
itself), and compared with what the source directory says now.

Faked for the incumbent: nothing about a Mission. It needs the authored *directory*
(`<id>.mission-type.yaml` plus the files it names); the executor is handed a document, so the
adapter must be told where the directory is (XB_MISSION_TYPES). A definition with no such
directory (an invented one in a test) is passed through untouched.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml
from runtime.next.mission_definition import (FROZEN_DEFINITION_DIRNAME, freeze_definition, frozen_definition,
                                             load_mission_definition)


def _source(mission_type_id: str) -> Path | None:
    root = os.environ.get("XB_MISSION_TYPES")
    directory = Path(root) / mission_type_id if root else None
    return directory if directory and directory.is_dir() else None


def _feature_dir(ledger: Any) -> Path:
    return ledger.path.with_name(ledger.path.stem + ".mission")


def install() -> None:
    from xb.executor import DefinitionRefused, Executor

    plain_establish, plain_resume = Executor.establish.__func__, Executor.resume.__func__

    def establish(cls: Any, document: dict[str, Any], *, ledger: Any, source: str | None = None, **kw: Any) -> Any:
        directory = _source(document["contract"]["mission_type"]["id"])
        if directory is not None and not ledger.read().facts:
            definition = load_mission_definition(directory)  # refuses what Core cannot execute
            freeze_definition(definition, _feature_dir(ledger), {"source": str(directory), "recorded_for": source or ""})
            frozen_yaml = next((_feature_dir(ledger) / FROZEN_DEFINITION_DIRNAME).glob("*.mission-type.yaml"))
            same = yaml.safe_load(frozen_yaml.read_text(encoding="utf-8")) == document["contract"]["mission_type"]
            source = f"incumbent-freeze sha256:{definition.digest} files:{len(definition.files)} equals-document-mission-type:{same}"
        return plain_establish(cls, document, ledger=ledger, source=source, **kw)

    def resume(cls: Any, *, ledger: Any, **kw: Any) -> Any:
        self = plain_resume(cls, ledger=ledger, **kw)
        frozen = frozen_definition(_feature_dir(ledger))
        if frozen is not None:
            if frozen.digest != frozen.provenance.get("sha256"):
                raise DefinitionRefused([f"the frozen mission-type copy no longer matches its recorded digest "
                                         f"({frozen.digest[:12]} != {frozen.provenance.get('sha256', '')[:12]})"])
            directory = Path(frozen.provenance["source"])
            current = load_mission_definition(directory) if directory.is_dir() else None
            self.incumbent_record = {"recorded_sha256": frozen.digest, "files": list(frozen.files),
                                     "source_sha256_now": current.digest if current else None,
                                     "source_changed": current is None or current.digest != frozen.digest}
        return self

    Executor.establish = classmethod(establish)
    Executor.resume = classmethod(resume)
