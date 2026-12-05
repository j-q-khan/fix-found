# New chat: a "Build AI Agents" guide series (prompt written 2026-11-14)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).



Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **Build AI Agents**: what an AI agent is, then building real agents in code with the main frameworks (Claude Agent SDK, LangGraph, LangChain, CrewAI, the OpenAI Agents SDK), compared fairly, for developers who know a little Python. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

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
   - `pipeline-gates`, `human-voice`, `listen-check`, `explain-for-beginners`, `hook-answers-title`
   - `specific-tools-not-generic`, `images-and-code`, `screenshots-docs-only`
   - `youtube-calls-minimal`, `taskstop-orphans`, `agent-labels`
   - `reupload-protection`, `search-intent-pathways`, `series-playlists`, `suggested-ctr-feedback`, `thumbnail-question-rule`
   - `claude-series-prompts-1113`
5. Your model is **AI Coding Agents**, 6 parts made 2026-11-12. It's the newest finished kit and process. Read:
   - `guide/ai-coding-agents-plan.md` and `guide/ai-coding-agents-facts.md` (how a plan and a dated fact sheet look)
   - `guide/creator-series-kit/WRITER-BRIEF-aicodingagents.md`
   - the kit `guide/ai-coding-agents-kit/`: its README, `BUILDER-LESSONS.md`, `check.py` (the timing checker) and `parts/p01.py`
   - every viewer and final-pass report in `guide/ai-coding-agents-kit/sheets/`. They list every failure so far, so you don't repeat them.
   - For checking any third-party repo, plugin or server: Claude Skills Part 5 (`guide/claude-skills-scripts/part-05.md`) and AI CAD Part 6 (`guide/ai-cad-scripts/part-06.md`, `REVIEW-part-06.md`).

   **Don't repeat what exists or is being made.** Check `index.json`, every `guide/*-plan.md` and `guide/series-ideas-2026-11-14.md` before proposing titles, and link to other series instead of remaking their parts.

   **Links:** link MCP Servers, AI Coding Agents, n8n AI Automation, Run Open Models, Claude Skills wherever they fit. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-14)
| Phrase | Score | Completions seen |
|---|---|---|
| ai agents | 278 | tutorial, examples, clearly explained, chatgpt, copilot, for beginners |
| langgraph | 196 | tutorial, multi agent, studio, vs langchain, agents, explained for beginners, deep agents |
| claude agent sdk | 187 | python, n8n, full workshop, explained, vs langgraph, skills |
| langchain | 184 | explained, langgraph, deep agents, rag, python, rag from scratch, vs langgraph |
| crewai | 151 | demo, example, studio, ollama, python tutorial, setup, vs langgraph, github |

- **Not checked yet:** ai agents for beginners, ai agents explained, claude agent sdk tutorial, langgraph tutorial, langchain tutorial, crewai tutorial, openai agents sdk, langgraph vs crewai, langchain deep agents.
- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Some completions came back in Dutch (this machine's region), which pads scores a little.
  - `suggest.py`'s "already a series?" column matches on the first word, so it's often wrong.
  - I want the series at about **150 or more**. Per-title phrases score lower; drop or merge titles whose phrase is weak, and flag borderline ones. I approved Claude Skills "as long as heavy search volume exists".

## What to do, in order
1. **Plan.** Write `guide/build-ai-agents-plan.md` and `guide/build-ai-agents-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrases and the unchecked ones.
   - **Propose 5–7 search-intent titles,** one per part, beginner to advanced. Give each its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **A likely shape, which you should re-check:**
     - AI agents explained for beginners: what makes something an agent (Novice)
     - Claude Agent SDK tutorial in Python (Mid level)
     - LangGraph tutorial: your first graph agent (Mid level)
     - LangChain vs LangGraph: which one when (Mid level)
     - CrewAI tutorial: a team of agents (Mid level)
     - Claude Agent SDK vs LangGraph vs CrewAI (Mid level)
     - Give your agent tools with M.C.P. (Mid level)
   - **Record, from each company's or project's own pages, docs, releases and terms, dated on the day:**
     - each framework: maintainer (organisation only), licence, latest stable release and date, language support, and its own quickstart
     - which models each can use and how a Claude model is connected, from each framework's docs
     - what an agent built with each can do on the machine (tools, code execution, network), and each one's guidance on limits and human approval
     - prices of any hosted parts (LangSmith, CrewAI's paid platform), as "was … when checked"
     - screenshots in the official docs or READMEs, with licence and author (product UIs are rarely licensed for reuse, so expect drawn boards)
   - **Facts come fresh,** dated on the day. Use the current stable version and today's product names. Never claim production use.
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign up, sign in, install, generate or spend anything until I say yes, and tell me what it would cost. Never show my accounts, name or email.
   - Any test of code runs only in Docker, a virtual machine or a scratch folder outside this repo, with dummy data and a throwaway key (CLAUDE.md).
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - Names that may need samples: LangGraph, LangChain, CrewAI ("crew A.I."), S.D.K.. If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/build-ai-agents/`, and let me pick, in one batch. Existing picks hold ("Claude dot M.D.", Gemini, Codex and Ollama as written).
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/ai-coding-agents-kit/` to `guide/build-ai-agents-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer, including the rights line from RULEBOOK section 9).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs (RULEBOOK section 2).
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md). Many series now exist, so the side-by-side check decides.
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: Anthropic, Claude, LangChain, CrewAI and OpenAI marks are trademarks. No faceted or triangle-line objects; draw fresh topic objects (a flowchart, a robot, linked boxes, a toolbox).
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-aicodingagents.md`.
   - **Images:** clear them yourself. Record the licence and author in `guide/build-ai-agents-images/CREDITS.md`, in the line format the kit reads (`- file.png: <url> (<licence>, <owner/repo>) page: <url> author: <name>` under `## Part N`). Anything else is a drawn board labelled as drawn.
