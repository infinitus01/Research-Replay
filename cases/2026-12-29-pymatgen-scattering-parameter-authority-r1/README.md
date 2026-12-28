# pymatgen R1 — scattering-parameter authority and numerical resolution

- Original project: [materialsproject/pymatgen](https://github.com/materialsproject/pymatgen) (MIT).
- Original [PR #4819](https://github.com/materialsproject/pymatgen/pull/4819), open/unmerged at audit. Frozen [base](https://github.com/materialsproject/pymatgen/tree/349ab92fdd819c52a5f55a5226ab8dd958fe07af) and [candidate](https://github.com/Nezhinskiy/pymatgen/tree/7b4d1cc69dffb24954d066e838dcb2d10ca816f1). Live PR had advanced to 5d3855f650d039de9088a7182534466006bc5f20; **not tested**.
- Author reports two edits (Sn third a 2.118→2.778, Cl third b 2.234→2.334). Original Doyle & Turner paper provenance remains HOLD; alternative published-code coefficients and IT92 comparison are not experimental truth.

## Bounded CPU result

66 atom + 528 synthetic two-site keys, six variants (396 and 3,168 rows). The stable numerical formula and synthetic intensity agree with independent Decimal80; separate root checks 18,936 stable fields, 360 direct diagnostics, 900 undefined fields. At s=0.4 old Sn/Cl miss the author's 0.5% IT92 threshold; frozen candidate passes both (0.2483%, 0.2124%). Cl at s=0.2 old is closer, so not universal authority. **FAIL** for strict binary64 sign at Cl s=0.0001: exact ΔfX +3.28825434289627e-16, binary64 values equal; stable electron ΔfE -7.87010794428793e-10 but the subtractive source formula also loses the difference. 36/360 direct TEM diagnostics fail the strict 1e-12 abs/rel gate; near zero, cancellation can produce zero even though analytic limit is nonzero. At s=0 direct TEM is undefined. Native pymatgen / native XRD/TEM / actual material / newest PR / physical authority HOLD.

## Replay (Python standard library, Windows/Linux)
Download [archive.zip](archive.zip), extract to a new empty directory and run:
```
python replay_root.py
```
The script checks source and expected-output SHA-256, regenerates raw CSVs in both normal and -O modes, and runs the primary and separate root audit. Archive 39,533 bytes, SHA-256 `82468305f34eb7f4b844815f06f00673324636585235d7cca6f78bc10b6f76de`. MIT source license and original blob receipts included. No GPL/MPL code redistributed, numerical reference coefficients only. Results are source-derived and synthetic, not a measured diffraction pattern.
