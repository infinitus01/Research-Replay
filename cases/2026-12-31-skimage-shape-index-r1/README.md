# scikit-image shape_index analytical geometry R1
PASS_CPU_QUADRATIC_HESSIAN_ONLY — native scikit-image HOLD.

上游 [PR #8437](https://github.com/scikit-image/scikit-image/pull/8437)，合併 [2dc7c192a871cd3706f20904087778b69f427837](https://github.com/scikit-image/scikit-image/commit/2dc7c192a871cd3706f20904087778b69f427837)。[合併版源碼](https://github.com/scikit-image/scikit-image/blob/2dc7c192a871cd3706f20904087778b69f427837/src/_skimage2/feature/corner.py) L597–599 使用二參數反正切，平面另保留 NaN；作者指出等值非零 Hessian 特徵值時帽／杯符號需維持正確。作者報告 targeted 4 passed、full corner 142 passed、doctest 13 passed，非本次測量。[LICENSE](https://github.com/scikit-image/scikit-image/blob/2dc7c192a871cd3706f20904087778b69f427837/LICENSE.txt) 主專案 BSD-3-Clause；本包只有獨立自作抽象數學，不包含上游程式、原生圖像算法或失敗重現。

## 繁中摘要
將二次曲面 Hessian 的特徵值排序為 λ1≥λ2，定義 s = −2/π atan2(λ1+λ2, λ1−λ2)，兩值皆零時未定義。正尺度與正交座標轉換不應改變該指標，反號則顛倒。候選以 Hessian trace 與 spectral gap 計算形狀，分離 oracle 確認有理數特徵多項式／特徵方向，並以對角特徵值和互餘角公式獨立核對。

| 有限試驗 | 結果 |
|---|---:|
| 37 eigenvalue pairs ×5 正尺度 ×6 正交框 ×2符號 | 2,220 列 |
| 指標有定義／未定義 | 2,160 / 60 |
| 等值非零（cap +1 / cup −1） | 240 / 240 |
| 等量反號鞍形（s=0） | 240 |
| H、−H 配對，Frobenius norm 與 determinant 相同 | 1,110 |
| 上列有非零 s 而反號 | 960 |
| 獨立數學 oracle 最大 s 誤差 | 1.11023e−16 |
| 假想固定絕對 gap≤1e−12 將非等值誤當成相等 | 324 列 |
| 假想固定 trace/gap 都≤1e−12 將非零誤當零 | 228 列 |
| 15 母設定 ×9 對角擾動 | 135 列 |
| 在有限擾動內 trace 正負皆可能 | 9/15 |
| 在有限擾動內可能全零 | 3/15 |

例如 diag(1,1) 與 diag(−1,−1)，Frobenius norm 都為 sqrt(2)，det 都為1，s 卻分別為 −1、+1。僅看範數或 determinant 無法驗收正負形狀語義。極小正尺度下真非零且精確形狀不變，固定絕對閾值則可能把它誤判為平面。這些閾值只是 toy 控制，不是上游方法或實測容差。擾動只在既定有限格點枚舉，不能聲稱所有連續誤差或材料幾何皆被覆蓋。

### Hessian 不必等於真實曲率
圖形 z=(x²+y²)/2+g*x 在原點 Hessian 始終 I，該 Hessian 指標 −1。但真實圖形主曲率由第一、第二基本形式決定，沿 x,y 分別是 (1+g²)^(-3/2)、(1+g²)^(-1/2)。g=0、1、2、3 時真實曲率指標約為 −1、−0.795167、−0.625666、−0.563451。零梯度時此例兩者一致，非零梯度時未必。這是指定解析圖形，不是原生圖像 Hessian 或實物 CAD 曲率測試。

### 稽核紀錄
先凍結初稿；執行前澄清反射框架文字，明定浮點中間 trace/gap 相對矩陣尺度的誤差限。首次候選運行完成，獨立驗收器因字面數值 −1 未收錄而停止，未給判定。只允許一次修復重試：補 parser，保留全部首次原始輸出；第二次候選輸出與首次三檔位元一致，oracle PASS。完整包保留兩次資料和草稿；公包保留 ATTEMPT_LOG.txt。無原生、GPU、244、真實量測、性能或其他上游算法結論。設定為配對相關有限案例，非獨立統計樣本。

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
Compact archive includes self-authored programs, source references, frozen contract, aggregate summaries and expected raw output hashes. Full includes every raw row and the retained pre-execution and first-attempt evidence. Byte-identical replay established on the recorded toolchain, not promised on different platforms.
