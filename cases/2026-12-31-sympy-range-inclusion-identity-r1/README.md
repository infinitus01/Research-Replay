# SymPy-inspired finite arithmetic progression inclusion identity R1
PASS_CPU_FINITE_PROGRESSION_ONLY — native SymPy HOLD

原始來源 [SymPy PR #32076](https://github.com/sympy/sympy/pull/32076)，合併 [8cd4a629bd114efa6bfef3c7175bb75653994987](https://github.com/sympy/sympy/commit/8cd4a629bd114efa6bfef3c7175bb75653994987)。[合併源碼](https://github.com/sympy/sympy/blob/8cd4a629bd114efa6bfef3c7175bb75653994987/sympy/sets/handlers/issubset.py) L71–81 針對有限整數 Range 增加子集判準；作者報告 119 passed、5 xfailed 與一萬組小型比較無不符。這是作者結果，非本次原生實測。上游 [LICENSE](https://github.com/sympy/sympy/blob/8cd4a629bd114efa6bfef3c7175bb75653994987/LICENSE) BSD-style，來源 blob 固定於 contract.json。本封存僅獨立自寫有限整數數學，自己的程式及資料採附 LICENSE.txt，並未執行、複製或重現上游程式。

## 有限驗收
令有限等差序列以 start 開始，每次增加非零 step，正向須小於 stop，反向須大於 stop；stop 不包含在內。A 為 B 子集，若 A 空則成立；A 單點只需檢查該成員；A 至少兩點則：

1. A 的實際兩端點均為 B 成員（包含邊界與模同餘）。
2. abs(B.step) 整除 abs(A.step)。

必要性：A 的相鄰兩成員同時屬於 B，兩者差必為 B 步長的倍數。充分性：實際兩端皆位於 B 的邊界內，且步長整除使所有中間 A 點與 B 維持同餘。只適用於有限整數等差集合。

| 合成試驗 | 結果 |
|---|---:|
| 區間參數組合（start/stop −3…3、step ±1…±4） | 392 |
| 空集合參數 / 單點參數 | 224 / 100 |
| 有序 pair，獨立顯式集合 oracle | 153,664，零不符 |
| 子集真 / 假 | 92,708 / 60,956 |
| 僅查實際邊界包含造成假陽性 | 1,764 |
| 僅查實際兩端成員造成假陽性 | 90 |
| 對單點也強制步長整除造成假陰性 | 1,442 |
| 同元素數量但集合不同 | 10,370 |
| 同宣告 start/stop 及元素數量但集合不同 | 24 |
| 同實際最小/最大值但集合不同 | 140 |
| 同實際 min/max 且同數量、集合不同 | 0 |
| 同集合卻不同遍歷順序 | 48 |

例一：A=[−3,−2,−1]，B=[−3,−1]。兩個 A 實端點都是 B 成員，但中間的 −2 不是，故 A 並非 B 子集。

例二：range(−3,1,2) 與 range(−3,1,3) 均由宣告邊界 −3/1、兩個成員組成，實際卻分別為 [−3,−1] 與 [−3,0]。然而若比較的是非空集合「實際」min/max 與 cardinality，單一整數等差集合本身有唯一解：當 n≥2，正步長 = (max−min)/(n−1)；n=1 時同一點即決定集合。不能宣稱在這個限定模型內存在同實端點/數量但集合不同的反例。

例三：range(−2,0,1)=[−2,−1] 與 range(−1,−3,−1)=[−1,−2] 的集合相同，座標索引 0/1 所對應的元素卻互換。若目標是集合成員關係，兩者等價；若還要重放遍歷，不能視為同一序列。

測試為凍結有限相關案例，非實際故障率。原生 SymPy、符號變數、無限 Range、其他集合型別、性能、硬體均 HOLD。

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
Compact package includes self-authored code, source references, frozen contract, summaries and full-output hashes. Full additionally includes every range descriptor and pair outcome. Exact replay recorded on this toolchain only.


Original project: [SymPy](https://github.com/sympy/sympy).

[Download self-contained replay ZIP](archive.zip), SHA-256 `6ab383cb0b442e6e8c795edec2c780fe839718614db2c56178a0b16060810f08`.

Root review independently confirmed nine set-count statistics and normal/optimized clean replay for both packages. Windows: extract archive, run `python experiment.py --out replay`, `python verify.py --out replay`.
