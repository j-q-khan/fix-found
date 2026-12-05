---
name: guide-video
description: Make one part of a guide series (Vikunja, OpenBao, openHAB, LibreChat…) correctly, end to end, through the gated pipeline. Trigger: /guide-video <series> <part>
---

# Guide video: one part, through every gate

This is the only way a guide part gets made. Rewritten 2026-11-05 after a day of "I forgot" failures; the old text is in `SKILL-2026-11-01-old.md` for its series notes (budget tiers, thumbnails, phone text), which still apply.

**Read first, every time:** `guide/creator-series-kit/RULEBOOK.md` (the nine rule sections) and the files it names. Every agent brief starts with "Read the <role> list in guide/creator-series-kit/READING-LISTS.md, and only that." (2026-12-05: agents used to read the whole rulebook and every file it names, 66,000 words incl. 50,000 of COLOUR-RULES.md)

## Before any part of a series
- `guide/<series>-plan.md` exists with titles Jabran has OK'd, a search phrase per part, an audience level per part, and the series colour.
- Thumbnails in `guide/creator-thumbnails/<series>/`, made with `guide/creator-series-kit/thumbs2.py`.
- A kit in `guide/<series>-kit/` (copy the newest kit: README, build.py with the 600 s YouTube cap, helpers, extra.js) and index.json entries for every part.
- **YouTube only (Generation 6, 2026-12-05):** the kit's `build.py` sets `YT_ONLY = not E.get('tiktok')`, so no TikTok cut is written, built or rendered unless Jabran asked for one and the entry has `"tiktok": true`. **A kit copied from an older kit has no such switch** (its `build.py` always builds TikTok, and `new_video.py` no longer makes the TikTok folder without `--tiktok`, so it fails): take `build.py`'s `YT_ONLY`/`CUTS`/`no_tiktok()` handling from `guide/copilot-agents-kit/build.py` before the first build.
- **Images cleared by the lead:** fetch the project's docs/help pages and repos, list every image, download the ones that show screens the parts describe into `guide/<series>-images/pNN/`, and write `CREDITS.md` with licence and source URL (IMAGES-AND-CODE.md). No builder starts without this.
- Pronunciation of the tool's name approved by Jabran from synthesised candidates, and its spelling in `config.json` → `caption_spellings`.

## The part, one at a time (PIPELINE.md)
Run one step at a time, one agent at a time (two if Jabran has allowed two), and never the builder checking its own work.

1. **Write** (agent, `VOICE-REWRITE-BRIEF.md` shape): watch the top 2–3 videos for the part's search phrase and read their full transcripts; write the script in format v2 with the `Audience:` line, the Generation 4 opening (answer in 5 s, step 1 by 15 s, RULEBOOK), passages not beats, the problems-it-solves chapter for review/what-is parts, the `## Boards` section naming the real screenshot for every described screen, plain code boards, the free build prompt and Full code, dated sources. No word cap. The writer runs the 14-question test on itself.
2. **Critic** (agent, `CRITIC-BRIEF.md`): Q00 banned phrases and the side-by-side reference test, Q0 flow numbers, the 14 questions, assumptions, facts live, copyable files, mechanics, the Boards section. It writes `REVIEW-part-NN.md` and applies its fixes. A fail goes back to step 1.
3. **Build to page, in two fresh agents** (Generation 6: long builders re-send 300k+ tokens every turn).
   - **3a. Boards builder:** `parts/pNN.py` from the Boards section word for word, `boards.md`, `build.py N vo` (the listen check must pass; a failing line goes back to the writer, not reworded by the builder). It ends by writing `sheets/pNN-build-notes.md`: what's done, files touched, open issues.
   - **3b. Page builder** (fresh; reads the build notes, not the history): `build.py N page`, stills checked and boards fixed, notes updated. Stops before render.
   - A viewer FAIL starts a fresh fix agent with the viewer report and the build notes. Don't resume the old builder.
4. **Viewer pass, pre-render** (a different agent, `VIEWER-PASS.md`): the built page as a first-time viewer, 0:00 to the end. FAIL goes back to 3 (boards) or 1 (narration).
5. **Render** (queued by the lead, in pipeline order): `python -X utf8 toolchain/render_queue.py <kit> N`. Renders run one at a time, strictly in queue order, and `build.py N render` refuses to run outside the queue (2026-11-06: Part 6 rendered before Part 5). Then a fresh **render-check agent** (reads the build notes) checks QA, ffprobe, stills and the `publish_youtube.py` dry run. Builders never write their own wait-for-render loops.
6. **Viewer pass, final** (the viewer agent): the MP4. FAIL goes back.
7. **Jabran** sees the MP4 paths and the listen-for words. Nothing is marked `render approved` until he says so, unless he has said this series goes straight public.
8. **Upload** (lead): one upload job at a time, with the upload lock, after a process check that no older job is alive; then the playlist in part order and the pathway links (series playlist, previous, next) in the description.

## What the lead does and doesn't do
- Writes briefs, clears images, adds caption keys, moves the index status, runs uploads.
- Doesn't hand-edit scripts or boards to get past a gate. If a gate fails, the step that owns the fix runs again.
- Reports to Jabran after each gate in a few lines: what passed, what failed and where it went back to.

## Keeping it moving (2026-12-05, Jabran: "Fix the fucking process", after hours with nothing rendering)
- **Lean briefs:** each agent reads only its list in `guide/creator-series-kit/READING-LISTS.md`. Keep briefs short: the role list, the part's files, the job, the report size. Never "read RULEBOOK and every file it names" again.
- **Watch every running agent.** Whenever you're waiting, arm one background check (Bash `run_in_background`, an until-loop of about 20 minutes) on the files the agent should be writing. If its files have stopped changing for 20 minutes and it hasn't reported, read its outputs on disk, then replace it with a fresh agent that starts from them. Don't wait for Jabran to ask "is it done?".
- **Never stop an agent while a render runs** without first listing `capture.mjs` / `ffmpeg` processes and checking what the stop could take down. On 2026-12-05 stopping a stuck builder killed Part 2's render parent mid-capture. If a render's parent dies, let the capture finish, then run `build.py N qa`.
- **Keep the pipeline full, up to 3 videos across sessions:** write part N+1 while part N is in its viewer pass or render; build two parts side by side in one kit when each agent touches only its own part's files. When a series' last part reaches render, claim the next series (`/next-series`) and send Jabran its titles stop at once, so the next scripts are ready when the renders end.
- **Upload the moment a part passes its final gate** (when Jabran has said the series posts at the gates), one upload job at a time.

## Series notes
`SKILL-2026-11-01-old.md` holds the earlier series' notes (3D Printing, Hack Your TV, budget tiers, titles and thumbnails, phone-readable text, free resources). They still apply where they don't conflict with the standing rules.
