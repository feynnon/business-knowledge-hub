#!/bin/zsh
# Add Alex Hormozi videos that have no transcript yet (the ~200 oldest, and new uploads).
#
#   scripts/update.sh
#
# Steps: transcribe through the build queue (one video job of 15 at a time, low priority,
# heavy-jobs rule in ~/PycharmProjects/CLAUDE.md) -> dates -> idea extraction (headless
# Claude, Sonnet) -> clustering (queue) -> quote curation -> index, IDEAS.md, inputs.
# CORE_IDEAS.md and topics/ are not rewritten: have an agent update them from the new
# ideas/_core_input.md and ideas/_topic_input/ (scripts/CORE_BRIEF.md, TOPIC_BRIEF.md).
set -e
cd "$(dirname "$0")/.."
[ -f STOP-TRANSCRIBE.txt ] && { cat STOP-TRANSCRIBE.txt; exit 1; }
VENV="${VENV:-$HOME/.cache/eric-partaker-venv}"
[ -x "$VENV/bin/yt-dlp" ] || { python3 -m venv "$VENV" && "$VENV/bin/pip" -q install yt-dlp sentence-transformers scikit-learn; }
export PATH="$VENV/bin:$PATH"

while true; do
  before=$(ls transcripts | wc -l)
  ~/.local/bin/build-slot run --priority low --name "business-knowledge-hub: transcribe 15 Hormozi videos" -- \
    "$VENV/bin/python" -I scripts/transcribe_local.py . "$HOME/.cache/hormozi-audio" --max 15
  [ $(ls transcripts | wc -l) -gt $before ] || break
done
python3 scripts/find_gaps.py .
python -I scripts/add_dates.py . || true          # YouTube may ask for sign-in
python -I scripts/approx_dates.py .                # then: approximate dates from the channel order
python3 scripts/extract_all.py . 4
python3 scripts/check_ideas.py .
rm -rf ideas/_curated
~/.local/bin/build-slot run --priority low --name "business-knowledge-hub: cluster Hormozi ideas" -- \
  "$VENV/bin/python" scripts/cluster_ideas.py "$PWD" 0.45
python3 scripts/curate_clusters.py . 4
python3 scripts/build_index.py . 70
