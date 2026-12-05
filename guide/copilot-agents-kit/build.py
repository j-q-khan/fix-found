"""Build one Copilot Agents guide video (3 parts, slug copilot-agents). The Agentforce kit's steps (guide/agentforce-kit/build.py,
copied 2026-12-03, itself the Claude Canva, Vibe Coding, AI Automation with n8n, Build AI Agents, AI Coding Agents, Claude
Skills, AI CAD and Vikunja kits'), on the Copilot Agents thumbnail vivid crimson. Drawn boards throughout (Jabran,
2026-12-03, docs only): no images, so guide/copilot-agents-images/CREDITS.md has no image lines and every screen is a drawn board.

usage (repo root): python -X utf8 guide/copilot-agents-kit/build.py <part> vo|page|check|render|package|qa|desc
  vo      folders, script.json from guide/copilot-agents-scripts/part-NN.md, narration (Polly) and timeline
  page    scenes.html from parts/pNN.py, anim.html, and a contact sheet of every board in sheets/ (vo, page and package
          also keep pNN.CAPTION_KEEP names in one burnt-in caption chunk: keep_captions), then check; page fails when check fails
  check   check.py on the built pages (Blender MCP kit's checker, 2026-11-11); pNN.ACCEPT, TERMS, SHORT_OK, SVG_ACCEPT and
          LINE_OK hold the part's exceptions and terms
  render  package, both MP4s, then qa (marks the index entry "render check" when QA passes)
  package upload.json, thumb.jpg and sources.md only; qa: package and QA again without re-rendering
  desc    print the description and its size only (needs no vo and no pNN.py; writes nothing)
The description: the first line, chapters, Prompts to copy, the Claude build prompt (or its GitHub link), Full code, Learn more,
Free resources, the Sources link line, the image credit line and the footer. It stops on "<" or ">", over 4,900 characters,
or over 5,000 bytes counting the Chapters block publish_youtube.py appends. Never uploads.
See README.md here for the exact steps for a part.
"""
import importlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile

sys.dont_write_bytecode = True
K = pathlib.Path(__file__).resolve().parent; R = K.parents[1]; K3 = K.parent / '3d-printing-with-ai-kit'
sys.path[:0] = [str(K), str(K / 'parts'), str(K3)]
import kit, cpak as ac   # cpak.py, the series' board module, kept under the name "ac" inside this file

SERIES = 'Copilot Agents'   # index.json guide entries: series "Copilot Agents", names "Copilot Agents N - <short name>"
# One common repo for every series (Jabran, 2026-11-04), one folder per series. Local copy of this series' folder: guide/copilot-agents-github/.
GITHUB_BASE = 'https://github.com/j-q-khan/ai-toolbox-prompts/blob/main/copilot-agents'
GH_DIR = K.parent / 'copilot-agents-github'
THUMBS = K.parent / 'creator-thumbnails' / 'copilot-agents'   # NN.jpg, made by guide/creator-series-kit/thumbs2.py copilot-agents N
LIMIT, BYTES = 4900, 5000   # characters (Jabran's margin); bytes (qa.py's check)
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
N = int(sys.argv[1]); step = sys.argv[2]
idx = json.loads((R / 'index.json').read_text(encoding='utf-8'))
E = next((g for g in idx['guide'] if g.get('series') == SERIES and g['part'] == N), None)
if not E: raise SystemExit(f'no index.json guide entry with series "{SERIES}" and part {N}')
NAME = E['name']; D = R / 'guide' / slug(NAME); Y, TK = D / 'guide-youtube', D / 'guide-tiktok'
# YouTube only for Part 4 (Jabran, 2026-12-02: "Build video 4, no tiktok and post"): no guide-tiktok vo, page, sheet, render
# or QA (guide/openbao2-kit/build.py's pattern). Parts 1-3 keep both cuts. CUTS: the folders every step works on.
YT_ONLY = not E.get('tiktok')   # Generation 6 (2026-12-05): YouTube only unless Jabran asked for a TikTok cut
CUTS = (Y,) if YT_ONLY else (Y, TK)
FILE = re.sub(r'[<>:"/\\|?*]', '', NAME)
# CPAK_SCRIPT=<path> builds from another copy of the script (e.g. a snapshot, when the script changed after vo); default: the series script
_SF = pathlib.Path(os.environ.get('CPAK_SCRIPT') or K.parent / f'copilot-agents-scripts/part-{N:02}.md')
if not _SF.exists(): raise SystemExit(f'part {N}: no script yet ({_SF}); nothing to build')
MD = _SF.read_text(encoding='utf-8')


