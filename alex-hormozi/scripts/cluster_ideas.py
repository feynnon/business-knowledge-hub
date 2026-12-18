"""Merge the same idea across videos: cluster ideas/*.json by meaning.

Embeds "name. gist" of every extracted idea with a small local model
(all-MiniLM-L6-v2) and clusters them (agglomerative, cosine). Writes
ideas/_clusters.json, biggest first: how many videos repeat the idea is the
signal for what is core to the expert.

Usage: python cluster_ideas.py <expert_dir> [distance_threshold=0.4]
Needs: sentence-transformers, scikit-learn.
"""
import collections, json, sys
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.cluster import AgglomerativeClustering

repo = Path(sys.argv[1])
thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
meta = json.loads((repo / "videos.json").read_text())

items = []
for f in sorted((repo / "ideas").glob("*.json")):
    if f.name.startswith("_"):
        continue
    d = json.loads(f.read_text())
    m = meta.get(d["video_id"], {})
    for i in d["ideas"]:
        items.append({"video_id": d["video_id"], "title": d["title"], "date": m.get("date"),
                      "file": f.name.replace(".json", ".md"), "name": i["name"], "gist": i.get("gist", ""),
                      "kind": i.get("kind"), "topic": i.get("topic"), "speaker": i.get("speaker"),
                      "quotes": i["quotes"]})

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode([f"{x['name']}. {x['gist']}" for x in items], normalize_embeddings=True,
                   batch_size=128, show_progress_bar=False)
labels = AgglomerativeClustering(n_clusters=None, distance_threshold=thr, metric="cosine",
                                 linkage="average").fit_predict(emb)

groups = collections.defaultdict(list)
for x, l in zip(items, labels):
    groups[int(l)].append(x)
out = []
for members in groups.values():
    members.sort(key=lambda x: x["date"] or "", reverse=True)
    out.append({
        "names": collections.Counter(x["name"] for x in members).most_common(),
        "topics": collections.Counter(x["topic"] for x in members).most_common(),
        "n_videos": len({x["video_id"] for x in members}),
        "n_mentions": len(members),
        "members": members,
    })
out.sort(key=lambda c: (-c["n_videos"], -c["n_mentions"]))
for i, c in enumerate(out, 1):
    c["id"] = i
(repo / "ideas" / "_clusters.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(f"{len(items)} ideas from {len({x['video_id'] for x in items})} videos -> {len(out)} clusters")
for c in out[:25]:
    print(f"{c['n_videos']:4d} videos  {c['names'][0][0]}  | also: {', '.join(n for n, _ in c['names'][1:4])}")
