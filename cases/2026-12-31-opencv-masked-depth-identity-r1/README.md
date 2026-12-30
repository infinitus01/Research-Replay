# Masked depth point identity R1 — independent finite geometry
PASS_CPU_FINITE_GEOMETRY_ONLY · native OpenCV HOLD

Upstream: [OpenCV open PR #32137](https://github.com/opencv/opencv/pull/32137), base 1f6d728c70116fd181857fcab515979436826a22, proposed candidate e593dab8a316b54d65af72a8568b5ec17e18c4a0. Upstream Apache-2.0 LICENSE blob d645695673349e3947e8e5ae42332d0ac3164cd7 at both revisions. This archive contains our own independent mathematical model, not copied upstream code or a native failure reproducer.

[Base depth_to_3d.cpp](https://github.com/opencv/opencv/blob/1f6d728c70116fd181857fcab515979436826a22/modules/ptcloud/src/depth_to_3d.cpp) L263–279 accepts CV_64FC1 at API boundary; the old masked helper L95–115 contains an assertion limited to CV_32F. [Proposed CPP](https://github.com/pbkx/opencv/blob/e593dab8a316b54d65af72a8568b5ec17e18c4a0/modules/ptcloud/src/depth_to_3d.cpp) L97–129 and L265–284 dispatch according to converted K precision; [proposed HPP](https://github.com/pbkx/opencv/blob/e593dab8a316b54d65af72a8568b5ec17e18c4a0/modules/ptcloud/src/depth_to_3d.hpp) L47–90 templates selected depth storage. Author reports a double-mask test and benchmark update; we did not run either. See contract.json for fixed blobs.

## 繁中摘要
深度圖的每個格點代表一條視線。把深度投影為三維座標時，除了深度值本身，還要保留原像素身分與攝影機內參精度。以 2×3 格點、64 種二元遮罩、8 組深度、4 組內參及兩種內參輸入精度作為凍結模型。

| 有限驗收 | 結果 |
|---|---:|
| 全設定 | 4,096 |
| 選中點位（含重複母設定） | 12,288 |
| 獨立精確有理數座標驗算 | 236,928 |
| 最大座標絕對差 | 5.88037e−13 |
| 選點重排錯誤／原始 Z 位元差 | 0 / 0 |
| Z 降至 f32 再回升，位元差 | 5,888 點 |
| Z 降精度導致至少一座標越模型公差 | 4,864 點 |
| 有相同深度格點可互換 | 1,136 設定 |
| 互換後深度序列及無序完整點集合皆相同 | 1,136 |
| 依位置標籤及有序 XYZ 驗收拒絕 | 1,136 |
| K f32/f64 內參配對 | 2,048 |
| K 內參降精度造成座標越模型公差 | 2,976 點 / 1,004 設定 |
| K 降精度造成 Z 位元差 | 0 |

兩個格點 (0,0) 和 (1,0) 都是 Z=7，正確點為 (0,0,7)、(7,0,7)，互換仍保有相同深度序列及完整無序點集合，卻不再具有正確逐格對應。若使用者只要求無序幾何集合，這不是錯誤；若未來仍要對應原影像或遮罩，順序就是契約的一部分。

深度 2.0000000001、3.0000000002 在 f32 量化後變成 2、3，回升成 double 無法恢復原位元。內參則即使 Z 全部正確，也可能改變 X/Y：本合成樣本最大座標差 3.32514e−5（與輸入同單位），不是實際量測誤差或設備公差。

全部 64 個零選取遮罩保留為 toy 空集合；原生輸出形狀、非二元遮罩、非有限值、哨兵、零或負深度、退化內參、實際點雲/量測校準維持 HOLD。遮罩與密集分支的合成公式一致，並不證明原生實作數值完全相同，也沒有宣稱上述統計是實際故障率。第四欄的零是 toy 慣例。本試驗無 GPU、無 244、未執行上游程式、沒有下載權重或操作外部目標。

## Replay
Python 3.12.16 standard library only. From archive directory:
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -O experiment.py --out replay_o
python3 -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact archive includes summary, independent checker, frozen contract and raw output hashes. Full archive includes all raw JSONL outcomes. Exact hash replay established on recorded toolchain, not cross-platform assurance.

Original project: https://github.com/opencv/opencv

Public replay bundle: [archive.zip](archive.zip) — SHA-256 `f12969c2a6fa6aeace10a06e37ac4bdddea8ab02916358c9a1df84b941772a69`.

Windows: extract with Explorer, then run `python experiment.py --out replay` and `python verify.py --out replay`, and compare generated SHA-256 hashes with `EXPECTED_OUTPUT_SHA256.txt` (PowerShell `Get-FileHash -Algorithm SHA256`).
