# Matplotlib-inspired planar relative coordinate identity R1
PASS_CPU_PLANE_GEOMETRY_ONLY — native Matplotlib HOLD

來源 [Matplotlib PR #32898](https://github.com/matplotlib/matplotlib/pull/32898)，已合併 [747d4c32897acc5f1b8fad2a8d479c6efc8db360](https://github.com/matplotlib/matplotlib/commit/747d4c32897acc5f1b8fad2a8d479c6efc8db360)。[固定源碼](https://github.com/matplotlib/matplotlib/blob/747d4c32897acc5f1b8fad2a8d479c6efc8db360/lib/matplotlib/axes/_axes.py) L3922–3934 對中心位置有明確參照；作者說明非零中心下標籤需要相對其所屬楔形中心，加入 regression test。非本次原生測試。上游 [LICENSE/LICENSE](https://github.com/matplotlib/matplotlib/blob/747d4c32897acc5f1b8fad2a8d479c6efc8db360/LICENSE/LICENSE)，固定 blob 於合約。本包僅含獨立自作平面數學，附 LICENSE.txt；未執行、複製、重播上游程式或錯誤。

## 有限幾何驗收
給定中心 c、世界點 p 及局部正交基 Q，世界相對方向 d=p−c，局部方向 u=Q^T d。若 c 與 p 同時平移 t，相對方向不變。世界角度與局部角度則可能不同，兩者必須明確標明各自的座標系。無向線角按 180° 週期處理；方向角按 360°。零向量沒有方向，單一分量為零時該軸的 toy 對齊保持中性，不宣稱 Matplotlib 的軸上分支政策或原生渲染行為。

| 凍結測試 | 結果 |
|---|---:|
| 25 centers ×25 局部向量 ×7 基底 ×9 共同平移 | 39,375 |
| 零向量 | 1,575 |
| 非零且世界軸上 | 9,000 |
| 精確有理數坐標、dot/cross 及獨立分支角度 oracle | 零不符 |
| 共同平移後相對方向漂移 | 0 |
| 假想以絕對原點為參考，象限/對齊不同 | 各 28,576 |
| 上列方向角不同 | 38,328 |
| 上列無向線角不同 | 37,816 |
| 上列有無定義不同 | 1,688 |
| 世界角與局部角不同（非錯誤） | 31,500 |
| 世界線角與局部線角不同（非錯誤） | 25,200 |
| 固定同 p，交換不同中心的配對 | 2,700 |
| 上列象限及對齊不同 | 各 2,332 |
| 上列方向角不同 | 2,628 |
| 上列線角不同 | 2,516 |

見證 p=(0,0)，若 c=(−3,0)，相對方向朝右 (0°)，對齊 left；若 c=(3,0)，方向朝左 (−180°)，對齊 right。兩者有相同的無向水平線角 0°。因此純線角不足以判斷方向與應使用哪一側的對齊。

本測試亦涵蓋反射基底（與旋轉不同）及零、軸上向量；結果是有限相關案例而非故障機率。所有候選與獨立 oracle 坐標使用精確 Fraction；角度以 1e−10° 驗收，無實數角位元一致的泛稱。未測繪圖、顯示器座標、投影、實際文字可讀性、非線性變換、真實資料或硬體效能。原生 Matplotlib、GPU、244 HOLD。

正常解+核在本次雲端實際 shell time 5.878 秒（user 5.636 秒、sys .241 秒），這只是研究工作執行收據，非原生 Matplotlib 或演算法效能比較。外部 /usr/bin/time 不存在，首個 launcher 未啟動任何研究程式或產生資料，改用 shell 內建 time，凍結程式及合約未變。

## Replay
Python 3.12.16 standard library only.
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -I -O experiment.py --out replay_o
python3 -I -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact package includes contract, own programs, source references, computed summary and expected raw hashes. Full additionally includes each raw row plus launcher and timing receipts. Exact hash replay recorded on this toolchain only.

## Publication
Original project: https://github.com/matplotlib/matplotlib

[Download the replay ZIP](archive.zip) (9,985 bytes; SHA-256 15b579acc3cd362819ec867d9d95af628d7f81890184c47972302ad35b6163bc). Root independent integer-scaled vector oracle reproduced all 13 counters; both packages replayed in clean normal and -I -O modes. Native HOLD.
