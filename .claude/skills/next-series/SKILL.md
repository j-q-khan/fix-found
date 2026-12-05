---
name: next-series
description: Pick up the next guide series from the queue (guide/series-queue.json) and run it end to end from its saved new-chat prompt. Use when Jabran says "next series", "pick up the next series", "start the next one in the queue", or types /next-series.
---

# Next series

Jabran keeps a queue of ready-to-run guide series, each with a full prompt in `guide/<slug>-new-chat-prompt.md`. This skill claims the next one, so two chats never take the same series, then runs it.

1. **Claim it.** From the repo root, run:
   `python -X utf8 .claude/skills/next-series/claim.py`
   - It prints `CLAIMED: <name>` and `PROMPT: <path>`. The claim is recorded, so other chats skip it.
   - `QUEUE EMPTY` means every series is taken. Tell Jabran, and offer `/series-ideas` to find more.
   - If Jabran named a series ("pick up Notion AI"), don't claim the next one. Check `claim.py --list`; if his pick is `ready`, tell him and follow its prompt, and note it's yours by running `claim.py --release` on anything you claimed by mistake.
2. **Tell Jabran which series you claimed,** in one line, with its score.
3. **Follow the prompt file exactly,** from the line after `---`, as if he had pasted it. That includes every stop it names: the titles stop for his OK, hands-on testing only with his yes, and the posting question.
   - **Generation 6 overrides every saved prompt (2026-12-05).** RULEBOOK's Generation 6 block wins over any older line in the prompt:
     - YouTube only: no TikTok script, boards or cut unless Jabran asks for one (then `"tiktok": true` on the entry).
     - Copy `build.py` from `guide/copilot-agents-kit/`, which has the `YT_ONLY = not E.get('tiktok')` switch, whatever kit the prompt names. Still read the kit the prompt names for its lessons.
     - The builder step is three fresh agents (boards, page, render check), as in the guide-video skill.
     - New entries get no generation field, so they upload as 6.
4. **When the last part is public,** run `python -X utf8 .claude/skills/next-series/claim.py --done <slug>`.

To see the whole queue: `claim.py --list`. To add series, write the prompt (`.claude/skills/series-ideas/PROMPT-TEMPLATE.md` or the 2026-11-14 generator approach) and append an entry with `"status": "ready"` to `guide/series-queue.json` while holding `guide/.series-queue.lock`.
