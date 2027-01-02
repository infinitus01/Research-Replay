# Execution Context Identity Contract R1
RUN_ID: 20270102_1800_execution_context_identity_contract_r1

## 結論（僅合成帳務）
**同樣的顯示名稱、操作數量、以及最後都回到正確位置，不能證明每一拍實際使用正確的上下文。** 對上下文的回復，也要有相符的進入權限憑證；已存在結果不等於已完成且已合法join。缺少獨立證據時維持HOLD，不能因最後資料看起來合理而補判PASS。

這是自製虛構local CPU帳務驗收模型，無真實系統、遠端目標、漏洞、原生GPU程式、上游執行或攻擊性驗證。

## 原始研究來源與證據層級
- vLLM open PR [#79663](https://github.com/vllm-project/vllm/pull/79663)，凍結佇列記錄base 1833ee21ebe50955bcbb7429901e5992d9b9405e。
- 本輪只讀再次核對 [固定fork source](https://github.com/ZJY0516/vllm/blob/ab170ec956bbf9aa177c1d3ccf4eecfdd6ce6e4e/vllm/utils/multi_stream_utils.py)，commit ab170ec956bbf9aa177c1d3ccf4eecfdd6ce6e4e，blob bf34a1d1d15ee59670f34ef0bfe30bfd1b00c190；文件明確說明與caller有關的restore scope、nonjoining helper的消費前等待義務。
- [固定LICENSE](https://github.com/ZJY0516/vllm/blob/ab170ec956bbf9aa177c1d3ccf4eecfdd6ce6e4e/LICENSE)，blob 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64，Apache-2.0；source SPDX相符。
- PR與fork source同一上游證據族，不是兩個獨立實驗。作者的GB200結果為自述；本案沒有重現、下載或執行上游程式，也沒有複製其實作。本文只使用公開來源連結及自製抽象規則。

## 凍結合成模型
虛構caller A/B有各自的nested scope，範圍名稱皆work。完整上下文 = (caller, device, scope, epoch, display)，A/B的虛構device配置相反。進入憑證保存caller、scope、epoch、原上下文、目標上下文；退出時必須由相同憑證授權回復。A另有一個虛構result receipt，指出origin上下文、epoch、result名稱與payload標記。

A的8個本地操作依序enter outer、enter inner、issue、return inner、work outer、return outer、join、consume；B的5個本地操作enter outer、enter inner、work inner、return inner、return outer。獨立的logical completion在issue後、join前，有4個本地插入位置。全部合併交錯4×C(14,5)=8008。兩種return情境：全部正常return、全部error return並被呼叫者在此 toy 規則中捕捉，皆要求還原後再繼續。13個觀測變體（1真、9已知矛盾、3缺證）；208,208列。

三個刻意弱驗收：
- 名稱與結構：檢查操作合法排序、status、顯示名稱，忽略真實上下文與憑證身分。
- 計數：僅比較(actor, kind)的操作多重集合。
- 最終狀態：僅檢查兩caller最後的base identity與消費count=1。

## 精確結果
每個變體16,016列。逐步真身分驗收：
- PASS 16,016（原本合法的所有路徑）。
- FAIL 144,144（9種已知矛盾）。
- HOLD 48,048（3種未知必要證據）。

|觀測變體|逐步完整|名稱+排序|計數|最後狀態|
|---|---|---|---|---|
|真路徑|PASS|PASS|PASS|PASS|
|中途work上下文同名但錯caller/device|FAIL|PASS|PASS|PASS|
|inner返回後恢復到錯的上下文|FAIL|PASS|PASS|PASS|
|使用錯caller的entry token|FAIL|PASS|PASS|PASS|
|舊epoch entry token|FAIL|PASS|PASS|PASS|
|舊epoch result receipt|FAIL|PASS|PASS|PASS|
|consume排在join之前|FAIL|FAIL|PASS|PASS|
|completion指向錯的origin|FAIL|PASS|PASS|PASS|
|中途上下文unknown|HOLD|HOLD|PASS|PASS|
|join receipt unknown|HOLD|HOLD|PASS|PASS|
|restore token unknown|HOLD|HOLD|PASS|PASS|
|遺漏join|FAIL|FAIL|FAIL|PASS|
|重複consume|FAIL|FAIL|FAIL|FAIL|

弱驗收相對完整驗收的假PASS：
|控制|已知FAIL被判PASS|必要證據HOLD被判PASS|
|---|---:|---:|
|名稱+排序|96,096|0|
|操作計數|112,112|48,048|
|最終狀態|128,128|48,048|

最簡證物：A4預期上下文=A/D1/outer/epoch1/work，卻收到B/D0/outer/epoch1/work；顯示名、所有操作數及兩caller最後回base完全同。故錯身分不能由三個弱指標辨識。另一例仍有一次join、一次consume，卻先consume才join，終態和計數仍同。舊epoch結果即使payload名相同也不能證明當代工作已完成。這些只是已凍結toy資料矛盾，未重現任何真實安全問題。

## 獨立驗收、留存與限制
- 主程式以可變每caller stack與result階段重播。
- 獨立oracle不import主程式；以固定事件前後的不可變身份表及DAG先後位置約束，獨立拓撲枚舉8008，重建208208個候選trace、逐列SHA及判定完全同。名稱、計數與終態控制數字全同。五項tamper（digest、判定、schedule ID、弱判定、把未知receipt升PASS）均被拒絕；另真同名錯上下文與未知error restore反例核對。
- 完整ROWS.csv每列保存schedule ID、返回情境、單突變種類、候選trace SHA與4種判定；SCHEDULES.json保存全部排程；SUMMARY.json保存每變體具體原始事件見證。audit可從固定模型與列索引逐條重建原trace，非只重算統計值。
- 原始solve47.031s，audit24.095s，單CPU。正常及隔離優化乾淨重播結果另列REPLAY.json；重播僅證可重現，獨立固定表oracle才是不同方法核對。
- 權利/私密：只含自製虛構身份、原創程式、合成資料、公開來源連結與blob識別，無真實情境/帳密/使用者記錄。完整原始封存獨立保存；公開包為精簡可重播版本。
- 真實vLLM原生行為、GPU同步、硬體效能、3090吞吐與所有非本模型範圍維持HOLD。

**重播結案：**正常乾淨replay 5/5 bytes完全相同（solve 46.921s、audit 22.105s）；隔離優化python -I -O 5/5 bytes完全相同（solve 47.769s、audit 24.908s）。原始加兩次重播總solve141.721s、audit71.108s，符合各300s預算與3次嘗試。完整audit和所有tamper均重現；未省略原始列或改寫任何已生成結果。最後證據清單見SHA256SUMS。
