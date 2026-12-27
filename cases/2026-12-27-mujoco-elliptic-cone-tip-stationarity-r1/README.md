# MuJoCo R1：橢圓摩擦錐尖點駐點

- 原始專案：[Google DeepMind MuJoCo](https://github.com/google-deepmind/mujoco)
- 原始問題：[Issue #4247](https://github.com/google-deepmind/mujoco/issues/4247)（作者報告，尚未原生重現）
- 固定受影響版本：[f282b94579a3818c7aa13b42f30fad1e9f0b97ef](https://github.com/google-deepmind/mujoco/commit/f282b94579a3818c7aa13b42f30fad1e9f0b97ef)（非修正版本）
- 上游授權 Apache-2.0；編號來源摘錄與原始 LICENSE 在 primary.zip 中。

**🟡✓ 精確有理數 CPU 模型驗收 PASS；原生 MuJoCo PGS / EFC / 實際接觸力 / 修正與效能 HOLD。**

固定正定對角二次目標、橢圓摩擦錐、初始力為零。2,880 個有限模型中，來源衍生的零正常力分支在 2,304 案停於零點，其中 960 案存在嚴格可行下降方向、1,344 案符合真正的最優條件。1,704 案具有全域 KKT 證書；其餘 1,176 案只有下降見證。忽略摩擦係數的變異對照錯判 496 案；把等號排除的對照錯判 768 案。

另一套獨立精確運算：1,215 個等向案例，576 個零點非最優、639 個最優，51,030 項可行方向與成本核對；486 個異向案例中 270 個下降見證，216 個極錐情況。分母不同，不可解讀為實機失敗率。原生求解器未執行，不能外推整體收斂或實際物理。

## 下載與重播

[archive.zip](archive.zip) — 114,325 bytes；SHA-256：`7a158ca2dca2e94500e4ae629d63bb728c9027c2ca7848165d21bde615a81b8c`

Linux: `sha256sum archive.zip`；Windows PowerShell: `Get-FileHash archive.zip -Algorithm SHA256`。

Python 3 標準庫，Windows/Linux 通用：
```text
python -m zipfile -e archive.zip replay
python replay/verify_outer.py archive.zip
cd replay
python root_exact.py
python -O root_exact.py
python -m zipfile -e primary.zip primary
cd primary
python verify_zip.py ../primary.zip
python candidate.py > check.jsonl
python review.py check.jsonl
python -O candidate.py > check-opt.jsonl
python -O review.py check-opt.jsonl
```
Windows PowerShell 使用 `cmd /c "python candidate.py > check.jsonl"` 或 Python 直接寫入 UTF-8 以避免舊 PowerShell 重導編碼差異；最佳化模式同理。對照原始 raw.jsonl、summary.json 與 root_exact.json；正常及最佳化模式已核對一致。保留原封存及第二套原始驗算。 
