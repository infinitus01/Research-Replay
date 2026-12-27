# HorizonKV R1 — sound upper bound vs fixed-budget recall

原始專案 / Original: [ashhart/HKV](https://github.com/ashhart/HKV) · [v0.4.0](https://github.com/ashhart/HKV/releases/tag/v0.4.0) · [固定版本 e2170881](https://github.com/ashhart/HKV/commit/e2170881c5fa96801ab6d267d9f1d313c574c6c3). MIT license preserved.

🟢 **PASS (limited CPU contract):** 1,296 adversarial three-box cases had zero upper-bound violations, yet fixed-budget selection missed the true best box in 936 cases and underfilled in 288. Exact tie-independent oracle identifies 864 guaranteed misses, 288 guaranteed keeps, and 144 tie-dependent cases (72 actual misses). Source branch-and-bound agreed with brute-force on all 1,296 primary top-1 cases and 1,728 extra controls. The upstream fixed-budget method is intentionally approximate; this does **not** allege a bug or estimate natural-workload recall.

🟡 Native inference, actual GPU/NVMe throughput, 1M-token model quality and general IEEE754 correctness: HOLD.

- [完整驗算 ZIP / audited replay](HKV_Sound_Bound_Fixed_Budget_R1.zip)
- SHA-256: `a473c51198ead3e4015ad8a8943db3c4a1bf3f082592448a4c56ba0620a05ef8` (54,871 bytes)
- Primary source MIT license and verified Git blob/SHA-256 included.
- Replay: verify outer SHA256SUMS, extract the nested primary ZIP into a fresh folder, run `python verify.py .` and `python run.py fresh.jsonl`; compare output and summary. Root independently enumerated all exact corner scores and quota tie possibilities, and compared all control rows; see `hkv_qbox_root_r1/RECEIPT.txt`. Root compare accepts the primary folder as its argument, with `hkv_qbox_root_r1/raw/` retained.

No native model or accelerator execution, no performance claim, no upstream modification.
