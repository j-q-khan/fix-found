# Brief: rewrite the narration in a human voice (2026-11-05)

Jabran approved the new voice: "Yes, we don't have a choice". It applies to Vikunja, OpenBao and openHAB before any of them is posted.

## Read first
- `CLAUDE.md`
- `guide/creator-series-kit/HUMAN-VOICE.md`: the rules and the read-aloud test. Follow all of it.
- `guide/creator-series-kit/VOICE-SAMPLE-openhab-03.md`: the approved example, at the level of warmth and explanation Jabran said yes to.
- `guide/creator-series-kit/WATCH-THE-BEST.md`
- Your series plan (titles are fixed) and `guide/vikunja-kit/SCRIPT-BRIEF.md`, for the script format (format v2).

## For each part you own
1. **Learn how the top videos talk.** The fact sheet already lists the top videos (URLs, under "What the top videos do"). Fetch their transcripts only, with no frames needed:
   - `yt-dlp --skip-download --write-auto-subs --sub-langs en --sub-format vtt -o <scratch>/%(id)s <url>`, or the watch skill with `--max-frames 5`.
   - Write `### How they talk` in the fact sheet: 3–5 delivery moves, as HUMAN-VOICE.md describes, with a short paraphrase of each. No quoted sentences.
2. **Rewrite the YouTube narration** (and the TikTok narration only when the entry has `"tiktok": true`, Gen 6) to HUMAN-VOICE.md:
   - At most 6 chapters, each explained properly in passages (HUMAN-VOICE "Flow"); moved detail goes into Full code or a checklist, never crammed into a line.
   - **Opening:** the hook answers the title. Then one mention of the files and the free prompt. Then the series callback, except in Part 1. Then who it's for and what they need first.
   - **Ending:** RULEBOOK 5 Ending (2026-11-14): question, "Tell us in the comments." and like-and-subscribe mid-video after the main result; the end is bonus tip, build-prompt line, then the next-part sentence last (the last part ends on the playlist or the most related video).
   - **TikTok (only when asked for):** the same voice in about 110–140 words: hook, two or three explained points, where to get the files, then like and subscribe.
3. **Keep every fact,** at least every one still spoken, along with its source. Keep the Full code, the build prompt and the Sources. Change those only where the narration now names a file differently, and keep `BUILD-PROMPT.md` identical to the script's build-prompt section.
4. **Rules that still apply:**
   - No word cap any more (Jabran, 2026-11-05: "Screw the budget"); the kit allows 600 s. Write in passages (HUMAN-VOICE "Flow").
   - `toolchain/tts_lint.find` returns `[]` on every spoken line and label. It now also checks inside hyphenated words.
   - Dotted abbreviations (A.P.I.) and the series' spoken spellings ("Vai-koon-jahh", "To-do-ist", "Open Bough", "bough", "Infizzical", "Open Hab", "Open Habian").
   - No abbreviation in the middle of a line just before a new sentence, because captions lose that full stop.
   - Speak numbers.
   - No `<` or `>` from Learn more down.
   - Never name another channel.
5. **Preview new captions.** Run every new spoken command or number through `toolchain/vo_build.written` with config.json's caption_spellings, and list any keys still needed. Don't edit config.json.
6. **Run the read-aloud test** (HUMAN-VOICE.md) on each part yourself before reporting. Fix anything that fails.

## Files and limits
- Own only your parts' script, fact sheet and `github/part-0N/BUILD-PROMPT.md` (and CODE.md where it mirrors Full code).
- No kits, boards, renders, config.json, index.json, git, uploads or browser tools.
- Delete downloaded subtitle files after use.
- Work in small edits. Rewrite one part's YouTube section in a few Edit calls, never a single giant one, because agents have stalled.

## Report, per part
- chapter list
- YouTube word count (and TikTok's, when there is one)
- the first 3 sentences
- the series callback lines
- the "How they talk" moves you used
- any caption keys needed
- your read-aloud test result
