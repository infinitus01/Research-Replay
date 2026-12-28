# SciPy R1 — principal-angle mask order

Upstream [SciPy](https://github.com/scipy/scipy), [issue 27417](https://github.com/scipy/scipy/issues/27417), [merged PR 27448](https://github.com/scipy/scipy/pull/27448); [base](https://github.com/scipy/scipy/commit/b3cc72f083f669575b58f689f27d7be45922d631) and [fix](https://github.com/scipy/scipy/commit/0efb584fa7d3cc1038bd23bfaf76acc1fe2b2a98). This is our independent replay of the upstream fix, not an upstream contribution. Exact pinned source and BSD-3-Clause license included.

Frozen ideal orthonormal basis pairs with 15-angle grid, all size 1–4 multisets: 3,875 vectors, 14,535 angles. Cosine singular values descend in the opposite order of principal angles; the source reversed the cosine values, but not the mask selecting arcsine/arccosine. The merged change reverses the mask too.

| Gate | Old branch order | Fixed |
|---|---:|---:|
| General angle tolerance, vectors |1,997|0|
| General angle tolerance, fields |2,642|0|
| Tiny-angle errors (4,845)|1,928|0|
| Near π/2 complement errors (2,907)|1,374|0|
| Nonmonotone vectors|183|0|
| Any gate, vectors|2,295|0|

Negative controls: cosine-only 2,511 vectors, sine-only 1,496, reversing only the result 3,815. Independent root replay compared 101,745 per-angle variant outputs and flags exactly. Installed SciPy 1.17.0 diagnostic using the same ideal basis through actual SVD: 2,394 full-gate failures; separate installed-version evidence, not a pinned build or attribution to the mask alone. General matrices, rank/roundoff, pinned native runtime, and performance remain HOLD.

[Download compact evidence ZIP](SciPy_Subspace_Angles_R1_public.zip) — SHA-256 `baacf1587fd1239f177fe2b9a909a2272af2862247f5531285e0381dfa43ccb1` (105,133 bytes). Primary generated cases/angles and root oracle are regenerated losslessly and checked against original exact hashes. Actual native diagnostic rows retained. In a fresh extraction run `python restore_and_verify.py` and independently `python -O restore_and_verify.py`; both succeeded in fresh extraction. All upstream source notices preserved. No GPU, no upstream changes, no claim of generalized JEPA improvement.

🟢 Ideal-basis source arithmetic + independent oracle, clean replay PASS. 🟡 Pinned native/general matrices HOLD.
