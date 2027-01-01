# Distance population contract R1

This independent finite rational experiment concerns a definition boundary: estimated sample covariance depends on sample multiplicity. It is prompted by [SciPy](https://github.com/scipy/scipy)'s documentation-only [PR #27541](https://github.com/scipy/scipy/pull/27541) and [fixed source](https://github.com/scipy/scipy/blob/723bcc42add9305d0a699fb8535d0da137e2efd2/scipy/spatial/distance/_distance.py#L167-L219). The upstream code uses sample covariance / ddof=1 when deriving the metric from the input population. Upstream is BSD-3-Clause; no upstream source code is copied or executed here.

For n observations repeated twice, X||X, the mean stays identical and the centered sum doubles. Sample covariance is multiplied by 2(n-1)/(2n-1). Wherever the original covariance is invertible, squared standardized Euclidean (1D) or Mahalanobis (2D) distance on an original pair is multiplied by (2n-1)/(2(n-1)). Hence ordering and ties remain the same for one common population, but absolute numeric thresholds need not remain the same.

Example: X=(0,2). Sample variance 2 becomes 4/3. The squared distance of 0 to 2 changes 2 to 3, so an inclusive threshold 2.5 flips PASS to FAIL. Supplying the same original covariance or using population covariance ddof=0 is invariant to uniform duplication.

## Results
All multisets of n=2..5 in the specified 1D and 2D rosters: 2,238 populations, 496 singular/too-few rejected, 1,742 nonsingular. All 14,912 original pair comparisons match independent exact reference, and 246 threshold decisions flip PASS to FAIL, zero reverse. Rank/ties preserved in all 1,742 nonsingular populations. Fixed original covariance and ddof=0 each invariant in 14,912 pairs. Results are finite, not random samples. The formula's algebra proof has the listed invertibility and uniform repetition assumptions. Other population changes need separate analysis.

The audit independently computes covariance using all pair differences and solves linear systems via elimination rather than direct inverse formulas. Both original and duplicate population values, identities, orders, and all counters are checked. The experiment does not run SciPy, native CAD/JEPA, GPU or hardware; it is not an upstream bug report and does not infer a change in physical geometry.

## Replay
Extract archive into an empty directory, Python 3.12 or compatible standard library:
```
python replay.py
python -I -O replay.py
```
The compact public bundle includes scripts and expected outputs; rows.jsonl is deterministically regenerated and verified by SHA-256. The private full bundle additionally includes original raw rows and measured local timings. Exact rational arithmetic; no packages or network needed. All public code is created specifically for this finite example, with no credentials or private inputs.
