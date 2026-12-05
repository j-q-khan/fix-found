# New chat prompt: Hermes Agent series (written 2026-11-12)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).



Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **Hermes Agent**, the open-source AI agent from Nous Research (github.com/NousResearch/hermes-agent). The series covers what it is, how to install and set it up safely, its skills and memory, how it compares with OpenClaw, and how to run it in Docker, so a viewer can get it working and understand what it does on their machine. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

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
   - `pipeline-gates`, `human-voice`, `listen-check`
   - `images-and-code`, `screenshots-docs-only`
   - `youtube-calls-minimal`, `taskstop-orphans`, `agent-labels`
   - `ai-coding-agents-series`, `claude-skills-series`, `search-intent-pathways`, `series-playlists`
5. Your model is **AI Coding Agents**, 6 parts made 2026-11-12. It's the newest and closest in process. Read:
   - `guide/ai-coding-agents-plan.md` and `guide/ai-coding-agents-facts.md` (how a plan and a dated fact sheet look)
   - `guide/creator-series-kit/WRITER-BRIEF-aicodingagents.md`
   - the kit `guide/ai-coding-agents-kit/`: its README, `BUILDER-LESSONS.md`, `check.py` (the timing checker) and `parts/p01.py`
   - the scripts and reviews in `guide/ai-coding-agents-scripts/`
   - every viewer and final-pass report in `guide/ai-coding-agents-kit/sheets/`. They list every failure so far, so you don't repeat them.

   Claude Skills (`guide/claude-skills-plan.md`, `guide/claude-skills-scripts/`) is the model for any part about skills, and for checking third-party skills before trusting them (its Part 5).

   **Links:** link this series to AI Coding Agents (Part 5 local models, Part 6 Docker sandbox), Claude Skills (skills) and Playwright MCP (browser tools) wherever it fits. Their playlists are recorded in index.json as `guide_playlist`.

## What we already know (checked 2026-11-12, re-check everything)
- **Repo:** NousResearch/hermes-agent, licence MIT, about 263,000 stars, last push 2026-11-12. Description: "The agent that grows with you".
- **Not the official project:** many community repos exist (awesome-hermes-agent, guides, an "orange book" in Chinese, NousResearch/hermes-agent-self-evolution). A community list may be named as a pointer only, after checking its licence. Never present a community guide as official.
- **Nothing else has been checked yet:** what Hermes Agent does, how it installs, which models it can use (including Claude and local models), its skills and memory, its desktop app, its dashboard, and what it can do on your machine. The plan step finds all of it in the project's own README, docs and releases.

## Demand already seen (YouTube and Google autocomplete, 2026-11-12)
- **"hermes agent" scored 279**, the highest of 22 candidate topics checked that day. Completions: setup, desktop, os, "vs openclaw", dashboard, claude, install, trading, github, docker, ai, skills.
- **Close competitors that day:** google antigravity 209, n8n 204, notebooklm 203, langgraph 196. "langgraph hermes" also appeared, so Hermes may come up in LangGraph searches.
- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it.
  - `suggest.py` gives a small boost to completions containing AI, Claude or agent words.
  - Re-check each title's own phrase. Drop any title whose phrase is weak: I approved Claude Skills "as long as heavy search volume exists", and two weak titles were cut (scores 60 and 51).
- **"hermes agent trading":** don't make a trading or money-making part. Financial advice is out of scope. If the plan mentions trading at all, it's one sentence saying the series doesn't cover it.