# ---------- the script's '## Full code' section (tk.py's fence-aware parser, copied): its files can hold '## ' lines
def _fullcode_span(md):
    m = re.search(r'^## Full code\b.*$', md, re.M | re.I)
    if not m: return None
    pos = m.end(); fence = False
    for line in re.finditer(r'^.*$', md[pos:], re.M):
        s = line.group(0)
        if s.lstrip().startswith('```'): fence = not fence
        elif not fence and s.startswith('## '): return m.start(), pos + line.start()
    return m.start(), len(md)


def full_code(md):
    """(note, [(heading, code)]): the section's first paragraph, then each '### heading' and its fenced block."""
    sp = _fullcode_span(md)
    if not sp: return '', []
    out = []; h = None; buf = None; note = []
    for s in md[sp[0]:sp[1]].splitlines()[1:]:
        if buf is not None:
            if s.strip().startswith('```'):
                if h is None: raise SystemExit('a code block in "## Full code" has no ### heading before it')
                out.append((h, '\n'.join(buf).rstrip('\n'))); buf = None; h = None
            else: buf.append(s)
        elif s.startswith('### '): h = s[4:].strip().rstrip(':')
        elif s.strip().startswith('```'): buf = []
        elif not out and h is None and s.strip(): note.append(s.strip())
        # this kit has no place for other prose in Full code: stop rather than drop it silently (2026-11-05)
        elif s.strip(): raise SystemExit(f'prose in "## Full code" outside the first paragraph would be dropped; put it inside a code block as a comment: {s.strip()[:60]}')
    if buf is not None: raise SystemExit('unclosed ``` in "## Full code"')
    return ' '.join(note), out


NOTE_CODE, CODE = full_code(MD)
sp = _fullcode_span(MD); md = MD if not sp else MD[:sp[0]] + MD[sp[1]:]   # nothing else ever sees the Full code section


def sec(h):
    m = re.search(rf'^## {h}.*?$(.*?)(?=^## |\Z)', md, re.M | re.S | re.I)
    return m.group(1).strip() if m else ''


def yt_script():
    out = []; i = 0
    for l in sec('YouTube script').splitlines():
        l = l.strip()
        if l == 'answer': out.append(['answer', '', []])
        elif re.match(r'^["“]\d\d', l):
            i += 1; out.append([f's{i}', l.strip('"“”'), []])
        elif l.startswith('- '): out[-1][2].append(l[2:].strip())
    return out


def tt_script(): return [['all', '', [l.strip()[2:] for l in sec('TikTok script').splitlines() if l.strip().startswith('- ')]]]
def run(*a, **k): return subprocess.run(a, cwd=R, check=True, **k)
def rel(p): return str(p.relative_to(R)).replace('\\', '/')
def part(): return importlib.import_module(f'p{N:02}')


def no_tiktok():
    """YouTube only (guide/openbao2-kit/build.py's, copied 2026-12-02): a guide-tiktok folder would be picked up by
    toolchain/qa.py (it checks every folder holding a meta.json) and fail it. An empty one, or one holding only meta.json,
    is removed; anything more stops the step, so nothing built is ever deleted."""
    if not YT_ONLY or not TK.exists(): return
    rest = [p.name for p in TK.iterdir() if p.name != 'meta.json']
    if rest: raise SystemExit(f'{TK} exists with {rest[:5]}: part {N} is YouTube only; move that folder out of {D} first')
    shutil.rmtree(TK); print(f'removed {rel(TK)} (only a meta.json; part {N} is YouTube only)')


def vo():
    if YT_ONLY:   # new_video.py is not called: its guide kind always makes guide-tiktok too; this is the meta.json it writes
        no_tiktok(); Y.mkdir(parents=True, exist_ok=True)
        (Y / 'meta.json').write_text(json.dumps({'kind': 'guide', 'format': '16:9', 'title': NAME, 'number': None}, indent=2) + '\n')
    else: run(sys.executable, 'toolchain/new_video.py', 'guide', NAME, '--tiktok')
    for d, s, mx in ((Y, yt_script(), 600), (TK, tt_script(), 65))[:len(CUTS)]:   # 600 s: Jabran, 2026-11-05, 'Screw the budget'; as long as it needs to be clear
        m = json.loads((d / 'meta.json').read_text()); m['max_seconds'] = mx
        (d / 'meta.json').write_text(json.dumps(m, indent=2) + '\n')
        (d / 'script.json').write_text(json.dumps(s, indent=0, ensure_ascii=False), encoding='utf-8')
        run(sys.executable, '-X', 'utf8', 'toolchain/vo_build.py', rel(d))
    for d in CUTS: written_labels(d); keep_captions(d); print(d.name, json.loads((d / 'timeline.json').read_text(encoding='utf-8'))['total'])


