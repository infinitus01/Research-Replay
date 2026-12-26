# SymPy R1 — 重寫深度與選擇模式 / Rewrite depth and pattern

**🟨✔ PASS（固定源方法＋合成 CPU 範圍）；原生 SymPy、完整代數語義與效能 HOLD。**

## 原始來源 / upstream
- 原專案：[SymPy](https://github.com/sympy/sympy)
- [PR #31921](https://github.com/sympy/sympy/pull/31921)
- 固定版本：[fb4acd01c015af242d24daee1ad28ac1f5bda3bd](https://github.com/sympy/sympy/commit/fb4acd01c015af242d24daee1ad28ac1f5bda3bd)
- [舊版 09cb5a9cbb45dea58450225177a07240c3d906e2](https://github.com/sympy/sympy/commit/09cb5a9cbb45dea58450225177a07240c3d906e2)

本次隔離 sin/cos/tan/cot 的指數重寫內部遞迴呼叫差異。固定 Basic 遍歷，使用經檢查的原始 AST 方法搭配無化簡的 Python 模擬 carrier；並未安裝或執行原生 SymPy。

| 實驗 / bounded test | 舊版 | 固定版 |
|---|---:|---:|
| 152 個 DAG × 深度 × pattern（每版 1,520）結構違規 | 294 | 0 |
| 有限數值輔證（每版 3,040）通過 | 3,040 | 3,040 |
| 獨立單元鏈 scope oracle（每版 59,040）違規 | 11,177 | 0 |

三種負對照（強制遞迴、過早停止、忽略 pattern）分別抓出 463、463、416 次違規。正常與 Python `-O` 重播一致，兩種模式均拒絕故意損壞輸出。7 個固定 Git blob 與 32 源摘錄逐行核對。**數值等價不能證明結構重寫符合要求。** 上述為枚舉有限合成樣本，不代表原生失敗率、任意等價或速度。

## 重播 / replay
[下載 archive.zip](archive.zip) — 322,067 bytes；SHA-256: `55811f2490aac0a2fb7de3632883fc983b344a4c94f213fe2035c6a26aa23390`。內含 BSD LICENSE、原碼/摘錄、凍結案例、候選、驗收、負對照、manifest 與根代理獨立核算。

Linux: `sha256sum archive.zip`；Windows: `Get-FileHash .\archive.zip -Algorithm SHA256`。解壓後在根目錄執行：

```text
python candidate.py > fresh.json
python review.py fresh.json
python -O review.py fresh.json
cd root_audit
python audit.py
python -O audit.py
```

兩次 root JSON 應相同；`review.py corrupt_result.json` 在普通及 `-O` 模式皆應退出非零。詳細契約在 REPORT.md 與 ROOT_AUDIT_zh-TW.md。原始代理 ZIP SHA `f083de06ad4afe0f5b0ed1628280014fd5127905fa16cec18371440ddda71fcd`；公開後繼保留原證據並移除兩個錯誤 log 的私有路徑，加入獨立核算。上游原始碼與授權通知保留；不代表原作者背書本驗收。
