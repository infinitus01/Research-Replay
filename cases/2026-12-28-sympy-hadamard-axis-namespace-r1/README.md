# SymPy Hadamard 軸身分 R1

原始專案：[SymPy](https://github.com/sympy/sympy)；[issue #30902](https://github.com/sympy/sympy/issues/30902)、[PR #32008](https://github.com/sympy/sympy/pull/32008)（open/unmerged at audit）。

固定來源：[base 562ebf5](https://github.com/sympy/sympy/commit/562ebf5e1715b14a80e601b8bd54819861a84818)；[candidate 523fcf7](https://github.com/Aayush-Raj-01/sympy/commit/523fcf7b6ef69e9298824959b15b30f8fee5a6d5)。
 
- 64 組有序軸對：舊版16錯，候選0。
- 2,187 個固定混合軸合成數值案例：舊1,134組不同（1,998數值欄），候選0；1,053 組方向錯卻同值。
- 獨立展開索引及完整逐列核驗；已裝 SymPy1.14.0 另有單例確認原生錯誤轉置。非固定版本完整原生、導數、效能驗收，HOLD。

下載 [archive.zip](archive.zip)（67,440 bytes），SHA-256:
`5d774d5f204f6c919f16f1a631a46c8b1bca068b533b2db54b26fb36559b6a10`

解壓後以 Python 3.12 執行 `python replay.py` 及 `python -O replay.py`；無額外依賴，標準函式庫，原始來源和 BSD-style LICENSE 位於內包 primary.zip。兩種重播完全相符，未修改上游、不動 GPU。不把合成測例當成原生錯誤率。
