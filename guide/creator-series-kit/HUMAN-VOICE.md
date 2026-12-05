# Talk like a person (every script, from 2026-11-05)

Jabran, 2026-11-05, after watching the redone videos: "The new videos are fine but I wouldn't subscribe with these. Human level of conversation is missing, very robotic. Says 'Previous...' without saying 'In the previous video we discussed...'. Very robotic!" Then: "Does not explain properly. Assumes a lot of things about the user." And: "It's not applying the style of speech from good videos, language etc."

This file overrides any brief that asks for terse lines, labels or packed chapters. When it conflicts with a word or chapter target, **cut ideas, not words per idea.**

## Length: no word budget (Jabran, 2026-11-05: "Screw the budget")
The old 600-word cap made writers clip sentences and drop explanations. It's gone. From 2026-11-14 the target is 3–5 minutes, 7 at the most (analytics: viewers leave long videos after about 1:10). That doesn't bring the word cap back: never clip an explanation; split a long part into two parts instead. Cut an idea only when it doesn't serve the viewer, never to hit a count. Every rule that said "≤600 words" or "cut to stay under 600" is overridden by this one. TikTok, made only when asked for (Gen 6), stays about 60 seconds.

## Flow: it can't be stiff (Jabran, 2026-11-05, after watching youtube.com/watch?v=bq5ape59wpQ: "Starts off so smooth", "OK, it can't be stiff", "I told you that at the very start")
What smooth sounds like, from that video's opening: one continuous thought that runs for 40 seconds without a hard stop. It introduces the thing through the speaker's own use of it ("an application I use to keep my life on track"), says what it is and why that matters ("deploy it on your own infrastructure and have complete control"), lists a few features with real enthusiasm ("it has a ton of useful features: you can set…, you've got…, you've got…"), says what this video will do and what you'll get ("I'm going to show you how to deploy this within Docker, I'll share my configs, we'll have a quick run through the configuration and then we'll see it up in action"), and moves on in the same breath ("so let's head over now and have a look").
Our scripts came out as one clipped sentence per bullet, each a separate beat: hook, stop; loop, stop; files, stop; callback, stop. That is the stiffness. So:
- **Write in passages, not beats.** A spoken line is 20–45 words and runs on with "and", "so", "then", "which means", "because". Lines under 12 words are allowed only for the ending lines and a deliberate punch after a long one. A critic counts: average words per line at least 20, and never two short lines in a row.
- **The opening is one passage, 3–4 lines, no stop between them:** what this is and what it does for you → what the video will do, in order → what you'll get → "so let's…". The hook still answers the title in the first sentence, but it keeps going instead of ending.
- **Enthusiasm is allowed and expected** where it's true: "a ton of useful features", "this is the part I love". Hype words that sell ("insane", "game-changer") are still out.
- **Read it aloud as one breath.** If you'd pause and restart between two lines, join them.
- **Never copy the reference's sentences.** Copy its shape.

## No LLM sentences (Jabran, 2026-11-05: "No unnecessary LLM sounding sentences either. LEARN from the videos you spend time watching!")
A real creator never says these. Cut them on sight, and the critic fails a line that has one:
- Openers and fillers: "In this video, we'll explore…", "Let's dive in", "Let's get started", "Without further ado", "Let's break it down", "Here's the thing", "But wait", "Now that we've covered…", "It's worth noting", "It's important to note", "Keep in mind", "At the end of the day", "In summary", "To sum up", "Stay tuned", "Great question".
- Rhetorical ticks: "So what does that mean for you?", "Why does this matter?", "Sound familiar?" when used as a reflex; a question every chapter.
- Frames: "Whether you're a … or a …", "It's not just X, it's Y", "Think of it as…" as a reflex, "the magic happens", "the best part?", "Pro tip:".
- Words: seamlessly, robust, leverage, delve, unlock, empower, streamline, elevate, harness, game-changer, powerful, intuitive, comprehensive, cutting-edge, in today's fast-paced world, a wide range of.
- Shapes: triplets by reflex ("fast, free and private"), every paragraph ending on a neat one-liner, symmetrical "not only… but also", a tidy wrap-up sentence after every point.
A person explaining to a friend says "so", "right", "basically", "the thing is", "what I do is", "you'll see", "now", "okay so". Use those instead.

