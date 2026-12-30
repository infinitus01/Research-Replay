# NumPy accumulate prefix identity R1
PASS_CPU_FINITE_PREFIX_ONLY — native NumPy HOLD.

上游 [PR #33591](https://github.com/numpy/numpy/pull/33591)，合併 [918f3879ab6c19413c0a24527c749351d3b92f74](https://github.com/numpy/numpy/commit/918f3879ab6c19413c0a24527c749351d3b92f74)。[發布說明](https://github.com/numpy/numpy/blob/918f3879ab6c19413c0a24527c749351d3b92f74/doc/release/upcoming_changes/33591.performance.rst)描述保留累積值可提升效能；作者提供 M1 上約 2–5 倍的 benchmark，而非本次實測。[授權](https://github.com/numpy/numpy/blob/918f3879ab6c19413c0a24527c749351d3b92f74/LICENSE.txt)為 BSD-style 證據，本包僅含自寫數學實驗，不含上游程式碼或原生測試。來源 blob 固定在 contract.json。

## 繁中摘要
累積不是只有終值。如果後續要根據某一拍的門檻決策，首達時間和全序列才是需要保存的資料。有限研究：整數序列與明確無符號模數 8/16/256，二進位 f32/f64 每步 round-to-nearest ties-even，加、減、乘；所有長度1–4、凍結字母表、各切點及反序控制。首個輸入當作首個 prefix，不新增 identity 元素。首達為最早值大於等於門檻的輸入索引（從0起），無達為 null。

| 有限檢查 | 結果 |
|---|---:|
| 設定 | 18,684 |
| 基準 prefix 值 | 70,620 |
| 切分試驗 | 51,936 |
| 獨立精確／精度量化 scalar 核對 | 614,100，零錯 |
| 保留累積值續跑 | 51,936/51,936 相同 |
| 分段重置造成 prefix 不同 | 43,245 |
| 重置終值相同而 prefix 不同 | 2,337 |
| 重置終值相同而首達不同 | 1,054 |
| 反序終值相同而 prefix 不同 | 11,906 |
| 反序終值相同而首達不同 | 10,142 |
| 明確量化/模數模型與不量化精確 reference prefix 不同 | 6,621 |
| 上列終值相同而 prefix 不同 | 1,686 |
| 上列終值相同而首達不同 | 1,545 |
| f32/f64 prefix 不同 | 1,609 / 4,662 |
| f32/f64 終值相同而 prefix 不同 | 84 |
| f32/f64 終值相同而首達不同 | 3 |

例一，同樣加法 [-1,16777216,0.5,0.5]：
- f32 prefix = [-1,16777215,16777216,16777216]
- f64 prefix = [-1,16777215,16777215.5,16777216]
終值皆為 16777216；達到門檻 16777216 的首次索引卻分別為2和3。

例二，乘法 [-7,-7,0] 在第一個元素後切分：完整 prefix = [-7,49,0]，不帶先前累積狀態而重置分段則是 [-7,-7,0]。終值同為0，前者在索引1已跨越正門檻，後者沒有。

例三，[-7,0] 的加法與其反序 [0,-7] 終值皆為 -7，但門檻 >=0 的首達分別為無／索引0。反序本就是另一段輸入歷史，並非等價操作。

候選標準庫直接計算固定模式；獨立 oracle 用整數閉式前綴、Fraction 精確有理數及直接二進位 ties-even significant-bit rounding 對照。只比較數值（不宣稱 signed zero 位元一致），模數為我們明確定義的無符號抽象算術，不是 NumPy 實際 dtype 的宣稱。以上是限定測試數量，不是實際 bug 率。沒有執行或分析 native pointer/stride/alias 細節，沒有實際測量時延、能耗、拷貝或速度。原生 NumPy、其他 dtype、浮點極值、非有限值、硬體 HOLD。

## Replay
Python 3.12.16 standard library only; output directories should be empty.
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -I -O experiment.py --out replay_o
python3 -I -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact contains source references, freeze contract, own code, computed summary and expected hashes. Full contains all row-level outcomes including exact rational reference, each prefix, crossing and split. Exact replay recorded on this toolchain, not all platforms.
