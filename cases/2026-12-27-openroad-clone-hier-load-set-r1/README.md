# OpenROAD R1 — 層級接線與扁平接線 / Hierarchical clone load set

**🟨✔ 合成 CPU 圖模型 PASS；原生 OpenROAD、OpenDB、STA、PDK、實體及效能 HOLD。**

## 上游 / Upstream
- [OpenROAD 原始專案](https://github.com/The-OpenROAD-Project/OpenROAD)
- [PR #13030](https://github.com/The-OpenROAD-Project/OpenROAD/pull/13030)
- [固定版本 5505117114680b327c6f30c8dea0499872c03877](https://github.com/The-OpenROAD-Project/OpenROAD/commit/5505117114680b327c6f30c8dea0499872c03877)
- [舊版本 4bf86c9efe67406d058475dce3a14363956f43e2](https://github.com/The-OpenROAD-Project/OpenROAD/commit/4bf86c9efe67406d058475dce3a14363956f43e2)

原問題是 clone 移動負載時，扁平網路端點可以都已連上，而層級網路尚未更新。來源中的既有跨模組路徑 join 並不保證重新回填 root peers；新路徑建立則可回填。例 R-A-R-A 舊模型漏第二個 R，而 R-A-R-B 新路徑可回填，故不能將所有 mixed order 說成失敗。

| 已驗範圍 | 舊版違規 | 修正版違規 |
|---|---:|---:|
| 23,990 標記負載次序（五種策略，119,950 模型狀態） | 12,264 | 0 |
| 9,841 獨立模組序列（每版） | 7,178 | 0 |

兩版本扁平端點均一致。額外的回填省略、別名短接、跨模組橋斷裂負對照分別檢出 6,832、22,242、22,242 案。六個固定源 blob 與七段摘錄核對，normal/-O 回放一致、篡改輸出拒絕。均為有限合成模型計數，而非原生 OpenROAD 實際警告率、測速或實體驗收。

## Replay
[下載 archive.zip](archive.zip) — 860,404 bytes，SHA-256 `62bbfbfc5b5a28377e7d0297aecc79040014fb25536f7bd20924525f475a738b`。

包含上游原始 BSD LICENSE、源檔與節錄、凍結契約、原始軌跡、驗收器、失敗紀錄與根代理的獨立閉式與圖閉包驗算。
Linux `sha256sum archive.zip`；Windows `Get-FileHash .\archive.zip -Algorithm SHA256`。解壓後在根目錄：

```text
python candidate.py > fresh.jsonl
python review.py fresh.jsonl
python -O candidate.py > fresh_O.jsonl
python -O review.py fresh_O.jsonl
cd root_audit
python audit.py
python -O audit.py
```

候選重播兩輸出應 byte-exact 等於 candidate.jsonl；root 兩結果應與 result.json 相同。腐敗案例 `python review.py corrupt_prefix.jsonl` 在普通及 `-O` 應拒絕。完整報告 REPORT.md、ROOT_AUDIT_zh-TW.md。原代理封存 SHA `8b76caf072a2da112676859c6a21a3759d4f1a3b1add89b3c37ddccdcf2b077f`，公開後繼保留原包內容再加入獨立回審，非上游作者認可。
