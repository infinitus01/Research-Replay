# vLLM HiSparse R1 — restored prompt admission cap

上游候選：[PR #78539](https://github.com/vllm-project/vllm/pull/78539)（執行時 open/unmerged）。Base `a330e213f5c153cb09d2ce94f5e4b6bfccee1762`，候選 `858b28cdeb39438c37f7589d0a65bc97b7ec9105`。Apache-2.0。

純 CPU 源碼衍生模型：14,400 組標記配置 × 8 種可用頁數，候選降低 768 組准入估算需求，1,812/115,200 次容量判斷由拒轉准。錯把上限用於非准入則低估 768 組；忽略可寫尾頁低估 5,100 組。獨立 page-set oracle、12 組控制、正常與最佳化模式皆 PASS；獨立逐欄核對 172,800 數值及 691,200 決策。

**HOLD**：實際排程及配置、活性、GPU 與效能未執行。枚舉結果不是實機故障率。作者整體 scheduler 數值非本研究量測。

重播：下載 `archive.zip`、解壓後執行 `bash replay.sh`。精簡包 13,323 bytes；SHA-256 `f4de8f648f64a11326e7b2d4ed3a763bdba4a68e65ce547c36eccb16b25a7e55`。
