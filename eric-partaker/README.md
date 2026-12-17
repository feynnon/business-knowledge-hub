# Eric Partaker: transcripts and notes, indexed for AI agents

Transcripts of every video on [Eric Partaker's YouTube channel](https://www.youtube.com/@EricPartaker1),
plus a distilled note per video and a topic index, so that an AI agent can look up
his advice on hiring, leadership, scaling, careers, productivity and more, and cite the
exact moment in the video.

Eric Partaker is a CEO coach, ex-McKinsey, helped scale Skype, and was named "CEO of the
Year". All content belongs to him; this is an unofficial study aid. Watch the originals,
and subscribe to his channel.

## Layout

| Path | What |
|---|---|
| [`CORE_IDEAS.md`](CORE_IDEAS.md) | His 29 core ideas, in his own verbatim words, each linked to the moment in the video. Read this to remember him. |
| [`INDEX.md`](INDEX.md) | Every video by topic, with its one-line takeaway. Start here. |
| [`topics/`](topics/) | Playbooks per big topic (hiring, leadership, …), synthesized across all videos |
| [`notes/`](notes/) | One note per video: key ideas, frameworks, quotes, stories, each with a timestamp link |
| [`transcripts/`](transcripts/) | Full transcript per video, in `[mm:ss]` paragraphs (same file name as the note) |
| [`index.json`](index.json) | The index as data: title, date, topics, one-line takeaway, "use when", paths |
| [`videos.json`](videos.json) | Video metadata |
| [`scripts/`](scripts/) | How it was built, and how to update it |

## Use it with an agent

This folder is part of the [business knowledge hub](../README.md); its agent skill and trigger evals live there.
Plain search works too: `grep -il "reference check" notes/*.md`.

## How it was built

- Transcripts: YouTube's captions where available (`scripts/fetch_transcripts.py`). YouTube
  rate-limits that after ~20 videos; the rest were transcribed locally from the audio with
  the Parakeet speech model (`scripts/transcribe_local.py`, front matter `source: local
  speech-to-text`). Local transcripts have one paragraph per 2 minutes, so their timestamps
  are accurate to the paragraph, not the sentence.
- Notes: written by an AI agent from the full transcript, following
  [`scripts/NOTE_BRIEF.md`](scripts/NOTE_BRIEF.md). Ideas are attributed to Eric or to the
  guest in interview episodes. Check the transcript before quoting anything important.
- Index: generated from the notes by `scripts/build_index.py`.

## Update

```bash
scripts/update.sh                 # new transcripts
# then have an agent write notes for transcripts without one (scripts/NOTE_BRIEF.md)
python3 scripts/build_index.py .
```
