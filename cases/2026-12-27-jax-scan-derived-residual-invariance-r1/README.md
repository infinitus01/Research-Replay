# JAX scan R1 — derived residual invariance

🟡✓ **有限 CPU 數值、梯度及效果軌跡驗收 PASS；原生 JAX/XLA、實際記憶體與效能 HOLD。**

- Original project: [jax-ml/jax](https://github.com/jax-ml/jax) (Apache-2.0)
- [Issue #43772](https://github.com/jax-ml/jax/issues/43772) (open at review); [PR #43387](https://github.com/jax-ml/jax/pull/43387)
- Affected change [5c85e7b](https://github.com/jax-ml/jax/commit/5c85e7befed4a670852e72341c261dba1a710923); parent [c33f0f4](https://github.com/jax-ml/jax/commit/c33f0f44948f3bfdf86efe42ea3d61c9d62911e0).
- [Download replay ZIP](JAX_scan_R1_replay.zip) — 88,384 bytes. SHA-256 `f3090a85056d752d88560e01fccc997023d56c2e5782789a3dba0e899675ba01`.

## Results

A source-derived finite scalar affine DAG model tested 4,608 scenarios. Both stacked and conditional-hoist strategies agreed with an independent affine-vector forward-dual oracle for scalar output, derivatives and event traces. Logical *new scalar residual slots* totaled 19,152 → 15,696 (not bytes, allocations, or runtime). Negative-control failures: carry 527, current xs 465, mutable 273, effect 432. All 432 effect mismatches retained numeric equality. Empty scan: zero storage. Direct input aliases are not extra storage. Pure invariant L=16: 1 vs 16 slots.

A separately pre-specified closed-form reference, executed afterwards using exact Python integers, checked 180 cases × 2 strategies for c[t+1] = 2*c[t] + w*w*x[t] and derivatives w.r.t. w, c0, xs. Logical slots 855→135; four negative controls differ, including effect-only. Both normal/-O outputs identical. This is an independent *different finite model*, not a native reproduction.

## Replay

1. Extract this ZIP; verify `sha256sum -c SHA256SUMS`.
2. Run `python root_reference.py > new.json` and `python -O root_reference.py > new-opt.json`; compare with root_normal.json and root_optimized.json byte for byte.
3. Extract original_agent_replay.zip into a new directory; `sha256sum -c manifest.sha256` and `sha256sum -c frozen.sha256`.
4. `python candidate.py > new.jsonl; python review.py new.jsonl; python -O candidate.py > new-opt.jsonl; python -O review.py new-opt.jsonl`. Compare both with raw.jsonl. See CONTRACT.md, REPORT.md, source/PINS.txt and complete Apache license inside.

Original replay SHA-256 `223d219315ecf3d17150d946433eb74a52a878437bc51e21c10fbcc4aba5c1e9` preserved byte-for-byte. Source full original Git blob digests checked 3/3, pinned numbered excerpts are included. No JAX import, actual compiler patch, native memory evidence, GPU run, or universal claim. The upstream report's memory claims are author-reported.
