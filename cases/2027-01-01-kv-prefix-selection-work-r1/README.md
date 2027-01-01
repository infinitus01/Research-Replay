# Ordered Selection Work R1 (synthetic, 2027-01-01)

**Scope:** normal immutable fabricated inventory cards, not a vLLM test, bug reproduction, security assessment, or measured inference optimization.

Inspiration: [vLLM project](https://github.com/vllm-project/vllm), [draft proposal #79284](https://github.com/vllm-project/vllm/pull/79284); fixed [base](https://github.com/vllm-project/vllm/commit/04eaaa35cab637a65c5d659ab188c4c0a61fe6c7), [proposal head](https://github.com/vllm-project/vllm/commit/744514871a72954ed03d234c825ae6d0c38cef6d). No upstream code copied or executed. Upstream original performance claims are not independently verified here. The code is independent original toy code (MIT).

Four fixed distinct card IDs and three binary predicates: live, eligible, normal request mask. All 15 intervals (including empty) exercised. For normal immutable data, shared static filtering and separate request filtering preserve identity and order. Across 61,440 single comparisons and 65,536 two-request comparisons, the independent bitset oracle found zero identity/order mismatches. A negative control counts 2,358 pairs with the same result count but different selected identities.

Abstract short-circuit flag reads for two full-range requests: direct 917,504; shared 524,288 (42.86% fewer). Shared filtering also creates 65,536 index entries and visits 131,072 index entries; these are separate operations, not measurements of total effort, elapsed time, power, or hardware access. No conclusion on real KV cache, native vLLM, GPU, or 244 (HOLD).

Python 3.12.16 only (standard library). Windows or Linux: unpack archive, run `python solve.py` and `python audit.py` (also `python -I -O audit.py`), and compare generated CSV/JSON hashes with OUTPUT_SHA256. Files are entirely synthetic, no network access.

## Archive receipt

Public replay ZIP: [archive.zip](archive.zip), 7,054 bytes, SHA-256 `5aafaea7eccc5f85bdeeb9be37d185f798f85bbf6a6a9a33679164c7b6b8cead`.
Raw synthetic rows regenerate exactly from the bundled solver; output hashes included. Clean ordinary and optimized Python replays passed; a changed synthetic output identity was rejected by both. No upstream native or hardware execution.
