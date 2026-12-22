"""Shared helpers for L3 probes. Loaded by exec (python -I drops the script dir from sys.path)."""
import sys, logging, io

def select_events(which: str) -> str:
    if which == "13":
        sys.path.insert(0, "/home/user/open-kitty/spec-kitty-events/src")
    import spec_kitty_events
    return f"spec_kitty_events {spec_kitty_events.__version__} from {spec_kitty_events.__file__}"

_n = [0]
def row(wp, frm, to, at, *, force=False, actor="agent-a", reason=None, review_ref=None,
        evidence=None, review_result=None, policy_metadata=None, eid=None, **extra):
    _n[0] += 1
    # 26-char Crockford ULID-shaped id; ordered by creation unless eid given
    eid = eid or ("01HZZZZZZZZZZZZZZZZZZZ" + f"{_n[0]:04d}".replace("0","0"))
    eid = eid[:26].ljust(26, "0")
    d = {"event_id": eid, "mission_slug": "probe-mission", "wp_id": wp, "from_lane": frm, "to_lane": to,
         "at": at, "actor": actor, "force": force, "execution_mode": "direct_repo", "reason": reason,
         "review_ref": review_ref, "evidence": evidence, "policy_metadata": policy_metadata}
    if review_result is not None:
        d["review_result"] = review_result
    d.update(extra)
    return d

def T(n):  # timestamps
    return f"2026-12-22T10:{n:02d}:00+00:00"

class LogCapture:
    def __enter__(self):
        self.buf = io.StringIO(); self.h = logging.StreamHandler(self.buf)
        self.h.setLevel(logging.WARNING)
        self.lg = logging.getLogger("spec_kitty_events.diary"); self.lg.addHandler(self.h)
        return self
    def __exit__(self, *a):
        self.lg.removeHandler(self.h)
    def text(self):
        return self.buf.getvalue().strip()

def show(label, fn):
    try:
        out = fn()
        print(f"  {label}: {out}")
    except Exception as exc:  # noqa
        print(f"  {label}: RAISES {type(exc).__name__}: {str(exc)[:220]}")
