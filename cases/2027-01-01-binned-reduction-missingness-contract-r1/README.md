# Binned Reduction Missingness Contract R1

**Synthetic CPU model PASS (limited); native SciPy HOLD.** The upstream report is an investigation lead, not a reproduced SciPy defect or statement about a universal missing-data policy. No third-party source is reproduced or run.

Source: [SciPy](https://github.com/scipy/scipy) · [issue #27532](https://github.com/scipy/scipy/issues/27532) · [pinned source at c713dce0b56e93608d546f1d1ea6124ac99d37de](https://github.com/scipy/scipy/blob/c713dce0b56e93608d546f1d1ea6124ac99d37de/scipy/stats/_binned_statistic.py#L620-L675), source blob 5a11a1caa4bc48d2e6a0a42793f79635a3e58d36; BSD license blob 1032aece8a8109d67f238de6865d8b08e750a8c0. Author reported a difference between reductions; this case only evaluates an explicit, independently defined missingness contract.

## Contract and results

2 labelled bins; each observation one of -1,0,2,missing. Every ordered sequence length 0–5 (37,449; 74,898 labelled bins). Ledger stores (valid count, missing count, known minimum); propagate, omit, reject policies differ by contract. Empty and all missing are distinct. For the threshold min<=0, a value-only omission baseline wrongly permits 24,832 labelled mixed bins under propagate, same for reject, and none under omit. 30,600 mixed bins have a finite known minimum, 5,082 all missing, 2,730 empty. Same known min does not establish correctly handled missingness.

Candidate passes 224,694 policy/oracle comparisons, 438,690 split-ledger checks, 1,316,070 split-policy checks, and 74,898 reversal checks. Independent closed-form inclusion-exclusion audit: for each bin false permits at length n are 8^n - 7^n - 6^n + 5^n (one missing symbol, two favourable valid symbols). 2 bins and n=0..5 yield 24,832. All 11 aggregate counts independently match. Negative control: bin contains [-1,missing] vs [-1]; same finite known min -1 but propagate UNKNOWN versus VALUE; reject rejects the first. Omit policy reports numeric min and retains missing count. This is a finite model about explicit policy provenance, not physical field validity or a proof of SciPy behavior.

## Reproduction

Python standard library (no external dependencies), single CPU, no GPU/244. In the unpacked directory:
```text
python replay.py > rerun.json
python -I -O replay.py > rerun_optimized.json
python audit.py
```
The stored results.json and optimized.json are identical. SHA256SUMS records all evidence files. Windows PowerShell may compare generated text semantically if redirection changes encoding; Python UTF-8 byte output and archive bytes preserved. No actual SciPy, CFD simulation or performance measurement. HOLD for native source behavior and real measurement validity.

Archive: [BinnedReductionMissingness_R1.zip](archive.zip). Verify the archive against [SHA256SUMS](SHA256SUMS) before unpacking.
