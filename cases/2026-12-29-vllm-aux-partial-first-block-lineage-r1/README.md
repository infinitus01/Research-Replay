# vLLM aux-output partial first-block lineage R1 (2026-12-29)

Origin: [vLLM](https://github.com/vllm-project/vllm), [PR #78596](https://github.com/vllm-project/vllm/pull/78596), [base](https://github.com/vllm-project/vllm/tree/bf69380b3c5b0439741231c61ebb547e59727bea), [candidate](https://github.com/aoshen02/vllm/tree/1ced627bdc16e27a25280ad05495f51e0836b10d). Upstream Apache-2.0; these are independent Python logical models, not imported upstream implementation. The source files were reviewed read-only and pinned git blob SHAs checked:
- worker.py: c35bf05c227d81b8dbd1c145bb347a613aacd10a -> 05a69dc767e9990bc74f65c14fa7b30cbca4c170
- routed_experts.py: 86a51dee427811089b59decdd667969d2cd01386 -> 7e6663f177e379fd0cf865c4897030a6b46f1757
- tests/distributed/aux_output_connector/test_store.py: e66870e8533e1482dc997f4ad47eacbba3475a07
- LICENSE: 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64

Contract: unique synthetic accepted row IDs; block sizes 2,4,8, two initial block indices, offsets 0,1,B-1, lengths 1,2,B,B+1, 1-3 captures, arbitrary earlier sampling and final sampling, keys none/all/delayed prefix. Duplicate B=2 parameter labels retained. No eviction, concurrency or rejection in main grid. Independent oracle frozen before primary computes accumulated contiguous row IDs without any cache; independent publication audit uses interval intersection. Old path rounds initial capture up; candidate retains partial first block privately; complete keyed blocks can be shared. No assumption that a key implies the corresponding auxiliary output exists.

Results: 15,768 labeled schedules. Old output failures 5,568 (3,390 missing store, 2,178 missing buffer); candidate 0 output or full-block publication failures. Mutant partial publication violates block contract in 5,116 labels (diagnostic mutant simulates forbidden write; actual upstream publisher rejects malformed full-block writes), premature free 5,322 output failures. All 12 source-derived author parameter control schedules pass candidate surrogate, including all-rejected intermediate step; this is not execution of author's pytest. Candidate final 3,138 transient stale completed partials are not a leak: cleanup can occur on the next publication pass; retain-forever mutant 10,236, explicit one extra step control separates them. Teardown clears request-private logical records; no actual allocator/byte measurements.

PASS: source-derived candidate within frozen logical scope. FAIL: source-derived old row delivery. HOLD: native vLLM, GPU, memory allocator, concurrency, speculative async scheduling beyond controls, external store/eviction, throughput. Not a production patch or performance benchmark.

Run `python replay.py` or `python -O replay.py` after extraction. Both regenerate all outputs, compare committed SHA-256, and validate the full row oracle, publication audit, 12 controls and retention witness. No third-party dependencies. No external network access required.

At 2026-12-29 14:37 Taipei, the public PR metadata was rechecked: PR closed/merged, current base 435d0b6e032d4b4f36589b93774c0b8d806c1bef and head e1f8e913683d0ce1ee12e53a971ca448ee8c4933 differ from the frozen pins. This experiment intentionally verifies only the earlier frozen revision; the merged revision is NOT validated by it.

Archive: [download archive.zip](archive.zip). SHA-256 `815fce602b2cb58aeafa6c1bfb28963eeae1e552d7bbc398867dc4ae4be5b7b5`.