## Learn from the videos, not about them
The watch step is only useful if the writing comes out of it. So:
1. **Read the full transcripts** of the top videos right before writing, not the fact sheet's summary of them. Keep them open.
2. **Write our opening, every chapter transition and the ending with the reference beside it.** For each, find the moment in the reference where the creator does the same job and ask: would he say it this way? If ours is stiffer, more formal, more list-like or more "written", redo it until it isn't.
3. **Take the habits, not the words:** how he introduces a thing through his own use of it, how he moves between steps in one breath, where he shows enthusiasm, how he says what's coming, how he reacts to the screen ("you can see here", "I'll just…").
4. **The critic checks this directly:** it reads the reference transcript's opening and ours side by side, and fails ours if a viewer could tell which one was written by a machine.

## The voice
- Talk to one person, like a friendly expert sitting next to them: "you", "we", "let's", contractions ("it's", "you'll", "don't").
- Full spoken sentences that connect: so, because, now that, which means, here's why. No fragments, and no lists read aloud as lists.
- Every idea goes in the same order: **why it matters to you**, then **what to do**, then **what you'll see when it worked**, then **the mistake people make**, if there is one.
- No labels read aloud: "Insider tip:", "Trap:", "Previous:", "Next:", "Next level:". Say it the way a person would: "Here's something most guides skip…", "This is where most people get stuck…".
- No glossary asides crammed into a sentence ("ports, numbered doors,"). When a term needs explaining, give it its own sentence, with an everyday comparison where it helps: "A port is like a numbered door on your computer. Each app listens at its own door."
- Talk between chapters: "Now that it's running, let's make sure it survives a restart." The viewer should always know where they are, and why the next step comes next.
- Speak numbers and versions the way people do: "version five point two", not a string of digits, unless the exact number matters.

## Know your audience, and always explain the why
Jabran, 2026-11-05: "Should explain the why, know your audience, Novice/Mid Level/Expert and explain accordingly."

Every part names its viewer level in the script header, with a one-line `Audience:` stating who they are and what they already know. The search phrase tells you who's asking: "what is", "for beginners" and "vs" point to novices, while "API", "Kubernetes" and "operator" point to mid-level viewers.

| Level | Who they are | How to explain |
|---|---|---|
| **Novice** | New to the tool, and maybe to the idea. | Explain the problem it solves before the tool. Define every term in its own sentence, with an everyday comparison. Say exactly where to click or type and what appears. Walk one path only, no options. Reassure them at the slow or scary steps. |
| **Mid level** | Has used similar tools: knows Docker, a terminal, what an A.P.I. is. | Skip the basics and give one link for them ("If you've never used Docker, start with the link below"). Explain why this way beats the obvious one. Show the trade-offs and the gotchas. Move faster through the steps. |
| **Expert** | Runs this in real setups. | Get straight to what's new or non-obvious: limits, defaults, edge cases, security, how it compares. No hand-holding. Every claim sourced. |

- **The why comes first, at every level.** Before each step, say why it matters to this viewer: what goes wrong without it, or what it gets them. At novice level the why is about their goal ("so your settings survive an update"). At expert level it's about the trade-off ("host networking, because discovery needs multicast").
- **One level per video.** If a part has to serve two levels, keep to the lower one and point the others on: "If you already run Docker, skip to the compose file in the description."
- **Series progression.** Early parts are usually novice, and later parts (A.P.I., M.C.P., Kubernetes, P.K.I.) mid level. Say so when the level steps up: "This one assumes you've done Part 2."

## Review and "what is" videos: the problems it solves (Jabran, 2026-11-05)
"In video 1 make sure you explain the kind of problems it solves." Before describing the tool, a chapter names the real problems it solves for this viewer, concretely and as things they've felt: a service that raises prices, locks features behind a paid tier or shuts down; privacy of what you write; sharing with a household or team without per-user fees; keeping your data when you leave; working on your own network. Then the tool.

