# Animation Clock Contract R1
Synthetic exact arithmetic; Blender native validation and physical simulation playback HOLD.

## Source
- Blender Foundation: https://github.com/blender/blender
- Upstream fixed commit: https://github.com/blender/blender/commit/2dc5ec7e7720ba2184e44db92db43e8c4e44a0f5 (2026-12-31). The commit changes time used by Cycles image textures, animation refresh and smoke to the adjusted scene clock. PR link referenced by commit: https://projects.blender.org/blender/blender/pulls/168700 (not independently reviewed).
- No upstream program executed, no upstream code included. This is an independently constructed finite contract; it does not reproduce the Blender defect or establish a fix.

## Results
21 monotone piecewise-linear maps with 33 presentation ticks and 3 consumers, 5 variants: 10,395 rows. Correct baseline: 2,079/2,079 PASS. Raw presentation clock: 1,674 receipt failures, of which 634 preserved payload. Stale identity revision: 2,079 failures, 1,039 preserved payload. Rounded source clock: 1,764 failures, 903 preserved payload. Nearest instead of floor: 1,386 failures, 1,113 preserved payload. All variants retain identical endpoints. Endpoint-only payload checks admit wrong internal contracts in 54/63, 63/63, 63/63 and 42/63 map/channel groups respectively. This is not a native performance or error-rate estimate. Geometry uses exact interpolation; discrete color and field use floor sample and hold. Asset version/identity omissions tested in separate receipt gate: 19/19 outcomes correct; missing evidence returns UNKNOWN.

## Replay
Python 3 standard library only. Unzip then:
```
python solve.py
python audit.py
python gate.py
```
The independent integer arithmetic audit checks exact source time, revision, policy, sample IDs/weights, values, coverage and summary; four tampered rows rejected. Receipts missing fields produce UNKNOWN. All rows regenerate from the contract. SHA256SUMS validates the archive contents. The full archive includes rows.csv; the compact archive includes its checksum in ROWS_SHA256.txt for replay comparison. Do not infer native Blender, rendering, GPU or CFD performance.

## License
Original synthetic scripts and outputs in this case: MIT. Upstream Blender source is not redistributed.
