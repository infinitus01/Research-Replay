# Finite entropy zero support R1
Original: [SymPy](https://github.com/sympy/sympy), [PR #32093](https://github.com/sympy/sympy/pull/32093).
Frozen [base](https://github.com/sympy/sympy/commit/c20700694e9c2ecaddfb89b93f6a3e66e2608263), [candidate](https://github.com/Arbicpotato/sympy/commit/35949d57f783d4d2f46f88e29ea0095a6c829545).
Pinned source blobs: old rv_interface fe75b8163102d3db5eb3e43c976bb753eee78218, new ed8f7d46c39c79f090b42680f60146b5871b698c, candidate tests f5121d6e74dd0ca7fb9202c07a91c81a5818542a, baseline frv 7387f6769bc1be5ccbab589ed99dc46731cf98d0, BSD license 68911b22b5d974019fd781220a87a9e2e13c210f. No upstream code redistributed.
CPU surrogate: 17,940 ordered normalized distributions/base combinations, two abstract representation labels = 35,880 rows. Old dictionary zero-term arithmetic marked NaN in 10,392, positive support 7,548; abstract old wrapper UNKNOWN 17,940 (not evaluated). Candidate's numerical positive-support sum agrees with independent Decimal formula for all 35,880 (maximum absolute error 4.44e-16). All 17,940 zero-insertion and permutation controls pass. Removing positive probabilities <=1e-6 yields 10 relative-error failures across 15 tail controls. Same entropy does not identify distribution: (1/4,3/4) vs (3/4,1/4). Invalid/unnormalized probability inputs HOLD.
Not native SymPy execution; symbolic distributions, import cycle, exact symbolic output, native tests, historical and current PR merge behavior HOLD.
Python >=3.11 stdlib, no GPU. Run python replay.py (or python -O replay.py) from extracted directory. It generates temporary files and compares SHA-256; no network, third-party dependencies or upstream code.

Archive SHA-256: `b0d81ced7c75bbf9ad2dc86a9ba101a63c02ff52dc1a78e69f12364a481d1d0d` ([download ZIP](archive.zip)).

繁中：零機率項必須取極限為零，而非刪除所有小機率。有限 CPU 模型 35,880 列通過；原舊字典 10,392 列零項 NaN，舊 wrapper 與原生 SymPy HOLD。
