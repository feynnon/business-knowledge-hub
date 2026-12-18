"""List transcripts with missing 2-minute pieces (speech-to-text failed on them).

Usage: python find_gaps.py <expert_dir> [--redo]
--redo deletes those transcripts and their ideas/*.json so the next run of
transcribe_local.py and extract_all.py does them again.
"""
import json, math, re, sys
from pathlib import Path

repo = Path(sys.argv[1]); redo = "--redo" in sys.argv
meta = json.loads((repo / "videos.json").read_text())
bad = []
for vid, m in meta.items():
    f = repo / "transcripts" / m["file"]
    if not f.exists():
        continue
    have = {int(a) * 60 + int(b) for a, b in re.findall(r"^\[(\d+):(\d\d)\]", f.read_text(), re.M)}
    want = {i * 120 for i in range(math.ceil(int(m.get("duration_s") or 0) / 120))}
    # the last piece can be silent or a few seconds of music: ignore it
    missing = sorted(want - have - {max(want, default=0)})
    if missing:
        bad.append((vid, m["file"], len(missing), len(want)))
for vid, fn, k, n in bad:
    print(f"{k}/{n} pieces missing  {fn}")
    if redo:
        (repo / "transcripts" / fn).unlink()
        (repo / "ideas" / fn.replace(".md", ".json")).unlink(missing_ok=True)
        del meta[vid]
if redo and bad:
    claimed = repo / "ideas/.claimed"
    if claimed.exists():
        gone = {fn for _, fn, _, _ in bad}
        claimed.write_text("\n".join(l for l in claimed.read_text().split() if l not in gone) + "\n")
    (repo / "videos.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
print(len(bad), "transcripts with gaps")
