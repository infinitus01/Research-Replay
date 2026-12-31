# NumPy Meshgrid Axis Identity R1

**PASS_CPU_SYNTHETIC_ONLY / NATIVE_HOLD.**

- Original project: [NumPy](https://github.com/numpy/numpy)
- Source documentation clarification: [PR #33838](https://github.com/numpy/numpy/pull/33838), [fixed commit 099e070](https://github.com/numpy/numpy/commit/099e070234afc2d70d46e489a9067753dd7f465d). This is documentation, not a numerical bug fix. No upstream code was copied or executed.
- [Download replay ZIP](archive.zip) (21,635 bytes), SHA-256 `2119ff15044cbb9e5099cf15c07ebfc786365d9d7e315e09e408244cbe500fb0`.

336 frozen finite integer grids, 22,200 candidate/oracle cells and inverse checks. Among 63 nontrivial equal-length cases, shapes and symmetric field arrays are exactly equal even though 2,220 cell identities differ within the equal-shape subset. All 336 aggregate sums/multisets match. Valid axis-aware inverse mapping recovers exact identities. Independent root review recomputed 11,100 raw rows, and both compact and full archives passed CRC, manifest, ordinary and `-I -O` clean replay. No native NumPy, CFD, GPU or 244 test. The finite model is not evidence of an upstream defect.

Unzip and run `python replay.py` then `python -I -O replay.py` on Windows, or `python3` on Linux. The public package reconstructs the raw CSV hash and exact summary from the frozen contract. All fixtures and code are original synthetic research material. Upstream attribution is provided above; no upstream code is redistributed.
