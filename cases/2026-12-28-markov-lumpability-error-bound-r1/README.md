# Markov Lumpability R1 — finite error-bound and history witness

Original paper: Fabian Michel and Markus Siegle, Formal Error Bounds for the State Space Reduction of Markov Chains, Performance Evaluation 167 (2025), DOI https://doi.org/10.1016/j.peva.2024.102464 ; fixed author version https://arxiv.org/abs/2403.07618v3 .

Self-authored synthetic cases, no author datasets or paper copies. Seven 4-state chains, 35 priors, 65 timesteps: 15,925 exact rational samples. Independent integer matrix exponentiation and 64 three-step path witness checks. Theorem 4(i),(iii) discrete probability special case: zero bound violations. Normal and optimized replay exact; tamper rejected. Uniform stationary marginals alone do not imply Markov history equivalence: conditional P(A next | AA)=2/11 vs P(A next | BA)=1. Dynamic exactness alone does not eliminate initial reconstruction error. This is a bounded reproduction of a mathematical consequence and self-generated counterexample, not a full paper reproduction or actual AI, controlled system or hardware validation.

Download [archive.zip](archive.zip), 854220 bytes, SHA256 `0cf26efa0620d79039d747089f0bd36adec20d518dc28aa44baca27154480f4b`.

Extract and run `python replay.py` (Python 3.12 tested; stdlib only). No network. Integrity, normal/-O execution and negative controls included. See REPORT_zh-TW.md inside.

原論文與實驗條件分開；本案自建合成數學對照，非作者原始資料或實體模型驗收。實體 AI、硬體及控制動作 HOLD。
