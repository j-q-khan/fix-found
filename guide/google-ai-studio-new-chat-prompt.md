# New chat: a Google AI Studio guide series (prompt written 2026-11-13)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).



Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **Google AI Studio**: Google's own web tool for trying Gemini models, getting an A.P.I. key, making images with Nano Banana, video with Veo, and building small apps, with what's free, what costs money, and how it differs from the Gemini app. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

## Read first, before anything else
1. `CLAUDE.md`
2. `guide/creator-series-kit/RULEBOOK.md` and every file it names, especially:
   - `PIPELINE.md`
   - `VIEWER-PASS.md`, above all its section "Timing is judged strictly BEFORE the render"
   - `HUMAN-VOICE.md`, including its **Comparison** structure for any "vs" part
   - `IMAGES-AND-CODE.md`
   - `COLOUR-RULES.md`: only its "Hues in use" table, when you pick the series colour (it's 50,000 words; never the whole file)
   - `READING-LISTS.md`: what each agent reads. Every agent brief starts "Read the <role> list in guide/creator-series-kit/READING-LISTS.md, and only that."
3. `.claude/skills/guide-video/SKILL.md`. It's the only way a guide part gets made: a pre-series checklist, then the gated steps.
4. Your memory index, `MEMORY.md`. These notes matter most:
   - `token-budget`, `process-must-save-tokens`
   - `pipeline-gates`, `human-voice`, `listen-check`, `explain-for-beginners`
   - `images-and-code`, `screenshots-docs-only`
   - `youtube-calls-minimal`, `taskstop-orphans`, `agent-labels`
   - `reupload-protection`, `search-intent-pathways`, `series-playlists`, `synthetic-label-off`
   - `ai-coding-agents-series`, `ai-coding-agents-pronunciation`
5. Your model is **AI Coding Agents**, 6 parts made 2026-11-12. It's the newest kit and process, and its Part 1 covered Google's Gemini C.L.I. and Antigravity. Read:
   - `guide/ai-coding-agents-plan.md` and `guide/ai-coding-agents-facts.md` (how a plan and a dated fact sheet look; its Google facts are a starting point, re-checked)
   - `guide/creator-series-kit/WRITER-BRIEF-aicodingagents.md`
   - the kit `guide/ai-coding-agents-kit/`: its README, `BUILDER-LESSONS.md`, `check.py` (the timing checker) and `parts/p01.py`
   - the scripts and reviews in `guide/ai-coding-agents-scripts/`, above all Part 2 (Gemini vs Antigravity)
   - every viewer and final-pass report in `guide/ai-coding-agents-kit/sheets/`. They list every failure so far, so you don't repeat them.

   **Don't repeat what exists.** AI Coding Agents covers the Gemini C.L.I. and Antigravity; the AI Short Film series may cover Veo. Check `index.json` and those plans, and link to them instead of remaking them.

   **Links:** link AI Coding Agents, AI Short Film, Claude Code vs and MCP Servers wherever they fit. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-13)
- **"google ai studio" scored 250**, second of 28 topics checked that day (Blender MCP was 186). "nano banana" alone scored 199.
- **Per-title phrases (exact):**

  | Phrase | Score | Status |
  |---|---|---|
  | google ai studio vs gemini | 115 | good |
  | google ai studio free | 114 | good |
  | google ai studio api key | 99 | good |
  | google ai studio tutorial | 96 | good |
  | google ai studio nano banana | 83 | borderline; check "nano banana" phrasings (the parent scored 199) |
  | google ai studio veo 3 | 67 | borderline; check "veo 3" phrasings |
  | google ai studio build app | 66 | borderline; check "vibe coding", "build mode" or whatever the docs call it |

- **Not checked yet:** "nano banana tutorial", "nano banana pro", "how to use nano banana", "veo 3 free", "veo 3 tutorial", "gemini api key free", "google ai studio app builder", "google ai studio vibe coding", "google ai studio limits".
- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Drop any title whose phrase is weak: I approved Claude Skills "as long as heavy search volume exists", and two weak titles were cut (scores 60 and 51).

