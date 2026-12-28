# MuJoCo heightfield vertical prism witness R1
原始專案 [Google DeepMind MuJoCo](https://github.com/google-deepmind/mujoco)，[Issue #4230](https://github.com/google-deepmind/mujoco/issues/4230)，[PR #4260](https://github.com/google-deepmind/mujoco/pull/4260) 未合併。固定 base f282b94579a3818c7aa13b42f30fad1e9f0b97ef，head 006f54ebb407823c3d60f62ad09e819402f2ca52；原始來源、Apache-2.0 LICENSE、Git blob hashes 均保留。
 
## 結果
精確 Fraction 單一三角形有限幾何見證，共 30,000 組預先凍結輸入（5×25×5×2×2×4×3；早期 15,000 count 筆誤在主測前修正，未改輸入）。另外 33 組邊界及對角控制。舊斜向柱體接受 18,000；候選斜向及未膨脹垂直柱體交集接受 11,130；舊接受、但不滿足新增垂直條件 6,870。這是幾何見證門檻差異，不是原生碰撞失敗率。TopClipSafe 獨立條件 24,168 safe / 5,832 unsafe。錯用膨脹見證、錯用外壁容差、漏逆轉換各產生 1,002 / 954 / 7,426 與候選不同。獨立實作採解析重心/高度與平方比較，不共用 primary 的世界座標叉積及逆旋轉；30,000×12 欄（含每欄3邊）、33×12欄控制均零差，normal/-O一致。
 
僅證指定單三角形的精確有理數來源衍生 helper；GJK/EPA、完整 straddle/fallback/multicontact、生效後接觸力、WASM、實際浮點、物理或效能仍 HOLD。原生 PR 未執行。
 
## 重播
Python 3 標準函式庫：先驗 `sha256sum -c SHA256SUMS_public`；執行 `sh primary/replay.sh`，再執行 `python independent/oracle.py`，以及下列各以正常／-O 模式執行：`python independent/compare.py primary/raw.jsonl`、`python independent/compare_controls.py primary/controls.jsonl`。核對輸出與獨立 verification JSON，最後再驗 manifest。33 控制 verifier 於原主測後按原凍結的控制需求核對。
 
原 primary ZIP SHA-256 8c6903a4ab32f55d91b772a21c41439c775ef40f6c32280946f9d82c83bfe2b3；raw d9e65ef2931d9f58a15cdb3e1361435f38d9eb8f6e3c2c2568f860a5607d29ea、controls b471708c4b5130432140435bd62750080fddffad68e775e8491874e5b35cf815。此公開包為另行整合版，非原 primary ZIP。

[下載驗算 ZIP](archive.zip) · 317,207 bytes · SHA-256 `225d5a119cc5c1c42c842e73ed82c9c7071796d4f6e61eca0d8b17cd4acb09bc`

獨立 fresh extraction：22 檔 manifest、CRC、4 source blob identity、normal / -O 及全部逐欄核對已驗證。
