"""Check every quote in ideas/*.json against its transcript.

Keeps a quote only if it occurs verbatim in the transcript (ignoring case and
punctuation), and sets its timestamp to the paragraph where it actually starts.
Writes the cleaned files back and prints how many quotes were dropped.

Usage: python check_ideas.py <expert_dir> [ideas/<file>.json ...]   (default: all)
"""
import json, re, sys
from pathlib import Path

repo = Path(sys.argv[1])


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'")
    return re.sub(r"[^a-z0-9%$']+", " ", s).strip()


kept = dropped = 0
files = [Path(a) if Path(a).is_absolute() else repo / "ideas" / Path(a).name for a in sys.argv[2:]]
for f in files or sorted(p for p in (repo / "ideas").glob("*.json") if not p.name.startswith("_")):
    d = json.loads(f.read_text())
    t = (repo / "transcripts" / f.name.replace(".json", ".md")).read_text()
    paras = re.findall(r"^\[(\d+:\d\d)\] (.*)$", t, re.M)
    # one string for the whole text plus where each paragraph starts in it
    full, starts = "", []
    for ts, text in paras:
        starts.append((len(full), ts))
        full += norm(text) + " "
    for idea in d["ideas"]:
        good = []
        for q in idea.get("quotes", []):
            n = norm(q["text"])
            i = full.find(n) if len(n) > 20 else -1
            if i < 0:
                dropped += 1
                continue
            q["ts"] = [ts for pos, ts in starts if pos <= i][-1]
            good.append(q)
            kept += 1
        idea["quotes"] = good
    d["ideas"] = [i for i in d["ideas"] if i["quotes"]]
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print(f"quotes kept {kept}, dropped {dropped}")
