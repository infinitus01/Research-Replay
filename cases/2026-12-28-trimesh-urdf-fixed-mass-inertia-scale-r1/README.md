# Trimesh URDF fixed-mass inertia scaling R1
原始專案：[Trimesh / Michael Dawson-Haggerty](https://github.com/mikedh/trimesh)；[PR #2823](https://github.com/mikedh/trimesh/pull/2823)；[舊版](https://github.com/mikedh/trimesh/commit/87548dfe8c31cc4d084ebb75873c43290f2bddf4)；[候選版](https://github.com/abdumutalipabay0/trimesh/commit/d63d64aa778aec315fb55420b297eaba9a62b731)。
原始檔與 MIT 完整授權保存於 primary.zip/source；原始碼僅唯讀。此案是 CPU source-derived 數學與格式行為測試，不是 Trimesh 原生匯出的全程實測。

固定質量與質心原點、均勻正尺度 s：慣量 I' = s² I。固定密度是另一物理合同，mass'=s³ mass、I'=s⁵ I；不可混用。
1,944 個中心長方體，六個慣量字段共11,664；舊方法錯1,620列、5,400字段，候選0。只縮對角、保留舊非對角錯540列，非對角反號錯648列。候選 XML 格式最大相對誤差1/304（0.329%，低於固定0.5%門檻），質量、幾何尺度、SPD、trace均通過。作者100→0.1縮放示例的舊慣量在忽略格式時大100萬倍；非功能/碰撞模擬結果。
Primary以解析慣量公式；root獨立採27個帶權三維點積分，精確Fraction對照全部1,944案例及每項raw。
完整native Trimesh/convex decomposition、多piece、質心框架 #2775、真正 URDF simulator、非均勻與非正尺度、效能 HOLD。未在244/GPU或上游做修改。

## Windows / Linux 重播
解壓後執行 python replay.py（Python 3.10+ 標準庫，無網路）。檢驗兩層 SHA-256、正常/-O primary 和 root oracle 與原始輸出逐位元組一致，再核全部欄位。primary 原封存不改。

## 下載及校驗
[archive.zip](archive.zip)（220,388 bytes）
SHA-256: `dfc133c103f5d0cfd4ecff7675af3083438313cf5c954f6c8e2f63158868a134`
