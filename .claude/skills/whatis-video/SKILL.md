---
name: whatis-video
description: "What is…" explainer video (separate series from Fix Found), one search topic per video
---

# "What is…" video

A separate series from Fix Found (Jabran, 2026-10-28). He picked each topic for its high Google search traffic, so the video's job is to **answer the search "what is X?" plainly, from the first sentence**. The topics are in index.json's top-level `whatis` list; their status field is `whatis` (new → in progress → rendered → scheduled).

The project rules in CLAUDE.md all apply:
- unbranded: no Jabran, no Upwork, no "hire me"
- fresh dated facts
- never claim production use
- never run a repo's code
- the narration rules

There is no Fix Found number, and the brand and stamp read **WHAT IS…**.

## Facts
- Write `whatis/<slug>/sources.md`, dated, from the official site, docs, help centre, pricing page and official blog. For open-source topics, also use the repo: README, LICENSE, releases, stars.
- Every fact you show or say needs a URL and the date you checked it.
- **No sign-ups and no API keys.** Never install or run anything, and never generate anything with the product.
- **Prices:** on screen only, dated, never spoken. Spoken lines say "a free plan and paid plans" or similar.
- **Lawsuits, regulator actions and privacy incidents:** use only primary sources (court records, regulators, the company's own statements), dated. State them neutrally, and only when they matter to a user.
- **Name no individuals**, including founders and creators. Name the company.

## YouTube cut (16:9, about 300–360 words, at most 165 s)
| Scene | Label | Content |
|---|---|---|
| `answer` | "" | The first sentence answers the question: "X is … from <company>." Then one plain comparison, and why people search for it now. The WHAT IS… stamp lands here. |
| `how` | "01  How <Name> works" | What goes in and what comes out, simply. Mention where it runs: cloud, your computer, an app. |
| `uses` | "02  What people use <Name> for" | Three real uses from the official docs, one or two lines each. |
| `cost` | "03  What <Name> costs" | Free plan or open source, then paid plans. Prices on screen only, dated. |
| `catch` | "04  The catch" | Limits, accuracy, data and privacy, licence and terms, how mature it is. Plain and fair. |
| `start` | "05  How to try <Name>" | Where to get it, in words (no web addresses spoken). One alternative by name if it helps people place it. End on the most related video ("Next, watch…"); the question "What should we explain next? Tell us in the comments. And for more on A.I. tools, like and subscribe." moves to right after the main point lands (RULEBOOK 5 Ending, 2026-11-14). The end card shows "Like and subscribe for more on AI tools" (Jabran, 2026-10-28: every video). |

Labels and the description's chapter lines always name the tool, never "it" (Jabran, 2026-10-29).

## TikTok cut (9:16, about 110–140 words, at most 60 s)
Generation 6, 2026-12-05: only when Jabran asks for a TikTok cut; then run new_video.py with `--tiktok`. Otherwise skip this section.
1. `answer`: "X is …", finished within 3 s.
2. `how`: what it does.
3. `use`: the best use.
4. `catch`: the main catch.
5. `ask`: the closing question, then "And for more on A.I. tools, like and subscribe."

## Build
1. Create the folders with `python toolchain/new_video.py whatis "<name>"`, and set `whatis` to "in progress".
2. Write `script.json` in each folder, as `[[id, label, [lines]]]` like the intros. Read `toolchain/README.md`.
3. Build the voice: `python toolchain/vo_build.py <dir>`. If a cut is too long, trim lines; never speed up the voice.
4. Write `scenes.html` timed to timeline.json. Then run `python toolchain/page.py <dir>`, check stills, and render to the path new_video.py printed.
5. **Visuals:**
   - Every board arrives whole, with anything not yet spoken dimmed; nothing is empty or header-only for more than about 1 s.
   - **Closed products:** text name chips only. No logos, no product screenshots or marketing images, no generated outputs. Draw labelled illustrations ("illustration"), and use made-up example data marked "example".
   - **Open-source topics:** README images and the repo's own logo are fine, with any licence or attribution noted in sources.md. The vetted logos in the Fix Found intros (`tools/<slug>/intro-youtube/logo.png`) can be reused, with their sources.md notes.
6. Make the thumbnail with `python toolchain/thumb.py whatis/<slug>/whatis-youtube "WHAT IS <NAME>?"`, without `--logo`. The headline is always "WHAT IS <NAME>?" (Jabran, 2026-10-29); thumb.py breaks the line after WHAT IS. Look at it, and make sure no word sits alone on a line.
7. Write `upload.json`:
   - **Title:** starts "What is X?" with a plain answer after it, ≤ 70 characters (e.g. "What is Ollama? Run AI models on your own computer").
   - **Description:**
     - The first line answers the question.
     - Then "In this video" bullets, the official link, and the repo link if there is one.
     - Add "Facts checked <date>", "Not affiliated with <company>", "Options to consider, not an endorsement.", "Narration: AI voice." and "Like and subscribe for more on AI tools." (just before the hashtags).
     - The last line is exactly 3 hashtags.
     - ≤ 4,800 bytes before chapters.
   - **Tags:** 15–20, plain words only, including "what is x" and "x explained".
   - **Fix Found intro link:** if the topic has a Fix Found intro, link it only if its `intro_publish_at` is earlier than this video's slot (check the dry run).
8. Run `python toolchain/qa.py whatis/<slug>`; it must print QA PASSED. Then run `.venv/Scripts/python publish_youtube.py whatis/<slug>/whatis-youtube --dry-run`.
9. Set `whatis` to "rendered" in one CRLF-keeping read-modify-write of index.json. **Don't upload**: the coordinator checks the video and queues it.

## Phone-readable text (Jabran, 2026-11-01: "Bigger font, for better visibility on phones")
Every video, every series, from now on. Viewers watch on phones.
- **YouTube cut (1920×1080):** no on-screen text under 36px, including source lines, labels and chips. Card headings at least 46px, table cells at least 36px.
- **TikTok cut (1080×1920), when there is one:** no text under 44px.
- **Fewer words:** at most 3 cards or 4 table lines on a board, and about 20 words on screen at once. If it doesn't fit, split it into more boards, one idea each. Never shrink text to fit.
- Details that don't fit (prices fine print, source lines) go in the description; keep one short "checked <date>" line on screen.
- Dimmed text must still be readable at phone size.
- **Check:** look at each board's still scaled to 640 wide. If you can't read every word at that size, it fails.

## Link Claude to the tools (Jabran, 2026-11-01: "How to link Claude to using those tools also")
Every video that names free or open-source tools shows how to connect Claude to them: an MCP server (Anthropic's docs, or the tool's own or a community server, with its repo link, checked real and active), Claude Code running the tool's command line or writing scripts, or the tool's API. Give one concrete route for the main tool, with a line on screen and the repo or docs link in the description. Say plainly if no connection exists or a server is community-made. Warn that connected tools can act on your files: start with test data.

## Free resources (Jabran, 2026-11-01: "Always include free resources that can be used, githubs etc")
Every video, every series. Show at least one free option on screen in the tools or budget scene, and say it aloud. In the description, add a "Free resources" list with direct links: GitHub repos (check the repo is real and active, and note its licence), free tools, official docs and tutorials. A free tool must really be free for this job: say so if it needs a graphics card or setup.
