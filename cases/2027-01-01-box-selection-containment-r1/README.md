# Box Selection Containment R1
Original abstract geometry experiment, not a reproduction of an upstream defect.
- Original project: https://github.com/FreeCAD/FreeCAD
- Source issue, requested semantics (not confirmed defect): https://github.com/FreeCAD/FreeCAD/issues/35365
- Fixed version: https://github.com/FreeCAD/FreeCAD/commit/2b4abb39c41c529b855437431d84251bb18c8e19
- Source context: https://github.com/FreeCAD/FreeCAD/blob/2b4abb39c41c529b855437431d84251bb18c8e19/src/Gui/Selection/BoxSelection.cpp
- Upstream LGPL2.1; no upstream code copied or executed.
## Results
All 10,000 window/object pairs and 30,000 window/window/mode comparisons agreed with the independent doubled-lattice oracle. Inclusive axis-aligned integer rectangles; 100 distinct rectangles per domain. Full containment 1,225, center inclusion 3,844, intersection 8,100. Center inclusion without full containment: 2,619; intersection without center inclusion: 4,256. Equal-count but different identity sets: 1,346 containment, 482 center, 1,388 intersection ordered window pairs. A separate triangle (0,0),(4,0),(0,4) and selection [3,4]^2 have overlapping bounding boxes but disjoint actual geometry (x+y<=4 vs >=6). The triangle example does not assert current FreeCAD performs exact triangle selection. These are finite synthetic counts, not UI error rates. Current pinned source uses center-based left-to-right and intersection-based right-to-left for the described leaf branch; actual FreeCAD workflows depend on object, gates, selection mode, projection, and viewport. No CAD file modified.
CPU synthetic PASS; equivalence of policy definitions FAIL; native FreeCAD/real CAD/Cricut/244 HOLD.
## Reproduce
Python 3.12 standard library only. Extract, run `python solve.py` then `python audit.py`, verify SHA256SUMS; optimized replay `python -I -O solve.py` then audit. No downloads.
