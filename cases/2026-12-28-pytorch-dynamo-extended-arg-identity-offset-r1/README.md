# PyTorch Dynamo EXTENDED_ARG：數值正確不等於指令身分不變 R1

原始專案 [PyTorch](https://github.com/pytorch/pytorch)；[Issue #209739](https://github.com/pytorch/pytorch/issues/209739)；[PR #209741](https://github.com/pytorch/pytorch/pull/209741) 查核時已關閉、未合併。固定 [base](https://github.com/pytorch/pytorch/commit/6be2e1fe39301e6a08295ef57ebb77244fa25975) 與 [candidate head](https://github.com/ramanishsingh/pytorch/commit/1a00d21cb5bfdaafc2f98acb2c62750853c73b95)。原作者報告與本研究的有限 CPU 模型分開。

960 組固定輸入，同一指令原始值、舊前綴數、無關先行指令數與初始前綴值。舊與候選重建數值皆 960/960；舊遺失原前綴身分 504，靠身份查詢時例外起點原 token 遺失 324，回傳新增 0 卻 offset 無效 348，第二輪身份/offset 變化 672；候選各 0。兩者第一輪真正新增的 324 案不是故障。三個刻意破壞的對照確認數值/身份/offset 必須分開驗收。獨立根驗算 960 keys、23,040 比對欄位與 31,968 指令快照列一致，採單獨 bit_length/to_bytes / 數學快照預期，不讀 primary 解法輸出以建立真值。

PASS 僅限合成固定 2-byte、無 inline cache 的 LOAD_CONST/NOP/EXTENDED_ARG 單群模型。原生 torch.compile、CPython exception table、cache、效能仍 HOLD；非上游修正採用或實際發生率證明。CPU only；未動 GPU、244 或上游。

原始 primary.zip 保持不動，13項內部清單及五個固定來源 blob 已核對；原始碼的 BSD-style LICENSE 在 primary.zip 的 source/LICENSE。根驗算於 independent/。解壓後以 Python 3.10+（Windows `py -3 replay.py`，Linux `python3 replay.py`）正常或 `-O` 重播；腳本先核雙層清單，再以隔離臨時目錄執行 primary model、verify、independent oracle，比對全部原始結果。原始完整資料均為合成測例。

## 封存下載與驗算
- [archive.zip](archive.zip) — 137,389 bytes
- SHA-256：`238236e6635e83a953efa92f4b294a8d66f21b9450a8c29de664ad151ca2492c`
- 解壓後 `python3 replay.py` 或 Windows `py -3 replay.py`。正常與 `-O` 皆會驗兩層清單與逐檔重播。
