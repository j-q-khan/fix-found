# Video generations (started 2026-11-18)

Jabran, 2026-11-18: "we need to start tracking which generation the video belonged to based on the changes we make going forward."

A generation is the set of rules a video was made under. When the rules change in a way a viewer would notice, the number goes up, so the weekend review can compare one generation's retention with the last.

**How it's recorded**
- `config.json` → `generation` holds the current number.
- `publish_youtube.py` writes it into the video's index entry as `"generation"` at upload, unless the entry already has one.
- **A part that was scripted before a change** keeps its old number: the lead sets `"generation"` in its entry before the upload.
- **Raising the number:** add a row below, bump `config.json`, and tell only the chats making videos (broadcast-only-active).

**Backfill.** Videos posted before 2026-11-18 were labelled by their first upload date. This is approximate, since a part built just before a change may be filed under the next generation.

| Gen | From | What changed |
|---|---|---|
| 1 | first videos to 2026-11-04 | Intros, how-tos, comparisons, early guide series. No standing rulebook. |
| 2 | 2026-11-05 | RULEBOOK and STANDING-RULES. Human voice, roadmap in 20 s, boards in the script, real screenshots, the gates (critic, viewer passes), listen check, watch-the-best, search-intent titles. Watermark from 2026-11-13. |
| 3 | 2026-11-14 | Engagement rules. Result on screen in 5 s, 3–5 min (7 max), like and subscribe mid-video, last line is the next video, bonus tip, Fix videos, pinned question. |
| 4 | 2026-11-20 | "Straight to it." Answer in 5 s, step 1 by 15 s, no roadmap board, "who it's for", disclosure or recap in the opening. Disclosure in the description only. A mini-hook at every chapter change, chapters named for the problem, length as needed (usually 5–9 min, 10 max, Fix short). Why: the 2026-11-20 export showed viewers leaving at 20–45 s at every length. Test: compare with gen 3 videos posted in the same weeks (average watch time, % watched). |
| 5 | 2026-11-24 | "Into the playlist." Last line: "In the next video, we'll…; it's next in the playlist." The series playlist link goes under the first paragraph of the description, above "Show more" (publish_youtube.py). The playlist is made before Part 1 uploads. Why: playlist viewers watch far longer (Gemini on the channel's analytics). Test: playlist traffic share and watch time per view, compared with gen 4 videos posted in the same weeks. |
| 6 | 2026-12-05 | "YouTube only." Every kind of video (guide, intro, how-to, compare, What is…, vs) makes the 16:9 YouTube cut only. A TikTok cut is made only when Jabran asks for one, marked `"tiktok": true` on the index entry. Builders are split into short fresh agents (boards → page → render check) that hand over through `sheets/pNN-build-notes.md`. Why: Jabran isn't posting TikToks, and TikTok work plus long builders were about a quarter of agent usage. Test: tokens per finished part compared with gen 5; YouTube retention should be unchanged (nothing a YouTube viewer sees changes). |
