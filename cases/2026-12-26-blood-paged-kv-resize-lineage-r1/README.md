# Blood R1｜KV 擴容與記憶血統 / Paged KV resize and vision-key lineage

**判定：PASS（限定合成 CPU）／HOLD（原生 Blood、Metal、Mac 模型與效能）**

## 原始專案 / Upstream
- 原作者 Ric Fulop：[MIT-CBA-Glimmer15-Blood](https://github.com/ricfulop/MIT-CBA-Glimmer15-Blood)
- [作者架構與效能報告](https://github.com/ricfulop/MIT-CBA-Glimmer15-Blood/blob/9b5b45ac594dc9455c0f19ea0555b62ea9a986d9/REPORT.md)（作者自報，不是我方實測）
- [固定上游版本](https://github.com/ricfulop/MIT-CBA-Glimmer15-Blood/commit/9b5b45ac594dc9455c0f19ea0555b62ea9a986d9)
- [原始擴容規則](https://github.com/ricfulop/MIT-CBA-Glimmer15-Blood/blob/9b5b45ac594dc9455c0f19ea0555b62ea9a986d9/src/graph.blood#L287-L352)
- 原始碼 Apache-2.0，封存保留原授權，不含模型權重。

## 獨立驗收 / Our synthetic evidence
- 1,200 縮小容量案例：248 擴容、760 不擴容、192 容量拒絕。7,368 筆搬移 K/V 記錄（356,680 B）保留，獨立直接映射一致。
- 360 個 4,096-token 頁面的算術案例；1,296 容量／尺寸可驗案例；不是 GPU 測試。
- 錯 stride 負對照 134 組差異；漏頭與 K/V 互換各 158 組差異。非原生故障發生率。
- 獨立第二組 13,074 容量與 118,620 符號搬移案例零差異；6,934,392 個符號核對。兩組分母不可合併。
- 原始作者的 13 global layers、2 KV heads、80 bytes/token/head，單算 shared global K/V，4,096 tokens 配置 16.25 MiB，16,384 tokens 配置 65 MiB，262,144 tokens 配置 1,040 MiB；131,072→262,144 擴容時舊新兩組請求量共 1,560 MiB。不是實際顯存或模型總峰值。
- 48 組圖像鍵條件驗證：路徑與圖像相同時，投影器內容改變不改鍵。僅在同路徑檔案可變且快取仍保留的假設下有陳舊身分風險，不宣稱支援熱更換或已觀測錯誤。

## 🟨✔ GitHub 驗算封存
[直接下載 ZIP](archive.zip)（174,689 bytes）

SHA-256: `428808c62995b9f6c5658e9401685536c5de044e43c0ae8c32ac1efbcb8297c0`

解壓後進入 `20261226_1830_blood_kv`；Python 3 標準函式庫即可重播。

Linux:
```bash
sha256sum -c MANIFEST.sha256
python review.py
(cd root_audit && python root_audit.py)
```

Windows PowerShell:
```powershell
Get-FileHash .\archive.zip -Algorithm SHA256
# 解壓後在 20261226_1830_blood_kv 目錄
Get-Content MANIFEST.sha256 | ForEach-Object {
  $h,$p = $_ -split '  ',2
  if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -ne $h) { throw "Hash mismatch: $p" }
}
python review.py
cd root_audit
python root_audit.py
```

完整限制、來源 Git blob 和凍結合成輸入請見 ZIP 中 ROOT_REVIEW.md、README.md、contract.json 與原始輸出。原生 GPU／Mac 速度、模型品質、實際峰值及配置失敗復原皆 HOLD。