def written_labels(d):
    """Chapter labels in timeline.json in their written form (ac.label: "Open Scad" -> "OpenSCAD"). The script's labels are
    the spoken form; the page's chapter tag (common.js reads timeline.json's scene labels) and publish_youtube.py's Chapters
    block both read timeline.json, so it is fixed there, in place, by vo and again by page and package (for timelines made
    before 2026-11-07). Only the "label" fields change."""
    f = d / 'timeline.json'
    if not f.exists(): return
    tl = json.loads(f.read_text(encoding='utf-8')); ch = False
    for s in tl['scenes']:
        w = ac.label(s['label']) if s.get('label') else s.get('label')
        if w != s.get('label'): s['label'] = w; ch = True
    if ch: f.write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding='utf-8'); print(f'{d.name}: chapter labels set to their written form')


def keep_captions(d):
    """A part's keep-together names (pNN.CAPTION_KEEP, e.g. ['Check All']) never split across two burnt-in caption chunks
    (Part 5's viewer pass, 2026-11-11: TikTok showed "...the check called Check" / "All on the joined piece."). vo_build cuts
    each line into chunks by length alone; this moves the name's first words onto the next chunk and sets the break at the
    heard start of the name (the clip's word timestamps), then writes timeline.json's captions and captions.srt again
    (vo_build's srt format). Nothing else moves: the line's first start and last end, the other chunks, the audio. A part
    without CAPTION_KEEP is left alone. Runs after vo and before page and package; idempotent."""
    keep = list(getattr(part(), 'CAPTION_KEEP', ()))
    f = d / 'timeline.json'
    if not keep or not f.exists(): return
    if str(R / 'toolchain') not in sys.path: sys.path.insert(0, str(R / 'toolchain'))
    import vo_build
    sp = json.loads((R / 'config.json').read_text(encoding='utf-8')).get('caption_spellings', {})
    limit = vo_build.CAPTION_CHARS[json.loads((d / 'meta.json').read_text(encoding='utf-8'))['format']]
    tl = json.loads(f.read_text(encoding='utf-8')); caps = tl['captions']; k = 0; moved = []
    for bt in (bt for s in tl['scenes'] for bt in s['beats']):
        want = ' '.join(vo_build.written(bt['text'], sp).split()); grp = []
        while k < len(caps) and ' '.join(c['text'] for c in grp) != want:
            grp.append(caps[k]); k += 1
        if ' '.join(c['text'] for c in grp) != want: raise SystemExit(f'{d.name}: captions do not match the line {bt["text"]!r}')
        for a, b in zip(grp, grp[1:]):
            for name in keep:
                w = name.split()
                for j in range(1, len(w)):
                    aw, bw = a['text'].split(), b['text'].split()
                    if aw[-j:] != w[:j] or bw[:len(w) - j] != w[j:] or len(aw) == j: continue
                    na, nb = ' '.join(aw[:-j]), ' '.join(w[:j] + bw)
                    if len(nb) > limit: raise SystemExit(f'{d.name}: keeping {name!r} together makes {nb!r} longer than {limit}')
                    ph = ' '.join(nb.split()[:len(w) + 1])   # the name and the word after it, as heard in this line
                    nth = (' '.join(c['text'] for c in grp[:grp.index(a)]) + ' ' + na + ' ' + ph).lower().count(ph.lower())
                    t = round(bt['start'] + ac.find_phrase(bt['text'], ph, nth), 3)
                    if not a['start'] < t < b['end']: raise SystemExit(f'{d.name}: {name!r} heard at {t}, outside {a["start"]}-{b["end"]}')
                    moved.append(f'{a["text"]!r} / {b["text"]!r} -> {na!r} / {nb!r} at {t}')
                    a['text'], b['text'], a['end'], b['start'] = na, nb, t, t
    if not moved: return
    f.write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding='utf-8')
    (d / 'captions.srt').write_text(''.join(f"{i}\n{vo_build.srt_time(c['start'])} --> {vo_build.srt_time(c['end'])}\n{c['text']}\n\n"
                                            for i, c in enumerate(caps, 1)), encoding='utf-8')
    for m in moved: print(f'{d.name}: caption kept together: {m}')


