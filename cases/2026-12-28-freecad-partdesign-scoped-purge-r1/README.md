# FreeCAD PartDesign Scoped Purge R1

**PASS (bounded source-derived CPU model); HOLD (native FreeCAD, Qt, OCC, GUI and actual geometry).**

## Original project and fixed sources
- Project: [FreeCAD](https://github.com/FreeCAD/FreeCAD)
- Original [PR #35272](https://github.com/FreeCAD/FreeCAD/pull/35272), merged 2026-12-27 UTC.
- [Base f1fb305943948d8ca463593315b803bf82970846](https://github.com/FreeCAD/FreeCAD/commit/f1fb305943948d8ca463593315b803bf82970846)
- [Merged 034624c10f1227f1c50b8f97550d074c3feb9f73](https://github.com/FreeCAD/FreeCAD/commit/034624c10f1227f1c50b8f97550d074c3feb9f73)

The upstream text snapshots retain original LGPL-2.1-or-later notices and license. This case's synthetic probes are not a patch to upstream.

## Results
In a frozen four-object model, test all 1,536 cases across dirty mask, parent mask, validity, blocked state and lengths; six variants:
- old whole-document purge before validity: 582 behavior differences (360 dirty, 222 recompute), 148 changed height vectors.
- candidate validity-first, active-only purge: 0 mismatch against independent closed-form oracle.
- 434 of the 582 differences had exactly the same final heights.
- 768 blocked cases agreed in this finite contract.
- Negative controls scoped-before-valid 192, whole-after-valid 222, no-purge 192, omitted-parent-touch 222 mismatches.

All accepted/rejected outcomes are identical by fixed validity construction. These are enumerated synthetic cases, not native occurrence rates. Independent root bitmask evaluator matched all 9,216 strategy records. The three upstream-test-intent witnesses are abstract only. No actual FreeCAD/OCC, dependency scheduling, transaction, geometry, or performance claim; no GPU.

## Replay
[Original verified archive.zip](archive.zip), 42,584 bytes.
SHA-256: `58001bc728887b3c3828e8489b3d888587ae836462a8b4565f59ba8df8eae80d`

Extract and run `sh replay.sh` with Python 3 + sha256sum + diff (Linux, or Windows with WSL/Git Bash). The archive replays all 15 manifest files and normal / -O outputs. On Windows PowerShell `Get-FileHash archive.zip -Algorithm SHA256` verifies archive integrity. The supplementary [root_audit.py](root_audit.py) reads the original archive directly and independently checks every keyed strategy result; `python root_audit.py archive.zip`.

原始專案、修改前後來源、驗算數據與限制均收錄。原生 FreeCAD / GUI / OCC 仍 HOLD；沒有修改或向上游提交。
