# llama.cpp schema forbidden-key prefix R1

🟨✔ 固定受影響源規則的有限形式語言、獨立辨識器與負對照通過；原生 GBNF、完整 JSON 語義仍 HOLD。

## 原始來源
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — MIT, original copyright/license retained in ZIP.
- [Issue #35988](https://github.com/ggml-org/llama.cpp/issues/35988) — open report, not an official fix.
- [Affected revision 0376b39](https://github.com/ggml-org/llama.cpp/commit/0376b39f91ade6d482b3a863771cb18114c6fa9e)
- [Pinned function](https://github.com/ggml-org/llama.cpp/blob/0376b39f91ade6d482b3a863771cb18114c6fa9e/common/json-schema-to-grammar.cpp#L668-L710)

## 結果
134 unique forbidden sets / 402 ordered cases. Source-derived grammar: 80,043 probes, 339 false rejects, 0 false accepts; 3 singleton-empty ordered cases HOLD. Conditional optional plus explicit root-only boundary model: 80,232/80,232 exact; unconditional optional false accepts 495. Root independent 575-set/146,625-probe binary language calculation confirms the conceptual prefix error. Both normal and optimized replay reject altered results.

These are restricted ASCII-key mathematical models, **not native parser, Unicode/escapes, JSON schema semantics, or performance validation**. No upstream modification.

## 重播
[下載原始證據及根代理複核 ZIP](archive.zip) — 81,243 bytes; SHA-256 `b1fc64e0d44a6c28e23a812df6800e21d7657b04d643886dd0b568a491a82172`.

Extract; verify `PUBLIC_MANIFEST.json` and original `manifest.json`; then use Python standard library:
```sh
sha256sum -c frozen.sha256
python candidate.py > new_candidate.json
python review.py new_candidate.json
python -O candidate.py > new_candidate_optimized.json
python -O review.py new_candidate_optimized.json
python root_audit/analytic.py
```
See REPORT.md and root_audit/receipt.md. Original 28 archive members preserved byte-for-byte, extra root evidence separately added.
