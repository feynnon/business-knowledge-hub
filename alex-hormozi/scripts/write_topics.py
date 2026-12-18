"""Write topics/<slug>.md for every topic input that has no playbook yet (headless Claude).

Usage: python write_topics.py <expert_dir> [workers=4] [model=opus]
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
model = sys.argv[3] if len(sys.argv) > 3 else "opus"
env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
(repo / "topics").mkdir(exist_ok=True)

PROMPT = """Write the topic playbook for "{slug}" following the brief {repo}/scripts/TOPIC_BRIEF.md
exactly; read it first. Your main input is {repo}/ideas/_topic_input/{slug}.md (read all of it,
in parts). Write the result to {repo}/topics/{slug}.md with the Write tool. Edit nothing else."""


def run(slug):
    out = repo / "topics" / f"{slug}.md"
    if out.exists():
        return
    subprocess.run(["claude", "-p", PROMPT.format(repo=repo, slug=slug), "--model", model,
                    "--no-session-persistence", "--allowedTools", "Read", "Write", "Glob", "Grep",
                    "Bash(grep:*)", "Bash(sed:*)", "--add-dir", str(repo)],
                   cwd=repo, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=3600)
    print(time.strftime("%H:%M"), slug, "ok" if out.exists() else "FAILED", flush=True)


slugs = sorted(p.stem for p in (repo / "ideas/_topic_input").glob("*.md"))
with ThreadPoolExecutor(workers) as ex:
    list(ex.map(run, slugs))
print("playbooks:", len(list((repo / "topics").glob("*.md"))), "of", len(slugs))
