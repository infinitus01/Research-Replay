# Weighted quantile positive-support identity R1 / 加權分位數支持集身分

**Exact rational synthetic CPU contract; not an actual SciPy runtime reproduction or proposed upstream patch.**

## Source / 原始來源
- [SciPy](https://github.com/scipy/scipy), [issue #27486](https://github.com/scipy/scipy/issues/27486); reporter's numerical claim not independently reproduced natively.
- [Fixed _quantile.py](https://github.com/scipy/scipy/blob/af57b4eae68f75d06d4d1eb7287b29101374ccfa/scipy/stats/_quantile.py), [BSD license](https://github.com/scipy/scipy/blob/af57b4eae68f75d06d4d1eb7287b29101374ccfa/LICENSE.txt). Blob IDs in contract.json. No copied upstream code.
- Source inspection found zero weights replaced by +inf before a non-stable sort; the effective length excludes zero weights, and total weight is indexed at the effective length minus one.

## Contract / 問題
A zero-weight row has no contribution to the **positive-weight support**, even if its artificial sorting key equals a true +inf observation. Stable and reverse tie ordering are two permissible toy orderings, not assertions about the real backend's sorter. The candidate explicitly filters positive support before sorting and selects type-7 ranks using exact cumulative integer-frequency weights. Independent oracle expands integer counts before selecting. Both share the mathematical type-7 rank definition.

Enumerated every ordered triple of five symbolic values (−inf, −1, 0, 2, +inf), integer weights 0–3, and five exact probabilities. 40,000 labels, 625 all-zero HOLD, 39,375 valid support labels. Each valid label compared against two synthetic tie policies. These are finite cases, not a performance benchmark.

## Results / 結果
| Metric | Stable ties | Reverse ties |
|---|---:|---:|
| Wrong positive support or weight | 3,900 | 3,900 |
| Wrong rank pair or fraction | 3,150 | 3,150 |
| Wrong guarded result incl. zero prefix HOLD | 2,370 | 2,370 |
| Wrong support, coincident guarded result | 1,530 | 1,530 |
| Zero-weight prefix HOLD | 750 | 750 |

The two tie policies disagree on guarded result for 3,990 labels. Candidate rank/output rows match all 40,000 oracle rows exactly (625 all-zero HOLD). Note the "guarded" output policy is a separate mathematical choice for extended real interpolation, not a statement of SciPy's intended behavior. Even with correct rank pair, direct IEEE-style blending produced NaN on 8,994 labels for which the guarded policy has a defined value (examples include endpoint weight 0 times infinite neighbor); 387 opposite-infinity interpolation labels remain undefined under this policy. A rank identity fix alone does not adjudicate infinity arithmetic.

Example: input [−inf,−inf,+inf] weights [0,0,1], p=0. Both zero-weight rows become +inf keys in the source-derived old toy. One order places a true +inf first (weight1); another puts a zero-weight sentinel first (effective prefix weight0). The latter is HOLD, despite the sorting key appearing identical. Another witness with weights [0,1,1] gives the same guarded minimum but loses the true +inf contribution. The output alone cannot certify the selected support.

Native SciPy execution, NumPy/Array API backend behavior, noninteger weights, other quantile definitions, NaN input and infinity interpolation policy remain HOLD. No native implementation is modified. No GPU.

## Replay / 重播
Extract archive into an empty directory; Windows `python replay.py`, Linux `python3 replay.py`. Standard library only. Verify exact manifest and original hashes, then generate oracle, primary and audit, replay under normal and -O Python. Raw detailed JSONL regenerates; full archive retained separately.

[Download compact replay archive](archive.zip) (7,997 bytes, SHA-256 `47f15130c4bc03b6882902b71d0ef117657b915c9db081f2cbbfb745b05219a1`).
