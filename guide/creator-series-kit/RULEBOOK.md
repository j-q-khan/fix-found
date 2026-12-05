# The AI Toolbox rulebook for guide videos

The one place every rule is stated and defined. Jabran, 2026-11-05: the thumbnail, series, topic-finding, watch-research, script, verification, length/voice/structure, video-verification and upload rules "must all be clearly stated and defined". Every agent brief starts with "Read the <role> list in guide/creator-series-kit/READING-LISTS.md, and only that." (2026-12-05: agents used to read the whole rulebook and every file it names, 66,000 words incl. 50,000 of COLOUR-RULES.md) Where a detail file is named, it holds the long form; this file wins on any conflict.

Each rule says **what** it is, **how** it's done, and **who checks** it.

## Generation 4: "straight to it" (2026-11-20)
Jabran, 2026-11-20: "we need to move new videos to all be Gen 4." The analytics export showed viewers leaving at 20–45 seconds in every generation and at every length, while the opening spent 10–45 s on setup (who it's for, the roadmap board, the spoken disclosure, the "last time" recap). These rules override any older line in a brief, prompt or plan; GENERATIONS.md has the record.
1. **0–5 s:** the answer or result (Hook, Result first).
2. **The first real step starts by 15 s.** Between the answer and step 1 there is at most one sentence, what you'll be able to do, with the roadmap folded into it as a clause. No "who this is for" line, no roadmap board, no disclosure, no recap.
3. **Disclosure: description only** (Jabran, 2026-11-20: "Put it in the description and be done with it"). Never spoken or shown on a board, in any part. This overrides every brief, prompt and plan that asks for a spoken disclosure line.
4. **Callbacks:** no "In the last video…" in the opening. The previous part is linked in the description and on the end screen. At most, half a line recalls it later, where the viewer needs it.
5. **Mini-hook at every chapter change:** the chapter's last line names the next problem ("That compiles, but the render still breaks. Here's why.").
6. **Chapters are named for the problem they solve or the step they do** ("Fix the render error"), never a label.
7. **Length:** as long as the topic needs, usually 5–9 minutes; never padded, never clipped. Fix videos stay short. A part over 10 minutes is split.
Scripts that passed the critic before 2026-11-20 stay generation 3: their lead sets `"generation": 3` in the index entry before upload.

## Generation 5: "into the playlist" (2026-11-24)
Jabran, 2026-11-24, on Gemini's finding that playlist viewers watch far longer: "Sure." Generation 4's rules all still hold; these are added.
1. **Last line:** "In the next video, we'll…; it's next in the playlist." It stays the last line, and the next part is still named. The last part of a series says instead where the whole series is: "The whole series is in the playlist, in order."
2. **Description:** `publish_youtube.py` puts "▶ The whole <series> series, in order: <playlist link>" under the first paragraph, above "Show more", from the entry's `guide_playlist`. So **the series playlist exists and `guide_playlist` is set before Part 1 uploads** (series-playlists: check Jabran hasn't made it first).
3. **End screens and pinned comments stay manual:** the API can't set either. Jabran does them once a week, on the top 5 videos by views only.
**Future series only** (Jabran, 2026-11-24: "Just keep it to future videos series"). Every series already in the index on 2026-11-24 stays generation 4 to its last part; its entries carry `"generation": 4`. A new series' entries get no generation field, so the upload stamps 5 and adds the playlist line.

## Generation 6: "YouTube only" (2026-12-05, current)
Jabran, 2026-12-05: "every kind of series should only produce tiktok if specified, otherwise makes YouTube only." Generations 4 and 5 still hold; these are added. Nothing a YouTube viewer sees changes.
1. **YouTube only by default, for every kind of video** (guide, intro, how-to, compare, What is…, vs). No TikTok script, TikTok boards, TikTok voice-over, page, render or TikTok checks.
2. **A TikTok cut only when Jabran asks for one.** The lead then sets `"tiktok": true` on that index entry, and every TikTok rule below applies to that video only.
3. **Short builders:** boards builder → page builder → render-check agent, each fresh, handing over through `sheets/pNN-build-notes.md` (guide-video skill, PIPELINE.md). A viewer FAIL starts a fresh fix agent; the old builder is never resumed.
Entries pinned with `"generation": 5` or lower keep their old rules. A new entry gets no generation field, so the upload stamps 6.

