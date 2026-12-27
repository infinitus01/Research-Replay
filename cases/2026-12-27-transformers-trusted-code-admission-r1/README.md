# Transformers trusted-code admission R1 — recovered replay

🟢 **Limited CPU policy replay PASS**. 🟡 **First-run raw integrity, native Transformers, artifact resolution/TOCTOU, transitive trust, sandbox, and actual security guarantees HOLD.** No remote code was executed.

- Original project: [huggingface/transformers](https://github.com/huggingface/transformers)
- Original open [feature proposal #52426](https://github.com/huggingface/transformers/issues/52426), not a confirmed vulnerability or an official fix.
- Source pin: [f49b28caecaa62d8ada68f639d06aad8b2aea7b6](https://github.com/huggingface/transformers/commit/f49b28caecaa62d8ada68f639d06aad8b2aea7b6).
- [Download reconstructed replay ZIP](archive.zip) — 299,804 bytes; SHA-256 `316635ead5c9c6ce1028676fa7be309e3b00cc6b14bdf5fc5c4399f1e42d63d3`.

## Results
All 34,560 synthetic combinations used inert event labels only. Source-derived selection admitted 5,760; strict policy admitted 168 (same repository 112, cross repository 56, directory 0). All 34,560 candidate decisions matched an independent ordered decision table. Five intentional negative controls diverged (4,872/154/98/720/1,800). These are policy differences, **not discovered vulnerabilities or attack counts**. The proposed strict rule requires an explicit immutable request or same-repository inherited immutable model pin, a matching synthetic resolved identity, and exact repository/commit allowlist. It is stricter than the feature proposal for symbolic revision resolution.

The initial unarchived raw results were lost during a cloud snapshot discontinuity. The reconstructed run reproduces the recorded initial summary exactly, but does not establish first-run raw byte identity. See INCIDENT.txt in the archive. Independent clean unpack/replay verified all 22 manifest entries, three source Git blob identities, and exact normal/-O output against the recovered archive (including summary). The package contains only synthetic policy and public Apache-2.0 source evidence, no downloaded remote model executable code, credential, or real-world payload.

## Replay
Extract the ZIP into a new directory. From that directory:

```sh
sha256sum -c frozen.sha256
python candidate.py > new.jsonl
python review.py new.jsonl
python -O candidate.py > new-opt.jsonl
python -O review.py new-opt.jsonl
cmp new.jsonl new-opt.jsonl
```

Compare each new result with summary.json. The original source files are evidence only and never imported by the experiment.
