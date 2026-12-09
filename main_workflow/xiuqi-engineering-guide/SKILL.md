---
name: xiuqi-engineering-guide
description: >-
  Engineering guidelines for YuLab pipeline local scripts: interface design at
  the CLI seam and coding guidelines. Use when designing, specifying,
  implementing, testing, or reviewing a local script.
---

# Xiuqi Engineering Guide

How a local script is shaped and written. The "Local program boundary"
section of `/formulating-plan` decides what becomes a script; this guide
covers the rest.

- **Python and Bash responsibilities** applies from planning through
  alignment and decides which values a script takes as arguments.
- **Interface design** applies when settling interface decisions and writing
  the spec, and governs internal structure during implementation.
- **Coding guidelines** apply while implementing and are checked at review.

## Python and Bash responsibilities

Local Python programs expose reusable interfaces through explicit input paths,
output paths, and meaningful parameters. Keep dataset selections, scope-specific
paths, analysis thresholds, model selections, and orchestration in Bash templates
and substitution lists. When a workflow step is useful to run independently and
has clear inputs and outputs, prefer giving it its own CLI so Bash can compose
it with other tools. Resolve abstract data paths in Bash at runtime and pass
resolved paths to Python. Python owns computation and necessary input validation,
independently of the pipeline directory layout. Keep intrinsic algorithm
constants in Python; parameterize values that vary across intended uses. A
configuration framework is not required, and every constant need not become an
argument.

## Interface design

### Vocabulary

- **Interface**: everything a caller must know to use the script correctly.
  The arguments are part of it; so are the files it reads and writes, their
  ordering and identity rules, the exit status, and what a failed or repeated
  run leaves behind.
- **Seam**: the place where the interface is crossed. For a local script the
  seam is its CLI run as a subprocess. The Bash workflow and the acceptance
  tests cross the same seam.
- **Deep**: a lot of behavior behind a small interface. A deep script gives
  its callers one capability and hides how it is done.

### Rules

- **One seam.** State the seam once in the spec and write every acceptance
  criterion as something observable through it. A wish to test past the seam
  means the script has the wrong shape: move that logic behind its own script
  or keep it private.

- **Small interface.** Each argument is something a caller varies. Signs the
  interface has grown too wide:
  - a mode flag whose modes read different inputs or write different outputs.
    Each such mode is its own interface; specify the modes as separate
    scripts that share a supporting module. Keep one script when the modes
    share their inputs, outputs, and most of their behavior.
  - an Interface section that grows with each revision. Ask what capability
    the new argument serves and whether it belongs to this script.

- **Deletion test.** Imagine the script removed. If the Bash caller could run
  an existing tool directly and get the same artifact, the script is a
  pass-through: call the tool. If its logic would reappear in several
  callers, it earns its place.

- **Write down the whole interface.** The spec's Interface section answers
  each of these, with `None` where it does not apply:
  - **Unit of work**: what one invocation covers, such as one target or one
    batch.
  - **Inputs**: required columns or fields, and how records are identified
    and ordered.
  - **Outputs**: exact names and formats, and the one location the script
    writes to.
  - **Missing values**: how a missing value differs from zero or empty, in
    inputs and in outputs.
  - **Determinism**: whether the same inputs give byte-identical outputs, and
    the seed argument when randomness is involved.
  - **Failure**: non-zero exit, a message naming the failing input, and
    existing outputs left as they were.
  - **Rerun**: whether a second run overwrites or resumes, and what marks a
    unit as complete.
  - **Side effects**: network access and anything written outside the output
    location.

- **Internal seams where something varies.** Put a replaceable part behind
  the CLI only for what the tests must substitute: a remote API, the clock,
  randomness. A real client plus a test stand-in makes the seam real; with
  one implementation, call it directly. Internal seams are private to the
  implementation and stay out of the spec's public interface unless a caller
  must choose between implementations.

- **Compare two shapes.** When an interface choice is consequential and two
  shapes are plausible, show a minimal invocation of each in the question and
  recommend one by these rules.

## Coding guidelines

Every coding guideline for local scripts lives in this list, one bullet per
guideline. Apply all of them while implementing and check each one during
review. Add, change, or retire a guideline here.

- **Reusable interface.** Implement reusable computation with explicit paths
  and parameters, keeping run-specific values in the Bash caller, following
  the "Python and Bash responsibilities" section above.
- **Resumable long jobs.** A long iterative job writes its results in small
  batches as it goes, so an interrupted run resumes from the completed batches
  instead of restarting and its progress is visible from the outputs or log
  while it runs. A batch counts as complete only once fully written.
- **Explicit exception handling.** Raise and catch the specific exception type
  for each failure, with a message naming the failing input or step, so every
  error traces to its cause. Do not use `RuntimeError`, a bare `except`, or
  `except Exception` as a catch-all for unrelated failures, and preserve the
  original traceback when re-raising.
