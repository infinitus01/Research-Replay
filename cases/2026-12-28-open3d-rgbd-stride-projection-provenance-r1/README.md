# Open3D RGBD stride projection provenance R1

Original project: [isl-org/Open3D](https://github.com/isl-org/Open3D), [open feature PR #7662](https://github.com/isl-org/Open3D/pull/7662), [issue #5836](https://github.com/isl-org/Open3D/issues/5836).
Pinned [baseline](https://github.com/isl-org/Open3D/commit/d40a92d1f0631093bb624a79da2f56242b1be72b) and [proposed head](https://github.com/JohnAdib/Open3D/commit/a385928f3306dc25deb56d77a5ddbf28e6f7e5b9). MIT license retained. This is an independently implemented source-derived CPU experiment, not native Open3D or a production defect reproduction.

14,400 frozen cases; 27,996 emitted sample rows (13,656 valid and 14,340 invalid placeholders), zero candidate/independent oracle mismatches; 2,400 stride-1 parity. Independent root forward re-projection and color lineage audited all 55,992 candidate+oracle rows. Three distinct error mechanisms: constructed floor allocation 5,664 cases; compressed original-pixel coordinates 1,488; color stepping by one rather than stride 960. Invalid-drop and forward-extrinsic mutations also detected. Legacy RGBA channel selection (0,1,3) retained, not an assertion that it is conventional RGB. No previous native strided RGBD API. No real camera, native C++/Python binding, +Inf/malformed shape, registration accuracy or performance claim; HOLD.

[Download ZIP](archive.zip), size 356,175 bytes, SHA-256 `ba0da564af0502a05f79d5def87b44b875be2309889607f321b893a02d4489a4`.

Unzip to a new directory. From archive root: `python verify.py .`, `python -O verify.py .`, `python run.py replay.jsonl > replay_summary.json`, compare the replay byte-for-byte against raw.jsonl / summary.json, then `python root_audit/independent_oracle.py raw.jsonl`. Normal and optimized root summaries agree. Check `ROOT_SHA256SUMS` for the additional independent audit. No installation/GPU required.
