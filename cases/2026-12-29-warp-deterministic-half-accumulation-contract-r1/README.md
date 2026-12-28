# Warp R1 — deterministic half-precision accumulation contract

Source: [NVIDIA Warp PR #2716](https://github.com/NVIDIA/warp/pull/2716), open/unmerged at base `39433fae3470d30b0de570652ebedbf2595583b2`, candidate `fea69eb87846f89b51806d4f02c6c23175d421e7`.

Source-derived CPU model: 2,916 ADD plus 648 MIN/MAX labelled rows. Old narrow accumulation has 1,035 mismatches, widened candidate zero on this roster, premature narrowing before destination addition 225. All MIN/MAX agree. Five separate controls include 4,096 ones (old f16 stalls at 2,048, bf16 at 256); two cancellation examples still lose the small term in float32. 18 legitimate f16 final overflows, 45 spurious old overflows, none in candidate in the primary roster. Exact repeatability does not imply numerical accuracy.

Independent fixed-unit dyadic oracle: 28,552 top-level fields and 126 additional result bits agree in normal/-O. Original source snapshots retain Apache-2.0 license. Run `python replay.py` after extracting [the portable archive](Warp_Half_Accum_R1_replay.zip), which regenerates the raw files by SHA-256.

ZIP SHA-256: `3d184b7867e243528b67d807f7978e81b5a26f64ff2d1c2a4098091ea1976491`.

Native CUDA/Warp, device arithmetic, NaN/FTZ/subnormal semantics, sort/run integration, actual GPU accuracy and performance HOLD. No claim of universal correctly-rounded sum or actual GPU execution.
