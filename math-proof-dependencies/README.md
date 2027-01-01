# 數學證明依賴圖｜Mathematical proof dependency maps

這是 Research-Replay 的獨立研究索引，**不是 OpenAI 或 Ernos Labs 的官方網站**，也不宣稱已證明任何未決猜想。各版本固定上游來源、區分證明依賴和研究回饋，保留未解與負結果。

## R1 · 2027-01-01

### 算術張量曲線｜局部直接依賴與驗收迴圈

![算術張量曲線證明依賴圖](R1/ProofDependency_R1.png)

- [互動式離線 HTML（含來源連結及另一個運算迴圈）](R1/index.html)（可下載後用瀏覽器開啟）
- [向量圖](R1/ProofDependency_R1.svg) · [Graphviz 可編輯原檔](R1/proof.dot)
- [PolySatElim 運算迴圈](R1/PolySatLoop_R1.svg) · [Graphviz 原檔](R1/polysat.dot)
- [SHA-256](R1/SHA256SUMS)

**實線**：讀過的直接 Lean 呼叫；**藍色虛線**：稿件主張脈絡／對照待驗；**橙色迴圈**：查核流程，不代表已發現數學證明循環。

| 驗收項目 | 狀態 |
|---|---|
| 共用呼叫 `Carta.exists_autRH` 及上游數個直接呼叫 | PASS（固定版本來源局部核對） |
| 全 39 篇、19,125 頁的完整依賴圖 | HOLD（未完整抽讀） |
| 作者主張與形式化命題的全域身分對應 | HOLD |
| 原生 Lean kernel、Comparator、axiom closure | HOLD（未執行） |
| GRH／Ramanujan／宇宙審查等未決猜想是否成立 | HOLD（不作定論） |

### 原始證據

固定 OpenAI Math 版本：[a2bbc6fd79ca59f967fa6599169d1e688ca75185](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185)。
- [Carta.autRH / Carta.exists_autRH](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Carta/HilbertSpaceFormulation.lean)。
- [GrandRiemannHypothesis](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/GrandRiemannHypothesis.lean) 與 [GeneralizedRamanujan](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/GeneralizedRamanujan.lean#L245-L275)。
- [IV 全階循環交集、單射非零譜映射的條件](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L12977-L13069)。
- [VII 完整 L 函數主張](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L191-L208) 與 [completed/incomplete order 橋接候選](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Carta/AutRH/Proof.lean#L30-L62)。
- [形式化目錄](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/formalization.yaml)。本系列 11 篇列於 sources，不能推知其餘完全未被使用。

### PolySatElim｜獨立案例，非上述論證依賴

[作者 DOI](https://doi.org/10.5281/zenodo.25848114) · [作者登錄資料](https://api.datacite.org/dois/10.5281/zenodo.25848114) · [Lean 實作](https://github.com/MettaMazza/SFT-v4-LEAN-VERIFIED/blob/sft-echos-auto-contributions/model/SFT/EchoContributions/PolySatElim.lean#L1461-L1480)（已讀 blob `0b2788b20a15b4566ccae61e15895cef030beb6c`）。作者報告零公理與六驗證器，未由本專區原生重播。每輪成本依更新後公式；輪數線性不推出整體為原始輸入的多項式。上界不等於實際成本或下界；P=NP 不作判定。

## 後續

每次新增可核依賴一律列來源、範圍、版本及檢查狀態，保留既有 R1，不覆蓋歷史。未有公開證據不標為確證。圖面為本次原創整理，未轉載上游論文整篇或第三方程式碼。回到[公開研究驗算庫首頁](../README.md)。
