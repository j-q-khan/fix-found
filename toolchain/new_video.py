"""Create a video folder with its meta.json, and give an intro its Fix Found number.

usage:
  python toolchain/new_video.py intro   "<tool name or owner/repo>"   -> tools/<slug>/intro-youtube and intro-tiktok
  python toolchain/new_video.py howto   "<tool name or owner/repo>"   -> tools/<slug>/howto-youtube
  python toolchain/new_video.py compare "<category>"                  -> compare/<slug>/compare-youtube and compare-tiktok
  python toolchain/new_video.py whatis  "<topic name>"                -> whatis/<slug>/whatis-youtube and whatis-tiktok ("What is…" series, index.json "whatis" list)

YouTube only by default (Generation 6, 2026-12-05): the -tiktok folder is made only with --tiktok as a third
argument, when Jabran asked for a TikTok cut. howto never has one.

Intros take the next free number, stored on the tool in index.json; the how-to reuses the tool's number.
Prints each folder and the render file name. The name needs the tool's "problem" line in index.json, so set it first.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent.parent
MAX = {("intro", "16:9"): 125, ("intro", "9:16"): 65, ("howto", "16:9"): 485, ("compare", "16:9"): 245, ("compare", "9:16"): 65, ("whatis", "16:9"): 170, ("whatis", "9:16"): 65, ("vs", "16:9"): 170, ("vs", "9:16"): 65, ("guide", "16:9"): 200, ("guide", "9:16"): 65}
FORMATS = {"intro": ["16:9", "9:16"], "howto": ["16:9"], "compare": ["16:9", "9:16"], "whatis": ["16:9", "9:16"], "vs": ["16:9", "9:16"], "guide": ["16:9", "9:16"]}
PLATFORM = {"16:9": "youtube", "9:16": "tiktok"}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def main(kind, what, tiktok=False):
    index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
    if kind == "compare":
        cat = next((c for c in index["categories"] if c["category"].lower() == what.lower()), None)
        if not cat:
            sys.exit(f"no category '{what}' in index.json")
        base, title, number, problem = ROOT / "compare" / slug(cat["category"]), cat["category"], None, cat.get("problem", "")
    elif kind in ("whatis", "vs", "guide"):
        topic = next((t for t in index.get(kind, []) if t["name"].lower() == what.lower()), None)
        if not topic:
            sys.exit(f"no topic '{what}' in index.json's {kind} list")
        base, title, number, problem = ROOT / kind / slug(topic["name"]), topic["name"], None, ""
    else:
        tool = next((t for t in index["tools"] if what.lower() in (t["name"].lower(), t["repo"].lower())), None)
        if not tool:
            sys.exit(f"no tool '{what}' in index.json")
        if kind == "intro" and not tool.get("number"):
            tool["number"] = max([t.get("number") or 0 for t in index["tools"]]) + 1
            (ROOT / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        base, title, number, problem = ROOT / "tools" / slug(tool["name"]), tool["name"], tool.get("number"), tool.get("problem", "")
    for fmt in [f for f in FORMATS[kind] if f == "16:9" or tiktok]:
        d = base / f"{kind}-{PLATFORM[fmt]}"
        d.mkdir(parents=True, exist_ok=True)
        meta = {"kind": kind, "format": fmt, "title": title, "number": number, "max_seconds": MAX[(kind, fmt)]}
        (d / "meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        label = {"intro": "", "howto": "How to use ", "compare": "Compared ", "whatis": "", "vs": "", "guide": ""}[kind]
        name = f"Fix Found {number:03} - " if number else ("What is " if kind == "whatis" else "" if kind in ("vs", "guide") else "Fix Found - ")
        shown = {"youtube": "YouTube", "tiktok": "TikTok"}[PLATFORM[fmt]]
        name += f"{label}{problem.rstrip('?.!') + ' - ' if problem else ''}{title} ({shown}).mp4"
        name = re.sub(r'[<>:"/\\|?*]', "", name)   # Windows forbids these in file names
        print(f"{d.relative_to(ROOT)}  ->  renders/{name}")
    if not problem and kind not in ("whatis", "vs", "guide"):
        print("note: no 'problem' line yet; set it in index.json and re-run to get the final file name")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], tiktok="--tiktok" in sys.argv[3:])
