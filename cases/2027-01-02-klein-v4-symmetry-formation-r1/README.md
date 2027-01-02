# Klein V4 mirror symmetry and number-theoretic structure — finite replay R1

An independent small computational investigation inspired by [Dr. Logvinovich's Klein V4 mirror-primes project](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/tree/bf1880225beaeed783a319d158c704a8a99c9edd). The source examined is [v2.3 of the addendum](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/blob/bf1880225beaeed783a319d158c704a8a99c9edd/platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.tex). This is a bounded independent replay, not a claim to disprove the full manuscript or establish an asymptotic theorem. The scripts are independent; no upstream code was executed.

## Question

What is induced by symmetry alone, what is induced by modular arithmetic, and what still requires a primality test?

For odd binary strings of width a+1 with both endpoints fixed at 1, let R reverse the bits and C complement the interior. Then C(N)=3*2^a-N, R²=C²=I, and RC=CR. These operations act on all such integers, not just primes. Modulo 3, R(N)≡(-1)^a N and C(N)≡-N, so divisibility by 3 is invariant throughout an orbit.

## Finite enumeration (a=3..19)

- 524,284 integers; 1,532 two-element orbits, 130,305 four-element orbits, no singleton.
- Four-element orbits with respectively 0, 1, 2, 3, 4 prime members: 72,844; 37,038; 16,892; 3,314; **217**.
- All four coprime to 3, 30, 210: 87,040; 32,797; 17,574 orbits respectively.
- Examples: {19,23,25,29} satisfies the symmetry but contains composite 25; {277,337,431,491} is all prime.
- In the narrower family N=2^a+2^b+1, 1≤b<a/2, 81 candidates were tested; the only all-prime four-orbit in this range is a=19,b=9: {524801,525313,1047551,1048063}.

Preserving the observed prime counts within each floor and residue class modulo 30 or 210, the uniform without-replacement label-permutation null gives expected counts 253.728 and 253.477, respectively, versus 217 observed. These are conditional finite expectations, not p-values or evidence about the asymptotic prime distribution.

## Character geometry

For integers coprime to 30, the Jacobi-character triples (2/n),(3/n),(5/n) label eight vertices; each occurs for four of the 32 invertible residue classes modulo 120. Distinct composite examples 77,91,133,299,247,161,143,49 cover all eight vertices. This extension is not prime Frobenius data; the examples need not meet the manuscript's additional mirror-prime construction constraints. A zero vector sum also does not imply full vertex coverage without distinctness: 77,187,403,413 versus 49,119,121,169 occupy just two opposite vertices. This separates the geometric encoding from primality.

## Bounded cyclic-survivor check

In the exact scope B=2,m=0,k=7 of the pinned addendum's Theorem 2 cyclic-survivor expression: all 127 non-all-positive sign cases, via gaps 1/2 and their seven cyclic rotations, give 28 survivors if one only excludes zero signed sums, but **21** if one excludes all multiples of 3. Gaps (1,1,2,2,2,2,2) yield signed sums (6,-4,6,6,6,6,6); the initial integer 5463 is divisible by 3. The distinction is between integer nonzero and nonzero modulo F_0(2)=3. This check addresses that formula and parameter choice, not the other theorems. A related discussion was already raised by [another commenter](https://x.com/BlakeStone/status/2139186667923599651); no claim of priority.

## Reproduce

Python 3.10+ standard library only, offline.

    sha256sum -c SHA256SUMS
    python probe.py
    python review.py
    sha256sum -c SHA256SUMS

The candidate sieve and independent trial-division oracle agree for all 524,284 integers; 17 Burnside counts, 34 stratified expectations, 48 character checks, and 127 cyclic cases were independently checked. The two JSON outputs were byte-identical in a clean replay. An initial reviewer mismatch due to absent zero Counter keys was corrected without changing the candidate result.

**Question for the author:** If we separate group-induced symmetry from modular and primality filters, are there additional invariants that predict which four-element orbits are all prime? This is the direction we would be interested in exploring.

Finite computation PASS; general distribution, novelty, and other theorem claims HOLD.
