# CSV Schema Identity R1
Self-authored CPU finite table semantics, 2026-12-31. Not a reproduction of a FreeCAD bug.
- Original project: [FreeCAD](https://github.com/FreeCAD/FreeCAD)
- [Open unconfirmed upstream issue #35393](https://github.com/FreeCAD/FreeCAD/issues/35393).
- [Fixed source revision 26.3](https://github.com/FreeCAD/FreeCAD/commit/bdfd04f951df2520c80ef7229a83e37b1d89d4a2). Upstream license LGPL-2.1; no upstream code or input included.
- In 720 self-generated ordinary 3-column tables, explicit dialect, decimal notation and header mapping recover 720/720 original typed records. Ignoring headers and using positional mapping retains shape in all, yet 120 have valid numeric data with wrong field identity, and 480 have invalid numeric interpretation. 120 match.
- All 384 deliberately ambiguous ordinary two-field text lines have the same field count under two valid separator conventions but different text values. All 36 decimal/grouping pairs have two valid numeric meanings with a factor of 1000. Without provenance these cases are UNKNOWN, not a parser defect.
- `PASS_CPU_FINITE_CONTRACT_ONLY`; native FreeCAD, CAD import, GPU, or hardware not tested.
- Python standard library: extract into a new directory, run `python run.py`, then `python audit.py`. `python -I -O run.py` and `python -I -O audit.py` are also valid. Original outputs included; SHA-256 manifest. Independent analytic reference/audit, not a separate native toolchain or independent model.

[Download archive.zip](archive.zip), 10,828 bytes, SHA-256 `39888c32e3d1f58f8325cfcb9ff55277f2e4d3f5db1af5bd30688539f5238e84`. Extract and verify the included SHA256SUMS.
