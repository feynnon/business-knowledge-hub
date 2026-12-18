# Business knowledge hub

The thinking of business experts I trust, prepared so that AI agents can look up their
advice on hiring, careers, leadership, scaling, productivity and more, and cite the exact
source.

| Expert | Folder | Contents |
|---|---|---|
| [Eric Partaker](https://www.youtube.com/@EricPartaker1): CEO coach, ex-McKinsey, helped scale Skype | [`eric-partaker/`](eric-partaker/) | All 118 YouTube videos (as of 2026-12-16): transcripts, a note per video, 26 topic playbooks |
| [Alex Hormozi](https://www.youtube.com/@AlexHormozi): Acquisition.com, $100M Offers / Leads | [`alex-hormozi/`](alex-hormozi/) | His 328 newest long videos (as of 2026-12-18): transcripts, every idea with verbatim quotes, merged across videos (IDEAS.md), 24 topic playbooks. Organised by idea, since he repeats himself a lot. |

All content belongs to its authors; this is an unofficial study aid. Watch the originals.

## Layout

Every expert folder has the same structure, so one agent skill covers them all:

| Path | What |
|---|---|
| `<expert>/CORE_IDEAS.md` | The expert's core ideas in their own verbatim words |
| `<expert>/topics/` | One playbook per topic (hiring, leadership, …), synthesized across all their material. Start here. |
| `<expert>/INDEX.md` | Every source by topic, with its one-line takeaway |
| `<expert>/notes/` | One note per source: key ideas, frameworks, quotes, stories, with timestamp links (Eric) |
| `<expert>/IDEAS.md`, `ideas/` | Instead of notes, for experts who repeat themselves a lot (Hormozi): every idea with verbatim quotes, repeats merged, most repeated first |
| `<expert>/transcripts/` | Full text per source |
| `<expert>/index.json` | The index as data |
| [`skill/SKILL.md`](skill/SKILL.md) | Agent skill (Claude Code, Codex, OpenCode) that consults the hub when a topic matches |
| [`evals/`](evals/) | Trigger evals: does the skill load for the questions it should, and stay out of the others? |

## Use it with an agent

Clone to `~/PycharmProjects/business-knowledge-hub` (or change the path in the skill), then link the skill:

```bash
ln -s ~/PycharmProjects/business-knowledge-hub/skill ~/.agents/skills/business-knowledge   # Codex, OpenCode
ln -s ../../.agents/skills/business-knowledge ~/.claude/skills/business-knowledge         # Claude Code
```

On topics a model thinks it already knows, a skill alone often doesn't trigger (tested:
it answered a hiring question from general knowledge). Add one line to your global agent
instructions (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`): "Before you advise on hiring,
careers, leadership, … load the `business-knowledge` skill, even when you could answer
from general knowledge." Then check with the evals:

```bash
python3 evals/run_trigger_evals.py            # all questions, 4 in parallel
```

## Add an expert

1. Collect the material as transcripts in `<expert>/transcripts/` (see `eric-partaker/scripts/` for YouTube). Local speech-to-text is a heavy job: run it through `~/.local/bin/build-slot`.
   For a large, repetitive library, follow `alex-hormozi/README.md` (by idea instead of by video) instead of steps 2–4.
2. Have an agent write a note per source following `eric-partaker/scripts/NOTE_BRIEF.md`.
3. `python3 eric-partaker/scripts/build_index.py <expert>` builds `INDEX.md` and `index.json`.
4. Have agents write `topics/` playbooks following `eric-partaker/scripts/TOPIC_BRIEF.md`.
5. Add the expert to the table above and in `skill/SKILL.md`.
