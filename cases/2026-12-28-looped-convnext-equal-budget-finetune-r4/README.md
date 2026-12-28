# Looped ConvNeXt R4 — equal-recurrence-budget fine-tuning pilot

**2026-12-28 | Native PyTorch CUDA, RTX 3090 | Limited pilot, not a full ImageNet reproduction**

This is a follow-up to [the author's response](https://github.com/LouisCroix/looped-convnext/issues/1#issuecomment-8131939399) to our R2/R3 experiments. Upstream [Looped ConvNeXt](https://github.com/LouisCroix/looped-convnext), [paper](https://arxiv.org/html/2612.37755v1), pinned source commit `ea713e58f043c0b5ac30017171861e45ecc1a122`, official U4 checkpoint revision `7829ecc5e126ea8c211b87447405ba4fe911c7a9`. Input hashes in the archive.

320 training images, 2 epochs, batch 8, 80 optimizer steps, identical order. Only stage 3 is updated. Fixed-4 vs repeating (2,2,4,8) both execute 320 recurrent passes, one readout per minibatch, FP32. Cal and evaluation are the same 250+250 original ImageNet-val-source images from the R3 ten-class Imagenette pilot; they are disjoint from this fine-tuning subset by file ID and SHA-256, but **not a new blind test**. Training inputs may overlap upstream pretraining; no full ImageNet, novelty, or broad generalization claim.

| Model | Fixed 1 | Fixed 2 | Fixed 4 | Fixed 8 | Adaptive (calibrated confidence) |
|---|---:|---:|---:|---:|---:|
| Original |154/250|194/250|198/250|187/250|192/250|
| Fixed-4 tune |162/250|201/250|203/250|202/250|197/250|
| Mixed-depth tune |164/250|201/250|202/250|200/250|198/250|

4→8 correct-to-wrong / wrong-to-correct: original 14/3, fixed tune 8/7, mixed tune 8/6. The two fine-tunes both reduce regressions; mixed-specific benefit is not established. Fixed two passes (80.4%) outperforms the current confidence adaptive strategy (79.2% mixed), with fewer modeled block applications (34 vs 38.204, includes readouts). Adaptive still fails the pre-existing 1 percentage-point margin against its own fixed-4 (mixed -1.6 pp). Actual runtime has only two small windows per mode; no established energy savings. Native replay 6,000 prediction checks, 900 actual stops matched, original baseline 2,000 matched R3. Public package CPU accounting 1,500 rows and negative label control PASS in normal and optimized modes. New blind evaluation, multi-seed training, stable energy measurements and native public archive GPU rerun remain HOLD.

[中文詳細報告](R4_report_zh-TW.md) is included in the ZIP. [Download the public evidence and replay scripts](LoopedConvNeXt_R4_public.zip).

**Replay:** Extract to a fresh directory and run `python verify_public.py` (also `python -O verify_public.py`) for independent CPU accounting. Verify the archive SHA-256, and its internal `SHA256.json`. For an optional native GPU rerun, follow `DEPENDENCIES.md`; external source files and model/data must be obtained separately. The public scripts have only local path/hostname adjustments; the modified public GPU scripts were not re-executed. Raw images, upstream weights and fine-tuned weights are not distributed. This is not an upstream PR, endorsement, formal proof, nor a license for the upstream assets.

