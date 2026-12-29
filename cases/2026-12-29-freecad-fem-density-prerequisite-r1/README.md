# FreeCAD FEM Density prerequisite R1
原始專案：[FreeCAD](https://github.com/FreeCAD/FreeCAD)，[PR #35334](https://github.com/FreeCAD/FreeCAD/pull/35334)，[固定基準](https://github.com/FreeCAD/FreeCAD/tree/92712e906701c1e152fd486450d09058dad6d4c3)，[候選版本](https://github.com/ZoeWhisper/FreeCAD/commit/f7df90771d078dcd19d989dfeff0859a4e7991aa)。
 
**這是一般工程軟體資料欄位的 CPU 合成邏輯驗收，非原生 FreeCAD 或 CalculiX bench。** 原 PR 作者自報12組 VM before/after、5項聚焦原生測試；本包未複核該 VM。模型只檢查 solver prerequisite 與 writer 所需欄位是否一致，不建立或模擬任何物體、機械、負載或材料。
 
2,688 種標記輸入，獨立 writer 鑑別器判定 1,890 應因缺鍵被阻擋。舊規則 490 組缺鍵仍放行；候選 0 錯放、0 誤擋。移除 rotation flag 判定 350 錯放；移除 transient flag 判定 70 錯放；強制所有情境要求密度則有350 誤擋。只檢第一個材料 756 錯放、1,512 組診斷身分集合不完整（包含錯放）。不代表所有旗標組合為原生 FreeCAD 合法情境。
 
「Density 欄位存在」只意味通過缺鍵 gate，不代表材料資料正確；零、負值、單位維度、空白或未知值均須另行驗證。這五個 presence-only 對照不代表真實 parser 行為。原生、實際單位換算、所有求解器行為、物理與性能均 HOLD。
 
上游 LGPL2.1，本包自寫抽象測試，未複製上游程式。Python stdlib，無網路。解壓後：
```
python replay.py
```
完整包保留逐列原始預期與實際輸出；精簡可重播包從獨立 oracle 再生成並核對兩份輸出雜湊。

[Download replay archive](archive.zip) · 5,105 bytes · SHA-256 `c43649d136096ffe4f4d1d1e4c9d47d26cbc2b7dcce8176ccb5905fbefd7eb05`. Unzip into a clean directory and run `python replay.py`.
