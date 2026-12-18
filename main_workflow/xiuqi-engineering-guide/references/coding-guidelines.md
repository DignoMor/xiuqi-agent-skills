# Coding guidelines

Every coding guideline for local scripts lives in this list, one bullet per
guideline. Apply all of them while implementing and check each one during
review. Add, change, or retire a guideline here.

- **Reusable interface.** Implement reusable computation with explicit paths
  and parameters, keeping run-specific values in the Bash caller, following
  [Python and Bash responsibilities](local-script-boundaries.md#python-and-bash-responsibilities).
- **Explicit input files.** Have the Bash caller pass the path to each input
  file. Avoid accepting a directory and inferring filenames inside the script.
- **Resumable long jobs.** A long iterative job writes its results in small
  batches as it goes, so an interrupted run resumes from the completed batches
  instead of restarting and its progress is visible from the outputs or log
  while it runs. A batch counts as complete only once fully written.
- **Explicit exception handling.** Raise and catch the specific exception type
  for each failure, with a message naming the failing input or step, so every
  error traces to its cause. Do not use `RuntimeError`, a bare `except`, or
  `except Exception` as a catch-all for unrelated failures, and preserve the
  original traceback when re-raising.
