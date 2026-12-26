# Blender UV R1 — 帶狀掃描與重疊驗收預算

**PASS（有限範圍）**：22 組合成案例、88 次完整預算與 4 次有限預算。舊版 1,943 → 新版 1,132 次配對測試（−41.74%），227 對 strict bbox、186 對正面積重疊（含允許堆疊）一致。稀疏場景預算 1：舊版 incomplete 且未找到重疊，新版 complete 且找到重疊；兩者均不能宣告重疊驗收 PASS。密集案兩者皆 incomplete。四種故意變異均被抓出。

**HOLD**：原生 Blender、bpy mesh、三角剖分、任意幾何與效能；配對數下降不等於實機速度提升。未操作 244/GPU。

## 原始出處
- [dcc-mcp/dcc-mcp-blender 原專案](https://github.com/dcc-mcp/dcc-mcp-blender)
- [PR #434](https://github.com/dcc-mcp/dcc-mcp-blender/pull/434)
- [固定新版本](https://github.com/dcc-mcp/dcc-mcp-blender/commit/6acc88a5087ec9de20f8f8a9bca35313468c9f46)
- [固定基準版本](https://github.com/dcc-mcp/dcc-mcp-blender/commit/2d9176967fc44c08c0a0a089107f59178e7d7c12)

上游程式、測試遵循 MIT License（隨 ZIP 附原始授權）。

## 重播證據
- [下載完整 ZIP](archive.zip)（83,251 bytes）
- SHA-256：`140596d85a371a4384ab0a56cb5688b993333d358bd70c6330e976df3278ee0e`
- 25 項 ZIP entry、24 個 manifest 成員；原代理 ZIP 未覆蓋，公開後繼包僅遮蔽兩個 log 私有絕對路徑、加入獨立回審與更新 manifest。

原代理寫候選與 Fraction 多邊形 oracle，根代理另行乾淨解壓重跑 normal/-O，所有非計時欄位完全一致，兩模式故意刪除真重疊皆拒絕。獨立 Fraction/bitset bbox oracle：1,378 同 U boxes（含二進位浮點邊界）632,502 個 strict bbox 重疊一致；128 隨機組 9,385 個一致。

解壓後執行：

```sh
sha256sum -c frozen.sha256
python candidate.py > new_candidate.json
python review.py new_candidate.json
python -O review.py new_candidate.json
cd root_audit
python -O audit.py > replay.json
cmp result.json replay.json
```

更多條件、負對照、有限預算、原始資料、版本與貼文草稿見 ZIP 中 REPORT.md、ROOT_REVIEW.md、POST_zh.md。計時欄位不要求逐位元組重現。
