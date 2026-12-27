# Blender cloth self-contact R1
有限 CPU 幾何驗算，原生 Blender／實際布料／通用 CCD 未驗。

- 原始專案：[dcc-mcp/dcc-mcp-blender](https://github.com/dcc-mcp/dcc-mcp-blender) (MIT)
- 原始開放議題：[Issue #448](https://github.com/dcc-mcp/dcc-mcp-blender/issues/448)
- 既有掃掠功能：[PR #435](https://github.com/dcc-mcp/dcc-mcp-blender/pull/435)
- 固定受影響來源（非修正版）：[20e5655](https://github.com/dcc-mcp/dcc-mcp-blender/commit/20e5655029712a8c91c5a81d001723235ca33583)

## 研究結果
600 組平面三角形剛性相對 Z 位移、不同拓撲及枚舉順序。嚴格正面積相交且相對高度歸零 204 組，保守掃掠候選 340 組；全部嚴格接觸涵蓋，0 漏檢、0 時間窗漏根。136 個非嚴格候選（含 68 個真邊界接觸及其餘非嚴格／無接觸候選）不能算成精確碰撞。現有不同物件名稱的路由規則不會納入這 204 個同物件嚴格案例；只看兩端漏 96 個。座標相同不代表共用頂點 ID。先接觸、分離、再次接觸的對照驗證永久屏蔽初始碰撞會漏掉後續事件。預算耗盡必須報 incomplete，而非 clear。

判定：有限契約 PASS，原生 Blender、形變三角形 CCD、物理布料、效能 HOLD。候選自接觸路由為獨立試驗，不是上游修正。獨立 Fraction 分離軸與主試驗多邊形裁切逐列一致；600 keys、1800 truth checks、600 topology、204 windows；23 primary manifest entries，正常／-O 驗證，乾淨解包重播位元組一致。

## 重播
下載 [archive.zip](archive.zip)，29,114 bytes。
SHA-256: `987c217be90f9c7b893f599059a92f1b5983e7c38a99feeed621d7c0eed18fb1`
解壓後依 README.md 驗證 SHA256SUMS.txt，執行 `python root_oracle.py`、`python crosscheck.py`，另解開 primary.zip 至新目錄，執行 `python verify.py .` 和 `python -O verify.py .`。以 Python 3 / NumPy 2.3.5、OMP_NUM_THREADS=1 / OPENBLAS_NUM_THREADS=1 執行 `python run.py replay.jsonl > replay_summary.json`，比對原始 raw.jsonl、summary.json；另執行 `python audit_negatives.py`。上游原碼及 MIT LICENSE 均置於原始包內。
