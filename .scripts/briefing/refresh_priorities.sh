#!/bin/zsh
# Refresh the published priority snapshot the 7am cloud briefing reads.
# Runs locally (the cloud cannot see Tasks.md). Safe to run repeatedly.
set -euo pipefail
VAULT="/Users/chess/dex"
WORK="$VAULT/.scripts/briefing"
cd "$VAULT"
"$VAULT/.venv/bin/python3" -I "$WORK/export_priorities.py"
echo "Snapshot written. Publish step is run by Claude (artifact URL 4DAmnf1bBqwiqZmYcsoQ2E)."
