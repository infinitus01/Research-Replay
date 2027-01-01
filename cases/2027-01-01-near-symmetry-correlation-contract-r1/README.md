# Near-Symmetry Correlation Contract R1

Original finite arithmetic experiment, not a reproduction of SciPy behavior. Reference: [SciPy](https://github.com/scipy/scipy), [fixed revision](https://github.com/scipy/scipy/commit/c8c136b1b166a24080e1e5fa9880344b19c4d67b), [source](https://github.com/scipy/scipy/blob/c8c136b1b166a24080e1e5fa9880344b19c4d67b/scipy/ndimage/src/ni_filters.c). No upstream code or data copied or executed.

For a three-element input and weights (l,m,l+d)/4, copying the left weight to the right when |d|≤1 corresponds to a hypothetical near-symmetry shortcut. Exact arithmetic uses fractions. Output tolerance is 1/2. For accepted compression the absolute error is |d*z|/4 ≤ |d|max(|x|,|y|,|z|)/4. There are 42,875 cases: 25,725 accepted for compression including 8,575 exactly symmetric; 14,700 mismatches; 9,800 exceed the output tolerance. Every bound passed. Example: coefficients (1/4,0,1/2), input (0,0,16), true 8 vs approximation 4. Exact symmetry is sufficient for this arithmetic identity; approximate symmetry alone is not sufficient for output precision.

Run with Python 3.12, standard library only:
- python replay.py (compare stdout with result.json)
- python audit.py
- python -I -O replay.py (same comparison)

Independent count calculation uses the error identity and multiplicity rather than the rational summation loop. CPU synthetic PASS for tested bounds; ungated approximation FAIL; native SciPy, runtime performance, physical and hardware validity HOLD. No actual library behavior or security claim.
