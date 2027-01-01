# Expert Residency Decision Value R1 — 自有有限模型

本案例只用 4 個抽象專家、2 個常駐槽、top-2、整數分數與二元專家輸出；不是 Delta、DeepSeek、ReFrame、GPU 或實際推論引擎的重現。輸出與精確路由參照一致稱為「參照決策一致」，不等於外部正確率。成本單位是合成值，不是秒、瓦或焦耳。

## 固定來源（僅讀源，不複製／不執行）
- 原專案： [musicurgy/Delta Inference Engine](https://github.com/musicurgy/delta-inference-engine)，[1.0 Release](https://github.com/musicurgy/delta-inference-engine/releases/tag/1.0)，[固定commit與模型條件](https://github.com/musicurgy/delta-inference-engine/blob/7545e8360fb147438638654d12cef354a36daa05/docs/delta/MODELS.md)，MIT。作者區分帶路由偏移與最精確模式；本次整數偏移只是自有抽象，不能對應其實際數值。
- [ReFrame arXiv v1](https://arxiv.org/html/2612.41967v1)：記憶體借用是方法來源；未搬移作者實驗或程式。

## 46,656 組路由對照（每個 bonus 15,552 組）
|bonus|精確專家集合相同|參照決策一致|少搬但決策錯配|期限 3 內參照決策一致|
|---|---:|---:|---:|---:|
|0|15,552|15,552|0|12,960|
|1|8,992|13,876|1,676|13,364|
|2|4,288|12,544|3,008|12,512|

更大的常駐偏移在期限1下增加有效件數，但期限3的 bonus1 勝 bonus2，期限5 無偏移勝。不能只用速度、搬移次數或平均一致率選擇策略。三個期限皆事前凍結，並非實機時間。

## 512 組借用對照
固定總容量且借一個原本保留給KV的槽，僅對重複存取同一個缺席專家；借用的額外成本含啟用與歸還及每步KV機會成本。269 組降低合成成本，26 平手，217 反增。借用不修改專家輸出，此項與路由偏移獨立，不能解讀成實際ReFrame的平均收益。等式可直接查：n × fetch > fetch + setup_return + n × kv_opportunity 時才有成本收益。

## 重播
Python 3.12.16，純標準庫。Windows/Linux 解壓後在同目錄執行 `python replay.py` 及 `python audit.py`。`EXPECTED_SHA256` 列固定契約與三個輸出之SHA；正確稽核輸出必為 46,656 route、512 borrow。`audit.py` 以逐順位偏好計數及分項事件帳本查每筆，非原生推論驗收。保留啟動器缺失的第一次失敗；換 shell time 後成功，候選程式未改。`-I -O` 應產生一致資料。原生模型、244、GPU、真實效能與新穎性 HOLD。所有合成輸入及程式為本案例自有，不分發上游權重或程式。

[下載重播包](archive.zip) — 7806 bytes，SHA256 `495325c6124372ce2bcbe02f26cc1563ea8d6b4b98d25a438b8376d8d8e07339`。
