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
