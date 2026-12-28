# NVIDIA Warp scaled BSR transpose R1

原始專案：[NVIDIA Warp](https://github.com/NVIDIA/warp) · [issue #2686](https://github.com/NVIDIA/warp/issues/2686) · [PR #2700](https://github.com/NVIDIA/warp/pull/2700)（核對時尚未合併）。
固定 [base 39433fa](https://github.com/NVIDIA/warp/commit/39433fae3470d30b0de570652ebedbf2595583b2) 與 [proposed f4a79fd](https://github.com/Vedant2005goyal/warp/commit/f4a79fd8e1eaf3953e9ffefed682aec40818504c)。來源檔及 Apache 2.0 授權保留於ZIP。

## 合成 CPU 來源衍生驗收

固定 64 個結構 × 5 區塊類型 × 2 精度 × 6 縮放 × 3 表達方式 = 11,520 組。

| 變體 | 與候選目標有差異 |
|---|---:|
| 原介面 | 3,072（missing_values） |
| 候選介面 | 0 |
| 跳過縮放 | 6,300 |
| 縮放重複 | 5,040 |
| 只轉置區塊格 | 5,670 |
| 強制 FP32 元資料 | 5,760（數值仍相等） |

成功的 8,448 組舊結果亦與參考吻合。新增修正是介面配置，而不是重新發明數值轉置。獨立 dense-index 核對 1,474,560 個數值位置、六變體及元資料（排除無結果的舊例）。原作者聲稱 CPU/CUDA 測試通過，並非本輪實測。原生 Warp/CUDA、typed 1×1 可達性、梯度、剪枝、實際浮點誤差及效能 HOLD。

## 證明給我看

[下載 ZIP](archive.zip)（129,157 bytes）。SHA-256 `d323c2fb4216f0ec0181c77e988f5d9feb2f642a3923bf44c3e3dee5afed36cd`。

解壓執行 `python replay.py`（Windows `py -3 replay.py`）。標準 Python，無額外套件；重新生成完整 14 MB raw 結果與獨立 oracle，核對原始 13 項註冊 SHA、外層 19 項雜湊、正常及 -O 重播。兩個大原始輸出未直接包入，重播可精確生成原 SHA；完整原始記錄另保留。未執行上游程式或 GPU。

原 raw results.jsonl SHA-256 `aebcf56fee244c5692e294482010727b19d9f4e200300525dc43518f9583caf6`。完整主測封存 SHA-256 `e0c1ab4427d71b0d9e19c2db545e26dae7b9b4aa9223c905146a71b11cfeb809`（本公開包為精簡重播版，非同一 ZIP）。