---

## 1. Thumbnail rules
| Rule | Definition | Checked by |
|---|---|---|
| The title's question goes big | The thumbnail carries the title's question or key phrase in 2–4 big words (5–6 only when the key words stay big). This beats the generic "don't repeat the title" advice. | lead, by looking at `sheet.jpg` |
| Phone-readable | Words are readable at phone size: 36px-equivalent or larger at 1280×720, high contrast, yellow key words on the dark edge of the gradient, never over the bright centre. | lead |
| Series colour | Each series has one bright, saturated three-stop gradient, never grey (COLOUR-RULES.md hue table; steel grey banned, sky cyan fine). The video boards use the same gradient and key-word colour, so the video matches the thumbnail. | lead, viewer pass |
| Fresh vector objects | One or two topic objects per thumbnail (a camera, a plug, a shield…) drawn flat, in a colour that is never the background's hue. No faceted, low-poly, "3D-printed triangle" objects. | lead |
| Contrast for Fix videos | A Fix video's thumbnail may show the problem next to the fix: a drawn red error mark or broken object beside a drawn clean, working one. Still drawn vector objects, never screenshots. | lead |
| Unbranded | No logos of any product, no faces, no names, on AI-voice videos. | lead |
| Part badge | "Part N of M" badge in the series style; 1280×720 JPEG under 2 MB. | thumbs2.py |
| Made before scripts | Thumbnails are made for the whole series once titles are OK'd, so writers and builders match them. | lead |

## 2. Series rules
| Rule | Definition | Checked by |
|---|---|---|
| Specific tools only | A series is about one strong open-source repo or official dev tool (active releases, clear licence), never generic "AI tips". | lead, Jabran at title OK |
| Built on search | 6–11 parts, each title built on a phrase people actually search (section 3), ordered beginner to advanced, with the Claude/MCP part near the end. | lead |
| Audience per part | Every part names its level: Novice, Mid level or Expert, set from the search phrase ("what is", "vs", "for beginners" → Novice; "API", "Kubernetes", "operator" → Mid). The series says out loud when the level steps up. | writer, critic Q11 |
| One colour, one look | The series' gradient and objects on thumbnails and boards; the common layout (brand corner, chapter label, caption style) stays the same across all series. | builder, viewer pass |
| Callbacks | Gen 4 (2026-11-20): no callback in the opening. Part 1 has no previous; other parts may recall the last part in half a line later in the video, where it helps, and the previous part is linked in the description and end screen. Every part but the last closes with "In the next video, we'll…". The last part closes the series in a sentence. | critic Q7 |
| Files to copy | Every part gives the viewer something to use: a working script, config, checklist or template in Full code, plus the free Claude build prompt. All pushed to the public repo `j-q-khan/ai-toolbox-prompts/<series>/part-NN/` before upload. | critic, lead |
| Playlist and pathways | Every series gets a public playlist in part order with an SEO title and description; from ComfyUI on, each video's description carries the playlist link and previous/next links. | lead at upload |
| Re-upload protection | From 2026-11-13 (Jabran: "new videos only"), every new part's index entry sets `"watermark": true`, which `toolchain/page.py` turns into a faint @TheAIToolboxChannel in the bottom-right corner for the whole video. Set it before the builder runs, never after a viewer pass. Finished videos are not re-rendered. On TikTok (9:16) cuts it sits top-left under the brand line (`.v #handle` in common.css), and that is correct (Jabran, 2026-11-13: "keep it there"). | lead, viewer pass |
| Five videos at a time | Steps 4–8 of the pipeline run on at most five videos at a time across all sessions (Jabran, 2026-12-05: "update to up to 5 at a time"; was three from 2026-11-13). This wins over any saved prompt, kit README or brief that still says three. One part at a time within a series. Before a builder starts, count the build, vo, page and render processes and the render queue; renders still go one at a time through `toolchain/render_queue.py`. | lead |

