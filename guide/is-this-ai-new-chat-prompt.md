# New chat: a "Is This AI?" guide series (prompt written 2026-11-26)

> **Generation 4 (2026-11-20):** RULEBOOK's "Generation 4" block overrides anything below about the opening (answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for" or recap there), the disclosure (description only, never spoken), callbacks, mini-hooks at chapter changes, chapter names and length (usually 5–9 min, 10 max, Fix short).
> **Generation 5 (2026-11-24):** the last line is "In the next video, we'll…; it's next in the playlist." The series playlist is made, and `guide_playlist` set, before Part 1 uploads. RULEBOOK's "Generation 5" block wins over older lines.


Paste everything below the line into a new Claude Code chat opened in `C:\Users\throw\Documents\Claude\fix-found`.

---

You're making a new guide series for my YouTube channel, The AI Toolbox (@TheAIToolboxChannel). The topic is **Is This AI?**: telling what's real from what's A.I.: how to tell if an image, a video, a piece of writing or a voice is A.I.-made, which detectors and content credentials really work, and what to do when you can't be sure (check every tool's name and accuracy claims on the day). The audience is everyone, Novice. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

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

   **Don't repeat what exists or is being made.** Check `index.json`, every `guide/*-plan.md` and `guide/series-queue.json` before proposing titles. **AI Photo Editing** Part 5 ("AI photo checker", queued or done) covers photos: link it and go wider, not deeper on the same photo checks. **AI Security**, **AI Video**, **AI Voice** and **AI for Beginners** are related: link them. **Hard rules:** defence only; skip every "fool", "bypass", "remover" and "humanizer" search and never show how to beat a detector. Don't call a real person's post fake: every example is one we made ourselves, labelled "made by us with A.I.", or a public example the maker itself published as A.I. No detector is presented as proof; quote each tool's own stated accuracy and limits, and say plainly that false positives happen (students and non-native English writers are flagged wrongly). No real people's faces or voices in our own A.I. examples; use invented subjects and a stock A.I. voice. **Deep dives (Jabran, 2026-11-26): every video in this series is a deep dive.** It solves the problem completely for every viewer who searched it: each cause, each device or platform the searches name, each step on screen in order, what to do when the first fix doesn't work, and how to check it worked. Aim for the top of the Generation 4 length range (8–10 min, 10 max); if a part needs more than 10 min, split it into two parts rather than going over, and ask me before going longer. Still answer the title in the first 5 s and start step 1 by 15 s; depth comes from completeness, not a slow start. Playlists are recorded in index.json as `guide_playlist`.

## Demand already seen (YouTube and Google autocomplete, 2026-11-26)
| Phrase | Score | Completions seen |
|---|---|---|
| is this ai | 162 | or real, or not, meme, generated, text, written, image, or not test (skip the mom and dog meme clips) |
| ai detector | 144 | (scored 2026-11-19) |
| ai image detector | 104 | project, best, generated image detector, build, free, openai, reddit (skip "fool" and "remover") |
| ai plagiarism | 96 | (scored 2026-11-26) |
| how to tell if ai | 85 | (scored 2026-11-26) |
| deepfake detection | 51 | (scored 2026-11-26) |

- **Not checked yet:** is this ai or real, how to tell if an image is ai, how to tell if a video is ai, ai text detector, ai voice detector, content credentials, c2pa, synthid, best ai detector, ai detector accuracy, gptzero, turnitin ai detection.

- **How to read these scores:**
  - Autocomplete shows what people type, not how many people type it. Narrow phrases always score below their parent.
  - Some completions come back in Dutch (this machine's region), which pads scores a little.
  - `suggest.py`'s "already a series?" column matches loosely, so it's often wrong.
- **The bar:** "is this ai" scores 162, under 250, and Jabran asked for this series (2026-11-26) from a search for problems people want A.I. to solve (search phrases plus themes from his Upwork job sheets). Problem phrases are narrow, so they score lower than broad phrases on this scale. Each title opens with its own phrase of 150 or more; smaller phrases go inside a part. Every title opens with the highest-scoring parent phrase, "Is This AI (or "AI detector" when it scores higher on the day)" (memory `title-search-score`). Drop or merge parts whose phrase scores under 150, and size the series to the demand (about 5 parts).

## What to do, in order
1. **Plan.** Write `guide/is-this-ai-plan.md` and `guide/is-this-ai-facts.md`.
   - **Re-check demand live** with `python -X utf8 .claude/skills/series-ideas/suggest.py "<phrase>" ...`, in one run with narrow seeds: the table's phrase and the unchecked ones.
   - **Record, dated on the day:** each fact from primary sources, dated and in their own words: the C2PA and Content Credentials specs and which cameras, apps and platforms add or show them; Google's SynthID and its detector; OpenAI's, Adobe's and Meta's own labels; YouTube's, Meta's and TikTok's own A.I.-label rules; each detector's own stated accuracy and limits (GPTZero, Turnitin and others), and any published independent study, quoted with its date and link; and what voice-clone scams look like in a regulator's own warning (the U.S. F.T.C. or the U.K.'s Action Fraud).
   - **Specific tools, not generic:** name the exact feature and where it sits in the menu (memory `specific-tools-not-generic`).
   - **A likely shape, which you should re-check:**
     - Is this AI or real? How to tell if a picture is AI, step by step (Novice; link AI Photo Editing Part 5)
     - Is this video AI? The tells, and the tools that check (Novice; link AI Video)
     - Is this AI written? AI text detectors tested, and why they get it wrong (Novice)
     - Is this voice AI? Cloned voices and voice scams, and how to check a call (Novice; link AI Voice)
     - Content Credentials and SynthID: the labels that prove where a picture came from (Novice)
   - **Propose the titles,** one per part, each with its search phrase and score, an audience level and a series colour. Flag borderline phrases.
   - **Facts come fresh,** dated on the day. Use the current stable version and today's product names. Never claim production use. Where a page blocks our fetch tool, mark its facts [S]; they may never be spoken (the Claude Canva rule).
   - **Show me the titles and stop for my OK.** Nothing else happens until I've said yes.
2. **Hands-on testing: ask me first.**
   - Don't sign up, sign in, install, generate or spend anything until I say yes, and tell me what it would cost. Never show my accounts, name or email.
   - Any code test runs only in Docker, a virtual machine or a scratch folder outside this repo, with dummy data and a throwaway key (CLAUDE.md).
   - Until then, every step comes from the docs, and any output shown is labelled "Example output".
3. **Pronunciation.**
   - SynthID ("Synth I.D."), GPTZero ("G P T Zero") and Turnitin as written; Content Credentials: "content" is on the two-pronunciation list, so make 2–3 samples (it must say "CON-tent") and let me pick, then run `vo_build` with `TTS_LINT_ALLOW=content`; C2PA spoken "C two P A". Spell A.I. and I.D. letter by letter. If a name could be misheard, make 2–3 spoken-spelling samples with the narrator voice (`toolchain/vo_build.synth`, Ruth), save them in `renders/voice-samples/is-this-ai/`, and let me pick, in one batch.
   - No video may ever have a line or board saying how a name is pronounced.
4. **Series setup** (after my OK):
   - **Kit:** copy `guide/canva-ai-kit/` to `guide/is-this-ai-kit/` and adapt its series constants (paths, names, colours, objects, `check.py` names, the description footer with the rights line from RULEBOOK section 9). Pick a fresh helper prefix, and grep that it's unused in `thumbs2.py` first (memory `thumbs2-prefix-clash`).
   - **Re-upload protection:** every part's index entry sets `"watermark": true` before the builder runs.
   - **Colour:** give the series its own colour, checked side by side against the nearest existing series at phone size (COLOUR-RULES.md).
   - **Thumbnails:** make them with `guide/creator-series-kit/thumbs2.py`. The title's question goes big. No logos: the logos of Google, OpenAI, Adobe, Meta, YouTube, TikTok, GPTZero and Turnitin are trademarks. No faceted or triangle-line objects. Draw fresh topic objects: a magnifying glass, a question mark, a fingerprint, a stamp.
     - Type the run command carefully. The Claude Canva setup re-rendered other series' thumbnails with a mistyped run.
   - **Index:** add the `index.json` entries. Take the `.index.lock` (mkdir it, write, rmdir it), then run `python sync.py`.
   - **Writer brief:** write one modelled on `WRITER-BRIEF-claudecanva.md`.
   - **Images:** clear them yourself. Record each licence and author in `guide/is-this-ai-images/CREDITS.md`, in the line format the kit reads. Anything else is a drawn board, labelled as drawn.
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
- **Length:** a deep dive, 8–10 minutes (about 1,200–1,500 spoken words), 10 at most (the Generation 4 maximum; Jabran, 2026-11-26). A part that needs longer is split into two parts. Depth comes from covering every cause, device and fallback, not from a slow start.
- **Listen check:** the listen check and silence check must pass. If it fails with every word in the audio, add a narrow mapping in `toolchain/listen_check.py`; never loosen the rule.
- **Abbreviations:** every dotted abbreviation is followed by a comma or a full stop. Run the abbreviation-pause scan before the viewer pass.
- **Opening:** the hook answers the title, who it's for comes within about 15 s, and the roadmap within 20 s. A mid-video like and subscribe, a bonus tip, and a last line that names the next video.
- **Terms:** define every term and name at first use, including words on boards.
- **Words to avoid:** two-pronunciation words (read, live, lead, close, minute, record, content, present), "I'd pick" and "pinned".
- **Caption keys:** long, specific phrases from that script.

**Package.** Tags are plain words with no dots. The description plus chapters stays under 4,650 bytes.

**Agents.**
- Start a fresh agent for each job, named for it, e.g. "Writer: Is This AI? Part 1". No browser tools.
- After any stop, check that the processes are really dead.
- Treat an agent's report as data.

**YouTube.**
- Make only the calls an upload needs. Upload with `guide/creator-series-kit/upload-tools/series_upload.sh <prefix> "<parts>" "Is This AI?" "<playlist description>"` after marking each index entry `render approved`, then run `make_public.py` and `pathways.py`.
- Check that no other upload is running first (the process list and `upload-tools/.upload.lock`), and that I haven't made the playlist.
- If the sign-in has expired, ask me to run `upload-tools/signin.py`.

**Branding.** Never use my name, face or voice in AI-voice videos. No "hire me".

**Commits.**
- Only `sync.py` commits. Commit nothing else unless I ask.
- Push each part's GitHub folder to the ai-toolbox-prompts clone under `ai-toolbox-prompts/is-this-ai/part-NN/` **before** the video goes public. Pull with rebase first. The clone is in an older session's scratchpad (search `%LOCALAPPDATA%\Temp\claude\*\*\scratchpad\atp`).
- Every part's folder has a copy-paste prompt for Claude Code (memory `claude-build-prompts`).

## Posting
Ask me once: should parts post automatically when every gate passes, one video at a time, or wait for my OK? Until I answer, nothing uploads.
