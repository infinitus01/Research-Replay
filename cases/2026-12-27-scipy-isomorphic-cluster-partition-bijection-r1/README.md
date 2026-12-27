# SciPy R1 — isomorphic cluster partition bijection

- Original project: [scipy/scipy](https://github.com/scipy/scipy).
- Reported open issue: [#27422](https://github.com/scipy/scipy/issues/27422).
- Frozen affected source: [0c90c7b0](https://github.com/scipy/scipy/commit/0c90c7b0a1f9e46c569bbce9257b8cf50a92646e).
- Historical vectorization [PR #22989](https://github.com/scipy/scipy/pull/22989): [base](https://github.com/scipy/scipy/commit/61fe6599a91e0318da4bea66b38914c480dba3f1), [merge](https://github.com/scipy/scipy/commit/07e49bcb7ec4d4f00125dde8f2fee6ade55f581a).

**Independent bounded CPU verification:** 110,599 ordered integer-label pairs, 66,430 Cartesian and 44,169 canonical-partition pairs. The affected source returns true on 428 unequal partitions and reverses its answer in 856 ordered cases; no false negatives. The pre-vectorization dictionary implementation, a proposed dual-direction guard and a proposed distinct-count guard each matched the independently generated pairwise co-membership oracle on all cases. Neither proposed guard is an upstream fix. Additional 558 metamorphic cases and 10 invalid-shape checks passed. The root separately verified source excerpts and BSD license against pinned Git blobs and replayed both normal and optimized Python from a clean archive. No native SciPy was imported: exact vetted excerpts were executed with an inert NumPy adapter. NaN/noninteger labels, Array API dispatch, non-exhaustive larger inputs, native clustering and performance remain HOLD.

[Download lossless replay ZIP](SciPy_Isomorphic_Partition_Bijection_R1.zip)

SHA-256: `9e67e24184ed87c30e2d32786b1b18d779422a3534d85b80ef535a9d91634e1e` (552,626 bytes). Contains the primary archive, original BSD license, exact function excerpts, manifest, raw bounded results, commands, independent oracle and root review. Full upstream modules are linked by Git blob receipt rather than copied.
