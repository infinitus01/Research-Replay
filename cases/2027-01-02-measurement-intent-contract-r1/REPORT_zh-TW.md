# Measurement Intent Contract R1｜圓形量測意圖、版本與單位驗收
RUN_ID: 20270102_1900_measurement_intent_contract_r1

## 結論
**量測數字一樣，不代表量到同一個東西。** 圓心距、兩圓周最短距、圓心到外緣、沿中心方向的有向淨距、以及嚴格外部分離的clearance，必須分開。就算單位換算後物理值完全正確，也不能代替端點身分、模式、幾何版本和要求的輸出語義。

本案是自製有限精確算術與量測憑證契約；不是FreeCAD原生重現、新功能已可用、實際表面距離、裝配公差或加工驗證。

## 原始來源
- [FreeCAD PR #31149](https://github.com/FreeCAD/FreeCAD/pull/31149)：凍結佇列記錄 closed UNMERGED，非可用版本的功能證明。
- [固定fork來源](https://github.com/Krrish777/FreeCAD/blob/143babe2fb56632c25925f380a75d53f72602e74/src/Mod/Measure/App/MeasureDistance.cpp)，commit 143babe2fb56632c25925f380a75d53f72602e74，blob 396c5fc3044e52ec38ce2141765612212329cd9c。本次唯讀核對，提案包含端點量測snap及不適用時warning/fallback語義。
- [同revision LICENSE](https://github.com/Krrish777/FreeCAD/blob/143babe2fb56632c25925f380a75d53f72602e74/LICENSE)，blob bc0390e98c98f2ad3ab7decdb82b4d57d7f850d4，LGPL 2.1已核對。
- 公開PR與固定fork屬同一上游來源族；未複製或執行上游程式，也不以本合成結果指控上游缺陷。原始程式、資料與報告皆獨立創作。

## 幾何與意圖凍結
同一平面圓周（不是實心圓盤），中心距 d≥0、r1,r2>0。以中心1到中心2方向為軸，僅當d>0方向才存在。

|意圖|定義|
|---|---|
|CENTER 圓心到圓心|d|
|RIM_MIN 圓周最短無向距|max(0, d-r1-r2, abs(r1-r2)-d)|
|CENTER1_RIM2|abs(d-r2)|
|RIM1_CENTER2|abs(d-r1)|
|AXIAL_NET 有向軸淨距|d-r1-r2，僅d>0；負值是軸投影，不是最短距或物理穿透深度|
|EXTERNAL_CLEARANCE 嚴格外分離|僅d>r1+r2時為d-r1-r2；外切0屬另定義邊界，不自動納入此嚴格模式|

例如 d=1 mm、r1=3 mm、r2=1 mm（內含不交）：
- 圓心距=1 mm；圓周最小距=1 mm，**完全同值而意圖不同**。
- CENTER1_RIM2=0，RIM1_CENTER2=2 mm。
- 有向淨距=-3 mm，並非真實穿透；外分離clearance不適用。

若 d=2,r1=2,r2=1，圓周相交，最短距=0但|d-r1-r2|=1；不能拿外部分離公式的絕對值代表圓周距。

## 精確枚舉
物理d=0…8每0.5 mm，r1,r2∈{0.5,1,1.5,2,3}mm，共425對；所有幾何另用mm或cm等價編碼，獨立選要求輸出mm/cm，6種模式。共10,200請求，9,360定義、840已知不適用（100個d=0無方向、740個非嚴格外分離）。另62個明確非法/缺證預檢：FAIL37、UNKNOWN25。

|物理拓撲|425對之數量|
|---|---:|
|外分離|240|
|外切|25|
|相交|87|
|內切|20|
|內含|48|
|完全重合|5|

以|d-r1-r2|當圓周距離在160/425對出錯，涵蓋5重合、48內含、87相交、20內切；只有外分離或外切數值與正確圓周距相同。有效有向軸淨距負值135對（87相交、20內切、28非同心內含），同心時方向未定，即使代數d-r1-r2可算也不可當作已定義方向。

371/425幾何有不同有效模式同值；即使排除外分離下RIM_MIN、AXIAL_NET、EXTERNAL_CLEARANCE三者原本同值，仍179/425幾何含跨不同語義等值。這是固定有限域結果，不是實務CAD百分比。

## 憑證判定（獨立測數字與真正意圖）
模型要求精確geometry ID、revision、shape、兩個有序endpoint ID、mode、input unit、output unit與Fraction scalar。當前revision v2；舊v1可有完全同尺寸。已知矛盾FAIL、必要證據缺失UNKNOWN，不能以中心距fallback補判。要求輸出單位必須匹配；若不同單位等值且使用者允許轉換，須另定授權策略，本案不默許。

18種receipt變體×9,360可定義請求+840個已知不適用fallback，共169,320列：
- PASS 9,360（真且完整）
- FAIL 94,440（已知不一致或不適用fallback）
- UNKNOWN 65,520（缺必要證據）

|選定錯誤變體|樣本|裸數值仍相同|換成物理值後仍相同|
|---|---:|---:|---:|
|換錯但同樣適用的模式|9360|1504|1504|
|交換有序endpoint|9360|6704|6704|
|stale geometry revision（同尺寸）|9360|9360|9360|
|不同geometry ID（同尺寸）|9360|9360|9360|
|輸入單位錯標、裸輸入不轉換|9360|948|948|
|輸出單位錯標、保留數字|9360|9360|948|
|輸出換單位且物理量完全相同、未遵指定輸出單位|9360|948|9360|
|非法mode但保留數字|9360|9360|9360|
|錯shape但保留數字|9360|9360|9360|

裸數值比較對56,904已知FAIL及56,160 UNKNOWN出現假PASS；有單位轉換的物理量比較仍對56,904已知FAIL及46,800 UNKNOWN假PASS（不是同一批錯誤；最重要不同是兩類輸出單位對照）。未知value不能補猜；未知output unit時物理量比較也不能PASS。840個不適用請求中心距fallback皆FAIL，兩數值弱控制無可比基準而UNKNOWN，不強行計入假PASS。

另62預檢包含負距離、非正半徑、錯shape/平面、缺選擇/半徑/單位/mode等。預檢只識別已知欄位錯誤或必要欄位缺失；完整幾何的模式適用性在後續請求層判斷，避免用未確認輸入做幾何結論。

## 獨立精確稽核
主程式使用直接公式。獨立程式從圈1各點對圈2中心的radial distance連續區間[abs(d-r1),d+r1]求到r2之區間距，獨立確定RIM_MIN。拓撲以圓方程相減所得intersection x與y²符號核對；有向量則以軸端點位置差。全程只用有理數，不運用浮點容差。

- 10,200 geometry rows、169,320 receipts、62 preflight全逐欄吻合，9,360單位轉換與850對稱核對PASS。
- 5個tamper promotion（wrong mode、stale、unknown mode、unknown output unit、fallback）皆拒絕；物理值/裸值語義的獨立對照通過。
- solve 6.929s、audit 6.831s，實際一CPU thread。乾淨正常及隔離優化重播結果另列。
- CSV保存最小完整原始資料（全部請求及觀測欄位、判定），FROZEN預先固定分母、幾何/單位/模式/版本規則。所有產物皆合成ID與公開引用，無使用者私有資料、上游實作或外部程式。
- 真實FreeCAD、DXF/STEP/FCStd、實際CAD端點選取、曲面最短距離、混合曲線、製造公差、散熱或其他物理結果HOLD。僅將有限原創模型數學及憑證試算標PASS。

**重播結案：**正常乾淨環境6/6 bytes全同，solve8.519s/audit8.615s；隔離優化python -I -O亦6/6全同，solve6.046s/audit8.230s。原始加兩次重播總solve21.494s、audit23.676s，均在300s內，各三次執行；所有原始CSV與獨立稽核保留。完整SHA256SUMS及ZIP逐檔驗證。
