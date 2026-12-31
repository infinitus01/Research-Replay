# Assembly occurrence / undo–redo identity R1

Independent, synthetic CPU validation of an assembly contract; **not** a reproduction of or fix for the native reported issue. No native FreeCAD test, GPU, or real assembly/rendering.

- Original project: https://github.com/FreeCAD/FreeCAD
- Open report, unconfirmed: https://github.com/FreeCAD/FreeCAD/issues/35375
- Report-cited public commit: https://github.com/FreeCAD/FreeCAD/commit/11c2760696b3a373d3335c01e2dfa7c45fe1f876 (not a fix, the report mentions a local branch)
- All code and data here are newly authored, not copied from upstream. Upstream FreeCAD license is separate. This experiment uses only standard Python.

Two prototype IDs P/Q intentionally share geometry. Two parent occurrences share origin. The deliberately lossy visible pose set is not an actual renderer. All 625 initial four-slot vectors, 2,000 valid insertion settings, five stages, five alternatives give 50,000 rows. Duplicate/old branch each fail identity and BOM in 2,000 cases while visible sets stay identical. Wrong path fails identity in 2,000 while BOM/render remain equal. Stale render affects 432 of 2,000 redo cases; remaining 1,568 happen to match because the inserted pose is already covered. Snapshot audit uses independent dictionary reconstruction and analytic count 4×4×3³=432. All 50,000 rows and 200,000 gates verified. Not claims about actual CAD, production safety, or transaction persistence.

Replay: `python solve.py` then `python audit.py` (Python 3 standard library), including `python -I -O` mode. Compare generated rows.csv, summary.json, audit.json to MANIFEST.json. Public archive stores deterministic replay hashes rather than large CSV; full private archive preserves raw rows. Geometry, identity and BOM must remain distinct. 

Archive SHA-256: `b52c26198df0b79c88ab908930b285678966f23514058c5323d555d566cf67fd` ([download archive.zip](archive.zip)).
