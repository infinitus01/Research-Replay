# Matplotlib-inspired step path identity R1
PASS_CPU_STEP_GEOMETRY_ONLY — native Matplotlib HOLD

原始來源 [PR #32698](https://github.com/matplotlib/matplotlib/pull/32698)，已合併 [f0633625d868f7e0132b47ba3c65a44cb518fff4](https://github.com/matplotlib/matplotlib/commit/f0633625d868f7e0132b47ba3c65a44cb518fff4)。[lines.py](https://github.com/matplotlib/matplotlib/blob/f0633625d868f7e0132b47ba3c65a44cb518fff4/lib/matplotlib/lines.py) L881–883 與 [test_lines.py](https://github.com/matplotlib/matplotlib/blob/f0633625d868f7e0132b47ba3c65a44cb518fff4/lib/matplotlib/tests/test_lines.py) L222–229，作者描述應分開階梯線條表徵與 marker 樣本表徵。作者 PR 報告針對性測試 1 passed，非本次原生執行。上游 [LICENSE/LICENSE](https://github.com/matplotlib/matplotlib/blob/f0633625d868f7e0132b47ba3c65a44cb518fff4/LICENSE/LICENSE)，固定 blob 見 contract.json。此包是獨立合法平面幾何數學，自己的程式附 MIT 授權，無上游程式碼或 native error recreation。

## 有限模型
同一組離散樣本 (t_i,y_i)，如何畫出未採樣的區間由 hold convention 決定：
- Pre：下一個值用於整個當前區間。
- Post：當前值用於整個當前區間。
- Mid：前半用當前值、後半用下一個值。

保持原樣本標記的時間、值與 ID，獨立合成正交階梯路徑。所有座標用整數四分之一拍表示，積分可精確計算，依物理時間換算除4。首達門檻只指首個有正持續時間的 held interval 左界，孤立 marker 與垂直圖線不代表持續時間；不是對所有原生畫法的時域邊界宣稱。刻意不給缺失或重複 timestamp 合法輸出的假設，這類未測/HOLD。

| 凍結合法測試 | 結果 |
|---|---:|
| 2–4樣本、各間距與數值全組合 | 15,072 traces |
| 每組三種 hold 模式 | 45,216 |
| 獨立 interval algebra / 正交路徑核對 | 零不符 |
| 兩模式同 markers | 45,216 pairs |
| 上列路徑幾何不同 | 44,280 |
| 上列帶符號時間積分不同 | 39,828 |
| 上列首個正持續區間達標時間不同 | 35,568 |
| 上列水平長度、垂直長度分量不同 | 0 |
| Held 首達與 sample-marker 首達不同 | 24,552 mode rows |
| 單純連接 markers 有斜線段 | 14,760 traces |
| 直線積分相同但與 hold 幾何不同 | 17,728 mode rows |

最小例（物理時間單位）：t=(0,2)，y=(0,2)。
- Pre、post、mid 帶符號積分：4、0、2。
- 普通直線連接：積分也為2。
- Pre、post、mid 在正持續時間區間內首次達到 y>=1：0、無、1；而原始 marker 首次達標在2。
- 三條階梯均具有相同水平長度2、垂直長度2，原始 marker 也完全相同。

因此樣本點、線長分量、積分及完整時序是不同驗收層。即使積分相同也不必有相同路徑（例如 mid vs 斜線）。這些是有限抽象條件，不是實際故障率或原生 Matplotlib cache/渲染行為；未量測性能、實物軌跡或硬體。GPU/244/native HOLD。

獨立 oracle 由每一間隔的 held algebra 直接重建正交段落，驗完整 canonical path、時間積分、marker index 與首達時間；與候選由頂點計算的方式不同。每筆輸出均保留於完整封存。雲端正常求解+回審2.611秒（僅研究執行收據，不是 Matplotlib 性能比較）。

## Replay
Python 3.12.16 標準庫。
```
sha256sum -c SHA256SUMS.txt
python3 run.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -I -O run.py --out replay_o
python3 -I -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact archive includes fixed source references, contract, self-authored programs, computed summary and expected raw hashes. Full retains every legal row and timing receipt. Exact output replay is established for this toolchain only.

## 封存下載
- [原始專案 Matplotlib](https://github.com/matplotlib/matplotlib)
- [公開重播 ZIP](archive.zip)，SHA-256: `ca9486c763ed8ab292f5ebe15be08b4e2999ab5f109d6e1712c1440aefe0c796`（9400 bytes）
- Windows 可先以 PowerShell `Get-FileHash archive.zip -Algorithm SHA256` 核對，解壓後執行 `py -3 run.py --out replay`、`py -3 verify.py --out replay`，再逐檔核對 EXPECTED_OUTPUT_SHA256.txt。
