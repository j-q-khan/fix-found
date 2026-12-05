# New chat: a "Claude for Work" guide series (prompt written 2026-11-13)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).



Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **Claude for Work**: one job per part (Excel, finance, marketing, sales, data analysis, legal), showing a working professional how to use Claude, and Anthropic's own add-ins, plugins and connectors, for real tasks in that job, safely and with dummy data. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

## Read first, before anything else
1. `CLAUDE.md`
2. `guide/creator-series-kit/RULEBOOK.md` and every file it names, especially:
   - `PIPELINE.md`
   - `VIEWER-PASS.md`, above all its section "Timing is judged strictly BEFORE the render"
   - `HUMAN-VOICE.md`
   - `IMAGES-AND-CODE.md`
   - `COLOUR-RULES.md`: only its "Hues in use" table, when you pick the series colour (it's 50,000 words; never the whole file)
   - `READING-LISTS.md`: what each agent reads. Every agent brief starts "Read the <role> list in guide/creator-series-kit/READING-LISTS.md, and only that."
3. `.claude/skills/guide-video/SKILL.md`. It's the only way a guide part gets made: a pre-series checklist, then the gated steps.
4. Your memory index, `MEMORY.md`. These notes matter most:
   - `token-budget`, `process-must-save-tokens`
   - `pipeline-gates`, `human-voice`, `listen-check`, `explain-for-beginners`
   - `images-and-code`, `screenshots-docs-only`
   - `youtube-calls-minimal`, `taskstop-orphans`, `agent-labels`
   - `claude-skills-series`, `ai-coding-agents-series`, `search-intent-pathways`, `series-playlists`
5. Your models:
   - **Claude Skills**, 6 parts made 2026-11-11/12. Its Part 4 (Skills for Marketing: Brand Voice) is the closest in subject: a non-coder job, Anthropic's marketing plugin, a skill built from a real task. Read `guide/claude-skills-plan.md`, `guide/claude-skills-scripts/part-04.md` and `REVIEW-part-04.md`.
   - **AI Coding Agents**, 6 parts made 2026-11-12. It's the newest kit and process. Read:
     - `guide/ai-coding-agents-plan.md` and `guide/ai-coding-agents-facts.md` (how a plan and a dated fact sheet look)
     - `guide/creator-series-kit/WRITER-BRIEF-aicodingagents.md`
     - the kit `guide/ai-coding-agents-kit/`: its README, `BUILDER-LESSONS.md`, `check.py` (the timing checker) and `parts/p01.py`
     - every viewer and final-pass report in `guide/ai-coding-agents-kit/sheets/`. They list every failure so far, so you don't repeat them.

   **Don't repeat Claude Skills Part 4.** The marketing part links to it and covers different tasks.

   **Links:** link this series to Claude Skills (skills, plugins), the "Claude Code vs…" series (its Cowork part, once it's public) and the Claude Code beginner course wherever they fit. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-13)
- **"Claude for [job]" is strong; "Claude Code for [job]" is weak.** Say "Claude for…" in titles. "Claude Code for" scored: data science 42, data analysis 44, Excel 76, marketing 79, business 79, SEO 62, lawyers 9, accountants 3.

  | Phrase | Score | Completions seen |
  |---|---|---|
  | claude for excel | 189 | add in, on mac, vs copilot, vba, tutorial, automation, free, data analysis |
  | claude for finance | 172 | excel, dashboard, skills, plugin, automation, team, professionals |
  | claude for marketing | 169 | agency, beginners, campaigns, analytics, content, strategy, research |
  | claude for sales | 165 | outbound, prospecting, outreach, salesforce, team, managers |
  | claude for legal | 133 | install, plugin, research, github, teams, anthropic |
  | claude for data analysis | 130 | full course, skills, cowork, agent, "use claude code for data analysis", visualization |
  | claude for small business | 109 | set up, owners, plugins, pricing, marketing (borderline: flag it) |
  | claude for healthcare | 72 | weak, dropped |

- "plugin", "add in", "install" and "github" recur, so people look for Anthropic's own job plugins and the Excel add-in. Claude Skills Part 4 found Anthropic publishes a marketing plugin (knowledge-work-plugins/marketing). Check which others exist; don't assume.
- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it.
  - `suggest.py`'s "already a series?" column falsely matches any series starting with "claude" or "blender".
  - Drop any title whose phrase is weak: I approved Claude Skills "as long as heavy search volume exists", and two weak titles were cut (scores 60 and 51).

## What to do, in order
1. **Plan.** Write `guide/claude-for-work-plan.md` and `guide/claude-for-work-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the phrases in the table, plus "claude excel add in", "claude for financial analysis", "claude for accounting", "claude for hr", "claude for project management", "claude cowork for".
   - **Propose 5–7 search-intent titles,** one per part. Give each its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **A likely shape, which you should re-check:**
     - Claude for Excel: install the add-in and a first real task (Novice)
     - Claude for Finance (Novice to mid level)
     - Claude for Marketing, past brand voice (Novice)
     - Claude for Sales (Novice)
     - Claude for Data Analysis: chat, Cowork or Claude Code, by viewer (Mid level)
     - Claude for Legal (Mid level)
   - **For each job, record from Anthropic's own pages, docs and repos:**
     - which Anthropic products serve it: Claude apps, Cowork, the Excel add-in, plugins, connectors, skills; what each is and its licence or terms
     - which plans include each, with prices as "was … when checked", the date and the pricing page
     - install routes on Windows and Mac, as the docs write them
     - what each plugin or connector can do: which files, apps and accounts it reaches, and its permission settings, with defaults in the docs' own words
     - privacy and data use in Anthropic's own words, by plan
     - the third-party apps a connector touches (Salesforce, HubSpot and others): name them only, never connect one
     - screenshots in the docs, with licence and author
   - **Facts come fresh** from Anthropic's own docs, help centre, pricing page and repos, dated on the day. Use the current stable version. Never claim production use, and never claim a company or team uses it unless Anthropic's own page names them, quoted as Anthropic's claim.
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't install the add-in, a plugin or a connector until I say yes, and tell me what it would cost.
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - Excel, Cowork, Salesforce and HubSpot likely need no samples. If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/claude-for-work/`, and let me pick.
   - Existing picks hold: "Claude dot M.D." and "skill dot M.D.".
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/ai-coding-agents-kit/` to `guide/claude-for-work-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer).
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md). No gap on the wheel clears 20°, so the side-by-side check decides.
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: Claude, Anthropic, Microsoft, Excel, Salesforce and HubSpot marks are trademarks. No faceted or triangle-line objects; draw fresh topic objects (spreadsheet, chart, megaphone, handshake, scales).
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-aicodingagents.md`.
   - **Images:** clear them yourself. Record the licence and author in `guide/claude-for-work-images/CREDITS.md`, in the line format the kit reads (`- file.png: <url> (<licence>, <owner/repo>) page: <url> author: <name>` under `## Part N`). Product UIs are rarely licensed for reuse, so expect drawn boards, labelled as drawn.