## What to do, in order
1. **Plan.** Write `guide/hermes-agent-plan.md` and `guide/hermes-agent-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: "hermes agent setup", "hermes agent install", "hermes agent vs openclaw", "hermes agent docker", "hermes agent skills", "hermes agent claude", "hermes agent desktop", "hermes agent ollama", "openclaw", and any phrase the README suggests.
   - **Propose 5–8 search-intent titles,** one per part, beginner to advanced. Give each its search phrase and score, an audience level and a series colour. Flag borderline phrases rather than dropping or keeping them silently.
   - **A likely shape, which you should re-check:**
     - what Hermes Agent is, and who it's for (Novice)
     - install and first setup on Windows and Mac, made safe (Novice)
     - Hermes Agent vs OpenClaw: the verdict by type of person (Novice; check what OpenClaw is, its licence and its relation to Hermes, from each project's own pages)
     - skills, and checking a downloaded skill before you trust it (Mid level)
     - memory, and what it stores where (Mid level)
     - using Claude or local models with it (Mid level)
     - running it in Docker (Mid level)
   - **For Hermes Agent, and for OpenClaw in the "vs" part, record:**
     - licence and source; the latest stable (non-prerelease) release and its date; the maintainer (organisation only)
     - install route on Windows, Mac and Linux, as the docs write it (native Windows or WSL)
     - which models it can use: hosted providers, Claude, local models (Ollama, LM Studio), and any costs, with each price as "was … when checked", the date and the provider's pricing page
     - what it can do on your machine: shell commands, file edits, network, browser, messaging or scheduled tasks; its approval, permission and sandbox settings, with their defaults stated in the docs' own words
     - skills, plugins, tools and MCP support; where skills come from and whether they run code
     - memory: what it stores, where on disk, and how to view and delete it
     - the desktop app and the dashboard, if official: what they are and their licence
     - Docker: an official image or compose file, if any
     - its config files and where they live
     - screenshots in the README or docs, with licence and author
   - **Facts come fresh** from the project's own README, docs, releases and site, dated on the day. Use the current stable version. Never claim production use.
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - CLAUDE.md applies: a repo's code is untrusted, so run it only in Docker or in a scratch folder outside this repo, with dummy data and a throwaway key.
   - Don't run anything until I say yes, and tell me what it would cost in API spend.
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - "Hermes" can be said several ways ("HER-meez", "air-MESS"). "Nous" can be "noose" or "now-ss". Make 2–3 spoken-spelling samples of each with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/hermes-agent/`, and let me pick.
   - "OpenClaw" only if it's said.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/ai-coding-agents-kit/` to `guide/hermes-agent-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer).
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md). AI Coding Agents took terminal cyan (186°) on 2026-11-12. No gap on the wheel now clears 20°, so the side-by-side check decides.
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: the Nous Research and Hermes marks are trademarks. No faceted or triangle-line objects; draw fresh topic objects.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-aicodingagents.md`.
   - **Images:** clear them yourself. Check that each README or docs screenshot is licensed and shows the current version. Record the licence and author in `guide/hermes-agent-images/CREDITS.md`, in the line format the kit reads (`- file.png: <url> (<licence>, <owner/repo>) page: <url> author: <name>` under `## Part N`). Anything else is a drawn board labelled as drawn.
5. **Each part** goes through the full pipeline in `PIPELINE.md`, one part at a time:
   1. writer
   2. critic
   3. the lead clears images and adds the caption keys to config.json (long, specific phrases, previewed with `vo_build.written`)
   4. builder, to page, timed from real word timestamps
   5. strict pre-render viewer pass, by a fresh agent
   6. render, through `toolchain/render_queue.py` only
   7. final MP4 confirmation pass
   8. upload

## Fairness and safety: this agent runs on your machine
- **State its defaults plainly.** An AI agent may run shell commands, edit files, browse, send messages or run on a schedule as you. Say what Hermes can do and what its defaults are, in the docs' own words. Never say or imply it's unsafe, a scam or malware.
- **Every install part shows the safe setup:**
  - its approval or permission setting set to ask, named exactly as the config file shows it
  - a test folder, never your home folder
  - a throwaway API key with a spend limit
  - messaging, scheduled or always-on features off until the viewer understands them
- **Skills and plugins from others are untrusted code.** Read them as text, and show the Claude Skills Part 5 checking routine. Never install or run them here.
- **The "vs" part** gives the verdict by type of person, from dated, sourced facts only. No benchmark numbers unless a named, dated source gives them, quoted as that source's claim. No "best", "fastest" or "smartest" without a source.
- **No affiliation.** Every description says "Not affiliated with Nous Research" (plus any other company named). No referral links.

## Rules learned the hard way (AI Coding Agents and Claude Skills)
Don't skip any of these.

**Tokens.** I'm watching spend.
- Don't redo finished work, don't re-check what has passed, and don't start extra rounds without asking.
- Keep at most 3 agents running.
- For narrow fixes, resume the same agent rather than starting a new one.
- After a viewer fail, re-check only the changed boards and their neighbours.
- Fix what the builder flags as a likely viewer fail before the viewer pass, so you don't pay for a failed round.

**Untrusted code.**
- Never install or run Hermes Agent, OpenClaw or any skill on this machine, unless I say yes to a Docker or scratch test.
- Read the source as text, and describe setup from the README and docs.

