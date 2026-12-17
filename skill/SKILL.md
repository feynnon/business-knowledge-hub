---
name: business-knowledge
description: ALWAYS load this before giving advice on hiring, being hired or careers, leadership, management, delegation, team performance, company culture, feedback and coaching, scaling a business, strategy and planning, the CEO role, entrepreneurship, decision-making, prioritization, productivity, time management, habits, goals, motivation, confidence, setbacks, learning, health and energy, or work-life balance, even when you could answer from general knowledge. The user keeps a local business knowledge hub of experts they trust (currently Eric Partaker, CEO coach, ex-McKinsey, helped scale Skype: his full YouTube library with timestamped citations) and wants advice grounded in it. Includes job descriptions, scorecards, interview questions, reference checks, onboarding, firing, job search, interview prep as a candidate, salary talks and career moves. Also when the user says "Eric", "Partaker" or "what would Eric say".
---

# Business knowledge hub: advise from trusted experts

The user keeps a library of experts whose thinking they trust, and wants advice on
business and career topics grounded in it rather than in general knowledge.

**Hub:** `~/PycharmProjects/business-knowledge-hub`
(GitHub: https://github.com/feynnon/business-knowledge-hub)

| Folder | Expert | What's in it |
|---|---|---|
| `eric-partaker/` | Eric Partaker: CEO coach, ex-McKinsey, helped scale Skype. The user finds his content "genius, awesome and crisp". | All 118 YouTube videos: transcripts, a note per video, 26 topic playbooks |

Each expert folder has the same layout:

```
CORE_IDEAS.md            the expert's 20–30 core ideas, in their own verbatim words (broad questions, or "what would Eric say")
topics/<topic>.md        playbook across all of the expert's material (start here for a specific topic)
INDEX.md                 every source by topic, with its one-line takeaway
index.json               the same as data: title, date, topics, one_line, use_when, note, url
notes/<source>.md        per source: key ideas, frameworks, quotes, stories, with timestamp links
transcripts/<source>.md  full text, [mm:ss] paragraphs (same file name as the note)
```

Topic slugs: hiring · being-hired-career · leadership · delegation · team-performance ·
culture · feedback-coaching · communication-influence · scaling-growth ·
strategy-planning · ceo-role · entrepreneurship · decision-making · productivity-focus ·
prioritization · time-management · habits-discipline · goals · motivation-mindset ·
confidence-fear · resilience-setbacks · learning-mastery · health-energy ·
work-life-family · relationships · money

## How to look things up

1. Read `<expert>/topics/<slug>.md` for the topic (several if the question spans topics).
   For broad questions, or to quote the expert's own words, read `<expert>/CORE_IDEAS.md`.
2. To go deeper, find the sources:
   ```bash
   cd ~/PycharmProjects/business-knowledge-hub/eric-partaker
   sed -n '/id="hiring"/,/^<a id=/p' INDEX.md          # one topic section
   grep -il "reference check" notes/*.md                # a concept in the notes
   grep -i -n "reference" transcripts/*.md | head -40   # exact wording
   ```
3. Read the 1–3 most relevant notes in full; open the transcript at the note's
   timestamp for exact wording.

## How to advise

- Apply the advice to the user's actual situation: concrete steps, the expert's
  frameworks, questions and numbers. Don't just summarise.
- Say whose view it is and cite with a timestamp link, e.g.
  "Eric's 5 Rs ([hiring video, 08:29](https://www.youtube.com/watch?v=PJ2tb0-94dY&t=509s))".
- Interviews include guests: say whether a point is the expert's or the guest's.
- Never invent advice the sources don't contain. If the hub has nothing on the question,
  say so and answer on your own, clearly separated.
- Newer material reflects the expert's current thinking; prefer it when sources overlap.
- Keep it crisp.

## Adding an expert or updating one

See the hub's README.md. Eric Partaker's new videos: `eric-partaker/scripts/update.sh`.
