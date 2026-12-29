# LLVM InstCombine PHI incoming context — R1
Original: [LLVM project](https://github.com/llvm/llvm-project), [PR #256763](https://github.com/llvm/llvm-project/pull/256763), [base](https://github.com/llvm/llvm-project/commit/06475276a76032d5ad3a039ed5c1a23e1b4eea37), [fixed candidate](https://github.com/kr1shhna/llvm-project/commit/0d7c7008b973934f6454a81889e2330e8debc86d). Upstream Apache-2.0 WITH LLVM-exception; this package contains independently authored finite logical test and no upstream source, compiled LLVM, or original tests. PR open and the inspected head and base matched at check. Author's reported native tests are not our tests.
## Evidence 
CPU-only, source-derived arithmetic/guard/caching contract. 17,916 labeled main rows: old exit-context model 144 incorrect accepted transformations; edge-certificate model 0 with 8,844 allowed and 9,072 held. Of held, 8,844 equal at that point, not proof the transform is safe for all legal worlds. 1,404 labeled cache rows: first-edge shared key model 108 incorrectly permitted programs, candidate shared-definition proof 0, per-context proof 0 (abstract comparator only). 32-bit witness wide vs narrow: 1,073,741,824 vs 0. Independent bit-string reference checked all 19,320 rows. No native LLVM execution, actual dominance, loop inference, zext BitsToClear, poison, compiler performance or hardware claim. Those remain HOLD.
## Replay (Python 3 stdlib)
Extract files to a fresh folder:
```
python oracle.py
python replay.py
python -O replay.py
```
Replay compares SHA-256 of expected, records and summary. Run under Linux or Windows Python; replay normalizes text line endings to LF before comparing canonical content hashes. Linux raw byte equality tested; Windows native replay not executed. Source SHA pins and scope recorded CONTRACT.md, summary.json and ORACLE_FREEZE.txt.

Download [archive.zip](archive.zip) (6,907 bytes). SHA-256: `872a98958c1c8cced25ac7c728471607ac59c3b8d0624b76adc706e6adfcca11`.
