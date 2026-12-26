# SelfForge R1 — paired evaluation receipt integrity

**PASS (limited): synthetic CPU evaluation evidence. HOLD: native/model performance and real promotion.**

- Original project: [joshuaswarren/SelfForge-Toolkit](https://github.com/joshuaswarren/SelfForge-Toolkit)
- Fixed source: [ea27266cdd9a5c5f0fb76c78a9e6221235cacaea](https://github.com/joshuaswarren/SelfForge-Toolkit/tree/ea27266cdd9a5c5f0fb76c78a9e6221235cacaea), [promotion decision source](https://github.com/joshuaswarren/SelfForge-Toolkit/blob/ea27266cdd9a5c5f0fb76c78a9e6221235cacaea/scripts/gen8_promotion_gate.py#L244-L341).
- Original author results not independently tested. No model, weights, GPU, training, or modification of live evaluation controls.

424 constructed receipt fixtures and 946 feasible paired-discordance combinations agree with independent exact calculations. An optional comparison cannot by itself prove improvement; equal aggregate scores can conceal replaced capabilities; even a statistically significant net improvement does not prove preservation of each prior capability. Complete distinct task IDs and matched comparison provenance are additional evidence requirements for relative claims. Public task families are not a private independent final holdout. Counts are fixture outcomes, not empirical model failure rates.

## Download and replay

[Download archive.zip](archive.zip) — 130,810 bytes  
SHA-256 `6f856f728e8890779eca834d50e67faee43260ae41c3cdd9f334861e2dd7f943`

Extract into a new folder. On Linux use `sha256sum -c MANIFEST.sha256` in the extracted directory; on Windows use PowerShell `Get-FileHash archive.zip -Algorithm SHA256` to check the ZIP SHA before extracting. Then run:

```text
python review.py
python root_audit.py
```

Compare the latter JSON with `root_audit_result.json`; in a separate scratch copy run `python probe.py` and compare the generated rows/results SHA. Source is retained for attribution, not executed. Upstream Apache 2.0 license and unmodified notices included. Root review and original archive hash recorded in ROOT_REVIEW.md.