def stills(d):
    """One time per board, half a second before it ends (everything spoken by then), plus each scene's end."""
    html = (d / 'scenes.html').read_text(encoding='utf-8'); tl = json.loads((d / 'timeline.json').read_text(encoding='utf-8'))
    t = set()
    for s in tl['scenes']:
        z = s['beats'][-1]; t.add(round(z['start'] + z['dur'] - .5, 1))
    for a, b in re.findall(r'data-bd="([-\d.]+) ([-\d.]+)"', html):
        if float(b) < 9000: t.add(round(float(b) - .5, 1))
    return sorted(t)


def page():
    p = part(); sh = K / 'sheets'; sh.mkdir(exist_ok=True); no_tiktok()
    for d in CUTS: written_labels(d); keep_captions(d)
    for d, fn in ((Y, p.youtube),) if YT_ONLY else ((Y, p.youtube), (TK, p.tiktok)):
        shutil.copy(K / 'extra.js', d / 'extra.js')   # this kit's engine: the 3D one plus data-dim
        (d / 'scenes.html').write_text(kit.STYLE + ac.STYLE_AC + fn(kit.V(d)), encoding='utf-8')   # STYLE_AC: the thumbnail vivid crimson and its glow
        run(sys.executable, 'toolchain/page.py', rel(d))
        for f in d.glob('still_*'): f.unlink()
        run('node', 'toolchain/capture.mjs', rel(d), 'x.mp4', '1.0', ','.join(map(str, stills(d))), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        fs = sorted(d.glob('still_*.jpg'), key=lambda f: float(re.search(r'still_([\d.]+)\.jpg', f.name).group(1)))
        td = pathlib.Path(tempfile.mkdtemp())
        for i, f in enumerate(fs): shutil.copy(f, td / f'{i:03}.jpg')
        w, c = (640, 3) if d is Y else (300, 6)
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(td / '%03d.jpg'), '-vf', f'scale={w}:-1,tile={c}x{(len(fs) + c - 1) // c}', '-frames:v', '1', str(sh / f'p{N:02}-{d.name}.jpg')], check=True)
        shutil.rmtree(td)
        for f in fs: f.unlink()
        print(d.name, len(fs), 'boards ->', sh / f'p{N:02}-{d.name}.jpg')
    check()


def check():
    """check.py on the built pages; stops the step on FAIL (brought from the Blender MCP kit, 2026-11-11)."""
    import check as C
    p = part(); desc, _ = describe(p, chapters())
    full = list_('Prompts to copy') + [x for _, x in CODE]
    if not C.main(p, D, MD, len(desc.encode('utf-8')) + chapter_bytes(), full): raise SystemExit(f'part {N}: check.py FAIL')


def list_(h): return [re.sub(r'^(\d+\.|-)\s+', '', l.strip()) for l in sec(h).splitlines() if re.match(r'^(\d+\.|-)\s', l.strip())]
URL = re.compile(r'https?://[^\s,;)`"\']+')
def clean(u): return u.rstrip('.:')


def source_links(full=False):
    """One '- name: URL' line per Sources bullet (its first URL), minus URLs already in Learn more or Free resources.
    full=True keeps those too: SOURCES.md on GitHub is the complete list, since the description only links to it."""
    seen = set() if full else {clean(u) for h in ('Learn more', 'Free resources') for u in URL.findall(sec(h))}; out = []
    for l in sec('Sources').splitlines():
        if not l.startswith('- '): continue
        m = URL.search(l)
        if not m: continue
        u = clean(m.group(0))
        if u in seen: continue
        seen.add(u); nm = re.sub(r'\s*\((WebFetch|curl)[^)]*\)', '', l[2:m.start()]).strip(' ,:')
        out.append(f'- {nm}: {u}' if nm else f'- {u}')
    return out


def used_images():
    """The image files parts/pNN.py refers to ('pNN/file.png' string literals), so SOURCES.md and the credit lines list only
    the images the boards show (2026-11-07: Part 1's credits block also holds a file no board uses). None when there is no
    pNN.py yet or it names no image file; then every image in the part's credits block counts."""
    f = K / 'parts' / f'p{N:02}.py'
    if not f.exists(): return None
    refs = set(re.findall(rf"""['"](p{N:02}/[^'"]+?\.(?:png|jpe?g|webp|gif|mp4))['"]""", f.read_text(encoding='utf-8'), re.I))
    return refs or None


