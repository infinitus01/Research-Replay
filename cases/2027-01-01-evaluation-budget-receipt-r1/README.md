# Evaluation Budget Receipt R1 | 評估工作量驗收

**FINITE_CPU_PASS / NATIVE_HOLD**. This is a self-authored finite arithmetic experiment. It does not reproduce a SciPy bug, benchmark the native optimizer, or infer real energy from request counts.

References (read-only): [SciPy](https://github.com/scipy/scipy), [PR #27512](https://github.com/scipy/scipy/pull/27512), [fixed base](https://github.com/scipy/scipy/commit/62773c8eba83d49ca2a287adb25130bde2a16430), proposed head `d1fece123a95b362fee1945bb7808fe62fcae79c`. No upstream code or data copied; upstream proposal is not a native result. The base source separately accounts for sampling and optimization evaluations, motivating an abstract receipt test.

自有六種事件、所有長度0–5的字串（9331條有限歷程）：成功A/B/C、失敗F、已有效快取H、執行前取消X。每一筆成本是無量綱的模型設定，不代表實際能耗。真實額度：實際執行<=3、模型成本<=6。最後一次改善前綴與僅有改善次數是負對照。若無最佳值，標U，不假造成功紀錄。

- 9331/9331 歷程通過獨立計數、前綴極小值及成本核算。3243條合格。
- 忽略最後改善後發生的工作：4725條不合格歷程卻被誤放；只計改善次數：6088條誤放。
- 前綴低估實際執行7135條，低估模型成本7783條。嘗試次數不同於實際執行7966條，完成次數不同於實際執行6342條。
- `A`和`AAA`都得到最佳0，但實際執行1和3、成本3和9；前者通過、後者超出成本6。`F`沒有最佳值卻仍花費2； `H`可完成但不重新執行。
- 在本有限集合中最佳0的成本範圍3–15，非單值；相同結果不能證明相同資源用量。

Replay with Python standard library, from an extracted directory (Windows/Linux):
```
python replay.py
python -I -O replay.py
```
`run.py` evaluates the ledger; `audit.py` independently recomputes each row using symbol counts and prefix minima, without importing the candidate. `OUTPUT_SHA256` checks generated CSV and summary. `CONTRACT.json` freezes assumptions and roster. `MANIFEST.sha256` checks packaged members. The full raw CSV is reproducible, compact archive does not include it. No native SciPy, 244/GPU, or physical testing.

License: original study files under MIT; cited SciPy separately under its own BSD-3-Clause license, no upstream source is included.

Compact archive: [archive.zip](archive.zip), 7522 bytes, SHA-256 `8092cec40e4b5c7099969e712d5ae8c33a63a83db10d87e336870552fc636115`. Extract and run replay.