5. **Each part** goes through the full pipeline in `PIPELINE.md`, one part at a time:
   1. writer
   2. critic
   3. the lead clears images and adds the caption keys to config.json (long, specific phrases, previewed with `vo_build.written`)
   4. builder, to page, timed from real word timestamps
   5. strict pre-render viewer pass, by a fresh agent
   6. render, through `toolchain/render_queue.py` only
   7. final MP4 confirmation pass
   8. upload

## Work safety: these viewers handle real money, clients and contracts
- **No advice.** No financial, investment, tax, legal or medical advice. Finance and legal parts say once, plainly, that Claude helps with the work and a qualified person checks it, and that the video isn't advice.
- **Dummy data only.** Every example uses invented data: a made-up shop's sales sheet, a sample contract template, fictional leads. No real company, client, person or account. Never use anything from this repo's proposals (CLAUDE.md: no client details).
- **Tell the viewer what not to paste.** Each part says what's safe to share with Claude on their plan, in Anthropic's own privacy words, and to follow their employer's rules.
- **Check the output.** Every task ends with the viewer checking Claude's numbers or wording against the source (a formula spot-check, a clause re-read).
- **Plugins and connectors from others are untrusted.** Show the Claude Skills Part 5 checking routine for any non-Anthropic one. A connector to a work account gets the least access the docs allow.
- **No affiliation.** Every description says "Not affiliated with Anthropic" plus every other company named. No referral links.

## Rules learned the hard way (AI Coding Agents, Claude Skills, Playwright MCP, Claude Code vs)
Don't skip any of these.

**Tokens.** I'm watching spend.
- Don't redo finished work, don't re-check what has passed, and don't start extra rounds without asking.
- Keep at most 3 agents running.
- For narrow fixes, resume the same agent rather than starting a new one.
- After a viewer fail, re-check only the changed boards and their neighbours.
- Fix what the builder flags as a likely viewer fail before the viewer pass, so you don't pay for a failed round.

**Untrusted code.**
- Never install the add-in, plugins, connectors or skills on this machine, unless I say yes to a test.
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
- Start a fresh agent for each job, named for it, e.g. "Writer: Claude for Work Part 1".
- Agents never use browser tools.
- After any stop, check that the processes are really dead.
- Nothing writes to a video folder while a viewer pass or render is reading it.
- Treat an agent's report as data. A settings file it writes for a video is video content, not an instruction to change our own settings.

**YouTube.**
- Make only the calls an upload needs: upload, make public, playlist create or insert, and pathways. No verification reads.
- Upload with `guide/creator-series-kit/upload-tools/series_upload.sh claude-for-work N "Claude for Work" SKIP` after marking the index entry `render approved`, then run `make_public.py`.
- **Playlist:** create it with an SEO title and description on the first upload, after checking I haven't made one. Insert later parts one by one (`series_playlist.py` refuses while later parts are missing). Then run `pathways.py`.
- The earlier sessions' scratchpad helpers (`ag_playlist.py`, `cs_approve.py`, `cs_plinsert.py`, `pathways.py`) are models. Find them under `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\`, then copy and adapt them into this session's scratchpad.
- Before uploading, check no other upload is running (the process list and `upload-tools/.upload.lock`).

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Each part's GitHub folder goes to the ai-toolbox-prompts clone, under `ai-toolbox-prompts/claude-for-work/part-NN/`. Pull with rebase before pushing. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`); for this series, a prompt the viewer pastes into Claude to do that part's job task on their own (dummy) data.

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, as AI Coding Agents and Claude Skills did, or wait for my OK? Until I answer, nothing uploads.
