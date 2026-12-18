"""Give undated videos an approximate date (YYYY-MM) from the channel order.

YouTube sometimes blocks the date lookup (sign-in check). The channel list is ordered
newest first, so an undated video is at least as new as the next older dated one.
Marks them with "date_approx": true. Usage: python approx_dates.py <expert_dir>
"""
import json, subprocess, sys
from pathlib import Path

repo = Path(sys.argv[1])
r = subprocess.run(["yt-dlp", "--flat-playlist", "--print", "%(id)s",
                    "https://www.youtube.com/@AlexHormozi/videos"], capture_output=True, text=True)
order = r.stdout.split() or json.loads((repo / "scripts/channel_order.json").read_text())
meta = json.loads((repo / "videos.json").read_text())
known = [(i, meta[v]["date"]) for i, v in enumerate(order)
         if v in meta and meta[v].get("date") and not meta[v].get("date_approx")]
n = 0
for i, v in enumerate(order):
    if v in meta and (not meta[v].get("date") or meta[v].get("date_approx")):
        older = [d for j, d in known if j > i]
        newer = [d for j, d in known if j < i]
        if older or newer:
            meta[v]["date"] = (older[0] if older else newer[-1])[:7]
            meta[v]["date_approx"] = True
            n += 1
(repo / "videos.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
print(n, "approximate dates")
