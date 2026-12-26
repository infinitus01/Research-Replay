# Warp R1 — 中央場、粒子互作用與數值驗收

**證據層級：** 自寫 NumPy CPU 數值模型、獨立標量參考；並非原生 Warp kernel 或 GPU benchmark。

| 判定 | 實際結果 |
|---|---|
| PASS（有限範圍） | 24 組；75,220 粒子步的 float32 位置與速度逐拍重播精確一致；獨立能量、動量與負對照收斂檢查 |
| FAIL（原公差保留） | 16 粒互作用的 3 條完整 float32/float64 軌跡最大分量差 0.000758793、0.001021832、0.000409241，均超過 0.0002；近中心局部跨精度亦有超界 |
| HOLD | 原生 Warp CPU/GPU、百萬粒吞吐、實物物理；官方 wheel 連線逾時，未安裝或執行 |

官方 README 的百萬粒示例是原點中央場 O(N)，不是全對互作用 O(N²)。固定初態、只移動另一粒，中央場指定粒下一步完全相同，而互作用速度最大分量改變 0.03833906（模型單位）。中央 64 粒 T=1 時，dt 由 0.01 減至 0.0025，最大相對能量漂移由 3.6138% 降至 0.8109%；近中心 r=0.1 的另案一步可達 1688.99%。不代表原生 Warp 效能或任何真實環境精度。

## 原始專案和版本

- NVIDIA： [原始專案首頁](https://github.com/NVIDIA/warp)
- [官方 v1.20.1 release](https://github.com/NVIDIA/warp/releases/tag/v1.20.1)
- [固定 commit README](https://github.com/NVIDIA/warp/blob/74026ae841bef9dd2d33328078cd34da60c8ec2a/README.md)
- [官方 tiled N-body](https://github.com/NVIDIA/warp/blob/74026ae841bef9dd2d33328078cd34da60c8ec2a/warp/examples/tile/example_tile_nbody.py)（未執行）
- [官方 PyPI](https://pypi.org/project/warp-lang/1.20.1/)

上游 Warp 本體 Apache-2.0，另有 bundled CUDA/libmathdx 條款。本封存不包含上游 wheel 或原始碼；數值參考、程式、合成資料及驗收為本次自寫，來源僅作引用。未宣稱為 NVIDIA 官方驗證。

## 下載與重播

[archive.zip](archive.zip)，2,947,775 bytes，SHA-256：

```
8bbc83b3e8608faa0b0d413c0cae2eda1d4c818120d9bf249c23da6dc5e7f630
```

Windows PowerShell：`Get-FileHash .\archive.zip -Algorithm SHA256`、`Expand-Archive .\archive.zip .\warp-r1`。
Linux：`sha256sum archive.zip`、`unzip archive.zip -d warp-r1`。
進入解壓目錄後，使用 Python 3.12.16 + NumPy 2.3.5（其他平台浮點環境可能不同）：

```
python -B -O replay.py
```

重播器核對24項 manifest、一般與最佳化模式原始產物，將上述預定的跨精度 FAIL 正確重現才通過重播。原始數據、凍結契約、報告、反例和貼文稿均於 ZIP。原始驗收器的退出碼2是預期 FAIL，不可改門檻使全綠。
