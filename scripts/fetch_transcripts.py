"""Fetch transcripts for every video on Eric Partaker's YouTube channel.

Usage: python fetch_transcripts.py <repo_dir> [--workers N] [--o11]
Needs: yt-dlp, youtube-transcript-api. Optional: the o11 CLI as fallback.
Re-runnable: skips videos already downloaded, so it also picks up new uploads.

Order of sources per video:
1. YouTube directly (youtube-transcript-api). YouTube rate-limits this after ~20 videos.
2. o11's free transcript tool (sft#free/youtube/transcript), in parallel.
"""
import json, re, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from youtube_transcript_api import YouTubeTranscriptApi

CHANNEL = "https://www.youtube.com/@EricPartaker1"
O11 = Path.home() / ".local/share/o11-wallet/bin/o11"
repo = Path(sys.argv[1])
workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 8
out = repo / "transcripts"; out.mkdir(exist_ok=True)
meta_path = repo / "videos.json"
meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
lock = threading.Lock()
api = YouTubeTranscriptApi()
blocked = "--o11" in sys.argv  # skip YouTube direct, go straight to o11


def listing(tab):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "--print",
                        "%(id)s\t%(duration)s\t%(title)s", f"{CHANNEL}/{tab}"],
                       capture_output=True, text=True)
    return [l.split("\t", 2) for l in r.stdout.splitlines() if l.strip()]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]


def fetch(vid):
    """Returns [(text, start_seconds)]."""
    global blocked
    if not blocked:
        try:
            return [(s.text, s.start) for s in
                    api.fetch(vid, languages=["en", "en-US", "en-GB"]).snippets]
        except Exception as e:
            if "Blocked" not in type(e).__name__:
                raise
            blocked = True
    r = subprocess.run([str(O11), "call", "sft#free/youtube/transcript", "--input",
                        json.dumps({"video": vid, "language": "en"})],
                       capture_output=True, text=True)
    d = json.loads(r.stdout)
    if d.get("state") != "succeeded" or not d.get("result"):
        raise RuntimeError(f"o11 {d.get('state')}: {d.get('error')}")
    return [(s["text"], s["startMs"] / 1000) for s in d["result"]["segments"]]


def paragraphs(snippets):
    """One paragraph per ~60 s, prefixed with its [mm:ss] start."""
    paras, buf, start = [], [], 0.0
    for text, t in snippets:
        if not buf:
            start = t
        buf.append(text.replace("\n", " "))
        if t - start >= 60:
            paras.append((start, buf)); buf = []
    if buf:
        paras.append((start, buf))
    return [f"[{int(s)//60:02d}:{int(s)%60:02d}] " + " ".join(b) for s, b in paras]


def work(item):
    kind, vid, dur, title = item
    try:
        snippets = fetch(vid)
    except Exception as e:
        print("FAIL", vid, title, type(e).__name__, str(e)[:120], flush=True); return
    url = f"https://www.youtube.com/watch?v={vid}"
    fname = f"{slug(title)}_{vid}.md"
    head = (f"---\ntitle: \"{title}\"\nvideo_id: {vid}\nurl: {url}\n"
            f"duration_s: {dur}\ntype: {kind}\n---\n\n# {title}\n\n")
    (out / fname).write_text(head + "\n\n".join(paragraphs(snippets)) + "\n")
    with lock:
        meta[vid] = {"title": title, "duration_s": dur, "type": kind, "url": url, "file": fname}
        meta_path.write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    print("OK", title, flush=True)


todo = [(k, *v) for k in ("videos", "shorts") for v in listing(k)
        if not (v[0] in meta and (out / meta[v[0]]["file"]).exists())]
print(len(todo), "to fetch", flush=True)
# first one serially, so we learn whether YouTube blocks us before going parallel
if todo:
    work(todo[0])
with ThreadPoolExecutor(workers if blocked else 1) as ex:
    list(ex.map(work, todo[1:]))
print(len(meta), "transcripts total", flush=True)
