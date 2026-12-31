# Shifted Quantized Moment Identity R1

- Original project: [SciPy](https://github.com/scipy/scipy).
- Source lead: [PR #27523](https://github.com/scipy/scipy/pull/27523), author proposal, not reproduced.
- Fixed read-only reference: [base c713dce](https://github.com/scipy/scipy/commit/c713dce0b56e93608d546f1d1ea6124ac99d37de), proposed [1c825f4](https://github.com/scipy/scipy/commit/1c825f441dc0ca5e690df0102cac95b8f5457beb). Prior verified BSD source/license. All tests below are self-authored; no upstream source is copied or executed.

## Result

Same physical spacing can disappear if absolute integer coordinates are rounded before removing a known origin. Exact central moments are translation-invariant; finite representation is not.

Frozen grid: p=4/8/24/53 significant binary bits, 8 offset bands per p, residuals {-3,-1,0,1,3}, ordered sample lengths 2–4. 24,800 rows total; all rows are synthetic. The p=24 and p=53 rounded scalar representations were independently checked with native Python binary32 struct and binary64 conversion. All moment arithmetic thereafter is exact rational, so this is **not** a floating-point accumulator, SciPy or sensor benchmark.

| Metric | Per precision | All four |
|---|---:|---:|
| Rows | 6,200 | 24,800 |
| Absolute rounding mean mismatch | 3,812 | 15,248 |
| Absolute rounding M2 mismatch | 4,332 | 17,328 |
| Absolute rounding M3 mismatch | 3,852 | 15,408 |
| False zero variance | 848 | 3,392 |
| M3 sign mismatch incl. zero | 1,672 | 6,688 |
| M3 strict reversal | 252 | 1,008 |
| Known exact origin subtraction first: each moment mismatch | 0 | 0 |
| Lost-source M2 ambiguous rows | 3,407 | 13,628 |
| Lost-source M3 ambiguous rows | 3,318 | 13,272 |

The offsets scale with precision by construction, so equal per-p counts are not independent empirical evidence, nor a claim of equal practical failure rates. Lost-source UNKNOWN is evaluated only relative to the explicit finite roster, not all possible original physical inputs.

Witness (binary64): [2^53, 2^53+1] and [2^53, 2^53] both round to the same ordered values; population variance is 1/4 vs 0 before rounding. At offset 2^53, residuals [-3,1,3] have exact M3 -160/27; absolute rounding gives +110/27, a strict sign reversal. Integer origin subtraction before conversion preserves -160/27 in this grid. If the original samples are already rounded, subtracting an origin later cannot restore missing information by itself.

Independent audit: alternative rounding via nearest representable enumeration or native scalar conversions, M2 pairwise differences, M3 expanded raw moments, independent equivalence groups: 24,800 rows; 595,268 field checks, 93,600 native scalar conversions, 14,688 groups; PASS within scope. Native SciPy, actual hardware, GPU and physical validation HOLD.

## Reproduce (Python standard library)
Extract archive in a clean directory. On Windows or Linux:
  python -I replay.py
  python -I -O replay.py
The compact archive regenerates moments.csv; the full private archive also includes it. SHA-256 compares exact regenerated CSVs and audit. No dependency install, no external network, no GPU.

Contract SHA256: 3f1b7b4a343ffa6fc9997593853f7c108b67d3d9435606bfd971f9de77ac30a5.

Public replay: [archive.zip](archive.zip). SHA-256: 7787a6b5e65dcbb68287b06fe131ac05f89eb9054714e56eda4fa2b2547f5c6b
