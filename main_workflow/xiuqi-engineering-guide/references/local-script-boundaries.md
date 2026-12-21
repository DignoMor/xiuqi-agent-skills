# Local program boundary

The PLAN names the required local capability. Its local script API contract defines the interface that callers rely on and acceptance tests verify.

**Deletion test.** Imagine the script removed. If the Bash caller could run
  an existing tool directly and get the same artifact, the script is a
  pass-through: call the tool. If its logic would reappear in several
  callers, it earns its place.

Plan reusable scope-owned Python logic, logic executed by pipeline jobs, and
logic producing required deliverables as a CLI under the leaf's `script/`
directory, with its observable behavior tested under `test/`. This includes
probes, smoke checks, validation, checksums, provenance, transformations, staging,
and publication when they serve those roles. Shell workflows invoke documented
file entrypoints; inline forms such as `python -c`, Python heredocs, and Python
piped through stdin are not valid implementations of those pipeline programs.

Temporary read-only inspection used only to understand existing inputs or
diagnose a question, such as a one-time schema inspection, may run directly
without a Local Scripts entry, specification, or acceptance tests. The exemption
applies only while the command changes no pipeline artifacts or data, is not
part of job execution or reusable workflow logic, and produces no required
deliverable. If its role changes, apply the script-and-spec workflow before
integrating it into the pipeline.

Keep each local program's public interface focused. Allow small supporting
modules when they separate computation from the command-line interface or share
logic across identified callers. Specify and test observable behavior through
the public interface. Shared code has one explicit owning leaf; record its
callers and any cross-scope dependency in the relevant plans. Choose an external
tool when the capability warrants an independently maintained package; file
count or session length alone does not determine that boundary. Introduce
abstractions for actual reuse, following the minimal-design rule above.

For every local program, record its `script/<script_name>.py` path, required
capability, PLAN artifact contracts, runtime constraints, and intended
`spec/<script_name>.md`. Write `None` only when the workflow needs no
scope-owned local program logic. The PLAN establishes why the script is needed;
the later local-script grill and spec own its interface. If the required
capability or artifact contract is unknown, record that PLAN gap as a blocking
`OPEN:` item.

## Reuse across analyses

Keep the PLAN link for traceability. For each proposed script requirement,
try another valid dataset or selection for the same operation. The contract
should still hold unchanged.

- The leaf PLAN owns the chosen inputs, settings and checks on this run.
  Distinguish observed counts from approved requirements. An observation
  alone creates no validation rule.
- The script contract owns the operation, accepted formats and relationships
  that hold across runs. Keep fixed sizes required by a format or algorithm.
  Expose a parameter only when the operation needs a caller choice.
- For example, if the PLAN requires 37 selected elements, the workflow checks
  the selection against 37. A script summarizing the selection promises one
  row per supplied element. Test that relationship with small synthetic
  selections of different sizes. Adding an `--expected-count` argument just
  to repeat the workflow check would couple the script to the analysis.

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
