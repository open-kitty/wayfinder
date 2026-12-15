"""Research instrument (NOT a compatibility layer): makes `charter.*` importable
after src/charter was deleted, and records + refuses every actual *use*.
Lets us separate import-time coupling from operational dependence."""
import importlib.abc, importlib.machinery, os, sys, types, traceback, json

LOG = os.environ.get("CHARTER_TRIPWIRE_LOG", "/tmp/claude-0/s/903650676039/scratchpad/tripwire.jsonl")

class GovernanceRemoved(Exception):
    pass

def _caller():
    for fr in reversed(traceback.extract_stack()[:-2]):
        fn = fr.filename
        if "/tripwire/" in fn or "importlib" in fn or fn.endswith("charter/__init__.py"): continue
        if "/src/" in fn or "/tests/" in fn:
            return f"{fn.split('/spec-kitty/')[-1]}:{fr.lineno}"
    return "?"

def _record(kind, name):
    try:
        with open(LOG, "a") as f:
            f.write(json.dumps({"kind": kind, "symbol": name, "caller": _caller(),
                                "test": os.environ.get("PYTEST_CURRENT_TEST", "")}) + "\n")
    except OSError:
        pass

class _Meta(type):
    def __call__(cls, *a, **k):
        if cls.__qualname__.endswith(".cache_clear"): return None  # harmless test-fixture hook
        _record("call", cls.__qualname__)
        raise GovernanceRemoved(f"charter removed: {cls.__qualname__}() was called")
    def __getattr__(cls, item):
        if item.startswith("__"): raise AttributeError(item)
        return _mk(f"{cls.__qualname__}.{item}")
    def __iter__(cls):
        _record("iter", cls.__qualname__); return iter(())
    def __instancecheck__(cls, inst): return False
    def __or__(cls, other): return cls
    def __ror__(cls, other): return cls
    def __getitem__(cls, item): return cls
    def __str__(cls): return f"<removed {cls.__qualname__}>"
    def __fspath__(cls):
        _record("fspath", cls.__qualname__); raise GovernanceRemoved(cls.__qualname__)

_cache = {}
def _mk(qual):
    if qual not in _cache:
        _cache[qual] = _Meta(qual.rsplit(".",1)[-1], (GovernanceRemoved,), {"__qualname__": qual, "__module__": qual.rsplit(".",1)[0]})
    return _cache[qual]

class _Mod(types.ModuleType):
    def __getattr__(self, item):
        if item.startswith("__"): raise AttributeError(item)
        return _mk(f"{self.__name__}.{item}")

_PREFIXES = ("charter.",) + tuple(f"specify_cli.{m}" for m in (
    "charter_runtime", "charter_packs", "charter_pack_synthesizer", "charter_activate", "drg_writers",
    "cli.commands.charter", "cli.commands._charter_pack_collect", "cli.commands._charter_pack_health"))

class _Finder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path, target=None):
        if name.startswith(_PREFIXES):
            return importlib.machinery.ModuleSpec(name, self, is_package=True)
    def create_module(self, spec):
        m = _Mod(spec.name); m.__path__ = []; return m
    def exec_module(self, module): pass

sys.meta_path.insert(0, _Finder())
sys.modules[__name__].__class__ = _Mod
