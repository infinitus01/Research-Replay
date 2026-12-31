# Animation Timebase Identity R1

A newly authored exact rational model, **not** native FreeCAD reproduction. No video was generated. Original project: https://github.com/FreeCAD/FreeCAD ; unconfirmed issue https://github.com/FreeCAD/FreeCAD/issues/35335 ; version reference https://github.com/FreeCAD/FreeCAD/commit/bdfd04f951df2520c80ef7229a83e37b1d89d4a2 . The reference describes independent simulation step and export FPS; no upstream code is copied/executed. 

Frozen synthetic model separates source duration T, sample step, FPS, half-open versus closed endpoints (closed appends T), final display timestamp (N−1)/FPS, total display duration N/FPS. Thus a 10 s source sampled every .01 s half-open has 1000 frames, which at 30 fps display for 33 1/3 s. This could be intentional slow motion; it is only a mismatch when a 10 s presentation is declared. A closed sample sequence includes 1001 frames; exact endpoint timestamp, display duration and source span are distinct.

Across 240 combinations, 232 literal display durations and 234 last timestamps differ from source T; that is not 232 software defects. Second independent model uses same first/last image, FPS and frame number, but source-time mapping T*q vs T*q². Across 552 clip settings ×3 event thresholds = 1656 comparisons, mapping differs 1656 and first sampled event time differs 1584. Under explicit sample convention, event time is where the first sampled monotone trace crosses threshold, not the continuous event. These are not 1656 independent clips. Fixed source endpoints and frame count do not fix the internal timeline.

Independent arithmetic uses ceiling T/dt, and integer lower bound for square root. All 1896 rows and their fields matched. Original issue/native/244/GPU still HOLD. No performance claim.

Replay: Python 3 standard library, `python solve.py` then `python audit.py`. Also `python -I -O solve.py` and `python -I -O audit.py`. MANIFEST.json contains each member hash for the full package; CSV regenerated exactly for the compact public version. Frozen outputs and independently reconstructed expectations are separately stored.

Archive SHA-256: `4c87cc7dc1e9981214b574137da9b1e441b518e8a9b04313c599cd158e6b1daf` ([download archive.zip](archive.zip)).
