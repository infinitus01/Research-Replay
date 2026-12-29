# Evidence label is not source provenance / 證據標籤不等於來源真值
A **generic abstract toy experiment** inspired by public documentation of [ESP32 Space Observatory](https://github.com/Keven-Crick/esp32-space-observatory), fixed [source revision](https://github.com/Keven-Crick/esp32-space-observatory/tree/bb5a1bebcac8a9c9df6c15a8b83dfc16caacac80). Upstream GPL-3.0; this self-authored package contains no upstream code, data or actual measurements. It does not implement an RF receiver, classifier, tracking, positioning, or real source validation.
 
五個任意三值摘要欄位、兩種不可由摘要確認的符號世界及六類合成證據，共 2,916 列。獨立 possible-world oracle 先凍結，再比對決策規則。12 列摘要 ACCEPT 中 6 列來源 UNKNOWN、2 列 HOLD；直接將摘要 ACCEPT 提升為來源 P 的反例共 10 編列（包括 8 個無證據的判定，6 個與生成真值不同；集合有交集）。信任共源/未驗證聲稱 972 錯誤放行；遇到互斥可信聲稱卻直接選第一筆 486 錯誤放行。預先假定可信見證確實獨立且 truthful 的範圍內，合成參考比較 2,916/2,916 相符。
 
**限制：** 流程只是抽象證據權限的可辨識性；沒有測試任何實際訊號、設備、頻率、座標、用戶資料，沒有執行任何原專案程式。原生/實際來源/可信見證建立、效能及合法性全部 HOLD。README 和 LICENSE 只做來源與授權查核，不稱此試驗驗證上游。沒有測量延遲或功耗。
 
Replay (Python 3.12, standard library, Linux/Windows commands via Python):
```
python replay.py
```
The compact archive regenerates the frozen expected and actual outputs; the full archive also stores both raw outputs. Byte hashes in replay.py were captured from normal and optimized execution. All files in SHA256SUMS are validated by the replay program. No network needed.

[Download archive.zip](archive.zip)

SHA-256: `4dab8919b7b81a2a73688f58920fe661e34ad84c0015a5e1f793275a05f2d5ae` (5,179 bytes). Unzip to a clean directory, then run `python replay.py`. Private full raw records are not included in this compact replay.
