# Simulation Playback Time Contract R1
Original project: [FreeCAD](https://github.com/FreeCAD/FreeCAD).
Open UX request: [#35335](https://github.com/FreeCAD/FreeCAD/issues/35335).
Source pinned: [d95be81](https://github.com/FreeCAD/FreeCAD/blob/d95be81f18768de0d6573f20e8c8c571cd732362/src/Mod/Assembly/CommandCreateSimulation.py) (source LGPL-2.1-or-later; only original Python standard-library mathematical study included).
No native FreeCAD or video encoder was run. Source describes saving solver frames separately from frame rate; the reporter's experience is not proof of a defect.
Our exact finite CPU test: 1,680 combinations, 1,456 exact-duration, 1,140 both exact duration and sampled endpoints, of which 332 omit at least one solver sample. The 1 s, 0.01 s, closed, 30 fps endpoint-locked case has 101 unique solver poses but displays just 30, missing 71. Last PTS is 29/30 s; total hold duration is 1 s. Omitted pose identity could contain a transient event. Endpoint lock means first/last available *samples*, not guaranteed real continuous endpoint. Repeated poses may be equivalent for a different contract. No claim all missing events physically important.
Audit separately enumerates explicit solver timestamps, display bins and nearest pose. All finite rows verified. Native CAD, physics, codec actual duration and continuous motion HOLD.
Replay in the extracted directory: python solve.py; python audit.py; verify SHA256SUMS (on Windows Get-FileHash per file). Python 3.12.16 used. No external dependencies. Own code and generated data may be redistributed under MIT.
