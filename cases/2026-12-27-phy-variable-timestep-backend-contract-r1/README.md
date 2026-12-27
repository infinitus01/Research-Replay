# PHY R1 — 同接口不等於同時間步長

- 原始專案：[lo-th/phy](https://github.com/lo-th/phy)（MIT）。
- 固定讀源版本：[7fe6ca802f581bfdeb3835147bb1923f372cc622](https://github.com/lo-th/phy/commit/7fe6ca802f581bfdeb3835147bb1923f372cc622)。不是上游已確認的 bug 或修正版。
- 源碼摘要、17 個完整 Git blob 的核對值、MIT 授權、第三方公式源連結在 primary.zip。

**🟡✓ 有限 CPU wrapper 參數合同 PASS；原始 Rapier 變動時間合同 FAIL；原生引擎、碰撞精度、WASM 版本及效能 HOLD。**

|驗收|結果|
|---|---|
|固定時間 1,080 條|原始模式一致|
|變動時間 1,080 條|Rapier 原始 1,044 條、2,556 步傳入時間不符合要求；36 條等步距控制一致|
|條件式修正模型、Oimo、Jolt、Box3D|2,160/2,160 wrapper 參數一致|
|兩套實作交叉逐條比對|2,160 條 / 7,668 步一致|
|移除子步數但保留總時間|1,440 條負對照檢出|
|時間順序反轉、總量不變|864 條獨立負對照檢出|

變動模式原始 Rapier 傳入時間／要求時間比在 1/3–1 之間，但回報的 wall delta 仍正確。Jolt、Box3D 僅驗證傳入總時間及子步數參數，並未安裝或觀測內部求解器。固定模式刻意使用固定時間不構成錯誤。只接受已初始化、正的有效時間戳，Jolt/Box3D outsideStep=true，排除 worker/timer 丟拍。

## 恢復係數（解析示例）
不同上游固定源版本的預設公式： [Rapier 平均](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/src/dynamics/coefficient_combine_rule.rs)、[Jolt 最大](https://github.com/jrouwe/JoltPhysics/blob/71ce8f55cefc1abcbbf12b14cba87492583fcc2c/Jolt/Physics/Constraints/ContactConstraintManager.h)、[Bullet 相乘](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/src/BulletCollision/CollisionDispatch/btManifoldResult.cpp)。這些來源與 PHY 內嵌 binary 版本尚未建立對應；設定可覆寫。理想無摩擦正碰固定牆速度10 m/s，材料0.2／0.8，三種公式算得5、8、1.6 m/s。81 組係數中 72 組三者全不同、2 組全同；此為數學模型，不是原生物理實測。

## 下載及重播
[archive.zip](archive.zip) — 120,928 bytes  
SHA-256: `0e39b280a79ab769f7292a12dd9a7c664ad9a464cb0658c24041aad15ac26985`

Python 3.12.16 標準庫。ZIP 外層及原始 primary.zip 位元組保留。Linux 執行：
```text
python -m zipfile -e archive.zip replay
python replay/verify_outer.py archive.zip
cd replay
python root_oracle.py > root-replay.json
cmp root-replay.json root_results.json
python -O root_oracle.py > root-opt.json
cmp root-opt.json root_results.json
python -m zipfile -e primary.zip primary
cd primary
python verify_zip.py ../primary.zip
sha256sum -c frozen.sha256
for mode in rest example times; do
  python candidate.py "$mode" > "new-$mode.jsonl"
  python review.py "$mode" "new-$mode.jsonl" > "new-$mode.summary"
  cmp "$mode.jsonl" "new-$mode.jsonl"
  cmp "$mode.summary" "new-$mode.summary"
done
```
Windows 同樣可執行 Python 命令（逐一替換 mode 為 rest/example/times），用 `Get-FileHash` 比較原檔與重播輸出。重播 normal/-O 及損壞拒絕已驗；primary 首次嘗試在求解前的序列化錯誤亦保留，不冒稱第一輪成功。
