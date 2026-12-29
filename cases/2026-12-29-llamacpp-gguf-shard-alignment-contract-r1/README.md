# llama.cpp R1 — GGUF shard alignment contract

- Original project: [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- Candidate: [PR #36147](https://github.com/ggml-org/llama.cpp/pull/36147), frozen [base](https://github.com/ggml-org/llama.cpp/tree/e87e6459b5c1c7cb0e4262b47b70b84c98eb032c) and [head](https://github.com/RanoGames/llama.cpp/tree/1d07a53f7f2f2427cce9a64bc7185aafb1e2ad61).
- Evidence: synthetic GGUF v3 LE F32 byte-level writer/parser, source-derived CPU experiment; 1,728 filesets × 7 variants, 3,888 shards and 6,624 tensor records per variant.

Old configuration: 654 filesets fail; 1,134 tensors in structurally valid, in-bounds shards read incorrect values. Candidate: 0 failures. With zero-valued data, 1,342 tensors have a wrong offset yet equal values. Correct metadata alone without physical alignment still fails 1,236 filesets. Independent closed-form placement/identity audit: 774,144 fields + 31,104 status/hash gates, normal/-O exact. See ROOT_AUDIT.md in the archive for the retained prefreeze missing-padding negative-control metadata ambiguity and its separately clarified evaluation; primary raw bytes unchanged.

## Download and replay
[archive.zip](archive.zip) — 20,898 bytes; SHA-256 `269f7a50f2c9d5039a11d920bc44fd96fbdb5b6b71dfd978c4f51f92a6758b80`.

Extract and run `python replay.py` (Windows/Linux, Python 3 stdlib). Manifest, source pins, MIT source license attribution, raw output hashes, primary and separate independent oracles are provided. Clean extraction replay verified. Upstream source not included or executed.

**PASS within the finite source-derived benchmark.** Native GGUF, quantized models, big-endian runtime, full model correctness, speed and GPU remain HOLD. No claim about current upstream HEAD or a merged fix.

繁中：分片檔即使形狀與檔案邊界正確，也可能把 padding 當成真正權重。讀值相同不等於位置正確；本輪是自寫位元組重播，非原生模型驗證。