def image_credits():
    """This part's images (guide/copilot-agents-images/pNN/ in CREDITS.md) that its boards use: [(file, licence, repo, url)]."""
    u = used_images()
    return [(f, *c) for f, c in ac.credits().items() if f.startswith(f'p{N:02}/') and (u is None or f in u)]


def by(f):
    """' by <author>' when CREDITS.md names the image's author (CC BY-SA needs it), else ''."""
    a = ac.authors().get(f); return f' by {a}' if a else ''


def image_line():
    """One credit line for the description: each repo or site this part's images come from, with its licence and, where
    CREDITS.md has them, the authors, e.g. 'Images: Wikimedia Commons (CC0, by Mimarx and Tp42; CC BY-SA 4.0, by S-Themis)'."""
    ic = image_credits()
    if not ic: return ''
    au = ac.authors(); out = []
    for r in sorted({r for _, _, r, _ in ic}):
        parts = []
        for lic in sorted({lic for _, lic, r_, _ in ic if r_ == r}):
            names = sorted({au[f] for f, l_, r_, _ in ic if r_ == r and l_ == lic and f in au})
            parts.append(lic + (', by ' + ' and '.join(names) if names else ''))
        out.append(f'{r} ({"; ".join(parts)})')
    owners = sorted({r.split('/')[0] for _, _, r, _ in ic if '/' in r})   # e.g. ', github.com/BelfrySCAD'
    return 'Images: ' + ' and '.join(out) + ''.join(f', github.com/{o}' for o in owners)


def build_prompt():
    """The script's '## Claude build prompt' section, its lines kept (numbered steps stay readable), or '' when it has none yet."""
    return '\n'.join(l.strip() for l in sec('Claude build prompt').splitlines() if l.strip())


def said_linked():
    """True when the narration says the build prompt is "linked in the description": the script writer sent it to GitHub."""
    return any('linked in the description' in l for s in yt_script() + ([] if YT_ONLY else tt_script()) for l in s[2])


GH_LINK = f'{GITHUB_BASE}/part-{N:02}/BUILD-PROMPT.md'
GH_SOURCES = f'{GITHUB_BASE}/part-{N:02}/SOURCES.md'
GH_CODE = f'{GITHUB_BASE}/part-{N:02}/CODE.md'
# neutral; a part may set its own CODE_NOTE in pNN.py (e.g. "written from Microsoft Learn's training module; ...")
CODE_NOTE = "written from Microsoft's official docs, not run; read every line before you use it, and try it with test data first"
WARN = ''
AFFIL = 'Not affiliated with Microsoft.'   # the description footer (setup brief, 2026-12-03); a part may set its own AFFIL in pNN.py (e.g. adding Anthropic or OpenAI where it names them)
TRADEMARK = 'Microsoft, Microsoft 365, Copilot, SharePoint and Teams are trademarks of the Microsoft group of companies.'   # setup brief 2026-12-03: every description, right after AFFIL
# Emptied at setup (2026-12-03 brief): this is not a Claude series. RULEBOOK Generation 4 rule 3 still holds: a disclosure, if
# one is ever wanted, goes in the description only (this dict's line), never spoken or on a board. To restore it:
# {n: "Disclosure: this channel's videos are made with Claude's help." for n in (1, 2, 3)}
DISCLOSE = {}   # RULEBOOK Gen 4 rule 3: description only, never spoken
# The links block (setup brief, 2026-12-03): the related series' playlists, each id confirmed against index.json's
# guide_playlist on 2026-12-03. A part may set its own LINKS in pNN.py (a list of (name, playlist id); () drops the block).
LINKS = [('Microsoft Copilot', 'PLV4e8wxqvdpA'), ('Agentic AI', 'PLNh8iZuV9vMk'), ('Build AI Agents', 'PLOUgOGy8Z9Do'),
         ('Azure AI Foundry', 'PLUfXNW2JBRVM')]


def links_block(p):
    ln = getattr(p, 'LINKS', LINKS)
    return (['More series on this channel:'] + [f'- {n}: https://www.youtube.com/playlist?list={i}' for n, i in ln]) if ln else []


def public(x):
    """A description line with no repo-internal paths: a viewer can't open "guide/ai-cad-images/CREDITS.md" (flagged in
    Part 2's and Part 3's final viewer passes, 2026-11-06), so that clause points at the public Sources file instead."""
    return re.sub(r'credits in guide/[\w./-]*CREDITS\.md', 'credited in the Sources file linked below', x)


