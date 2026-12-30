# FreeCAD Animation Frame Generation R1
Original project: https://github.com/FreeCAD/FreeCAD
Reported issue (needs confirmation): https://github.com/FreeCAD/FreeCAD/issues/35331
Pinned source: https://github.com/FreeCAD/FreeCAD/blob/a0659e0f9d7b04e08549308fed7f3911e0911843/src/Mod/Assembly/CommandCreateSimulation.py
The reviewed source blob is f283b7af53c2646028150c61c607176a371153cf (LGPL-2.1-or-later). The source's timer takes a frame extent snapshot; the regeneration method updates the slider. This is motivation, not a reproduced FreeCAD failure or a claim about the correct upstream policy. The issue's reported dev build is not FreeCAD 1.1.3.
Independent synthetic CPU model (Python 3.12.16, standard library), no upstream source redistributed or executed. Frame identities and timestamps are defined by contract.json. All payloads are identical deliberately. Positive reference: explicit sequence enumeration; candidate: modular arithmetic; audit: iterative wrap and receipt checks.
- 28,224 labels, 141,120 receipt checks, 0 oracle disagreements. Current-generation reference accepted 28,224/28,224.
- Synthetic retained extent disagreed on 18,146 labels. Whether a stale extent is reachable in the real application is HOLD.
- Index-only checking admitted 28,224 old-generation receipts and 14,112 wrong-timestamp receipts, despite identical payloads; strict generation/index/timestamp identity rejected them.
- Endpoint contracts differ: 70/70 inclusive cycles visit the final frame; 0/56 half-open cycles do. Both are internally consistent; application intent must be validated rather than assumed.
Native FreeCAD/solver/playback/performance/physical geometry: HOLD. No GPU or local machine used.
Replay (Windows: use python; Linux: python or python3): run python freeze.py, python probe.py, python audit.py. Then python -O with all three scripts. baseline.sha lists exact deterministic files; audit.py prints expected audit.json. The compact ZIP regenerates raw results rather than carrying them.
Self-authored scripts and synthetic results may be reused under MIT; the referenced upstream source remains under its own license and is not included. 

[Download compact replay ZIP](archive.zip). SHA-256: `64ad2eafcc1304d61707ab59064f56b112474e56031daf305f36af6a5630c290` (6535 bytes).
