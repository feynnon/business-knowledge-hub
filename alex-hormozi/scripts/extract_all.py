"""Extract ideas from every transcript that has none yet, with headless Claude workers.

Runs until no transcript is left and the transcription (screen session "hormozi")
has finished. Each worker gets a batch from next_batches.py and follows
EXTRACT_BRIEF.md. Log: ~/.cache/hormozi-extract.log

Usage: python extract_all.py <expert_dir> [workers]
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}

PROMPT = """Follow the brief at {repo}/scripts/EXTRACT_BRIEF.md exactly; read it first.
Transcripts are in {repo}/transcripts/, write the JSON files to {repo}/ideas/.
Process these files: {files}
Read each transcript in full (in parts with offset/limit if long). Quotes character for
character. Aim for 6-15 ideas per video (more only for long dense ones). Write each JSON
file yourself with the Write tool. When done, run
python3 {repo}/scripts/check_ideas.py {repo} {jsons}
and fix any idea whose quotes were all dropped. Edit nothing else."""


def transcribing():
    """True while a transcription job of this expert is queued or running in build-slot."""
    r = subprocess.run([str(Path.home() / ".local/bin/build-slot"), "status"], capture_output=True, text=True)
    return "hormozi transcribe" in r.stdout


def batches():
    r = subprocess.run([sys.executable, str(repo / "scripts/next_batches.py"), str(repo), str(workers)],
                       capture_output=True, text=True)
    return [l.split() for l in r.stdout.splitlines() if l.strip()]


def run(files):
    jsons = " ".join(f.replace(".md", ".json") for f in files)
    p = PROMPT.format(repo=repo, files=" ".join(files), jsons=jsons)
    r = subprocess.run(["claude", "-p", p, "--model", "sonnet", "--no-session-persistence",
                        "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Bash(python3:*)",
                        "--add-dir", str(repo)],
                       cwd=repo, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=3600)
    missing = [f for f in files if not (repo / "ideas" / f.replace(".md", ".json")).exists()]
    if missing:  # free them for a later batch
        claimed = repo / "ideas/.claimed"
        claimed.write_text("\n".join(l for l in claimed.read_text().split() if l not in missing) + "\n")
    print(time.strftime("%H:%M"), "done", len(files) - len(missing), "of", len(files),
          "| missing:", missing or "-", "|", r.stdout.strip()[-200:].replace("\n", " "), flush=True)


with ThreadPoolExecutor(workers) as ex:
    while True:
        bs = batches()
        if bs:
            list(ex.map(run, bs))
            continue
        if not transcribing():
            break
        time.sleep(120)
print("all extracted", flush=True)
