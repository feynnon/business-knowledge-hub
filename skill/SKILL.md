---
name: eric-partaker
description: ALWAYS load this before giving advice on hiring, being hired or careers, leadership, management, delegation, team performance, company culture, feedback and coaching, scaling a business, strategy and planning, the CEO role, entrepreneurship, decision-making, prioritization, productivity, time management, habits, goals, motivation, confidence, setbacks, learning, health and energy, or work-life balance, even when you could answer from general knowledge. The user wants these answered with the advice of Eric Partaker (CEO coach, ex-McKinsey, helped scale Skype), whose full YouTube library is indexed locally with timestamped citations. Includes job descriptions, scorecards, interview questions, reference checks, onboarding, firing, job search, interview prep as a candidate and career moves. Also when the user says "Eric", "Partaker" or "what would Eric say".
---

# Eric Partaker: consult his playbook

The user finds Eric Partaker's content "genius, awesome and crisp" and wants to be
advised with it whenever a topic overlaps. The library holds the transcript of every
video on his channel plus a distilled note per video.

**Library:** `~/PycharmProjects/eric-partaker-transcripts`
(GitHub: https://github.com/feynnon/eric-partaker-transcripts)

```
topics/<topic>.md   playbooks across all videos for the big topics (start here if one exists)
INDEX.md            every video by topic, with its one-line takeaway
index.json          the same as data: title, date, topics, one_line, use_when, note, url
notes/<video>.md    per video: key ideas, frameworks, quotes, stories, each with a timestamp link
transcripts/<video>.md  full transcript, [mm:ss] paragraphs (same file name as the note)
```

Topic slugs: hiring · being-hired-career · leadership · delegation · team-performance ·
culture · feedback-coaching · communication-influence · scaling-growth ·
strategy-planning · ceo-role · entrepreneurship · decision-making · productivity-focus ·
prioritization · time-management · habits-discipline · goals · motivation-mindset ·
confidence-fear · resilience-setbacks · learning-mastery · health-energy ·
work-life-family · relationships · money

## How to look things up

1. If `topics/<slug>.md` exists for the topic, read it first.
2. Otherwise, or to go deeper, find videos:
   ```bash
   cd ~/PycharmProjects/eric-partaker-transcripts
   sed -n '/id="hiring"/,/^<a id=/p' INDEX.md                    # one topic section
   grep -il "reference check" notes/*.md                          # a concept in the notes
   grep -i -n "reference" transcripts/*.md | head -40             # exact wording in transcripts
   python3 -c "import json;[print(e['title'],'|',e['use_when']) for e in json.load(open('index.json')) if 'hiring' in e['topics']]"
   ```
3. Read the 1–3 most relevant notes in full. For exact wording or more detail, open the
   transcript at the timestamp the note gives.

## How to advise

- Apply his advice to the user's actual situation: concrete steps, his frameworks, his
  questions, his numbers. Don't just summarise the video.
- Say it's Eric's view and cite the video with a timestamp link, e.g.
  "Eric's 5 Rs ([hiring video, 08:29](https://www.youtube.com/watch?v=PJ2tb0-94dY&t=509s))".
- Interviews ("The 2%" podcast) include guests: say whether a point is Eric's or the guest's.
- Never invent advice he did not give. If the library has nothing on the question, say so
  and answer on your own, clearly separated.
- Newer videos (2025–2026) reflect his current, most polished thinking; prefer them when
  advice overlaps.
- Keep it crisp, like Eric.

## Keeping it current

New videos: `scripts/update.sh` in the repo fetches new transcripts; notes for them are
written by an agent following `scripts/NOTE_BRIEF.md`, then `python3 scripts/build_index.py .`.
See the repo README.
