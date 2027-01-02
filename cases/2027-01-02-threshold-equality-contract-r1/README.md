# Threshold Equality Contract R1｜門檻等值與資料身分
2027-01-02。合成 CPU 驗收，非 ONNX 或 ONNX Runtime 原生重現。

## 問題與來源
- [原始專案 ONNX](https://github.com/onnx/onnx)
- [原始 issue #9290](https://github.com/onnx/onnx/issues/9290)：作者指出描述與實作對 score_threshold 等值的處理可能不一致，仍待維護者定義。
- [固定 v1.24.0 參考程式](https://github.com/onnx/onnx/blob/1cdc48478a72bc507b0a1efce4188383ce28b22e/onnx/reference/ops/op_non_max_suppression.py#L229-L235)；[官方操作文件](https://onnx.ai/onnx/operators/onnx__NonMaxSuppression.html)。文件語意表示低於門檻移除，參考程式以嚴格大於篩選；IoU 的等值規則與 score 門檻不同。本輪不裁決上游應採何種政策，不執行 NMS、原生模型或第三方程式。

## 凍結條件
分數為 0..100 整數，實際分數除以100；門檻40、50、60；開區間 > 與閉區間 >= 分開驗收。量化至10的倍數，最近值、正中取偶。保留原始 ID 和順序，不做排序、IoU、實際模型輸出或安全判定。
若政策缺失，原始值剛好等於門檻 HOLD；只有量化值時，檢查原始值所有可能的整數前像；若它們的接受行為不同則 HOLD。

## 結果
- 606 個逐筆條件：閉區間量化後誤收14/303；開區間量化後誤拒14/303；兩種分別31/303 HOLD，其餘無錯誤決定。未知政策在正好等值處各3組 HOLD。
- 2,058 組三件標識樣本，量化後直接套原門檻的 ID 集合與原始決定不同 1,126 組；至少一筆 HOLD 1,898組。這是刻意聚焦門檻的壓力測試，非真實分布錯誤率。
- 以量化三元組、門檻、政策及原始接受件數分組，共324群，48群（780個樣本）至少有兩種不同接受 ID 集合。
- 門檻0.50，A/B/C = (0.49,0.51,0.44) 或 (0.51,0.49,0.44)，同樣量化成 (0.5,0.5,0.4)，原始接受1件；第一組 B、第二組 A。只驗數量不能回復 ID。
- 獨立算術參考（Decimal round-half-even、完整整數前像、關係真值表）606+2058逐筆一致，四項竄改全拒。單一 Python 環境，不聲稱獨立模型或跨硬體。
- 本輪 PASS：有限模型、精確參考與資料身分；FAIL：只用量化門檻或件數當充分驗收；HOLD：原生 ONNX、效能、真模型泛化與上游最後政策。

## 重播
Python 3.12.16，僅標準函式庫，單程序 CPU。首次 solve 約0.115秒，verify 約0.472秒。下載解開 archive.zip 後，在目錄執行 `python solve.py`、`python audit.py`；以 `SHA256SUMS` 比對原始檔與結果。Linux 可用 `sha256sum -c SHA256SUMS`，Windows 以 Get-FileHash SHA256 驗各檔。
本包為本輪自製有限模型、數據及驗收程式，未重散布上游程式或模型。原始 ONNX 為 Apache-2.0；上游文件只附來源連結，適用其各自條款。本案例可公開查閱、重播，無額外第三方權利宣稱。
