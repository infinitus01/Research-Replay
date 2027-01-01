# Visible Segment Interval R1
Original abstract geometry experiment, not an upstream bug reproducer.
- Project: https://github.com/mrdoob/three.js
- Issue (report only): https://github.com/mrdoob/three.js/issues/36205
- Fixed reference: https://github.com/mrdoob/three.js/commit/9b4a2ac29c63ccb43fd51c5661f2f873ac2c39b8
- Source context: https://github.com/mrdoob/three.js/blob/9b4a2ac29c63ccb43fd51c5661f2f873ac2c39b8/src/materials/nodes/Line2NodeMaterial.js
- Upstream MIT; no upstream code copied or executed.
## Results
All 22,500 ordered synthetic pairs passed exact rational interval, projection, endpoint identity and reversal checks (independent root partition and homogeneous oracle).
3,125 empty, 5,625 full, 10,000 partial, 3,750 singleton parameter intervals. Both endpoints outside yet some segment lies in the closed depth slab in 2,500 cases. For 9,375 nonempty pairs with both endpoint depths positive, linear interpolation in projected image coordinates gives wrong clipped endpoint coordinates in 2,480 cases. 5,000 nonempty pairs have an original endpoint at z=0. 214 visible segments have nonzero spatial length but collapse to a point under projection. 12,500 clipped endpoint occurrences are derived rather than original (A/B) endpoints. Counts are over this finite grid, not probabilities or observed Three.js behavior.
Depth slab [1,3], camera +z, x/y −2..2, z −1..4; boundary inclusive. Full/partial/point are parameter intervals, not shape classifications. Example (0,0,0) to (2,0,2) clips to t=[1/2,1], and projects to a single point (1,0) despite spatial nonzero length. CPU synthetic PASS; endpoint-only and project-first controls FAIL; native Three.js renderer, complete frustum, occlusion, GPU and real CAD HOLD.
## Reproduce
Python 3.12 standard library only. Unzip, enter folder, run `python solve.py` and `python audit.py` (or `python -I -O ...`). Verify SHA256SUMS after regeneration. No downloads or external calls.
