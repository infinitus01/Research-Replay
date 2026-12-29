# llama.cpp Jinja UTF-8 empty-string replace R1

Original: https://github.com/ggml-org/llama.cpp — PR https://github.com/ggml-org/llama.cpp/pull/36183
Fixed base https://github.com/ggml-org/llama.cpp/commit/4ce0974e706b419540b3b3e94d08210963761654
Fixed proposed head https://github.com/Xuhang0607/llama.cpp/commit/ab4e0845d6f1b3a9067f2c2b1d81468c27c07991
Source blob pins and MIT license blob in contract.json. Source read only; this is independently written test code, not redistributed upstream code.

CPU logical model, 126,045 valid Unicode cases: old byte-boundary model 73,520 incorrect and invalid UTF-8; proposed code-point-boundary model 0 incorrect and invalid. Four deliberately wrong controls: byte count 46,172; approximate grapheme grouping 47,790; omit final boundary 46,680; discard unprocessed suffix 42,952. The controls may all decode as valid UTF-8 but still be incorrect.

For the input "中éa", replacing empty string with "-" must give "-中-é-a-" without a count limit and "-中-éa" with count 2. Combining marks and ZWJ are separate Unicode code points; this is not visual-grapheme segmentation.

Native llama.cpp Jinja runtime, malformed UTF-8, resource/overflow stress, tokenizer and GPU remain HOLD. These counts are finite source-derived Python simulations, not a native PR test.

## Replay (Python 3, Windows/Linux)

Extract archive into an empty directory, then `python replay.py` or `python -O replay.py`. The compact archive regenerates full CSVs and compares SHA-256; the full package includes both result CSVs.

Compact ZIP SHA-256: `2ade4560d020571577b7166c0ef5b2562471fdebd7ea8e4f3f86d22246842ad4` (5,612 bytes). [Download archive.zip](archive.zip).
