# scikit-image RAG R1 — boundary lineage

## 原始出處 / Upstream
- [Original scikit-image project](https://github.com/scikit-image/scikit-image)
- [PR #8474](https://github.com/scikit-image/scikit-image/pull/8474)
- [Fixed revision ff19f486](https://github.com/scikit-image/scikit-image/commit/ff19f486a6a91a4c4aea87048cf6732dd4d0c548)
- [Baseline 45b83458](https://github.com/scikit-image/scikit-image/commit/45b83458262fa646095bb4ab03c511d91f2ce827)
- Complete upstream notices: BSD-3-Clause default; original LICENSE.txt included.

🟨✔ [Download replay archive](archive.zip) (146,408 bytes).

SHA-256: `520ab340df2a6bed9d1a7782cfe25ee852edd2b5a00e05e53c335d2c939b9123`

## 結果 / Evidence
- Pinned AST methods + NumPy 2.3.5 / SciPy 1.17.0, restricted self-written graph adapter. 65 masks, 274 initial edges; both fixes 65/65 PASS, 163 renames/merges with correct counts, weighted boundary means and label lineage.
- Missing high-water initialization: 33/65 occupied-ID guards, 32/65 still completed; all fail the explicit high-water contract. Missing full edge attributes: 49/65 subsequent count callback errors, 16/65 still completed, all 65 lose count at rename. Three injected mutants each detected in 65/65 cases. This is synthetic, not native failure frequency.
- Independently before candidate results, exact rational graph quotient audit: 2,313 graphs, 25,764 oriented single merge cases; both fixes 25,764 exact. Absent max fix 8,588 allocation collisions; absent attribute fix 23,316 missing-count cases (separate factor groups). Normal and optimized Python reproduce, corrupted count rejected.
- Shallow metadata copy preserves top-level attributes, not independence of nested mutable references. Three uniform/empty edge-map inputs rejected both old and fixed, not established new regression.

**HOLD:** native scikit-image/NetworkX and full heap-driven hierarchical merge, segmentation quality, real performance. No GPU or hardware test.

## Replay
Extract ZIP into an empty directory. With Python and matching NumPy/SciPy already available:
```sh
python verify_public.py
```
The verifier checks every archived member, six original source blob hashes, candidate and independent Fraction oracle normal/-O, root independent exhaustive audit, and the intentional corrupted artifact. It does not install anything. Inspect `REPORT.md`, `ROOT_AUDIT.md`, `contract.json`, `manifest.json` and `SHA256SUMS`. Original candidate members retained intact.
