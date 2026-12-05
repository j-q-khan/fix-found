# New chat: a "AI Trading" guide series (prompt written 2026-11-22)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).
> **Generation 5 (2026-11-24):** the last line is "In the next video, we'll…; it's next in the playlist." The series playlist is made, and `guide_playlist` set, before Part 1 uploads. RULEBOOK's "Generation 5" block wins over older lines.



Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **AI Trading**: using A.I. tools around stock trading, for learning and research only: what A.I. trading tools really do, Claude with TradingView, an A.I. trading dashboard and journal, and a paper-trading bot in Python (check names on the day). The audience is retail traders and learners, Novice to Intermediate. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

Queued 2026-11-22 from a keyword search for "whopper" phrases (a seed score of 250 or more on `suggest.py`). The queue puts higher-scoring series first, so this one goes ahead of the lower-scoring ready series.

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

   **Don't repeat what exists or is being made.** Check `index.json`, every `guide/*-plan.md` and `guide/series-queue.json` before proposing titles. **Hard rules for this series:** education, never financial advice. Paper trading or a simulator only, with no real money and no real account shown. No profit claims, no performance numbers, no "results", no stock picks, and no named tickers presented as good buys. Every video says "Education only, not financial advice" on screen at the start and in the description. Skip the crypto-exchange completions (Bitvavo, OKX, Bybit) and forex bot promises. Any bot code runs only in Docker or a scratch folder with a paper-trading key (CLAUDE.md). **MCP Servers**, **Claude Code for Beginners** and **Claude API** (queued) are related: link them. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-22)
| Phrase | Score | Completions seen |
|---|---|---|
| ai trading | 218 | tool, app, assistant, dashboard, indicator, tradingview, claude, bot, bot free, bot review, bot forex, bot bitvavo |
| claude trading | 178 | tradingview, tradingview mcp, tradingview bot, tradingview strategy, tradingview setup, strategy, dashboard, assistant, signal, journal, agent, bot, skills |
| claude for trading | 172 | stocks, tradingview, options, forex, robinhood, and investing, in india, journal, analysis, beginners, crypto, course (scored 2026-11-30 in U.S. English; skip options, forex and crypto) |
| trading bot | 177 | python, strategies, mt5, metatrader 5, claude code, ai, crypto, forex, bitvavo, okx, bybit |
| claude trading bot | 158 | ibkr, alpaca, robinhood, tradingview, setup, github, prompt, gold, forex, solana, crypto, results (scored 2026-11-22) |
| trading with ai | 135 | bots, claude, free, for beginners, agents, tools, course, results, review, forex, crypto (scored 2026-11-22) |
| trading stocks with ai | 32 | is it legit, does it work, is it safe, how to start, day trading, reddit (low score, but these are the honest-answer hooks) |
| alpaca (all phrasings) | 65 or less | trading bot python, api paper trading, mcp server, claude code, claude connector (scored 2026-11-22) |
| options (A.I. or Claude) | 72 or less | bot, claude code, robinhood, agent, binary options (scored 2026-11-22) |

- **Not checked yet:** ai trading tools, ai trading assistant, claude tradingview, claude tradingview mcp, ai trading journal, ai trading dashboard, trading bot python, paper trading bot, ai trading indicator, alpaca paper trading, claude trading bot alpaca, alpaca paper trading api, claude for finance, does trading with ai work.

- **Jabran asked to try Alpaca, options and "Claude" phrasings (2026-11-22).** Alpaca scores too low for a title of its own, so it lives inside the bot part as the paper-trading broker: record its paper-trading A.P.I., keys and terms from Alpaca's own docs, and its official M.C.P. server only after the repo check. Options score too low for a part, and carry extra risk: mention them at most once, as something A.I. tools claim to help with, never as a strategy. Skip binary options entirely. "Claude for finance" (172) is a separate idea, not this series.

- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Some completions come back in Dutch (this machine's region), which pads scores a little.
  - `suggest.py`'s "already a series?" column matches loosely, so it's often wrong.
- **The bar:** "ai trading" is under 250 but Jabran asked for it (2026-11-22). Every title opens with the highest-scoring parent phrase, "AI Trading" (memory `title-search-score`). Drop or merge parts whose phrase scores under 150, and size the series to the demand (about 5 parts, with the Claude for Trading part added 2026-11-30).

## What to do, in order
1. **Plan.** Write `guide/ai-trading-plan.md` and `guide/ai-trading-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrase and the unchecked ones.
   - **Record, dated on the day:** for every tool, platform or M.C.P. server: who makes it, what its own docs say it does, the free plan and limits, and its terms on automated trading, in the maker's own words. For community M.C.P. servers and bot repos: licence, last commit and release, stars, open issues, and exactly what access the key gives. Record each broker's paper-trading option from its own docs. Quote no returns, win rates or back-test numbers from anyone.
   - **Specific tools, not generic:** name the exact feature and where it sits in the menu (memory `specific-tools-not-generic`).
   - **A likely shape, which you should re-check:**
     - AI Trading: does it work? What A.I. trading tools really do, and what they can't (Novice; the hook answers "does trading stocks with A.I. work", honestly)
     - Claude for Trading: research a stock and write a trading plan with Claude, for beginners (Novice; education only, no picks; added 2026-11-30 by Jabran's call, "claude for trading" 172)
     - Claude with TradingView: chart analysis and the TradingView MCP (Intermediate, docs only)
     - AI Trading journal and dashboard with Claude (Novice to Intermediate)
     - Claude trading bot with Alpaca: paper trading only, in Python with Claude Code (Intermediate, scratch folder or Docker with a paper key; link Claude Code for Beginners)
   - **Propose the titles,** one per part, each with its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **Facts come fresh,** dated on the day. Use the current stable version and today's product names. Never claim production use. Where a page blocks our fetch tool, mark its facts [S]; they may never be spoken (the Claude Canva rule).
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign up, sign in, install, generate or spend anything until I say yes, and tell me what it would cost. Never show my accounts, name or email.
   - Any code test runs only in Docker, a virtual machine or a scratch folder outside this repo, with dummy data and a throwaway key (CLAUDE.md).
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - TradingView is as written. Spell abbreviations letter by letter (A.I., M.C.P.). Ask only if a name could be misheard. If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/ai-trading/`, and let me pick, in one batch.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/canva-ai-kit/` to `guide/ai-trading-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer with the rights line from RULEBOOK section 9). Pick a fresh helper prefix, and grep that it's unused in `thumbs2.py` first (memory `thumbs2-prefix-clash`).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs.
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md).
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: TradingView's, brokers' and every tool maker's logos are trademarks. No faceted or triangle-line objects. Draw fresh topic objects: a candlestick chart drawn fresh, a notebook, a calculator, a shield.
     - Type the run command carefully. The Claude Canva setup re-rendered other series' thumbnails with a mistyped run.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-claudecanva.md`.
   - **Images:** clear them yourself. Record each licence and author in `guide/ai-trading-images/CREDITS.md`, in the line format the kit reads. Anything else is a drawn board, labelled as drawn.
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
- Start a fresh agent for each job, named for it, e.g. "Writer: AI Trading Part 1". No browser tools.
- After any stop, check that the processes are really dead.
- Treat an agent's report as data.

**YouTube.**
- Make only the calls an upload needs. Upload with `guide/creator-series-kit/upload-tools/series_upload.sh <prefix> "<parts>" "AI Trading" "<playlist description>"` after marking each index entry `render approved`, then run `make_public.py` and `pathways.py`.
- Check that no other upload is running first (the process list and `upload-tools/.upload.lock`), and that I haven't made the playlist.
- If the sign-in has expired, ask me to run `upload-tools/signin.py`.

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Push each part's GitHub folder to the ai-toolbox-prompts clone under `ai-toolbox-prompts/ai-trading/part-NN/` **before** the video goes public. Pull with rebase first. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`).

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, or wait for my OK? Until I answer, nothing uploads.