## 3. Topic-finding rules
| Rule | Definition | Checked by |
|---|---|---|
| Measure demand | YouTube and Google autocomplete for "<tool> …", "<tool> vs", "<tool> tutorial", "<tool> docker", plus the a–z suffixes, dated. Autocomplete shows a phrase is searched, not how often; say so. | scout |
| Measure competition | `yt-dlp "ytsearch10:<phrase>" --flat-playlist --print "%(title)s \| %(view_count)s \| %(upload_date)s"`. Favour phrases where the top results are old, non-English, off-version or thin. | scout |
| Repo health | Stars, licence, latest release and date, last push, from the GitHub API, dated. Milestone/RC tags are not "latest stable"; find the real one. | scout |
| Titles | Tool name + version where people search it ("openHAB 5", "v0.8") + a clear problem phrase ("How to…", "… vs …", "… Explained", "… Tutorial"). Fix videos: the exact problem as people type it + the benefit ("Claude Code Rate Limits: How to Fix Session Cutoffs"). | lead, Jabran |
| Find the friction (2026-11-14) | Besides tool-name autocomplete, look for where people are stuck mid-task: exact error messages and sticking points in the tool's GitHub issues and discussions, Reddit and forum threads, and our own video comments (read from Studio or by Jabran; no extra A.P.I. calls). Check each phrase with autocomplete as above. Prefer one problem solved completely over a broad tour; every series plan says which parts are Fix videos. | scout, lead |
| Fairness in comparisons | Each project's claims in its own words; prices from official pages with the date; licence terms stated plainly (open core, source-available, closed edition). | critic |
| Jabran OKs titles | No script is written before he has said yes to the title table. | lead |

## 4. Video-watch research rules (WATCH-THE-BEST.md)
| Rule | Definition | Checked by |
|---|---|---|
| Watch the top 2–3 per part | Pick by views for their age, the last 2 years where possible, 3–25 minutes, no Shorts. Watch with the global `watch` skill: transcript first, at most 30 frames at 512px. | writer |
| Record the pattern | In the fact sheet, per video: URL, views, date, length; the hook word for word; structure and chapter order; pacing; style (screen recording, slides, face); what it gets wrong, leaves out or leaves dated. | writer, critic |
| Record the SEO | Title pattern, first two description lines, every tag, chapter titles, hashtags. Then write our "SEO for our part": 15–20 true tags, a keyword-first description opening, chapter search words. No channel or person names in tags. | writer, critic |
| Record how they talk | 3–5 delivery moves: how it greets and gets to the point, signposts, explains a hard idea, reacts to the screen, where it slows down. | writer, critic |
| Learn from the videos, not about them | Read the full transcripts right before writing and keep them open; write our opening, transitions and ending with the reference moment beside them; if ours is stiffer or more "written", redo it. | writer, critic Q00 |
| Never copy, never name | Take the shape, never the sentences. Never name another channel in a script. Delete downloads after the fact sheet is written. | critic |

