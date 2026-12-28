# SymPy affine-rank exact-coordinate contract R1

Source: [SymPy PR #32015](https://github.com/sympy/sympy/pull/32015), base `0e98924aa6e5aee612cbe94dcce0f2af10583a86`, candidate `531841612a5ec0bec70cb1cefd715a390ae0e61c`. PR subsequently merged at a different head, which has **not** been tested.

The CPU source-derived model compares 3,426 labelled rational and binary64 coordinate cases against an independent exact homogeneous-minor oracle. The candidate has zero mismatches. The old absolute threshold surrogate fails 1,416 cases, and float subtraction before rationalizing fails 60/180 retained binary64 cases. The installed SymPy 1.14.0 predicate diagnostic agrees with the bare-threshold source-derived rank model on this roster, not native API verification.

For independent replay, download [the compact archive](SymPy_Affine_Rank_R1_replay.zip), extract, and run `python replay.py`. Normal and optimized mode verify source Git blobs, generated artifact SHA-256, 23,982 primary fields and 10,286 extra mutant/control comparisons.

ZIP SHA-256: `4fe987e7ab152abadd8704777db69471886ad0bdc2c8d80eef30ff366dde74a2`

BSD-3-Clause source snapshots retain the upstream license. No native Point/Matrix execution, CAD validation, GPU, or merged revision verification. Numerical effective rank and exact rank differ; the cases are labelled permutations, not a measured population error rate.
