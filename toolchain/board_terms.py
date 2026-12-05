"""Board-words check: catch, at the SCRIPT stage, the board text a viewer pass would fail (2026-12-05).

Copilot Agents Parts 1-2 failed their viewer passes 8 times, and every one was board text, not narration: a word on a
board that the narration never said before it ("grounded", "licences" before they were explained), a mixed spelling
(license / licence), a "Part 5" that didn't say which series. All of it was already in the script's `## Boards` section,
so it is checked here, before any vo or page is built, by the writer (self-check) and the critic.

What it flags, per board (headings, chips, tags, cards, quotes, backticked labels; not chat bubbles, captions or
source lines):
  1. RARE      a word the narration hasn't said by the end of the board's cues AND that is rare on this channel (in
               under 1.5% of all guide scripts' narration), i.e. jargon a viewer may not know ("grounded", "scaffold").
               Ordinary unspoken words ("people", "prices") are not flagged: a first version did, 50 a part, all noise.
  1b. EARLY    a word this video defines on a board ("Licence = ...") shown on an earlier board, before it is said.
  2. SPELLING  both spellings of a pair (licence/license, ...) on boards, outside quotation cards.
  3. PARTREF   "Part N" on a board without "series" or "this video's" next to it (Part 5 of WHICH series?).
What it can't judge: whether a spoken word was EXPLAINED well enough. That stays with the critic and the viewer pass.

usage (repo root): python -X utf8 toolchain/board_terms.py <script.md> [--quiet]
exit 0 = nothing flagged, 1 = flags to review, 2 = the script couldn't be parsed.
"""
import re, sys, pathlib

STOP = set("""a an and are as at be been but by can could did do does don't for from had has have here how i if in into is
it it's its just let's like may more most much must my no not now of off on one only or our out over own so some such than
that that's the their them then there these they this those to too up us very was we we'll we're what when where which who
why will with would you you'll you're your yours also about after again all any back before both each every few first get
gets got into it'll last made make next per same see set still take than through under until use used using way well
while yes""".split())
SPELL = [("licence", "license"), ("organisation", "organization"), ("behaviour", "behavior"), ("colour", "color"),
         ("favourite", "favorite"), ("analyse", "analyze"), ("recognise", "recognize"), ("customise", "customize")]
SKIP_BEFORE = re.compile(r"(?:\bat|\(at|lit with|lit at|lit from|from the word|with the word|on the word|source line|caption"
                         r"(?: under it)?|bubble|labelled|label|thumbnail \d+\.jpg|subline)\s*:?\s*$", re.I)
QUOTE_BEFORE = re.compile(r"quote card[^\"“|]{0,40}labelled\s*[\"“][^\"”]*[\"”]\s*:\s*$|quote card\s*:?\s*$", re.I)
CUE = re.compile(r"(?:\bat|\(at|lit with|lit at|from)\s+[\"“]([^\"”]+)[\"”]", re.I)
SEG = re.compile(r"[\"“]([^\"”]+)[\"”]|`([^`]+)`")


def words(s):
    return [w.strip("'’").lower() for w in re.findall(r"[A-Za-z][A-Za-z'’.-]*[A-Za-z]|[A-Za-z]", s)]


