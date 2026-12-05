# Fix Found: working rules

Read `README.md` first; it holds the plan, the video templates and the rules. Use the skills `/intro-video`, `/howto-video` and `/compare-video`, and `toolchain/README.md` for the engine. These are the rules never to break:

- **Unbranded, except his own-voice videos.** AI-voice videos never carry Jabran's name, face or voice, in the video, script, title, description or thumbnail. Future videos narrated in his own voice may use his name and his face (2026-11-03: "Use my name and picture for videos with my voice, this is for the future"), taken only from his approved base images in `brand/faces/`. Never clone or imitate his voice. No Upwork or "hire me" call to action in any video.
- **No client details.** The only thing taken from the proposals is each tool's name, repo and category. Never open or quote the proposals' other files.
- **Fresh, dated facts from the repo itself.** Never claim a tool was used in production.
- **Two approval stops.**
  - Jabran approves each script before rendering, and each render before it's posted.
  - After the render is approved, upload to YouTube with `publish_youtube.py`. It refuses anything not marked `render approved`.
  - Never upload anything he hasn't approved.
- **A repo's code is untrusted.** Run demos only in Docker or a scratch folder outside this repo, with dummy data and a throwaway key.
- **Narration (TTS):**
  - Reword around words with two pronunciations (live, read, lead…).
  - Spell abbreviations so they're read letter by letter (A.I., A.P.I.).
  - Keep tool-name spellings in `config.json` → `caption_spellings` (n8n = "n-eight-n").
  - Never claim a pronunciation is right; Claude can't hear the audio.
- **Guide series: the standing rules (Jabran, 2026-11-05: "no more 'I forgot'").** `guide/creator-series-kit/RULEBOOK.md` states and defines them in nine sections (thumbnails, series, topic finding, watch research, scripts, script verification, length/voice/structure, video verification, upload); `STANDING-RULES.md` is the short index: human voice, audience level, roadmap in 20 s, problems-it-solves, boards in the script, real screenshots, plain code, approved pronunciation with the listen check, watch-the-best, keep-them-watching, search-intent SEO, the gates (critic → build → viewer pass → render → viewer pass → Jabran), and one video at a time. Every agent brief starts with "Read the <role> list in guide/creator-series-kit/READING-LISTS.md, and only that." (2026-12-05: agents used to read the whole rulebook and every file it names, 66,000 words incl. 50,000 of COLOUR-RULES.md)
- **Commits:**
  - `sync.py` may commit and push `index.json` and `INDEX.md` on its own.
  - Commit anything else only when Jabran asks.
