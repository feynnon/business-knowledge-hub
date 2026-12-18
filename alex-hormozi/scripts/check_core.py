"""Check that every quote in CORE_IDEAS.md (or another .md) occurs verbatim in the transcripts.

Quotes: every text in double quotes with 4+ words. Pieces split by "…", "..." or
[editorial inserts] are checked one by one. Usage: python check_core.py <expert_dir> [file=CORE_IDEAS.md]
"""
import re, sys
from pathlib import Path

repo = Path(sys.argv[1]); name = sys.argv[2] if len(sys.argv) > 2 else "CORE_IDEAS.md"


def norm(s):
    s = re.sub(r"\[music\]", " ", s, flags=re.I).lower().replace("’", "'").replace("‘", "'")
    s = re.sub(r"\[\d+:\d\d\]", " ", s)
    return re.sub(r"[^a-z0-9%$']+", " ", s).strip()


corpus = " ".join(norm(p.read_text()) for p in (repo / "transcripts").glob("*.md"))
pieces = []
for line in (repo / name).read_text().splitlines():
    # every "…" pair on the line; cuts ("…", "...") and [editorial inserts] split a quote
    for q in re.findall(r'"([^"]+)"', re.sub(r"\]\(http[^)]*\)", "]", line)):
        for p in re.split(r"\s*(?:…|\.\.\.|\[[^\]]*\])\s*", q):
            if len(p.split()) >= 4:
                pieces.append(p)
missing = [p for p in pieces if norm(p) not in corpus]
print(f"{len(pieces)} quote pieces, {len(missing)} not found")
for m in missing:
    print("  MISSING:", m[:150])
