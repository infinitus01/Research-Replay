# llama.cpp lazy-load progress contract R1 (CPU synthetic)
2026-12-30. Original project: https://github.com/ggml-org/llama.cpp
Original open proposal (not merged at source check): https://github.com/ggml-org/llama.cpp/pull/35429
Pinned prior version: https://github.com/ggml-org/llama.cpp/commit/58b4833a34600790b5daa4ef51e6c165b496bd41
Pinned proposed version: https://github.com/Seen-Tomorrow/llama.cpp/commit/4a80eb235436979f7344e80a2de4c48451304788
Source read-only; upstream MIT. This archive contains self-written finite arithmetic/state model, no upstream source or model weights.

Scope: four positive-size labelled tensors (1,2,5,11), one absent weight, all 120 orders, all 16 lazy masks, 16 context partitions, both check_tensors values: 61,440 finite cases. Exact prefix-set oracle frozen before candidate. Primary float32 accounting and context-boundary cleanup trace; independent artifact checker. This is not native runtime, model quality, physical I/O or residency. The submitted patch is not merged. Source assumptions include static lazy mask and declared sizes; no assertion that unusual context boundaries or inconsistent metadata are reachable in upstream runtime.

- Candidate 61,440/61,440 matched reference, old global progress mismatched eager-domain definition in 24,960 cases (40,320 callbacks); this is a contract distinction, not generic old-loader failure.
- A gate that finalized at eager completion would be premature in 10,824 cases with a context boundary. 15,360 cases have eager completion before global accounting.
- Old and candidate differ in label-specific callback cancellation observations for 28,800 cases where lazy callbacks are suppressed; no claim about actual cancellation time. check_tensors=true 30,720 cases exactly matched old transcript; all-lazy 1,920 cases have no intermediate candidate callback, only cleanup terminal.
- Example: lazy 11-byte label first, 8 eager bytes remaining. Before first eager transfer, old global progress 57.8947%, candidate eager 0%. Both complete their own accounting domains. A displayed fraction cannot prove availability/readiness.
- Deliberate inconsistent metadata (18 declared lazy vs 11 actual lazy) saturates display at 1.0 while global cleanup is not yet eligible. This is a mathematical failure control, not a proven native reachable state.
- In our toy, an absent-only context after all bytes can yield more terminal callbacks (6,144 additional). No assertion whether such a native call occurs.
- PASS_CPU_SYNTHETIC, NATIVE/HARDWARE HOLD; no GPU, 244, upstream modifications.

Replay on Linux/Windows with Python 3.12 stdlib:
python oracle.py
python primary.py > result.replay.json
Compare result.replay.json to result.json (known expected snapshot). If using audit.py, result.json is already included; it independently checks generated observation JSONL and original expected JSONL against expected result snapshot.
python audit.py
Also run python -O oracle.py; python -O primary.py > result.replay.json; python -O audit.py.
Generated JSONL omitted from compact ZIP and regenerated deterministically. See frozen.hash (contract/oracle/expected output hashes) and SHA256SUMS for actual packaged files. Different implementation/platform floating behavior must be checked rather than assuming bitwise equivalence.

[Download the compact replay ZIP](archive.zip) — SHA-256 `25c6ea839bc48f6824b52ffe11e13f6c16bea6c85de89540f648bb0ffb8aa42d`.
