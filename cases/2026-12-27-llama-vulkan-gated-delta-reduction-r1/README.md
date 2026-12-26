# llama.cpp Vulkan R1 — gated delta reduction

## 原始出處 / Upstream
- [Original llama.cpp project](https://github.com/ggml-org/llama.cpp)
- [PR #35618](https://github.com/ggml-org/llama.cpp/pull/35618)
- [Fixed revision a08d6ab7](https://github.com/ggml-org/llama.cpp/commit/a08d6ab729313aececdd998b2c803edce9600b87)
- [Parent 358311e5](https://github.com/ggml-org/llama.cpp/commit/358311e5fea241d3d7ab045218a7d758f88ca475)
- MIT license and complete original shader bytes for both revisions included.

🟨✔ [Download replay archive](archive.zip) (416,111 bytes).

SHA-256: `dc564a9112c5a502f843be32c4e81ede1ecbb273631188c00128243855d68419`

## Evidence / 結果
- Old output dot(q, g*s + delta*k), new dot(q,g*s) + delta*dot(q,k), including scale. In exact arithmetic, 176 synthetic trajectories / 572 tokens / 3,068 column outputs and 19,084 state values per version all agree.
- Explicit non-fused binary32 XOR reduction model: 604/3,068 outputs differ in both bits and numerical value, while stored state and delta are identical in this model. New output closer to exact in 379, old in 225, tie 2,464. Alternative reduction order changes some states, deltas and outputs. Not a native GPU benchmark.
- Independent root pre-result exact dyadic recurrence: 3,584 trajectories, 28,672 two-column token cases, zero difference; all four mutants show differences. Explicit binary32 witness old output 0 vs factored 2, same rounded states (exact real output 2). No assertion about compiler FMA behavior.
- Candidate four mutants detected as expected, original shader/source hashes and normal/-O fresh replay verified, corrupted output rejected both modes.

**HOLD:** actual Vulkan, GPU reduction instruction order/FMA, real FLOAT_TYPE, REPLAY/stride/snapshot, specific GPU/driver, throughput and actual model accuracy.

## Replay
Extract into empty directory. Python stdlib only, no install:
```sh
python verify_public.py
```
For full access to every original member:
```sh
python restore_original_members.py
```
Two redundant original JSONs are stored as reversible deltas to reduce the ZIP size; the restoration is byte-exact, checked against the unchanged original manifest. All original evidence is included or losslessly recoverable, not omitted. Inspect REPORT.md, ROOT_AUDIT.md, contract.json, manifest.json, SHA256SUMS. Original unmodified candidate ZIP retained privately (SHA-256 `d2c64ec29d9f90719d5574e45fc712fb618c7ac2320c310f73845384a1b4014a`).
