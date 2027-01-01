# Quantile Loss Decision Identity R1

Source: [scikit-learn PR 32903](https://github.com/scikit-learn/scikit-learn/pull/32903), [fixed documentation source](https://github.com/scikit-learn/scikit-learn/blob/663cf5f5592f0b22c5d54ae31bcb64a85baeaff6/sklearn/tree/_classes.py), criterion quantile (pinball loss). Source read only; no copied upstream code or native execution. No claim concerning the library's chosen tie behavior.

## 結論

相同最小 pinball loss 不代表有相同最佳預測或相同門檻決策。

自有有限模型：樣本長度1–4，觀測0–4，正整數權重1或2；q=1/4、1/2、3/4；固定四個行動門檻1、2、3、4。測試包括重複樣本與排序變化，不把它們當獨立真實資料。依累計權重求完整連續最優區間，對0、0.5、…、4精確枚舉損失；獨立展開權重與絕對值公式驗證半步格所有最小解，區間外另由分段斜率性質排除。

| 檢查 | 結果 |
|---|---:|
| 樣本與q組合 | 33,330 |
| 最優區間／格點核對 | 33,330/33,330 |
| 最優解不唯一 | 4,700 |
| q=1/4、1/2、3/4 不唯一 | 980、2,740、980 |
| 四個行動門檻組合 | 133,320 |
| 最優解中存在不同門檻決策 | 7,060 |
| 獨立核對欄位 | 266,640/266,640 |

## 手算反例

y=0、4，等權、q=1/2。當預測 a 在[0,4]內，兩點的損失總和是 (a+4−a)/2=2，均為最優。若後續的門檻是3，預測0與4會有相反的決策，儘管 loss 完全相同。

最小損失、最佳解集合、門檻決策、上下游政策各自驗收。只有明確指定 tie rule 或所有最優解均有相同決策，才授予特定門檻決策的確定性。若後續分類只知道同一loss而不知最優解或選擇規則，保留 UNKNOWN。

適用於有限合成資料驗收，非生產或金融決策建議；不宣稱實測散熱、原生樹模型、速度或實際發生率。Native/GPU/244 HOLD。

## Replay

Python 3 標準庫，正常及 -I -O 模式：

    python replay.py output
    python verify.py output

完整封存包含可逐列重建的 cases.csv；公開精簡版可用同一程式重建。SHA256SUMS 記錄原始包內容。