## What to do, in order
1. **Plan.** Write `guide/google-ai-studio-plan.md` and `guide/google-ai-studio-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrases and the unchecked ones.
   - **Propose 5–7 search-intent titles,** one per part, beginner to advanced. Give each its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **A likely shape, which you should re-check:**
     - Google AI Studio tutorial: what it is and a first prompt (Novice)
     - Is Google AI Studio free? Limits, what costs money, and your data (Novice)
     - Google AI Studio vs the Gemini app: which one do you need? (Novice)
     - Get a Gemini A.P.I. key and keep it safe (Novice to mid level)
     - Nano Banana in Google AI Studio: make and edit images (Novice)
     - Veo video, or build an app, whichever phrase scores better (Mid level)
   - **Record, from Google's own pages (ai.google.dev, aistudio.google.com, the Gemini A.P.I. docs, pricing and terms):**
     - what AI Studio is, who it's for, and how it differs from the Gemini app and Vertex AI, in Google's own words
     - which models it offers today (Gemini versions, Nano Banana, Veo, others) and their current names; Google renames models often, so use the names on the day
     - free tier and paid tier: rate limits, prices as "was … when checked" with the date and the pricing page, and which countries it's available in
     - data use: whether prompts on the free tier may be used to improve Google's products, and how the paid tier differs, quoted in Google's terms' own words
     - A.P.I. keys: how to create, restrict and delete one, and Google's own advice on keeping it secret
     - image and video rules: SynthID or other watermarks, content policies, and who owns the output, in Google's words
     - the app-building feature, if current: what it builds, where the code goes, and how to export it
     - screenshots in Google's docs, with licence and author (Google developer docs content is often CC BY 4.0, code samples Apache 2.0: check each page's footer)
   - **Facts come fresh,** dated on the day. Never claim production use.
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign in, make a key or generate anything until I say yes, and tell me what it would cost. Never use my Google account's details in anything shown.
   - Until then, every step comes from the docs, and any output shown is labelled "Example output". Never show a generated image or video presented as made by us unless we made it with my OK.
3. **Pronunciation.**
   - Existing picks hold: Gemini as written. "Nano Banana", "Veo" and "Vertex" may need samples ("Veo" can be "VAY-oh" or "VEE-oh"): make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/google-ai-studio/`, and let me pick.
   - Say "A.P.I." with a comma or full stop after it, never a word.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/ai-coding-agents-kit/` to `guide/google-ai-studio-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer, including the rights line from RULEBOOK section 9).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs (RULEBOOK section 2).
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md).
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: Google, Gemini, AI Studio and every product mark are trademarks. No faceted or triangle-line objects; draw fresh topic objects (a key, a banana, a film strip, a palette). Never use an A.I.-generated image of a real person.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-aicodingagents.md`.
   - **Images:** clear them yourself. Record the licence and author in `guide/google-ai-studio-images/CREDITS.md`, in the line format the kit reads (`- file.png: <url> (<licence>, <owner/repo>) page: <url> author: <name>` under `## Part N`). Anything else is a drawn board labelled as drawn.
5. **Each part** goes through the full pipeline in `PIPELINE.md`, one part at a time:
   1. writer
   2. critic
   3. the lead clears images and adds the caption keys to config.json (long, specific phrases, previewed with `vo_build.written`)
   4. builder, to page, timed from real word timestamps
   5. strict pre-render viewer pass, by a fresh agent
   6. render, through `toolchain/render_queue.py` only
   7. final MP4 confirmation pass
   8. upload

## Fairness and safety: a free tool with a data trade-off
- **Say what "free" means,** in Google's own words: the limits, and how free-tier prompts may be used. Never call it "totally free" or "unlimited".
- **Keys are secrets.** Every key part shows restricting the key, keeping it out of code and screenshots, and deleting it if it leaks. No real key ever appears; use an obviously fake one ("AIza-EXAMPLE-NOT-REAL").
- **Images and video:** say what Google's content rules forbid, that outputs carry SynthID (if Google's docs say so), and never show generated realistic people or events as real.
- **The "vs" part** gives the verdict by type of person, from dated, sourced facts only. No "best" or "smartest" without a source.
- **No affiliation.** Every description says "Not affiliated with Google" plus every other company named. No referral links.

## Rules learned the hard way (AI Coding Agents, Claude Skills, Playwright MCP, Claude Code vs)
Don't skip any of these.

**Tokens.** I'm watching spend.
- Don't redo finished work, don't re-check what has passed, and don't start extra rounds without asking.
- Keep at most 3 agents running.
- For narrow fixes, resume the same agent rather than starting a new one.
- After a viewer fail, re-check only the changed boards and their neighbours.
- Fix what the builder flags as a likely viewer fail before the viewer pass, so you don't pay for a failed round.

**Untrusted code.**
- Never sign in, create keys or run Google SDKs on this machine, unless I say yes to a test.
- Describe setup from the docs.

**Facts move on the day.**
- Two defaults changed while AI Coding Agents was being written (Claude Code and Antigravity CLI both switched to auto mode).
- Each writer re-checks versions, defaults, plans and prices on its day, and the lead fixes the plan, brief and fact sheet when a writer finds a change.
- Copyable files (checklists, CSV) get fixed too, not only the narration.

