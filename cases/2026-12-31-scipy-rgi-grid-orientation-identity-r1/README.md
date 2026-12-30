# SciPy RGI grid orientation and dtype identity R1
PASS_CPU_FINITE_GRID_ONLY — native SciPy HOLD

Upstream [PR #27429](https://github.com/scipy/scipy/pull/27429), merged [62773c8eba83d49ca2a287adb25130bde2a16430](https://github.com/scipy/scipy/commit/62773c8eba83d49ca2a287adb25130bde2a16430), base 0c90c7b0a1f9e46c569bbce9257b8cf50a92646e, head 695b3ed81ad68f632fc1a6714f551e3fe434c880. [Old source](https://github.com/scipy/scipy/blob/0c90c7b0a1f9e46c569bbce9257b8cf50a92646e/scipy/interpolate/_rgi.py) L351–356 and L408–410, [merged source](https://github.com/scipy/scipy/blob/62773c8eba83d49ca2a287adb25130bde2a16430/scipy/interpolate/_rgi.py) same line regions: integer values are converted to float, and the changed line uses the normalized stored values when reversing descending axes. Upstream author describes a PCHIP integer truncation issue and regression cases for linear/PCHIP/cubic; PR description says fork CI was skipped. None of those native tests was run here. Source BSD-3-Clause [LICENSE](https://github.com/scipy/scipy/blob/62773c8eba83d49ca2a287adb25130bde2a16430/LICENSE.txt). Contract records verified blobs. All code here is an independent finite mathematical model and does not reproduce or copy SciPy's implementation.

## 繁中摘要
座標排序與資料型別是兩種不同契約。把降序網格調整成升序時，原始格點、已正規化的數值及型別應維持一致。此合成模型採 1–3 維、每軸 2–4 格點、所有軸方向及物理欄位排列、四種解析多項式場及每個 cell 五組有理查詢權重。軸名稱轉換是獨立 toy 包裝，不是 SciPy 原生 API。

| 驗收 | 有限結果 |
|---|---:|
| 設定 / 網格頂點 | 920 / 24,904 |
| 查詢列 / 獨立解析純量核對 | 43,440 / 173,760 |
| 最大絕對誤差 | 9.47391e−14 |
| 假想保留整數型別的設定 / 頂點 | 585 / 16,209 |
| 假想未正規化 dtype 的查詢列 | 28,170 |
| 上列恰在格點、數值仍為整數 | 11,268 |
| 假想整數輸出截斷（非 native）造成數值差 | 7,462 |
| 忽略降序方向導致格點身分錯 | 20,480 |
| 忽略方向造成查詢值錯 | 24,884 |
| 錯掛軸名稱但不改數值頂點 | 20,288 |
| 上列涉及錯軸名稱查詢 | 35,040 |
| 只錯掛軸名的查詢值差 | 0 |

最小例：一維軸 x={0,2}，解析場 f(x)=−3+x。x=0 的正規型別是 f64，即使值仍恰為 −3；x=0.5 時真值 −2.5，假想截斷至整數得 −2。這只是獨立模型中的值與型別反例，非 SciPy PCHIP 或 cubic 的重現。對純量值的需求不一定要求資料來源身分；若後續還要對應格點或軸名，純量結果正確不足以證實這項契約也正確。

候選以 multilinear corner weights 求值，獨立 oracle 直接解析多項式代入精確有理座標並重新構造網格/身分/數值收據。候選 toy 截斷觀察使用 1e−12 向外修正避免浮點數恰落整數邊界的誤判，獨立 oracle 對 exact Fraction 直接 trunc；凍結樣本均通過。所有計數是有限設定與查詢，不是實際 bug 比率。未執行原生 SciPy、PCHIP/cubic、非單調或外插、其他 dtype、非有限值、校準或硬體。

## Replay
Python 3.12.16 standard library only.
```
sha256sum -c SHA256SUMS.txt
python3 experiment.py --out replay
python3 verify.py --out replay
(cd replay && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
python3 -I -O experiment.py --out replay_o
python3 -I -O verify.py --out replay_o
(cd replay_o && sha256sum -c ../EXPECTED_OUTPUT_SHA256.txt)
```
Compact package includes source references, contract, self-authored programs, expected output digests and aggregate raw-derived receipts. Full additionally contains all settings and query outcomes. Exact replay is recorded on this toolchain, not promised across platforms.
