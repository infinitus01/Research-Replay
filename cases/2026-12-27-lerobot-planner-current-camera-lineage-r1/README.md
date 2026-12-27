# LeRobot R1 — current-camera lineage

- Original project: [huggingface/lerobot](https://github.com/huggingface/lerobot).
- Open proposed change: [PR #5879](https://github.com/huggingface/lerobot/pull/5879). This is not a merged fix.
- Frozen sources: [old 9f447665](https://github.com/huggingface/lerobot/commit/9f4476652dc4371618fcbe1607620e2e3b9e46a2) and [proposed ce0f9168](https://github.com/NOSTALGIA1000/lerobot/commit/ce0f9168d7009aabf4bfd150c6df5c4168ca77b5).

**Independent test:** 1,404 finite synthetic CPU inputs; exact vetted AST functions from both pinned planner files with an inert simulated submission, not a real VLM or native LeRobot runtime. Original files and Apache-2.0 LICENSE preserved. Old: 468/546 invalid selected-current cases passed content assembly and fake submission; proposed: 0/546. Old: 10 rejected calls trimmed assessment history; proposed: 0. No-camera admission/image-payload parity, but five malformed-current cases differ in FIFO side effects. Independent oracle matched all 2,808 mode results and 5,616 mutation outcomes. A past pixel labeled as current still passed shape validation; real capture time/authenticity, network serialization, robot runtime, physical stop and performance remain HOLD.

[Download exact replay ZIP](archive.zip) · 91,130 bytes · SHA-256 `5cd97429810044058b8857b536570c1b38d0b475e2cf321b9f0deb906891f788`.

Replay on Windows/Linux in a disposable directory with Python and compatible NumPy 2.3.5 / Pillow 13.0.0 available: extract outer ZIP, extract nested original ZIP to `primary`. Run `python verify.py .` and `python -O verify.py .` from primary before creating outputs; then `python run.py replay.jsonl > replay_summary.json`. Compare replay to raw and summary by SHA-256 (or `cmp` on Linux). From outer directory run `python lerobot_planner_r1_root/oracle.py expected_replay.jsonl`, `python lerobot_planner_r1_root/verify.py primary expected_replay.jsonl`, `python lerobot_planner_r1_root/mutants.py primary`. Artifacts include exact upstream source/receipt/license, original raw and replay manifests, independent reference and negative controls. No weights, personal data, or hardware traces.

原作者候選與研究驗算分開；不宣稱機器人安全停車或真正即時影像。
