# FreeCAD TechDraw R1 — rational Bézier weights

🟨✔ 狹義數學模型 PASS；原生 FreeCAD、OCC、Qt、PDF、修正與效能 HOLD。

## 原始來源
- [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD)
- [Issue #35249](https://github.com/FreeCAD/FreeCAD/issues/35249)
- [固定受影響版本 384dc89369ae08e02e62a3e236ad3a9e4de2ae32](https://github.com/FreeCAD/FreeCAD/commit/384dc89369ae08e02e62a3e236ad3a9e4de2ae32)（不是修正提交）
- [Geometry.cpp](https://github.com/FreeCAD/FreeCAD/blob/384dc89369ae08e02e62a3e236ad3a9e4de2ae32/src/Mod/TechDraw/App/Geometry.cpp#L1120-L1168)、[PathBuilder.cpp](https://github.com/FreeCAD/FreeCAD/blob/384dc89369ae08e02e62a3e236ad3a9e4de2ae32/src/Mod/TechDraw/Gui/PathBuilder.cpp#L161-L220)

## 我們的測試與界線
獨立 Python Fraction 模型，2,570 筆取樣、7,710 個不變性、1,957 份逐葉幾何證書。10 組正權重曲線端點相同，不表示形狀一致。以半徑 20 mm 的真四分之一圓為例，忽略權重的二次曲線最大徑向偏差解析值為 1.2132034 mm（6.066%）；同參數取樣偏差 1.4044060 mm 是另一個指標。公差證書 29/30，極端權重於 0.001 mm 的界限 HOLD；2 組非正權重不適用正權凸包證明。正常與 python -O 重播一致，篡改證書兩者均拒絕。上游 issue 自述的 15.6 mm 並非本次原生實測。

## 下載與驗算
[archive.zip](archive.zip)（392,272 bytes）  
SHA-256: `cc677385f7c7ec5dfd102ee6bb10d81430517fdfae6b58adb81ded9f6f8d2197`

解壓至新目錄後，Windows / Linux 都可執行（Python 3，標準庫）：
```
python verify_public.py
python -O verify_public.py
```
驗證公共 SHA256SUMS，暫存還原全部 27 項原始成員並核對原始 manifest；重播候選、獨立 Bernstein 審查、根代理精確解析及故障負對照。另有 REPORT.md、原始 CSV、原始結果及源文件 Git/SHA 收據。原始 ZIP SHA `449ddb34523893db70b06c9358a57351d4c0ec61149229b443774418e28a611e`。本版 3 個重複或近重複原始成員以無損方式還原，並非原 ZIP 容器逐位元複製。上游 LGPL-2.1-or-later C++ 原碼不重新散布，原始授權文字保留；模型為獨立數學程式。未安裝、未啟動 GPU 或 244，未更動上游。
