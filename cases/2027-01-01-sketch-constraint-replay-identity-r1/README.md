# Sketch Constraint Replay Identity R1
Finite synthetic CAD data-contract test, not a FreeCAD reproducer.

Source context: [FreeCAD](https://github.com/FreeCAD/FreeCAD), [issue #33095](https://github.com/FreeCAD/FreeCAD/issues/33095), [fixed source](https://github.com/FreeCAD/FreeCAD/blob/4fd3bf320d9566a27e60069fc8387448aaa3a094/src/Mod/Sketcher/App/SketchObjectPyImp.cpp#L363-L431). The source exposes constraint methods; reported behavior and native version remain unverified. Upstream source under LGPL v2 or later per source header; no upstream code or data reproduced.

Our toy has 2–5 independent labelled dimension roles A..E. The saved ordering is alphabetical; all new storage orders are enumerated. Every dimension starts at 7, and a subsequent change to 9 is intended for one specified role. A positional binding and explicit stable role binding are compared. Stable identities are supplied in this toy, not inferred from geometry.

718 replay cases: all nominal vectors coincide, but positional replay changes the incorrect role in 566 cases. Semantic lookup changes the correct role in all 718 cases; 28 absent/duplicate identity probes refuse binding. Independent audit calculates n*n! totals and n*(n!-(n-1)!) positional wrong counts, checks every row by role-key assignment, and compares the summary. CPU finite model PASS; positional policy FAIL under defined semantics. Native FreeCAD, solver, topology changes, and manufacturing HOLD. No GPU, hardware, or upstream modifications.

Python 3, standard library only. From extracted directory, run:
```
python run.py
python audit.py
python -I -O run.py
python -I -O audit.py
```
The included contract was frozen before execution. Data are synthetic.

Archive SHA-256: 58a484dd6362a78f0a2d00ba2ebd8041cd70a2bf319725cf2fb8624cbac85b3f
