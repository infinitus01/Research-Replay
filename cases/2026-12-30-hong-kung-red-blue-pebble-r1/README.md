# Hong–Kung red-blue pebble R1

[繁體中文報告](2026-12-30_Hong_Kung_IO_zh-TW.md)

Independent finite DAG model of Section 2 of Hong & Kung (1981), DOI 10.1145/800076.802486. Run `python replay.py` (standard library); verify `SHA256SUMS.txt` before replay. The two exact shortest-path implementations agreed for 256 labeled capacity/graph pairs. Same vertex and edge counts can require different minimum I/O costs (3 vs 4 with S=3); 31 of 64 improve from S=3 to S=4. This is not a reproduction of FFT or matrix multiplication asymptotic bounds, native GPU/KV performance, or hardware energy. Native HOLD.
