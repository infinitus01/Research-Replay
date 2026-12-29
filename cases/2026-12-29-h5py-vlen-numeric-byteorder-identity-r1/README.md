# h5py variable-length numeric byte-order identity contract R1

**PASS** for the finite, source-derived synthetic CPU model and independent decoder; **HOLD** for native h5py/HDF5/NumPy, buffer ownership/lifetime, actual HDF5 file persistence, enum/compound/attributes/fill/nested reads, physical big-endian OS, performance and release status after the frozen revision.

Upstream project: [h5py/h5py](https://github.com/h5py/h5py), BSD-3-Clause. [PR #3076](https://github.com/h5py/h5py/pull/3076) was open and unmerged at verification. Frozen [base d3f5dd4](https://github.com/h5py/h5py/commit/d3f5dd4a6cee982b77d7542355755d747806a83c) and [candidate 8aaa393](https://github.com/xinxuxin/h5py/commit/8aaa3937bdb07a94b14adca88b034c843c9e01ee).
Read-only source blobs: h5py/_conv.templ.pyx old e4e1e637ec059d9948bd55d795a2534dcf9f592d, candidate 5f671b94ecf4ce39a7778eeac66f6f81b228928b; candidate h5py/tests/test_big_endian_file.py ee84eb92797955cb46a163e9847d28fb635365cc; LICENSE 28ca56277f0c598235b91158fc8f99755997fb0e. No copied upstream source in this archive.

## Contract and methods
7 numeric dtypes, host LE/BE, stored LE/BE, all ordered sequences of lengths 0–3 over five frozen typed values: 4,368 labeled cases. Native byte order is normalized to explicit little/big for comparison, not NumPy's exact '=' spelling. The source-derived old branch models a native type-number wrapper that does not carry nonnative byte order; the candidate models preservation of the stored full dtype and byte copy for nonnative numeric cases. No allocation/lifetime simulation. The independent oracle uses explicit IEEE bit patterns and integer to_bytes, frozen before the struct-based model ran; the checker decodes each variant's bytes independently via int.from_bytes and IEEE field arithmetic. Exact comparisons include input, decoded value, normalized dtype, returned bytes. NaN payload control is bit observation only. The dtype_only_control deliberately duplicates swap_keep_dtype as a scoring failure control rather than independent evidence. Opposite-order complex component swap is distinct from reversing an entire complex element.

## Results
All 26,208 variant rows and 131,040 field checks completed in both standard and optimized Python with identical outputs.
* Old: 2,184 contract failures, 2,012 numerical failures, 172 numerically indistinguishable failures (including empty/all-zero/symmetric-byte cases).
* Candidate: 0 contract failures on this finite grid.
* A swap with native normalization has 0 numerical failures but 2,184 dtype/identity failures; retaining the original label while swapping bytes produces 2,012 false accepts if checking only dtype.
* Whole complex reverse: 312 contract failures, 304 numerical failures.
* Separate author-style little-host big-endian i4 [1,2,3] example: old [16777216,33554432,50331648], candidate [1,2,3].
* Native behavior not run; no evidence of actual upstream merged fix or benchmark, no GPU.

## Replay
Python 3.9+ standard library (struct half precision, no installation). Extract ZIP into new directory, run `python replay.py` (or `py -3 replay.py` on Windows). It verifies SHA-256 manifest first, regenerates expected.jsonl/raw.jsonl/summary.json in normal and -O modes, checks all output hashes against first.sha256, and validates counts. The compact archive omits regenerable JSONL; the full archive retains them. File names and hashes are deterministic. No network, no native library, no GPU. Source metadata and all authored code included; original project code is not redistributed.

[Download compact replay archive](archive.zip), 7,593 bytes, SHA-256 `fb597e95eff31f9c7501625ae60ea09fadaae67f24da1c9380ef3e7f18c2242b`.
