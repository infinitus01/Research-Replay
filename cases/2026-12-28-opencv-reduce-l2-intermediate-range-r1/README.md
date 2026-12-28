# OpenCV REDUCE_L2 中間範圍 R1

原專案：[OpenCV](https://github.com/opencv/opencv)；[原始 issue #32021](https://github.com/opencv/opencv/issues/32021)；[固定 commit](https://github.com/opencv/opencv/commit/16f4c7aef1524cb38dd9cfea8b82167116d648d0)。Apache-2.0，原版權與來源檔保存於封存內。這是獨立 source-derived scalar CPU model，不是上游已合併修復或原生 OpenCV 執行。

3072 組 FP32/BF16 固定輸入、四個額外控制：FP32 平方及累加有 1554 個門檻失敗（1312 假 Inf、192 假零、50 有限超差）；另128個真溢位不算錯。只有 Inf/0 才重算仍錯50；FP64 先乘再累加並最後窄化，3072/3072 與獨立正確捨入位元完全一致。結果以整數平方中點比較 oracle 逐案驗證，正常與最佳化模式完整重播。SIMD/ONNX/原生 dispatch/GPU/效能均 HOLD。

[下載完整驗算包 archive.zip](archive.zip)，74,738 bytes，SHA-256 `ac705ea21501bc08acf71f22d39f131bae9288ff99c475c371b24890f1fff793`。解壓至新空目錄後執行 Linux `python3 -B replay.py` 或 Windows `py -3 replay.py`；將檢查兩層雜湊、重播 normal/-O，並比對全部資料。
