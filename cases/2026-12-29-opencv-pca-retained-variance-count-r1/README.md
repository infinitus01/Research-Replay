# OpenCV PCA retained-variance count contract R1
## Source and scope
- Original project: https://github.com/opencv/opencv (OpenCV, Apache-2.0).
- Original proposal by pbkx: https://github.com/opencv/opencv/pull/32061 (open, not merged when checked).
- Baseline: https://github.com/opencv/opencv/blob/16f4c7aef1524cb38dd9cfea8b82167116d648d0/modules/core/src/pca.cpp
- Candidate: https://github.com/pbkx/opencv/blob/be0f30c5c823f8e86cdd579fedca22844df73d82/modules/core/src/pca.cpp
- Source blobs old e36afe4ff3d1be1a171a42c00eb7edc7b5ceb2ec, new f90ed980e7a734b080734295b16afbd3912fa46e; test blob 74bb180a68850bf3ff85e76dcdc0a38d87e506fb; upstream license blob d645695673349e3947e8e5ae42332d0ac3164cd7. Only original self-authored synthetic Python and synthetic data included; no upstream source copied.
## Frozen test
451 nonzero, nonincreasing integer eigenvalue spectra length 2–6, values 0–4; power-of-two scaling -20/0/+20, binary32 and binary64, 8 thresholds 1/8..8/8. 21,648 labelled cases. Independent integer cross-multiplication finds smallest admissible count k in [2,n] satisfying requested variance. Floating implementation rounds cumulative sums and ratios to the declared type before comparison. Shape-only, strict-only, greater-or-equal-only, omit-minimum-two and coarsened-threshold controls. No native OpenCV binary, PCA covariance/eigensolver, matrix orientation, nonfinite or negative eigenvalues, platform or performance test; those remain HOLD.
## Results
Old model: 7,128 wrong counts, including 5,676 retained-variance shortfalls and 1,452 excess counts; all 7,128 pass a shape-only valid-count test. Candidate model: 0 of 21,648 wrong counts; index-only 2,364 excess counts; inequality-only 8,412 shortfalls; omit-minimum 7,398 failures, coarse threshold 2,910. Four equal components, 90% target: old three (75%), candidate four (100%). This is source-derived model verification, not native OpenCV verification. Precision counterexample outside grid: binary32 spectrum [2^24,1,1], threshold 1, candidate returns two; exact required three. binary64 analogue [2^53,1,1]. Author explicitly notes tiny positive components can be rounded out. All-zero ratio undefined; length-one helper returns two under both old and new; outside main test. Original proposal not claimed fixed upstream.
## Replay
Python 3 standard library only. Run in extracted directory:
    python oracle.py
    python run.py
    python -O oracle.py
    python -O run.py
Compare SHA-256 of expected.jsonl, raw.jsonl and report.json with replay.sha256 and oracle.sha256. Linux sha256sum -c; Windows Get-FileHash -Algorithm SHA256. Independent reference implementation is oracle.py. Both modes checked same raw/report byte hashes. report.json includes controls; replay regenerates raw rows.

[Download verified replay ZIP](archive.zip) — SHA-256 `b26e79fa12de2cfd2c77403c6ae3e424c588bc17d6ad93defebe09e28ead4655`.