## 5. Script-generation rules (HUMAN-VOICE.md, IMAGES-AND-CODE.md)
| Rule | Definition | Checked by |
|---|---|---|
| Format | Format v2: title, `Audience:` line, YouTube script (answer lines, then `"NN  Chapter"` labels and `- ` spoken lines), TikTok script (only when the entry has `"tiktok": true`, Gen 6), `## Boards`, Learn more, Free resources, Full code, Claude build prompt, Sources (dated, every bullet with a URL), Reasoned-not-sourced, Listen for. | critic |
| Hook | The first sentence answers the title (the answer, verdict or result), then keeps going. | critic Q13 |
| Result first | From 2026-11-14: within the first 5 seconds, the finished result is on screen (the working output, the finished model or print, the end screen, a real screenshot of it) before any setup, and board 1 pairs it with the title's question. The viewer sees what they'll get before being asked to sit through how. | critic, viewer pass Q1 |
| Roadmap | Gen 4 (2026-11-20): no roadmap board and no separate roadmap sentence. One clause, inside the one sentence before step 1, says what's coming ("three steps, starting with the setting most people miss"). The first real step starts by 15 s. The full list lives in the description's chapters. | critic Q14 |
| Who it's for | Within 20 seconds: who this is for and what they need first (installed software, an account, a terminal), with links for what they lack. | critic Q3 |
| Problems it solves | Review and "what is" parts explain, before the tool, the real problems it solves for this viewer, as things they've felt. | critic Q5 |
| Passages, not beats | Spoken lines of 20–45 words that run on with "and / so / then / which means / because". Average at least 20 words a line; never two lines under 12 in a row, except the ending. The opening is one 3–4-line passage with no hard stop. | critic Q0 |
| Why → what → what you'll see | Every step says why it matters to this viewer, then what to do and where, then what appears when it worked, then the common mistake if there is one. | critic Q4, Q12 |
| Every term explained once | In its own sentence, with an everyday comparison where it helps; never a glossary aside squeezed into a sentence. | critic Q2, Q5 |
| No labels read aloud | No "Tip:", "Trap:", "Previous:", "Next:", "Insider tip:", "Next level:". | critic Q2 |
| No LLM sentences | None of: "let's dive in", "it's worth noting", "whether you're a… or a…", "it's not just X, it's Y", "think of it as" by reflex, "the magic happens", seamlessly, robust, leverage, delve, unlock, empower, powerful, game-changer, reflex triplets, a tidy wrap-up after every point, a rhetorical question every chapter. Also "simply", "just", "obviously", "easy", "in today's video". | critic Q00 |
| Keep them watching | After the hook, an open loop the video closes where promised; **a mini-hook at every chapter change (Gen 4): the chapter's last line names the next problem**; a pattern interrupt about every 45 seconds (a question to the viewer, a "most people get this wrong", a before/after, a one-line recap, a board-type change); slow down at the hard step with a line of reassurance. | critic Q13 |
| Structure by type | Fix (2026-11-14, one sticking point solved completely): the error gone or the result working, on screen → why it happens, in about 30 seconds → the steps → the common mistake → check it worked → bonus tip → next video. Tutorial: answer → who/needs → steps → the mistake → check it worked → next. Comparison: verdict by type of person first → what each is → the 3–5 deciding differences → dated prices → who picks which. Review/what-is: what and who for → problems it solves → using it → honest limits → verdict and the alternative. Explainer: comparison first → what's going on → why it matters → example → the mistake. | critic Q13 |
| Six chapters at most | Cut ideas, never explanation. Moved detail goes into Full code or a checklist. | critic Q8 |
| Boards in the script | `## Boards`: one line per board, `id \| heading \| what's on screen`, YouTube, then TikTok only when the entry has `"tiktok": true` (Gen 6). Every heading says what the board is about, never a label ("The short answer", "Summary", "Recap", "So far", "Overview"). The first board is the video's question with the result; the second is step 1 (Gen 4: no roadmap board). Chapter labels name the problem solved or the step done ("Fix the render error"). Each board's text matches the lines spoken over it. | critic Q14, viewer pass |
| Real screenshots | Every described screen shows a real screenshot found online (docs, repos, release notes), downloaded and credited by the lead before the build, cropped to the spoken-about part with the control boxed, logo cropped, current UI. Drawn only when none exists, and the fact sheet says where it looked. | lead, critic Q14, viewer pass |
| Code shown plain | A code board is a dark panel with the exact Full code lines in monospace at 40px+, a heading and one caption, nothing decorative. Output is shown the same way, labelled "Example output" when not run. | builder, viewer pass |
| Facts | Every spoken fact from the repo, official docs or official pricing pages, dated in Sources; "was … when checked" for prices; never "used in production"; nothing run unless Jabran OKs a Docker demo with dummy data. | critic |
| TTS | Dotted abbreviations (A.P.I.); no two-pronunciation words (read, live, lead, close, minute, console, separate…, also inside hyphenated words); numbers spoken; the series' approved spoken spellings ("Vai-koon-jahh", "To-do-ist", "Open Bough", "Open Hab"); no abbreviation mid-line right before a new sentence; `toolchain/tts_lint.find` returns `[]`. | writer, critic |
| Captions | Every spoken command, version and number previews correctly through `toolchain/vo_build.written`; missing keys are listed for the lead to add to `config.json`. | writer, critic |
| Description safety | No `<` or `>` from Learn more down; description under 5,000 bytes with chapters; 15–20 tags of letters, digits, spaces, hyphens and apostrophes only. | critic, qa.py |
| Ending (2026-11-14) | **The call to action moves to the middle; the video ends on the next video.** Right after the main result lands (about two-thirds in), in one breath: the specific question (about the viewer's situation, e.g. "Are you hitting Claude Code's five-hour limit, or does your work fit inside it?", never "let me know what you think"), "Tell us in the comments.", "And for more on A.I. tools, like and subscribe." Then the rest of the video, the bonus tip, the files line, and the **last line is the next-video sentence** ("Now that it's working, the next video shows…"). The last part of a series ends on the playlist or the most related video instead. Nothing in the last 20 seconds sounds like a wrap-up: no recap, "that's all", "in conclusion", "thanks for watching". The same question goes in the upload report for the pinned comment. | critic, viewer pass Q10 |
| Bonus tip | Near the end, one practical shortcut for applying what the video taught (sourced from the docs, never invented), said like a person, never labelled "Tip:". | critic |
| TikTok | Gen 6: only when Jabran asks and the entry has `"tiktok": true`; otherwise none. Then: the same voice in about 60 seconds: the answer, two or three explained points, where the files are, like and subscribe. The pronunciation line where the series has one. | critic Q10 |

## 6. Script-verification rules (CRITIC-BRIEF.md)
| Rule | Definition | Checked by |
|---|---|---|
| A separate agent | The critic is never the writer. It gets CRITIC-BRIEF.md and the files, nothing ad hoc. | lead |
| Order | Q00 banned phrases and the side-by-side reference test → Q0 flow numbers → the 14 questions → assumptions → facts live → copyable files → mechanics → the Boards section. | critic |
| Voice first | A part that fails the read-aloud test fails, however good the facts are. For every failing line the critic writes the full replacement, not a note. | critic |
| Side-by-side | The critic puts the reference video's opening next to ours; if a viewer could tell which was machine-written, ours fails. | critic Q00 |
| Assumptions | Everything the script assumes the viewer has or knows is listed; each is explained, linked or cut. | critic |
| Facts live | Every spoken fact re-checked against the live source on the day; prices re-fetched; versions confirmed against the release list. | critic |
| Copyable files | Every line of every script and config: commands, flags, paths, versions, quoting, `set -euo pipefail`, no secret printed, nothing left on disk after an error, test-only stated. Parse YAML/JSON/CSV, `bash -n`, `py_compile`; run only on fake data in the scratchpad. | critic |
| Output | A fresh `REVIEW-part-NN.md` with verdict, Q00/Q0 numbers, the 14-question table, assumptions, numbered exact replacements; all applied; BUILD-PROMPT.md and CODE.md kept identical to the script. | critic |
| Fail routes back | A fail goes to the writer, and the critic runs again. | lead |
| Board words (2026-12-05) | `toolchain/board_terms.py <script>` runs on the `## Boards` section before any build: jargon on a board not yet spoken, a defined term shown before it is said, mixed spellings outside quotes, "Part N" without its series. The writer runs it on itself; the critic settles every flag in the REVIEW. | writer, critic |

## 7. Video length, audience, voice, tonality and structure rules
| Rule | Definition | Checked by |
|---|---|---|
| Length | **Gen 4 (2026-11-20): as long as the topic needs, usually 5–9 minutes; never padded, never clipped.** The 2026-11-20 export (videos compared only with others posted the same days) showed no reliable retention gain from shorter videos, and viewers left at 20–45 s at every length, so the opening is what's fixed, not the length. Fix videos stay short: one problem, solved. A part that would run over 10 minutes is split into two. Ruth reads about 182 words a minute: 5–9 minutes is about 900–1,650 spoken words. TikTok about 60 seconds. | critic, kit |
| Audience | **Novice:** the problem before the tool, every term in its own sentence with a comparison, exactly where to click and what appears, one path only, reassurance at the slow or scary steps. **Mid level:** skip the basics with one link, explain why this way beats the obvious one, trade-offs and gotchas, faster. **Expert:** straight to what's new or non-obvious, limits, defaults, security, comparisons, every claim sourced. One level per video. | writer, critic Q11 |
| Voice | A calm, friendly guide who has set this up before and wants you to get it right first time, talking to one person: "you", "we", "let's", contractions, "here's why", "don't worry if", "what I do is", "you'll see here". Never named, never a salesperson, never a lecturer. **Written against monotone delivery** (a viewer called the voice monotone, 2026-11-14): the A.I. voice only sounds varied if the script is, so mix short lines with longer ones, put a question or a contrast every few lines, and never run three statements of the same length and shape in a row. The critic reads a chapter aloud and fails a flat run. | critic Q1 |
| Tonality | Enthusiasm where it's true ("a ton of useful features", "this is the part I love"); plain honesty about limits; no hype words; no words that make a stuck viewer feel stupid (simply, just, easy, obviously). | critic Q00 |
| Structure | By video type (section 5), in six chapters at most, each chapter linked to the next in a sentence, callbacks at the start and end. | critic Q6, Q7, Q13 |
| Pronunciation | Hard names get a spoken spelling Jabran has approved by listening to synthesised candidates; **Vikunja is always spoken "Vai-koon-jahh"**, in every Vikunja video (Jabran picked it from samples, 2026-11-06: "Use this pronunciation for all Vikunja videos, I should not have to remind you over and over again"); caption key "Vai-koon-jahh" → Vikunja. **No video, in any series, says how a name is pronounced** (no "by the way, it's pronounced…" line or board; Jabran 2026-11-06 and 2026-11-07: "The video better not have a line saying how to pronounce!"). Vikunja Part 1, already live, is the only exception. The critic and both viewer passes fail any such line. Claude never asserts it heard a pronunciation right. | lead, Jabran |

## 8. Video-verification questions (VIEWER-PASS.md)
A separate agent, never the builder, goes through the built page before the render and the final MP4 after it, from 0:00 to the end as a first-time viewer, and answers these at every board. One "no" is a FAIL: no render, no showing Jabran, no upload until it's fixed and the pass runs again.
1. **0:00–0:15 (Gen 4):** Is the answer or finished result on screen and said within the first 5 seconds? Does the first real step start by 15 s, with at most one sentence between (no "who this is for", roadmap board, disclosure or "last time" recap)? Is the first board the video's question, not a label? Is the video 10 minutes or less?
2. **Every board:** Does the heading say what this board is about? Does the on-screen text match what's being said right now? Would a viewer say "what?", "why are we here?" or "what does that mean?"
3. **Every described screen:** Is the real screen shown, cropped and highlighted to the part being spoken about?
4. **Every code board:** Plain panel, real code, readable?
5. **Every chapter change:** Did the last chapter end on a mini-hook naming the next problem, and does the chapter label name the problem or step?
6. **Every step:** Did it say where to do it and what you'll see?
7. **Every new term:** Was it explained before or when it was used?
8. **Audio:** Any line cut short or garbled (listen check), any gap over 2 seconds, any card lighting after its words?
9. **Flow:** Does it sound like a person talking in passages, not reading bullet points?
10. **Ending:** Did the question and like-and-subscribe come right after the main result, mid-video? Is there a bonus tip? Is the last line the next-video sentence, with no wrap-up in the last 20 seconds?
11. **Anything else a viewer would notice:** overlaps, text past the edge, a placeholder, a wrong date, a logo, a name, a cartoon where a screenshot should be.
The report (`sheets/pNN-viewer-pass.md`) has the verdict, the viewing sequence table, every "no" with timestamp, text and the exact fix, and what couldn't be judged (pronunciation).

## 9. Video-upload rules
| Rule | Definition | Checked by |
|---|---|---|
| Generation (2026-11-18) | Every video records the rule set it was made under, as `"generation"` in its index entry. `publish_youtube.py` stamps the number from `config.json` at upload; a part scripted before a rule change keeps its old number, set by the lead before upload. GENERATIONS.md lists each generation and what changed. | publish_youtube.py, the lead |
| Approval | Nothing uploads unless Jabran has approved the render, or has said that series goes straight public. The index status `render approved` is the switch; `publish_youtube.py` refuses anything else. | publish_youtube.py |
| Order | Series in the order Jabran set; within a series, part order. | lead |
| One upload job | One upload process at a time, holding the upload lock; before starting one, check the process list for an older job and kill it. Never stack replacements. | lead |
| What goes up | Title, description (keyword-first opening, chapters, files/Sources links, "Facts checked <date>", "Narration: AI voice", like-and-subscribe line), 15–20 tags, thumbnail, captions file, category, language. Synthetic-media flag off. | publish_youtube.py |
| Rights line | From 2026-11-13, every new description footer carries "© The AI Toolbox. Prompts in the GitHub folder are free to use (MIT licence); please don't re-upload this video." It counts toward the 4,650-byte limit. | build.py footer, lead |
| Pinned question | From 2026-11-14: the upload report hands Jabran the video's specific closing question, ready to paste, for him to post and pin in Studio (the A.P.I. can't pin, and posting costs quota). Never post comments via the A.P.I. | lead |
| Visibility | From 2026-11-30 ("schedule them to show one at a time, every two hours"): every approved series video uploads private with the next free slot (`config.json` → `youtube.schedule_guide`: hourly, 09:00–23:00 New York, 15 a day, shared by every kind of video; widened 2026-11-30: "the standard process should allow 15 videos to post the same day just 1-2 hours apart"), and YouTube makes it public then. `make_public.py` skips `scheduled` entries; never make a scheduled video public by hand or by script. Before editing an uploaded video, check its live privacy first. | publish_youtube.py, make_public.py |
| Quota | 10,000 units a day, reset at midnight Pacific (03:00 New York). Captions cost 400, thumbnail 50, update 50, playlist item 50; about 18 full uploads a day. When it runs out, wait for the reset, probe with captions.list, repair private videos only, carry on. Studio uploads cost nothing. | upload script |
| Playlist and pathways | After a series' uploads: its playlist in part order with the SEO title and description (use Jabran's if he made one; never a duplicate), then the playlist/previous/next block in each description. | lead |
| Repo push | The series' folder in `ai-toolbox-prompts` is pushed before the videos go live, so the description links open. | lead |
| TikTok | Only when the entry has `"tiktok": true` (Gen 6): the TikTok cut is handed to Jabran by path; posting is manual. | lead |
| After upload | `index.json` records URL, visibility, date and playlist; `sync.py` may commit the index; nothing else is committed unless asked. | lead |
