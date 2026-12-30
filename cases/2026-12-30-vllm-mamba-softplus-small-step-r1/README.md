# vLLM Mamba softplus small-step R1 — finite CPU replay
Original project: https://github.com/vllm-project/vllm
Original PR: https://github.com/vllm-project/vllm/pull/78861
Pinned base: https://github.com/vllm-project/vllm/commit/36735366b89758f294b650bb263e6812f3c41a6b
Pinned candidate: https://github.com/maxwell-orange/vllm/commit/5d3cc51b0ae7b9010c218e9c53a845efb85323c2
Source file: vllm/model_executor/layers/mamba/ops/mamba_ssm.py. Source blobs and Apache-2.0 provenance are in contract.json. No upstream source redistributed or executed; self-authored models only.

**Result:** In the stated nearest-even binary32 arithmetic model, 1,335 of 2,194 inputs had old expression zero while the candidate and mathematical truth were positive. Last zero input -16.63553237915039, next representable input -16.635530471801758 was nonzero. Exact-rational audit verifies the half-ULP threshold 2^-24 at 1: ties round to 1. At x=-18 old=0, candidate 1.5229979055675358e-8. Positive old steps can also have almost 100% relative error. 159 of 2,194 candidate words differ from correctly rounded mathematical softplus (maximum one ULP); this is not exact real arithmetic. 144 bypass cases included. A separate scalar mathematical recurrence x_N=1-exp(-N*d), N=1,000,000, d from the two -18 models, gives 0 versus 0.01511458946; it is not a Mamba benchmark.

PASS: independent Decimal precision 140 and integer word bisection reference vs math/struct primary, 2,194 modeled words, exact Fraction threshold audit, normal and optimized replay. HOLD: native Triton/compiler intrinsics, FTZ, underflow, model inference/accuracy/speed, real GPU and 244. Upstream authors' GPU checks are separate from these CPU results. Values below the finite input domain are not generalized. No downloads, native code, GPU or upstream changes.

Python 3 standard library. Extract ZIP into a clean folder. Windows PowerShell and Linux:
```
python oracle.py
python replay.py
```
replay.py writes expected.json and output.json using separate processes and verifies frozen hashes plus independent audit including optimized mode. Full private package includes raw rows; compact public archive regenerates them. Outputs are scientific synthetic evidence, not upstream defect confirmation.

Download [archive.zip](archive.zip), SHA-256 `2b8ef977be30f041ce1c9cb4f7b096c5c1f67b10e0dbeb9ba1f0064058a62c56`.
