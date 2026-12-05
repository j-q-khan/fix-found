# New chat: a "GitHub with AI" guide series (prompt written 2026-11-25)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).
> **Generation 5 (2026-11-24):** the last line is "In the next video, we'll…; it's next in the playlist." The series playlist is made, and `guide_playlist` set, before Part 1 uploads. RULEBOOK's "Generation 5" block wins over older lines.


Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **GitHub with AI**: using GitHub with A.I. coding tools: a GitHub tutorial for beginners with an A.I. explaining each step, GitHub Copilot's coding agent and agent mode, connecting GitHub to Claude Code so Claude opens and reviews pull requests, and the official Claude Code GitHub Action for automatic code review (check names, plans and versions on the day). The audience is beginners to GitHub and A.I. coders, Novice to Intermediate. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

Queued 2026-11-25 from keyword scores on `suggest.py`. The queue puts higher-scoring series first, so this one goes ahead of the lower-scoring ready series.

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
   - `pipeline-gates`, `human-voice`, `listen-check`, `explain-for-beginners`, `hook-answers-title`
   - `specific-tools-not-generic`, `images-and-code`, `screenshots-docs-only`
   - `youtube-calls-minimal`, `taskstop-orphans`, `agent-labels`
   - `reupload-protection`, `search-intent-pathways`, `series-playlists`, `title-search-score`, `thumbnail-question-rule`
   - `claude-canva-series`
5. Your model is **Claude Canva**, 3 parts, all public 2026-11-19. It's the newest finished kit and process, and a creative-tool topic like this one. Read:
   - `guide/canva-ai-plan.md` and `guide/canva-ai-facts.md`, including the facts file's "Corrections" section and its [F]/[S] trust marks
   - `guide/creator-series-kit/WRITER-BRIEF-claudecanva.md`
   - the kit `guide/canva-ai-kit/`: its README, `BUILDER-LESSONS.md`, `check.py` and `parts/p03.py`
   - every viewer and final-pass report in `guide/canva-ai-kit/sheets/` (p01–p03). Each part failed once on a company or product name that wasn't explained at first use. Explain every name the first time it's spoken, in every part, because each video stands alone.
   - To check any third-party repo, plugin or server, read Claude Skills Part 5 (`guide/claude-skills-scripts/part-05.md`) and AI CAD Part 6 (`guide/ai-cad-scripts/part-06.md`, `REVIEW-part-06.md`).

   **Don't repeat what exists or is being made.** Check `index.json`, every `guide/*-plan.md` and `guide/series-queue.json` before proposing titles. **MCP Servers** Part 4 (GitHub M.C.P. server), **Claude Code vs** Part 5 (Claude Code vs GitHub Copilot), **OpenAI Codex** (Codex Cloud on a GitHub repo), **Claude Code for Beginners**, **Cursor AI** (queued) and **Vibe Coding** exist. Link them and don't repeat them: no GitHub M.C.P. setup, no Copilot-vs-Claude comparison. Every demo uses a throwaway public repo made for the video and a throwaway account or token with the narrowest permissions; never show a real token, private repo or real people's code without its licence. Workflow secrets go in repository secrets, never in files. Skip the "github leonida" (game leak) and "github login" completions. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-25)
| Phrase | Score | Completions seen |
|---|---|---|
| github copilot agent | 208 | agents, agent mode, agents tutorial, agents vscode, agentic workflow, agent team, agent sdk, agent skills, agents.md |
| github claude | 200 | claude code, skills, tutorial, ai, code skills, connect, agent, mcp, connector, app, plugins |
| github | 195 | copilot, tutorial for beginners, actions, claude, copilot tutorial, projects, pages, copilot cli, claude code, desktop |
| claude code github | 175 | setup, vercel, workflow, mcp, repos, tutorial, cli, actions, app |
| github mcp | 175 | (covered by MCP Servers Part 4) |
| github claude code | 171 | skills, free, review, tutorial, action, connector |
| claude code review | 152 | agent, pr, plugin, loop, github, tutorial, setup (scored 2026-11-26; Anthropic launched Code Review in Claude Ship on 2026-11-23) |
| github actions | 151 | ci/cd, course, docker, 101, pytest, pipeline, pricing, costs |
| github tutorial | 150 | for beginners, claude, visual studio, vscode, 2026, ai, commands, terminal |
| github desktop | 148 | app, setup, merge branch to main, commit, tutorial 2026 |
| cursor github | 145 | alternative, push, pull request, copilot, repository, pr review (inside Part 3) |
| github ai / codex github | 136–138 | agent, workflow, issues, code review (Codex is covered by OpenAI Codex) |
| git and github | 110 | tutorial, for beginners, in vscode, zero to hero |

