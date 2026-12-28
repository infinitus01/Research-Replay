# NumPy quadratic small-root contract R1
原始提案 [NumPy PR #33854](https://github.com/numpy/numpy/pull/33854) 已關閉、未合併。另參照 [PR #33853](https://github.com/numpy/numpy/pull/33853)。固定來源與 BSD-3-Clause 授權見 primary/source。
 
## 結果
以實際 binary64 係數為真值，共 740 個預先凍結案例（A 560、B 180），另 13 個控制。逐根相對誤差 ≤1e−12、精確零根、實/複型別分開驗收。縮放 q 公式 740/740；現有 NumPy 2.3.5 companion eigvals 診斷 566/740；旋轉 656/740、Newton 646/740、未縮放 450/740、直接公式 386/740。主測全過不代表通用保證：控制組 9 PASS、1 FAIL、3 fallback HOLD。反例係數 [2^-1073, 2^-600, 1]（依 constant, linear, quadratic 順序），縮放後乘積同時下溢，真實複根誤判實根。原生 NumPy pinned build、複係數、其他 dtype、效能均 HOLD。未啟動 GPU。
 
## 重播
使用 Python 3.12、NumPy 2.3.5（既有環境）。先核對外層 manifest，再執行 sh primary/replay.sh；獨立驗證：python independent/oracle.py，python independent/compare.py primary/raw.jsonl，及 python -O independent/compare.py primary/raw.jsonl。獨立 oracle 使用精確 Fraction 判別式和 1200 位 Decimal；驗收門檻與主組相同。在極端 stress4 原主 oracle 直接相減有精度消耗（相對差約 3.89e−728），獨立比較僅對此控制的 oracle 交叉核對採 1e−700（其他 1e−900），逐根數值驗收仍為 1e−12。獨立比較 740 組零差異，13 控制一致。
 
Primary 原始 ZIP SHA-256 f78e6f0d74dfbeae9d6165653904f1a5cbf67d235ada6e40484b96996ea09b30；原始 raw SHA-256 bf84d1f2065df03acc667e522ad29445796236878b30f30b092d29376bc19ca1。此為另行整合的公開包，包含原始 primary 全檔及獨立核對，並非 primary 原 ZIP。

[下載驗算 ZIP](archive.zip) · 562,670 bytes · SHA-256 `0466a9fb50ff2aac998b1d269b3f4014b97f727f42e621456f340741fe3928ab`

獨立 fresh extraction：20 檔 manifest、CRC、5 個 Git source blob 身分、normal / -O、753×6 gate 及 740 凍結案例獨立結果皆核對。來源提案未合併、不代表原生修正已發布。
