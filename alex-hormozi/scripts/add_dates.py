"""Add upload dates to videos.json and the transcripts' front matter.

Usage: python add_dates.py <repo_dir>
"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

repo = Path(sys.argv[1])
meta_path = repo / "videos.json"
meta = json.loads(meta_path.read_text())


def date_of(vid):
    r = subprocess.run(["yt-dlp", "--js-runtimes", "node", "--remote-components", "ejs:github", "--skip-download", "--print", "%(upload_date)s",
                        f"https://www.youtube.com/watch?v={vid}"], capture_output=True, text=True)
    d = r.stdout.strip()
    return vid, (f"{d[:4]}-{d[4:6]}-{d[6:]}" if re.fullmatch(r"\d{8}", d) else None)


todo = [v for v, m in meta.items() if not m.get("date")]
with ThreadPoolExecutor(4) as ex:
    for vid, date in ex.map(date_of, todo):
        if not date:
            print("no date", vid); continue
        meta[vid]["date"] = date
        f = repo / "transcripts" / meta[vid]["file"]
        s = f.read_text()
        if "\ndate:" not in s.split("\n---", 1)[0]:
            s = s.replace(f"\nurl: {meta[vid]['url']}\n", f"\nurl: {meta[vid]['url']}\ndate: {date}\n", 1)
            f.write_text(s)
meta_path.write_text(json.dumps(dict(sorted(meta.items(), key=lambda kv: kv[1].get("date") or "", reverse=True)),
                                indent=1, ensure_ascii=False))
print(sum(1 for m in meta.values() if m.get("date")), "of", len(meta), "dated")
