# Repeated Asset Work Identity R1

Independent finite arithmetic/event-order check inspired by [three.js](https://github.com/mrdoob/three.js), [PR 36223](https://github.com/mrdoob/three.js/pull/36223), [pinned commit](https://github.com/mrdoob/three.js/commit/e53d5a1fa593d892927422f1d175fd79bd530945). Original source checks its cache again after an asynchronous load and before geometry processing; it only caches parts. The author's timing and geometry-processing counts are not independent measurements. This own idealized model is not a defect reproduction and executes no upstream code.

**CPU finite contract PASS:** 164,256 cases, all legal start/ready orders of 2–4 requests, binary immutable asset keys and all four cacheability subsets. Eager work after initial miss before second check: 587,344 builds; check before build: 480,768 builds (18.15% fewer), with 75,520 cases strictly less work. Both yield expected geometry key, transform and unique request instance in each case. Independent audit uses permutation enumeration and earliest-ready position, recomputes build counts and expected identity strings. Two same-key cacheable requests both begin, then both become ready: eager builds twice, delayed once, identical results. Separate negative control: same filename but differing semantic revisions cannot share solely by filename. No claim this is a defect in Three.js. Native loader, timing, CAD, GPU and 244 HOLD.

## Replay
Python 3 standard library only, from the extracted directory:
```
python solve.py
python audit.py > audit.json
python -I -O solve.py
python -I -O audit.py > audit.json
```
After either mode, SHA256SUMS verifies exact CSV and JSON; audit raises on wrong values or identities, including under optimized Python. Full private archive has raw rows; compact public archive regenerates them. Solver attempt 1 (1.222s) and audit (2.405s) checked build counts; attempt 2 (2.798s) and audit (3.400s) added explicit per-request identity strings for independent validation. No cancellation, rejection, eviction, real network, rendering or latency modeled. No upstream code copied; original MIT upstream, self-authored finite test.

[Download replay ZIP](archive.zip). SHA-256: `a6fe2e4c6eedff8e35ee064db81ddc9a1e17d436b76f5153161c8e2a15dcfa46`.
