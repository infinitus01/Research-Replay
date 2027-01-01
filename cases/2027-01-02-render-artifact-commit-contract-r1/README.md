# Render Artifact Commit Contract R1

## Upstream context
- Original project: [Blender](https://github.com/blender/blender) (Blender Foundation and contributors).
- [Original commit, 2026-12-31](https://github.com/blender/blender/commit/7c65c9556262ab21297bf756727c0a82d200d173), [PR 168700](https://projects.blender.org/blender/blender/pulls/168700).
- [Pinned source](https://github.com/blender/blender/blob/7c65c9556262ab21297bf756727c0a82d200d173/intern/cycles/session/denoising.cpp), blob `a547b9060afce8b059b42183cab9ef3036571629`, Apache-2.0 SPDX; repository COPYING describes GNU GPL. The source separates processing success from output saving and uses a temporary output path. This independent experiment does not reproduce Blender, copy source, or assert a defect.

## Synthetic CPU result
Exact finite enumeration: 2 frame identities, 2 prior generations, same/different candidate bytes, all 16 Boolean combinations of transform/device/validation/save, 4 receipt identity modes = 512 cases. An in-memory ledger requires all four gates plus exact frame, next generation and output digest. Only 8 cases committed, including 4 equal-byte successes. Prior generation preserved in 512/512; zero duplicate commits on replay of the same receipt. Save-only accepted 248 invalid cases; bytes changed alone accepted 252 invalid cases and rejected 4 valid ones. Of 65,536 two-frame combinations, 16 completed both frames, 2,016 contained exactly one successful frame, 63,504 neither. Treating any one frame as batch completion mislabels 2,016. These are exhaustive counts in the constructed universe, not field incidence or measurements of Blender.

Independent verifier reconstructs the accepted tuple set, payload hashes, receipt identity, prior/current state and analytic batch counts without importing solve.py. It is a distinct implementation, not independent physical validation or a formal filesystem proof.

Run from the unpacked directory with Python 3.12 (standard library only): `python solve.py`, `python audit.py`. `python -I -O solve.py` and `python -I -O audit.py` also supported. `SHA256SUMS` specifies expected exact outputs. Native Blender/GPU, real filesystem atomicity and durability, concurrency, codec quality: HOLD, not tested. This model does not claim that hashing proves transformation execution; receipts are assumed trustworthy and correctly bound within the frozen model. No actual files are overwritten outside the new output folder. All implementation and synthetic outputs here are original for this study.

[Download replay ZIP](archive.zip), SHA-256 `b6b3edc38aa5a469ad3dc75ca6f88234086ae58c1b3febc7c715151f81258e8e`.
