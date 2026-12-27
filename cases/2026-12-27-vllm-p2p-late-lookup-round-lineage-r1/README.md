# vLLM P2P 查詢輪次 R1
有限 CPU 協定模型，並非原生 vLLM 實測。

- 原始專案：[vLLM](https://github.com/vllm-project/vllm)，Apache-2.0。
- 原始問題：[Issue #78218](https://github.com/vllm-project/vllm/issues/78218)。
- 研究固定受影響版本（非修正版）：[a2bf3a1](https://github.com/vllm-project/vllm/commit/a2bf3a188a584643c9e5ef558afa33badbae3959)。

## 結果
舊 LookupMsg 有 round_seq，LookupResp 未帶輪次，接收端依既有 request/key 寫入返回值。有限模型枚舉兩／三輪、回覆重排、關閉後重查、已知 MISS 保留下共1,856組排程；每一實際已送出的查詢只供一筆回覆，抑制未送出者為 NOOP。
- 舊模型 1,460 組有錯世代接受與狀態／歸屬差異；1,422 組讀值與獨立真值不同。
- 416 組舊回覆在新查詢尚未送出時已被接受；820 組覆蓋已解析值；724 組假設無其他供應者時具有抽象 WAIT_FOR_STORE 條件。這些分類重疊，並非實際故障機率或真實死鎖數。
- 帶每對 request／key／round、已送出及未解析條件的候選守門，在本有限模型 1,856/1,856 等同兩套獨立事件來源參考，33,024 逐步快照一致。
- 故意省略 request、key 或 round 的控制出現歸屬碰撞；兩個相反回覆來源次序可以產生同樣未標記 HIT/MISS 序列、但最新真值相反。固定 FIFO 等額外限制會改變結論。
- 原生 vLLM/NIXL、混合輪次批次 wire schema、實際轉送與逾時、效能皆 HOLD；候選不是上游 patch。

## 重播與完整性
下載 [archive.zip](archive.zip) 248,484 bytes。SHA-256: `82f200d087648e533b825a2bcb5203eb2e70343755bf4f1beef359e87a1382b0`。
外層包含原始封存 primary.zip、獨立枚舉與 ledger、證據、SHA256SUMS.txt。解開後依 README，Python 3，先驗 24 個內層 manifest（正常／-O），重跑 run.py、audit_negatives.py，原始 JSONL 與 summary 位元組一致；獨立 crosscheck.py 核對1856鍵及33,024快照。內層上游完整保留 LICENSE 及來源雜湊。不需模型、不需 GPU。
