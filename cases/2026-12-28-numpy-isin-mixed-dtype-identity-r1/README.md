# NumPy isin 混合整數／浮點成員辨識 R1

來源：NumPy https://github.com/numpy/numpy ，issue https://github.com/numpy/numpy/issues/33843 ，PR https://github.com/numpy/numpy/pull/33837 已關閉未合併。固定 base https://github.com/numpy/numpy/commit/9c81814df74626f0dd72cee360e391de1d2baa3b；候選 https://github.com/6lose3/numpy/commit/d6f4a7c8212ecef1c237b243d0d6a344f4e38dcc 。

主測 int64/uint64 與 float32/float64，兩方向、兩種 kind、反向判斷，2,880 個呼叫、39,840 個輸出布林值。原 source-derived model 與既有 NumPy 2.3.5 原生各 1,216 呼叫、2,000 位錯誤；候選數學規則均為 0。另 68 個控制共 412 bits、候選 0，舊模型及本機原生各 18 呼叫、38 bits。原 PR 的 [2^53,2^53+1] 組和 issue 的 timestamp 組在不相交測試集合都出現 [True,False]，精確值答案 [False,False]。

根獨立 oracle 不依賴 NumPy，直接整數 binary significand nearest-even 及精確整數比值交叉乘法。全部 2,880 份實際輸入表示與 39,840 mask、68 控制與 412 bits 候選和預期一致。另獨立重建 old 的排序/比較模型，完全比對舊 mask。源檔三個 Git blob byte comparison 完成。原主測 ZIP 不變；內含 BSD3 授權及原碼。兩個自寫程式群不會執行被讀取的固定上游原碼。

HOLD：完整固定版本原生 NumPy 編譯、候選整合、其他 dtype、assume_unique=True 的契約、性能與實際應用影響。不是已發布的官方修正，且測前已被浮點捨入的資訊不可恢復。

## Replay Windows/Linux
先解壓此包，已裝 Python 3 + NumPy 2.3.5 時執行 `python replay.py`；另可 `python -O replay.py`。不安裝、不連網。主測需要 NumPy 2.3.5（其他版本不聲稱位元組一致）。重播在臨時目錄、核查所有 manifest 和兩種模式，原始證據不改。root 純 Python oracle 可獨立查看。原主測 ZIP SHA256 1cd793346defc1b64e49045a16666520265f184227f3392997c11d5a65ebb0e4。

[下載完整證據 ZIP](archive.zip)｜156,930 bytes｜SHA-256 `fa7e4fd0ca0d1900c0390ded793156c75ef445e0422d871a18121dc18f08392f`。
