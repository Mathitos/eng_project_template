"""Shared Fusion lock (rule from Matheus, 25/11/2026; memory: fusion-lock-file).

  python fusion_lock.py status            -> is the lock there, who holds it (us or someone else)
  python fusion_lock.py acquire           -> create it with "outro-projeto"; exit 2 if someone else holds it
  python fusion_lock.py release           -> delete it, but only if this session created it
  python fusion_lock.py wait [timeout_s]  -> block until the lock is gone (run in background); exit 3 on timeout

A marker file next to this script records the lock we created (its mtime), so release never deletes a
lock that another project or session created, even though the text inside is the same.
fmcp.py calls held() and refuses to talk to Fusion without the lock.
"""
import os
import sys
import time

# one lock for every project on this PC (Fusion runs one script at a time); FUSION_LOCK / FUSION_LOCK_TEXT override
LOCK = os.environ.get("FUSION_LOCK", r"C:\Users\Matheus\Desktop\dev\fusion.lock")
TEXT = os.environ.get("FUSION_LOCK_TEXT", "outro-projeto")
MARKER = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".fusion_lock_owned")


def _mtime(path):
    try:
        return os.stat(path).st_mtime_ns
    except FileNotFoundError:
        return None


def held():
    """True if the lock exists and this session created it."""
    m = _mtime(LOCK)
    if m is None or not os.path.exists(MARKER):
        return False
    with open(MARKER, encoding="utf-8") as f:
        return f.read().strip() == str(m)


def acquire():
    if held():
        print("lock already held by this session")
        return 0
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        print("BUSY: %s exists (someone else is using Fusion); wait for it to go away" % LOCK)
        return 2
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(MARKER, "w", encoding="utf-8") as f:
        f.write(str(_mtime(LOCK)))
    print("lock acquired: %s" % LOCK)
    return 0


def release():
    if not os.path.exists(LOCK):
        print("no lock to release")
        if os.path.exists(MARKER):
            os.remove(MARKER)
        return 0
    if not held():
        print("NOT OURS: %s was created by someone else; left in place" % LOCK)
        return 2
    os.remove(LOCK)
    os.remove(MARKER)
    print("lock released")
    return 0


def status():
    m = _mtime(LOCK)
    if m is None:
        print("free: no %s" % LOCK)
    else:
        with open(LOCK, encoding="utf-8", errors="replace") as f:
            text = f.read().strip()
        age = time.time() - m / 1e9
        print("%s: %s exists, text %r, %.0f s old" % ("held by us" if held() else "BUSY (someone else)", LOCK, text, age))
    return 0


def wait(timeout):
    t0 = time.time()
    while os.path.exists(LOCK) and not held():
        if time.time() - t0 > timeout:
            print("TIMEOUT: lock still there after %.0f s" % timeout)
            return 3
        time.sleep(10)
    print("free after %.0f s" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "acquire":
        sys.exit(acquire())
    if cmd == "release":
        sys.exit(release())
    if cmd == "wait":
        sys.exit(wait(float(sys.argv[2]) if len(sys.argv) > 2 else 3600))
    sys.exit(status())
