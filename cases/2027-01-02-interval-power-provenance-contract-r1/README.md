# Interval Power Provenance Contract R1

Original project: [SymPy](https://github.com/sympy/sympy). Source inspiration: [open PR #32161](https://github.com/sympy/sympy/pull/32161), [fixed fork commit](https://github.com/commit-msuyog/sympy/blob/d675b2748e67a4379d47a5ad88b3cff292ee0d72/sympy/plotting/intervalmath/interval_arithmetic.py), source blob 1b0989242a4548aa387780a10ef071db18683a6f, [BSD license](https://github.com/commit-msuyog/sympy/blob/d675b2748e67a4379d47a5ad88b3cff292ee0d72/LICENSE). The source expressly scopes its interval arithmetic to plotting, not certified bounds. No upstream code was copied or executed. This is an original synthetic mathematical domain study, not a reproduction of an upstream bug.

## Result

For real-valued powers under the declared convention, a negative base and reduced rational exponent a/b permit a real value when b is odd; irrational exponents or even b exclude negative bases. Positive bases always permit a real value. Zero requires a positive exponent (0^0 defined as unavailable in this contract).

A binary64 word does not encode the exponent's mathematical provenance. Exact 1/3, the dyadic rational 6004799503160661/18014398509481984, and the irrational 1/3+sqrt(2)/2^60 are within the same exact rounding cell, 0x1.5555555555555p-2. For base interval [-2,-1], only exact 1/3 admits real power throughout.

183 base rationals, 110 dyadic aliases, 108 certified irrational aliases (two proposed perturbations did not fit the cell): 401 worlds ×15 intervals =6015 rows. The illustrative nearest-small-rational classifier gets 1526 rows wrong. Among 2745 observation groups, 770 contain different domain outcomes, covering 2296 rows. A roster-aware guard abstains on those, with zero incorrect non-abstentions under the finite roster. It does not imply exact mathematical provenance from floats or global completeness. Domain classification is separate from enclosure or numerical evaluation; 0^0 convention chosen explicitly.

Independent Fraction midpoint and squared radical bounds plus Decimal reference verified all rows, 1620 radical fields (108 worlds ×15 intervals). Three tampered fixtures rejected. Clean normal and optimized Python replay checked.

## Replay

Python 3 standard library only, no network or GPU:
```sh
python -I -B solve.py > results.json
python -I -B audit.py > audit.json
python -I -O -B solve.py > replay.json
```
Check SHA-256 of emitted results and audit using EXPECTED.sha256. For compact archive, regenerate results.json prior to audit. Python3.12 used in this run. The full evidence archive contains the rows. The upstream PR source was read, not executed; native behavior, certified interval numerical bounds, physical applicability HOLD.

[Download replay ZIP](archive.zip) — SHA-256 `7362f061b7371d83563664791293e3e9f75843a8fcd73e37962c13186f586115`.