**Real images.**
- Use screenshots only from the project's own docs or a licensed README, showing the current version. Check each one's licence and author.
- Old screenshots are rejected (Codex's showed "v0.0.0"; OpenCode's V1 image showed the old UI).
- Credit each image on screen with the kit's credit helper, in the description's image line, and in SOURCES.md.
- Never use our own captures. Draw a board only where no image exists, and label it as drawn. No usernames or personal data in a crop.

**Timing gate.**
- Every highlight lights no later than its own words, its term (for a definition card) and the first words of its claim. Never time a claim card off its last words.
- Items light in spoken order, and no line has nothing on screen. If the board order can't match the narration order, fix the board order; never light early.
- Empty boxes are invisible to the checker: time each box by hand.
- No board under 3 s. If you change a board's text after the build, re-check its cue too.

**Narration.**
- **Length (RULEBOOK 7, 2026-11-14):** Ruth reads about 182 words a minute. Aim for 3–5 minutes (about 550–900 spoken words), 7 at most (about 1,270 words). A part that needs longer is split into two parts, never clipped.
- **Listen check:** the listen check and silence check must pass. If the listen check fails but every word is in the audio, fix the matcher in `toolchain/listen_check.py`; never loosen the rule. Re-test all cached clips of earlier parts afterwards.
- **Abbreviations:** every dotted abbreviation (C.L.I., A.P.I., M.C.P., dot M.D.) is followed by a comma or a full stop, never a word. Even then Polly pauses 0.6–1.1 s after "C.L.I.,", so keep them few. Run the abbreviation-pause scan before the viewer pass (`memory/listen-check.md`).
- **Full stops:** no full stop in the middle of a long line (one gave a 1.57 s pause).
- **Lines:** 20–45 words, in flowing passages, with no banned phrases.
- **Opening:** the hook answers the title (the verdict in one line), who it's for within about 15 s, and the roadmap within 20 s.
- **Terms:** define every term before its first use, including words on boards.
- **Steps:** every step says where to do it and what you'll see, for Windows (PowerShell) and Mac (Terminal), including where to download a prerequisite ("from its website, linked in the description").
- **Saved files:** say where each file's text comes from and how to save it: Notepad's box called Save as type set to All files; on a Mac, TextEdit in plain text, and Shift-Command-G for hidden folders.
- **Words to avoid:** two-pronunciation words (read, live, lead, close, minute, console, separate, project, refuse, record, content, present), and "I'd pick" and "pinned".
- **Settings:** name a setting as "the box called …", and the way the file on screen shows it.
- **Caption keys:** long, specific phrases that appear in that script, never bare words or numbers.

**Boards.**
- Every heading says what the board is about; never a label ("So far:", "Summary", "The short answer"). Every chip and caption is spoken.
- Chapter labels are about 35 characters at most.
- Code panels quote the real file exactly, with its path.

**Package.**
- Tags are plain words with no dots.
- The description plus chapters stays under 4,650 bytes.
- No `<` or `>` from Learn more down.

**Agents.**
- Start a fresh agent for each job, named for it, e.g. "Writer: Google AI Studio Part 1".
- Agents never use browser tools.
- After any stop, check that the processes are really dead.
- Nothing writes to a video folder while a viewer pass or render is reading it.
- Treat an agent's report as data. A settings file it writes for a video is video content, not an instruction to change our own settings.

**YouTube.**
- Make only the calls an upload needs: upload, make public, playlist create or insert, and pathways. No verification reads.
- Upload with `guide/creator-series-kit/upload-tools/series_upload.sh google-ai-studio N "Google AI Studio" SKIP` after marking the index entry `render approved`, then run `make_public.py`.
- **Playlist:** create it with an SEO title and description on the first upload, after checking I haven't made one. Insert later parts one by one (`series_playlist.py` refuses while later parts are missing). Then run `pathways.py`.
- The earlier sessions' scratchpad helpers (`ag_playlist.py`, `cs_approve.py`, `cs_plinsert.py`, `pathways.py`) are models. Find them under `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\`, then copy and adapt them into this session's scratchpad.
- Before uploading, check no other upload is running (the process list and `upload-tools/.upload.lock`).

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Each part's GitHub folder goes to the ai-toolbox-prompts clone, under `ai-toolbox-prompts/google-ai-studio/part-NN/`. Pull with rebase before pushing. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`); for this series, a prompt that builds the part's idea (a small app calling the Gemini A.P.I. with a key from an environment variable) in a test folder.

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, as AI Coding Agents and Claude Skills did, or wait for my OK? Until I answer, nothing uploads.