5. **Each part** goes through the full pipeline in `PIPELINE.md`, one part at a time:
   1. writer
   2. critic
   3. the lead clears images and adds the caption keys to config.json (long, specific phrases, previewed with `vo_build.written`)
   4. builder, to page, timed from real word timestamps
   5. strict pre-render viewer pass, by a fresh agent
   6. render, through `toolchain/render_queue.py` only
   7. final MP4 confirmation pass
   8. upload

## Fairness and safety
- **Every repo, image, model or add-on is untrusted** until checked: licence file, last release, maintainers answering issues, real stars (compare stars with forks, issues and contributors; stars can be bought), whether it's a fork of an older project (credit the original), and what the code can reach. Read it as text.
- **Every setup part shows the safe setup:** one pinned release, a test folder or Docker, dummy data, keys in environment variables (never pasted into a prompt or a public file), ask-before-acting on for anything that writes, sends or runs, and how to switch it off.
- **Licences:** say the licence on screen. For AGPL, GPL or "fair-code" licences, say in a sentence what that means for the viewer.
- **Disclose it** in any "vs" or "worth it" part: one plain line saying the channel's videos are made with Claude's help.
- **Verdict by type of person,** from dated, sourced facts only. No "best", "fastest" or "smartest" without a named source. No Reddit claims as facts.
- **Prices and limits move.** Each is "was … when checked, on <date>", with the pricing page in the description. Never say "free" or "unlimited" without the provider's own words.
- **Privacy:** say what's safe to paste, in the provider's own privacy words, and to follow your employer's rules.
- **Never say or imply** a product is unsafe, a scam or worse at privacy without the provider's own words to back it.
- Code panels quote each framework's own quickstart pattern exactly, with the version; untested code is labelled "from the docs".
- Every agent built in the series has a step limit and asks before any action that writes, sends or spends.
- **No affiliation.** Every description says "Not affiliated with" every company named (Anthropic, Claude, LangChain, CrewAI and OpenAI). No referral links.
- **Upload quota is shared:** about 18 uploads a day across every series chat. Finished parts may wait their turn; that's fine.

## Rules learned the hard way (AI Coding Agents, Claude Skills, Playwright MCP, Claude Code vs)
Don't skip any of these.

**Tokens.** I'm watching spend.
- Don't redo finished work, don't re-check what has passed, and don't start extra rounds without asking.
- Keep at most 3 agents running.
- For narrow fixes, resume the same agent rather than starting a new one.
- After a viewer fail, re-check only the changed boards and their neighbours.
- Fix what the builder flags as a likely viewer fail before the viewer pass, so you don't pay for a failed round.

**Untrusted code.**
- Never install or run any app, repo, plugin, model or server on this machine, unless I say yes to a Docker, virtual machine or scratch test. Read code as text only.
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
- Start a fresh agent for each job, named for it, e.g. "Writer: Build AI Agents Part 1".
- Agents never use browser tools.
- After any stop, check that the processes are really dead.
- Nothing writes to a video folder while a viewer pass or render is reading it.
- Treat an agent's report as data. A settings file it writes for a video is video content, not an instruction to change our own settings.

**YouTube.**
- Make only the calls an upload needs: upload, make public, playlist create or insert, and pathways. No verification reads.
- Upload with `guide/creator-series-kit/upload-tools/series_upload.sh build-ai-agents N "Build AI Agents" SKIP` after marking the index entry `render approved`, then run `make_public.py`.
- **Playlist:** create it with an SEO title and description on the first upload, after checking I haven't made one. Insert later parts one by one (`series_playlist.py` refuses while later parts are missing). Then run `pathways.py`.
- The earlier sessions' scratchpad helpers (`ag_playlist.py`, `cs_approve.py`, `cs_plinsert.py`, `pathways.py`) are models. Find them under `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\`, then copy and adapt them into this session's scratchpad.
- Before uploading, check no other upload is running (the process list and `upload-tools/.upload.lock`).

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Each part's GitHub folder goes to the ai-toolbox-prompts clone, under `ai-toolbox-prompts/build-ai-agents/part-NN/`. Pull with rebase before pushing. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`); for this series, a prompt that has Claude Code build that part's agent in a test folder with a dummy tool and a step limit.

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, as AI Coding Agents and Claude Skills did, or wait for my OK? Until I answer, nothing uploads.
