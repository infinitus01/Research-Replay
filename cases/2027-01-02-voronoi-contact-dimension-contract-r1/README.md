# Voronoi Contact Dimension Contract R1

**Scope:** independent bounded exact-rational CPU model, not execution of Mesa, not a production defect reproduction, not a physical bond or flow-rate model. Native HOLD.

## Sources
- Original project: [Mesa](https://github.com/mesa/mesa).
- [Draft PR #5453](https://github.com/mesa/mesa/pull/5453) proposes excluding point-only contacts from positive-edge neighbor semantics; author-reported lattice behavior and broader comparisons are not our tests. A draft is not a merged release or a settled policy.
- [Fixed fork revision](https://github.com/koustavx08/mesa/commit/ed450436e4a39ffa9138a21721c120326562c3ee), [source](https://github.com/koustavx08/mesa/blob/ed450436e4a39ffa9138a21721c120326562c3ee/mesa/discrete_space/voronoi.py) verified Git blob `5c65bc1dede4759199b83c91b5a57b0284e30986`, [upstream Apache-2.0 LICENSE](https://github.com/koustavx08/mesa/blob/ed450436e4a39ffa9138a21721c120326562c3ee/LICENSE) blob `d645695673349e3947e8e5ae42332d0ac3164cd7`. Shared source/documentation is one evidence family. No upstream code or data copied.

## Frozen scope and measured results
`contract.json` and `cases.json` specify positive-area closed rectangles, distinct rational sites, four regular grids, four-site perturbations, three translations and three scales. Two degenerate inputs (zero area, duplicate sites) are explicitly HOLD. Three distinct graphs use any contact, strictly positive contact length, and positive contact of length at least 1/4 coordinate unit. The third threshold is arbitrary and not a physical universal constant.

- 173 scenarios, 171 valid, 2 HOLD; **4,968** unordered pairs.
- Empty 3,024; point-only 558; positive segment 1,386. Point-inclusive counts 558 more pairs than edge-only. Explicit 1/4 threshold removes 108 positive edges. Scale/translation topology and normalized squared length independently match across all transformed families; the fixed threshold graph varies in 4 families.
- In a 3×3 square lattice the center has eight point-inclusive neighbors but four positive-edge neighbors, and the overall graph has 20 vs 12 edges.
- Exactly square four-site graph: 6 point-inclusive edges, 4 positive. Moving one corner by 1/4096 produces one positive diagonal with squared length 1/33554432 (length about 0.00017263) and removes the other diagonal. Reversing that shift swaps identities. A positive but tiny edge is not necessarily a physically meaningful connection.

The solver clips a parametric bisector by exact halfplanes. The independent audit builds complete polygons via squared-distance differences and compares their shared face span, then independently checks lattice counts, every row and the transform invariants. Both share the rational geometry assumptions, so this is not independent physical evidence. No live Mesa, Delaunay numerical behavior, tolerance policy, 244 or GPU was tested. Actual AlBond/CFD/material use awaits its own contact/physical law validation.

## Replay
Python 3.12 standard library only. Extract the ZIP, then use `sha256sum -c SHA256SUMS` (Linux) or `Get-FileHash -Algorithm SHA256` (Windows, compare the manifest). Run `python -I solve.py`, `python -I audit.py` in the extracted directory; also `python -I -O solve.py`, `python -I -O audit.py`. The independent audit uses explicit checks under optimized mode. `rows.json`, `scenarios.json`, `summary.json`, and `audit.json` reproduce exactly. This is CPU-only; no network/model/hardware required.

Evidence: PASS for the finite mathematical contract and negative control only; HOLD for native software and physical claims. Results are counts over the frozen constructed cases, not estimated real-world defect rates.
