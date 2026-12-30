# OpenCV Polyline Cleanup Error Contract R1

上游：[OpenCV](https://github.com/opencv/opencv)；[Issue #32091](https://github.com/opencv/opencv/issues/32091)；[核對的固定版本](https://github.com/opencv/opencv/blob/51dbdba9f5e4e3e5611e8025b24b26debf56d045/modules/geometry/src/approx.cpp#L225-L253)。

原折線簡化後再進行局部刪點，只對保留頂點檢查距離，可能遺失先前被刪除頂點的誤差約束。本案是自撰有理數精確單次刪點模型，不是 OpenCV C++ 原生重現，亦不是完整連續雙向 Hausdorff 距離驗證。

## CPU 結果
12,348 個候選刪點，8,284 個先前合法；局部規則放行4,010個，其中92個破壞原誤差；檢查完整原始跨度規則放行3,918個，違規0。此有限枚舉不能當作真實錯誤發生率。獨立有理數驗證器86,436欄位核對零差。原 issue 距離獨立算術核對：舊 9.56906487055、新15.48066125261，epsilon=10；並非執行原版程式。CPU_SYNTHETIC_PASS，原生 C++/GPU/244 HOLD。

## 重播
Python 3.12，標準函式庫；在新目錄執行 python solve.py，再執行 python audit.py。原始 rows.csv 隨附。python -O 乾淨重播三個輸出逐位元一致。完整 SHA256.txt 驗證原檔。

本研究自撰程式。引用上游來源與 issue；未重散布上游程式碼。

[下載完整 ZIP](./archive.zip) — SHA-256: `d9dc41c48e75e50a0477c2e0f05291403699a1cfa9ee1746a8d802f305712f1a`.
