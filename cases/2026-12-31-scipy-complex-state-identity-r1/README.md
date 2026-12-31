# SciPy-inspired complex state identity R1
PASS_CPU_GAUSSIAN_RATIONAL_ONLY — native SciPy HOLD

來源 [SciPy PR #27438](https://github.com/scipy/scipy/pull/27438)，合併 [527fbb112657c82691bba98441b5c53abc34cded](https://github.com/scipy/scipy/commit/527fbb112657c82691bba98441b5c53abc34cded)。[合併 source](https://github.com/scipy/scipy/blob/527fbb112657c82691bba98441b5c53abc34cded/scipy/signal/_spline_filters.py) L771–773 依係數是否為複數來正規化輸入型別；作者描述先前實數信號的係數轉型會失去虛部，並新增對照測試。未執行任何原生 SciPy 程式；作者表示 fork CI 當時未跑。原始 [LICENSE](https://github.com/scipy/scipy/blob/527fbb112657c82691bba98441b5c53abc34cded/LICENSE.txt) BSD-3-Clause，固定 blob 見 contract。此包僅獨立自寫有限 Gaussian-rational 數學，不含上游程式或測試、不聲稱重現原生問題。

## 有限實驗
z[t+1]=a*z[t]+b*u[t]，u 為實數，a,b,z 為複數。量化模型用 Fraction 精確保存實虛部，各係數穩定 abs(a)<1；獨立 closed-form oracle 以有限卷積及二項展開計算 Gaussian powers。只把 z 實部作觀測，將係數和狀態投影到實軸是獨立的假想丟失資訊控制，不是上游濾波器、邊界條件或 dtype 實作。

| 驗收 | 結果 |
|---|---:|
| 凍結主設定 | 15,120 |
| 狀態樣本（每段含 z0） | 53,676 |
| 等實部起始狀態配對 | 14,742 |
| 獨立解析純量核對 | 481,572，全部通過 |
| 抽象實軸投影造成實部讀出路徑不同 | 7,896 |
| 抽象實軸投影造成完整狀態不同 | 13,944 |
| 讀出實部路徑相同、完整狀態不同 | 6,048 |
| 最終實部相同、前面實部路徑不同 | 528 |
| 共軛對照不符 | 0 |
| 全實數初始與係數對照 | 720，虛部皆零 |
| 同初始實部配對，未來實部不同 | 8,424，皆第一拍 |
| 同初始實部且同 norm 配對 | 4,914 |
| 上列未來實部不同 | 2,808 |
| 實數 a 的同實部配對未來差異 | 0 |
| 非實數 a 的同實部配對未來仍不可辨 | 0 |

最簡單的反例：a=i/2,b=0,u=0，初始 z1=i、z2=−i，兩者實部皆 0、norm 皆1，下一拍實部分別 −1/2、+1/2。相同模長與當前讀出不保證未來讀出。解析上差值 Δz[t]=a^t Δz[0]，同一輸入的貢獻抵消；只有在本模型的 a 是實數時，純虛差值永遠保持純虛，因此這種觀測不能區分兩狀態。若只有真實輸入而係數非實數，系統仍可能具有複數狀態。

共軛 a,b,z0 才保證共軛歷程與等實部，而非只任意翻轉一個元件。這是限定有理係數和最長3步的依賴配對，不是濾波器真實故障率。未測 symiirorder1 的反向流程、初始/終止條件、浮點精度、dtype、硬體或物理量。

一開始寫入工作目錄的自動審查逾時，未有任何研究程式啟動；依法定工具提示重試一次成功，凍結後實際解算與獨立驗收 21.677 秒（user21.530, sys.120），此是研究運行收據而非原生 SciPy 性能測試。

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
Compact archive contains frozen contract, self-authored code, computed summary and complete output hashes; full includes all raw row data and timing receipt. Exact replay recorded on this toolchain only.

## Original project and public replay

- [SciPy project](https://github.com/scipy/scipy)
- [PR #27438](https://github.com/scipy/scipy/pull/27438) and [pinned merge](https://github.com/scipy/scipy/commit/527fbb112657c82691bba98441b5c53abc34cded).
- [Download public replay ZIP](./archive.zip), SHA-256: `c1223f4653770f60bf5543987fb1391b25018175ae720b685183293fddfc1b69`.
- Root independent dyadic finite convolution checked all 16 reported aggregate counts; exact finite math only; no native SciPy execution.
