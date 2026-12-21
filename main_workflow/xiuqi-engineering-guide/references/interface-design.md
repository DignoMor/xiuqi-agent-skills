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

- **Open with the caller’s decisions.** Say what one invocation covers, which
  inputs belong together and why, and which outputs it publishes. Explain
  whether a rerun overwrites or resumes, what signals completion, and what a
  caller can read after failure. Use short prose for a single outcome rule or
  a compact table when modes or outcomes change what is safe to consume.
  Follow immediately with an invocation showing the input grouping. When
  revising a spec, move existing guarantees here and remove their old wording.

- **Define the details once.** After the command, document arguments and cover
  the remaining interface details, with `None` where inapplicable:
  - **Inputs**: link to each artifact’s authoritative definition, using upstream
    documentation for externally defined formats. Identify the fields, keys,
    ordering, or other guarantees this consumer needs. Put its decisions about
    how to use those inputs under Required behavior.
  - **Outputs**: define how arguments determine output paths and which filenames
    the script fixes within a requested directory. Give each artifact
    this script owns a heading consumers can link to directly and define its
    format and meaning there.
  - **Missing values**: how a missing value differs from zero or empty, in
    inputs and in outputs.
  - **Determinism**: whether the same inputs give byte-identical outputs, and
    the seed argument when randomness is involved.
  - **Errors**: give the nonzero exit status and diagnostic identifying what failed.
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

## Example Interface openings

### Batch counter

Pass all labeled populations for one report in a single invocation because the
report includes their combined count. A successful run replaces the report at
the requested path. Invalid input leaves the previous report safe to read.

```bash
python count.py --population north=north.tsv --population south=south.tsv --report counts.tsv
```

### Multi-mode query

Run once per query and checkpoint, using a dedicated output directory for that
pair. Every successful run replaces the metadata. Score mode also replaces the
score table, including when a rerun finds zero matches.

| Outcome | What the workflow can consume |
| --- | --- |
| Score mode, zero matches | Current metadata and a current, header-only score table |
| Score mode, matches | Current metadata and a current score table with one row per match |
| Metadata-only mode | Current metadata only. Any score table on disk belongs to an earlier run. |
| Nonzero exit | Skip the directory until a successful rerun, then use the row for that outcome. |

```bash
python query.py --query query.tsv --checkpoint model.ckpt --mode score --out-dir results/q1
```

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