## Don't assume
- **Opening.** In the first 20 seconds, after the hook, say who this is for and what they need first: "You'll need a computer that stays on, and Docker installed. If you don't have Docker yet, the link's in the description."
- **What you'll see.** Never say "run X" without saying where to type it, and what appears when it worked.
- **Before using a word,** ask whether a beginner would know it. If not, explain it once, plainly, the first time.
- **When something can go wrong,** say what the viewer will see and how to fix it ("If you get a page that says … it means …").

## Keep them watching (added 2026-11-05)
Jabran asked us to "sharpen everything" using a YouTube script-writer skill. Its files are no longer public, so these are its named methods (curiosity-gap hooks, pattern interrupts, strategic pacing, value-driven intros, format templates, visual cues), written in our own words:
- **Hook with an open loop.** The first sentence still answers the title (see hook-answers-title). The next sentence opens a loop the video closes later: "…and there's one setting, near the end, that quietly breaks this for most people." Close it exactly where you promised. Never invent a loop the video doesn't pay off.
- **Gen 4 (2026-11-20): no separate roadmap.** After the answer, one sentence says what you'll be able to do, with what's coming as a clause ("three steps, starting with the setting most people miss"), and step 1 starts by 15 s. RULEBOOK's Generation 4 block wins over anything below.
- **A pattern interrupt about every 45 seconds,** a change that wakes the viewer up:
  - a question to them ("Quick check: is yours on Linux?")
  - a "here's what most people get wrong" moment
  - a before and after
  - a one-line recap ("So far: the file, the folders, the network. Now let's start it.")
  - a change of board type, from cards to a terminal to a table

  Mark the board change in the fact sheet's board notes for that chapter.
- **Pacing.** Slow down at the hard step, saying it in two short sentences, not one long one. Speed up through the familiar parts. Give one line of reassurance where people panic: "If it says sealed, that's normal. It just means it's locked."
- **Visual cues for the builder.** For each chapter, the fact sheet's board notes say what's on screen while each line is spoken: the terminal, the file, the result, the before and after. A line about a command shows the command, and a line about a result shows the result.

## Structure by video type
| Type (search phrase) | Structure |
|---|---|
| **Tutorial / how to** ("how to install…", "… tutorial") | The answer and what you'll have. Who it's for and what you need. The steps, each with its why, what to do and what you'll see. The common mistake. How to check it worked. What's next. |
| **Comparison** ("X vs Y") | The verdict first, by type of person ("pick X if…, pick Y if…"). What each one is, in one breath. Three to five differences that actually decide it, each with an example. Prices with dates. Who should pick which, again. |
| **Review / what is** ("X review", "what is X") | What it is and who it's for, in one line. The problem it solves. What it's like to use. Honest limits. The verdict, and the alternative for people it doesn't suit. |
| **Explainer** ("X explained") | The everyday comparison first. What's really going on. Why it matters to you. A concrete example. A mistake people make. |

## Our channel voice (profile)
- **Who's talking:** a calm, friendly guide who has set this up before and wants you to get it right first time. Not a salesperson, and not a lecturer. Never named, because the AI-voice videos are unbranded.
- **Promise:** the real setup, explained properly, plus files you can copy and use.
- **Words we use:** "you", "we", "let's", "here's why", "the good news is", "don't worry if".
- **Words we avoid:** "simply", "just", "obviously", "easy" (they make a stuck viewer feel stupid); hype like "insane", "game-changer" or "ultimate"; filler like "in today's video".
- **Call to action (2026-11-14):** mid-video, right after the main result: a specific question, "Tell us in the comments.", "And for more on A.I. tools, like and subscribe." The video ends on the next-video sentence, never a wrap-up (RULEBOOK 5 Ending).

## The boards are part of the script (2026-11-05)
Everything the viewer sees is reviewed with everything they hear. Each script has a `## Boards` section: for each chapter, in order, the board heading(s) and the on-screen text, one board per line, like `01a | Todoist, Vikunja or Plane: which should you pick? | three verdict cards: phone apps / your own server / team sprints`. The writer writes it, the critic reviews it under the rules below, and the builder uses the headings and text word for word. A builder who needs a board the script doesn't have adds it to the script's `## Boards` first. For scripts written before this rule, the builder writes `boards.md` in the build folder from the board file before `page`, and the viewer pass reviews that.