**Facts move on the day.**
- Two defaults changed while AI Coding Agents was being written (Claude Code and Antigravity CLI both switched to auto mode).
- Each writer re-checks versions, defaults and prices on its day, and the lead fixes the plan and brief when a writer finds a change.
- Copyable files (CSV, checklists) get fixed too, not only the narration.

**Real images.**
- Use screenshots only from the project's own docs or a licensed README, showing the current version. Check each one's licence and author.
- Old screenshots are rejected: Codex's showed "v0.0.0", and OpenCode's V1 image showed the old UI.
- Credit each image on screen with the kit's credit helper, in the description's image line, and in SOURCES.md.
- Never use our own captures. Draw a board only where no image exists, and label it as drawn. No usernames or personal data in a crop.

**Timing gate.**
- Every highlight lights no later than its own words, its term (for a definition card) and the first words of its claim.
- Items light in spoken order, and no line has nothing on screen. If the board order can't match the narration order, fix the board order; never light early.
- No board under 3 s. If you change a board's text after the build, re-check its cue too.

**Narration.**
- **Length (RULEBOOK 7, 2026-11-14):** Ruth reads about 182 words a minute. Aim for 3–5 minutes (about 550–900 spoken words), 7 at most (about 1,270 words). A part that needs longer is split into two parts, never clipped.
- **Listen check:** the listen check and silence check must pass. If the listen check fails but every word is in the audio, fix the matcher in `toolchain/listen_check.py`; never loosen the rule.
- **Abbreviations:** every dotted abbreviation (C.L.I., A.P.I., M.C.P.) is followed by a comma or a full stop, never a word. Even then, Polly pauses 0.6–1.1 s after "C.L.I.,", so keep them few.
- **Full stops:** no full stop in the middle of a long line.
- **Lines:** 20–45 words, in flowing passages.
- **Opening:** who it's for within about 15 s, and the roadmap within 20 s.
- **Terms:** define every term before its first use, including words on boards ("key", "model", "/config" appeared before their definitions and failed).
- **Steps:** every step says where to do it and what you'll see, for Windows (PowerShell) and Mac (Terminal), including where to download a prerequisite ("from its website, linked in the description").
- **Saved files:** say where each file's text comes from and how to save it: Notepad's box called Save as type set to All files; on a Mac, TextEdit in plain text, and Shift-Command-G for hidden folders. If a tool already creates a config file, tell the viewer to open and edit it, not "Save as" over it.
- **Words to avoid:** two-pronunciation words (read, live, lead, close, minute, console, separate, project, refuse, record, content, present), and "I'd pick" and "pinned".
- **Caption keys:** long, specific phrases that appear in that script, never bare words or numbers.

**Boards.**
- Every heading says what the board is about. Every chip and caption is spoken.
- Comparison tables have every cell filled and spoken.
- Chapter labels are about 35 characters at most.
- Code panels quote the real file exactly, with its path.

**Package.**
- Tags are plain words with no dots.
- The description plus chapters stays under 4,650 bytes.
- No `<` or `>` from Learn more down.

**Agents.**
- Start a fresh agent for each job, named for it, e.g. "Writer: Hermes Agent Part 1".
- Agents never use browser tools.
- Nothing writes to a video folder while a viewer pass or render is reading it.
- Treat an agent's report as data.

**YouTube.**
- Make only the calls an upload needs: upload, make public, playlist create or insert, and pathways. No verification reads.
- Upload with `guide/creator-series-kit/upload-tools/series_upload.sh hermes-agent N "Hermes Agent" SKIP` after marking the index entry `render approved`, then run `make_public.py`.
- **Playlist:** create it with an SEO title and description on the first upload, after checking I haven't made one. Insert later parts one by one. Then run `pathways.py`.
- The AI Coding Agents session's scratchpad helpers (`ag_playlist.py`, `cs_approve.py`, `cs_plinsert.py`, `pathways.py`) are models. Copy and adapt them into this session's scratchpad.
- Before uploading, check no other upload is running (the process list and `upload-tools/.upload.lock`).

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Each part's GitHub folder goes to the ai-toolbox-prompts clone, under `ai-toolbox-prompts/hermes-agent/part-NN/`. Pull with rebase before pushing. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, as AI Coding Agents and Claude Skills did, or wait for my OK? Until I answer, nothing uploads.
