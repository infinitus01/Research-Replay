# Phonopy QHA — tabulated electronic free-energy derivative R1

原始專案：Phonopy — https://github.com/phonopy/phonopy
原始 PR： https://github.com/phonopy/phonopy/pull/1212 （2026-12-28 merged）
固定基線： https://github.com/phonopy/phonopy/tree/5d36f6fcb1450d265e94ee94552617c59a99c310
固定合併版本： https://github.com/phonopy/phonopy/tree/3227761060e38eb870043cf789adcc402325d226
原碼與 BSD-3-Clause notice 保留在 primary.zip/source。此案例僅以合成資料實作原碼公式，非原生 Phonopy/QHA、HDF5、DFT 或效能驗收。舊版沒有此 helper。

固定 162 個表格、5 點×2 欄=1620 cells，另 10 個原作者平方函數測例。S=-F'，Cv=-T F''；以非等距三點局部二次插值為獨立參考（精確有理數）。f64 與 f32 F儲存、再升 f64 計算（T 均 f64）分別對已儲存二進位值的精確有理數參考算術驗收，容差 max(1e-12,1e-10*abs(ref))。三個欄位各1620/1620通過。這不代表對原函數解析真值的精度。

- 理想有理數的三點公式與解析真值差異：S 810、Cv 702、F'' 756。T=0 共54格可隱藏曲率差異。零、線性、二次函數精確。
- 錯用均勻網格：900格至少一欄異常；S900/Cv840/F''900。端點複製432格至少一欄異常；曲率本來就採鄰近三點並不改變；S/Cv各432。錯用體積軸為2欄，應拒絕（合同判定非原生測試）。
- F32 原始 F 表格造成12格解析 Cv>0但數值 Cv<0。最大相對差4.1044，鍵[0,2,2,2,1,1]、T=100.01、g=3e-6，二次函數真值+0.00030003，F32儲存後實際-0.000931415702609074。是資料量化再求二階導數的限制，不是 Phonopy PR 公式 bug。
- F64/F32 解析 Cv 診斷容差失敗 716/1047 格；非客觀物理驗收門檻。
- 原作者的完整 QHA、真實材料與物理可靠性仍 HOLD。未使用 GPU／下載模型／修改上游。

主包 SHA256 e8cab6476ed881b9b8d755add4c8229a9f199566c9bdd50ad7c23dbf21fe58b7。
重播：解壓此 ZIP，在同資料夾執行 `python replay.py`；使用既有 Python 與 NumPy 2.3.5（不安裝依賴或啟動原生 Phonopy）。正常/-O 模式重新生成每列、校驗內外清單、來源 Git blob、獨立 Lagrange 多項式、控制及統計。


[下載完整可重播 ZIP](archive.zip)

SHA-256: `fb5b76ccdcae5aa073dd9f6bbae8f2c0abc82d04b25b2ea7719c07a8ec509a73` (520,746 bytes).
