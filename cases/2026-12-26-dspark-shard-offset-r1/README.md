# DSpark R1｜分片實體偏移與全域詞元身分

**PASS（有限 CPU 合成語義）／HOLD（原生 GPU、實際推論速度）**

上游：[SGLang PR #59340](https://github.com/sgl-project/sglang/pull/59340)，固定 [commit 3dc28ae4ea13c9732cf585cbf6681ef3af3b8f37](https://github.com/sgl-project/sglang/commit/3dc28ae4ea13c9732cf585cbf6681ef3af3b8f37)。此次研究驗證分開實體欄位位置與全域 token 身分後的精確算術語義，不是實際 GPU kernel 執行。

| 驗收 | 結果 |
|---|---:|
| 合成案例 | 1,440 |
| 位址值對應 | 67,390 |
| 有定義的抽樣候選 | 1,436 |
| 零殘差端點、保留未知 | 4 |
| 獨立完整詞彙精確參考 | 1,440/1,440 相符（含明確未定義） |
| 把欄位偏移當全域身分的負對照 | 1,336 組差異或被拒絕 |
| 另行獨立 root audit | 4,608 案、0 不符 |

負對照數量包含中間分布差異與外部契約拒絕，非真實模型的錯誤率。固定有理數權重是 exp(logit/T) 的抽象替代；沒有驗證原生 FP32 增益、Philox、ROCm/Triton、通訊、模型品質或 Mac 300 tok/s。

## 下載及重播

- [原始驗算 ZIP](archive.zip)（190,775 bytes）。
- SHA-256: `48f749915603d9e6b99b5ded85d275a5ec566dd8f7eecccd8a6ec491443af7e3`
- 解壓縮，進入 `20261226_1730_dspark_shard`。
- Windows PowerShell: `Get-FileHash archive.zip -Algorithm SHA256`（解壓前）；Linux: `sha256sum archive.zip`。
- Python 3 標準庫：`python review.py`；進入 `root_review` 再執行 `python root_audit.py`。
- 內含原始證據 SHA 清單、完整 successor 清單、凍結條件與負對照。其中 `probe.py` 會更新資料；如需重播，請於另一份副本執行。
- 上游原始碼與原授權 Apache-2.0 在 `source/`，保留原始 notices；本例合成資料與驗算程式獨立產生。

本案只聲明已核的有限 CPU 語義，無新 GPU 性能主張。
