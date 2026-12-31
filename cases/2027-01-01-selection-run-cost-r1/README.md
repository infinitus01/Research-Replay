# Selection Run Cost R1

Source inspiration only: [NumPy](https://github.com/numpy/numpy), [public performance discussion #33912](https://github.com/numpy/numpy/issues/33912), [unmerged proposal #33909](https://github.com/numpy/numpy/pull/33909), [fixed base](https://github.com/numpy/numpy/commit/df41858254b31d5a1db846067b93069c34fc5b10), source `numpy/_core/src/multiarray/mapping.c` blob 57714e66b86f1192d7b05f789e5dbac23c031461 L900–1150. BSD upstream; no upstream code included, executed or reproduced. Reported speedup is author-only and not tested here.

Self-owned finite abstract selection model: all Boolean strings of length 1–12 (8,190 masks) over distinct synthetic ordered integer labels. A maximal selected run is a consecutive sequence of ones. Compare a list of selected positions and contiguous runs with hypothetical cost models:
- Model 0: L=3k, R=4r+k.
- Model 1: L=5k, R=6r+k.
- Model 2: L=2k, R=3r+k.

k is selected count; r is maximal run count. Costs are dimensionless, not measured time, memory bytes, energy or actual NumPy performance, and exclude cost of acquiring the mask/run count. Ties select L without penalty. The density-only policy sees n,k (not actual r) and uses the uniform conditional prior; the full-mask oracle sees r. No claim of deployment performance.

All 8,190 run reconstructions preserve ordered labels. Reversing preserves the multiset but changes order in 8,100 cases. In models 0/1/2, strict preference varies across same-density masks in 30/35/28 (n,k) groups. The density-only policy is costlier than the full-mask oracle in 1,276/1,463/520 masks respectively, with cumulative regrets 3,882/6,118/923 and maximum regrets 10/14/6 cost units. Across models, 3,779 masks have both strict preferences depending on the cost parameters. For mask 111000 vs 101010, both k=3, but r=1 vs3: model 0 L=9, R=7 vs15. Neither density nor cost-free knowledge should be treated as a sufficient practical selector.

Independent standard-library oracle uses selected-index gaps, independent set-boundary count and exact enumeration of conditional group costs; verifies 24,570 rows, 319,410 fields, 270 groups. CPU finite math PASS, native NumPy/GPU/244 HOLD. Nothing here measures observed hardware latency or reproduces a vendor issue.

Replay Python 3.12.16 standard library: `python run.py replay` then `python audit.py replay`. For optimized replay use `python -I -O run.py replay_opt` and `python -I -O audit.py replay_opt`. Destinations must not exist. Compare resulting files to EXPECTED.sha256 by basename; verify FROZEN.sha256 and SHA256SUMS. Compact regenerates the complete CSV; private full package preserves it.
