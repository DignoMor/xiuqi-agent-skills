#!/usr/bin/env bash
# Entrypoint for a present-results folder: resolve inputs, plot, validate.
# This is the only machine-specific file in the folder. Keep plot.py and the
# per-plot scripts portable by passing every resolved path as an argument.
set -euo pipefail
folder="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Replace both placeholders with shell-quoted values when generating this file.
# For a launcher, put each argument in its own array element.
validator={{PRESENT_RESULTS_VALIDATOR}}

# Edit: resolve each abstract data path at run time, exactly as the workspace
# data rule (.xiuqi-agent-skills/doc/data.md) says, and check that it exists.
# If that rule resolves through a tool, first check that the tool is on PATH
# and name the environment to activate (per the workspace environment rule).
# Keep each resolved path in one variable, for example
#   input_directory="<abstract path resolved per the workspace data rule>"
#   test -d "$input_directory" || { echo "Missing input: $input_directory" >&2; exit 1; }

python=({{PYTHON_COMMAND}})
if ! "${python[@]}" -c 'import sys; open(sys.argv[1], "rb").close()' "$validator"; then
    echo "Check the Python command and validator path: $validator" >&2
    exit 1
fi

# Use --plots-only as the first argument to regenerate figures without a deck.
if [[ ${1:-} == --plots-only ]]; then
    validation=(--plots-only "$folder")
    shift
elif [[ ${1:-} == --outline && -f ${2:-} ]]; then
    validation=("$2" --results-dir "$folder" --browser)
    shift 2
else
    echo "Choose --plots-only or --outline <path to working slide.md> before plot arguments." >&2
    exit 2
fi

# Edit: pass resolved inputs explicitly, for example
#   "${python[@]}" "$folder/plot.py" --input "$input_directory/<file>" "$@"
"${python[@]}" "$folder/plot.py" "$@"

"${python[@]}" "$validator" "${validation[@]}"
