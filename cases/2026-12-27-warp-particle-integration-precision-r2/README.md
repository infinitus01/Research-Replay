# Warp R2 — particle integration and precision

🟨✔ 凍結 CPU 數值測試與複核通過；原 16 粒子跨精度驗收仍 FAIL；原生 Warp、GPU、真實物理可信度 HOLD。

## 原始出處
- [NVIDIA Warp](https://github.com/NVIDIA/warp)
- [v1.20.1 發行版](https://github.com/NVIDIA/warp/releases/tag/v1.20.1)
- [固定來源 commit 74026ae841bef9dd2d33328078cd34da60c8ec2a](https://github.com/NVIDIA/warp/tree/74026ae841bef9dd2d33328078cd34da60c8ec2a)
- [我們的 R1 公開驗算](https://github.com/infinitus01/Research-Replay/tree/554d05176dc751817e4643c4496de7cdb52f92ca/cases/2026-12-27-warp-gravity-numerical-contract-r1)

## 本輪
沿用 R1 近中心 4 粒 T=.01 及相互作用 16 粒 T=1，同一初態及物理時間；66 個方法×步長配對、132 次 float32/64 推演。雙步長 RK4 參考符合凍結誤差條件，不是絕對真值。中央四粒原 kick-drift 的 dt=.01 最大相對能量漂移 1688.99%；最細 dt=.01/16384 的 float64 Verlet 漂移降至 0.001553%，但速度誤差仍非零。16 粒最細 dt=.00015625 的 Verlet float64 位置誤差 5.65e-8、速度 2.72e-7；相同方法 float32 與 float64 的位置差 3.58e-4、速度差 0.00571。21/21 交互作用跨精度配對仍不通過原 2e-4 gate，越細不保證 float32 越準。根代理獨立 scalar 近中心單步最大狀態差 5.68e-14，能量漂移吻合；Verlet 最末時間步減半比約4、kick-drift 約2。保留離散模型限定、錯勢能／省時間步／單粒對照、exact origin HOLD。不是原生 GPU benchmark。

## 下載與重播
[archive.zip](archive.zip)（227,608 bytes）  
SHA-256: `d9d9c566c3221314b6779d73451ca9295e9f83b463aa17bdff6ad9a1f0c4c62a`

本公開包為精簡重播版，保留凍結輸入、原始程式、normal/-O metrics/summary、原始完整 manifest、原完整 raw_series SHA、根代理獨立數值審查及所有負對照。24,532,064 bytes 的私有原始全包 SHA `30555bfc68f29ad8a0fea72c855bddebf20acb493868110511b9f4aa97129003`，原件保留；公開包不含大型原始 raw_series.npz，並非原 ZIP 容器逐位元複製。Python+相同 NumPy 環境，解壓到新資料夾：
```
python replay.py . --verify-only
python replay.py .
python root_audit.py
```
完整重播生成 normal/-O 原始系列，與全包原有 SHA/大小對照；不同平台浮點差異需另行判讀，不自動升格。根代理驗完整私有原件 CRC、精簡 manifest、另建 math oracle；agent 已執行兩次原始生成、獨立數值驗算及負對照。未裝/執行 Warp 輪件、未動 244/GPU/上游。 
