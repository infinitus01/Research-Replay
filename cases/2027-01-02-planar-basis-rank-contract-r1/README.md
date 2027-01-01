# Planar Basis Rank Contract R1
Own independent finite arithmetic check, inspired by [PyVista](https://github.com/pyvista/pyvista) [PR 9720](https://github.com/pyvista/pyvista/pull/9720), [pinned commit](https://github.com/pyvista/pyvista/commit/f2d9989adfb091fa712953d09b152a6b6b6528f1). Wrapper source has nonzero axis checks and delegates actual texture mapping to VTK. This test does not execute or assert upstream defects or native mapping semantics.

**CPU finite contract PASS:** 15,625 ordered vector pairs; 249 at least one zero axis, 352 nonzero collinear, 2,064 orthogonal rank 2 and 12,960 oblique rank 2. 120,192 point reconstructions (two origins × four exact coordinates per rank-2 basis) agree with independent component determinant (Cramer) verification. Independent single-axis projections disagree in 77,760 cases; orthogonal positive controls all match. For u=(2,0,0), v=(1,1,0), p=u+v, correct coordinates=(1,1), independent dot-normalization=(1.5,2). Equal axis lengths alone do not guarantee equal area or unique inversion. Nonzero collinear u=(1,0,0),v=(2,0,0) admits infinitely many real coordinate pairs. Exact finite arithmetic only, no floating threshold or native performance. PyVista/VTK native, actual UV, CAD, GPU, 244 HOLD.

## Replay
Python 3 standard library only; from extracted directory:
```
python solve.py
python verify.py
python -I -O solve.py
python -I -O verify.py
```
In each mode direct verify output should match audit.json. SHA256SUMS checks generated CSVs, code, contract, summary and audit. Verify output redirect to audit.json if regenerating. Public compact archive contains code and expected checksums; CSVs are generated deterministically, private full ZIP contains raw tables. No upstream code copied.

[Download replay ZIP](archive.zip). SHA-256: `4cf409cd46d90a655aa70d46faef7d824b87c46e6984eb99a2365f5f03904498` (4,899 bytes).
