# Critic brief (every series, from 2026-11-05)

Jabran, 2026-11-05: "Fix the agent that's been reviewing, doing a terrible job!" The old critics checked facts and code carefully, but never how a script sounds or what it assumes the viewer knows. This brief fixes the order: **the voice comes first.** A part that fails it fails, however good its facts are.

Every critic gets this file plus the parts to review. The lead adds only the series, the part numbers and the file paths.

## Read first
- `CLAUDE.md`
- `guide/creator-series-kit/HUMAN-VOICE.md`: the voice rules and the read-aloud test
- `guide/creator-series-kit/VOICE-SAMPLE-openhab-03.md`: the approved voice. Hold every part to this level.
- `guide/creator-series-kit/WATCH-THE-BEST.md`
- the series plan (titles are fixed)
- for each part: the script, its fact sheet (including "What the top videos do", "How they talk" and "SEO for our part"), and `github/part-0N/BUILD-PROMPT.md` (and CODE.md)

## Check in this order

### 1. Voice: the read-aloud test (a no on any question fails the part)
Read every spoken line aloud in your head, as the viewer hears it.
00. **No LLM sentences, and the reference test.** Scan every spoken line against the "No LLM sentences" list in HUMAN-VOICE.md; any hit fails the line. Then read the reference video's transcript (the fact sheet names the top videos; transcripts via yt-dlp --write-auto-subs) and put its opening next to ours: if a viewer could tell which was written by a machine, fail the opening and rewrite it in the reference's shape, never its words.
0. **Flow, measured.** Count the words of every spoken line. Average at least 20; no two lines in a row under 12 (ending lines excepted); the opening 3–4 lines run on as one passage with no hard stop. Fail on any of these, and rewrite the lines into passages. (HUMAN-VOICE.md "Flow".)
1. **Sounds like a person.** Does it sound like a friendly expert talking to one viewer, in full connected sentences with contractions ("you'll", "it's") and linking words ("so", "because", "now that")?
2. **No labels or crammed asides.** Is there no "Tip:", "Trap:", "Previous:", "Next:" or "Next level:" read aloud, and no glossary aside squeezed into a sentence ("ports, numbered doors,")?
3. **Who it's for.** Within the first 20 seconds, after the hook, does it say who it's for and what they need first?
4. **Where and what you'll see.** Does every step say where to do it and what the viewer will see when it worked?
5. **Explained.** Does every idea get its why, its what and what you'll see, rather than just being stated? Is every new term explained once, in its own sentence?
6. **Linked chapters.** Does each chapter link to the next in a sentence?
7. **Callbacks (Gen 4).** Is the opening free of "In the last video…" (half a line later is fine)? Does every part but the last end "In the next video, we'll…; it's next in the playlist" (Gen 5), and the last part "The whole series is in the playlist, in order"? The last part closes the series in a sentence.
8. **Scope.** Are there 6 chapters or fewer, with nothing crammed?
9. **Delivery.** Are the "How they talk" moves from the fact sheet actually used?
10. **TikTok** (only when the entry has `"tiktok": true`, Gen 6; otherwise there must be no TikTok script or boards). Is the TikTok cut in the same human voice, not a list?
11. **Level.** Does the script header name the level (Novice, Mid level or Expert) and the audience? Does every explanation fit that level, see the table in HUMAN-VOICE.md, neither talking down nor skipping steps? If the level is wrong for the search phrase, say so.
12. **Why first.** Does every step say why it matters to this viewer before saying what to do?
14. **Roadmap and boards.** Gen 4: does the first real step start by 15 s, with at most one sentence after the answer (the roadmap a clause in it; no roadmap board, no "who it's for", no disclosure, no recap)? Does every chapter end on a mini-hook naming the next problem, and is every chapter label the problem or step? Does the script's `## Boards` section exist, and does every heading in it say what the board is about (no label standing alone: "The short answer", "Summary", "Recap")? Does each board's text match the lines spoken over it?
    **Headings and openings.** Does the opening board show the video's question? Is every board heading a real description, with no meta label like "The short answer", "Summary" or "Recap" standing alone? Is there no filler first line ("It depends…", "Here's the short version")? This covers the fact sheet's board notes and, when builds exist, the pNN.py board text.
