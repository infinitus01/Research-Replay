# SGLang lazy-count GPU R2 | RTX 3090
Source: [SGLang](https://github.com/sgl-project/sglang), [open PR #62137](https://github.com/sgl-project/sglang/pull/62137), [pinned proposed head](https://github.com/FrogEye22/sglang/commit/69baf6f16844db971ea1d056c5f04947d8e11880). [R1 CPU evidence](../2026-12-28-sglang-min-new-tokens-lazy-count-promotion-r1/README.md).

**Scope:** Actual RTX 3090/PyTorch CUDA tensor measurements, not native SGLang/Triton, model inference, speed or quality. No model download/load. Windows machine did not have SGLang installed.

| 512 × 151,936 int32 counter table | Active allocated bytes | Reserved bytes |
|---|---:|---:|
| Eager |311,183,360|314,572,800|
| Lazy min-only |18,432|2,097,152|
| After promotion, both |311,183,360|allocator-dependent|
| Eager minus lazy active |311,164,928 (296.75 MiB)| |

24 allocation trials plus 8,192 token/mask/order comparisons against an independent CPU Counter per replay, zero semantic differences. Two actual GPU replays agree exactly except acquisition timestamp. At small capacity allocator rounding differs from logical tensor size; both measurements preserved. Native upstream kernel, workload peak memory, throughput, and model quality **HOLD**.

[Download lossless replay ZIP](archive.zip), 10,970 bytes. SHA-256: `c7abec44029335cdc806b2781c87787d63be7dd3153f97ffa3239352e729fa70`. Contains tested source, raw allocation receipts, two failed intermediate harness scripts for transparency, clean replay evidence, report, and SHA-256 per file. Run `gpu_test_v3.py` with a CUDA PyTorch RTX 3090 environment in a fresh directory. No other software installation implied.
