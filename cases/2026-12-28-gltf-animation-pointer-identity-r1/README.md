# glTF-Blender-IO animation pointer property identity R1

## Sources
- Original project: [KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO).
- Original [PR #2839](https://github.com/KhronosGroup/glTF-Blender-IO/pull/2839) (open/unmerged at audit).
- Frozen [base](https://github.com/KhronosGroup/glTF-Blender-IO/tree/18ed65a97898dd0d45f31ffca26513cf3460c2a6) and [candidate](https://github.com/KhronosGroup/glTF-Blender-IO/tree/fc68e5639527243d92d4d6ba74ca9c737cef8bcc).
- JSON Pointer semantics: [RFC 6901](https://www.rfc-editor.org/rfc/rfc6901.html). Original project Apache-2.0 source and license preserved in the archive.

## Result
9,372 source-derived bounded CPU cases (781 names of length 0–4, 6 namespaces, 2 helper sites), 18 controls. Old/old fails the joint RFC identity/import contract in 7,920 cases (3,864 malformed syntax; 864 wrong resolved IDs; 5,280 import-only failures). Candidate/candidate: zero. Reversing escape order fails 5,280; reversing decode order fails 1,020; decoding before splitting fails 5,280. Old/new and new/old both fail 7,920. The no-decode variant intentionally duplicates new/old; not independent evidence.

The 74,976 variant records were independently checked against an RFC token/structural identity oracle; normal/-O clean replay matched raw files, controls and summary. Root separately parsed all records, resolved identities, checked counts and inspected negative controls, then repeated clean replay. These finite synthetic cases are not real asset incident probabilities. Native Blender, Blender RNA quoting, animation values, glTF validator, native crashes and performance remain HOLD. Author fixture is the public JSON only, not a full scene replay.

## Replay
Download [archive.zip](archive.zip), SHA-256 `af12e3636df9f995b393c8e30c56662af5c006c27c2486a682feab4f40ff4e2e` (448,715 bytes).
Extract to a clean folder and run `sh replay.sh` (Python 3.12 standard library; normal and optimized checks). See `README_zh-TW.md`, `SHA256SUMS`, frozen source, raw records and negative controls inside.

No upstream changes, native Blender execution, GPU or real scene claims.