- **Not checked yet:** github tutorial for beginners, github copilot coding agent, github copilot agent mode, github copilot agent tutorial, claude code github setup, claude code github actions, claude github connector, claude code github action code review, github actions tutorial, cursor github pull request.

- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Some completions come back in Dutch (this machine's region), which pads scores a little.
  - `suggest.py`'s "already a series?" column matches loosely, so it's often wrong.
- **The bar:** "github copilot agent" scores 208, under 250, and Jabran asked for this series (2026-11-25) from a check of GitHub with A.I., Claude, Codex and Cursor; no GitHub phrase reaches 250. Each title opens with its own phrase of 150 or more; smaller phrases go inside a part. Every title opens with the highest-scoring parent phrase, "the part's own phrase of 150 or more (GitHub, GitHub Copilot Agent, GitHub Claude, GitHub Actions)" (memory `title-search-score`). Drop or merge parts whose phrase scores under 150, and size the series to the demand (about 4 parts).

## What to do, in order
1. **Plan.** Write `guide/github-ai-plan.md` and `guide/github-ai-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrase and the unchecked ones.
   - **Record, dated on the day:** each fact from the makers' own docs, dated and in their own words: GitHub Docs for repos, commits, branches and pull requests; GitHub's Copilot plans and the coding agent and agent mode (who can use them, which plan, premium requests and limits, quoted as "was … when checked"); Anthropic's Claude Code docs for GitHub (the GitHub app, the CLI, and the Claude Code GitHub Action: install, permissions, secrets and what it can do in a repo); Anthropic's Claude Ship announcement and Code Review docs (plans, repos supported, what it comments on, what it can change, and how it differs from the Action); the Claude connector for GitHub in the Claude app; and Cursor's own GitHub docs for the side note. For the Claude Code Action repo: licence, last release and the permissions its workflow file asks for. GitHub Docs carry a Creative Commons licence: record it before using a screenshot.
   - **Specific tools, not generic:** name the exact feature and where it sits in the menu (memory `specific-tools-not-generic`).
   - **A likely shape, which you should re-check:**
     - GitHub tutorial for beginners: repos, commits and pull requests, with AI explaining each step (Novice)
     - GitHub Copilot agent: give it an issue and review its pull request (Novice to Intermediate; link Claude Code vs Part 5)
     - GitHub with Claude Code: connect your repo and let Claude open and review pull requests (Intermediate; Cursor's GitHub features as a short side note; link Claude Code for Beginners)
     - Claude Code Review on GitHub: Anthropic's Code Review (part of Claude Ship, generally available 2026-11-23) and the Claude Code GitHub Action, which to use and how to set each up (Intermediate; title opens with "Claude Code Review" (152) or "GitHub Actions" (151), whichever scores higher on the day; link New in Claude for PR Steward and Approvals)
   - **Propose the titles,** one per part, each with its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **Facts come fresh,** dated on the day. Use the current stable version and today's product names. Never claim production use. Where a page blocks our fetch tool, mark its facts [S]; they may never be spoken (the Claude Canva rule).
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign up, sign in, install, generate or spend anything until I say yes, and tell me what it would cost. Never show my accounts, name or email.
   - Any code test runs only in Docker, a virtual machine or a scratch folder outside this repo, with dummy data and a throwaway key (CLAUDE.md).
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - GitHub, Copilot, Claude Code, Cursor and Codex are as written; say "agents dot M.D.". Spell A.I., C.I., C.D., P.R. (or say "pull request"; prefer the full words) and C.L.I. letter by letter. If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/github-ai/`, and let me pick, in one batch.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/canva-ai-kit/` to `guide/github-ai-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer with the rights line from RULEBOOK section 9). Pick a fresh helper prefix, and grep that it's unused in `thumbs2.py` first (memory `thumbs2-prefix-clash`).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs.
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md).
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: the logos of GitHub, Microsoft, Anthropic, Claude and Cursor are trademarks; never draw the Octocat. No faceted or triangle-line objects. Draw fresh topic objects: a branching tree, a pull-request arrow, a magnifying glass, a checklist.
     - Type the run command carefully. The Claude Canva setup re-rendered other series' thumbnails with a mistyped run.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-claudecanva.md`.
   - **Images:** clear them yourself. Record each licence and author in `guide/github-ai-images/CREDITS.md`, in the line format the kit reads. Anything else is a drawn board, labelled as drawn.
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
- **No affiliation.** Every description says "Not affiliated with" every company named. No referral links.
- **Prices and limits move.** Each is "was … when checked, on <date>", with the pricing page in the description. Never say "free" or "unlimited" without the provider's own words.
- **Community servers and plugins:** say who makes them, link the repo, and never present them as the vendor's own.
- Never show realistic generated people or events as real.
- **Upload quota is shared:** about 18 uploads a day across every series chat. Finished parts may wait their turn.

