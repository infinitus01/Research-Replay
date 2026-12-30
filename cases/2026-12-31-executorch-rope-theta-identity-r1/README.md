# ExecuTorch configured RoPE theta identity — R1
Synthetic CPU only · Native ExecuTorch / MediaTek / GPU HOLD

Upstream: [open PR #27364](https://github.com/pytorch/executorch/pull/27364), base 60b45b0fc701920189ec96a37cd59f5c04b7be63, proposed head e3d08d867863cbc5c75131607436f3c9a7c6ff14. Upstream source is BSD-style licensed (base LICENSE blob c16e59652bbf3e8b83d6750fa0294657902b7eaf). Only our own independently authored standard-library mathematical test is included; no upstream code, weights or test script is redistributed. Upstream PR author reports 26 CPU tests pass; isolated old code 10 fail / 16 pass. Not our native result.

Read-only source: examples/mediatek/aot_utils/llm_utils/utils.py [old file](https://github.com/pytorch/executorch/blob/60b45b0fc701920189ec96a37cd59f5c04b7be63/examples/mediatek/aot_utils/llm_utils/utils.py) L497–512 fixes the frequency base to 10000. [Proposed head file](https://github.com/amitkale/executorch/blob/e3d08d867863cbc5c75131607436f3c9a7c6ff14/examples/mediatek/aot_utils/llm_utils/utils.py) L497–514 selects configured theta, including existing NTK branch, and L718–745 applies linear or unscaled frequency table. [Configuration](https://github.com/amitkale/executorch/blob/e3d08d867863cbc5c75131607436f3c9a7c6ff14/examples/mediatek/models/llm_models/configuration_llama.py) L80–81 stores the configured theta. See contract.json for verified blob hashes. No inference, export, runtime cache, tensor layout, FP32 table accuracy, or model quality is evaluated here.

## 結果（繁中）
一般配對旋轉可以保留向量長度，但使用不同頻率仍改變 query/key 相對分數。104 組合法配置、8 組 d=2 非單位 NTK 因數學式分母為零而不納入，保留 HOLD；這不等於聲稱原生配置可達。

| 有限合成驗收 | 結果 |
|---|---:|
| 頻率表比較 | 16,192 列 |
| 固定 10000 與配置 base 不同 | 6,720 列 |
| 兩向量點積比較 | 72,864 列 |
| 兩側都使用舊 base 與正確組不同 | 26,780 |
| query 正確、key 使用舊 base 與正確組不同 | 26,830 |
| 同位置、兩側同舊 base 差異 | 0/16,192 |
| 同位置、兩側混 base 差異 | 3,840/16,192 |
| 混 base 共同移動 128 位置後相對分數改變 | 34,560 |
| 舊/混 base 向量模長錯誤（分開計） | 各 0 |
| 獨立複數及直接相位 oracle | 89,056 不重複列，零不符，最大誤差 4.35e-12 |

位置0或頻率索引0不會暴露 base 差異。兩側都使用相同但不合配置的 base，同位置點積仍相同；相對位移下才可能分辨。D4、i1、p128 的 theta=500000 vs 10000 點積由 1 變成 0.454504（同位置，單位向量，key 用另一 base），而兩候選的正確排列 0.999820 > 0.825336 變成 0.471328 < 0.825336。有效 base 一樣也不能保證整體配置語義一致：D4，theta=10000/NTK2 vs theta=400000000/NTK1，有效 B 都是 400000000，頻率相同，配置中的表長卻是 131072 vs 65536（基準長 65536）。

上述差異只針對凍結樣本及 binary64 理想雙元旋轉，不是模型故障率。實際底層採用不同 dtype、排列、頻率模態等；本研究未測原生 cache，也沒有主張已驗證混 base 在實際執行中發生。NTK 公式按固定 source 的現有分支，不代表一般 NTK 定義。不同模型的未來可用行為決定需保留哪些配置欄位，不能只看模長、當前內容、首格或位置。

## Replay
Python 3.12.16 was used. Standard library only. From extracted directory:
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -O experiment.py --out replay_o
python3 -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact archive includes contract, programs, expected output hashes, aggregate result and audit. Raw JSONL (all rows, not just failures) can be reproduced; full private archive additionally includes initial raw rows and pre-execution draft. Numerical hash identity is reproducibility on the recorded toolchain, not a universal platform guarantee. Independent reference uses complex exp with logarithmic frequency, not the explicit real component rotation of the candidate.


Original project: [PyTorch ExecuTorch](https://github.com/pytorch/executorch). Fixed commits: [base](https://github.com/pytorch/executorch/tree/60b45b0fc701920189ec96a37cd59f5c04b7be63) / [proposed head](https://github.com/amitkale/executorch/tree/e3d08d867863cbc5c75131607436f3c9a7c6ff14).

[Download compact reproducible ZIP](archive.zip), SHA-256 `0925f87a170039bb4a6ebecc483815bff4c0606e2dd10415a9bbd258be36b703` (10,385 bytes). A separate clean unpacked root replay using Python `-I -O` matched all three output hashes; direct scalar cosine verified the displayed counterexample. No original source redistribution, native runtime, or real-device result.
