# Warp lambda R1 — 來源身分與實際函數

- 原始專案：[NVIDIA Warp](https://github.com/NVIDIA/warp)
- 原始問題：[Issue #2684](https://github.com/NVIDIA/warp/issues/2684)（尚未原生重現）
- 固定受影響版本：[39433fae3470d30b0de570652ebedbf2595583b2](https://github.com/NVIDIA/warp/commit/39433fae3470d30b0de570652ebedbf2595583b2)（非修正版本）
- 上游 Apache-2.0；固定摘錄、原始授權與 pin 位於 primary.zip。

**🟡✓ 有限 Python 來源身分驗收 PASS；原生 Warp、JIT、CUDA、實際物理及速度 HOLD。**

原始兩個抽取 helper 在 22 個自訂函式綁定中，完整 lambda：14 個 AST 相符、6 個錯誤、2 個 helper 語法例外；body：15 相符、5 錯誤、2 例外。不能把 AST 等價當成同一函式身分。基於 CPython 有效位置的精確 byte-span 配對在此測例 22/22 辨識；full/body 重播各 22/22；缺位置與刻意歧義各 22/22 保留 HOLD。

第二套獨立驗算 16 個另製函式，舊 full/body 各9相符、6錯誤、1例外，精確位置配對16/16，實際關閉 debug ranges 後 16/16 不猜測。即使兩個 lambda 的文字相同，也有不同來源位置；來源相同仍可能有不同 closure。兩批分母及方式不同，不合併為失敗率或原生 Warp 修復證明。

## 重播

[archive.zip](archive.zip) — 28,217 bytes  
SHA-256: `0759c2febe0580a030b3ef1bcec603e02e6a6d8ab8e2bd63b12a881d233c086f`

Python 3.12 標準庫（封存環境3.12.16；跨版本其餘未驗）。
```text
python -m zipfile -e archive.zip replay
python replay/verify_outer.py archive.zip
cd replay
python -X utf8 root_oracle.py
python -X utf8 -O root_oracle.py
python -B -X no_debug_ranges no_positions.py
python -m zipfile -e primary.zip primary
cd primary
python verify_zip.py ../primary.zip
python -X utf8 candidate.py > check.jsonl
python -X utf8 review.py check.jsonl
python -X utf8 -O candidate.py > check-opt.jsonl
python -X utf8 -O review.py check-opt.jsonl
```
Windows 舊 PowerShell 可用 cmd 的重導以維持 UTF8；Linux 使用 sha256sum，Windows 用 Get-FileHash 核對 ZIP。root_results.json / no_positions.json 與 primary raw.jsonl / summary.json 為預期重播。原封存保持位元組不變。
