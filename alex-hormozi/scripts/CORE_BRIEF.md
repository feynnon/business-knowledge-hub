# Brief: write CORE_IDEAS.md for Alex Hormozi

The reader is someone who wants Hormozi's thinking without watching 500 videos in which he
says the same things a thousand ways. CORE_IDEAS.md holds his 25–35 core ideas, **only in
his own verbatim words**: no summaries, no abstractions, no paraphrase. The model to follow
is `../eric-partaker/CORE_IDEAS.md`: read it first, its "At a glance" section and two or
three of its sections.

## Input

`ideas/_core_input.md`: the idea clusters he repeats most, biggest first. Each has its
names, the number of videos it appears in (the signal for how central it is), and the
verbatim quotes with dates and timestamp links, newest video first. Clusters were merged
automatically, so some mix two ideas and some ideas are split over several clusters:
merge and split as needed. Look up a transcript (`transcripts/`, `[mm:ss]` paragraphs)
when you need more context or a better sentence; any quote you take from a transcript
must be copied exactly and linked to its paragraph's timestamp.

## Choosing the ideas

- Rank by how often he repeats an idea and how much weight he gives it; not by views.
- The concrete, distinctive version beats the slogan. For each idea find the sentences
  where his twist lies: the definition, the mechanism, the numbers, the test, the example.
  "Charge more" is a platitude; why and how he says to do it is the idea.
- Prefer his newest clear wording (dates are in the input; "~YYYY-MM" is approximate).
- Leave out guests' and callers' points.

## Format

```
# Alex Hormozi: core ideas, in his own words

<one or two lines: what this is; every quote verbatim and linked; where to go deeper:
IDEAS.md (every repeated idea), topics/, transcripts/>

## At a glance: what he does differently

<one line on the two groups>

### His own frameworks
**N. [<title in his words>](#anchor)**

- "<the 1–3 sentences carrying the twist>"
- <label>: "<…>"          (short labels like "The test", "In practice" are fine)

### Familiar ideas, in his phrasing
<same format>

## 1. <title in his words>

> "<verbatim>" ([<short video title>, mm:ss](https://www.youtube.com/watch?v=ID&t=SECONDSs))

<2–6 quotes per idea; lists of steps as bullet points of verbatim quotes are fine>

**Also in:** <other videos with the idea, as timestamp links> · **Playbook:** [topics/<slug>.md](topics/<slug>.md)
```

Number the sections in the order business first (offers, leads, sales, money models,
scaling, team), then personal (work ethic, discipline, mindset), then life. Anchors are
GitHub-style (lowercase, punctuation removed, spaces to hyphens). Playbook links use these
slugs: offers · pricing · lead-generation · marketing-content · sales ·
retention-monetization · scaling-growth · strategy-planning · hiring · leadership ·
team-performance · delegation · entrepreneurship · decision-making · productivity-focus ·
habits-discipline · motivation-mindset · confidence-fear · resilience-setbacks ·
learning-mastery · money · being-hired-career · work-life-family · health-energy

## Rules

- Every quote is copied character for character from the input or a transcript; you may
  cut with " … " between two exact pieces from the same paragraph. A script checks every
  quote afterwards.
- The only words of yours: the title line of the file, the one-line group intro, and the
  short labels. Titles are his words.
- Be honest in the grouping: "own" means his framework or a take you won't hear from
  others; "familiar" is widely known advice he phrases well.
