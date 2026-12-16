"""Experiment E2: `charter` is gone. Every charter.* import resolves to a tombstone module whose
attributes are tombstone classes. Import succeeds (so incidental import coupling is tolerated);
any *use* (call/instantiate, attribute of a tombstone used as a value) is recorded and raises
GovernanceRemoved. Log: $TOMB_LOG (one line per event: kind, symbol, caller file:line)."""
import importlib.abc, importlib.machinery, os, sys, types, traceback

LOG = os.environ.get("TOMB_LOG")
SRC = os.environ.get("TOMB_SRC", "")

ROOTS = ('charter','specify_cli.charter_pack_synthesizer','specify_cli.charter_runtime','specify_cli.charter_packs','specify_cli.drg_writers','specify_cli.charter_activate','specify_cli.cli.commands.charter','specify_cli.cli.commands.charter_bundle','specify_cli.cli.commands._charter_pack_collect','specify_cli.cli.commands._charter_pack_health')

class GovernanceRemoved(RuntimeError):
    pass

def _caller():
    for fr in reversed(traceback.extract_stack()[:-2]):
        if SRC and fr.filename.startswith(SRC):
            return f"{fr.filename[len(SRC)+1:]}:{fr.lineno}"
    return "?"

def _log(kind, sym):
    if LOG:
        with open(LOG, "a") as f:
            f.write(f"{kind}\t{sym}\t{_caller()}\n")

class TombMeta(type):
    def __call__(cls, *a, **k):
        _log("CALL", cls.__tomb__)
        raise GovernanceRemoved(cls.__tomb__)
    def __getattr__(cls, name):
        if name.startswith("__"):
            raise AttributeError(name)
        _log("ATTR", f"{cls.__tomb__}.{name}")
        return _tomb(f"{cls.__tomb__}.{name}")
    def __iter__(cls):
        _log("ITER", cls.__tomb__); return iter(())
    def __fspath__(cls):
        _log("FSPATH", cls.__tomb__); return "__tomb__"
    def __rtruediv__(cls, other):
        _log("PATHJOIN", cls.__tomb__); return other / ("__tomb_" + cls.__tomb__.rsplit(".",1)[-1])
    def __lt__(cls, other): return cls.__tomb__ < getattr(other,'__tomb__',str(other))
    def __hash__(cls): return hash(cls.__tomb__)
    def __eq__(cls, other): return cls is other
    def __or__(cls, other): return cls
    def __ror__(cls, other): return cls
    def __getitem__(cls, item): return cls
    def __instancecheck__(cls, inst): return False
    def __str__(cls):
        return f"<removed:{cls.__tomb__}>"
    __repr__ = __str__

def _first(*a, **k): return a[0]
# The answer each call site gets when there is no governance provider. Every entry is a recorded integration point.
NEUTRAL = {
    "charter.activation.layer_roots.resolve_pack_chain": lambda *a, **k: [],
    "charter.activation.compiler.provision_mission_type_activations": lambda *a, **k: None,
    "specify_cli.charter_runtime.preflight.hook.run_preflight_warn_only": lambda *a, **k: None,
    "charter.spdd_reasons.apply_spdd_blocks_for_project": _first,
    "charter.activation.skill_preparation.pack_skills_matter": lambda *a, **k: False,
}
CONST = {}
_extra = os.environ.get("TOMB_NEUTRAL")
if _extra and os.path.exists(_extra):
    exec(open(_extra).read())

def _neutral(qual):
    fn = NEUTRAL[qual]
    def wrapper(*a, **k):
        _log("NEUTRAL", qual)
        return fn(*a, **k)
    return wrapper

_cache = {}
def _tomb(qual):
    if qual in CONST:
        return CONST[qual]
    if qual in NEUTRAL:
        return _neutral(qual)
    if qual not in _cache:
        _cache[qual] = TombMeta(qual.rsplit(".", 1)[-1], (Exception,), {"__tomb__": qual})
    return _cache[qual]

def _real(name):
    base = os.path.join(SRC, *name.split("."))
    return os.path.exists(base + ".py") or os.path.exists(os.path.join(base, "__init__.py"))

_SLICE = None
def _slice_modules():
    global _SLICE
    if _SLICE is None:
        _SLICE = []
        root = os.path.join(SRC, "charter")
        for d, _, fs in os.walk(root):
            for f in sorted(fs):
                if f.endswith(".py") and f != "__init__.py":
                    _SLICE.append(os.path.relpath(os.path.join(d, f), SRC)[:-3].replace(os.sep, "."))
    return _SLICE

def lookup(modname, name):
    if name.startswith("__"):
        raise AttributeError(name)
    import importlib
    for m in _slice_modules():
        mod = importlib.import_module(m)
        if name in vars(mod):
            return vars(mod)[name]
    return _tomb(f"{modname}.{name}")

class TombModule(types.ModuleType):
    def __getattr__(self, name):
        return lookup(self.__name__, name)

class Finder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path=None, target=None):
        if any(name == r or name.startswith(r + ".") for r in ROOTS) and not _real(name):
            return importlib.machinery.ModuleSpec(name, self, is_package=True)
    def create_module(self, spec):
        m = TombModule(spec.name); m.__path__ = []; return m
    def exec_module(self, module):
        pass

sys.meta_path.insert(0, Finder())