def compose(p, chapters, bp_route, sources=True, code=True):
    """The description text, unchecked. bp_route: 'description' (the prompt inline), 'github' (the link line) or 'none'."""
    ds = [p.FIRST, '', 'In this video:'] + [f'- {c}' for c in chapters]
    ds += ['', 'Prompts to copy:'] + [f'{i + 1}. {x}' for i, x in enumerate(list_('Prompts to copy'))]
    if bp_route == 'description': ds += ['', 'Claude build prompt:', build_prompt()]
    elif bp_route == 'github': ds += ['', f'Full Claude build prompt: {GH_LINK}']
    cn = getattr(p, 'CODE_NOTE', CODE_NOTE)
    if CODE and not code: ds += ['', f'Full code ({cn}): {GH_CODE}']
    elif CODE:
        ds += ['', f'Full code ({cn}):']
        for h, x in CODE: ds += ['', f'{h}:', x]
    ds += ['', 'Learn more:'] + [f'- {x}' for x in list_('Learn more')] + ['', 'Free resources:'] + [f'- {public(x)}' for x in list_('Free resources')]
    lb = links_block(p)
    if lb: ds += [''] + lb
    # One link: the full Sources list is on GitHub (Jabran, 2026-11-04)
    if sources and source_links(): ds += ['', f'Sources: {GH_SOURCES}']
    il = getattr(p, 'IMAGES', None) or image_line()   # CREDITS.md asks for the repo and licence in each description that uses them
    ds += ([''] + [il] if il else []) + ['', f'Facts checked {p.CHECKED} from {p.FROM}. Versions and models change, so check the official pages.']
    ds += list(getattr(p, 'NOTES', ())) + ([DISCLOSE[N]] if N in DISCLOSE else [])
    ds += ['Options to consider, not an endorsement.', getattr(p, 'AFFIL', AFFIL), TRADEMARK, 'Narration: AI voice.', 'Like and subscribe for more on AI tools.',   # pNN.AFFIL may name any other company the part names
           "© The AI Toolbox. Prompts in the GitHub folder are free to use (MIT licence); please don't re-upload this video.", p.HASH]   # RULEBOOK §9 rights line (2026-11-13)
    return '\n'.join(ds)


def chapter_bytes():
    """Bytes publish_youtube.py adds to the description (a blank line plus its Chapters block) before checking 5,000 bytes.
    The check here must count them too (Shopify Part 11, 2026-11-04: 4,881 bytes here, 5,239 at publish). 0 before vo."""
    f = Y / 'timeline.json'
    if not f.exists(): return 0
    sys.path.insert(0, str(R)); import publish_youtube as PY
    tl = json.loads(f.read_text(encoding='utf-8'))
    for s in tl['scenes']:
        if s.get('label'): s['label'] = ac.label(s['label'])   # counted as published (package writes them back); desc writes nothing
    c = PY.chapters(tl)
    return len(('\n\n' + c).encode('utf-8')) if c else 0


def fits(d): return len(d) <= LIMIT and len(d.encode('utf-8')) + chapter_bytes() <= BYTES


def describe(p, chapters):
    """(description, where the build prompt went: 'description', 'github' or 'none'). Raises on < > or over the limits.
    The build prompt goes on GitHub (the link line) when BUILD-PROMPT.md exists, the section opens with 'Full Claude build
    prompt' or the narration says "linked in the description". Otherwise it goes inline when the whole description still
    fits and the prompt has no < or >, else on GitHub with WARN set."""
    global WARN
    bp = build_prompt(); where = 'none'; WARN = ''
    if bp:
        if (GH_DIR / f'part-{N:02}' / 'BUILD-PROMPT.md').exists() or bp.startswith('Full Claude build prompt') or said_linked(): where = 'github'
        elif '<' not in bp and '>' not in bp and fits(compose(p, chapters, 'description')): where = 'description'
        else: where, WARN = 'github', 'the narration says the prompt is "in the description", but it has to be linked'
    desc = compose(p, chapters, where)
    # the code then lives only in CODE.md on GitHub: when it doesn't fit, or (added 2026-11-16 for this series' Python, e.g.
    # the docs' "def get_weather(city: str) -> str:") when it has < or >, which YouTube rejects in a description
    if CODE and (not fits(desc) or any('<' in x or '>' in x for _, x in CODE)): desc = compose(p, chapters, where, code=False)
    bad = [l for l in desc.splitlines() if '<' in l or '>' in l]
    if bad: raise SystemExit(f'description has < or >, which YouTube rejects: {bad}')
    if len(desc) > LIMIT: raise SystemExit(f'description is {len(desc)} characters, over {LIMIT:,}')
    if len(desc.encode('utf-8')) + chapter_bytes() > BYTES:
        raise SystemExit(f'description is {len(desc.encode("utf-8"))} bytes plus {chapter_bytes()} of chapters, over {BYTES:,} (publish_youtube.py adds the chapters)')
    return desc, where


