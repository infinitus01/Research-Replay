# CPW Modulus Cancellation Contract R1
Original project: [scikit-rf/scikit-rf](https://github.com/scikit-rf/scikit-rf).
[Issue #1578](https://github.com/scikit-rf/scikit-rf/issues/1578) (closed; native fix not verified).
[Fixed source](https://github.com/scikit-rf/scikit-rf/blob/22d6dc7bda37d14e6f5157686d64b4610b462776/skrf/media/cpw.py).
This is original finite synthetic arithmetic, not execution or reproduction of scikit-rf. The results are for the same approximation, and do not certify exact elliptic integrals or physical CPW.
Full private archive SHA-256: 6deef932b3f9889187e9b4b03ce67a0f30ef461585680117f18e04aa493fc9a2.
Compact public archive excludes the generated RAW.csv (214565 bytes), retaining original code, frozen conditions, report, all expected output hashes and original manifest. On a clean copy, use Python 3.12 and run python solve.py then python audit.py; verify generated four output hashes against EXPECTED_OUTPUT_SHA256SUMS. Timing receipts are from original execution. No dependencies beyond Python stdlib. Numerical format simulation does not certify native libm or hardware.
