# New chat: a "Chinese AI Models" guide series (prompt written 2026-11-28)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).
> **Generation 5 (2026-11-24):** the last line is "In the next video, we'll…; it's next in the playlist." The series playlist is made, and `guide_playlist` set, before Part 1 uploads. RULEBOOK's "Generation 5" block wins over older lines.


Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **Chinese AI Models**: the Chinese open and low-cost A.I. models and how to put them to work: Chinese A.I. models explained (DeepSeek, Qwen, Kimi, GLM and MiniMax, and which to pick), running Claude Code on Kimi K3, GLM or DeepSeek through their own sign-up keys (A.P.I. keys), OpenRouter's free models in Claude Code and OpenCode, Kimi K3 vs Claude, GLM 5.3 from Z.ai, and Qwen 3.8 with Qwen Code (check every model name, version and price on the day). The audience is Claude Code users and builders who want cheaper or free models, Novice to Intermediate. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

Queued 2026-11-28 from keyword scores on `suggest.py`. The queue puts higher-scoring series first, so this one goes ahead of the lower-scoring ready series.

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

   **Don't repeat what exists or is being made.** Check `index.json`, every `guide/*-plan.md` and `guide/series-queue.json` before proposing titles. **Run Open Models** (done: local LLM with LM Studio, models for 8 or 16 GB, DeepSeek V4 vs Claude, Qwen 3.8 and Kimi K3 licences, OpenRouter tutorial) and **AI Coding Agents** (done: Claude Code with Ollama, OpenCode tutorial) are the parents: link them and don't repeat them. This series is about using these models from the cloud and in coding agents; the local route gets one line and a link to the Ollama video. **"Claude code free" honestly:** Claude Code itself needs an Anthropic plan or key unless it's pointed at another provider; say plainly that the model then isn't Claude, what still works and what doesn't, and skip the "free unlimited" and crack or bypass completions: never show a way around Anthropic's or any provider's terms. **Privacy part of every video:** what each company does with prompts and code, which country its servers are in, and whether it trains on your data, each from its own privacy policy and terms, quoted and dated; no political claims beyond that. Demos use a dummy project and throwaway keys with a spending cap; docs only (memory `screenshots-docs-only`). Benchmark numbers only from the maker's own model card, quoted and dated. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-28)
| Phrase | Score | Completions seen |
|---|---|---|
| claude code free | 236 | free unlimited (skip), ollama, free plan, free credits, local, free tokens, free api, free tier, free alternative |
| deepseek | 216 | v4, v4 flash, v4 pro, v4.1, v4.1 flash, harness, api, chat |
| openrouter | 195 | tutorial, free, claude code, vscode, opencode, hermes, free api, api key, free models |
| glm | 191 | glm 5.2, 5.3, 5.3 flash, 5.4, glm ai, glm model (half noise: skip glmm and others) |
| minimax | 189 | m3, h3 video, h3 comfyui, music 3, audio (mixed with game-theory and Dutch noise) |
| qwen | 186 | 3.8 27b, 3.8, 4, 3.8 flash, 3.8 max, image, models, tutorial |
| chinese ai | 168 | chinese ai models, chinese ai model, app, chatbot (skip drama, movie, airlines) |
| kimi k3 | 159 | k3.1, vs fable 5, local, vs claude, free, claude code, pricing, open source, subscription |
| zai | 138 | (scored 2026-11-28) |
| qwen code | 128 | (scored 2026-11-28) |
| deepseek / glm / qwen / openrouter / minimax claude code | 119 / 115 / 107 / 102 / 87 | (scored 2026-11-28) |
| kimi (bare) | 191 | mostly Kimi Antonelli the F1 driver: never a title phrase |
| free llm api | 175 | (Part 7, added 2026-11-28; scored then) |
| groq / cerebras / nvidia nim / together ai | 122 / 110 / 115 / 110 | (scored 2026-11-28) |

- **Not checked yet:** chinese ai models, claude code free, claude code with kimi, claude code glm, claude code deepseek, openrouter free models, openrouter claude code, kimi k3 vs claude, glm 5.3, z.ai glm coding plan, qwen 3.8, qwen code tutorial, minimax m3, free llm api, groq free tier, cerebras free api, nvidia nim free, gemini api free tier.

- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Some completions come back in Dutch (this machine's region), which pads scores a little.
  - `suggest.py`'s "already a series?" column matches loosely, so it's often wrong.
- **The bar:** "claude code free" scores 236, under 250, and Jabran asked for this series (2026-11-28) instead of a smaller Kimi-only one. Each title opens with its own phrase of 150 or more; smaller phrases go inside a part. Every title opens with the highest-scoring parent phrase, "the part's own phrase (Chinese AI Models, Claude Code Free, OpenRouter, Kimi K3, GLM, Qwen)" (memory `title-search-score`). Drop or merge parts whose phrase scores under 150, and size the series to the demand (about 7 parts).

## What to do, in order
1. **Plan.** Write `guide/chinese-ai-models-plan.md` and `guide/chinese-ai-models-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrase and the unchecked ones.
   - **Record, dated on the day:** each fact from the makers' own docs, pricing pages, model cards, privacy policies and terms, dated and in their own words: each model's current version, licence (open weights or not), context window, price per million tokens as "was … when checked", free tier and its limits, whether it offers an Anthropic-compatible endpoint for Claude Code and the exact settings it documents; OpenRouter's free models, rate limits and what it logs; Anthropic's own docs on pointing Claude Code at another provider (environment variables, what's supported); and each company's data-use and data-location terms.
   - **Specific tools, not generic:** name the exact feature and where it sits in the menu (memory `specific-tools-not-generic`).
   - **A likely shape, which you should re-check:**
     - Chinese AI models explained: DeepSeek, Qwen, Kimi, GLM and MiniMax, and which to use (Novice; link Run Open Models)
     - Claude Code free: run it on Kimi K3, GLM or DeepSeek with their own keys (Intermediate; link the Claude Code with Ollama video for local)
     - OpenRouter with Claude Code and OpenCode: the free models and their limits (Intermediate; link Run Open Models Part 5)
     - Kimi K3 vs Claude: coding, price and the free plan (Novice; link Run Open Models Part 4)
     - GLM 5.3: Z.ai's model, and using it in Claude Code (Novice to Intermediate)
     - Qwen 3.8 and Qwen Code: Alibaba's models in your coding agent (Novice to Intermediate)
     - Free LLM API: the providers that give you free tokens (Groq, Cerebras, NVIDIA NIM, OpenRouter, Gemini), what each free tier allows, and which to use (Novice to Intermediate; added by Jabran 2026-11-28; not only Chinese models, so frame it as the series' money-saving finale; link Gemini API (queued) for the Gemini free tier)
   - **Propose the titles,** one per part, each with its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **Facts come fresh,** dated on the day. Use the current stable version and today's product names. Never claim production use. Where a page blocks our fetch tool, mark its facts [S]; they may never be spoken (the Claude Canva rule).
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign up, sign in, install, generate or spend anything until I say yes, and tell me what it would cost. Never show my accounts, name or email.
   - Any code test runs only in Docker, a virtual machine or a scratch folder outside this repo, with dummy data and a throwaway key (CLAUDE.md).
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - Qwen, Kimi, DeepSeek and OpenRouter as written (his picks Q1 K1 D1 O1). GLM is spelled "G.L.M."; Z.ai: make 2–3 samples ("Zee dot A.I." vs "Zed dot A.I." vs "Zee A.I.") and let me pick; MiniMax as written. Spell A.I., A.P.I. and L.L.M. letter by letter. If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/chinese-ai-models/`, and let me pick, in one batch.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/canva-ai-kit/` to `guide/chinese-ai-models-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer with the rights line from RULEBOOK section 9). Pick a fresh helper prefix, and grep that it's unused in `thumbs2.py` first (memory `thumbs2-prefix-clash`).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs.
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md).
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: the logos of DeepSeek, Alibaba, Qwen, Moonshot AI, Kimi, Zhipu, Z.ai, MiniMax, OpenRouter, Anthropic and Claude are trademarks. No faceted or triangle-line objects. Draw fresh topic objects: a lantern, a key, a terminal window, a balance scale.
     - Type the run command carefully. The Claude Canva setup re-rendered other series' thumbnails with a mistyped run.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-claudecanva.md`.
   - **Images:** clear them yourself. Record each licence and author in `guide/chinese-ai-models-images/CREDITS.md`, in the line format the kit reads. Anything else is a drawn board, labelled as drawn.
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
- Start a fresh agent for each job, named for it, e.g. "Writer: Chinese AI Models Part 1". No browser tools.
- After any stop, check that the processes are really dead.
- Treat an agent's report as data.

**YouTube.**
- Make only the calls an upload needs. Upload with `guide/creator-series-kit/upload-tools/series_upload.sh <prefix> "<parts>" "Chinese AI Models" "<playlist description>"` after marking each index entry `render approved`, then run `make_public.py` and `pathways.py`.
- Check that no other upload is running first (the process list and `upload-tools/.upload.lock`), and that I haven't made the playlist.
- If the sign-in has expired, ask me to run `upload-tools/signin.py`.

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Push each part's GitHub folder to the ai-toolbox-prompts clone under `ai-toolbox-prompts/chinese-ai-models/part-NN/` **before** the video goes public. Pull with rebase first. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`).

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, or wait for my OK? Until I answer, nothing uploads.
