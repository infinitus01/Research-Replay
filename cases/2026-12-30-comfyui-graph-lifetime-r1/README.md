# ComfyUI Temporary Graph Lifetime R1｜CPU 合成驗收
原始專案 [ComfyUI](https://github.com/Comfy-Org/ComfyUI)，[Issue #18754](https://github.com/Comfy-Org/ComfyUI/issues/18754)，[固定源碼版本](https://github.com/Comfy-Org/ComfyUI/commit/b1236404b5548be324833da7504bf4152eface82)。來源 GPL3，僅閱讀和引用；本包自撰有限小物件圖，不含上游程式或作者測試程式。

原始碼的結構顯示快取有提示圖/鍵及子快取的生命週期，提示圖的執行期定義又可能含物件引用。區分「資料有用」與「任何強引用存在」；報告者回報弱引用存活，本輪不執行真實 ComfyUI、Torch 或上游重現器。

## 獨立實驗
九個二元條件 512 個標籤世界，各三臂，1,536 次 CPython 真實物件/weakref 和 GC 小型測試。部分條件組合語義冗餘，非獨立樣本與錯誤率。

|條件|非必要暫存存活|必要的原物件丟失|已完成快取結果丟失|需要的輕量元資料缺失|
|---|---:|---:|---:|---:|
|保留舊綁定|60|0|0|96|
|刪除整個舊快取|0|32|256|256|
|分離元資料與暫存物件|0|0|0|0|

同時仍有416個案例必須保留原物件（輸出別名、等待中的讀者或另一個活躍提示持有）。不能簡單以 GC 清除數量或記憶體下降判定正確。第三臂僅在人工定義的所有必要引用皆被顯式捕獲時成立，沒有證明原生依賴集合完整；元資料缺失欄包含合成要求在下一次綁定之後仍能查原歷史，不是聲稱原生有相同義務。

獨立閉式 oracle 逐列與實際 GC/weakref 結果一致，正常及 -O 乾淨重播三份輸出逐位元相同。每個暫存 buffer 8KiB 是合成資料；weakref 消失不等同 process RSS、VRAM 或物理記憶體立即釋放。原生/GPU/244/HOLD。

重播：Python3.12 標準函式庫，新目錄依次 python oracle.py, python probe.py, python audit.py。SHA256SUMS.txt 用於封存核對，oracle 先行凍結。

[下載完整 ZIP](./archive.zip) — SHA-256 `104a88f99e714349619af239c4ec9078c28fe260e3614644e857581aaab2d4f4`.
