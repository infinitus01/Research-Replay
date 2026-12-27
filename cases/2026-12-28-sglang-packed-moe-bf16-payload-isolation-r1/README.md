# SGLang R1 — Packed MoE BF16 payload isolation

原始專案：[SGLang](https://github.com/sgl-project/sglang)；原始候選：[PR #62219](https://github.com/sgl-project/sglang/pull/62219)（本次觀測時尚開放）。
版本：[base bc47ea1](https://github.com/sgl-project/sglang/commit/bc47ea1aa125e400342095b3cf0e6f550b9614f2)；[head b99aee3](https://github.com/bupt-lxc/sglang/commit/b99aee3defe2b80a1ca91544b45972dc0cd54599)。

## CPU limited PASS / native GPU HOLD
Independent source-derived semantics over all 65,536 raw BF16 bit patterns × eight selected expert IDs = 524,288 cases. Source signed16 widening followed by OR corrupted upper expert ID in 262,144 cases; masking with 0xffff reduced both upper/lower discrepancy to 0. Upper and lower fields verified independently, including ±zero, subnormal, normal, infinity and raw NaN payload. Four negative controls detected; 44 high-ID controls distinguish unsigned vs signed decode (33 signed mismatches). The raw-bit sweep does not estimate real failure prevalence, actual float→BF16 conversion or NaN reachability, model quality, native Triton/CUDA/ROCm correctness or throughput. Native HOLD.

## Reproduce
[Download compact replay ZIP](archive.zip) — 36,806 bytes, SHA-256 `092ee71a28a259b911d6d5e2767a71d82341947772c968d26debd2bc5320323a`.
Extract and run `python replay.py` and `python -O replay.py` (stdlib, Windows/Linux). Primary and independently frozen root oracle regenerate and compare all 4,194,304 raw bytes (SHA-256 `b9ebd904aebccbf0a0d236bca209896f24f0f16233bef782c8e02e3f0dd5023b`), original 26-file manifest, summaries and negative controls. The compact ZIP omits the raw binary only, which is reproduced exactly. Full privately retained original ZIP SHA-256 `e096d23e76f03d6397e608b22707013b1784b35e0afd52a7be9e1ea5e88e5104`. Apache-2.0 original source and license included plus pinned provenance. No upstream modifications.