def write_build_prompt():
    """guide/copilot-agents-github/part-NN/BUILD-PROMPT.md. Never overwrites: the script writers keep fuller versions there
    (what it builds, what you need, safety), so an existing file always wins."""
    f = GH_DIR / f'part-{N:02}' / 'BUILD-PROMPT.md'
    if f.exists(): return f'{f} (kept, already there)'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(f'# Claude build prompt: {ac.SERIES[N - 1]}\n\nPart {N} of the Copilot Agents series. Copy everything below the line into Claude Code.\n'
                 f'What it builds follows each tool\'s official docs. Try it in a scratch folder first, and read every file it writes '
                 f'before you use it; it asks before it writes anything.\n\n---\n\n{build_prompt()}\n', encoding='utf-8')
    return f


def write_repo_files():
    """SOURCES.md (the full list the description links to, plus the image credits) and CODE.md (the description's code) in
    this part's GitHub folder. Both are rewritten from the script each time, unlike BUILD-PROMPT.md."""
    f = GH_DIR / f'part-{N:02}'; f.mkdir(parents=True, exist_ok=True)
    imgs = ''.join(f'- {pathlib.PurePath(n).name}: {u} ({lic}, {r}{by(n)})\n' for n, lic, r, u in image_credits())
    (f / 'SOURCES.md').write_text(f'# Sources: {ac.SERIES[N - 1]}\n\nPart {N} of the Copilot Agents series.\n\n' + '\n'.join(source_links(full=True)) + '\n'
                                  + (f'\n## Images\n\n{imgs}' if imgs else ''), encoding='utf-8')
    if CODE: (f / 'CODE.md').write_text(f'# Full code: {ac.SERIES[N - 1]}\n\n{NOTE_CODE}\n' + ''.join(f'\n### {h}\n```\n{x}\n```\n' for h, x in CODE), encoding='utf-8')
    return f


def chapters():
    return [ac.label(s[1].split('  ', 1)[-1]) for s in yt_script() if s[1]]   # the labels timeline.json carries, in their written form


