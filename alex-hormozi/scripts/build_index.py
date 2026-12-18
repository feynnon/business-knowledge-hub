"""Build index.json, INDEX.md, IDEAS.md and the agents' working inputs from ideas/.

- index.json / INDEX.md: every video by topic with its one-line takeaway (from ideas/*.json).
- IDEAS.md: every idea he repeats in 2+ videos, most repeated first, with one verbatim
  quote from its newest video and the other videos as "also in".
- ideas/_core_input.md: the top clusters with their quotes, for the agent writing CORE_IDEAS.md.
- ideas/_topic_input/<slug>.md: per topic, its clusters with quotes, for the playbook agents.

Run cluster_ideas.py first. Usage: python build_index.py <expert_dir> [n_core=70]
"""
import collections, json, re, sys
from pathlib import Path

repo = Path(sys.argv[1])
n_core = int(sys.argv[2]) if len(sys.argv) > 2 else 70
meta = json.loads((repo / "videos.json").read_text())
clusters = json.loads((repo / "ideas/_clusters.json").read_text())

TOPICS = {
    "offers": "Offers", "pricing": "Pricing", "lead-generation": "Lead generation",
    "marketing-content": "Marketing & content", "sales": "Sales",
    "retention-monetization": "Retention & monetization", "scaling-growth": "Scaling & growth",
    "strategy-planning": "Strategy & planning", "hiring": "Hiring", "leadership": "Leadership",
    "team-performance": "Team performance", "delegation": "Delegation",
    "entrepreneurship": "Entrepreneurship", "decision-making": "Decision-making",
    "productivity-focus": "Productivity & focus", "habits-discipline": "Habits & discipline",
    "motivation-mindset": "Motivation & mindset", "confidence-fear": "Confidence & fear",
    "resilience-setbacks": "Resilience & setbacks", "learning-mastery": "Learning & mastery",
    "money": "Money & wealth", "being-hired-career": "Being hired & career",
    "work-life-family": "Work, life & family", "health-energy": "Health & energy",
}


def secs(ts):
    p = [int(x) for x in ts.split(":")]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def link(m, q):
    return f"https://www.youtube.com/watch?v={m['video_id']}&t={secs(q['ts'])}s"


def short(title, n=60):
    return title if len(title) <= n else title[:n].rsplit(" ", 1)[0] + " …"


# --- index.json / INDEX.md -------------------------------------------------
entries = []
for f in sorted((repo / "ideas").glob("*.json")):
    if f.name.startswith("_"):
        continue
    d = json.loads(f.read_text())
    m = meta.get(d["video_id"], {})
    entries.append({
        "video_id": d["video_id"], "title": d["title"], "date": m.get("date"),
        "duration_min": round(int(m.get("duration_s") or 0) / 60), "topics": d.get("topics", []),
        "one_line": d.get("one_line", ""), "use_when": d.get("use_when", ""),
        "ideas": [i["name"] for i in d["ideas"]], "ideas_file": f"ideas/{f.name}",
        "transcript": f"transcripts/{f.name.replace('.json', '.md')}", "url": m.get("url"),
    })
entries.sort(key=lambda e: e["date"] or "", reverse=True)
(repo / "index.json").write_text(json.dumps(entries, indent=1, ensure_ascii=False))

guides = {p.stem for p in (repo / "topics").glob("*.md")} if (repo / "topics").exists() else set()
out = ["# Index by topic", "",
       "**The essence first: [CORE_IDEAS.md](CORE_IDEAS.md)**, his core ideas in his own words. "
       "**Every idea he repeats: [IDEAS.md](IDEAS.md)**, most repeated first.", "",
       f"{len(entries)} videos. Each entry: title (links to the transcript), length, date, the one-line "
       "takeaway. A video is listed under every topic it covers; ★ marks its main topic.", "",
       " · ".join(f"[{TOPICS[k]}](#{k})" for k in TOPICS), ""]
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
        out.append(f"- {star}[{e['title']}]({e['transcript']}) ({e['duration_min']} min, "
                   f"{e['date'] or '?'}): {e['one_line']}")
    out.append("")
