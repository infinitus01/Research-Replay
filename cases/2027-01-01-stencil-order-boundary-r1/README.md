# Stencil Order and Boundary Contract R1

Source inspiration: [SciPy](https://github.com/scipy/scipy), [public performance proposal #27528](https://github.com/scipy/scipy/issues/27528), [fixed source revision](https://github.com/scipy/scipy/commit/c713dce0b56e93608d546f1d1ea6124ac99d37de). Original upstream BSD license; no upstream code is included or executed. This is our independent finite integer mathematical test, not a reproduction of the issue or performance benchmark.

## Finite results

All length 3–5 sequences over {-1,0,1}, all 27 three-term integer weight sequences, and three explicit boundaries (zero, cyclic, endpoint replication) yield 28,431 cases.

- Immutable source snapshot: 511,758 traversal/term-order checks, zero changed output.
- Immediate update recurrence: 24,618 cases have at least one result different from immutable snapshot; the same number have disagreement across three update orders. 62,616 of 85,293 recurrence order results differ from snapshot.
- Changing boundary: 7,488 of 9,477 input/weight pairs change at least one output across boundaries.
- All six summation orders for each fixed traversal are tested on exact integers. Recurrence is an explicitly different mathematical model, not an invalidity if intentionally chosen. The input is reused only in the stated abstract recurrence, never a real program's memory.
- The separate binary64 arithmetic example 1e16 + 1 - 1e16 can give 0 under left-to-right evaluation, versus 1 if the opposing large terms are combined first. This is illustrative, not a library accuracy measurement.

Independent matrix construction and row dot products verify all 28,431 baseline and three recurrence order results, flags and aggregates. Traversal checks come from the generator; audit establishes the separate expected mathematical output via matrix calculations. The finite roster is deliberately constructed, not real failure frequency.

## Replay
Python 3 standard library. Run python generate.py, python audit.py, python -I -O audit.py and sha256sum -c SHA256SUMS. Frozen contract checked before computation. Compact ZIP regenerates CSV, full archive includes CSV. Native SciPy, GPU/244, physical performance HOLD.
