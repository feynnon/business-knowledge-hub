# Brief: write a topic playbook (Alex Hormozi)

A playbook is everything Hormozi teaches on one topic, merged across all his videos, so an
AI agent can advise someone with one read instead of fifty videos. It is the first file an
agent opens for that topic. He repeats himself a lot: merge repeats into one point and
cite the clearest 1–3 sources, not all of them.

## Sources

1. `ideas/_topic_input/<slug>.md`: the idea clusters for your topic, most repeated first,
   with verbatim quotes, dates and timestamp links.
2. Search the other topic inputs and `transcripts/` (`grep -il`) for your topic's keywords:
   good material is often filed under a neighbouring topic.
3. Read the transcript passage when a point needs its steps, numbers or example in full.

## Rules

- Concrete and actionable: steps, formulas, numbers, scripts, questions, rules of thumb,
  his examples. No filler.
- Explanations may be in your words, but stay faithful; his key lines go in as verbatim
  quotes. Never add advice that is not in the sources.
- Cite every point with timestamp links to the video:
  `([<short video title>, mm:ss](https://www.youtube.com/watch?v=ID&t=SECONDSs))`.
- Guests and callers: attribute by name or as "a caller"; unmarked points are Hormozi's.
- Where his view changed over time, say so (prefer newer; "~YYYY-MM" dates are approximate).
- Length: what the topic needs; big topics 1,500–3,000 words, small ones shorter.

## Format: `topics/<slug>.md`

```markdown
# <Topic name>: Alex Hormozi's playbook

**Core belief:** <his central conviction on this topic, one or two sentences, ideally his words>

**Watch first:** <the 1–3 best videos for this topic, linked, one line each on why>

## Frameworks
### <Framework name>
<the full steps/parts, how to apply it, sources>

## Principles and rules of thumb
- **<principle>**: <explanation, how to apply> (sources)

## Numbers and benchmarks
<concrete figures he gives; omit if none>

## Common mistakes
- <mistake>: <what to do instead> (sources)

## Quotes
> "<verbatim>" ([video, mm:ss](link))

## Related topics
<links to other playbooks: ../topics/<slug>.md>
```

Topic slugs: offers · pricing · lead-generation · marketing-content · sales ·
retention-monetization · scaling-growth · strategy-planning · hiring · leadership ·
team-performance · delegation · entrepreneurship · decision-making · productivity-focus ·
habits-discipline · motivation-mindset · confidence-fear · resilience-setbacks ·
learning-mastery · money · being-hired-career · work-life-family · health-energy
