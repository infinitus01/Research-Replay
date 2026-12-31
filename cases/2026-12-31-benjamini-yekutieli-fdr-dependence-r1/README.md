# Benjamini–Yekutieli FDR dependence R1

依賴性與錯誤發現率 R1｜2026-12-31
CPU 有限精確模型 PASS｜實際研究中的聯合分布 HOLD

原始論文：Benjamini & Yekutieli (2001), The Control of the False Discovery Rate in Multiple Testing under Dependency, Annals of Statistics 29(4), 1165–1188.
https://doi.org/10.1214/aos/1013699998
作者公開稿：https://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_yekutieli_ANNSTAT2001.pdf
定理 1.2：BH 在正回歸依賴（PRDS）等指定條件下控制 FDR；定理 1.3：對任意依賴使用調和因子 H_m 修正。

問題：每個驗證器各自都有效，整批錯誤率是否也有效？此處特指多重假設檢定，不是無條件保證所有工程驗證器。
FDR = E[V/max(R,1)]，V 為錯誤拒絕數，R 為總拒絕數。全虛無假設時等於至少一次錯誤拒絕的機率。
BH：排序後找最大 i 使 p_(i) <= iq/m。BY：改用 q/H_m，H_m=1+1/2+...+1/m。

自建有限對照：m=2..8，q=0.01,0.05,0.1。固定每一個 p 的邊際：p=j*q/m 時機率 q/m，其餘 p=1；逐點驗證 P(p<=u)<=u。比較獨立、全等、互斥 rank-j 事件（機率 q/j，均勻抽取 j 個 p 設為 j*q/m，其餘1）。三者邊際完全相同，唯聯合分布不同。
m=6、q=5%、H=2.45：
聯合分布          BH FDR        BY FDR
獨立              5%            2327/204800000 (約0.001136%)
全等              5%            1/60 (約1.6667%)
互斥 rank 事件    12.25%        0%
改以 BY 門檻建構新的有效邊際及 rank 事件：BH、BY 均為5%，展示修正界在本模型可達。

rank-j 事件彼此互斥，總錯誤率=sum(q/j)=q*H_m。每個 p 在指定格點的機率=q/j*j/m=q/m；所以邊際校準正確仍不能單獨保證原 BH 門檻。BY 在原 rank 對照中不拒絕；這不表示所有情況 BY 都是零。
CPU：21組、84列結果、105444次計數直方圖、4188次小型逐項笛卡兒核查、6348次離散事件評分；獨立解析公式核查及重播另附。
應用：多模型掃描、挑最顯著真值候選、實驗多終點或從大量假說挑結果；先釐清聯合依賴與檢定家族，再訂校正。不能用 BY 救回本身無效的 p 值、事後任意選擇族群或直接推論實際驗證器風險。非全虛無情況 FDR 不等於至少一次錯誤率。
證據邊界：有限模型及指定分布精確 PASS；論文一般定理引用，並非重新證明；實際資料的依賴結構、有效 p 值、對實際研究適用性 HOLD。

## Replay
Extract archive.zip; run `python replay.py` and `python audit.py`. SHA-256: `c04cf2b43e21ed8f1a113c96c0d57b6f4c05319588b3eede12b97619cfeeae95`. Clean extraction normal and `python -I -O` matched all manifest files.
