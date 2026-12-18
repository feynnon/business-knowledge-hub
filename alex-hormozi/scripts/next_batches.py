"""Print batches of transcripts that have no ideas/*.json yet, ~25k words each.

Usage: python next_batches.py <expert_dir> [max_batches]
Skips batches being worked on: a batch is listed in ideas/.claimed once printed.
"""
import sys
from pathlib import Path

repo = Path(sys.argv[1]); maxb = int(sys.argv[2]) if len(sys.argv) > 2 else 6
claimed_f = repo / "ideas" / ".claimed"; claimed_f.parent.mkdir(exist_ok=True)
claimed = set(claimed_f.read_text().split()) if claimed_f.exists() else set()
todo = [p for p in sorted((repo / "transcripts").glob("*.md"))
        if not (repo / "ideas" / (p.stem + ".json")).exists() and p.name not in claimed]
batches, cur, words = [], [], 0
for p in todo:
    w = len(p.read_text().split())
    if cur and (words + w > 25000 or len(cur) >= 8):
        batches.append(cur); cur, words = [], 0
    cur.append(p.name); words += w
if cur: batches.append(cur)
batches = batches[:maxb]
with claimed_f.open("a") as f:
    for b in batches: f.write("\n".join(b) + "\n")
for b in batches: print(" ".join(b))
print(f"# {len(todo)} pending", file=sys.stderr)
