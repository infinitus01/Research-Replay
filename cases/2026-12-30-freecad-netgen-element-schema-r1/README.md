# FreeCAD Netgen element schema and row identity R1

**合成 CPU 端點標籤驗收 PASS；原生 FreeCAD/Netgen、實際網格幾何及材料計算 HOLD。** 本輪沒有使用真實 CAD、GPU 或外部套件。

## 原始來源
- Project: [FreeCAD](https://github.com/FreeCAD/FreeCAD)
- [Issue #35037](https://github.com/FreeCAD/FreeCAD/issues/35037), report of missing legacy field; not independently reproduced natively.
- [Old source](https://github.com/FreeCAD/FreeCAD/blob/4fd3bf320d9566a27e60069fc8387448aaa3a094/src/Mod/Fem/femmesh/netgentools.py) and [fixed snapshot](https://github.com/FreeCAD/FreeCAD/blob/1c4253c748c9dcd42f5d084de753c1bdfdf3dd59/src/Mod/Fem/femmesh/netgentools.py). Source blobs checked 25a08b78b2f463470e9b2f2b5de8f753ea8fb5b1 / d633ef7e81ef4c009cb7fc76148bae5e5199a8de.
- [Upstream LGPL-2.1-or-later license](https://github.com/FreeCAD/FreeCAD/blob/1c4253c748c9dcd42f5d084de753c1bdfdf3dd59/LICENSE). No upstream source copied or executed. Self-authored finite label model with factual node-position correspondence. Actual enum numbers not used.

The two source snapshots differ in node-count metadata and assignment width. The current code uses legacy np when present, otherwise ElementNP[type], and reorders only the first n nodes. These are source observations, not claims of a reproduced native bug.

## Frozen finite model
Face counts 3/4/6/8 and volume counts 4/5/6/8/10/13/15/20; ordered sequences up to three rows including empty. Two positive distinct ID assignments, fixed versus maximum-row padding width, legacy versus type-label versus both metadata. The pre-frozen reference uses explicit semantic input-label positions; the candidate uses movement cycles. Compare row-boundary and exact ordered ID, not just counts. Validation of malformed generic rows intentionally extends beyond the upstream code and is not evidence that such rows arise in Netgen or that the upstream fix rejects them.

8,040 labels, 22,800 rows, 217,512 active ID observations; candidate 8,040/8,040 exact. Synthetic legacy/fixed-width model 3,616 compatible, 4,424 rejected (2,672 missing field; 2,628 width mismatch; overlap 876). Counts and node multisets can pass with 1,104 row-swapped cases or 22,800 cyclic node rotations; exact order differentiates each. 192 intentionally invalid rows rejected by independent schema gate; 120 nevertheless have expected nonzero count. Empty-row controls included, no assertion about native empty dtype.

## Replay
Python 3.10+ standard library, Linux or Windows. In unpacked folder:
```
python oracle.py
python replay.py
python -O oracle.py
python -O replay.py
```
The same generated expected.json, actual.json, summary.json must match the SHA-256 in generated_hashes.txt for both normal and optimized execution. Check compact manifest before running. Public compact archive contains no large generated files; replay creates them. Full private evidence contains all generated files. No native benchmark, physical test, actual mesh generation or compatibility claim.

[Download verified ZIP](archive.zip) (6,239 bytes, SHA-256 `abb8ddd8e272ebf873fca055e2f226bcb0aed9cf1e93ed597504d7dda4a8c19b`).
