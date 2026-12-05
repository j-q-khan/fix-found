# Writer brief: Copilot Agents series, shared by every part's writer, 2026-12-03

> **Generation 6 (2026-12-05, RULEBOOK): YouTube only.** No TikTok script, no TikTok boards, no TikTok anything in Parts 2–3 (the index entries have no `"tiktok": true`). Ignore every TikTok line below and in the model scripts.
>
> **Generation 5 (RULEBOOK, "into the playlist"), on top of every Generation 4 rule.** These override anything older in a skill, prompt, model script or the brief this one is modelled on (`WRITER-BRIEF-agentforce.md`):
> - **Generation 4 opening, 0–5 s:** the answer or result, said and on screen (a drawn board labelled "Example output"). **Step 1 starts by 15 s,** with at most one sentence between, which may fold in the roadmap as a clause. No "who this is for" line, no roadmap board, no recap, no "In the last video…".
> - **Disclosure:** description only (the kit does it). Never spoken, never on a board.
> - **Mini-hook at every chapter change:** the chapter's last line names the next problem. Chapters are named for the problem solved or the step done, never a label.
> - **Mid-video, right after the main result (about two-thirds in):** the specific question about the viewer's situation, "Tell us in the comments.", "And for more on A.I. tools, like and subscribe." Then the bonus tip, the files line, and the last line. Nothing in the last 20 seconds sounds like a wrap-up.
> - **Generation 5 last line.** Parts 1–2: "In the next video, we'll…; it's next in the playlist.", naming the next part's job. Part 3 is the last part: "The whole series is in the playlist, in order."
> - **Length (this series):** 3–5 minutes, about 550–900 spoken words, 7 minutes at most (about 1,270). This wins over RULEBOOK §7's "5–9 minutes". A part that needs longer is split, never clipped.

Read `guide/creator-series-kit/RULEBOOK.md` and every file it names before anything else: STANDING-RULES.md, HUMAN-VOICE.md, VOICE-REWRITE-BRIEF.md, CRITIC-BRIEF.md (run its tests on yourself), WATCH-THE-BEST.md, IMAGES-AND-CODE.md, PIPELINE.md, VIEWER-PASS.md (above all "Timing is judged strictly BEFORE the render"). Also `.claude/skills/guide-video/SKILL.md` and `CLAUDE.md`. The repo is `C:\Users\throw\Documents\Claude\fix-found`.

**Your job:** write one part of the series "Copilot Agents" (slug `copilot-agents`). This is pipeline step 1, Write.
- The plan is `guide/copilot-agents-plan.md`, approved 2026-12-03 as **3 parts** (Jabran: "Yes, Part 4 is out for now"). Read its §2 (what changed), §3 (what each part covers), §4 (images), §6 (pronunciation). Part 4 (Examples) is dropped: never mention it.
- After you come a separate critic, a builder and the viewer passes. You build nothing.
- Posting is **AUTOPOST public when every gate passes, one video at a time** (Jabran, 2026-12-03: "Auto post"), so the gates are the only check before the public sees it. Don't cut a rule.

## Inputs
- **The fact sheet:** `guide/copilot-agents-facts.md`, checked 2026-12-03. Read its header on trust marks.
  - **[F] rows were fetched from Microsoft's own pages.** These carry the series. Support and pricing pages came back summarised: only the words in quotation marks are Microsoft's.
  - **[S] rows (1.9, 1.12, 4.15, 8.6) were never opened. Never speak an [S] fact, put it on a board, or put it in a copyable file,** unless you fetch that page yourself on your day and quote it.
  - **Disagreements:** read the "Corrections / disagreements" section. Where Microsoft's pages disagree (the path to Agent Builder, "Try it" vs "Preview", the Agent chat web part's licence), **describe the place, not one label**, or say plainly that Microsoft's pages differ.
  - **Re-check every spoken fact live on your day** (product names, click labels, prices) and date it in Sources. Write what changed under the fact sheet's Corrections heading (dated, URL, quote), and say so in your report.
