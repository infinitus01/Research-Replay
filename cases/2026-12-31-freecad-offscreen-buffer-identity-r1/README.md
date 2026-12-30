# FreeCAD offscreen buffer identity R1
PASS_CPU_VALID_GENERATED_PNG_ONLY — native FreeCAD/Qt HOLD.

上游：[FreeCAD PR #28286](https://github.com/FreeCAD/FreeCAD/pull/28286)，已合併 [4a065298af82f63456dbfd7412324dc56490687e](https://github.com/FreeCAD/FreeCAD/commit/4a065298af82f63456dbfd7412324dc56490687e)。[SoQtOffscreenRendererPy.cpp](https://github.com/FreeCAD/FreeCAD/blob/4a065298af82f63456dbfd7412324dc56490687e/src/Gui/SoQtOffscreenRendererPy.cpp) L172–193 透過 QBuffer/QByteArray 儲存 QImage 的編碼輸出，再回傳 Python bytes，並非裸 framebuffer。此源碼描述不能推出零拷貝、效能或記憶體用量。[原作者測試](https://github.com/FreeCAD/FreeCAD/blob/4a065298af82f63456dbfd7412324dc56490687e/src/Mod/Test/TestOffscreenRenderer.py) L37–92 涵蓋 bytes、PNG/BMP/JPEG 簽章、quality、例外、重複及 PNG 檔案內容；本次未執行。上游 LGPL-2.1-or-later，[LICENSE](https://github.com/FreeCAD/FreeCAD/blob/4a065298af82f63456dbfd7412324dc56490687e/LICENSE)。合約內固定來源 blob。封存只含獨立自製數學與正常有效圖像測試，不含上游程式碼或重現上游問題。

## 有限 CPU 驗收
六種小型非方形尺寸、五種非對稱／重複／透明／不透明色樣、七種正常有效圖像表示、四種 PNG 編碼方式。全部圖像由自寫標準庫程式生成，並由分離的 PNG 子集解碼器與解析座標/顏色公式核對。只解碼自己產出的正常有效 PNG，未處理其他來源。

| 內容 | 結果 |
|---|---:|
| PNG 組合 / 圖像變體 | 840 / 210 |
| 獨立 decoded RGBA byte checks | 51,520，零不符 |
| 同圖不同編碼配對 | 1,260 |
| 解碼像素相同、編碼 bytes 不同 | 1,166 |
| 解碼像素相同、編碼 bytes 也相同 | 94 |
| 變體與原圖比較，像素相同 / 不同 | 66 / 144 |
| 黑背景合成相同但 RGBA 不同 | 30 |
| 外部合成來源收據相同 bytes、不同 scene/camera/revision | 120 / 120 |
| 逐列 RGBA 內容大小總計 | 51,520 bytes |
| 編碼結果大小總計 | 113,642 bytes |

兩個具體例子：
- 2×3 圖案四種 PNG 的長度 95、93、105、134 bytes，四個 bytes SHA-256 都不同，解碼後形狀及每一像素卻完全相同。
- 透明像素 (17,71,203,0) 若將隱藏 RGB 清為 (0,0,0,0)，黑底上的合成結果相同，原 RGBA 資料不同。若後續要重新著色、操作 alpha、保存原始素材，兩者不一定可互換。

來源身份的 120 組只是外部聲明收據的確切數學反例：相同圖檔 bytes 可以和不同 scene/camera/revision 標籤配對。它不是 120 次真實 FreeCAD 渲染，不能僅憑相同影像確認物理來源；需要來源綁定的外部權威證據。位元、解碼影像、特定顯示操作下的視覺結果，以及來源身份應分開驗收。數值與編碼大小亦只代表本次小型合成圖案，不是測得 RAM、拷貝次數、延遲、壓縮效能或原生行為。

原生 FreeCAD、Qt、JPEG/BMP、色彩管理、其他 PNG 格式、3D場景和相機校準、硬體、零拷貝及效能皆 HOLD。正常有效 PNG 子集以 RGBA8、filter0、無 interlace、zlib IDAT；未執行上游程式或任意圖像測試。

## Replay
Python 3.12.16 standard library only.
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -I -O experiment.py --out replay_o
python3 -I -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact archive includes contract, independently authored code, summaries and raw-output hash; full archive additionally includes every raw row, including the entire generated PNG encoded bytes in hex. Exact output hash replay is on the recorded toolchain, not universally guaranteed across zlib versions or platforms.
