# Measurement Intent Contract R1

[Download compact replay ZIP](archive.zip) — 19,121 bytes, SHA-256 `71c7c0c8066fc57339faf8331691d5a28113e19f54c0a1423c9870ae0043715b`. Includes original frozen synthetic model, solver, independent audit, original results summaries, verification digests. Regenerates the full original CSVs; this compact ZIP is not the full raw archive. Full private evidence archive SHA-256 `d24f1d6dc6c620314547363e9b144d9dc8b1f63a353ef2b5054d9fc548056ac4` (1,063,461 bytes).

## Upstream evidence
- Original project [FreeCAD](https://github.com/FreeCAD/FreeCAD), [PR #31149](https://github.com/FreeCAD/FreeCAD/pull/31149), closed unmerged, not a released native feature.
- [Fixed source revision](https://github.com/Krrish777/FreeCAD/blob/143babe2fb56632c25925f380a75d53f72602e74/src/Mod/Measure/App/MeasureDistance.cpp), blob `396c5fc3044e52ec38ce2141765612212329cd9c`, LGPL-2.1 upstream [license](https://github.com/Krrish777/FreeCAD/blob/143babe2fb56632c25925f380a75d53f72602e74/LICENSE). No upstream code copied or executed.

## Independent finite synthetic test
425 coplanar circle pairs; 10,200 requests; 169,320 receipts: 9,360 PASS, 94,440 FAIL, 65,520 UNKNOWN. Separate 62 preflight controls. In 179 of 425 pairs, different measurement modes can produce the same number even excluding the already-equivalent exterior-separation modes. Independent exact radial interval and topology oracle verified all rows; 5 tamper controls rejected; normal and isolated optimized replays each 6/6 byte-identical. A geometrically equal value is not proof of equal measurement intent. Native CAD/actual geometry/manufacturing HOLD.

Extract ZIP to an empty directory; Python 3 stdlib only:

```sh
python -I solve.py
python -I audit.py
python verify_generated.py
```

Check the generated six digests. No dependencies to install. See [Traditional Chinese report](REPORT_zh-TW.md) for definitions and limitations. Original code and synthetic data only.
