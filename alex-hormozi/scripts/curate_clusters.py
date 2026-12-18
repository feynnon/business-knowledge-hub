"""For every idea repeated in 2+ videos, pick a clean name and its clearest quote.

Headless Claude workers (Sonnet) get batches of clusters from ideas/_clusters.json and
write ideas/_curated/<n>.json: {"<cluster id>": {"name", "video_id", "ts", "text",
"kind": "own" | "familiar"}}. build_index.py uses it for IDEAS.md. Re-run safe: done
batches are skipped, but cluster ids change whenever cluster_ideas.py is re-run, so delete
ideas/_curated/ after re-clustering.

Usage: python curate_clusters.py <expert_dir> [workers=4]
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
clusters = [c for c in json.loads((repo / "ideas/_clusters.json").read_text()) if c["n_videos"] >= 2]
outdir = repo / "ideas/_curated"; outdir.mkdir(exist_ok=True)

PROMPT = """Below are clusters of ideas Alex Hormozi repeats across his videos (merged
automatically by meaning, so a cluster can be a little mixed). For EACH cluster:
- name: a short, specific name for the idea (his own label if he has one, e.g. "Value equation",
  "Rule of 100"; otherwise like "Eliminate before you automate"). If the cluster mixes ideas,
  name the dominant one.
- the single quote, copied exactly from the list below, that states the idea most clearly and
  generally (the definition or rule, not a client-specific example). Prefer newer videos when
  equally clear. Give its video_id, ts and text exactly as listed.
- kind: "own" if this is his own framework or a distinctive take, "familiar" if it is widely
  known business or self-help advice.
Write ONLY a JSON object to {out} with the Write tool, keyed by cluster id:
{{"12": {{"name": "...", "video_id": "...", "ts": "mm:ss", "text": "...", "kind": "own"}}, ...}}
No other output files.

{body}"""


def dump(c):
    lines = [f"### Cluster {c['id']} ({c['n_videos']} videos) names: " + "; ".join(n for n, _ in c["names"][:5])]
    seen = set()
    for m in c["members"]:
        if m["video_id"] in seen or len(seen) >= 6:
            continue
        seen.add(m["video_id"])
        for q in m["quotes"][:2]:
            lines.append(f"- video_id={m['video_id']} ts={q['ts']} ({m['title']}, {m['date'] or '?'}): \"{q['text']}\"")
    return "\n".join(lines)


def run(args):
    n, batch = args
    out = outdir / f"{n:03d}.json"
    if out.exists():
        return
    p = PROMPT.format(out=out, body="\n\n".join(dump(c) for c in batch))
    subprocess.run(["claude", "-p", p, "--model", "sonnet", "--no-session-persistence",
                    "--allowedTools", "Write", "--add-dir", str(repo)],
                   cwd=repo, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1800)
    print(n, "ok" if out.exists() else "FAILED", flush=True)


batches = [clusters[i:i + 30] for i in range(0, len(clusters), 30)]
with ThreadPoolExecutor(workers) as ex:
    list(ex.map(run, enumerate(batches)))
cur = {}
for f in sorted(outdir.glob("*.json")):
    try:
        cur.update(json.loads(f.read_text()))
    except json.JSONDecodeError:
        print("bad json", f.name)
print(len(cur), "of", len(clusters), "clusters curated")
