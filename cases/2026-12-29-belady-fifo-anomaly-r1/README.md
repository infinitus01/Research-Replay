# Belady FIFO anomaly R1 (2026-12-29)

Original paper: L. A. Belady, R. A. Nelson, G. S. Shedler (1969), [IBM research abstract](https://research.ibm.com/publications/an-anomaly-in-space-time-characteristics-of-certain-programs-running-in-a-paging-machine), DOI [10.1145/363011.363155](https://doi.org/10.1145/363011.363155). Full text was unavailable; no paper text or historical experiment data is included. This is independently authored mathematical CPU analysis of five equal-sized page IDs and initially empty FIFO/LRU caches, not a reproduction of machine runtime.

Results: 136 exact dynamic program cells crosschecked by a second representation, plus 22,980 canonical traces through length 9 via direct timestamp simulation. The 3→4 FIFO comparison first shows an anomaly at 12 references (9→10 misses); at 16 references the maximum difference is 2 (11→13). LRU negative control shows no positive difference. Scope lengths 0–16, 5 IDs, adjacent capacities 1–5. Native SSD/KV/GPU timing HOLD. No upstream code used.

[Download archive.zip](archive.zip) — 8767 bytes, SHA-256 `ac127cccb946d16ad23515df8bed2d1006fd7822edd5b94bcde3fb715ea9730c`.

Extract, then run `python replay.py` on Windows/Linux Python 3.12 (stdlib only); normal and `-O` and clean-directory ZIP replay verified. See the included Traditional Chinese report. All generated data and code are independent; original publication remains copyrighted. No claim of novelty or original-experiment replication.
