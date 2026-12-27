# PyTorch autocast cache exception restoration R1

🟡 **Source-derived CPU experiment only.** Native PyTorch/export/GPU/performance: HOLD.

- Original project: [pytorch/pytorch](https://github.com/pytorch/pytorch).
- Original open issue: [#209487](https://github.com/pytorch/pytorch/issues/209487).
- Affected source, **not an official fix**: [5414c75efea646528a7de8135d506ea3a6960fb6](https://github.com/pytorch/pytorch/commit/5414c75efea646528a7de8135d506ea3a6960fb6).
- [Download replay ZIP](archive.zip) — 68,922 bytes. SHA-256: `673528a942eda7138b444218068b001cf0c3eb777067a90390eb39c43758c76c`.

## Independent result

66 scenarios × 6 variants; 90 call frames per variant absent injected restoration API failure. Original source had 16 actual entry-to-exit flag leaks, while the candidate with try/finally had 0 and preserved result/exception identity. Unconditional True had 51 incorrect exits. Eight synthetic restore-setter failure cases remain HOLD; a finally block does not guarantee the restoration operation itself succeeds. Native C++ flag is thread_local, not process-global. The independent finite event-trace audit enumerated 26,576 schedules, original 8,058 case violations, candidate 0 with a total bool restoration setter. These are bounded model cases, not real-world failure frequencies.

## Replay
Unzip into a fresh directory (Windows or Linux), then run:

```text
python verify_public.py
python -O verify_public.py
```

No PyTorch import or install, no GPU. Python standard library only; original and audit outputs, frozen inputs, source SHA and BSD-style upstream license included. Verifies manifest, pinned AST subset, independent event-trace reference, normal/-O substantive results, and corruption rejection. Native exporter, cache tensor behavior, performance remain HOLD.

The upstream source is reproduced under its included BSD-style notices. Original issue is not resolved by this bounded experiment. No changes to upstream.
