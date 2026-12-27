# OCCT quartic leading-degree loss R1

Original project: [Open-Cascade-SAS/OCCT](https://github.com/Open-Cascade-SAS/OCCT) · [Issue #1959](https://github.com/Open-Cascade-SAS/OCCT/issues/1959) · [PR #1943](https://github.com/Open-Cascade-SAS/OCCT/pull/1943) · [Affected snapshot, not a fix](https://github.com/Open-Cascade-SAS/OCCT/commit/1575cce2cdb1167f3a453d47a76d911d12df039e).

**PASS (limited source-derived polynomial replay), native OCCT / HLR / FreeCAD / geometry and performance HOLD.** The 1,656 main exact-coefficient cases trigger the modeled degree-reduction gate in 1,040; 520 lose exactly two real roots (1,040 total distinct roots). A reduced root can have a very small residual even though other roots were lost. The 15 additional controls and all rational root brackets/multiplicities were independently checked. This is not an upstream patch or native execution; uncertain coefficient and finite caller-domain semantics are separate.

[Download audited ZIP](archive.zip) · 93,662 bytes · SHA-256 `f7286b93a932daa637c68f3cf52fa7c69020700a6d46211810d7d74c358e8533`.

Extract ZIP, then run:
```sh
python root/verify.py primary/20261227_2030_occt_quartic_leading_degree_loss_r1.zip
python -O root/verify.py primary/20261227_2030_occt_quartic_leading_degree_loss_r1.zip
```
Compare output to root/receipt.json. Primary package includes own source-derived Python, raw exact data, frozen contract, verified Git blob receipts, LGPL 2.1 and OCCT exception, no upstream C++ redistributed. Clean primary normal and optimized replay match byte-for-byte. Root independently used exact signed radicals to verify every count and bracket, not the primary Sturm algorithm. See primary REPORT.md for full limitations.
