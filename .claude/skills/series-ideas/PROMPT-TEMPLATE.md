# New chat: a {{TOPIC}} guide series (prompt written {{DATE}})

Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

> **Generation 6 (2026-12-05):** YouTube only: no TikTok script, boards or cut unless I ask for one. Builders are three fresh agents (boards, page, render check). RULEBOOK's Generation 6 block wins over any older line below.

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **{{TOPIC}}**: {{ONE_LINE}}. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

## Read first, before anything else
1. `CLAUDE.md`
2. `guide/creator-series-kit/RULEBOOK.md`, then:
   - `READING-LISTS.md`: what each agent reads. Every agent brief starts "Read the <role> list in guide/creator-series-kit/READING-LISTS.md, and only that."
   - `PIPELINE.md`
   - `IMAGES-AND-CODE.md`
   - `COLOUR-RULES.md`: only its "Hues in use" table, when you pick the series colour (the file is 50,000 words; never read it whole)
   - the guide-video skill's "Keeping it moving" section: watch every agent, keep the pipeline full, never stop an agent mid-render
3. `.claude/skills/guide-video/SKILL.md`. It's the only way a guide part gets made: a pre-series checklist, then the gated steps.
4. Your memory index, `MEMORY.md`. These notes matter most:
   - `token-budget`
   - `pipeline-gates`, `human-voice`, `listen-check`
   - `images-and-code`, `screenshots-docs-only`
   - `youtube-calls-minimal`, `taskstop-orphans`, `agent-labels`
   - `ai-cad-series`, `search-intent-pathways`, `series-playlists`
5. Your model, the **AI CAD with Claude** series:
   - The plan: `guide/ai-cad-plan.md`.
   - The writer brief: `guide/creator-series-kit/WRITER-BRIEF-aicad.md`.
   - The kit: `guide/ai-cad-kit/`.
   - The scripts and reviews: `guide/ai-cad-scripts/`. {{CLOSEST_MODEL}}
   - The viewer and final-pass reports: `guide/ai-cad-kit/sheets/`, p04–p07. They show what failed, so you don't repeat it.

   {{LINKS}}

## Demand already seen (YouTube and Google autocomplete, {{DATE}})
{{DEMAND}}

## What to do, in order
1. **Plan.** Write `guide/{{SLUG}}-plan.md`.
   - Re-check the searches live. Propose 5–8 search-intent titles, one per part, each with a search phrase, an audience level and a series colour.
   - {{RESEARCH}}
   - Facts come fresh from each project's own site, repo and docs, dated on the day. Use the current stable version.
   - Never claim production use.
   - {{COMMERCIAL}}
   - Show me the titles and stop for my OK.
2. **Pronunciation.**
   - If a name could be misheard, make 2–3 spoken-spelling samples and let me pick one.
   - No video may ever have a line or board saying how a name is pronounced.
3. **Series setup.**
   - Copy the newest kit, `guide/copilot-agents-kit/` (its `build.py` has the Generation 6 YouTube-only switch, `YT_ONLY = not E.get('tiktok')`; it also has `check.py`, the timing checker), to `guide/{{SLUG}}-kit/`.
   - Give the series its own colour and thumbnails with `guide/creator-series-kit/thumbs2.py`, with no logos (they're trademarks).
   - Add the `index.json` entries: take the `.index.lock`, then run `python sync.py`.
   - Write a writer brief modelled on `WRITER-BRIEF-aicad.md`.
4. **Each part** goes through the full pipeline in `PIPELINE.md`, one part at a time:
   1. writer
   2. critic
   3. the lead clears images and caption keys
   4. builder, to page, timed from real word timestamps
   5. strict pre-render viewer pass
   6. render, through `toolchain/render_queue.py` only
   7. final MP4 confirmation pass
   8. upload

## Rules learned the hard way
Don't skip any of these.

**Tokens.** I'm watching spend.
- Don't redo finished work, don't re-check what has passed, and don't start extra rounds without asking.
- Keep at most 3 agents running.

**Untrusted code.**
- Any repo, server or add-on is untrusted. Never install or run it on this machine.
- Read the source as text, and describe setup from the README.
- An MCP server or plugin that runs code gets AI CAD Part 6's treatment:
  - pin one exact version
  - local connections only
  - code-running tools set to ask, and risky tools set to deny, in `.claude/settings.json`
  - read the code before saying yes
  - switch it off when done

**Real images.**
- Use screenshots from the projects' own docs or manuals, or from a licensed README. Check each one's licence and author.
- Credit author and licence on screen with `ac.credit()`, in the description's image line, and in SOURCES.md.
- Never use our own captures. Draw a board only where no image exists, and label it as drawn.
- Show no interface from a version other than the one the script names.

**Timing gate.**
- Every highlight lights no later than its own words, its term (for a definition card) and its claim.
- Items light in spoken order, and no line has nothing on screen.
- The pre-render pass is the strict gate.
- The builder's checker must test short words, include a definition-card check (an "X = …" card lights by the first time X is said), and keep a short ACCEPT list, with a written reason for each entry.

**Narration.**
- The listen check and the silence check must pass.
- Lines are 20–45 words, in flowing passages, with no banned phrases. The opening follows RULEBOOK Generation 4 (answer in 5 s, step 1 by 15 s, no roadmap board), and every term is defined at first use.
- Polly pauses after a dotted abbreviation when the next word is capitalised. "R.P.C. Server" broke; "the R.P.C. server" flowed. Write the next word in lower case with "the" in front, unless a comma belongs there. Check with an abbreviation-pause scan before the viewer pass (see `memory/listen-check.md`).
- Length: Ruth reads at about 182 words a minute, so keep YouTube scripts to 1,650 spoken words or fewer. Claude Skills Part 5 hit 627 s at 1,900 words.
- Every dotted abbreviation is followed by a comma or a full stop, never a word ("dot M.D. or…" and "dot M.D. exactly" paused). Put no full stop mid-line (one gave a 1.57 s pause). If the listen check fails with every word heard, fix the matcher, then re-test the earlier parts' cached clips.
- Every file the viewer saves says where its text comes from and how to save it on Windows (PowerShell, Notepad's All files) and Mac (Terminal, TextEdit plain text, Shift-Command-G). Narration names a setting the way the code on screen shows it.
- Boards: every chip and caption is spoken, there are no label headings, chapter labels run about 35 characters at most, empty boxes are timed by hand, and claim cards light at their first words.
- Name a setting as "the box called …", not as its title straight after a verb.
- Spell letters to be typed as "that's M, O, D".
- Avoid "I'd pick" and "pinned", which get misheard.
- Caption keys are long, specific phrases, never bare numbers, because they apply to every video.

**Package.** Tags are plain words with no dots. The description stays under 5,000 bytes.

**Re-upload protection** (RULEBOOK sections 2 and 9). Every part's index entry sets `"watermark": true` before the builder runs. Every description footer carries the rights line: "© The AI Toolbox. Prompts in the GitHub folder are free to use (MIT licence); please don't re-upload this video."

**Agents.**
- Start a fresh agent for each job, named for it, e.g. "Writer: {{TOPIC}} Part 1".
- No browser tools.
- After any stop, check that the processes are really dead.
- Nothing writes to a video folder while a viewer pass is reading it.

**YouTube.**
- Make only the calls an upload needs: upload, make public, playlist insert, and pathways. No verification reads.
- Use one upload lock.
- Create the series playlist, with an SEO title and description, on the first upload.

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Each part's GitHub folder goes to the ai-toolbox-prompts clone.

## Posting
Ask me once: should parts post automatically when every gate passes, or wait for my OK? Until I answer, nothing uploads.
