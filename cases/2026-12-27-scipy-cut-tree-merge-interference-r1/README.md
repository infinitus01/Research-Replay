# SciPy cut_tree merge interference R1

🟨✔ **PASS within bounded CPU scope** — pinned source AST prelude and independent symbolic/control-flow checks. Native SciPy full clustering, true array API backend/device support and performance **HOLD**.

## Original project and pinned versions
- [SciPy](https://github.com/scipy/scipy)
- [PR 27398](https://github.com/scipy/scipy/pull/27398) and [PR 27414](https://github.com/scipy/scipy/pull/27414)
- [Baseline](https://github.com/scipy/scipy/commit/9cae3da228754783b01939dd2e1600d7cdbb14f2), [feature](https://github.com/scipy/scipy/commit/7c51eeda6a96579d65115a919225e35ac3e7229d), [maintenance](https://github.com/scipy/scipy/commit/53e07ff3518901c9df302462004f91755c3e915c), [interfering merge](https://github.com/scipy/scipy/commit/0a7f401ef975494a736a7886955d03a1873bac17), [repair](https://github.com/scipy/scipy/commit/0c90c7b0a1f9e46c569bbce9257b8cf50a92646e). Source path `scipy/cluster/hierarchy/_hierarchy_impl.py`; exact five blobs and BSD-3 license in archive.

## Our evidence / 本次驗算
72 frozen inputs × 2 explicit mock device policies × 9 variants = 1,296 limited prelude trials, all matched candidate oracle. Merged source has a call to an unbound global `_asarray`; all 144 merged trials stop before linkage validation, although each parent independently lacks this NameError. Feature and repaired versions each reach all 48 valid single-gate branches; invalid inputs remain rejected. Strict mock deliberately exposes original sequence-device difference, whereas permissive mock accepts it; this does not assert native list failure. Mock decorator bypass expressly excludes real device/backend support. Four negative controls were detected. Independent root source/symbol table audit and separate finite symbolic 120-row capability model support the specific interference; clean normal and optimized candidate replay match substantive JSON, corrupted output rejected in both. No GPU or full clustering executed.

## Download and replay
- [archive.zip](archive.zip), 252,732 bytes, SHA-256 `0eb24368c3ed7465166287e669b5088c7ab63a9ee8d996147a4bc4bea4b90690`
- Original private archive SHA-256 `0c664ea0a40d6788c6d5d8dacc6c2c5d3ef1c393980ce665f9d56ac78657df2f`; all 34 original members preserved exactly. Public successor 40 entries with 39-member manifest.
- Windows: `Get-FileHash -Algorithm SHA256 archive.zip`, `Expand-Archive archive.zip replay`, `cd replay`, `python verify_public.py`.
- Linux/macOS: `sha256sum archive.zip` (macOS `shasum -a 256 archive.zip`), `unzip archive.zip -d replay`, `cd replay`, `python verify_public.py`.
- Existing Python 3.12/NumPy 2.3.5; `python verify_public.py --full` repeats candidate normal and optimized alongside independent checks. No install or upstream execution. See REPORT.md, original manifest and Root_audit/README.md.

Limits: source-derived AST and mock experiment only; exact data accumulated and archived before release. No upstream modification or claim of author attribution.
