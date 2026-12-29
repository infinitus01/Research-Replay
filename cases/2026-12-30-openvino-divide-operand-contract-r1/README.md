# Division operand identity / 除法融合的操作數身分 R1

**Synthetic exact-rational CPU model only — not an OpenVINO runtime test.** / 僅合成有理數 CPU 驗證，非原生 OpenVINO。

## Sources / 原始來源
- [OpenVINO](https://github.com/openvinotoolkit/openvino), [PR #41714](https://github.com/openvinotoolkit/openvino/pull/41714) (open/unmerged at review).
- [Base source](https://github.com/openvinotoolkit/openvino/blob/fc17321d71245d7d9e9e4fcff89fb9864ce6bd92/src/plugins/intel_cpu/src/node.cpp), [candidate source](https://github.com/pk954061458/openvino/blob/086a57b7210255ff7c19c450ae6b0be52212700e/src/plugins/intel_cpu/src/node.cpp), [candidate test](https://github.com/pk954061458/openvino/blob/086a57b7210255ff7c19c450ae6b0be52212700e/src/plugins/intel_cpu/tests/functional/custom/single_layer_tests/divide_fusion_order.cpp), [upstream Apache-2.0 license](https://github.com/openvinotoolkit/openvino/blob/fc17321d71245d7d9e9e4fcff89fb9864ce6bd92/LICENSE).
- Author-reported historical native tests (8/16 before, 16/16 after) are not our independently reproduced results. Exact upstream blob IDs are in contract.json. No upstream source code is distributed in this package.

## Problem / 問題
For nonzero rational data x and constant c, x/c is representable by scaling x by 1/c. Reversing the operands gives c/x, not the same function. The inspected proposal adds an operand-order gate; this toy model abstracts away all other readiness checks into one Boolean. It does not establish the full native graph eligibility or performance.

## Results / 結果
| Metric | Count |
| --- | ---: |
| Synthetic labelled cases | 2,800 |
| Exact element observations | 7,600 |
| Old simplified gate falsely permits reverse scaling | 700 |
| Wrong old output cases/elements | 646 / 1,520 |
| Correct-by-coincidence whole cases despite false eligibility | 54 |
| Coincident elements in falsely eligible cases | 380 |
| Candidate errors on frozen oracle | 0 |
| Ineligible-other-condition controls | 1,400 |
| Forward-ready controls | 700 |

For example x=c or x=-c makes x/c equal c/x; a value-based test alone can mask an invalid fusion. Even allowing an affine function, fitting 2/x at x=1 and x=2 yields 3-x, which gives -1 at x=4 instead of 1/2. The reverse operation must remain unfused under this contract. Zero operands (6 labels), non-rational floating semantics, layout, actual fusion decisions, native backend, hardware, speed and real inference remain HOLD. The bounded vector cases are patterned, not all possible tensors.

## Reproduce / 重播
Run Python 3.11+ using the standard library only; no installation or upstream code needed. Extract into a fresh directory, then run:
- Windows: `python replay.py`
- Linux: `python3 replay.py`

Replay verifies all embedded manifest entries, independently generates expected and actual rows, checks exact output bytes, replays with normal and optimized Python and compares audit/summary hashes. Frozen oracle uses integer gcd; primary uses Fraction and explicit scaling. Shared dependency: ordered rational arithmetic, not independent external evidence. No claims about native code or model quality.

[Download the compact replay archive](archive.zip) (7,158 bytes; SHA-256 `b92e2c35b8cada4c97c97c77540c73b031e62c0e2ee7e4d658bc5b7ce21ec8a2`). The archive generates detailed CSV-equivalent JSONL audit records on replay; the summary is embedded.
