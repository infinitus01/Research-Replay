# vLLM R1 — Synthetic rejection empty residual

- Upstream project: [vLLM](https://github.com/vllm-project/vllm).
- Original [PR #75767](https://github.com/vllm-project/vllm/pull/75767), **closed unmerged** when checked.
- Pinned [base](https://github.com/vllm-project/vllm/commit/8efc49d6189fd310334e8f2fd21c3d1511b9f4e6), [candidate](https://github.com/vllm-project/vllm/commit/1cc9ece5eb276d039b3fb2b70e7eadeee5ccebf4).
- [Download archive.zip](archive.zip), 55,619 bytes. SHA-256: `d63fb7324d59c7775b5bf88a3b744f8fcb77b826da54552793a9650953e95935`.

Source-derived CPU surrogate (integer mass 4, vocabulary 4; two rejection modes, 3 blocks, 2 priorities): 35,280 cases, 28,704 eligible, 6,576 standard out-of-contract. Old 378 identity failures (198 forbidden target-support), candidate 0. Always argmax 270 identity failures despite legal support; unconditional fallback 16,032 gate failures. 24 controls distinguish computed-empty FP32 and exact residual. Frozen reference + source-semantic comparison: 1,587,600 fields, 0 unexplained mismatches, normal/-O clean replay. Native Triton/CUDA, sampling distribution, real model and performance **HOLD**. Does not establish upstream merge or official fix.

Linux/macOS: verify with `sha256sum archive.zip` (macOS `shasum -a 256 archive.zip`); unzip into a new directory and run `sh replay.sh` with Python 3. Windows: use `Get-FileHash -Algorithm SHA256 archive.zip`, extract to a new folder, then run the same replay in WSL or Git Bash with Python 3. Raw tables are generated and hash-verified, not provided as large duplicate files. The archive retains source snapshots and the upstream Apache-2.0 license, independent test code and report.
