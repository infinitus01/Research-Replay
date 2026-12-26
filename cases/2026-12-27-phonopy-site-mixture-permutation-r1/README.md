# Phonopy R1 — 混合位點身分與對稱操作

**PASS（合成 CPU 有限模型）；HOLD（原生 Phonopy / C/Rust / irreps / 頻率 / 效能）。**

- 原專案：[phonopy](https://github.com/phonopy/phonopy)
- 原變更：[PR #1190](https://github.com/phonopy/phonopy/pull/1190)
- 固定版本：[修正版](https://github.com/phonopy/phonopy/commit/7b527a6d969734f006102c83cea2b75d30b16c34) / [基準](https://github.com/phonopy/phonopy/commit/28d1c2ce106d69b711544cb5944afacc5071432d)

65 組精確週期格點案例，39 混合位點、26 普通；修正模型兩階段物種錯配皆 0。位置配對 surrogate 在 34/39 混合案例有錯，每階段 2,624 錯配、274 含錯操作，幾何、平均位置、1–1 映射、群合成律均通過。獨立 40,320 個排列用另一精確查表實作與 JS 交叉核對，位置按行序配對有 35,280 組物種錯配，仍幾何正確；物種限制組 0。這是可行的位置配對反例，不是原生 Phonopy 錯誤率或材料物理。

## [Download replay ZIP](archive.zip)

SHA-256: `3a6517f4df0356409112777a189999874236dcd5d0889a9fdef9fbae632f0f34` (181,789 bytes; 39 ZIP entries, 38 manifest entries).

Extract into an empty directory. Python 3.11+ stdlib, Windows/Linux:

```sh
python verify_public.py
python candidate.py > replay_candidate.json
python review.py replay_candidate.json
python -O candidate.py > replay_candidate_o.json
python -O review.py replay_candidate_o.json
python independent/independent.py
python -O independent/independent.py
```

Run `python review.py corrupt_result.json` and `python -O review.py corrupt_result.json` as negative controls: both must exit 1. See PUBLIC_REPLAY.md, original REPORT.md, fixed source receipts and LICENSE. Upstream files are preserved as read-only evidence, not executed. Original candidate evidence unchanged; public successor adds root audit and four exact upstream source files. Native claims remain HOLD. No GPU/244 use.