def package():
    no_tiktok()
    for d in CUTS: written_labels(d); keep_captions(d)   # publish_youtube.py builds the Chapters block from timeline.json
    p = part(); desc, where = describe(p, chapters())
    th = THUMBS / f'{N:02}.jpg'
    if not th.exists(): raise SystemExit(f'no thumbnail {th}: run python -X utf8 guide/creator-series-kit/thumbs2.py copilot-agents {N}')
    if where == 'github': print('BUILD-PROMPT.md:', write_build_prompt())
    print('repo files:', write_repo_files())
    if WARN: print('WARNING:', WARN)
    u = {'video': f'renders/{FILE} (YouTube).mp4', 'title': p.TITLE, 'description': desc, 'tags': p.TAGS, 'thumbnail': 'thumb.jpg'}
    (Y / 'upload.json').write_text(json.dumps(u, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    shutil.copy(th, Y / 'thumb.jpg')
    # sources.md also holds the prompts, the build prompt (or its link), the code and the image credits:
    # qa.py wants every number in the description there
    code = ''.join(f'\n### {h}\n```\n{x}\n```\n' for h, x in CODE)
    bp = f'\n## Claude build prompt\n{build_prompt() if where == "description" else GH_LINK if where == "github" else "(none in the script)"}\n'
    imgs = ''.join(f'- {n}: {u_} ({lic}, {r}{by(n)})\n' for n, lic, r, u_ in image_credits())
    end = md.index('## Listen for') if '## Listen for' in md else len(md)
    (D / 'sources.md').write_text(f'# {NAME}: sources\n\nNo logos (no Microsoft, Microsoft 365, Copilot, SharePoint, Teams, Outlook, Azure or GitHub logo is shown; logos are cropped out of any screenshots). Images, if any, are screenshots from the tools\' official docs or the repos\' READMEs, licensed for reuse, '
                                  'credited below with their licence. Everything else on screen is text, tool names or a labelled illustration. '
                                  'No individuals are named.\n\n'
                                  + md[md.index('## Sources'):end] + '\n## Learn more\n' + sec('Learn more')
                                  + '\n\n## Free resources\n' + sec('Free resources') + '\n\n## Prompts to copy\n' + sec('Prompts to copy') + '\n' + bp
                                  + '\n## More series\n' + '\n'.join(links_block(p)) + '\n'
                                  + f'\n## Images\n{getattr(p, "IMAGES", None) or image_line()}\n{imgs}'
                                  + f'\n## Full code\n{NOTE_CODE}\n{code}', encoding='utf-8')
    print('package: upload.json', len(desc), 'characters; build prompt:', where)


def desc_only():
    """Print the description and its size, or, when it doesn't fit, a one-line breakdown instead of stopping.
    Uses parts/pNN.py when it exists, else stand-ins (marked as an estimate)."""
    try: p, est = part(), ''
    except ModuleNotFoundError:
        class p: pass
        p.FIRST = 'x' * 300; p.FROM = 'x' * 75; p.CHECKED = ac.CHECKED; p.HASH = '#CopilotAgents #Microsoft365 #AIAgents'; p.NOTES = ()
        est = ' (estimate: no pNN.py yet, so a stand-in first line, FROM and hashtags)'
    try:
        desc, where = describe(p, chapters())
    except SystemExit as e:
        r = 'github' if build_prompt() else 'none'; d = compose(p, chapters(), r); sl = source_links()
        print(f'part {N}: DOES NOT FIT: {len(d)} characters with the build prompt {"as a GitHub link" if r == "github" else "absent from the script"}, '
              f'{len(d) - LIMIT} over {LIMIT:,}. [{e}]{est}')
        return
    if where == 'github':
        f = GH_DIR / f'part-{N:02}' / 'BUILD-PROMPT.md'; print('BUILD-PROMPT.md:', f if f.exists() else f'{f} missing; package writes it')
    if '-q' not in sys.argv: print(desc, '\n')
    print(f'part {N}: {len(desc)} characters, {len(desc.encode("utf-8"))} bytes; build prompt: {where}{est}' + (f'. WARNING: {WARN}' if WARN else ''))


def render():
    if os.environ.get('RENDER_QUEUE') != '1':   # 2026-11-06: Part 6 rendered before Part 5; renders go through the queue, in order
        sys.exit(f'render only through the queue: python -X utf8 toolchain/render_queue.py {pathlib.Path(__file__).parent.name[:-4]} {N}')
    package()
    run('node', 'toolchain/capture.mjs', rel(Y), f'renders/{FILE} (YouTube).mp4', '1.0', stdout=subprocess.DEVNULL)
    if not YT_ONLY: run('node', 'toolchain/capture.mjs', rel(TK), f'renders/{FILE} (TikTok).mp4', '1.0', stdout=subprocess.DEVNULL)
    qa()


def qa():   # package and QA again without re-rendering
    package()
    r = subprocess.run([sys.executable, 'toolchain/qa.py', rel(D)], cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.stdout[-900:], r.stderr[-300:])
    if 'QA PASSED' in r.stdout and E['guide'] in ('new', 'redo'):
        with index_lock(): mark()


def index_lock():   # only the index.json write takes turns, so several renders can run at once
    import contextlib, time
    lk = R / '.index.lock'
    @contextlib.contextmanager
    def cm():
        for _ in range(600):
            try: os.mkdir(lk); break
            except FileExistsError: time.sleep(.5)
        else: raise SystemExit('index.json lock held for 5 minutes')
        try: yield
        finally: os.rmdir(lk)
    return cm()


def mark():
    """Flip this entry's "guide": "new" to "render check" (not "rendered": with production.autonomous on, "rendered" opens
    publish_youtube.py's gate, and these need Jabran's render check first, 2026-11-04) in place, byte for byte, so the file
    keeps its line endings and everything else."""
    b = (R / 'index.json').read_bytes(); i = b.index(f'"name": "{NAME}"'.encode()); j, o = min((b.find(x, i), x) for x in (b'"guide": "new"', b'"guide": "redo"') if b.find(x, i) >= 0); assert j - i < 300
    (R / 'index.json').write_bytes(b[:j] + b'"guide": "render check"' + b[j + len(o):]); json.loads((R / 'index.json').read_text(encoding='utf-8')); print('index: render check')


if __name__ == '__main__':
    {'vo': vo, 'page': page, 'check': check, 'render': render, 'package': package, 'qa': qa, 'desc': desc_only}[step]()
