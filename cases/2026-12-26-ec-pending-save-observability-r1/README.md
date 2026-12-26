# vLLM EC R1 — 快取存在與可讀性 / Pending-save observability

- 原始專案 / Original project: [vLLM](https://github.com/vllm-project/vllm)
- 原始修訂 / Original PR: [#76964](https://github.com/vllm-project/vllm/pull/76964)
- 固定來源 / Pinned revision: [928e3447a8990dd8a60aeaca20952627f7534c4c](https://github.com/vllm-project/vllm/tree/928e3447a8990dd8a60aeaca20952627f7534c4c)
- 證據 / Evidence: [Download ZIP](archive.zip) — 185,520 bytes, SHA-256 `f98dab4b24865d037ee2f764ead377a54352ce958b9e6088ad691318ce85c24b`.

**PASS (limited synthetic CPU contract)**: 1,171,968 finite scheduling tuples across 34 layouts, independently replayed; 22,664 pending blocks (8,984 prefix progress and 13,680 zero progress). An immediate-reencode baseline schedules 9,412 pending image encodes; a hypothetical pending-as-ready policy schedules 14,626 unreadable load actions, new rule zero. 384 abstract lifecycle traces. Separate root pre-result grid: 2,358,720 tuples, zero mismatches with token-exact prefix oracle. Counts are model actions/cases, not field frequencies.

**HOLD**: actual vLLM native GPU/worker/transport, allocator/concurrency, invalid local inputs, real latency and end-to-end output equivalence, progress with missing completion. Source-derived bounded model only. The upstream author's performance claims are not independently reproduced.

## Replay

Unzip archive, enter EC_Pending_Save_R1_Public, run `python review.py`, then `cd root_independent` and `python audit.py` (Windows/Linux Python 3 stdlib). Verify hashes with Linux `sha256sum -c MANIFEST.sha256` or Python/PowerShell SHA-256. Original child and root logs, fixtures, source files and Apache-2.0 license included; copyright notices retained. See ROOT_AUDIT.md and README.md for precise scope; ROOT_AUDIT.md records later independent review.

No upstream code executed or modified. No model download or GPU run.
