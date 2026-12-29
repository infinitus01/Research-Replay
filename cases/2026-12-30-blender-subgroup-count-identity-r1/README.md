# Blender Cycles Metal subgroup active-count identity R1

**有限合成 CPU PASS；原生 Metal、Blender、真實渲染、效能及 GPU HOLD。**

## Sources
- [Blender project](https://github.com/blender/blender)
- [Upstream PR #168496](https://projects.blender.org/blender/blender/pulls/168496) (identifier from commit message; PR conversation not independently obtained)
- [Fixed commit](https://github.com/blender/blender/commit/322b8f4459a80cb453d5f5b76fba5ccdfd483913)
- [Baseline compatibility header](https://github.com/blender/blender/blob/73192723aee1ae513cdaf3426d9c875a7a46ff12/intern/cycles/kernel/device/metal/compat.h) blob 10497c66045372f3228cb049971379a6d179eab5, [fixed header](https://github.com/blender/blender/blob/322b8f4459a80cb453d5f5b76fba5ccdfd483913/intern/cycles/kernel/device/metal/compat.h) blob 02296fa5a945d85372f730ad7db1276004f64cc3, [consumer kernel](https://github.com/blender/blender/blob/322b8f4459a80cb453d5f5b76fba5ccdfd483913/intern/cycles/kernel/device/gpu/kernel.h) blob 0b41a823c3720a036145f2bfd49c945349750d57.
- Source headers SPDX Apache-2.0, https://www.apache.org/licenses/LICENSE-2.0. No upstream source copied or executed. This is self-authored mathematical reconstruction only.

Source change: the logical local identity used for computing lane index changes from subgroup index to thread position in the group. The adaptive sampling consumer computes a lane index modulo subgroup width, counts ballot bits, and adds from lane zero. Original source read only; no native behavior claim.

## Experiment
Frozen widths 1,2,4,8,16,32; bounded logical launched groups, valid prefixes, eight mask shapes plus exhaustive small masks. Direct reference partitions valid active IDs into groups; second implementation builds bit masks then accumulates each elected lane's ballot count. The synthetic old uses group index as logical lane source and the candidate uses position. All launched lanes participate; invalid logical work contributes false. Partial launch shapes are hypothetical, not assertion of native Metal launch support.

3,400 labelled inputs, 196,596 synthetic lanes, 12,796 groups. New exact 3,400/3,400 for total, contribution and leader identity. Old 1,843 wrong totals, 2,023 subgroup-attribution mismatches, 3,176 leader mismatches. In 180 cases the total was right despite wrong subgroup attribution; among 1,333 equal-total wrong leader cases, 1,153 had zero true total. 26,320 active mask positions outside valid bounds excluded, width1 and empty controls pass.

Counterexample: width2, three launched work items, mask true at indices 0 and 2. Reference group counts [1,1], old [2,0] because it elects both lanes in group0 and none in group1; both sums 2, but individual contributions are wrong. This is a bounded model of indexing logic, not native Blender/GPU output or runtime guarantee.

## Replay
Python 3.10+ standard library, Windows/Linux. No dependencies:
```
python oracle.py
python replay.py
python -O oracle.py
python -O replay.py
```
Validate generated file SHA-256 using generated_hashes.txt, and compact manifest before replay. Full private package retains prefreeze correction: original oracle stored only valid active input, fixed before candidate so the raw mask also tests gating. No numerical result was inspected before freeze. Corrected files are in the public compact ZIP; the full file preserves the earlier candidate-free artifact.

[Download verified ZIP](archive.zip) (5,524 bytes, SHA-256 `84d1086e6780336f4e339499bb31add24f348813ebadc9491b37e5591278aa28`).
