# Docling R1 — Excel pivot cache isolation

**PASS (bounded source-helper and installed openpyxl 3.1.5). HOLD full native Docling conversion, performance, Excel edit/refresh, rendered chart equivalence.**

- Original project: [docling-project/docling](https://github.com/docling-project/docling)
- Original patch: [PR #6255](https://github.com/docling-project/docling/pull/6255)
- Pinned revision: [fffc4ba26ba4bf3cdfbca7292c547b12e4fc1eb4](https://github.com/docling-project/docling/tree/fffc4ba26ba4bf3cdfbca7292c547b12e4fc1eb4), MIT (original license included).
- Our [replay ZIP](archive.zip), 163,738 bytes. SHA-256: `af7451174747792bffbdc3637a6727166e1fff906e70bb61605038f061b3a412`.

## Independent experiment / 測試

Only the reviewed source helper `_skip_pivot_caches` and already-installed openpyxl 3.1.5 were executed. No full upstream Docling import. Nine synthetic tiny XLSX, 37 reads: modified 19/19 had zero pivot-cache member open attempts; ordinary controls had 96 attempted opens. All 21 successful reads agree with independent XML for visible worksheet cells, chart references and pivot metadata. Eight corrupt/missing cache-part reads bypassed intentionally; four missing required pivot/undeclared ID reads remained errors. Nested ordinary parser retained its cache and twelve open attempts. Path/stream match 18 pairs.

Root pre-result separate actual WorkbookParser audit: 562 tiny in-memory ZIP cases, 114 valid and 448 invalid controls, 2,144 baseline attempted reads vs zero modified, no mismatch. Different cached records can yield identical visible summaries: intentional omission is not lossless editing, refresh, or cache validation. Open attempts are not measured speed or bytes. Upstream large-file benchmark was not reproduced.

## Reproduce / 重播

Use a scratch copy on Windows/Linux with Python and openpyxl 3.1.5, matching component source hashes in dependency.json. No installation was performed here.

```powershell
Get-FileHash archive.zip -Algorithm SHA256
Expand-Archive archive.zip -DestinationPath replay
cd replay/20261226_2230_docling_pivot
python review.py
python probe.py
python review.py
cd root_independent
python audit_attempt_02.py
```
Linux equivalent: `sha256sum archive.zip`, `unzip archive.zip -d replay`, then same Python commands. Verify manifest paths and hashes before execution; the original test XLSX are frozen. Open `root_independent/REVIEW.md` for source and independent verification details. All fixtures synthetic; no user data. All copied upstream files retain MIT license. No GPU or hardware run.
