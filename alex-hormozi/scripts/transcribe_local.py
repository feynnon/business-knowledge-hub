"""Transcribe videos locally for which fetch_transcripts.py got no captions.

YouTube rate-limits caption downloads quickly; audio downloads still work.
So: download audio with yt-dlp, cut it into 2-minute pieces with ffmpeg,
transcribe each piece with a local speech model (`sokki transcribe`, Parakeet,
~50x real time on Apple Silicon), one paragraph per piece with its [mm:ss].

Usage: python transcribe_local.py <repo_dir> <work_dir> [--channel URL] [--tabs videos,shorts] [--max N]
Heavy job: run it through ~/.local/bin/build-slot (see PycharmProjects/CLAUDE.md).
Audio and pieces are deleted once a video is transcribed.
"""
import pathlib as _pl, sys as _sys
if (_pl.Path(__file__).resolve().parent.parent / "STOP-TRANSCRIBE.txt").exists():
    _sys.exit("STOP-TRANSCRIBE.txt exists: Sokki release manager stopped this job (see the file)")

import json, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


CHANNEL = arg("--channel", "https://www.youtube.com/@AlexHormozi")
TABS = arg("--tabs", "videos").split(",")
MAX = int(arg("--max", "100000"))  # videos per run, so a build-slot job stays short
CHUNK = 120
repo, work = Path(sys.argv[1]), Path(sys.argv[2])
out = repo / "transcripts"; out.mkdir(exist_ok=True)
work.mkdir(parents=True, exist_ok=True)
meta_path = repo / "videos.json"
meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}


def listing(tab):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "--print",
                        "%(id)s\t%(duration)s\t%(title)s", f"{CHANNEL}/{tab}"],
                       capture_output=True, text=True)
    return [(tab, *l.split("\t", 2)) for l in r.stdout.splitlines() if l.strip()]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]


def download(item):
    vid = item[1]
    if not list(work.glob(f"{vid}.m4a")):
        subprocess.run(["yt-dlp", "-q", "--js-runtimes", "node", "--remote-components", "ejs:github", "-f", "ba[ext=m4a]/ba",
                        "-x", "--audio-format", "m4a", "-o", str(work / f"{vid}.%(ext)s"),
                        f"https://www.youtube.com/watch?v={vid}"], capture_output=True)
    return item


def transcribe(item):
    kind, vid, dur, title = item
    audio = work / f"{vid}.m4a"
    if not audio.exists():
        print("FAIL download", vid, title, flush=True); return
    cdir = work / vid; cdir.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(audio), "-ac", "1", "-ar", "16000",
                    "-f", "segment", "-segment_time", str(CHUNK), str(cdir / "%04d.wav")], check=True)
    def stt(chunk):
        for attempt in range(3):  # parallel calls can hang now and then
            try:
                r = subprocess.run(["sokki", "transcribe", str(chunk), "--json"],
                                   capture_output=True, text=True, timeout=90)
                return json.loads(r.stdout).get("text", "").strip()
            except (subprocess.TimeoutExpired, json.JSONDecodeError):
                print("retry", chunk, flush=True)
        return ""

    paras = []
    with ThreadPoolExecutor(1) as pool:  # one at a time: heavy-jobs rule (PycharmProjects/CLAUDE.md)
        for i, text in enumerate(pool.map(stt, sorted(cdir.glob("*.wav")))):
            if text:
                s = i * CHUNK
                paras.append(f"[{s//60:02d}:{s%60:02d}] {text}")
    url = f"https://www.youtube.com/watch?v={vid}"
    fname = f"{slug(title)}_{vid}.md"
    head = (f"---\ntitle: \"{title}\"\nvideo_id: {vid}\nurl: {url}\n"
            f"duration_s: {dur}\ntype: {kind}\nsource: local speech-to-text (Parakeet)\n---\n\n# {title}\n\n")
    (out / fname).write_text(head + "\n\n".join(paras) + "\n")
    meta[vid] = {"title": title, "duration_s": dur, "type": kind, "url": url, "file": fname,
                 "source": "local-stt"}
    meta_path.write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    shutil.rmtree(cdir, ignore_errors=True); audio.unlink(missing_ok=True)
    print("OK", title, flush=True)


todo = [it for t in TABS for it in listing(t)
        if not (it[1] in meta and (out / meta[it[1]]["file"]).exists())]
todo = todo[:MAX]
print(len(todo), "to transcribe", flush=True)
with ThreadPoolExecutor(4) as ex:  # downloads in parallel, transcription one at a time (GPU)
    for item in ex.map(download, todo):
        transcribe(item)
print(len(meta), "transcripts total", flush=True)
