# SVG affine composition contract R1 — independent synthetic geometry

Original source: [fonttools/fonttools](https://github.com/fonttools/fonttools), [issue #4618](https://github.com/fonttools/fonttools/issues/4618), [fixed commit](https://github.com/fonttools/fonttools/commit/9d16e6f8b80128236203ac41b7e528cd135b2580), [upstream LICENSE](https://github.com/fonttools/fonttools/blob/9d16e6f8b80128236203ac41b7e528cd135b2580/LICENSE). Source inspection only; no upstream code executed, copied, or issue reproduced. This original finite mathematical test does not establish a defect or fix in any actual importer.

## Contract and results

14 exact integer affine operations, 14^3=2,744 nested triples and four asymmetric labelled vertices. Flatten outer × middle × inner and independently apply the operations in the declared order. All 2,744 flattened coordinates agree. Negative controls reverse order or omit the outer transform; 1,632 and 2,548 triples respectively differ by vertex identity. Even when oriented area, all labelled pairwise distances, and bounding width/height agree, 1,372 reversed-order and 980 omitted-outer triples have wrong coordinates. These are constructed control cases, not field error rates.

Axis-aligned rectangle: fixed 2 mm desired normal clearance; 16 independent positive integer x,y scale pairs (1–4). Offset after scale gives 2 mm on all four sides for 16/16; offset before scale gives 2sx and 2sy, matches the desired clearance only in 1/16. General curved path offsets, physical machine calibration, SVG parser and Cricut importer are HOLD.

### Reproduce

Python 3 standard library only. On Windows or Linux from the extracted archive directory:

    python run.py replay
    python audit.py replay

Compare replay/affine.csv, clearance.csv, summary.json with the supplied results. The audit implements direct named operations and triangle area (not the solver's matrix composition). No network access, GPU or third-party source is needed. Contract and output hashes in SHA256SUMS. solver.log and audit.log record original run timings and outputs; time values are not deterministic performance claims. No machine settings modified, no physical cutting performed.

## 繁中結論

合成精確幾何 PASS；原生 SVG/Cricut、實體裁切 HOLD。面積、距離與寬高都相同，不保證圖案放在正確位置。先確認巢狀變換且以實際毫米為座標，再檢查2 mm外框。這不是上游缺陷重現，亦不是任何實際水貼的驗收結果。


[Download replay ZIP](archive.zip) · SHA-256 `f7cb62de7394fe5c04f897f55a1ac749a7fddaa3d617e4c86ba7563a93a1f74a` · 31,689 bytes.
