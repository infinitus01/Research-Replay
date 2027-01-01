# Diagram Admissibility R1 | 圖表容量與語義驗收
- 原專案 Tony Zedginidze: https://github.com/tonyzedginidze/svgdiagram
- 版本: https://github.com/tonyzedginidze/svgdiagram/releases/tag/v0.4.0
- 固定來源: https://github.com/tonyzedginidze/svgdiagram/blob/dff40fe5d0b44727d9c672d0276f6e8726da56b1/library/architecture-dependency-graph-labeled-links-logo-nodes/stable.js#L8-L46
- 上游授權 AGPL-3.0，另有圖像輸出豁免；本案僅發布自有、獨立圖論程式，無原始套件程式、圖庫或渲染圖。

## 結果
模板的公開限制含 3–10 節點、2–14 邊、每個節點至少 1 邊、總入出度不超過 5；並限制鏈深，允許循環及雙向邊。本文只以自行定義的最長簡單有向路徑（頂點數）當作獨立鏈深檢查，並未驗證上游 graphDepth 等價性。
- 4,160 個 3/4 節點全圖窮舉，3,680 符合此有限結構契約。
- 3,680/3,680 在保持節點數、邊數和端點集合時刻意互換兩個 edge ID，獨立身分帳全攔截；反轉所有有向邊（固定 ID，保持總度）也全攔截。不是聲稱原始工具允許或會做這些變更。
- 30 組 5–10 節點結構族。7 節點、6 邊的中心度 6 星形違反上限；把中心拆成兩個同名節點後，8 節點、6 邊、度數合法，卻依然改了原圖身分。
- 全有標籤／全無標籤合格；一半有、一半無不合格。
- CPU 小模型 PASS；獨立矩陣及位元集合 DP 稽核，兩種 Python 模式重播 SHA 相同，刻意改判定被拒收。
- Native SVG renderer、graphDepth、實際圖表顯示與原專案 bug 均 HOLD；這是外部顯示契約，不要為了符合模板合併、拆分、移除或改寫正式證明依賴。若圖太大，保留完整原圖（例如 Graphviz），另用分頁或子圖視圖，提供原始 edge ledger 對照。

## Replay
Python 3.12 標準函式庫。解壓：
python run.py
python audit.py
Windows/Linux 可同樣執行 python -I -O run.py、python -I -O audit.py。
Linux sha256sum -c replay.sha；Windows Get-FileHash worlds.csv,summary.json -Algorithm SHA256。
compact archive 隨重播生成 worlds.csv。完整資料與摘要 hash 在 SHA256SUMS。自身實驗碼可在 MIT 條件下重用。
