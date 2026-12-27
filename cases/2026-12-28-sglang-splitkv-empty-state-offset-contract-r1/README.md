# SGLang Split-KV R1｜空分支與整數位寬

Source-derived CPU arithmetic and independent reference verification of a proposed change; **not native CUDA/Triton validation**.

- Original project: [sgl-project/sglang](https://github.com/sgl-project/sglang)
- Original [open PR #62174](https://github.com/sgl-project/sglang/pull/62174)
- [Baseline commit](https://github.com/sgl-project/sglang/commit/72f7dd19de9962ffbfeea8e6f27b1d063d9df26c) · [candidate commit](https://github.com/AshunFeiyu/sglang/commit/43dd6d5fa2d3b379931fd11707001ab1b857b84d)

| Check | Result |
|---|---|
| 1,225 Float32 source-derived CPU cases | old 212 mismatch, proposed 0 |
| Disjoint failures | 100 dual-empty, 112 finite-single with inactive NaN |
| 98 extreme finite cases | old/head both pass |
| 441 symbolic shapes | 105 candidate guard rejects; old grid mismatch 201 |
| 11,922 sampled symbolic offsets | old combined signed wrap 7,944, scalar-product/pointer model 7,762; differ 182 |
| Independent root replay | 13,686 primary + 11,922 pointer rows; clean normal/-O PASS |

Both inf signs are empty only under the upstream convention. Genuine active NaNs are retained. Offset models are arithmetic probes, not native compiler lowering or observed device addresses. No giant tensors, GPU, or upstream code execution. Author-reported B200 results not independently measured. Native execution, actual model quality, FP16/BF16, memory and throughput HOLD.

## Replay
[Download archive.zip](archive.zip) (492,125 bytes, SHA-256 `4434114cb7ed435f50fd137806c7d393f0c5d20e6c39fecc1304e61d98095e1f`).
Python 3.12.16 + NumPy 2.3.5 used on Linux x86_64. In Windows or Linux, unpack ZIP to an empty directory and run `python replay.py`, then `python -O replay.py` with compatible existing NumPy. Replay validates manifests and original source receipts, independently regenerates fixtures and reproduces the raw results; no downloads. The sealed primary and its unchanged Apache-2.0 source/license are retained.
