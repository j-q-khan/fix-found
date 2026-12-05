# The pipeline for every guide video (from 2026-11-05)

One agent per step, and each step's output is a file the next step reads. Nothing skips a gate.

| # | Step | Who | Reads | Writes | Gate |
|---|---|---|---|---|---|
| 1 | Plan | lead + Jabran | search demand | `guide/<series>-plan.md` | Jabran OKs the titles |
| 2 | Write | writer | HUMAN-VOICE, WATCH-THE-BEST, the plan | script with `## Boards`, fact sheet, BUILD-PROMPT | writer's own 14-question test |
| 3 | Critic | critic | CRITIC-BRIEF | REVIEW file; fixes applied | all 14 questions yes, incl. the Boards section |
| 4 | Build | builder | the script, the kit, COLOUR-RULES | pNN.py, `boards.md`, vo (listen check), page, stills | listen check passes; stills checked |
| 5 | Viewer pass, pre-render | viewer | VIEWER-PASS | `sheets/pNN-viewer-pass.md` | PASS, or back to 4 (boards) / 2 (narration) |
| 6 | Render | lead queues it: `toolchain/render_queue.py <kit> N` (one at a time, in queue order; build.py refuses renders outside it) | | MP4s, QA | QA passes |
| 7 | Viewer pass, final | viewer | VIEWER-PASS, the MP4 | the same report, updated | PASS, or back to 6 / 4 / 2 |
| 8 | Jabran | Jabran | the MP4 | his word | his OK |
| 9 | Upload | lead | index status | YouTube, playlist, pathway links | one upload job at a time |

- **One series at a time, one video at a time** through steps 4–8, unless Jabran says otherwise (2026-11-05: two agents at most).
- **Steps 5 and 7 are never done by the builder.** Jabran: "I gave you a whole agent to watch for this".
- **A fail goes back to the step that owns the fix** and the gate runs again. No "it's minor, carry on".
- The lead doesn't hand-edit scripts or boards to get past a gate. That's what the agents and the files are for.
- **Builders are short-lived (Gen 6, 2026-12-05):** boards builder → page builder → render-check agent, each fresh, handing over through `sheets/pNN-build-notes.md`. Long single builders re-send 300k+ tokens every turn.
- **YouTube only (Gen 6):** no TikTok cut at any step unless the entry has `"tiktok": true`.

- **Lean and watched (2026-12-05):** every agent reads only its list in READING-LISTS.md; the lead watches each running agent and replaces one that goes quiet for 20 minutes; the next part is written while this one renders (guide-video SKILL, "Keeping it moving").