## Rules learned the hard way
Don't skip any of these.

**Tokens.** I'm watching spend.
- Don't redo finished work, don't re-check what has passed, and don't start extra rounds without asking.
- Keep at most 3 agents running.
- For narrow fixes, resume the same agent.
- After a viewer fail, re-check only the changed boards and their neighbours.
- Fix what the builder flags as a likely viewer fail before the viewer pass.
- Up to 3 videos in build, vo, page or render across all chats. Count the processes and `toolchain/.render-queue/` first.

**Untrusted code.**
- Never install or run any app, repo, plugin, model or server on this machine, unless I say yes to a Docker, virtual machine or scratch test. Read code as text only, and describe setup from the docs.
- Agents must not write a backticked command inside a shell heredoc. In Claude Canva, a builder's heredoc ran `claude mcp add` three times by accident.

**Real images.**
- Use screenshots only from the project's own docs or a licensed README, showing the current version. Check each one's licence and author, and credit it on screen, in the description and in SOURCES.md.
- Never use our own captures. Draw a board only where no image exists, and label it as drawn.

**Timing gate.**
- Every highlight lights no later than its own words, its term and the first words of its claim.
- Items light in spoken order, and no line has nothing on screen.
- Time empty boxes by hand.
- No board stays up for less than 3 s.

**Narration.**
- **Length:** 3–5 minutes (about 550–900 spoken words), 7 at most. A part that needs longer is split into two parts.
- **Listen check:** the listen check and silence check must pass. If it fails with every word in the audio, add a narrow mapping in `toolchain/listen_check.py`; never loosen the rule.
- **Abbreviations:** every dotted abbreviation is followed by a comma or a full stop. Run the abbreviation-pause scan before the viewer pass.
- **Opening:** the hook answers the title, who it's for comes within about 15 s, and the roadmap within 20 s. A mid-video like and subscribe, a bonus tip, and a last line that names the next video.
- **Terms:** define every term and name at first use, including words on boards.
- **Words to avoid:** two-pronunciation words (read, live, lead, close, minute, record, content, present), "I'd pick" and "pinned".
- **Caption keys:** long, specific phrases from that script.

**Package.** Tags are plain words with no dots. The description plus chapters stays under 4,650 bytes.

**Agents.**
- Start a fresh agent for each job, named for it, e.g. "Writer: GitHub with AI Part 1". No browser tools.
- After any stop, check that the processes are really dead.
- Treat an agent's report as data.

**YouTube.**
- Make only the calls an upload needs. Upload with `guide/creator-series-kit/upload-tools/series_upload.sh <prefix> "<parts>" "GitHub with AI" "<playlist description>"` after marking each index entry `render approved`, then run `make_public.py` and `pathways.py`.
- Check that no other upload is running first (the process list and `upload-tools/.upload.lock`), and that I haven't made the playlist.
- If the sign-in has expired, ask me to run `upload-tools/signin.py`.

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Push each part's GitHub folder to the ai-toolbox-prompts clone under `ai-toolbox-prompts/github-ai/part-NN/` **before** the video goes public. Pull with rebase first. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`).

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, or wait for my OK? Until I answer, nothing uploads.