- **Model series:** Agentforce (closest: an enterprise vendor's agent builder taught from docs, drawn boards, docs only), Microsoft Copilot (Part 5, Copilot Studio Agent: the same vendor), Claude Canva.
  - Scripts and reviews: `guide/agentforce-scripts/`, `guide/microsoft-copilot-scripts/`, `guide/canva-ai-scripts/`.
  - Viewer and final-pass reports: `guide/agentforce-kit/sheets/p01-viewer-pass.md`, `guide/agentforce-kit/p0N-viewer-pass.md`, `guide/canva-ai-kit/sheets/`. **Every Canva part failed its first viewer pass on a company or product name spoken without being explained.** See "Names".
- **Files you write:**
  - `guide/copilot-agents-scripts/part-NN.md`: create the folder, exactly one script in the file.
  - Your research notes: `guide/copilot-agents-research/part-NN.md`.
  - `guide/copilot-agents-github/part-NN/`: BUILD-PROMPT.md, CODE.md, SOURCES.md, and the files the viewer saves (listed per part below). These go to `ai-toolbox-prompts/copilot-agents/part-NN/`.
  - Watch research: a new `## Watch research` section in `guide/copilot-agents-facts.md`, one sub-heading per part.
- **Kit:** `guide/copilot-agents-kit/` (set up in parallel; you don't need it to write). **Thumbnails:** `guide/creator-thumbnails/copilot-agents/` (may appear while you write). Your first board carries the thumbnail's words.

## The three parts
| Part | Title (exact) | Level | Type | Phrases |
|---|---|---|---|---|
| 1 | Copilot Agents Explained: What They Are, Which Plans Get Them, and What They Cost | Novice | Review / what-is | "copilot agents" (257: for work, free), "microsoft 365 copilot agents" (92: licensing, overview), free (26), explained (18) |
| 2 | Copilot Agents Tutorial: Build Your First Agent in Agent Builder (No Code) | Novice | Tutorial | "copilot agents" (257), "copilot agent builder" (116), "copilot agent tutorial" (103), vs copilot studio (25, one chapter) |
| 3 | Copilot Agents in SharePoint: An Agent That Answers From Your Team's Files | Novice to Mid level | Tutorial | "copilot agents" (257: in sharepoint), "sharepoint agent" (106: tutorial, deprecated, pay as you go), in sharepoint (34) |

**Audience:** office workers and Microsoft 365 admins at small and mid-sized organisations who use Word, Outlook and Teams and have tried Copilot Chat, but have never built or used an agent. They don't know what an agent, declarative agent, instructions, knowledge source, grounding, licence, add-on, pay-as-you-go, Copilot Credits, Azure subscription, tenant, plugin or org catalog means. Part 3 steps up to Novice-to-Mid: say so once, out loud.

## Continuity
- No callback in any opening. Half a line may recall an earlier part later, where it helps.
- **Every video stands alone,** so every name is explained again at its first spoken use in every part.
- **Don't take a neighbour's scope.** Part 1 explains (what, who gets it, cost, what it can see); it doesn't build. Part 2 builds in Agent Builder, with one chapter on when to move to Copilot Studio. Part 3 is SharePoint.
- **Not GitHub Copilot.** Part 1 says once, early, that this is Microsoft's work Copilot, not GitHub Copilot (the coding tool).
- **Linked, not repeated:** Microsoft Copilot (playlist PLV4e8wxqvdpA; Part 5 Copilot Studio Agent, Part 7 Agent Flows), Agentic AI (PLNh8iZuV9vMk), Build AI Agents (PLOUgOGy8Z9Do, Part 1 What Is an AI Agent), Azure AI Foundry (PLUfXNW2JBRVM). Take URLs from `index.json` (`guide_youtube_url`, `guide_playlist`); never link a video that isn't public on your day.

## Testing, steps and safety
- **Docs only** (Jabran, 2026-12-03). No tenant, no sign-up, no sign-in. Every step comes from Microsoft's fetched pages; every output shown is labelled **"Example output"**. Our own captures are never used.
- Never show or name anyone's account, name or email; example data is obviously fake ("Contoso" is Microsoft's own sample name; prefer "Test Bakery", test@example.com, a made-up "Onboarding" site). Every site, document and user is made up.
- **What the agent can see comes before anything else** in every part (rows 2.15, 4.10, 4.11): an agent only answers from what the person asking can already open.
- **Licences in Microsoft's own words** (rows 3.1–3.3, 2.16): free Copilot Chat agents grounded in instructions and public websites; tenant data (SharePoint, files, connectors) metered by pay-as-you-go; email, people, Teams chats and meetings need the Microsoft 365 Copilot licence.
- **Prices move:** each is "was … when checked, on <the date you fetched it>", with the pricing page linked in the description. **No per-credit pay-as-you-go rate exists on Microsoft's pages: speak none.**
- **"Free" and "unlimited":** never, except in Microsoft's own fetched words ("included with Copilot Chat", "free to use").
- **SharePoint agents are not deprecated** (row 4.1): only the .agent file format is retiring. Say it in Microsoft's words, in Part 3 (and at most one line in Part 1).
- **Never say or imply** a product is unsafe or a bad deal without Microsoft's own words. No Reddit claims as facts. Never claim anyone used a tool in production.
- **No affiliation:** the kit footer says "Not affiliated with Microsoft." plus the trademark line and the rights line; keep them. No referral links.

## Names: explain every one at first spoken use, in every part
In its own sentence, sourced, before or as the name is first heard, with a chip on the board lit 0.7 s before the name: **Microsoft 365** (the work subscription with Word, Excel, Outlook, Teams), **Microsoft Copilot** (the work app, renamed from "Microsoft 365 Copilot app", row 1.1), **Copilot Chat** (the included chat), **Microsoft 365 Copilot licence / add-on** (the paid one), **agent** (row 1.2), **declarative agent** (row 1.4), **Researcher**, **Analyst**, **Agent Builder** (row 2.1; the pricing page also calls it "Copilot Studio Lite": say at most once), **Copilot Studio**, **SharePoint** (where a team keeps its files and pages), **OneDrive**, **Teams**, **Planner** (only if used), **Azure** (Microsoft's cloud, for the billing link), **Copilot Credits** (row 3.10), **pay-as-you-go**, **tenant** (your organisation's own Microsoft 365 space), **admin center**, **Plugins page** (row 1.3), **org catalog**, **Agent 365** (only if said), **GitHub Copilot** (only to rule it out). A term on a board counts as spoken.

## Images
- **Drawn boards throughout, labelled as drawn** (plan §4): Microsoft's Agent Builder, admin, SharePoint and Copilot Studio screenshots come from private repos and aren't cleared. Caption them "Drawn from Microsoft's docs" or "Drawn for this video". In `## Boards`, write `drawn:` before them. Never style a drawn board to pass as the real screen.
- **No logos or look-alikes:** no Microsoft four squares, no Copilot swirl, no SharePoint, Teams or Microsoft 365 icon. Products appear as white name chips. Topic objects: a pilot's cap, a robot helper, a folder tree, a clipboard.
- Click paths and menu labels are plain monospace text boards, quoted exactly, with the source in the caption.

## Narration: rules learned the hard way
- **Agentforce Parts 1 and 2 both failed the critic on names and asides stacked between commas.** Each new name gets its own sentence, said before it is used; never two comma-wrapped asides in one line. Words inside a board quote must be explained too, and every "linked" thing says where the link is.
- **Pronunciation (plan §6):** Copilot, SharePoint, Planner, Outlook, Excel, Teams, Azure, Agent Builder as written. **No line or board ever says how a name is pronounced.** Claude can't hear the audio.
- **Dotted abbreviations** (A.I., I.T., H.R., P.T.O.) are always followed by a comma or a full stop, never a word. Keep them few; list every placement in your report. Say "Microsoft 365", never "M365"; "Copilot Credits", never "C.C.".
- **No full stop in the middle of a long line**; join with a comma or "and".
- **Lines:** 20–45 words, flowing passages, no banned phrases.
- **Words to avoid:** "I'd pick", "pinned", and two-pronunciation words: read, live, lead, close, minute, record, content, present, console, separate, project, refuse, use (as a noun is fine), also inside hyphenated words. Traps in this series:
  - "**project**" (Project Delta Digest, project management): say "a team's work" or keep the word on a board only.
  - "**pinned**" / "pin" (admins pin agents, row 5.5): say "put at the top for everyone".
  - "**content**" (Restricted Content Discovery): the label on a board only; say "files and pages".
  - "**read**" permissions: say "can open" or "view access".
  - "**live**" anything: "switched on", "available".
- **Terms:** define every term before first use, in its own sentence, including board words.
- **Steps:** every step says where to do it and what you'll see.
- **Saved files:** every file the viewer saves says where its text comes from and how to save it (Notepad: Save as type set to All files; Mac: TextEdit switched to plain text first).
- **Caption keys:** long, specific phrases that appear in your script, never bare words or numbers. List them in your report; don't edit config.json.

## Boards
- Every heading says what the board is about, never a label. Every chip and caption is spoken.
- Board 1 is the title's question with the result, labelled "Example output". Board 2 is step 1. No roadmap board.
- Chapter labels about 35 characters at most; six chapters at most.
- **Lighting:** every highlight lights no later than its own words; a name chip no later than its term. Items light in spoken order. If the board order can't match the narration, change the board.
- No board under 3 s; merge a flash into the next board.
- **Code boards:** a dark panel, the exact lines in monospace, a heading and one caption ("From Microsoft's docs" or "Example output"), nothing else. Instructions the viewer pastes count as code boards.

## Package
- Tags plain words, no dots, 15–20. Description plus chapters under 4,650 bytes. No `<` or `>` in the description or the build prompt.
- Check with `python -X utf8 guide/copilot-agents-kit/build.py N desc -q` once the kit and your script exist.
- **Full code layout:** never prose after a code block or between a heading and its block; instructions go inside the block as comments.
- **Free Claude build prompt (memory `claude-build-prompts`):** a prompt the viewer pastes into Claude to build that part's idea on dummy data, in the script's Claude build prompt section and `guide/copilot-agents-github/part-NN/BUILD-PROMPT.md`, kept identical.

## Watch first
- WATCH-THE-BEST.md: the top 2–3 YouTube videos for your part's phrase, with the global `watch` skill (transcripts first). Many will be dated (the old "Agents" page, no Plugins page, .agent files, older prices). Record each in the facts file's `## Watch research`. **Skip GitHub Copilot videos.**
- **Never name another channel** in a script, tag or file. Never use browser tools. Delete downloads after your notes are written.

## Part 1: Copilot Agents Explained
- **Phrase:** "copilot agents" / "microsoft 365 copilot agents" (licensing, overview). **Novice. Review / what-is:** what it is → problems it solves → what using one looks like → what it can see → which plan gets what, and what it costs → honest limits → verdict and the next step.
- **Result-first board:** drawn, "Example output": a made-up "Onboarding helper" agent in the Copilot app answering "How do I book holiday?" from a made-up team policy page, with the title's question "What are Copilot agents?". First line answers: an agent is Copilot set up for one job, with its own instructions and the files it should answer from (rows 1.2, 1.4).
- **Rows:** 1.1–1.8, 1.10, 1.11 (Planner Agent, licence line only), 2.1, 2.2, 2.8 (names of sources only), 2.13, 2.15, 2.16, 3.1–3.10, 4.1 (one line at most), 4.11, 5.1, 5.4 (one line on admins), 6.1, 7.1–7.2 (that templates exist), 8.1–8.3.
- **Problems first:** typing the same long prompt every week, hunting through SharePoint for the one policy page, new starters asking the same questions; said as things the viewer has felt.
- **What it can see, before cost:** "only surfaces organizational data to which individual users have at least view permissions" (4.11). Sharing an agent doesn't share its files (2.15).
- **Cost chapter:** three plain tiers in Microsoft's words: free Copilot Chat (instructions + public websites, 3.1), pay-as-you-go for work files (3.2, 3.9, Copilot Credits 3.10, an Azure subscription), and the Microsoft 365 Copilot licence (3.4: was $30.00 per user per month, paid yearly, when checked; Business 3.5 if its figures re-check with quotes on your day, else say "lower price for up to 300 users" only in the page's words). Copilot Studio credit pack (3.7) one line at most, as the step up. No per-credit rate.
- **Honest limits:** Agent Builder can't connect to outside services (2.13); not on mobile for building (2.2); admins may have switched agents off (1.7).
- **Mid-video question idea:** "Would your first agent answer your team's questions, or do a job you repeat every week?"
- **Bonus tip:** from the docs, e.g. start from one of Microsoft's templates (7.1–7.2) rather than a blank agent.
- **Files:** `copilot-agents-plan-checker.md` (one page: which tier you're on, what your agent needs to see, what to ask your admin), BUILD-PROMPT.md (Claude drafts a plain-language agent plan for Test Bakery's onboarding helper: job, instructions, sources, who can use it), CODE.md, SOURCES.md.
- **Last line:** "In the next video, we'll build your first agent in Agent Builder, step by step; it's next in the playlist."

