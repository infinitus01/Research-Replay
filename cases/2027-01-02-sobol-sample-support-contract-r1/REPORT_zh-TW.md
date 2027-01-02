# Sobol Sample Support Contract R1｜樣本覆蓋、目標分布與敏感度可辨識性
RUN_ID: 20270102_2000_sobol_sample_support_contract_r1

## 結論
**觀測輸出相同，不表示在指定目標分布下的因子敏感度相同。** 在本次固定有限Boolean函數全集中，只要尚有未觀測的輸入組合，便無法唯一確定完整敏感度向量。觀測值全同也不表示真目標分布的輸出變異等於零。就算完整覆蓋全部輸入點，若樣本權重不等於要求的目標分布，直接把樣本統計當目標敏感度仍可能算錯。

這是精確有限集合論／算術反例，不是所有統計估計器的效果定理或漸近不可能證明。

## 原始來源與界線
- SciPy [open enhancement #27549](https://github.com/scipy/scipy/issues/27549)：提出rank/nearest-neighbor等樣本敏感度估計方向；不宣稱已實作或驗證方法。
- [固定原始碼](https://github.com/scipy/scipy/blob/87f610f3ba65c5f13b1816816f8e844846080674/scipy/stats/_sensitivity_analysis.py)，commit 87f610f3ba65c5f13b1816816f8e844846080674，blob 88d660dd4f8c7499f49309f9ac9673d2c1dec22e。只讀核對獨立輸入分布假設；凍結佇列記錄現有設計使用n(d+2)評估。原始程式、issue共源，並非兩個獨立驗證。
- [固定LICENSE](https://github.com/scipy/scipy/blob/87f610f3ba65c5f13b1816816f8e844846080674/LICENSE.txt)，blob 1032aece8a8109d67f238de6865d8b08e750a8c0，BSD三條款只讀核對。
- 沒有執行/複製上游、安裝SciPy、測原生估計器、論文演算法或實體系統。本案只處理自製精確函數及觀測支持集，原生/漸近估計效能HOLD。

## 凍結定義
d=2,3個二元因子，每個樣本格的指定TARGET分布為完整均勻獨立，N=2^d。Boolean函數共2^N張表。非空觀測支持M視為已知，只見到f在M上值；signature=(M, f&M)。所有相同signature的表都是可能世界，沒有隨意給它們真實世界的先驗頻率。

令 C_U=Var(E[Y|X_U])/Var(Y)，C_empty=0。
- 第一階 S_i=C_{i}。
- 總階 T_i=1-C_{其餘因子}。
- Joint closed：各|U|≥2的C_U（包括全集）。
- Pure interaction：P_U=C_U−Σ所有非空真子集P_V（獨立均勻時正交方差分解）；第一階即純單因子。
- Var(Y)=0時比例無定義，所有意圖均UNKNOWN，**不是0**。

每一signature的所有completions都必須檢查；全為有定義且同一數值/向量才IDENTIFIED；不同值AMBIGUOUS；部分常數及部分非定值為UNKNOWN_ZERO_MIX；全部零變異UNKNOWN_ZERO_ONLY。逐向量、逐分量分開，沒有把closed全集的恆1誤作純交互作用。

## 全列結果
|域|函數表|非空支持×函數列|唯一signature群|
|---|---:|---:|---:|
|d=2|16|240|80|
|d=3|256|65,280|6,560|
|合計|272|65,520|6,640|

|支持|d2完整向量|d3完整向量|
|---|---|---|
|完整支持，非定值|14 IDENTIFIED|254 IDENTIFIED|
|完整支持，常數|2 UNKNOWN_ZERO_ONLY|2 UNKNOWN_ZERO_ONLY|
|不完整，觀測值全同|28 UNKNOWN_ZERO_MIX|508 UNKNOWN_ZERO_MIX|
|不完整，觀測值有變|36 AMBIGUOUS|5,796 AMBIGUOUS|

共6,368不完整signature，536混合零變異可能、5,832所有completions有定義但完整向量不唯一。沒有一組不完整觀測能確定完整向量；在這些固定d2/d3 Boolean全集中，每個單因子first、total、每個pure interaction及d3的兩因子closed joint分量亦不唯一。例外只有closed全集C_all：當觀測值確實有變時，已知Y非定值，C_all恆1，因此d2的36組、d3的5,796組可判定這一分量為1。不代表每個成分或交互強度可辨。

## 核心反例
### 同對角樣本，不同目標因子
d2只觀測(0,0)、(1,1)，f=x1與g=x2觀測同為(0,1)：
- f的first/total皆(1,0)，g皆(0,1)；兩者closed全集1、pure interaction0。
- 不論只在該相同support重複看到多少次，都無法用這些資料區分這兩個函數在目標獨立分布下的因子分配。

XOR的first=(0,0)，total=(1,1)，pure pair=1。只看第一階會錯過純交互，不能宣稱兩個因子都不重要。

### 觀測全同不等於真常數
在不完整support看到所有Y=0或所有Y=1，至少有一個真常數completion，同時有非定值completion。故UNKNOWN_ZERO_MIX，即使觀察樣本變異為零也不可將真Sobol值補0。

## 來源分布、樣本分布與目標分布
對全部支持列另算「只在觀測點等權」的conditional first/complement total ratios。這只是不同經驗分布的診斷比例；樣本缺格可造成相關輸入，不可當獨立均勻TARGET的Sobol ANOVA。
部分支持的65,248列：
|狀態|列數|
|---|---:|
|真target零變異UNKNOWN|536|
|target有定義、觀測經驗變異零|12,200|
|兩者有定義但conditional ratios不同|52,360|
|兩者有定義且碰巧相同|152|

完整均勻支持為本目標的充分資料，268非定值全相符、4常數未知。樣本量不等於support coverage，也不能從有限樣本宣稱iid。

另每張函數表均使用兩組完整支撐但不均等權重：
- product權重2^popcount（獨立 Bernoulli 2/3，並非uniform target）：268非定值中258比例不同、10相同。
- 除全1點權重5外皆1（相關經驗分布）：268非定值全部比例不同。不將其conditional ratios冒稱標準獨立輸入Sobol。

例如d2只f(00)=1，其餘0：
|分布|first|total或對應complement ratio|
|---|---|---|
|uniform target|各1/3|各2/3|
|獨立product [1,2,2,4]|各1/4|各3/4|
|相關 [1,1,1,5]|各3/7|各4/7|

即使所有輸入組合均在資料中，權重仍必須與所問目標分布對齊。

## 獨立驗收與封存
主解法以Fraction條件平均之變異、Möbius純交互。獨立稽核不import主解法：
- uniform target用Walsh正交係數 a_U=E[Yχ_U]，Var(Y)=Σ_{U非空}a_U²；first為單因子分率、total為含該因子分率和、closed為子集分率和、pure為對應係數分率。
- 任意權重的經驗conditional比例用總/組內雙點差值的配對方差求出，獨立避免conditional mean程式。
- 272表、65,520支持列、6,640群全部completions、544不均等權重列逐欄精確一致。對角/XOR證物與5個tamper拒絕：混淆對角、zero補0、改signature、權重偷偷標uniform、XOR first/total互換。
- 原solve9.551s、audit7.411s，一CPU。正常及隔離優化重播另列。
- TABLES.csv、SUPPORT_ROWS.csv、GROUPS.csv、WEIGHTS.csv保存最小完整原始輸出，包含每個向量分量的所有可能定義值與UNKNOWN狀態。FROZEN預先固定分母、目標、觀測與判定，沒有以可能completion頻率當真實先驗。

有限模型數學PASS；由不完整support無條件唯一敏感度的主張在此域FAIL；真實估計器、樣本取得假設、一般函數與漸近效能HOLD。全程僅CPU自製程式，未下載或執行上游程式、無GPU/244、無外部寫入/發布；根代理負責後續合法封存。

**重播結案：**正常乾淨重播7/7 bytes全同（solve13.624s/audit10.447s）；隔離優化python -I -O亦7/7 bytes全同（solve10.125s/audit6.702s）。原始加兩次乾淨重播合計solve33.300s、audit24.560s，各三次、單CPU，均在300s上限內。原始完整CSV不省略；manifest及ZIP逐檔SHA另驗。
