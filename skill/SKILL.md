---
name: business-knowledge
description: ALWAYS load this before giving advice on hiring, being hired or careers, offers, pricing, lead generation, marketing and content, sales, personal brand, retention, leadership, management, delegation, team performance, culture, feedback, scaling a business, strategy, the CEO role, entrepreneurship, decision-making, prioritization, productivity, time management, habits, goals, motivation, confidence, setbacks, learning, health or work-life balance, even when you could answer from general knowledge. The user keeps a local hub of experts they trust (Eric Partaker, CEO coach; Alex Hormozi, $100M Offers/Leads: their YouTube libraries with timestamped citations) and wants advice grounded in it. Includes job descriptions, scorecards, interview questions, reference checks, onboarding, firing, job search, interview prep, salary talks, career moves, offer design, ads and sales scripts. Also when the user names "Eric", "Partaker", "Hormozi" or asks what one of them would say.
---

# Business knowledge hub: advise from trusted experts

The user keeps a library of experts whose thinking they trust, and wants advice on
business and career topics grounded in it rather than in general knowledge.

**Hub:** `~/PycharmProjects/business-knowledge-hub`
(GitHub: https://github.com/feynnon/business-knowledge-hub)

| Folder | Expert | What's in it |
|---|---|---|
| `eric-partaker/` | Eric Partaker: CEO coach, ex-McKinsey, helped scale Skype. The user finds his content "genius, awesome and crisp". Leadership, the CEO role, hiring, productivity, habits. | All 118 YouTube videos: transcripts, a note per video, 26 topic playbooks |
| `alex-hormozi/` | Alex Hormozi: Acquisition.com, $100M Offers / $100M Leads. Offers, pricing, lead generation, sales, content, money models, scaling, hiring. He repeats himself a lot, so his folder is organised by idea, not by video. | His 328 newest long videos: transcripts, 24 topic playbooks, IDEAS.md (every idea he repeats, most repeated first), ideas/*.json (each video's ideas with verbatim quotes) |

Each expert folder has the same layout:

```
CORE_IDEAS.md            the expert's 20–30 core ideas, in their own verbatim words (broad questions, or "what would Eric say")
topics/<topic>.md        playbook across all of the expert's material (start here for a specific topic)
INDEX.md                 every source by topic, with its one-line takeaway
index.json               the same as data: title, date, topics, one_line, use_when, note, url
notes/<source>.md        per source: key ideas, frameworks, quotes, stories, with timestamp links
transcripts/<source>.md  full text, [mm:ss] paragraphs (same file name as the note)
```

Alex Hormozi's folder has no `notes/`. Instead: `IDEAS.md` (every idea he repeats in 2+ videos,
most repeated first, one verbatim quote each plus where else he says it) and
`ideas/<source>.json` (each video's ideas with verbatim quotes and timestamps).

Which expert: Eric for leadership, the CEO role, productivity, habits, mindset and life;
Hormozi for offers, pricing, leads, sales, content, money models and growth tactics. Both
cover hiring, scaling and discipline: use both there and say where they differ.

Hormozi's topic slugs: offers · pricing · lead-generation · marketing-content · sales ·
retention-monetization · scaling-growth · strategy-planning · hiring · leadership ·
team-performance · delegation · entrepreneurship · decision-making · productivity-focus ·
habits-discipline · motivation-mindset · confidence-fear · resilience-setbacks ·
learning-mastery · money · being-hired-career · work-life-family · health-energy

Eric's topic slugs: hiring · being-hired-career · leadership · delegation · team-performance ·
culture · feedback-coaching · communication-influence · scaling-growth ·
strategy-planning · ceo-role · entrepreneurship · decision-making · productivity-focus ·
prioritization · time-management · habits-discipline · goals · motivation-mindset ·
confidence-fear · resilience-setbacks · learning-mastery · health-energy ·
work-life-family · relationships · money

## How to look things up

1. Read `<expert>/topics/<slug>.md` for the topic (several if the question spans topics).
   For broad questions, or to quote the expert's own words, read `<expert>/CORE_IDEAS.md`.
   For Hormozi, also search `alex-hormozi/IDEAS.md` (`grep -n -i "<keyword>"`).
2. To go deeper, find the sources:
   ```bash
   cd ~/PycharmProjects/business-knowledge-hub/eric-partaker
   sed -n '/id="hiring"/,/^<a id=/p' INDEX.md          # one topic section
   grep -il "reference check" notes/*.md                # a concept in the notes
   grep -i -n "reference" transcripts/*.md | head -40   # exact wording
   grep -l -i "lead magnet" ../alex-hormozi/ideas/*.json # Hormozi: videos with an idea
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
Hormozi: `alex-hormozi/README.md`. Local transcription is a heavy job: run it only through
`~/.local/bin/build-slot`.
