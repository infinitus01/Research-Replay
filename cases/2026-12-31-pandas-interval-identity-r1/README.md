# pandas-inspired finite interval identity R1
PASS_CPU_FINITE_INTERVAL_ONLY — native pandas HOLD.

原始來源 [pandas PR #73353](https://github.com/pandas-dev/pandas/pull/73353)，已合併 [80271fae7b44112eb575b72e99622a184148e998](https://github.com/pandas-dev/pandas/commit/80271fae7b44112eb575b72e99622a184148e998)。[合併源碼](https://github.com/pandas-dev/pandas/blob/80271fae7b44112eb575b72e99622a184148e998/pandas/core/indexes/period.py) L1122–1152 提供 containing-period 路徑，作者指出精確匹配優先、重疊且無法唯一解決時仍不解析、日期字串和 Period keys 有不同規則。這些是原作者描述，非本次原生實測。上游 [LICENSE](https://github.com/pandas-dev/pandas/blob/80271fae7b44112eb575b72e99622a184148e998/LICENSE) BSD-style；固定 blob 在合約。本包是自寫獨立半開區間合成數學，自己的程式與數據依附 LICENSE.txt，不包含 pandas 程式碼／測試或重現原生問題。

## 有限測試
每個紀錄有不同 ID，時間尺度為半拍（整數座標除二），epoch 為獨立時間命名空間。查詢同 epoch 的 [s,s+d)，保留全部符合的 ID；零符合 UNKNOWN，多個符合 AMBIGUOUS，只有一個符合 UNIQUE。精確起點優先是另外的決策政策，不能替代完整包含集合。

| 合成測試 | 結果 |
|---|---:|
| 48種紀錄的兩筆有序組合 + 8個三筆世界 | 2,312 |
| 每世界45個點查詢，獨立 point-set oracle | 104,040，全過 |
| UNKNOWN / UNIQUE / AMBIGUOUS | 93,465 / 9,583 / 992 |
| 非重疊世界／查詢 | 1,700 / 76,500，無歧義 |
| 缺席 epoch2 的查詢 | 34,680，全 UNKNOWN |
| 精確起點優先而改為唯一 | 420 |
| 僅認起點與完整包含集合不同 | 6,558，其中 5,760 漏判唯一 |
| 假想右端亦包含而改變集合 | 4,477 |
| 假想忽略 epoch 而改變集合 | 20,161 |
| 假想查詢時間向下取整到整拍而改變集合 | 4,322 |
| 兩筆世界交換 ID，逐查詢匹配數量完全相同 | 2,304 |
| 上列實際匹配 ID 改變 | 2,256 |
| 上列交換後每個 ID 的全域匹配總數亦不變 | 576 |
| 576 中實際匹配 ID 仍改變 | 528 世界 / 2,280 查詢 |

例一：A=[−2,0)、B=[−1,0)，查詢 t=−1（全部使用半拍座標），A/B 都包含。精確起點政策選擇 B，但完整集合仍是 {A,B}，不能宣稱原本只有一個候選。

例二：同 epoch 的 A=[−2,−1)、B=[−1,0)。交換標籤後，兩個半拍各有一個候選，A/B 各出現一次；總量和頻率都沒變，但兩筆對應的 ID 全錯。故當資料要交給下一段處理時，身分、順序、epoch 與時間尺度需要獨立保存。

例三：t=−1 不在 [−2,−1)；若錯將右端也納入，或把負的半拍向下取整為 −2，會得到不同匹配。此是獨立模式，非 pandas 日期字串或時間精度的宣稱。

所有計數為凍結的相關合成案例，不是實際 bug 率或效能。真正日期區間、calendar/anchored frequency、timezone、DST、Period keys、重疊索引行為、slice、資料修改、native pandas 全 HOLD。本研究只測正常半開區間數學，不碰原生實作、GPU、244 或外部系統。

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
Compact archive includes own licensed code, source references, frozen contract, aggregate results, and raw-output hashes. Full archive includes every query and every world outcome. Byte-identical replay established on the recorded toolchain, not a cross-platform or native pandas assurance.

Original project: https://github.com/pandas-dev/pandas

Public archive SHA-256: `a79a20d801f44b97afbce61f72058f0e4c134dfb5e01f7e5f28845fd54d87381`

Download [archive.zip](archive.zip).
