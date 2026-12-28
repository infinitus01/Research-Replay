# SymPy RegularPolygon R1 — uniform affine scale

- Original project: [SymPy](https://github.com/sympy/sympy)
- Original [issue #32020](https://github.com/sympy/sympy/issues/32020), [PR #32022](https://github.com/sympy/sympy/pull/32022). Open/unmerged at review; live head had advanced; this case tests only the frozen older candidate.
- Fixed [base](https://github.com/sympy/sympy/commit/0e98924aa6e5aee612cbe94dcce0f2af10583a86) and [candidate](https://github.com/Anuragluck/sympy/commit/d0869a9a8b4a7d85d3566730cdb84d15f3da2fee).
- [Download archive.zip](archive.zip) — 68,103 bytes; SHA-256 `00548ebb368ee4bea7d080fa697129bf43784f4f28a6e67c34f88b255a03e8da`.

14,400 finite source-derived exact CPU cases: old 11,040 joint geometry failures (9,600 wrong centers, 9,888 wrong vertex multisets, 7,200 incorrect signed areas); pinned candidate 0. Strict first vertex differs in 7,200 legal cyclic shifts. A mutant retaining signed scaling r*k gets every vertex multiset right, yet traversal and signed area fail 7,200 times; missing the negative half-turn fails 1,440 odd-sided cases. Two independent algebraic representations; root comparison of 907,200 main and 378 control fields, zero mismatches, clean normal/-O replay. Zero-scale controls are collapsed-point models only. Native SymPy, symbolic/nonuniform/degenerate behavior, latest PR revision, performance HOLD. Source snapshots and BSD-3-Clause license retained.

Linux: `sha256sum archive.zip`, extract to new folder and `sh replay.sh`. Windows: `Get-FileHash -Algorithm SHA256 archive.zip`, extract and run the same replay under WSL or Git Bash with Python 3. Raw evidence tables regenerated and independently checked against frozen hashes. No source execution/import or upstream modifications.
