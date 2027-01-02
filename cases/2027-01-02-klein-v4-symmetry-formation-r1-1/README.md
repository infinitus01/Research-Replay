# Klein V4 Symmetry Formation �X R1.1 public replay

This is a new version, not an overwrite of R1. [Predecessor R1 at immutable commit](https://github.com/infinitus01/Research-Replay/tree/10ed310d8fcbb856391da345c930ccf43cf05f4d/cases/2027-01-02-klein-v4-symmetry-formation-r1). Research inspiration: [Dr. Logvinovich](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/tree/bf1880225beaeed783a319d158c704a8a99c9edd); [pinned addendum](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/blob/bf1880225beaeed783a319d158c704a8a99c9edd/platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.tex). Original source is linked; not copied here.

The original independent R1.1 verification used Windows Python 3.11.9, Windows Python 3.12.11 and Ubuntu WSL Python 3.12.3: 665 named tests (664 distinct input bytes), 18 accepted positive / 647 rejected negative in each environment; 1,995 judgments, zero false accepts/rejects in the defined test set. 524,284 prime labels matched. Canonical RESULT SHA256 b7c9ee3f0fee256cffb0c5aa883eb7bba5e6e60c1252956a72f50fbbc652f02d. Prior reviewer accepted two one-digit alterations (21 to 22, 217 to 218); the revised reviewer rejects them. Legitimate formatting changes are accepted semantically but distinguished from canonical byte equality.

The finite numerical conclusion remains 217 all-prime four-member orbits in scope a=3..19, and in the specified B=2,m=0,k=7 cyclic test 28 exact nonzero versus 21 modulo 3 survivors. This is a finite discrepancy, not a refutation of all other claims or proof of asymptotic behavior.

## Public vs original archive
This curated replay deliberately excludes third-party LaTeX, private administrative records, and the large redundant generated per-test payloads. The original full archival SHA256 is 9c12f7b98b89e902123fe61d303ea4a41f18029e9e124088a5e21554c8574b11 (not the public ZIP). Original R1 original ZIP hash 68621bf9edcea6c1247be87e9cea41915bf9b11300906df4e90cd7a9caa3bda1 is preserved offline. The nested public baseline R1-CPU.zip is a curated derivative containing 16 exact unmodified own computational inputs plus regenerated manifest, SHA256 4ad1efb1a8e8ea441c394e68104ffbaa5af74864a5d47efe9205eeb690c792d2. Public evidence.py differs from original only at archive SHA and manifest count; numerical reviewer, producer, controls, and replay.py byte-identical. Original three summaries/ATTESTATION are retained separately as historical evidence; they refer to the original archive. Original R1.1-zh-TW.md describes original full archive, not all files in this public derivative. Public replay was actually executed on Windows Python3.11.9 and verified all 665 verdicts, original test JSON, prime labels and oracle output byte-identical. Public validation summary describes the curated archive; no claim of new three-platform execution of this derivative.

## Reproduce (CPU-only standard library Python 3.11+)
Unzip, verify SHA256SUMS, then run:
```text
python -I -B replay.py --out fresh
```
The script recreates the 665 case payloads, verdicts and canonical output (fresh directory must not already exist). Compare fresh/r11/RESULT.json to RESULT-R1.1.json and fresh/summary.json to the expected scope in public-validation-summary.json; platform-dependent legacy byte representations may vary. No network, GPU, or upstream software needed.

[Download curated replay ZIP](archive.zip) — SHA-256 `1613336a02f040b47a711782c557ffba5fcc531d3119f55a5deab81cd0528fea` (98,910 bytes).
