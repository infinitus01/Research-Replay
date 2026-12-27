# SolidCraft R1 — web STEP rebuild

🟡✓ 實際網頁版 v0.74.0 建模、STEP 交叉驗收及時間線重建（有限案例）PASS。

- [Original project: Tangency Labs SolidCraft](https://github.com/tangency-labs/solidcraft)
- [Official release v0.74.0](https://github.com/tangency-labs/solidcraft/releases/tag/v0.74.0), [release tag source commit](https://github.com/tangency-labs/solidcraft/commit/65d831b41fe8661bf5683c80266a86f9333499a2), [official web app](https://app.solidcraft.io/). Visible app version=v0.74.0, web binary identity to release source not verified.
- [Download original STEP/sc and replay ZIP](SolidCraft_R1_replay.zip) (48,544 bytes), SHA-256 `33e8d1020f55eacb0bbb08dc650f872f95e5d9b0e78a6977b81f30b87aea94f1`.

Actual browser on Windows/RTX3090. Created 120×80 mm part with R6 hole relative center (30,30); changed thickness 10→15, then added single long top-back edge fillet R2 and changed upstream thickness 15→10. Actual four AP242 STEP exports validated with independent FreeCAD 1.0.0 Part API: valid single solid, bbox, through-hole geometry/position, analytic volume, and fillet radius plus axis position. Four exports PASS; 2 correct + 6 corrupted FreeCAD fixture controls 8/8. Zero extrusion and R1000 fillet disabled commit in the actual browser; no textual error observed. Original sketch was not fully constrained.

| Case | Volume mm³ |
|---|---:|
| Plain 10 | 94869.0266447 |
| Plain 15 | 142303.5399671 |
| R2 fillet 15 | 142200.5310855 |
| R2 fillet rebuilt 10 | 94766.0177631 |

A particularly interesting result: saved editable .sc retains original selected edge point z=15 and symbolic edge name F2:side:l3|F2:top, while rebuilt STEP contains R2 curve axis z=8, correct for new thickness 10. This is observed geometry and metadata, not proof of exact internal resolver or universal topology stability. Earlier cloud WebGL2 and CLI acquisition blockers do not imply software failure. Reopening .sc, fully constrained sketch, native desktop/CLI/MCP, complex topological changes, other formats, performance and production readiness remain HOLD.

## Replay

Extract ZIP and verify `sha256sum -c SHA256SUMS`. Actual web exports are under web/; controls under fixtures/ (not SolidCraft outputs). Use installed FreeCAD 1.0.0 Part Python bindings, e.g. Debian system Python:
`PYTHONPATH=/usr/lib/freecad-python3/lib /usr/bin/python3 replay.py > result.jsonl`
`PYTHONPATH=/usr/lib/freecad-python3/lib /usr/bin/python3 -O replay.py > result-opt.jsonl`.
Compare receipts with replay_normal.jsonl and replay_optimized.jsonl. Both recorded outputs identical. Read WEB_REPORT.md and CONTRACT.md in ZIP for exact tolerances, limitations and original export hashes. Replaying verifies exported file geometry and stored edit history, not automatic re-execution of browser actions.
