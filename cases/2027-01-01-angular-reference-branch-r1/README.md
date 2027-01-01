# Angular Reference Branch R1

Original finite analytic geometry study, motivated by [FreeCAD](https://github.com/FreeCAD/FreeCAD) [PR #35157](https://github.com/FreeCAD/FreeCAD/pull/35157), [fixed upstream commit](https://github.com/FreeCAD/FreeCAD/commit/225df545125e28fac37a5c200d3aeefe9f1c8d5c). No upstream code copied or executed. Upstream native BRep, Helix, UI and hardware remain HOLD; not a defect reproduction, not a universal CAD guarantee. 

Unit circle in xy plane, 450 synthetic directed reference-plane cases. Exact radical representation; intersection classes 240 NONE, 32 ONE, 176 TWO and 2 WHOLE. 384 candidate points passed exact substitution. For the 176 two-point cases, swapping either selected branch always retains plane and circle membership yet changes directed identity (352/352 choices). If no branch selector exists, 178 cases are UNKNOWN (includes 2 whole circles). Reversing axis changes 8/18 quarter-turn choices; swapping side labels changes the ordered endpoints in 72/98 cases. Note different angles may generate the same point, not the same path.

Python 3 standard library; no external dependency. On Windows/Linux extract archive, from its directory run:
```
python solve.py
python audit.py
python -I -O solve.py
python -I -O audit.py
```
Verify SHA256SUMS before rerun. Independent audit is a separate arithmetic implementation, not an independent native CAD test. Negative control: switch a two-point branch label and audit rejects. 
