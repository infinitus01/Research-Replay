# Transformers R1 — Tool-number integer lineage

🟡 **已核範圍 PASS；完整原生 parser / streaming / tool execution HOLD。**

- 原始專案：[Hugging Face Transformers](https://github.com/huggingface/transformers)（Apache-2.0）
- 原始提案：[PR #52438](https://github.com/huggingface/transformers/pull/52438)（本次核驗時 OPEN）
- 固定基線：[f49b28c](https://github.com/huggingface/transformers/commit/f49b28caecaa62d8ada68f639d06aad8b2aea7b6)
- 固定候選：[b68f9b3](https://github.com/ano543/transformers/commit/b68f9b34e8a845553f09471839f4cb5cf63422a5)

獨立 CPU 驗證，只執行兩個已核、從上游 source AST 抽取的純 `_coerce` 函式；不載入模型、不執行整套 parser。

| 528 個整數文字×schema 案例 | 原版精確值／型別錯誤 | 候選 |
|---|---:|---:|
| number（132） | 68 | 0 |
| number, integer（132） | 58 | 0 |
| integer（132） | 0 | 0 |
| integer, number（132） | 0 | 0 |
| 合計 | 126 | 0 |

原版將 1750000000000000000、1750000000000000001、1750000000000000002 三個相鄰整數全部轉成第一個，候選保留三者。另有330格文字語法／Decimal 試驗（整數直轉不可用的240案例均保持原 fallback 語意），以及84格非原生、純 caller-contract 對照；共942格與獨立 oracle 逐鍵一致。小數與科學記號仍可能損失精確度，既有已型別化的值亦可能跳過 coercion；不宣稱修復所有數值或整套工具呼叫。三個變異對照亦可重播。

## 重播與封存
[下載完整 ZIP](archive.zip)，73,043 bytes。

SHA-256: `f6aba1dc462cd5302a82e5f53ca5e4c104ea22c91d1a4dd96a3d615da679b76d`

Windows PowerShell: `Get-FileHash archive.zip -Algorithm SHA256`；Linux: `sha256sum archive.zip`。解壓後在資料夾執行 `python replay_all.py` 及 `python -O replay_all.py`。標準函式庫即可重播，36檔完整校驗，主實驗22檔再核對，乾淨解壓兩模式皆 PASS。原始授權、pinned blob hash、逐筆證據、獨立實作與限制均包含。

本案未使用 GPU、244、外部模型或上游寫入。
