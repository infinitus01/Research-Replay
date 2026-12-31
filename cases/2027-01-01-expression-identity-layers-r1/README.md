# Expression Identity Layers R1
Self-authored finite integer mathematics, inspired by public terminology in the [SymPy project](https://github.com/sympy/sympy), [SymPy fixed source](https://github.com/sympy/sympy/commit/54c0e95393a885266369e9dbfc65fe625e86b840) and [author issue #32138](https://github.com/sympy/sympy/issues/32138). Neither vendor behavior nor the original issue was reproduced. All program code and finite input records here are independently authored; upstream SymPy license is BSD, and no upstream code is included. No upstream code used, no native runtime, GPU or device test.

## Findings (finite roster only)
91 syntax trees, each with two distinct instance labels, give 182 instances and 16,471 unordered distinct label pairs. Instance labels denote abstract construction events, not Python object addresses.
- 179 pairs share a display. 88 have different scoped structure; 80 are not equivalent as affine integer functions.
- 91 pairs share scoped structural identity yet have distinct labels.
- 883 pairs are algebraically equivalent; 792 differ structurally.
- 1,815 pairs agree numerically at (A:x=2, B:x=5, A:y=-1); 932 are algebraically different.
- Example: A:x and B:x both display x but take 2 and 5. A:x+A:x and 2*A:x agree throughout the integer ring, different syntax. A:x and 2 agree at this environment only.
Equality at zero and each of three unit basis vectors characterizes equivalence for the stipulated affine expressions, not arbitrary nonlinear expressions. Counts depend on this deliberately constructed grammar, not real-world frequencies. No claim about a vendor defect, cache, speed, security or physical identity.

## Replay
Python 3 standard library only. Check contract.sha256 before generating; run python generate.py, python audit.py, python -I -O audit.py, then sha256sum -c SHA256SUMS. Compact bundle regenerates its CSV; full bundle contains CSV. Independent direct evaluation at zero/unit basis and one fixed environment checks all 16,471 pairs (115,297 fields) against coefficient-based generator. Native/GPU/244 HOLD.