def variants(w):
    w = w.replace("’", "'")
    if w.endswith("'s"): w = w[:-2]
    out = {w}
    for suf in ("ies", "es", "s", "ed", "ing", "d"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            base = w[:-len(suf)]
            out |= {base, base + "e", base + "y"}
    return out


def parse(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    yt = re.search(r"^## YouTube script\s*$(.*?)^## ", text, re.S | re.M)
    bd = re.search(r"^## Boards\s*$(.*?)^## ", text, re.S | re.M)
    if not yt or not bd:
        sys.exit(f"{path}: no '## YouTube script' or '## Boards' section")
    narr = " ".join(l[2:] for l in yt.group(1).splitlines() if l.startswith("- "))
    boards = []
    part = bd.group(1)
    part = part.split("\nTikTok:")[0]      # Gen 6: YouTube only; an older script's TikTok boards aren't checked here
    for l in part.splitlines():
        m = re.match(r"-\s*([0-9A-Za-z]+)\s*\|\s*([^|]+?)\s*\|\s*(.*)$", l)
        if m:
            boards.append(m.groups())
    return narr, boards


_DF = None


def rare(w, cut=0.015):
    """True when w (and its variants) appears in under `cut` of all guide scripts' narration."""
    global _DF
    if _DF is None:
        import collections
        root = pathlib.Path(__file__).resolve().parent.parent
        _DF, n = collections.Counter(), 0
        for p in root.glob("guide/*-scripts/part-*.md"):
            m = re.search(r"^## YouTube script\s*$(.*?)^## ", p.read_text(encoding="utf-8"), re.S | re.M)
            if not m: continue
            n += 1
            ws = set()
            for l in m.group(1).splitlines():
                if l.startswith("- "):
                    for x in words(l): ws |= variants(x)
            _DF.update(ws)
        _DF["__n__"] = max(n, 1)
    return max(_DF[v] for v in variants(w)) / _DF["__n__"] < cut


def check(path):
    narr, boards = parse(path)
    defined = set()                     # whole phrases this video defines on a board: "Grounded in = ...", "Licence = ..."
    for _, _, screen in boards:
        for m in SEG.finditer(screen):
            seg = m.group(1) or m.group(2)
            if " = " in seg:
                term = seg.split(" = ")[0].strip().lower().replace("’", "'")
                if 3 <= len(term) <= 30:
                    defined.add(term)
    low = narr.lower().replace("’", "'")
    flags, spell_seen = [], {}
    for bid, heading, screen in boards:
        cues = [c.lower().replace("’", "'") for c in CUE.findall(screen)]
        ends = [low.find(c) + len(c) for c in cues if low.find(c) >= 0]
        end = max(ends) if ends else len(low)
        said = set()
        for w in words(low[:end]):
            said |= variants(w)
        shown = [("heading", heading, False)]
        for m in SEG.finditer(screen):
            before = screen[max(0, m.start() - 60):m.start()]
            seg = m.group(1) or m.group(2)
            if QUOTE_BEFORE.search(before):
                shown.append(("quote", seg, True))
            elif SKIP_BEFORE.search(before):
                continue
            else:
                shown.append(("text", seg, False))
        for kind, seg, is_quote in shown:
            low_seg = seg.lower().replace("’", "'")
            early = [t for t in defined if bid != boards[0][0] and re.search(r"\b" + re.escape(t) + r"\b", low_seg)
                     and not re.search(r"\b" + re.escape(t.split()[0]), low[:end])]
            rar = []
            if not ("://" in seg or re.search(r"\.(docx?|xlsx?|pptx?|pdf|txt|md|csv|json|agent)\b", seg)):
                for w in words(seg):            # URLs and file names are skipped: their parts aren't words to explain
                    if len(w) < 4 or w in STOP or not w.isascii() or "." in w or variants(w) & said:
                        continue
                    if rare(w):
                        rar.append(w)
            if rar:
                flags.append((bid, "RARE", f'{kind} "{seg[:70]}": not said yet, and rare: {", ".join(sorted(set(rar)))}'))
            if early:
                flags.append((bid, "EARLY", f'{kind} "{seg[:70]}": shown before the narration says it: {", ".join(sorted(early))}'))
            if not is_quote:
                for a, b in SPELL:
                    for w in words(seg):
                        for form in (a, b):
                            if w.startswith(form):
                                spell_seen.setdefault((a, b), {}).setdefault(form, []).append(bid)
            for pm in re.finditer(r"\bPart \d+\b", seg):
                around = seg[max(0, pm.start() - 40):pm.end() + 40].lower()
                # no "playlist" exemption: Copilot Agents P3 failed a viewer pass on "Part 2: … (earlier in the playlist)"
                # a board whose HEADING names the series (a parts list) is fine; P3 05f, 2026-12-05
                if "series" not in around and "this video" not in around and "series" not in heading.lower():
                    flags.append((bid, "PARTREF", f'"{seg[:70]}": say which series this {pm.group(0)} belongs to'))
    for (a, b), forms in spell_seen.items():
        if len(forms) > 1:
            flags.append(("-", "SPELLING", f"both '{a}' ({', '.join(forms[a])}) and '{b}' ({', '.join(forms[b])}) on boards; pick one"))
    return flags, len(boards)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    total = 0
    for p in args:
        flags, n = check(p)
        total += len(flags)
        print(f"{p}: {n} boards, {len(flags)} flag(s)")
        if "--quiet" not in sys.argv:
            for bid, kind, msg in flags:
                print(f"  {bid:>4}  {kind:<8} {msg}")
    sys.exit(1 if total else 0)
