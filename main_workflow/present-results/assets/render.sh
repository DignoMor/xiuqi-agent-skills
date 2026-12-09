#!/usr/bin/env bash
# Entrypoint for a present-results folder: resolve inputs, plot, validate.
# This is the only machine-specific file in the folder. Keep plot.py and the
# per-plot scripts portable by passing every resolved path as an argument.
set -euo pipefail
folder="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Edit: the workspace root that holds .venv and .agents/.
workspace="$(cd "$folder/../../.." && pwd)"
python="$workspace/.venv/bin/python"
validator="$workspace/.agents/skills/xp-agent-skills/main_workflow/present-results/scripts/validate_deck.py"

# Edit: resolve each abstract data path at run time, exactly as the workspace
# data rule (.xp-agent-skills/doc/data.md) says, and check that it exists.
# If that rule resolves through a tool, first check that the tool is on PATH
# and name the environment to activate (per the workspace environment rule).
# Keep each resolved path in one variable, for example
#   input_directory="<abstract path resolved per the workspace data rule>"
#   test -d "$input_directory" || { echo "Missing input: $input_directory" >&2; exit 1; }

# Edit: pass resolved inputs explicitly, for example
#   "$python" "$folder/plot.py" --input "$input_directory/<file>" "$@"
"$python" "$folder/plot.py" "$@"

"$python" "$validator" "$folder/slide.md" --browser