(repo / "INDEX.md").write_text("\n".join(out))

# --- IDEAS.md ---------------------------------------------------------------
rep = [c for c in clusters if c["n_videos"] >= 2]
out = ["# Every idea he repeats", "",
       f"{len(rep)} ideas that come up in two or more of his {len(entries)} videos, most repeated first. "
       "How often he repeats an idea is a good signal for how central it is to him. Each with one "
       "verbatim quote from the newest video that has it, then the other videos. Merged automatically "
       "by meaning (scripts/cluster_ideas.py), so a few groups are rough. The essence is in "
       "[CORE_IDEAS.md](CORE_IDEAS.md).", ""]
curated = {}
for f in sorted((repo / "ideas/_curated").glob("*.json")) if (repo / "ideas/_curated").exists() else []:
    try:
        curated.update({int(k): v for k, v in json.loads(f.read_text()).items()})
    except (json.JSONDecodeError, ValueError):
        pass
for c in rep:
    top, q, name = c["members"][0], c["members"][0]["quotes"][0], c["names"][0][0]
    cu = curated.get(c["id"])
    if cu:  # the curated quote, if it really is one of the cluster's quotes
        hit = next(((m, x) for m in c["members"] if m["video_id"] == cu.get("video_id")
                    for x in m["quotes"] if x["text"] == cu.get("text")), None)
        if hit:
            top, q = hit
            c["members"].remove(top); c["members"].insert(0, top)
        name = cu.get("name") or name
    alts = ", ".join(n for n, _ in c["names"][:4] if n != name)
    out += [f"### {name} ({c['n_videos']} videos)", ""]
    if alts:
        out += [f"Also called: {alts}", ""]
    out += [f"> \"{q['text']}\" ([{short(top['title'])}, {q['ts']}]({link(top, q)}))", ""]
    seen, also = {top["video_id"]}, []
    for m in c["members"][1:]:
        if m["video_id"] in seen:
            continue
        seen.add(m["video_id"])
        also.append(f"[{short(m['title'], 45)}]({link(m, m['quotes'][0])})")
    if also:
        out += ["Also in: " + " · ".join(also), ""]
(repo / "IDEAS.md").write_text("\n".join(out))


# --- agent inputs -------------------------------------------------------------
def dump(c, max_members=14):
    lines = [f"## Cluster {c['id']}: {c['names'][0][0]} ({c['n_videos']} videos, {c['n_mentions']} mentions)",
             "Names used: " + "; ".join(f"{n} ×{k}" for n, k in c["names"][:8]),
             "Topics: " + ", ".join(t for t, _ in c["topics"][:3] if t), ""]
    seen = set()
    for m in c["members"]:  # newest first
        if m["video_id"] not in seen and len(seen) >= max_members:
            continue
        seen.add(m["video_id"])
        who = f" · speaker: {m['speaker']}" if m.get("speaker") and m["speaker"] != "Alex Hormozi" else ""
        lines.append(f"- **{m['title']}** ({m['date'] or '?'}{who}) — {m['gist']}")
        for q in m["quotes"]:
            lines.append(f"  - [{q['ts']}]({link(m, q)}) \"{q['text']}\"")
    return "\n".join(lines) + "\n"


(repo / "ideas/_core_input.md").write_text(
    f"# Top {n_core} idea clusters by number of videos\n\n" + "\n".join(dump(c) for c in clusters[:n_core]))
tdir = repo / "ideas/_topic_input"; tdir.mkdir(exist_ok=True)
for key in TOPICS:
    cs = [c for c in clusters if any(t == key for t, _ in c["topics"][:2])]
    if cs:
        (tdir / f"{key}.md").write_text(f"# Topic {key}: {len(cs)} idea clusters, most repeated first\n\n"
                                        + "\n".join(dump(c, 6) for c in cs[:120]))
print(len(entries), "videos indexed,", len(rep), "repeated ideas,", len(list(tdir.glob('*.md'))), "topic inputs")
