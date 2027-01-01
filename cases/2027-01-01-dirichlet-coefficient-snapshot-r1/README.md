# Dirichlet coefficient and source identity R1

Original finite lumped conductive-system study, motivated by [DOLFINx](https://github.com/FEniCS/dolfinx) [PR #4866](https://github.com/FEniCS/dolfinx/pull/4866), [fixed upstream commit](https://github.com/FEniCS/dolfinx/commit/36bf0ddb22081cc247ef45c73bc468959ea6c6d1). No upstream code copied/executed; not a reproduction of an upstream defect or actual CFD. Native DOLFINx, real heat transfer, hardware HOLD. Upstream LGPL-3.0; the original standalone model is MIT licensed.

Three-node steady conductive toy: gL,gR positive 1–4 W/K, fixed end temperatures 0,25,50,100°C, internal heat 0,1,4 W. All 768 reduced diagonal values are unchanged under coefficient swap. 576 snapshots differ; 432 stale temperatures violate current physical local balance, even though stale matrix/residual is zero; 144 distinct snapshots yield identical temperature (equal endpoint temperatures). E.g. 0/100°C, gL=1 and gR=3 with q=0 gives 75°C; swapped gives 25°C.

Four-node chain: 4096 exact cases, internal heat labels each 0 or 2 W. Swapping the two source labels produces 2048 cases with distinct assignment and wrong local balance, even while global heat balance passes in every case. Global conservation alone cannot identify local heat-source assignment. This is a second independent control, not a claim about the upstream coefficient packing.

Independent reference: heat flux accumulated along the chain and boundary temperature difference; exact fractions, complete domain and negative controls. Python 3 standard library. Extract compact archive, verify SHA256SUMS, then run (Windows/Linux). The full raw CSVs are regenerated deterministically; verify OUTPUT_SHA256SUMS afterward:
```
python solve.py
python audit.py
python -I -O solve.py
python -I -O audit.py
```
Audit rejects altered output; exact reproducibility only within stated finite model.