## Part 2: Copilot Agents Tutorial
- **Phrase:** "copilot agent builder" (116: tutorial, guide, examples, upload files, best practices, vs copilot studio) / "copilot agent tutorial" (103: for beginners, creation). **Novice. Tutorial:** answer → steps → the mistake → check it worked → next. Part 1 (https://youtu.be/UTXacfTMsU0) explained what agents are and the plans; recall it in half a line at most, later, never in the opening.
- **Result-first board:** drawn from Microsoft's docs, "Example output": a finished made-up "Test Bakery onboarding helper" answering a new starter's question in the agent's chat, with the thumbnail words "BUILD YOUR FIRST AGENT / AGENT BUILDER · NO CODE".
- **Rows:** 2.1–2.11, 2.13–2.19, 2.21, 2.22, 3.1–3.3 (one line on what this agent costs to run: instructions + a public website = included with Copilot Chat), 6.1–6.6 (one chapter at most), 7.1–7.3. Read the Corrections section first (Plugins page path; "Try it" vs "Preview").
- **Steps, in order:** where Agent Builder opens (describe the place: the Plugins page in the Microsoft Copilot app, then New agent; also in Teams; not on mobile, 2.2–2.3) → Describe tab (type what you want, it fills name, description and instructions) → Configure tab: name (30 characters), description, instructions (8,000), knowledge: one public website (two levels, no query strings, 2.9), "Only use specified sources" (2.11), starter prompts, the Model setting (2.6) → test it in the test pane (don't name the tab; 2.7) → Create → share (only me / specific people; "Can chat" vs "Can edit"; sharing doesn't share files, 2.14–2.16) → update later (2.18).
- **The common mistake, from [F] rows:** uploading a file you wouldn't send to everyone, because "any user who has access to the agent also has access to the information in the file" (2.10). Or: sharing an agent with people whose licence can't use its sources (2.16).
- **Check it worked:** the test pane answers from the website you gave it and says where it found it; then the person you shared with can find it.
- **When to move to Copilot Studio (one chapter, short):** Agent Builder can't call outside services (2.13); Copy to Copilot Studio is in More options (2.19), copies don't follow later edits, uploaded files must be added again (2.20), needs a Copilot Studio or Microsoft 365 Copilot licence (2.21); Microsoft's rule of thumb (6.1, 6.6). Link Microsoft Copilot Part 5 (playlist PLV4e8wxqvdpA) for the Studio build.
- **Bonus tip:** start from a template (7.1–7.3) and change it, or type the job in plain words in Describe and let it fill the fields, then tighten the instructions.
- **Mid-video question idea:** "What's the one question new people on your team ask every single week?"
- **Files:** `onboarding-agent-instructions.txt` (a full instructions block for the made-up Test Bakery helper, under 8,000 characters, to paste into Instructions), `agent-test-questions.md` (ten test questions and what a good answer looks like), BUILD-PROMPT.md (Claude drafts name, description, instructions and starter prompts for the viewer's own agent from a few answers), CODE.md, SOURCES.md.
- **Last line:** "In the next video, we'll build an agent in SharePoint that answers from your team's files; it's next in the playlist."

## Part 3: Copilot Agents in SharePoint
- **Phrase:** "sharepoint agent" (106: tutorial, in teams, deprecated, cannot scan, pay as you go) / "copilot agents in sharepoint" (34: licensing, how to use, creating). **Novice to Mid level: say once, out loud, that this one goes a step further** (permissions, admin settings). **Tutorial.** Part 2 built an agent in Agent Builder; recall it in half a line at most, later.
- **Result-first board:** drawn, "Example output": a made-up "Test Bakery Team" site's document library with an agent answering "What's our holiday booking process?" from a made-up policy file, with the thumbnail words "AGENT FOR SHAREPOINT / ANSWERS FROM YOUR FILES".
- **Answer the "deprecated" search early (chapter 1 or the opening sentence after the answer):** SharePoint agents are not going away; "only the .agent file format is being retired" (4.1). From mid-November 2026 new ones are made with Agent Builder (4.2); old .agent files keep working until after March 2027 (4.1, 4.6) and each has an "Upgrade to Microsoft 365 agent" button, with no automatic upgrade (4.4).
- **Rows:** 4.1–4.13 (4.15 is [S]: never), 2.8 (SharePoint and OneDrive as sources), 2.12, 2.15, 3.2, 3.9, 5.1, 5.5, 5.6, 5.8–5.10, 4.14 (one line, only to tell "Copilot in SharePoint" apart from an agent). Read the Corrections section first: the Agent chat web part's licence wording disagrees between pages — say what each page says, or only the stricter one ("A Microsoft 365 Copilot license is required to use the Agent Chat web part", 4.13), and never guess.
- **Steps, in order:** what the agent can see first (4.10, 4.11: only what the person asking can already open; sharing the agent doesn't share files, 4.5/2.15) → who can make one (4.9: a Copilot licence or pay-as-you-go in the organisation, plus edit permission) → make one from a library (4.8: open the library, command bar, Copilot, Create an agent — check today's wording; it now opens Agent Builder, 4.2) → choose the files/folders as knowledge, test, share → put it on a page with the Agent chat web part (preview) (4.13) → what admins control: who can make and share agents (5.1), blocking and its current limit (5.6: blocking only affects Copilot Chat, not yet SharePoint), Restricted Content Discovery hiding a site from Copilot without changing permissions (5.8), Restricted SharePoint Search stops SharePoint being a source (2.12).
- **Costs, one short passage:** an agent grounded in work files is metered by pay-as-you-go unless the person has the Microsoft 365 Copilot licence (3.2, 3.9); upgraded agents follow Agent Builder's licensing (4.7). No per-credit rate.
- **The common mistake, from [F] rows:** an overshared site: the agent will answer anyone from any file they can open, so a salary sheet left open to "everyone" is an answer away (4.10, 4.11, 5.8). Fix the permissions first, not the agent.
- **Check it worked:** a colleague without access to a file asks about it and gets no answer from it.
- **Bonus tip:** from the docs, e.g. the four upgrade paths for old agents (4.3): plain questions about the current site can use Copilot in SharePoint directly; a repeated task can become a skill; custom Q&A upgrades to a Microsoft 365 agent.
- **Mid-video question idea:** "Is your team's SharePoint tidy enough that you'd trust an agent to answer from all of it?"
- **Files:** `sharepoint-agent-checklist.md` (before you build: permissions check, which library, who to share with, what to ask your admin; after: the test with a colleague), `sharepoint-agent-instructions.txt` (instructions for the made-up Test Bakery team-files agent), BUILD-PROMPT.md (Claude drafts an oversharing check list and agent instructions from a description of the viewer's site, no real data), CODE.md, SOURCES.md.
- **Last line (last part):** "The whole series is in the playlist, in order."

## When it's written
1. Run CRITIC-BRIEF.md's Q00, Q0 and the 14 questions on yourself, and fix what fails. Add Names: is every name explained at first use?
2. `toolchain/tts_lint.find` must return `[]`.
2b. `python -X utf8 toolchain/board_terms.py <your script>`: settle every flag (say it, explain it, or take it off the board).
3. List the caption keys the lead must add.
4. Don't write `parts/`, and don't run vo.

**When a fact changes on your day,** fix the copyable files too, and add it to the fact sheet's Corrections.

**Don't:** touch other parts or series, index.json, config.json or git. Don't install or run anything, sign up or sign in anywhere, make YouTube calls, or use browser tools. No personal name anywhere: write "the channel owner". No Upwork or "hire me".

## Report (under 250 words)
- the script path, spoken word count and estimated length
- the videos watched and what you took from each
- the images needed (all "drawn")
- the caption keys, and every dotted-abbreviation placement
- the facts that changed since 2026-12-03 morning, and open gaps
- your self-check results