13. **Keeps them watching.** Does the hook answer the title and then open a loop that the video closes? Does the viewer learn what they'll get within 15 seconds? Is there a pattern interrupt about every 45 seconds? Does the script follow the structure for its video type, and does it avoid the "words we avoid" list in HUMAN-VOICE.md?

For every failure, write the line as it is and a full rewrite in the approved voice, not a note like "make it warmer".

### 2. Assumptions
List everything the script assumes the viewer already has or knows: software, accounts, a terminal, where to type, a term. Each one is either explained in the script, linked ("the link's in the description"), or cut.

### 3. Facts and fairness
- Check every spoken fact against the fact sheet and the live official source (docs, repo at the pinned version, official pricing pages). Fetch with `curl -A fix-found-research` or WebFetch.
- **No production claims:** never say a tool was used in production.
- **Fair comparisons:** state each project's claims in its own words, and say prices with the date they were checked.
- Never name another channel.

### 4. Copyable files
Viewers will run these, so check every line:
- commands, flags, paths and versions
- quoting, and `set -euo pipefail` in shell scripts
- that no secret is ever printed
- safe defaults, with test-only use stated
- that nothing is left on disk after an error

Parse every YAML, JSON and CSV file, run `bash -n` on shell scripts and `python -m py_compile` on Python. Run nothing else, unless the lead allows fake local data in the scratchpad.

### 5. Mechanics
- **TTS:** `toolchain/tts_lint.find` returns `[]`. The series' spoken spellings are used, abbreviations are dotted, and numbers are spoken.
- **Board words (2026-12-05):** run `python -X utf8 toolchain/board_terms.py <script.md>`. It flags board text a viewer pass would fail: RARE (a jargon word on a board the narration hasn't said yet), EARLY (a term the video defines shown before it's said), SPELLING (licence and license both on boards, outside quotes), PARTREF ("Part 5" without its series). Settle every flag: say or explain the word, take it off the board, or write one line in the REVIEW saying why it stands (a verbatim quote whose word is explained by its tag, for example). Copilot Agents Parts 1–2 failed their viewer passes 8 times on board text, at a full viewer run plus a fix agent each; this catches about half of that kind at the script stage. It can't judge whether a spoken word was explained well; you still do.
- **Captions:** preview each line with `toolchain/vo_build.written`. No abbreviation sits mid-line just before a new sentence, and no command word starts a caption with a capital letter.
- **Length (Gen 4, RULEBOOK 7):** as long as the topic needs, usually 5–9 minutes (about 900–1,650 words); never padded, never clipped. Fix videos stay short. A part over 10 minutes is split into two. TikTok, when asked for, about 60 seconds.
- **Hook:** the first sentence answers the title, in about 22 words.
- **Endings (2026-11-14):** the question, "Tell us in the comments." and "And for more on A.I. tools, like and subscribe." come mid-video, right after the main result; the end is bonus tip → build-prompt line → next-video sentence as the last line; fail any wrap-up in the last 20 seconds.
- **Description:** no `<` or `>` from Learn more down.
- **SEO block:** 15–20 tags, all true of the video, with no channel or person names, and only letters, digits, spaces, hyphens and apostrophes.

## Write and apply
- **Review file:** write `REVIEW-part-0N.md`. Open with a one-line verdict, then a table of the 13 voice questions (yes or no, each with the failing line if no). After that, the assumptions list, then numbered exact replacements (`Replace "…" with "…"`), ranked voice first, then safety, facts and mechanics.
- **Apply:** make every replacement in the script, fact sheet, BUILD-PROMPT.md and CODE.md, keeping BUILD-PROMPT.md identical to the script's build-prompt section.
- **Re-check:** run the read-aloud test again on the result.
- **Don't touch:** config.json (list any caption keys needed instead), kits, renders, git, uploads and browser tools.
- **Small edits:** use several small edits, never one giant one, because agents have stalled.

## Report, per part
- the verdict
- the voice-test table, before and after
- the assumptions fixed
- bugs found in the copyable files
- other top issues
- caption keys needed
- anything you couldn't verify
