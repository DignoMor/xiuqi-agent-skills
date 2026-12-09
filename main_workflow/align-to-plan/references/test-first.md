# Test-first implementation

Reference for building a local script in the red → green loop. Every section
applies on every cycle.

## The seam

`/xiuqi-engineering-guide` defines the **seam**. The spec's
`## Acceptance criteria` name it for this script and it is already agreed, so
write every test there and proceed without asking the user to confirm it.
Supporting modules are exercised through the same seam. If the criteria leave
the seam unclear, return the gap as the implementation procedure describes.

## What a good test is

A good test reads like a line of the spec: it names one behavior a caller
depends on, drives the script through the seam, and checks the outcome the
caller would see, such as an exit status, a message, or the contents of an
output file. It keeps passing when the internals are rewritten.

Take every expected value from a source independent of the code: a literal
worked out by hand, an example in the spec, or a small fixture whose answer is
known.

## The loop

- **Red before green.** Write one failing test, watch it fail for the expected
  reason, then write only enough code to pass it.
- **Vertical slices.** One behavior, one test, one minimal implementation per
  cycle. Each test responds to what the previous cycle taught; work through
  the acceptance criteria this way until each one has a passing test.
- **Refactor at review.** Restructuring belongs to the
  [review](review.md) stage, with the tests green.

## Failure modes

- **Implementation-coupled**: the test patches an internal helper, calls a
  private function, or asserts on call counts or order. The tell: it breaks on
  a refactor that left behavior unchanged.
- **Tautological**: the expected value is recomputed the way the code computes
  it, so the test passes by construction.
- **Horizontal slicing**: all tests are written first, then all the code. Bulk
  tests check the imagined shape of the output and go insensitive to real
  changes.

## Test doubles

Substitute only at the internal seams that `/xiuqi-engineering-guide`
allows, such as a client object for a remote API or a seed argument. Use real
files in a temporary directory for inputs and outputs, and the script's own
modules as they are.
