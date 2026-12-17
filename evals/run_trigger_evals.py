"""Trigger evals for the business-knowledge skill, against the real installed setup.

For each question in trigger_evals.json, start a fresh `claude -p` (with the user's
global CLAUDE.md, skills and settings, in an empty folder) and watch its first moves:

- triggered:     it loads the `business-knowledge` skill, or reads/greps the hub
- not triggered: it answers without doing so, or its first other tool call is
                 something else (that run is stopped before the tool executes)

Usage: python3 evals/run_trigger_evals.py [--runs 3] [--workers 6] [--only t01,n03] [--model M]
Writes evals/results/<timestamp>.json and prints a table. A question passes when the
majority of its runs match should_trigger.
"""
import argparse, json, os, select, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
SKILL = "business-knowledge"
HUB = "business-knowledge-hub"
NEUTRAL = {"ToolSearch", "TodoWrite"}  # may come before the skill; keep watching


def run_once(query, timeout, model):
    cmd = ["claude", "-p", query, "--output-format", "stream-json", "--verbose",
           "--include-partial-messages", "--no-session-persistence",
           "--disallowedTools", "Edit", "Write", "NotebookEdit"]
    if model:
        cmd += ["--model", model]
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    cwd = tempfile.mkdtemp(prefix="bk-eval-")
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                         stdin=subprocess.DEVNULL, cwd=cwd, env=env)
    buf, tool, args, first_other = "", None, "", None
    start = time.time()
    try:
        while time.time() - start < timeout:
            if p.poll() is not None and not select.select([p.stdout], [], [], 0)[0]:
                break
            if not select.select([p.stdout], [], [], 1.0)[0]:
                continue
            chunk = os.read(p.stdout.fileno(), 65536)
            if not chunk:
                break
            buf += chunk.decode("utf-8", "replace")
            while "\n" in buf:
                line, buf = buf.split("\n", 1)
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("type") == "result":
                    return False, first_other or "answered without the skill"
                if ev.get("type") != "stream_event":
                    continue
                se = ev["event"]
                if se.get("type") == "content_block_start" and se["content_block"].get("type") == "tool_use":
                    tool, args = se["content_block"]["name"], ""
                elif se.get("type") == "content_block_delta" and tool:
                    args += se["delta"].get("partial_json", "")
                    if SKILL in args or HUB in args:
                        return True, f"{tool}: {args[:80]}"
                elif se.get("type") == "content_block_stop" and tool:
                    if SKILL in args or HUB in args:
                        return True, f"{tool}: {args[:80]}"
                    if tool not in NEUTRAL:
                        return False, f"first tool was {tool}: {args[:80]}"
                    tool = None
        return False, "timeout"
    finally:
        if p.poll() is None:
            p.kill(); p.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--only", default="")
    ap.add_argument("--model", default=None)
    a = ap.parse_args()
    evals = json.loads((HERE / "trigger_evals.json").read_text())
    if a.only:
        evals = [e for e in evals if e["id"] in a.only.split(",")]
    jobs = [(e, i) for e in evals for i in range(a.runs)]
    with ThreadPoolExecutor(a.workers) as ex:
        outs = list(ex.map(lambda j: (j[0]["id"], *run_once(j[0]["query"], a.timeout, a.model)), jobs))
    results, passed = [], 0
    for e in evals:
        runs = [(t, why) for i, t, why in outs if i == e["id"]]
        hits = sum(t for t, _ in runs)
        ok = (hits * 2 > len(runs)) == e["should_trigger"]
        passed += ok
        results.append({**e, "triggered": f"{hits}/{len(runs)}", "pass": ok,
                        "evidence": [why for _, why in runs]})
        print(f"{'PASS' if ok else 'FAIL'}  {e['id']}  expect={'yes' if e['should_trigger'] else 'no ':3}  "
              f"triggered {hits}/{len(runs)}  {e['query'][:70]}")
    print(f"\n{passed}/{len(evals)} passed")
    out = HERE / "results" / f"{datetime.now():%Y-%m-%d_%H%M}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"runs_per_question": a.runs, "model": a.model or "default",
                               "passed": passed, "total": len(evals), "results": results},
                              indent=1, ensure_ascii=False))
    print("written", out)


if __name__ == "__main__":
    main()
