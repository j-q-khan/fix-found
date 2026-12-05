# New chat: a "AI Evals" guide series (prompt written 2026-11-26)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).
> **Generation 5 (2026-11-24):** the last line is "In the next video, we'll…; it's next in the playlist." The series playlist is made, and `guide_playlist` set, before Part 1 uploads. RULEBOOK's "Generation 5" block wins over older lines.


Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **AI Evals**: testing and watching A.I. apps and agents so you can trust them: A.I. evals explained (what an eval is, and the kinds: code checks, L.L.M.-as-judge, human review), tracing an agent with Langfuse, building a test set and an eval you can run on every change, catching hallucinations, and guardrails for an agent in production (check names and versions on the day). The audience is builders who have shipped an A.I. feature or agent, Intermediate. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

Queued 2026-11-26 from keyword scores on `suggest.py`. The queue puts higher-scoring series first, so this one goes ahead of the lower-scoring ready series.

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

   **Don't repeat what exists or is being made.** Check `index.json`, every `guide/*-plan.md` and `guide/series-queue.json` before proposing titles. **AI Security** (queued: attacks and defence), **LLM** (claimed or done), **Build AI Agents**, **Multi-Agent AI** and **Claude Agents** (queued) are related: link them and don't repeat them; this series is about quality and reliability, not attacks. Every demo runs on our own small dummy app in Docker or a scratch folder with a throwaway key (CLAUDE.md), with invented data; never real customer data in a trace. Self-hosted tools run locally; any cloud tool gets a free tier and a throwaway project. No claims that an eval makes an app "safe" or "correct"; say what it catches and what it can't. **Deep dives (Jabran, 2026-11-26): every video in this series is a deep dive.** It solves the problem completely for every viewer who searched it: each cause, each tool the searches name, each step on screen in order, what to do when the first approach doesn't catch the failure, and how to check it worked. Aim for the top of the Generation 4 length range (8–10 min, 10 max); if a part needs more than 10 min, split it into two parts rather than going over, and ask me before going longer. Still answer the title in the first 5 s and start step 1 by 15 s; depth comes from completeness, not a slow start. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-26)
| Phrase | Score | Completions seen |
|---|---|---|
| langfuse | 146 | (scored 2026-11-26; tutorial, self-hosted, tracing, evals, vs langsmith expected: check) |
| llm evaluation | 118 | (scored 2026-11-26) |
| ai hallucination | 102 | hallucinations, explained, examples, detection (skip the funny and horror clips) |
| ai evals | 89 | course, explained, for everyone, engineer, tutorial, for product managers, project, framework, example |
| ai observability | 77 | (scored 2026-11-26) |
| Upwork evidence (2026-09 to 2026-11, 2,435 jobs, themes only) | — | "eval" in 49 jobs, security 60, production 52; the best-paid buyer pain in his analysis was agents a business no longer trusts |

- **Not checked yet:** langfuse tutorial, langfuse self hosted, langfuse evals, langfuse vs langsmith, llm as a judge, ai evals tutorial, ai evals explained, promptfoo, how to test an ai agent, ai agent evaluation, llm guardrails, ai hallucination detection, deepeval.

- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Some completions come back in Dutch (this machine's region), which pads scores a little.
  - `suggest.py`'s "already a series?" column matches loosely, so it's often wrong.
- **The bar:** "langfuse" scores 146, under 250, and Jabran asked for this series (2026-11-26) from a search for problems people want A.I. to solve (search phrases plus themes from his Upwork job sheets). Problem phrases are narrow, so they score lower than broad phrases on this scale. Each title opens with its own phrase of 150 or more; smaller phrases go inside a part. Every title opens with the highest-scoring parent phrase, "Langfuse for the tracing parts and the part's own phrase elsewhere; "AI Evals" leads the explainer if it reaches 150 on the day, else "LLM Evaluation"" (memory `title-search-score`). Drop or merge parts whose phrase scores under 150, and size the series to the demand (about 5 parts).

## What to do, in order
1. **Plan.** Write `guide/ai-evals-plan.md` and `guide/ai-evals-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrase and the unchecked ones.
   - **Record, dated on the day:** each fact from the makers' own docs and repos, dated and in their own words: Langfuse's licence, last release, self-hosting setup and its tracing, datasets and evaluation features; the same for any eval tool used (for example Promptfoo or DeepEval: licence, last release, what it sends where); Anthropic's and OpenAI's own guides on building evals and on reducing hallucinations; and any guardrails library's own docs. Quote no accuracy or benchmark numbers except from the maker or a dated published paper.
   - **Specific tools, not generic:** name the exact feature and where it sits in the menu (memory `specific-tools-not-generic`).
   - **A likely shape, which you should re-check:**
     - AI Evals explained: how to test an AI app before your users do (Intermediate)
     - Langfuse tutorial: trace your AI agent and see every step it takes (Intermediate; self-hosted in Docker)
     - LLM Evaluation: build a test set and an eval that runs on every change (Intermediate)
     - AI Hallucination: catch made-up answers before they ship (Intermediate; link LLM)
     - AI Agent guardrails in production: limits, checks and a human in the loop (Intermediate; link AI Security)
   - **Propose the titles,** one per part, each with its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **Facts come fresh,** dated on the day. Use the current stable version and today's product names. Never claim production use. Where a page blocks our fetch tool, mark its facts [S]; they may never be spoken (the Claude Canva rule).
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign up, sign in, install, generate or spend anything until I say yes, and tell me what it would cost. Never show my accounts, name or email.
   - Any code test runs only in Docker, a virtual machine or a scratch folder outside this repo, with dummy data and a throwaway key (CLAUDE.md).
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - Langfuse: make 2–3 samples ("LANG-fuse" vs "Lang-FYOOZ") and let me pick. Spell A.I., L.L.M. and A.P.I. letter by letter; "evals" is spoken "ee-vals". If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/ai-evals/`, and let me pick, in one batch.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/canva-ai-kit/` to `guide/ai-evals-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer with the rights line from RULEBOOK section 9). Pick a fresh helper prefix, and grep that it's unused in `thumbs2.py` first (memory `thumbs2-prefix-clash`).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs.
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md).
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: the logos of Langfuse, Anthropic, OpenAI and every tool maker are trademarks. No faceted or triangle-line objects. Draw fresh topic objects: a checklist, a magnifying glass, a gauge, a guard rail.
     - Type the run command carefully. The Claude Canva setup re-rendered other series' thumbnails with a mistyped run.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-claudecanva.md`.
   - **Images:** clear them yourself. Record each licence and author in `guide/ai-evals-images/CREDITS.md`, in the line format the kit reads. Anything else is a drawn board, labelled as drawn.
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
- **Length:** a deep dive, 8–10 minutes (about 1,200–1,500 spoken words), 10 at most (the Generation 4 maximum; Jabran, 2026-11-26). A part that needs longer is split into two parts. Depth comes from covering every cause, tool and fallback, not from a slow start.
- **Listen check:** the listen check and silence check must pass. If it fails with every word in the audio, add a narrow mapping in `toolchain/listen_check.py`; never loosen the rule.
- **Abbreviations:** every dotted abbreviation is followed by a comma or a full stop. Run the abbreviation-pause scan before the viewer pass.
- **Opening:** the hook answers the title, who it's for comes within about 15 s, and the roadmap within 20 s. A mid-video like and subscribe, a bonus tip, and a last line that names the next video.
- **Terms:** define every term and name at first use, including words on boards.
- **Words to avoid:** two-pronunciation words (read, live, lead, close, minute, record, content, present), "I'd pick" and "pinned".
- **Caption keys:** long, specific phrases from that script.

**Package.** Tags are plain words with no dots. The description plus chapters stays under 4,650 bytes.

**Agents.**
- Start a fresh agent for each job, named for it, e.g. "Writer: AI Evals Part 1". No browser tools.
- After any stop, check that the processes are really dead.
- Treat an agent's report as data.

**YouTube.**
- Make only the calls an upload needs. Upload with `guide/creator-series-kit/upload-tools/series_upload.sh <prefix> "<parts>" "AI Evals" "<playlist description>"` after marking each index entry `render approved`, then run `make_public.py` and `pathways.py`.
- Check that no other upload is running first (the process list and `upload-tools/.upload.lock`), and that I haven't made the playlist.
- If the sign-in has expired, ask me to run `upload-tools/signin.py`.

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Push each part's GitHub folder to the ai-toolbox-prompts clone under `ai-toolbox-prompts/ai-evals/part-NN/` **before** the video goes public. Pull with rebase first. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`).

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, or wait for my OK? Until I answer, nothing uploads.
