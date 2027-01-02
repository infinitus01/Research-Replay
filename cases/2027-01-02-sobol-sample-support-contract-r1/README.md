# Sobol Sample Support Contract R1
**Finite exact CPU experiment; native SciPy and general estimator performance HOLD.**

Source: [SciPy](https://github.com/scipy/scipy), [open proposal #27549](https://github.com/scipy/scipy/issues/27549), [pinned code at 87f610f3ba65c5f13b1816816f8e844846080674](https://github.com/scipy/scipy/blob/87f610f3ba65c5f13b1816816f8e844846080674/scipy/stats/_sensitivity_analysis.py). Existing SciPy code and BSD-3-Clause license inspected read-only; no upstream code copied or executed. The new proposal is not evaluated here.

Original deterministic synthetic enumeration: 272 Boolean function tables, 65,520 support-table records and 6,640 unique observational signatures. For this finite domain with known independent uniform target, all 6,368 incomplete signatures leave the entire sensitivity vector ambiguous or undefined in some compatible worlds. Full support: 268 nonconstant tables identified; four zero-variance tables undefined. Exact independent Walsh/pair-count audit checked every row. Two clean replays (normal and isolated optimized) match all seven files byte-for-byte. These are not a general asymptotic estimator theorem.

Download [archive.zip](archive.zip), extract to a fresh directory, then run:

```
python solve.py
python audit.py
python VERIFY_OUTPUTS.py
```

Compact archive excludes the four large generated CSV tables, includes unchanged original solver/auditor, recorded original replay receipts and expected SHA-256 of every output. No original upstream code included. Full private original archive is not included here, and has SHA-256 `72d8f4c2ee296591c3dcf0a2db38290bf5b3a8749e2e12629498f3e93cb34bcd`. Public compact ZIP SHA-256 `d7b2d59e85b47a2e2f7f52e776d857fdd642f108704434ca2138a31a177d154b`.

See [Traditional Chinese report](REPORT_zh-TW.md) for the distinction between first/total/closed/pure indices, zero variance and source-vs-target weights.
