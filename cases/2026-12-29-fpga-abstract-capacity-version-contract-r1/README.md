# FPGA 抽象容量、資料身分與版本契約 R1

This is an independently constructed CPU-only finite-model replay, not a hardware implementation, a patch to an upstream project, or a successful tapeout. All fixture tables are synthetic; no proprietary configuration table is supplied. No vendor source code, board files, bitstreams, schematics, or PDK files are included.

## Research motivation and original sources

- [Shrike by Vicharak (fixed revision)](https://github.com/vicharak-in/shrike/tree/52c3674120f3f60d749ce20ad23817876daaa8e0), hardware and software have separate upstream licenses. [SLG47910 datasheet](https://www.renesas.com/en/document/dst/slg47910-datasheet), R19DS0120EU0106 Rev 1.06, sections 9.2–9.4: eight 4096-bit BRAM slices, 4096 bytes total.
- [Gati by Vicharak (fixed revision)](https://github.com/vicharak-in/gati_platform/tree/3503eb6f721da508d809eef811c179d85a5a0785): source inspection identified a 4×9×4 INT8 MAC configuration; earlier documentation describes a different arrangement. Board performance and actual mapping HOLD.
- [BIO180 (fixed revision)](https://github.com/dpks2003/bio-core/tree/0fe3252bd4afc8a3a808351db772f7e318060e25), [CORDIC (fixed revision)](https://github.com/dpks2003/cordic-romless/tree/b1fa2b41a1e1bf4948ff0e5512d7047db77a3a37), [official wafer.space Run2 roster](https://github.com/wafer-space/ws-run2/tree/43523c716f3eda953fbc559e510ec2ee4c7168db). Submission records do not establish physical functionality. [Separate single-core CORDIC TinyTapeout author test harness](https://github.com/rohanverma94/cordic_romless_v1_test_harness/blob/d3b0bc88ccbcf3154a9114858be2b676380aa3c5/README.md) is not validation of the other multi-core GF180 design.
- The fixture sizes below are illustrative arithmetic contracts, not an upstream design claim or release.

## Nine independently replayable models

| Case | Evidence (finite model) |
|---|---|
| 01 lookup address | All 2,048 fixture IDs checked. Full and indexed dense tables 0 mismatch; wrong raw dense indexing 1,691 mismatches. |
| 02 handshake | 262,144 six-cycle schedules; normal 0 differences. Faulty validity, stale pending, lane mixing and dropped back-pressure are separately counted. |
| 03 lane identity | 512 schedules: premature valid in 496, of which 188 have correct bits but incorrect tags. All lanes aligned 0 mismatch. |
| 04 atomic versions | 262,144 six-cycle schedules; normal 0 differences. At publication, old pending requests must remain associated with the captured version. |
| 05 permitted queries | 65,536 table pairs and 1,048,576 pair/query-mask combinations. 160,000 pass the restricted equivalence rule; only 256 table pairs are equal under all unknown future queries of this defined toy. |
| 06 sparse/page | 65,536 pairs, 262,144 queries; sparse/page/reverse zero reconstruction mismatch under the defined conditions. |
| 07 storage bound | Combinatorial encoding lower bounds; not implementation size and no latency claim. |
| 08 packed/variable length | 6 synthetic class frequencies; fixed packed and variable encodings both decode exactly; variable allocation is 3–5 slices in this model. |
| 09 shared metadata | 4,900 mask-pairs, 39,200 queries. Reusing wrong bitmap even when per-block counts match produces 7,552 wrong results; correct path zero. |

Illustrative storage: 2,048 × 10 bits = 2,560 bytes; two complete copies = 5,120 bytes, larger than raw 4 KiB. For 1,200 valid entries, packed data 1,500 bytes + 344 bytes of bitmap/index metadata = 1,844 bytes per version (four nominal 512-byte slices when packed together). Two versions nominally require eight slices. This does not establish synthesizability, available port bandwidth, timing, fabric overhead, integrity overhead, or placement. A shared bitmap is safe only if address membership and ordering are preserved, not merely the count.

## Replay
Requirements: Python 3 standard library and Node.js. Independent replay performed with Node 24.24.0.
```sh
sha256sum -c SHA256SUMS
python replay.py
python -O replay.py
```
Each JS generates a JSON result and compares to its recorded expected JSON. This reproduces the stated finite-model evidence, not the vendor tools, kernel, physical memory, timing, safety or chip.
PASS: nine finite-model deterministic replays; HOLD: exact real configuration table, HDL, synthesis, P&R/STA, DRC/LVS, board test, physical power and silicon.

## Public package

[Download the compact replay ZIP](FPGA_Abstract_Contract_R1_Public.zip). SHA-256: `49b35e5c5272384d4f554c5deef724d4573b06b33aee7a98d24544a6f1b12444` (17,323 bytes).
