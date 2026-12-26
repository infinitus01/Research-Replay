# oMLX DFlash R1 — 投機解碼計時歸因

**PASS（有限範圍）**：固定原始碼純 timing helper、合成 CPU 時鐘及獨立區間帳本；14 組、221 事件、442 次逐事件狀態核對。舊版 hook 讓 7 個中斷窗口閉合，3 個污染成本表、6 個觸發延遲校準；修正後 7 個全部排除，原始 note 即時更新仍保留。這是單因子切換原始 hook（兩組共用固定 timing class），不是整版比較。

兩個例子：成本未知時舊 57.292 ms、新 15.625 ms；已知超過 2× 的 outlier 兩組成本表相同，舊 hook 仍校準。人工時鐘數值不是實際延遲。四種負對照均被辨識。

**HOLD**：原生 MLX scheduler、Mac/GPU、實際吞吐及泛化；未操作 244、未安裝 MLX。

## 原始出處
- [jundot/oMLX 原專案](https://github.com/jundot/omlx)
- [PR #7021](https://github.com/jundot/omlx/pull/7021)
- [固定新版本](https://github.com/jundot/omlx/commit/396847114fd1b39a91ce0d2ccf8a07c5283b6a6a)
- [固定基準版本](https://github.com/jundot/omlx/commit/dca25f1d6b5a893ea03c25af6f0dd971508b0a38)

Apache-2.0 LICENSE、NOTICE 附於 ZIP；完整固定 depth.py、舊版 depth_old.py 與小段 source excerpts、來源 blob hash、commit diff 一併保存。

## 重播證據

[完整 ZIP](archive.zip) 90,597 bytes；SHA-256 `92340154a9976b5a875b61ed0347aca2952b4395460c7633d12f293b4e5f2c99`。

31 ZIP 項目、30 個 manifest 成員。原包完整保留；公開後繼包只遮蔽兩份 traceback 私有絕對路徑、加入獨立回審與更新 manifest。

根代理乾淨解壓重跑 normal/-O，所有非時間欄位一致，損壞候選均拒絕。另以 fixed source 5 個純方法與 Fraction 時間序列帳本跑 128×60 cycles 兩組，共 15,360 cycles，3,103 中斷邊界/組；成本採樣 4,246→2,642、校準呼叫 1,849→1,088。此為獨立有界區間歸因回審，note 僅以 context/block 模擬，非完整校準模型或真實效能。

```sh
sha256sum -c frozen.sha256
python candidate.py > new_candidate.json
python review.py new_candidate.json
python -O review.py new_candidate.json
cd root_audit
python -O audit.py > replay.json
cmp result.json replay.json
```

詳細條件、固定版本、限制、原始軌跡、負對照和貼文草稿見 REPORT.md、ROOT_REVIEW.md、POST_zh.md。計時欄位不要求逐位元組重現。
