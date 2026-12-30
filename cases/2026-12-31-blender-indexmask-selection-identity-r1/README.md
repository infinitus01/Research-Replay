# Blender IndexMask selection identity R1
PASS_CPU_FINITE_SET_ONLY — native Blender HOLD.

Source: [official Blender commit](https://github.com/blender/blender/commit/b7eecff4f6e3cec86c355b08c2606477440f3d35), parent 2aec469796e6a40391770ad864a94ff05f71820a. [IndexMask header](https://github.com/blender/blender/blob/b7eecff4f6e3cec86c355b08c2606477440f3d35/source/blender/blenlib/BLI_index_mask.hh), L42–52, L231–250 records segment size 16384 and set/universe forms. Source license GPL-2.0-or-later, [COPYING](https://github.com/blender/blender/blob/b7eecff4f6e3cec86c355b08c2606477440f3d35/COPYING). This archive contains independent finite mathematical checks, no Blender source or test code. Refer to contract.json for verified blob hashes. Commit author reported before/after 12514 / 364 thousand single-thread CPU cycles for random 50% of one million booleans including a previous commit's boolean conversion; empty from_bits 27→32. These are upstream observations, not our measurements.

## 結果（繁中）
選擇的數量、總和或位元位置正確，不一定代表原始物件身分正確。定義給定全集 U、勾選集合 B：正選 P=B∩U、反選 N=U−B，必須有序、互斥且合併恰為 U。保持 offset 與分片後的全域 ID。

| 項目 | 有限測試結果 |
|---|---:|
| 8 bit，全 256×256×6 offsets | 393,216 |
| 小格 split 執行（2組） | 786,432 |
| 小格正選／反選 ID 數 | 各 786,432 |
| 假設反選整段（忽略稀疏 U） | 353,850 設定錯 |
| 忽略全域 offset | 294,875 設定錯 |
| 63/64/65、16383/16384/16385 格點 | 360 設定 |
| 上列 4 種 split | 1,440 |
| 大格正選、反選 ID | 956,360 / 944,280 |
| 獨立 oracle 核對的小格 exact list 或大格完整序列 SHA 收據所涵蓋之 ID | 10,748,288 |
| 候選 split 有序唯一、互斥、聯集及分片不變性 | 全通過 |

大格涵蓋 4 offset、5 種遮罩、3 種全集；所有合法分片邊界先裁至長度內。大格候選各 split 之實際全域 ID 列表在執行時完整比對，再儲存由該列表直接算出的 SHA-256。有獨立 direct-set oracle 重建全序列與核對收據；不能把大格 SHA 核對冒稱原始列表逐值外部核對。小格每一列完整輸出 ID 清單。

反例：正解 {0,3} 與錯誤 {1,2}，數目皆 2，總和皆 3。這證明數目與總和不足以驗收逐點身份。

單純抽象 group 計數：大格未分片共 2,960,640 個位置，370,200 個八格或較短尾段群組。它不是 CPU 指令數、實際速度或記憶體效益，因為 toy 仍須讀取每一個 bit，並輸出每個 ID。本試驗未執行原生 Blender、未評估執行緒競爭、SIMD、實際時間或硬體。原生 HOLD。

## Replay
Python 3.12.16, standard library only. Use an empty output directory.
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -I -O experiment.py --out replay_o
python3 -I -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
The compact archive contains the frozen contract, self-authored scripts, summaries, and full-output hashes. The full archive additionally includes all raw row outputs. Exact hash replay is recorded for this toolchain only. No upstream reproduction or physical claims.
