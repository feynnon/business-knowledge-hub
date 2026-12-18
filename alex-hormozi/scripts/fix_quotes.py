"""Make every quote in topics/*.md verbatim: headless Claude workers fix the ones
check_core.py can't find in the transcripts (exact wording, or no quotation marks).

Usage: python fix_quotes.py <expert_dir> [workers=4]
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}

PROMPT = """In {f}, these quoted passages are not verbatim in the transcripts ({repo}/transcripts/):
{missing}
For each one: find his real wording (grep -i -n a few distinctive words in the transcripts).
If found, replace the quote with the exact transcript text (cuts only as " … " between two exact
pieces; no [inserts] inside quotes). If not found, remove the quotation marks and make it a
plain paraphrase. Change nothing else in the file. Then run
python3 {repo}/scripts/check_core.py {repo} {rel}
and repeat until it reports 0 not found."""


def run(f):
    rel = f.relative_to(repo)
    r = subprocess.run([sys.executable, str(repo / "scripts/check_core.py"), str(repo), str(rel)],
                       capture_output=True, text=True)
    missing = [l.strip()[9:] for l in r.stdout.splitlines() if l.strip().startswith("MISSING:")]
    if not missing:
        return
    subprocess.run(["claude", "-p", PROMPT.format(f=f, repo=repo, rel=rel, missing="\n".join(f"- {m}" for m in missing)),
                    "--model", "sonnet", "--no-session-persistence",
                    "--allowedTools", "Read", "Edit", "Grep", "Bash(grep:*)", "Bash(python3:*)", "--add-dir", str(repo)],
                   cwd=repo, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1800)
    r = subprocess.run([sys.executable, str(repo / "scripts/check_core.py"), str(repo), str(rel)],
                       capture_output=True, text=True)
    print(rel, r.stdout.splitlines()[0], flush=True)


with ThreadPoolExecutor(workers) as ex:
    list(ex.map(run, sorted((repo / "topics").glob("*.md"))))
