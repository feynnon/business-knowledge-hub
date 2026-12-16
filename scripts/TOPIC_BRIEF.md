# Brief: write a topic playbook

Used by the agents that build `topics/`. Re-use it when many new videos come in.

A playbook is everything Eric Partaker (and his guests) said about one topic,
synthesized across all videos, so an AI agent can advise someone with one read
instead of ten. It is the first file an agent opens for that topic.

## Sources

1. `INDEX.md`: the section for your topic lists every video tagged with it.
2. The notes of those videos (`notes/`). Read every one in full.
3. Also search the other notes and the transcripts for your topic's keywords
   (`grep -il`): good advice is often in a video tagged with a different topic.
   For "being-hired-career", look hard: job interviews from the candidate side, career
   moves, standing out, salary, feedback from your boss, personal brand, network.
4. When a note is thin or a point needs its exact wording, read the transcript.

## Rules

- Concrete and actionable: steps, questions to ask, criteria, numbers, scripts, rules of
  thumb. No filler like "communication is important".
- Every point cites its source as a link to the note plus a timestamp link to the
  video, e.g. `([note](../notes/<file>.md), [08:29](https://www.youtube.com/watch?v=ID&t=509s))`.
- Attribute guests by name; unmarked points are Eric's.
- Merge repeats across videos into one point, citing all sources. Where videos
  disagree or his view changed over time, say so (newer videos: 2025–2026).
- Never add advice that is not in the sources.
- Length: what the topic needs. Big topics 1,500–3,000 words, small ones shorter.

## Format: `topics/<slug>.md`

```markdown
# <Topic name>: Eric Partaker's playbook

**Core belief:** <his central conviction on this topic, in one or two sentences>

**Read first:** <the 1–3 best videos for this topic, linked to their notes, one line each on why>

## Frameworks
### <Framework name>
<the full steps/parts, how to apply it, sources>

## Principles and rules of thumb
- **<principle>** — <explanation, how to apply> (sources)

## Questions to ask
<question lists he gives: interview questions, reference questions, coaching questions,
self-reflection questions; omit the section if there are none>

## Common mistakes
- <mistake> — <what to do instead> (sources)

## Quotes
> "<verbatim>" ([video, mm:ss](link))

## Related topics
<links to other topic playbooks that overlap: ../topics/<slug>.md>
```

Topic slugs (for links): hiring · being-hired-career · leadership · delegation ·
team-performance · culture · feedback-coaching · communication-influence ·
scaling-growth · strategy-planning · ceo-role · entrepreneurship · decision-making ·
productivity-focus · prioritization · time-management · habits-discipline · goals ·
motivation-mindset · confidence-fear · resilience-setbacks · learning-mastery ·
health-energy · work-life-family · relationships · money
