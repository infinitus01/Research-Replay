# V-JEPA2 monitored-sampling weight transparency R1

A bounded source-derived CPU check, not a native training test.
Upstream https://github.com/facebookresearch/vjepa2 ; proposed PR https://github.com/facebookresearch/vjepa2/pull/209 (open/unmerged at review).
Base 204698b45b3712590f06245fbfba32d3be539812; candidate fork NeoZ-Lab/vjepa2 2365c8f146091076f3abb464b4a2a430bc83e7d1. MIT notice included with public source snapshots. No upstream model/code execution or weight downloads.
780 bounded dataset families, 37,440 cases, source-derived old monitored branch 18,720 blocked (assertion / optimized attribute); candidate 0 failures. Wrong rank stride 25,904 failures despite correct probabilities. Independent root exact rational/float tolerance checks 2,152,800; normal/-O same output. Reassignment control tests live forwarding, not native sampler dynamic behavior.
Native DataLoader/worker logger/training/GPU/performance HOLD. Counts are finite synthetic coverage, not real failure rates.

Compact deterministic replay: Python 3 and installed NumPy 2.3.5 required. Run sh replay.sh in extracted directory. Generates raw ~94 MB and independent expected ~50 MB locally; sha256, exact comparison and both Python modes. Neither file is stored in this compact archive. Full primary raw archive SHA256 4246589e9547880a26fe4cd830bd3983d1256d7896a52df309df719db2e8da4a. No CI/workflow requested.

## Replay archive
[VJEPA2_Weight_Transparency_R1_Replay.zip](VJEPA2_Weight_Transparency_R1_Replay.zip) — SHA-256 `22cd46887f40815cdfbb42f004cc34b87909605021f2906f8ef44e8f324a1047`; 27,346 bytes. Verified clean extraction and both normal/-O runs. Generated raw and independent oracle outputs are reproducible, omitted from compact archive.
