# llama.cpp K-shift magnitude invariant R1

**Original project:** [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)  
**Original change:** [PR #36012](https://github.com/ggml-org/llama.cpp/pull/36012)  
**Pinned source:** [d28954c3cdfdc2ffb4c10aa79f0b979a03362a64](https://github.com/ggml-org/llama.cpp/commit/d28954c3cdfdc2ffb4c10aa79f0b979a03362a64)

An independent bounded mathematical model, not a native llama.cpp or GPU execution. The upstream change prevents scaling a cached key again when moving its position. The author reports 242/246 test failures with the previous code; that is the author's report, not our reproduction.

## Results

The exact rational independent direct recomputation and sequential two-coordinate calculation agree for all 3,872 synthetic labels. Prior-policy key and squared norm differ in 2,160, corrected-policy key differs in 0. All 2,160 differing old keys retain the correct direction; 477 of 11,616 query comparisons have an equal dot product despite an incorrect key (6,003 old dot products differ). Of the 2,160 incorrect keys, 540 occur even when net shift is zero. Explicit zero-shift calls are mathematical cases only; whether the runtime invokes them is not assumed. Eighteen high-precision Decimal scalar cancellation controls also pass. FP32 rounding, actual quantized/native cache paths, attention, quality and hardware are HOLD.

Witness with initial magnitude 5/4 and shifts +1 then -1: corrected key (0,5/4), old key (0,125/64), direction equal. The perpendicular query (1,0) reports zero for both. A net-zero position change is not a sufficient state-restoration test.

## 繁中摘要

同一份KV資料搬回原位，不代表它的內容也回到原狀。有限精確算術3872組中，舊式反覆縮放造成2160組幅值錯誤，修正後0組；477個單一內積比較即使鍵向量錯仍相同。這不是原生模型實測，量化、效能及GPU仍HOLD。原作者自報與我方數據分開。

## Replay (Python 3.11+; stdlib only)

Extract the ZIP. Run `python oracle.py > expected.json`, then `python replay.py > actual.json` and `python -O replay.py > optimized.json`. On Windows PowerShell use the portable runner instead: `python verify.py`; it writes subprocess bytes directly (no text-stream encoding changes). On Linux also use `python verify.py` for SHA-256 and both runs. No third-party source or package is executed.


[Download archive.zip](archive.zip) — SHA-256 `629ea62d67ca501a6d20ddae64c2de3538926063da3bebf645bd28bc8cf36987` (6,420 bytes).
