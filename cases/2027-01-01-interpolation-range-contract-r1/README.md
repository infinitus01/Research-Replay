# Interpolation Range Contract R1
原始參考專案：[NumPy](https://github.com/numpy/numpy) | [固定參考版本](https://github.com/numpy/numpy/commit/c54432c9fd99524b11c150b0cead4171cb2628a5)。
本案為自有有限數學模型，沒有執行 NumPy、上游測例或復現上游問題；不是硬體浮點結果。
固定整數端點、對稱範圍與等距採樣。比較精確有理凸組合與假設性內部差值飽和及端點釘定策略。
7744 個案例、42592 個取樣，全數端點、區間及單調性合格，卻有 1680 案全路徑不一致、6720 個內點錯誤；反向一致性在此有限模型也能檢出全部 1680 案。獨立整數計數與逐列核對通過。原生 NumPy、實體或實際 CAD 路徑 HOLD。
精確凸組合是數學 oracle，不保證有限硬體中間運算均可表示。一般實際運算須另外驗證分子、分母、精度和取整。
Run (Python 3 standard library): `python run.py` then `python audit.py`. The original cases.csv is generated; compare sha256 with the manifest. No external dependencies.
