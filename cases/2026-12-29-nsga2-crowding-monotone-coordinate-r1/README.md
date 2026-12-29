# NSGA-II R1 — crowding distance and coordinate choice

Original paper: [Deb, Pratap, Agarwal & Meyarivan (2002), IEEE Transactions on Evolutionary Computation 6(2), 182–197](https://doi.org/10.1109/4235.996017), [original paper mirror §III-B and III-C, pp.185–186](https://dynamics.org/~altenber/UH_ICS/EC_REFS/GP_REFS/MULTI_OBJ/DebPratapAgarwalMeyarivan.pdf#page=4). This case implements the mathematical definition independently; it does not reproduce the paper's benchmarks, code, or PDF.

## Result
Both objectives minimized. All 15,876 four-point strictly nondominated antichains defined by two independent four-element subsets of 0..8, six coordinate transforms, capacity 3: 95,256 labelled rows. Additional 3×3 grid four-point mixed sets: 3,024 labelled rows. All strictly increasing transformations preserve dominance and rank. Positive affine: no retention changes. Single x-square: 4,961 changes (3,413 strict reversals); y-square: 3,515 (3,413); double-square: 1,778 (1,068); x-cube: 6,998 (5,450). Ties use a declared stable ID convention. Zero-range handling is a convention, not attributed to the original paper.

Four points (0,4),(1,2),(2,1),(3,0). The two interior crowding distances are 17/12 and 7/6 originally, then 43/36 and 25/18 after x→x². The winner changes without any rank change. No-normalization control breaks affine invariance (851 changes).

Independent exact Fraction check and root integer common-denominator check: 98,280 raw rows, 687,960 top-level fields, unique keys. Normal and optimized (-O) replay and raw-output SHA match. These are finite synthetic mathematical cases, not frequencies in material optimization. AlEvolve real search, physical properties, performance on other front sizes, and full NSGA-II benchmark remain HOLD.

## Replay
Download [archive.zip](archive.zip), extract in a clean folder, run `python replay.py` (standard library, Windows/Linux). Regenerates JSONL and verifies exact expected hashes, both independent checks, normal/-O.
Archive 12,941 bytes; SHA-256 `47310ecbbd7505c8f87ae5f4d37856ae9e2cd457741aba2b5dabf8faf843fbf3`.
Original paper cited, not redistributed. All included code and generated data written for this study.
