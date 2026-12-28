# llama.cpp Jinja 字串分段與大小寫狀態 R1
2026-12-28 | bounded CPU experiment, not an upstream patch

Original project: [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp), [open issue #36065](https://github.com/ggml-org/llama.cpp/issues/36065), author nawazish2; pinned source [3c13a6e30951f860e91391cc898ed1407daa3c73](https://github.com/ggml-org/llama.cpp/commit/3c13a6e30951f860e91391cc898ed1407daa3c73), MIT license preserved in primary/source/LICENSE. No upstream change or official fix. Private primary archive SHA-256 a600106e62dc51377dc603076e53c2190c03b10d59d4fd6dee5fc1d068ff4f36; curated public copy excludes the full issue JSON, preserves other entries byte-identically and regenerates the manifest. Source string.cpp Git blob 11affb0083432a4426786c9d6e1ae0390fd543e7; string.h a261f0e6c8043847814b5564402ab2cf92902cf9; LICENSE e7dca554bcb802f98408383a864404e3aa4eacca; root verified exact bytes independently.

## Question and frozen population
All strings over ASCII {a,B,space,-,tab}, lengths 0..4, all partitions (one empty vector at length0). 5,556 base instances × 2 mark modes (all0, cycle0/1/3) × 2 empty modes (none; marked5 at start and after each nonempty part) × 2 transforms (capitalize/titlecase) = 44,448. In-source contract titlecase resets only at C-locale ASCII whitespace; punctuation is not a word separator. A candidate carries case state across segments, preserves each segment's exact length/order/mark and does not trim empties. Old path uses the pinned extracted native source methods with local g++, not the full llama.cpp Jinja parser.

## Results
| Gate | Fail count (44,448) |
|---|---:|
| Old textual invariance | 17,024 |
| Candidate text / exact part vector+marks | 0 |
| Flatten into a single AND-mark segment, lineage | 41,324 |
| Flatten drops variation of marks | 31,770 |
| Remove empty parts, lineage | 22,224 |
| Reset state on empty | 8,512 |
| Force uppercase at each segment start | 17,024 |
| Python title vs source whitespace semantics (22,224 title rows only) | 5,008 |

Old capitalize 10,520 / 22,224, old titlecase 6,504 / 22,224. Example parts ["heL","lo Wo","rld"] yields HelLo woRld in old, Hello world in candidate. ["a","b","c"] yields ABC versus Abc. Separate punctuation counterexample source A-b vs Python A-B. These are deterministic finite cases, not production frequency or model quality.

## Independent check
Root used regular expression over flat source-policy words and independent cut combinations, then sliced the transformed flat string back by original segment lengths. Compared all 44,448 actual raw rows and marks, complete canonical fixture multiset, negative controls, 4 source issue examples. Normal and optimised replay raw bytes matched, independent root verifier also passed with python -O. Extracted methods from exact source reproduced old behavior; full upstream native Jinja/UTF-8 and full Python semantics, throughput and official patch status remain HOLD.

## Replay
Extract the public archive into a fresh directory. Verify SHA256SUMS for outer archive contents and primary/SHA256SUMS. Use Python 3.12 and g++ with C++17, C locale. Run the primary's replay commands from its extracted directory. From root_audit/ run `python root_oracle.py` then `python verify_primary.py ../primary/raw/cases.csv` and compare with root_audit.json (or point to the new replay CSV for clean replay). Windows requires an existing compatible g++ in PATH; Windows execution itself untested. No GPU or local user files touched. No claim that all text filters, Unicode, or provenance semantics are fixed.

## Download
[archive.zip](archive.zip) — 629249 bytes, SHA-256 bdb73db57e610e3eae9b8547f0b0c9f85fbda4acd7570d6b78cc0c828a2ac6d9. Original personal archive unchanged.
