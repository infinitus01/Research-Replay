# llama.cpp EXAONE NFC R1 | independent finite CPU probe

**PASS: finite source-guard model. HOLD: actual llama.cpp BPE, GGUF metadata, Unicode implementation, native token counts and model behavior.** Not an upstream bug reproduction or benchmark.

- Original project: https://github.com/ggml-org/llama.cpp (MIT)
- Upstream proposal: https://github.com/ggml-org/llama.cpp/pull/36256
- Base: https://github.com/ggml-org/llama.cpp/commit/2bbde6cd123cb9e344cb7fe4f58746c7f28a204d
- Candidate: https://github.com/Godmook/llama.cpp/commit/8c42fc56cb131bb2e8d2348b7c4465215d57accc
- Original files inspected read-only: src/llama-vocab.cpp Git blobs base bc478f51dc2255b85adbdcab89977be02f9bb983 / candidate 561096326f530421bd1f0af05d7dbe91bdf354c8; MIT LICENSE e7dca554bcb802f98408383a864404e3aa4eacca. No upstream source bundled.

The upstream patch extends the NFC-before-regex BPE branch from RAON to EXAONE_MOE; legacy EXAONE is distinct. Author reported corpus counts are not reproduced here.

## Frozen experiment
- All 11,172 modern Hangul syllables vs L/V/(T) decomposition; 10,773 partial LV+trailing Jamo; five explicitly paired Latin/mixed canonical examples; eight non-equivalent and compatibility controls. 21,958 pairs x four pretypes = 87,832 labeled pair-tests; no statistical independence claim.
- Python unicodedata NFC encodes candidate/failure model; independent expected strings use explicit Hangul arithmetic and fixed witness table. Only well-formed strings and source guard model.
- Old EXAONE_MOE: 21,950 non-equal canonical pairs instead of required equality. Candidate zero exact-byte mismatches across 87,832 labels. A blanket NFC switch mutated unrelated pretypes in 43,900 labels; NFKC collapsed 12 non-equivalent pair-pretype labels (six pairs in each enabled pretype). A split-first per-codepoint toy control failed 43,898 rows; not a claim about llama.cpp's real regex splits.
- EXAONE_MOE second string UTF-8 bytes across canonical labels: old 164,019 vs candidate 65,854. This is a BYTE count proxy, not BPE token count or saved VRAM.
- Source guard, canonical equality, byte identity, scope and semantic non-equivalence are distinct gates. Native/tokenizer tables, actual models, runtime and speed remain HOLD.

## Reproduce (Python 3 stdlib, no weights)
Extract archive.zip into a new directory. Run `python freeze.py`, then `python primary.py > reproduced_summary.json` and `python audit.py > reproduced_audit.json`. In Windows PowerShell use cmd or output redirection with compatible UTF-8 encoding; for exact replay use `python replay.py`. Full raw labels are regenerated deterministically. Existing original reports are not overwritten by replay. SHA-256 is recorded in MANIFEST.sha256.

All original and new work is self-authored synthetic fixture code; source URLs supplied for provenance. No 244, GPU, external upstream writes or native model download.

[Download the compact replay ZIP](archive.zip) — 7,524 bytes, SHA-256 `8229aeea29e0d30dc8ec081848710fa8527ce0f514439b71f9df4259a7e504b0`.
