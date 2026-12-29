# MuJoCo sysid R1 — state mapping time offset

Original project: [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco), [PR #4264](https://github.com/google-deepmind/mujoco/pull/4264). [Pinned base](https://github.com/google-deepmind/mujoco/tree/2831bfbc6985ca5cc7253bdac0746ec8c99072f5) → [pinned candidate](https://github.com/earosenfeld/mujoco/tree/d9af43addf478e00d01a6a7f19253ede204817e4); upstream Apache-2.0; PR open/unmerged when inspected.

Source-derived **synthetic CPU identity audit**, not a native MuJoCo rollout or performance benchmark. Author reports a named x_qpos value 0.01 (time) instead of 0.2001; 33 native tests are author-reported, not independently executed here.

2,304 layouts × 7 variants, 16,128 trace rows and 145,152 fields per mode. Old mapping identifies wrong columns in all 2,304, but 864 show coincidentally identical numeric results (768 deliberately all-equal). Candidate: zero failures. In-place shift corrupts caller maps; request-order projection still has correct named identity but violates frozen wire order in 576 cases. State, sensor/control, pre/post time, and immutable inputs separately checked.

Pre-frozen semantic label oracle; normal and -O exact replay and fresh ZIP extraction PASS. Native MuJoCo, physical dynamics, latest merged head, GPU/performance HOLD.

Download [archive.zip](archive.zip) (8,132 bytes), SHA-256 `21cb20996872f3ed2815b2d0995626c4fe2e7519237cc5cb44c80f387d54afc5`. Extract into a new directory; run `python -B verify.py` (Python 3.10+, standard library; Windows use `py -3 -B verify.py`). It regenerates 16,128 rows and compares hashes, checks frozen oracle and both execution modes. No package install or network needed. Full raw outputs retained privately; compact archive reproduces them. Source pins, test conditions, summary and reproduction scripts are included.
