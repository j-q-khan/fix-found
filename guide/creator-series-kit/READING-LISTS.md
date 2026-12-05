# Reading lists: what each agent reads, and nothing more (2026-12-05)

Jabran, 2026-12-05, after a day of 14% weekly credits for two uploads: "Fix the fucking process."
Every agent used to read RULEBOOK.md and every file it names before starting: about 66,000 words, 50,000 of them
COLOUR-RULES.md, which only the lead needs when picking a new series colour. Each of ~15 agents a day re-read it all.
Now each agent reads its own list below. **Every agent brief starts: "Read the <role> list in
guide/creator-series-kit/READING-LISTS.md, and only that."** RULEBOOK.md stays the full statement of the rules; this file
says which parts each job needs.

## Every agent, every role
- **Finish in one go and report.** Run every command in the foreground (the Bash tool allows up to 10 minutes per call).
  Never end your turn waiting on a background job of your own: on 2026-12-05 a builder finished its work at 09:37, then
  sat "waiting on its own background work" for an hour without reporting.
- **Don't re-read what you don't need.** Read a file's named section, not the whole file. Use Grep to find it.
- Never write a backticked command inside a shell heredoc (it runs). Never put a regex `\b` or `\.` through a shell
  heredoc into a Python file: write the file with the Write tool (2026-12-05: `\b` became a backspace).
- No browser tools. Kill anything you start. Touch only your own part's files; never shared kit files while another
  part builds in the same kit.
- Report in the word count the brief gives. The lead reads only the report.

## Writer
1. The series brief `WRITER-BRIEF-<series>.md` (it carries the series' names, facts rules, parts and traps).
2. RULEBOOK.md: the Generation 4, 5 and 6 blocks at the top, then §5 (script rules) and §7 (length, audience, voice).
3. HUMAN-VOICE.md, all of it (the voice is the hardest gate).
4. WATCH-THE-BEST.md.
5. One model script of the same series that already passed, and its REVIEW file. Not three series' worth.
6. Self-check: CRITIC-BRIEF.md's Q00, Q0 and the 14 questions only; `toolchain/tts_lint.find` → []; `toolchain/board_terms.py` → every flag settled.

## Critic
1. CRITIC-BRIEF.md, all of it.
2. RULEBOOK.md §5 and §6, and the Generation blocks at the top.
3. HUMAN-VOICE.md: only "Critic's read-aloud test" and "No LLM sentences".
4. The series brief's section for this part, the script, the writer's research notes.
5. The previous part's viewer-pass report, if there is one (it says what this series fails on).

## Boards builder (step 3a)
1. The kit's README.md and BUILDER-LESSONS.md.
2. VIEWER-PASS.md: only "Timing is judged strictly BEFORE the render".
3. The script's `## Boards` section and YouTube script; the previous part's `parts/pNN.py` as the model.
4. The series colour is already in the kit (`cpak.py` or the kit's board module). **Do not open COLOUR-RULES.md.**

## Page builder (step 3b)
1. `sheets/pNN-build-notes.md` (the handover).
2. VIEWER-PASS.md: only "Timing is judged strictly BEFORE the render".
3. The previous part's viewer-pass report (what failed last time). **Do not open COLOUR-RULES.md.**

## Viewer (pre-render and final)
1. VIEWER-PASS.md, all of it.
2. RULEBOOK.md §8 (the 11 questions).
3. The build notes, the script, the built page or MP4. A re-check after a fix reads only the changed boards and their neighbours.

## Fix agent (after a viewer FAIL)
1. The viewer-pass report and the build notes. Nothing else unless a fix needs it.

## Lead only
- COLOUR-RULES.md: only when picking a new series colour, and then only its "Hues in use" table.
- The whole RULEBOOK.md, CLAUDE.md, memory, the skills.
