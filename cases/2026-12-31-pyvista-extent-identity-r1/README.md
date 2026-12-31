# PyVista 全域網格索引身分 R1

**PASS_CPU_FINITE_ONLY / NATIVE_HOLD**

- 原始專案：[pyvista/pyvista](https://github.com/pyvista/pyvista)（MIT）
- 原始變更：[PR #9705](https://github.com/pyvista/pyvista/pull/9705)
- 固定提交：[decc95cd93f79677634bb4b9ee8d44d12c87f275](https://github.com/pyvista/pyvista/commit/decc95cd93f79677634bb4b9ee8d44d12c87f275)

上游作者描述 Legacy VTK 寫回可維持網格的物理位置，但不保留非零 offset；本案僅借用這個區分，沒有執行上游程式、原生 VTK/PyVista 或 CFD。非零 offset 不是錯誤，本來只關心物理座標的應用可以合法接受 rebase。

## 獨立有限模型
原始 global i = o+j；物理座標 p=i*h。只保留局部索引 j 並把物理原點移成 o*h，物理點 p'=o*h+j*h 不變。對 1–3 維整數網格、每軸2/3點、偏移 -2/0/3、間距1/2，分開檢查座標、場值和索引身分。場值採 unique local rank 或 repeat mod3，無隨機。

- 3,768 組網格均保留物理位置與場資料；3,600 組全域索引映射變更。
- 107,952 個原/新全域查詢聯集：52,092 遺失、52,092 多出、1,548 錯配、2,220 正確；錯配中252仍讀到相同場值。
- 816 組相鄰或分離分區（2/3塊）：局部索引當全域索引，重複15,480個；原始全域重複0。以保留的每塊 offset manifest 重組，816/816精確一致。
- 202,839 項獨立核對：閉式範圍交集、混合基數及截面計數，與主試驗實作分開。

這是數學有限模型的計數，不是上游 bug 故障率。原生讀寫、真實非仿射網格及 CFD HOLD。未用GPU或244。成果自有，無上游程式、模型或私人資料。

## Replay（Python 3 標準函式庫，Windows/Linux）
解開 ZIP 至空資料夾，執行 `python run.py` 及 `python audit.py`，再 `python verify.py`。另可以 `python -O run.py`、`python -O audit.py`、`python -O verify.py` 重播。`expected.sha256` 為固定輸出雜湊，`SHA256SUMS.txt` 是公開小包內容清單。CSV 由程式重建。

公開重播包：[archive.zip](archive.zip)，SHA-256 `7c3156363cbb7e4063395ec7f322c28bd9fb6c3b2ed76371b4eeb15f37a78e7c`，6,926 bytes。
