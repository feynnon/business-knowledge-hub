# Brief: extract the ideas from Alex Hormozi transcripts

Used by the agents that read `transcripts/` and write `ideas/<same name>.json`.
Hormozi repeats his ideas across hundreds of videos, so instead of a note per video we
extract every idea with his exact words, then merge repeats across videos
(`scripts/build_ideas.py`). Re-use this brief for new videos.

## For each transcript you are given

Read the whole transcript. Write `ideas/<transcript file name>.json` (same name, `.json`
instead of `.md`):

```json
{
  "file": "<transcript file name>",
  "video_id": "<from front matter>",
  "title": "<from front matter>",
  "speaker": "Alex Hormozi",
  "topics": ["<1-3 topic slugs, main one first>"],
  "one_line": "<the video's main takeaway, one sentence, your words>",
  "use_when": "<situations where an agent should send someone to this video, one sentence>",
  "ideas": [
    {
      "name": "<short canonical name of the idea, see below>",
      "kind": "framework | principle | tactic | story | number",
      "topic": "<one topic slug>",
      "gist": "<what the idea says, one sentence, your words: used only to merge repeats>",
      "quotes": [{"ts": "mm:ss", "text": "<verbatim>"}]
    }
  ]
}
```

## Rules

- **Quotes are copied exactly from the transcript**, character for character, one or more
  whole sentences, 15–80 words each. No paraphrase, no fixing grammar, no joining pieces
  from different places. `ts` is the `[mm:ss]` of the paragraph the quote starts in
  (`hh:mm:ss` style stamps stay as written, e.g. `[75:12]`). A script checks every quote
  against the transcript and drops the ones that don't match.
- Pick the quotes where he says the idea most clearly and concretely: the definition, the
  steps, the numbers, the example. 1–3 quotes per idea.
- **Every idea he teaches**, typically 6–15 per video (fewer for short or chatty ones).
  Skip filler, ads for his books or events, and small talk.
- **Guests:** if a point is a guest's or a caller's, not Hormozi's, set `"speaker"` on that
  idea to the guest's name. Interviews of him count as his.
- **Names:** use the same name for the same idea across videos so repeats can be merged.
  Use his own label if he has one. Known labels (use exactly these when they apply):
  Value equation · Grand Slam Offer · Core Four (lead generation) · Rule of 100 ·
  More, Better, New · Lead magnet · Closer framework · Money model · Attraction offer ·
  Upsell · Downsell · Continuity offer · LTV to CAC · Constraint (find the bottleneck) ·
  Volume negates luck · Do the boring work · Pricing (charge more) · Guarantees ·
  Scarcity and urgency · Bonuses · Naming the offer · Niche down (who to serve) ·
  Starving crowd (market selection) · Give, give, give, ask (content) ·
  Hooks, retain, reward (content) · Personal brand · Hiring A-players · Delegation ·
  Training employees (document, demonstrate, duplicate) · Retention (churn) ·
  Cash flow · Business stages (scaling levels) · Patience and long game ·
  Discipline and consistency · Identity · Fear of judgment · Work ethic and volume ·
  Wealth and investing · Selling a business · Acquisition.com.
  Otherwise invent a short, specific name ("Ask for referrals at the moment of a win",
  not "Referrals").
- **gist** is the only place for your own words, and it only serves to merge repeats.

## Topic slugs

offers · pricing · lead-generation · marketing-content · sales · retention-monetization ·
scaling-growth · strategy-planning · hiring · leadership · team-performance · delegation ·
entrepreneurship · decision-making · productivity-focus · habits-discipline ·
motivation-mindset · confidence-fear · resilience-setbacks · learning-mastery · money ·
being-hired-career · work-life-family · health-energy
