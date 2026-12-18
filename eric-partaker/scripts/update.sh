#!/bin/zsh
# Fetch transcripts of new videos on Eric Partaker's channel.
# Afterwards an agent writes their notes (scripts/NOTE_BRIEF.md), then rebuild the index.
#
#   scripts/update.sh
#   # agent: "write notes for transcripts without a note, following scripts/NOTE_BRIEF.md"
#   python3 scripts/build_index.py .
set -e
cd "$(dirname "$0")/.."
VENV="${VENV:-$HOME/.cache/eric-partaker-venv}"
[ -x "$VENV/bin/yt-dlp" ] || { python3 -m venv "$VENV" && "$VENV/bin/pip" -q install yt-dlp youtube-transcript-api; }
export PATH="$VENV/bin:$PATH"
python -I scripts/fetch_transcripts.py .                 # YouTube captions (fast, gets rate-limited)
# rest: local speech-to-text; a heavy job, so through the build queue (PycharmProjects/CLAUDE.md)
~/.local/bin/build-slot run --priority low --name "eric-partaker: transcribe" -- \
  "$VENV/bin/python" -I scripts/transcribe_local.py . "$HOME/.cache/eric-partaker-audio"
python -I scripts/add_dates.py .
echo "Transcripts without a note:"
for f in transcripts/*.md; do [ -f "notes/${f:t}" ] || echo "  ${f:t}"; done
