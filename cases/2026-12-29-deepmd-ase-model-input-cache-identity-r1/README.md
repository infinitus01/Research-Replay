# DeepMD ASE R1 — model input cache identity

上游 [PR #6298](https://github.com/deepmodeling/deepmd-kit/pull/6298)（執行時 open/unmerged），base 7405bd8ce1d07720dabf90c5bdd407f8022828a9，候選 52e6daacdf993c369e1eabcfb867cd859b075932。LGPL-3.0-or-later；公開包只含自寫合約模型與來源固定引用，不含上游原碼。

有限 CPU 模型：三初值、16操作、連續3次＝12,288序列、49,152個時點。舊 geometry-only 模型輸入過期19,538次，18,645次數值錯，893次數值巧合正確；候選0/0、重算28,459次，總是重算49,152次。缺少深複製仍過期4,786次。獨立不可變輸入 oracle 逐位元一致，正常/-O各1,769,472欄位核對、27控制PASS。

**HOLD**：原生ASE、DeepMD物理推論、併發、效能和GPU未測。玩具能量／力不代表真實模型精度；枚舉數目不等於實機故障機率。

精簡包下載 `archive.zip`，解壓 `sh replay.sh`。9,545 bytes，SHA-256 `819b316c576d939443dff4fc5c490772d242b1e3117c87a11cfaf78f943be851`。
