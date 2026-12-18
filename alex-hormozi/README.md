# Alex Hormozi

[Alex Hormozi](https://www.youtube.com/@AlexHormozi) (Acquisition.com; *$100M Offers*,
*$100M Leads*, *$100M Money Models*) on offers, pricing, lead generation, sales, content,
money models, scaling and hiring.

He repeats his ideas across hundreds of videos and says the same thing a thousand ways.
So this folder is organised **by idea, not by video**: every video's ideas were extracted
with verbatim quotes, repeats across videos were merged, and how often he repeats an idea
is used as the signal for how central it is.

**Coverage:** his 328 newest long videos (back to about 2022, as of 2026-12-18). His ~200
oldest long videos and the ~5,500 shorts (mostly clips of the long videos) are not in yet;
`scripts/update.sh` adds the rest. 196 videos have an approximate date (month, from the
channel order) because YouTube blocked the date lookup; `date_approx` in `videos.json`.

| File | What |
|---|---|
| [CORE_IDEAS.md](CORE_IDEAS.md) | **Start here.** His 35 core ideas in his own words: what he does differently, at a glance, then each idea with its quotes. |
| [IDEAS.md](IDEAS.md) | Every idea he repeats in 2+ videos, most repeated first: one verbatim quote, plus where else he says it. |
| [topics/](topics/) | 24 playbooks (offers, pricing, lead generation, sales, …) merged across all videos. |
| [INDEX.md](INDEX.md) · [index.json](index.json) | Every video by topic, with its one-line takeaway. |
| `ideas/<video>.json` | Each video's ideas with verbatim quotes and timestamps (all checked against the transcript). |
| `transcripts/` | Full text, `[mm:ss]` paragraphs every 2 minutes (local speech-to-text, Parakeet; no speaker labels, so in interviews check who is talking). |

## How it was built

1. `scripts/transcribe_local.py`: audio via yt-dlp, local speech-to-text (`sokki transcribe`). A heavy job: only through `~/.local/bin/build-slot`.
2. `scripts/extract_all.py`: headless Claude (Sonnet) workers follow `scripts/EXTRACT_BRIEF.md` and write `ideas/*.json`; `scripts/check_ideas.py` drops any quote not found verbatim in the transcript (0 of 10,648 dropped).
3. `scripts/cluster_ideas.py`: merges the same idea across videos by meaning (local MiniLM embeddings) into `ideas/_clusters.json`.
4. `scripts/curate_clusters.py`: workers pick a clean name and the clearest quote per repeated idea.
5. `scripts/build_index.py`: `index.json`, `INDEX.md`, `IDEAS.md` and the inputs for the writers.
6. `CORE_IDEAS.md` (`scripts/CORE_BRIEF.md`) and `topics/` (`scripts/TOPIC_BRIEF.md`, `scripts/write_topics.py`) written by agents; `scripts/check_core.py` checks every quote in CORE_IDEAS.md against the transcripts.

`scripts/update.sh` runs steps 1–5 for videos not yet in; then update CORE_IDEAS.md and topics/ with an agent.

All content belongs to Alex Hormozi; this is an unofficial study aid. Watch the originals.
