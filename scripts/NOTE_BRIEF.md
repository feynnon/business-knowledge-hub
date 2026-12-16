# Brief: write one note per transcript

Used by the agents that build `notes/`. Re-use it for new videos.

You get a list of transcript files in `transcripts/`. For each one, read the whole
transcript and write `notes/<same file name>` in exactly the format below. Write
notes only; change no other file.

The reader is an AI agent helping someone with a real problem (hiring, being hired,
leading a team, scaling, productivity, …). It reads your note to decide whether this
video helps, and to quote the advice. So be **concrete and actionable**: the
specific steps, numbers, questions, scripts, rules of thumb and stories, not vague
summaries like "he talks about the importance of hiring". Keep Eric's crisp wording
where it is good. Never add advice that is not in the transcript.

Interviews: the channel's long episodes ("The 2%" podcast) feature guests. Attribute
every idea to whoever said it: "Eric:" or the guest's name. Use the guest's name from
the title or the intro.

Timestamps: every key idea gets the `[mm:ss]` of the transcript paragraph it comes
from, written as a link: `[12:00](https://www.youtube.com/watch?v=ID&t=720s)`.

## Format

```markdown
---
title: "<video title>"
video_id: <id>
url: <url>
transcript: ../transcripts/<file name>
speaker: Eric Partaker            # or "Eric Partaker with <Guest>, <guest's role>"
topics: [hiring, leadership]      # 1–5 from the list below, most central first
---

# <video title>

**In one line:** <the single most useful takeaway, in plain words>

**Use when:** <2–4 concrete situations where an agent should pull this video, e.g.
"writing a job description for a senior role", "deciding whether to fire someone">

## Key ideas

- **<Short name of idea or framework>** [mm:ss](link) — <what it says and how to apply
  it: steps, criteria, examples, numbers>. (3–10 bullets; the most useful first.)

## Frameworks and tools

- **<Name>** — <the steps or parts, in full>. (Only named or clearly structured
  frameworks, checklists, question lists. Omit the section if there are none.)

## Quotes

> "<verbatim, crisp line worth quoting>" [mm:ss](link)

(2–4 quotes. Verbatim from the transcript; fix only obvious transcription errors.)

## Stories and examples

- <Concrete story or example used as proof, one line each: Skype, restaurant chain,
  McKinsey, a coached CEO, …> [mm:ss](link)
```

## Topics (use only these slugs)

hiring · being-hired-career · leadership · delegation · team-performance · culture ·
feedback-coaching · communication-influence · scaling-growth · strategy-planning ·
ceo-role · entrepreneurship · decision-making · productivity-focus · prioritization ·
time-management · habits-discipline · goals · motivation-mindset · confidence-fear ·
resilience-setbacks · learning-mastery · health-energy · work-life-family ·
relationships · money

Shorts (under 1 minute): keep the note short: one line, use when, 1–3 key ideas, one quote.