## Board headings say what, never a label (2026-11-05)
Jabran, on Vikunja Part 4, which opened on a board headed "The short answer": "We are going to start with The short answer? WTF?!!!!" and "The short answer to WHAT?!!!"
- **Every heading says what the board is about.** The opening board shows the video's question, as on the thumbnail: "Todoist, Vikunja or Plane: which should you pick?".
- **Never a meta label on its own.** That means no "The short answer", "Summary", "Intro", "Recap", "Overview", "The verdict", "So far" or "The shortcut I promised". Name the thing instead: "Add many Items at once", "So far: file, folders, network".
- **No filler openings.** The first spoken line never stalls ("It depends on who you are", "Here's the short version", "Let's dive in"). It answers the title.

## Series callbacks (never "Previous:")
- Gen 4: never in the opening. Later in the video, in half a line, only where it helps: "In the last video, we installed openHAB on a Raspberry Pi. Today we'll do the same thing in Docker, which is handy if you already run a home server."
- End: "In the next video, we'll add our first device and put it on a dashboard. See you there." Part 1 has no previous part. The last part closes the series in a sentence: "That's the whole series. If you've followed along, you now have …".

## Learn the delivery from the top videos
The watch pass (WATCH-THE-BEST.md) now records **how** the best video talks, not just its structure:
- how it greets and gets to the point
- how it signposts ("first… then… finally")
- how it explains a hard idea: its comparisons and its examples
- how it reacts to the screen ("you can see here…")
- where it slows down, and what it repeats

Write 3–5 of these "moves" in the fact sheet under `### How they talk`, and use the same moves in our script. Never their sentences.

## Scope per video
- At most **6 chapters** in a YouTube cut, each with room to breathe. Anything more becomes another part, or goes in the Full code or checklist.
- The free build prompt and the files get one natural mention near the start ("I've put a ready-to-use compose file in the description, so you don't have to type any of this") and one at the end.
- The ending (2026-11-14): bonus tip, build prompt line, then the next-video sentence as the last line. The question and like-and-subscribe come mid-video, after the main result. Say them like a person, not as a list.

## Before → after (from openHAB Part 3)
- **Before:** "Two flavours: Debian, the default, and the smaller Alpine."
  **After:** "When you pick the image, you'll see two flavours: Debian and Alpine. Alpine is smaller, but if you might ever want Matter devices, stick with Debian. Alpine makes you install an extra piece by hand."
- **Before:** "Never publish port eighty-one oh one, the command shell, whose default password is hab open."
  **After:** "There's one port you should never open, and that's eighty-one oh one. It's openHAB's command console, and out of the box its password is just 'habopen', so anyone who can reach it could get in."
- **Before:** "Previous: install Open Hab on a Raspberry Pi. Next: Things, Items and Pages, explained."
  **After:** "Last time we put openHAB on a Raspberry Pi. In the next video, we'll connect your first device and give it a switch on a dashboard."

## Critic's read-aloud test (fail the part if any answer is no)
1. Read it aloud. Does it sound like a person explaining to a friend: full sentences, contractions, linking words?
2. Is there no label read aloud ("Tip:", "Trap:", "Previous:") and no crammed glossary aside?
3. Does the opening say who it's for and what they need first?
4. Does every step say where to do it and what you'll see?
5. Does every chapter link to the next one in a sentence?
6. Gen 4: is the opening free of "in the last video", and does it end "in the next video, we'll…"?
7. Are there 6 chapters or fewer, with each idea explained (why, what, what you'll see), not just stated?
8. Does the fact sheet's `### How they talk` show up in our delivery?
9. Does the header name the level (Novice, Mid level or Expert) and the audience, and does every explanation match that level, neither talking down nor skipping steps?
10. Does every step say why it matters before saying what to do?
11. If there's a TikTok cut (only when asked for, Gen 6), is it in the same human voice, not a list?
12. Does every step say where to do it and what you'll see? (Question 4, asked again for the TikTok cut when there is one.)
13. Does the hook answer the title and then open a loop the video closes? Does the viewer hear what they'll get within 15 seconds? Is there a pattern interrupt about every 45 seconds? Does it follow the structure for its video type, with none of the "words we avoid"? (The same 13 questions are in CRITIC-BRIEF.md.)
