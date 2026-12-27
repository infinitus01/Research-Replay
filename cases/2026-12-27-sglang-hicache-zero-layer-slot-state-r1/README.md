# SGLang HiCache 零層與附屬狀態備份 R1

**有限合成 CPU 合約：PASS；受影響邏輯反例：FAIL；原生 HiCache / GPU / 實際修復：HOLD。**

- 原始專案：[sgl-project/sglang](https://github.com/sgl-project/sglang)
- 原始議題：[#62029](https://github.com/sgl-project/sglang/issues/62029)
- 本次核驗的受影響固定版本（不是修復）：[f35b48d5](https://github.com/sgl-project/sglang/commit/f35b48d5f98b9e366157c08c569b3a116922eca2)
- [下載完整驗算 ZIP](archive.zip)（385,836 bytes）
- SHA-256: `b99ae90235a9ccc16b18e50243219e630e41ab2324947431d6f8c7efeb066547`

固定三個來源檔案 Git blob SHA 與 SHA-256；以自建 Python list/dictionary 模型逐一測試零層、非零層、空索引、有序來源及目的索引、temporal / conv / slot side state，共 5,904 組。

| 模式 | 失敗案例 |
|---|---:|
| 原邏輯（src_layers[0] 取值） | 1,215 IndexError，其中 810 漏搬附屬狀態 |
| 僅在 helper 增加零層判斷 | 0 |
| 整個 wrapper 提早返回 | 972 漏搬附屬狀態 |
| 僅保護 temporal | 972 IndexError |
| 反轉來源索引順序 | 4,536 狀態不合 |

1968 組 conv=0 為單純合成案例，原 MambaStateBufferInfo.validate 不允許空 conv；其餘亦未宣稱原生可達。獨立 oracle 比對 5904/5904 案例鍵、五種模式與完整狀態 SHA-256；正常與 -O 結果逐位元組一致。

**零層資料不代表整個 slot 沒有資料。** 這是來源衍生的有限模型，並非實際 SGLang 修復、kernel、restore、GPU、原生模型或吞吐量驗收。本案未修改上游。

## Replay（Python 3，無外部依賴）

先核驗下載的外層 ZIP SHA-256（Windows PowerShell `Get-FileHash archive.zip -Algorithm SHA256`；Linux `sha256sum archive.zip`）。解壓至空資料夾：

```sh
python -m zipfile -e archive.zip replay
cd replay
python -m zipfile -e primary.zip primary
python primary/verify.py primary
python -O primary/verify.py primary
python primary/run.py replay_raw.jsonl > replay_summary.json
python -O primary/run.py replay_raw_o.jsonl > replay_summary_o.json
python root_oracle.py
python compare_primary.py replay_raw.jsonl
python -O compare_primary.py replay_raw_o.jsonl
```

Root oracle 會重建外層 root_rows.json / root_summary.json。原始及優化重播應與 primary/raw.jsonl 和 primary/summary.json 完全一致（Windows 可用 `Get-FileHash`；Linux `cmp`）。外層 SHA256SUMS 逐檔驗證。內層包含未修改的 Apache-2.0 來源及授權、來源收據、凍結契約及負對照；外層包含根獨立 oracle、逐案結果及交叉核對程式。
