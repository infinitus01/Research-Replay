# FreeCAD TechDraw rational Bézier — independent finite geometry audit R1

Source: https://github.com/FreeCAD/FreeCAD ; merged PR https://github.com/FreeCAD/FreeCAD/pull/35348 ; fixed source https://github.com/FreeCAD/FreeCAD/commit/595b226fe4366b1ba63e4d5284e707927a4e62f5 (LGPL-2.1-or-later, source not copied). The upstream change dispatches rational Bézier via B-spline conversion; its new test checks type and nonempty segments. Native FreeCAD, OCC asCubic behavior, actual SVG export, and continuous Hausdorff bound are HOLD. These files are independently authored mathematical tests, not a runtime reproduction or a claim that the patch fails.

Contract frozen before computations. CPU Python standard library, 5 scales, 5 rational weights, 8 orientations, 101 parameter values. Candidate Bernstein form vs separate homogeneous de Casteljau gives exact 20,200/20,200 matching rational points. A separate ideal quarter-circle radial residual oracle checks 16,160 samples. All four arms preserve endpoints. A 20 mm arc: unweighted quadratic radial sample max 1.213203 mm, line 5.857864 mm, standard cubic approximation 0.005450 mm. At R=500 mm standard cubic max 0.136256 mm (> hypothetical 0.1 mm). This is a synthetic geometric model; the cubic is not FreeCAD's asCubic output. Finite radial sample error does not certify full curve or Hausdorff. Unweighted parameterwise displacement is distinct from geometric distance. PASS_CPU_SYNTHETIC_ONLY.

Replay in empty directory from source files with Python 3:
```
python oracle.py
python solve.py
python audit.py
```
Compare stdout of audit.py to result.json. Inputs and code in FROZEN_SHA256.txt. Generated raw data from the three scripts are deterministic on the tested CPython runtime; exact integer and Fraction checks, floating-point outputs may differ by platform. No upstream execution, GPU or hardware.

Compact reproducible ZIP: [archive.zip](archive.zip), SHA-256 `a50d71d6d3adcc6cf3095439b16a72c5e369a6070ff0ffadb018d8c503d71200`. The three scripts regenerate raw CSVs.
