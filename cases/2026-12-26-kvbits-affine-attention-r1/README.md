# KVBits R1｜獨立仿射注意力數學驗算

## Original sources / 原始出處
- 原作者：Lucian Bicsi / Hashgrid；[原始專案](https://github.com/hashgrid-labs/kvbits)
- [論文 v1](https://arxiv.org/html/2612.40502v1) §2.2–2.3，§3.2–3.3。
- [固定上游版本](https://github.com/hashgrid-labs/kvbits/tree/e486352b9c320e3740e52dc6be6e159a0d9ba1a6)；[原專案授權](https://github.com/hashgrid-labs/kvbits/blob/e486352b9c320e3740e52dc6be6e159a0d9ba1a6/LICENSE) 是非標準 MITNC-1.0。本案為獨立原創數學測試，未包含上游程式、模型、資料集、權重、文稿或原始 benchmark。無上游實作執行或效能背書。

## Results / 結果
- **PASS (synthetic CPU math only)**：300 個人工構造案例，289 組有效、11 組全遮罩 HOLD；1,158 個 query heads；3,339 個內積及 3,470 個獨立有理權重的輸出座標一致；最大絕對輸出誤差 3.553e-15。
- 另一套獨立凍結前參考測試 1,728 組，分數有理數精確一致，輸出最大差 4.441e-16；回放逐位元組一致。
- 反例：多組共用一個 softmax，不能分開各自正規化；混合 exact/latent 時，仿射值 bias 必須按 latent 機率質量加權。非線性解碼兩組相同均值則可有不同輸出。
- 幾何：28 層環形區段有 2,560 個座標使用 9 次、1,280 個使用 10 次；36 層局部座標都使用 12 次。
- **HOLD**：上游原生實作、GPU/Triton、模型精度、顯存、吞吐率與 32B–70B 推論。本文作者所報 99.32% 是平均分數的相對比例，不是逐 token 無損。

## Download & replay / 下載重播
[archive.zip](archive.zip) — 336,129 bytes, SHA-256:
`0bbc8baecd5ff546142bce1523cff89892bf8e32fbe263357d940c3a3183518a`

ZIP contains only original synthetic fixtures, Python stdlib scripts, outputs, negative controls and a manifest (21 entries). Extract to a new folder. On Windows or Linux with Python 3.12:
```sh
cd affine_attention_r1
python verify.py
python root_audit.py > replay.json
```
Compare replay.json against root_result.json; on Linux `cmp replay.json root_result.json` and `sha256sum -c MANIFEST.sha256`. On Windows compare SHA-256 with `Get-FileHash .\replay.json -Algorithm SHA256` and `Get-FileHash .\root_result.json -Algorithm SHA256`. Original test failure preserved; local path redacted in published log. See ROOT_REVIEW.md and README.md in the ZIP for scope and detailed conditions.
