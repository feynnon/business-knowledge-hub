"""Build INDEX.md (by topic) and index.json from the notes' front matter.

Usage: python build_index.py <repo_dir>
"""
import json, re, sys
from pathlib import Path

repo = Path(sys.argv[1])
meta = json.loads((repo / "videos.json").read_text())
by_file = {m["file"]: (vid, m) for vid, m in meta.items()}

TOPICS = {
    "hiring": "Hiring", "being-hired-career": "Being hired & career", "leadership": "Leadership",
    "delegation": "Delegation", "team-performance": "Team performance", "culture": "Culture",
    "feedback-coaching": "Feedback & coaching", "communication-influence": "Communication & influence",
    "scaling-growth": "Scaling & growth", "strategy-planning": "Strategy & planning",
    "ceo-role": "The CEO's role", "entrepreneurship": "Entrepreneurship",
    "decision-making": "Decision-making", "productivity-focus": "Productivity & focus",
    "prioritization": "Prioritization", "time-management": "Time management",
    "habits-discipline": "Habits & discipline", "goals": "Goals",
    "motivation-mindset": "Motivation & mindset", "confidence-fear": "Confidence & fear",
    "resilience-setbacks": "Resilience & setbacks", "learning-mastery": "Learning & mastery",
    "health-energy": "Health & energy", "work-life-family": "Work, life & family",
    "relationships": "Relationships", "money": "Money",
}


def field(text, name):
    m = re.search(rf"^{name}:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip("\"") if m else ""


def line_after(text, label):
    m = re.search(rf"\*\*{label}:\*\*\s*(.+)", text)
    return m.group(1).strip().strip("\"") if m else ""


entries = []
for f in sorted((repo / "notes").glob("*.md")):
    t = f.read_text()
    vid, m = by_file.get(f.name, (field(t, "video_id"), {}))
    topics = [x.strip() for x in field(t, "topics").strip("[]").split(",") if x.strip()]
    entries.append({
        "video_id": vid, "title": m.get("title") or field(t, "title").strip('"'),
        "date": m.get("date"), "duration_min": round(int(m.get("duration_s") or 0) / 60),
        "speaker": field(t, "speaker"), "topics": topics,
        "one_line": line_after(t, "In one line"), "use_when": line_after(t, "Use when"),
        "note": f"notes/{f.name}", "transcript": f"transcripts/{f.name}", "url": m.get("url"),
    })
entries.sort(key=lambda e: e["date"] or "", reverse=True)
(repo / "index.json").write_text(json.dumps(entries, indent=1, ensure_ascii=False))

guides = {p.stem for p in (repo / "topics").glob("*.md")} if (repo / "topics").exists() else set()
out = ["# Index by topic", "",
       "**The essence first: [CORE_IDEAS.md](CORE_IDEAS.md)**, his 29 core ideas in his own words.", "",
       f"{len(entries)} videos. Each entry: title (links to the note), length, date, the one-line takeaway. "
       "Primary topic first: a video is listed under every topic it covers; ★ marks the video's main topic.", ""]
out.append(" · ".join(f"[{TOPICS[k]}](#{k})" for k in TOPICS))
out.append("")
for key, name in TOPICS.items():
    hits = [e for e in entries if key in e["topics"]]
    if not hits:
        continue
    hits.sort(key=lambda e: (e["topics"].index(key), -(e["duration_min"])))
    out += [f'<a id="{key}"></a>', f"## {name} ({len(hits)})", ""]
    if key in guides:
        out += [f"**Playbook across all videos: [topics/{key}.md](topics/{key}.md)**", ""]
    for e in hits:
        star = "★ " if e["topics"][0] == key else ""
        guest = f" · {e['speaker']}" if e["speaker"] and e["speaker"] != "Eric Partaker" else ""
        out.append(f"- {star}[{e['title']}]({e['note']}) ({e['duration_min']} min, {e['date'] or '?'}{guest}): {e['one_line']}")
    out.append("")
(repo / "INDEX.md").write_text("\n".join(out))
print(len(entries), "notes indexed")
