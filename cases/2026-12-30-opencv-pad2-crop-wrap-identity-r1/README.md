# OpenCV Pad2 R1 | 裁切後的循環填充不能讀回已移除的像素

- 原始專案：[OpenCV](https://github.com/opencv/opencv)
- [PR #32083](https://github.com/opencv/opencv/pull/32083)（核驗時 open/unmerged），[原始 base](https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/modules/dnn/src/layers/pad2_layer.cpp)，[候選 head](https://github.com/dhruvidave348/opencv/blob/87660aede508ace60309fb17fdb605c4eeb569c6/modules/dnn/src/layers/pad2_layer.cpp)。
- 語義：[ONNX Pad](https://onnx.ai/onnx/operators/onnx__Pad.html)，負填充表示移除。上游 Apache 2.0；本包是獨立有限驗算程式，沒有再散佈上游程式碼。
- 作者 Windows x64 23/23 是作者自報，非我們獨立實測。

## 凍結契約與結果
n=1..12，左右 pad 各 -24..24；另四個固定軸配置的 2–5 維 Cartesian products。只對裁切保留非空區間定義真值，空集／超裁 17,792 HOLD，不論輸出形狀是否正。Oracle 以 deque 實際刪除並輪轉；primary 模擬來源索引公式；audit 完整枚舉 Cartesian tuple，不使用 primary 的分解計數。三者共享明示有限 wrap 規格，不是獨立原生 runtime 核驗。

| 項目 | 數值 |
|---|---:|
| 全部標籤 | 30,172 |
| 非空有效 | 12,380 |
| 有效元素 | 1,096,965 |
| 舊公式索引錯誤案例／元素 | 4,468／671,922 |
| 舊公式錯索引但奇偶值整份完全相同 | 830 |
| 舊公式奇偶值錯誤案例／元素 | 3,638／413,902 |
| 新公式與 oracle 不同 | 0 |
| 裁切後保留內部逐軸驗收 | 17,388 |

反例：輸入 index [0,1,2]，before=-2，after=+1。裁切後只剩 index2。正確 [2,2]；舊 [2,0] 回讀已刪除的 index0。若資料值採 [0,1,0]，兩組都輸出 [0,0]，只驗數值與形狀完全看不出錯。這是有限 source-derived 模型的結果，不聲稱原生 OpenCV 已測或 PR 已修正所有模式。效能、真實模型、空軸、其他邊界模式、GPU、244 均 HOLD。

## 重播
解壓 archive.zip 後在檔案目錄執行（Python 3 standard library）：

```sh
python oracle.py
python primary.py
python audit.py
python -O oracle.py
python -O primary.py
python -O audit.py
```

依 FREEZE.sha256 驗契約及 oracle；SHA256SUMS.txt 檢核所有含在 ZIP 的檔案，REPLAY_EXPECTED.sha256 列重建產物雜湊。正常及 -O 重播逐位元相同。Full private 包另保留 oracle.jsonl 與 observations.jsonl。

Public ZIP SHA-256: `73a963f4ab24d46edd4722e0ae248f60c92d5652b8cb3ff411c7fccc58980abb`.
