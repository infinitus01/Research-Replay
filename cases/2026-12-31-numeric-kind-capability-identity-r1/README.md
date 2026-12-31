# Numeric kind capability identity R1 — 數值能力與標籤分離

原始專案：[NumPy](https://github.com/numpy/numpy)，[PR #33896](https://github.com/numpy/numpy/pull/33896)（未合併，作者問題報告不等於本案原生測試）。[固定歷史來源](https://github.com/numpy/numpy/commit/552d2031d46fa30dd916a15c0e575bd8e675c53f) BSD-3-Clause。語意參考 [GNU Fortran 官方 SELECTED_REAL_KIND](https://gcc.gnu.org/onlinedocs/gcc-13.2.0/gfortran/SELECTED_005fREAL_005fKIND.html)。

自有抽象模型：能力由十進位精度 P、指數範圍 R、進位基 radix 定義；標籤是任意名稱。需同時符合 P、R 及指定 radix，選符合者中最小精度，這模型內 ties 按字母順序固定，不當成所有編譯器規則。模型無解時 UNKNOWN，不模擬實際編譯器回碼。

| 測試 | 結果 |
|---|---:|
| 能力目錄 120 排列 × 308 請求 | 36,960 |
| 完整能力選擇有解 | 16,320 |
| 無解 | 20,640 |
| 直接搬來源標籤：相同型別 | 3,264 |
| 直接搬來源標籤：不同、仍合格 | 2,688 |
| 直接搬來源標籤：不合格 | 10,368 |
| 只按精度選擇、原本有解卻不合格 | 6,720 |
| 只按精度選擇、原本無解卻給答案 | 15,360 |
| 有解且存在同儲存位數不同格式 | 8,640 |

120 個排列中每個格式恰有 24 次落在相同標籤，故 1/5 搬標籤結果有正確格式身分。這是刻意枚舉的抽象比例，**不是實際編譯器或 NumPy 的錯誤率**。

例：同樣叫 kind 4，甲平台可對應 P6,R37；乙平台可對應 P15,R307，兩者在本模型不等。P6 並不保證 R100；相同名義位數也可能有不同 radix 或精度範圍。

36,960 列全部通過獨立有序表驗算及解析計數核對。不能因此推定實體格式、ABI、算術捨入或跨平台重播保真。**CPU 有限模型 PASS，原生 NumPy/Fortran、GPU、244 HOLD。**

## Replay
Python standard library, no installation. Extract archive, run python replay.py; python audit.py; python verify.py. Public ZIP generates rows.csv deterministically; full CSV hash included. Source code and catalog self-authored.

Public ZIP SHA-256 `76c0a66c9c7a5a1f9d5854d71819131d190b5feae72e9be661753a9aa7b917fe`.
