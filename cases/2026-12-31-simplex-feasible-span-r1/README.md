# Simplex feasible span R1 — 有界搜索單形幾何驗收

- 原專案：[SciPy](https://github.com/scipy/scipy)（SciPy 開發團隊）。
- 原始未合併 [PR #27522](https://github.com/scipy/scipy/pull/27522)，作者提出有界 Nelder–Mead 初始單形可能退化；非本案原生重現。
- 固定來源 [base f0f982a](https://github.com/scipy/scipy/commit/f0f982afa1acf5b77334ca63a2808adae334c2d6)，上游 BSD-3-Clause；本案自寫數學模型及資料，沒有複製或執行上游程式。

## 問題
合法點是否足以覆蓋所有可行搜索方向？在 [0,1]^2 角落 (0,0)，兩個試探點 (-1/4,0)、(0,1/4) 若逐點截斷，第一個重疊起點，仿射秩由2降為1，面積為零。向內取 (1/4,0)、(0,1/4) 則秩2、面積1/32。

凍結1–4維自有有理盒，軸寬0、1/4、1；起點邊界或中點，帶正負1/4方向；比較截斷及選擇較充裕一側的軸向點。固定自由度不列入可搜索維度。

| 指標 | 數量 |
|---|---:|
| 唯一參數組合 | 30,940 |
| 兩法合計評分 | 61,880 |
| 可行界限合法 | 61,880 |
| 截斷後仿射秩不足 | 23,560 / 30,940 |
| 自有向內候選秩不足 | 0 / 30,940 |
| 有固定自由度 | 8,320 |
| 完全無可動自由度（不需搜索） | 4 |

每軸13種設定中4種出現正／負外向、落點與起點重合；其餘9種（包括固定軸）均不喪失有效秩。因此 d 維組合的退化數是13^d−9^d，四個維度相加為23,560。獨立軸向解析與整數行列式展開逐列核對61,880。行消元與獨立參考一致。

這是固定有限軸向對照，不代表所有初始單形、所有非線性約束或真實優化器。非零體積也不保證數值條件良好或目標收斂。原生 SciPy、GPU、244 全為 HOLD。

## Replay
Python standard library only: extract ZIP and run python replay.py then python audit.py. Output rows.csv is fully deterministic; summary.json and raw CSV SHA-256 are in SHA256.json. No external inputs or dependencies. Use python verify.py after replay. Public package keeps source, contract, summary and hashes, generates full CSV on replay.

Public ZIP SHA-256: `41d2909fefed73dd5c448e121e43e82fe0a8a3c00d194c073c0834860ebb3da6`.
