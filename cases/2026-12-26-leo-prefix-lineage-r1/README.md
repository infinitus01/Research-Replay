# Leo R1｜Distributed KV prefix lineage

**2026-12-26 — PASS (synthetic CPU contract only), HOLD (native runtime, model numerical equivalence and performance).**

固定上游版本：[cr0sh/leo-public c038a8e49ba2ff1f9a4a0b1942a693335f72eefa](https://github.com/cr0sh/leo-public/tree/c038a8e49ba2ff1f9a4a0b1942a693335f72eefa)。

## 結果 / Results

| 驗收項目 | 結果 |
|---|---:|
| Synthetic rank-slot votes | 74,964; zero disagreement against direct-state oracle |
| Ordered history pairs | 1,521 |
| Different history, same terminal payload | 468; all distinct generation IDs in this test |
| Abstract restoration scenarios | 428; count-only overestimate in 45 |
| Partial-vote tests | 351; 234 mismatched keep, zero false agreements |
| Root independent finite vote grid | 266,304; zero disagreement |

Negative control: once local parent-chain validation is enforced, the terminal-only/hole-skip controls did not overestimate the common prefix in this 428-case fixture set. Malformed synthetic cases are not native failure rates. SHA-256 samples are not a proof of collision freedom.

## 下載及重播 / Download and replay

**直接下載原始 [archive.zip](archive.zip)**（689,402 bytes，已核原始 ZIP SHA-256 相同）。解壓後進入 `20261226_1630_leo_prefix`，執行 `python review.py` 及 `python ROOT_AUDIT.py`。亦保留前版無損 Base64 及還原工具作備援：下載 [archive.zip.b64](archive.zip.b64) 與 [restore.py](restore.py) 至同一資料夾，執行下列指令；使用 Python 3 僅標準函式庫，無需安裝模型或 GPU。

```sh
python restore.py
cd unpacked/20261226_1630_leo_prefix
python review.py
python ROOT_AUDIT.py
```

Restore verifies the original 689,402-byte ZIP SHA-256, CRC and all 36 successor manifest files before extraction. Inspect scripts before execution; replay only launches the synthetic Python verifiers, not upstream Rust/MLX/Metal.

SHA-256 (restored ZIP):
`4d8a2f3b9faf56ce987ab4e8c9d04c03b06af888d3666e1234340730ae57ee05`

ZIP contains fixed source copies and MIT/Apache-2.0 license notices, the frozen test contract, fixtures, raw result files, negative controls, both verification scripts, and the root closure report. The upstream code remains under its own license; no blanket license is asserted for other material. No GPU, model weights or native inference engine was executed. The reported author benchmark is not a reproduced result.
