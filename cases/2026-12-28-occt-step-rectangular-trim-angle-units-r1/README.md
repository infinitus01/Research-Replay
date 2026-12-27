# OCCT R1 — STEP rectangular trimmed surface angle units

原始專案：[Open CASCADE Technology](https://github.com/Open-Cascade-SAS/OCCT)；原始問題：[Issue #1965](https://github.com/Open-Cascade-SAS/OCCT/issues/1965)；[固定觀察版本 bac8398664193b20ae1c9d19f9fa7807b725ce0f](https://github.com/Open-Cascade-SAS/OCCT/commit/bac8398664193b20ae1c9d19f9fa7807b725ce0f)。非已接受上游修正。

## CPU 數學驗算 PASS（有限）
1,350 組固定角度與長度因子案例（6種曲面，3模式，3長度因子，5×5區間）。舊 writer 將角度硬編碼為度數，radian/file-factor 模式 0/1 的端點／寬度不符 750 組，degree 模式 2 與平面控制組無錯；改成宣告之角度因素倒數的候選算式為 0 組。90 組球面緯度超界僅診斷欄位；合法緯度子集 1,260 組中舊式 690 組失敗。週期起點相等不等於裁切區間相等：獨立正規化端點，起點等價全部通過，卻有 693 組順序及寬度不符。

## 重播
[下載完整重播 ZIP](archive.zip) — 168,064 bytes，SHA-256 `9a84e1ec2368dc58eedc357dd88d5423cfd47ff65cb07186c47ce765d764c835`。解壓後 `python replay.py` 及 `python -O replay.py`（Python 標準函式庫）；原封存 29 個 manifest 檔案，root 獨立逐列核對 9,450 變體、75,600 欄位數值與 47,250 布林驗收。原始 LGPL 2.1 與 OCCT 特別例外、著作權及原始程式通知保留。This work is based on facilities provided by Open CASCADE Technology, with original source and notices preserved. 原生 OCCT／FreeCAD STEP 匯入匯出、幾何、拓撲、面積、實際版本與效能仍 HOLD；原作者面積報告未重現，不宣稱修正上游或特定產品。無 GPU、無 244 修改。

