"""Claim the next series from guide/series-queue.json, safely across parallel chats (2026-11-14).

usage (from the repo root):
  python -X utf8 .claude/skills/next-series/claim.py            claim the next ready series; prints its prompt path
  python -X utf8 .claude/skills/next-series/claim.py --list     show the queue
  python -X utf8 .claude/skills/next-series/claim.py --done <slug>     mark a series complete
  python -X utf8 .claude/skills/next-series/claim.py --release <slug>  put a claimed series back (it was claimed by mistake)

A series counts as taken if the queue says so OR its plan file already exists (another chat started it by hand).
The lock is a directory (mkdir is atomic), the same pattern as index.json's .index.lock.
"""
import datetime, json, pathlib, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[3]
Q = ROOT / "guide" / "series-queue.json"
LOCK = ROOT / "guide" / ".series-queue.lock"


def locked(fn):
    for _ in range(60):
        try:
            LOCK.mkdir()
            break
        except FileExistsError:
            time.sleep(1)
    else:
        sys.exit(f"queue lock busy for 60 s: if no other chat is claiming, remove {LOCK} by hand")
    try:
        q = json.loads(Q.read_text(encoding="utf-8"))
        out = fn(q)
        Q.write_text(json.dumps(q, indent=1), encoding="utf-8")
        return out
    finally:
        LOCK.rmdir()


def claim(q):
    today = datetime.date.today().isoformat()
    for e in q["series"]:
        if e["status"] != "ready":
            continue
        if (ROOT / "guide" / f"{e['slug']}-plan.md").exists():   # started by hand elsewhere
            e["status"], e["claimed"] = "in progress", f"found started {today}"
            continue
        e["status"], e["claimed"] = "claimed", today
        return e
    return None


def setstatus(slug, status):
    def f(q):
        e = next((x for x in q["series"] if x["slug"] == slug), None)
        if not e:
            sys.exit(f"no series {slug!r} in the queue")
        e["status"] = status
        if status == "ready":
            e["claimed"] = None
        return e
    return f


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--list"]:
        for e in json.loads(Q.read_text(encoding="utf-8"))["series"]:
            print(f"{e['status']:<12} {e.get('score') or '':>4}  {e['name']:<32} {e['prompt']}")
    elif a[:1] == ["--done"] and len(a) == 2:
        print("done:", locked(setstatus(a[1], "done"))["name"])
    elif a[:1] == ["--release"] and len(a) == 2:
        print("released:", locked(setstatus(a[1], "ready"))["name"])
    elif not a:
        e = locked(claim)
        if not e:
            sys.exit("QUEUE EMPTY: every series is claimed or done. Run /series-ideas for new ones.")
        print(f"CLAIMED: {e['name']} ({e['slug']})\nPROMPT: {e['prompt']}")
    else:
        sys.exit(__doc__)
