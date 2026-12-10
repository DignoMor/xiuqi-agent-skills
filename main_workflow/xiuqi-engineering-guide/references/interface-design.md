# Interface design

## Vocabulary

- **Interface**: everything a caller must know to use the script correctly.
  The arguments are part of it; so are the files it reads and writes, their
  ordering and identity rules, the exit status, and what a failed or repeated
  run leaves behind.
- **Seam**: the place where the interface is crossed. For a local script the
  seam is its CLI run as a subprocess. The Bash workflow and the acceptance
  tests cross the same seam.
- **Deep**: a lot of behavior behind a small interface. A deep script gives
  its callers one capability and hides how it is done.

## Rules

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

- **Write down the whole interface.** The spec's Interface section answers
  each of these, with `None` where it does not apply:
  - **Unit of work**: what one invocation covers, such as one target or one
    batch.
  - **Inputs**: link to each artifact’s authoritative definition, using upstream
    documentation for externally defined formats. Identify the fields, keys,
    ordering, or other guarantees this consumer needs. Put its decisions about
    how to use those inputs under Required behavior.
  - **Outputs**: state the output location and exact names. Give each artifact
    this script owns a heading consumers can link to directly and define its
    format and meaning there.
  - **Missing values**: how a missing value differs from zero or empty, in
    inputs and in outputs.
  - **Determinism**: whether the same inputs give byte-identical outputs, and
    the seed argument when randomness is involved.
  - **Failure**: non-zero exit, a diagnostic identifying what failed, and which
    outputs a caller can safely consume after failure.
  - **Rerun**: whether a second run overwrites or resumes, and what marks a
    unit as complete and safe to consume.
  - **Side effects**: network access and anything written outside the output
    location.

- **Match recovery to the caller.** A single-file writer can state its guarantee
  in one sentence, such as “After a failed rerun, the previous file is safe to read.”
  For a training-label writer, downstream training reads several arrays and a
  manifest together. Replacing each file atomically can still leave arrays from
  different runs under one manifest. If training must continue immediately, promise
  preservation of the entire previous set. If training can wait, the contract
  can require a successful rerun before it reads any of the set.

  For the preservation contract, start the acceptance check with a valid set.
  Rerun the CLI with distinguishable data and trigger an ordinary publication
  failure after the first array has been replaced. Verify a nonzero exit and
  compare every array and the manifest with their original contents. Malformed
  input exercises validation before publication begins.

- **Internal seams where something varies.** Put a replaceable part behind
  the CLI only for what the tests must substitute: a remote API, the clock,
  randomness. A real client plus a test stand-in makes the seam real; with
  one implementation, call it directly. Internal seams are private to the
  implementation and stay out of the spec's public interface unless a caller
  must choose between implementations.

- **Compare two shapes.** When an interface choice is consequential and two
  shapes are plausible, show a minimal invocation of each in the question and
  recommend one by these rules.

## Worked example

The following excerpts show the producer and consumer specifications for an
overlap report.

### Producer specification — Interface

#### Overlap report

Write a tab-separated table with a header and one row per population.
`population` is the unique population label. `percentage` is the percentage
of population members with an overlap. A blank field means the denominator
is zero. A numeric zero means the population has members and none overlap.

### Ranking consumer specification — Interface

**Inputs.** Read the [overlap report](#overlap-report). Use `population` to
identify each row and `percentage` as the ranking value, preserving the
report’s distinction between undefined and measured percentages.

### Ranking consumer specification — Required behavior

Exclude populations with undefined percentages from the ranking. Retain
measured zeroes and rank all retained populations by descending percentage.

Revise the producer’s output definition when the missing-value encoding
changes. Revise the consumer’s Required behavior when ranking policy changes.
