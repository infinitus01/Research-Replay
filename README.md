# Research-Replay｜公開研究驗算庫

Reproducible research, independent verification, negative controls, benchmark data, and SHA-256 replay archives.

本庫保存可公開的原始測試、固定條件、驗算程式及獨立重播證據，供讀者從 X 貼文追溯。每個案例獨立版本化，歷史證據不覆蓋。

## 證據標準 / Evidence policy

- **PASS**：凍結的測試條件下通過可重播驗收。不是對所有場景的保證。
- **FAIL**：可核對的反例或不符合驗收條件。保留負結果。
- **HOLD / UNKNOWN**：未驗證、缺資料，或目前不能作出結論。
- 明確區分理論、合成 CPU、原生軟體、RTL 模擬及實機結果。
- 包含上游固定版本、輸入、程式、基準與負對照、原始輸出及 SHA-256；每次後續修正另建版本。
- 不公開私人資料、金鑰或未獲授權的原始資料。第三方檔案沿用其原始授權，各案例個別標示；本庫不宣稱替第三方授權。

## 數學證明依賴圖 / Mathematical proof dependency maps

- [進入專區｜算術張量曲線 R1 與 PolySatElim 迴圈](math-proof-dependencies/README.md) — 原始碼依賴、命題身分與驗收回饋分層。局部讀源 PASS；完整證明及原生 Lean HOLD。

## 案例 / Cases

| 日期 | 案例 | 證據層級 | 狀態 |
|---|---|---|---|
| 2026-12-26 | [Leo R1 — distributed KV prefix lineage](cases/2026-12-26-leo-prefix-lineage-r1/README.md) | Synthetic CPU contract | PASS (limited); native performance HOLD |
| 2026-12-26 | [DSpark R1 — shard offset and token identity](cases/2026-12-26-dspark-shard-offset-r1/README.md) | Synthetic CPU contract | PASS (limited); native GPU HOLD |
| 2026-12-26 | [Blood R1 — paged KV resize and vision-key lineage](cases/2026-12-26-blood-paged-kv-resize-lineage-r1/README.md) | Synthetic CPU contract | PASS (limited); native Metal/Mac HOLD |
| 2026-12-26 | [KVBits R1 — independent affine-attention algebra](cases/2026-12-26-kvbits-affine-attention-r1/README.md) | Synthetic CPU math | PASS (limited); native GPU/model HOLD |

| 2026-12-26 | [SelfForge R1 — paired evaluation receipt integrity](cases/2026-12-26-selfforge-receipt-integrity-r1/README.md) | Synthetic CPU decision contract | PASS (limited); actual model performance HOLD |
| 2026-12-26 | [vLLM EC R1 — pending-save observability](cases/2026-12-26-ec-pending-save-observability-r1/README.md) | Synthetic CPU contract | PASS (limited); native GPU/transport HOLD |
| 2026-12-26 | [Docling R1 — Excel pivot cache isolation](cases/2026-12-26-docling-pivot-cache-isolation-r1/README.md) | Source helper + installed openpyxl | PASS (limited); native conversion/performance HOLD |
| 2026-12-26 | [ORCHID R1 — joint posterior semantics](cases/2026-12-26-orchid-posterior-semantics-r1/README.md) | Installed pycalphad 0.12.1 + synthetic CPU | PASS (limited); real material posterior HOLD |

| 2026-12-27 | [Warp R1 — gravity numerical contract](cases/2026-12-27-warp-gravity-numerical-contract-r1/README.md) | NumPy CPU + independent scalar reference | PASS (limited); precision FAIL; native Warp/GPU HOLD |

| 2026-12-27 | [Blender UV R1 — band sweep budget](cases/2026-12-27-blender-uv-band-budget-r1/README.md) | Pinned source helper + Fraction CPU oracle | PASS (limited); native Blender/performance HOLD |

| 2026-12-27 | [oMLX DFlash R1 — cost attribution](cases/2026-12-27-omlx-dflash-cost-attribution-r1/README.md) | Pinned source helper + independent interval ledger | PASS (limited); native MLX/Mac throughput HOLD |

| 2026-12-27 | [SymPy R1 — rewrite depth and pattern](cases/2026-12-27-sympy-rewrite-depth-pattern-r1/README.md) | Pinned source methods + independent CPU provenance oracle | PASS (limited); native SymPy/performance HOLD |

| 2026-12-27 | [OpenROAD R1 — hierarchical clone load set](cases/2026-12-27-openroad-clone-hier-load-set-r1/README.md) | Pinned source-derived CPU graph and independent reachability oracle | PASS (limited); native OpenDB/STA/PDK HOLD |

| 2026-12-27 | [Phonopy R1 — site-mixture permutation](cases/2026-12-27-phonopy-site-mixture-permutation-r1/README.md) | Exact periodic CPU model + independent exhaustive oracle | PASS (limited); native Phonopy/irreps/performance HOLD |

| 2026-12-27 | [scikit-image RAG R1 — boundary lineage](cases/2026-12-27-rag-boundary-lineage-r1/README.md) | Pinned source AST + restricted Graph adapter + independent exact quotient | PASS (limited); native NetworkX/scikit-image/performance HOLD |

| 2026-12-27 | [llama.cpp Vulkan R1 — gated delta reduction](cases/2026-12-27-llama-vulkan-gated-delta-reduction-r1/README.md) | Exact CPU recurrence + explicit binary32 model + independent audit | PASS (exact); bitwise equality FAIL in model; native Vulkan/throughput HOLD |
 
| 2026-12-27 | [SciPy cut_tree R1 — merge interference](cases/2026-12-27-scipy-cut-tree-merge-interference-r1/README.md) | Pinned AST subset + explicit mock policies + independent static/symbolic audit | PASS (limited); merged NameError; native clustering/backend/performance HOLD |

| 2026-12-27 | [FreeCAD TechDraw R1 — rational Bézier weights](cases/2026-12-27-freecad-techdraw-rational-weights-r1/README.md) | Exact CPU geometry + independent Bernstein and analytic oracle | PASS (limited); weight-loss counterexample; 29/30 certificates; native CAD/PDF HOLD |

| 2026-12-27 | [Warp R2 — particle integration and precision](cases/2026-12-27-warp-particle-integration-precision-r2/README.md) | NumPy CPU plus independent scalar RK4 and energy audit | PASS (limited convergence); float32 gate FAIL; native Warp/GPU HOLD |

| 2026-12-27 | [llama.cpp schema R1 — forbidden-key prefix](cases/2026-12-27-llama-schema-forbidden-key-prefix-r1/README.md) | Pinned source-derived grammar + independent string recognizer and trie model | PASS (limited); prefix rejection reproduced; native GBNF/JSON HOLD |

| 2026-12-27 | [PyTorch autocast R1 — exception restoration](cases/2026-12-27-pytorch-autocast-cache-exception-restoration-r1/README.md) | Pinned source AST + thread-local synthetic JIT + independent event-trace oracle | PASS (limited); original state leakage; native PyTorch/export/performance HOLD |

| 2026-12-27 | [Transformers R1 — trusted-code admission](cases/2026-12-27-transformers-trusted-code-admission-r1/README.md) | Inert source-derived CPU policy + independent decision table, recovered replay | PASS (limited replay); first-run raw integrity/native execution HOLD |

| 2026-12-27 | [JAX scan R1 — derived residual invariance](cases/2026-12-27-jax-scan-derived-residual-invariance-r1/README.md) | Pinned source-derived finite CPU model + independent analytic and forward-dual references | PASS (limited); native JAX/XLA memory and performance HOLD |

| 2026-12-27 | [SolidCraft R1 — web STEP rebuild](cases/2026-12-27-solidcraft-web-step-rebuild-r1/README.md) | Actual v0.74.0 browser exports + installed FreeCAD 1.0.0 native STEP readback | PASS (limited); 2 UI invalid-input gates; CLI/MCP/reopen/production HOLD |

| 2026-12-27 | [MuJoCo R1 — elliptic cone tip stationarity](cases/2026-12-27-mujoco-elliptic-cone-tip-stationarity-r1/README.md) | Pinned source-derived exact convex model + independent Fraction/KKT audit | PASS (limited); nonstationary tip witness; native PGS and physical contact HOLD |

| 2026-12-27 | [Warp Lambda R1 — source identity](cases/2026-12-27-warp-lambda-source-identity-r1/README.md) | Pinned exact Python helpers + independent hand-labelled byte-span/runtime oracle | PASS (limited); wrong source counterexamples; native Warp/JIT/CUDA/physics HOLD |

| 2026-12-27 | [PHY R1 — wrapper timestep contract](cases/2026-12-27-phy-variable-timestep-backend-contract-r1/README.md) | Source-derived exact CPU argument traces + independent rational oracle | PASS (limited); variable step mismatch reproduced; native solvers and restitution HOLD |

| 2026-12-27 | [SGLang HiCache R1 — zero-layer slot state](cases/2026-12-27-sglang-hicache-zero-layer-slot-state-r1/README.md) | Source-derived finite CPU model + independent placement/state-digest oracle | PASS (limited); zero-layer exception and side-state omission; native runtime HOLD |

| 2026-12-27 | [Blender cloth R1 — component self-contact](cases/2026-12-27-blender-cloth-component-self-contact-r1/README.md) | Pinned AST geometry screen + exact clipping and independent Fraction SAT | PASS (limited); 204 strict contacts, 0 misses, 136 non-strict candidates; native Blender/CCD HOLD |

| 2026-12-27 | [vLLM P2P R1 — round lineage](cases/2026-12-27-vllm-p2p-late-lookup-round-lineage-r1/README.md) | Pinned source-derived finite protocol + independent event-ledger oracle | PASS (limited); old stale acceptance1460/1856, candidate0 mismatches; native vLLM HOLD |

| 2026-12-27 | [OCCT R1 — quartic leading-degree loss](cases/2026-12-27-occt-quartic-leading-degree-loss-r1/README.md) | Source-derived even quartic gate + independent exact radical/bracket oracle | PASS (limited); 520/1656 lose two roots; native OCCT HOLD |

| 2026-12-27 | [HorizonKV R1 — sound bound vs budget recall](cases/2026-12-27-hkv-sound-bound-vs-fixed-budget-recall-r1/README.md) | Pinned CPU helpers + independent exact corner/quota/tie oracle | PASS (limited); zero bound violations, 936/1296 fixed-budget misses; native runtime HOLD |

| 2026-12-27 | [LeRobot R1 — current-camera lineage](cases/2026-12-27-lerobot-planner-current-camera-lineage-r1/README.md) | Pinned planner AST + independent finite provenance oracle | PASS (limited); 468→0 invalid named-current fake submits; real capture freshness HOLD |

| 2026-12-27 | [SciPy R1 — cluster partition bijection](cases/2026-12-27-scipy-isomorphic-cluster-partition-bijection-r1/README.md) | Pinned function excerpts + independent pairwise-relation and cyclic-group oracle | PASS (limited); 428 false positives, 856 asymmetric ordered cases; proposed guards 0 mismatches; native SciPy HOLD |

| 2026-12-28 | [FreeCAD R1 — Draft Link lifecycle ownership](cases/2026-12-28-freecad-draft-link-lifecycle-ownership-r1/README.md) | Source-derived finite disposal contract + independent set oracle | PASS (limited); 3,292 unauthorized deletion cases, candidate 0; native cause HOLD |

| 2026-12-28 | [SGLang R1 — lazy penalty count promotion](cases/2026-12-28-sglang-min-new-tokens-lazy-count-promotion-r1/README.md) | Source-derived finite Counter/Fraction oracle | PASS (limited); 4,824 cases zero mismatch; native GPU/VRAM HOLD |

| 2026-12-28 | [SGLang R2 — RTX 3090 count allocation](cases/2026-12-28-sglang-lazy-count-gpu-r2/README.md) | Source-derived actual PyTorch CUDA tensor test + CPU Counter | PASS (limited); 296.75 MiB active saving, 8192 checks × 2 replay; native SGLang HOLD |

| 2026-12-28 | [Open3D R1 — RGBD stride projection provenance](cases/2026-12-28-open3d-rgbd-stride-projection-provenance-r1/README.md) | Source-derived CPU + dense raster and reverse-projection oracle | PASS (limited); 14,400 cases, 960 color-step mismatch and 1,488 compressed coordinate counterexamples; native HOLD |

| 2026-12-28 | [SGLang Split-KV R1 — empty-state and offset contract](cases/2026-12-28-sglang-splitkv-empty-state-offset-contract-r1/README.md) | Source-derived CPU Float32 + exact Fraction/Decimal and integer oracle | PASS (limited); 212→0 numeric mismatches in 1,225 cases; 11,922 symbolic offsets, native GPU HOLD |

| 2026-12-28 | [Transformers R1 — tool-number integer lineage](cases/2026-12-28-transformers-tool-number-integer-lineage-r1/README.md) | Exact pinned coercion AST + independent integer/Decimal/caller-contract oracles | PASS (limited); 126→0 precision/type failures in 528 integer cases; 942 keyed rows independently matched; full parser HOLD |

| 2026-12-28 | [SGLang R1 — packed MoE BF16 payload isolation](cases/2026-12-28-sglang-packed-moe-bf16-payload-isolation-r1/README.md) | Source-derived CPU integer semantics + independent raw-byte oracle | PASS (limited); 262,144→0 ID mismatches in 524,288 patterns; native GPU/NaN reachability HOLD |

| 2026-12-28 | [OCCT R1 — STEP trim angular unit contract](cases/2026-12-28-occt-step-rectangular-trim-angle-units-r1/README.md) | Source-derived CPU + Decimal physical-unit oracle | PASS (limited); 750→0 endpoint/width errors in 1,350 cases; native STEP geometry HOLD |

| 2026-12-28 | [NumPy R1 — mixed dtype isin identity](cases/2026-12-28-numpy-isin-mixed-dtype-identity-r1/README.md) | Source-derived CPU + installed NumPy 2.3.5 + independent exact-value oracle | PASS (limited); 1,216→0 incorrect calls in 2,880; candidate PR unmerged, pinned native HOLD |

| 2026-12-28 | [Trimesh R1 — fixed-mass URDF inertia scale](cases/2026-12-28-trimesh-urdf-fixed-mass-inertia-scale-r1/README.md) | Source-derived exact CPU + independent 27-point quadrature | PASS (limited); 1,620→0 row mismatches among 1,944 cases; native export HOLD |

| 2026-12-28 | [Looped ConvNeXt R4 — equal-budget fine-tuning](./cases/2026-12-28-looped-convnext-equal-budget-finetune-r4/README.md) | Native RTX 3090 fine-tuning + independent prediction/actual-stop replay + CPU accounting | PASS (limited); fixed2 201/250 vs mixed adaptive198/250; skill margin FAIL, independent blind evaluation HOLD |

| 2026-12-28 | [SciPy R1 — principal angle mask ordering](cases/2026-12-28-scipy-subspace-angle-mask-order-r1/README.md) | Pinned source-derived IEEE64 + independent rank/atan2 oracle; installed native diagnostic separately | PASS (limited); old1997 general/2295 full gate, fixed0 among3875; pinned native HOLD |

| 2026-12-28 | [FreeCAD R1 — PartDesign scoped purge](cases/2026-12-28-freecad-partdesign-scoped-purge-r1/README.md) | Fixed source-derived CPU state model + closed-form and independent bitmask check | PASS (limited); 582→0 behavior mismatches in 1,536 cases, 434 with same heights; native GUI/OCC HOLD |

| 2026-12-28 | [PyTorch Dynamo R1 — EXTENDED_ARG identity and offsets](cases/2026-12-28-pytorch-dynamo-extended-arg-identity-offset-r1/README.md) | Source-derived bounded CPU + independent integer/identity oracle | PASS (limited); old 504→0 original-prefix loss, 348→0 invalid zero-add offsets among 960 cases; native HOLD, PR unmerged |

研究與社群觀點分離；未完成的實機驗證不應被描述為實測效能。

各案例優先提供直接下載原始 ZIP 與 SHA-256 驗證，必要時保留無損文字編碼備援。/ Each case provides a lossless replay archive and integrity-checking instructions.

| 2026-12-28 | [SymPy Hadamard R1 — axis namespace orientation](cases/2026-12-28-sympy-hadamard-axis-namespace-r1/README.md) | 64 axis pairs, 2,187 exact matrices, independent expanded sum and installed-version diagnostic | PASS (limited); old 16→0 wrong orientations and 1,134→0 numeric mismatches; native pinned HOLD, PR unmerged |

| 2026-12-28 | [OpenCV R1 — REDUCE_L2 intermediate range](cases/2026-12-28-opencv-reduce-l2-intermediate-range-r1/README.md) | Source-derived scalar CPU + independent exact midpoint oracle | PASS (limited); old 1,554→0 gate failures among 3,072; native dispatch/perf HOLD |

| 2026-12-28 | [NVIDIA Warp R1 — scaled BSR transpose metadata](cases/2026-12-28-warp-bsr-scaled-transpose-contract-r1/README.md) | Source-derived finite CPU + independent dense-index oracle | PASS (limited); old 3,072→0 missing property among 11,520; native Warp/CUDA HOLD, PR unmerged |

| 2026-12-28 | [NumPy R1 — quadratic small-root contract](cases/2026-12-28-numpy-quadratic-small-root-contract-r1/README.md) | Source-derived binary64 CPU + independent exact-coefficient oracle | PASS (limited); candidate 740/740, installed old diagnostic 566/740; stress controls 9 PASS / 1 FAIL / 3 HOLD; native pinned HOLD, PR closed unmerged |

| 2026-12-28 | [MuJoCo R1 — heightfield vertical-prism witness](cases/2026-12-28-mujoco-heightfield-vertical-prism-witness-r1/README.md) | Source-derived exact geometry + independent barycentric/altitude oracle | PASS (limited); 6,870 old accepts rejected by added witness gate among 30,000; native collision HOLD, PR unmerged |

| 2026-12-28 | [Phonopy QHA R1 — tabulated free-energy derivative](cases/2026-12-28-phonopy-qha-tabulated-free-energy-derivative-r1/README.md) | Source-derived CPU + independent exact Lagrange oracle | PASS (stored arithmetic 1,620/1,620); 12 F32-storage Cv sign reversals; native QHA/DFT HOLD, PR merged |

| 2026-12-28 | [Markov lumpability R1 — state reconstruction and history](cases/2026-12-28-markov-lumpability-error-bound-r1/README.md) | Finite exact rational CPU + independent integer matrix/path oracle | PASS (bounded 15,925); identical marginals, unequal histories; controlled and hardware HOLD |

| 2026-12-28 | [CH-JEPA R1 — coordinate authority](cases/2026-12-28-chjepa-coordinate-authority-r1/README.md) | Read-only source audit + synthetic observation/coordinate oracle | PASS (bounded 4,560); 600 indistinguishable pairs; native DROID and coordinate provenance HOLD |

| 2026-12-28 | [llama.cpp R1 — partial stop at terminal budget](cases/2026-12-28-llamacpp-partial-stop-limit-stream-contract-r1/README.md) | Source-derived ASCII contract + independent prefix oracle | PASS (bounded 46,800; old 8,067 omissions, candidate 0; stream equality alone insufficient); native HOLD |

| 2026-12-28 | [glTF-Blender-IO R1 — animation pointer identity](cases/2026-12-28-gltf-animation-pointer-identity-r1/README.md) | Source-derived CPU + independent RFC token/identity oracle | PASS (9,372 bounded cases: old joint failures 7,920, candidate 0; 864 wrong resolved IDs); native HOLD |

| 2026-12-28 | [MLX-LM R1 — sampled-token logprobs identity](cases/2026-12-28-mlx-lm-sampled-token-logprobs-identity-r1/README.md) | Source-derived CPU + independent direct ID/score oracle | PASS (bounded 15,424 cases: old wrong main 11,568, candidate 0); native MLX/HTTP/GPU HOLD, PR unmerged |

| 2026-12-29 | [V-JEPA2 R1 — monitored sampling weight transparency](cases/2026-12-29-vjepa2-monitored-sampling-weight-transparency-r1/README.md) | Source-derived CPU + independent exact Fraction oracle | PASS (37,440 bounded cases: old monitored 18,720 blocked, candidate 0; wrong rank stride 25,904); native DataLoader/GPU HOLD, PR unmerged |

| 2026-12-29 | [vLLM R1 — synthetic rejection empty residual](cases/2026-12-29-vllm-synthetic-rejection-empty-residual-r1/README.md) | Source-derived integer CPU + independent frozen reference | PASS (bounded 28,704 eligible: old 378 identity/198 forbidden support, candidate 0; native distribution/GPU HOLD, PR closed unmerged) |

| 2026-12-29 | [SymPy R1 — regular polygon affine-scale orientation](cases/2026-12-29-sympy-regular-polygon-affine-scale-orientation-r1/README.md) | Source-derived exact CPU + independent cyclotomic affine vertices/shoelace | PASS (14,400 bounded cases: old joint failures 11,040, pinned candidate 0; 7,200 legitimate cyclic starting-index changes); native/latest PR HOLD |

| 2026-12-29 | [Ollama R1 — collate retry input identity](cases/2026-12-29-ollama-collate-retry-input-identity-r1/README.md) | Source-derived CPU + independent frozen run-partition oracle | PASS (32,760 bounded calls per variant: old 4,158 first inputs mutated, 12,474 later content failures; candidate 0); native Go/model HOLD |

| 2026-12-29 | [MLX-LM R1 — cached prompt processor history](cases/2026-12-29-mlx-lm-cached-prompt-processor-history-r1/README.md) | Source-derived CPU + frozen independent prompt-prefix oracle | PASS (29,538 scenarios, old 23,004 failures, candidate 0; 108,306 callbacks per variant); native MLX/KV/model HOLD |

| 2026-12-29 | [SymPy R1 — affine rank exact-coordinate contract](cases/2026-12-29-sympy-affine-rank-exact-coordinate-contract-r1/README.md) | Source-derived exact CPU + frozen homogeneous-minor oracle | PASS (3,426 labelled cases, old threshold 1,416 wrong, pinned candidate 0; float difference 60/180 stored binary64 wrong); native/merged head HOLD |

| 2026-12-29 | [Warp R1 — deterministic half accumulation](cases/2026-12-29-warp-deterministic-half-accumulation-contract-r1/README.md) | Source-derived CPU + fixed-unit dyadic oracle | PASS (3,564 bounded rows, old 1,035 mismatches, candidate 0; two separate cancellation controls still fail FP32); native CUDA/Warp HOLD |

| 2026-12-29 | [pymatgen R1 — scattering parameter authority and numerical resolution](cases/2026-12-29-pymatgen-scattering-parameter-authority-r1/README.md) | Source-derived CPU + separate Decimal80 oracle | PASS stable 594 keys × 6; strict float64 Cl sign FAIL 1 and direct TEM 36/360 diagnostics FAIL; original paper/native/latest head HOLD |

| 2026-12-29 | [NSGA-II R1 — monotone objective coordinates and crowding](cases/2026-12-29-nsga2-crowding-monotone-coordinate-r1/README.md) | Exact finite mathematical replay + independent integer/Fraction check | PASS rank invariance, affine 0 changes; x-square 4,961 changed/3,413 strict reversals; native material search/full benchmark HOLD |

| 2026-12-29 | [vLLM HiSparse R1 — restored prompt admission cap](cases/2026-12-29-vllm-hisparse-restored-admission-cap-r1/README.md) | Source-derived CPU + independent page-set oracle | PASS (14,400 labeled cases; candidate reduces demand in 768; 1,812 capacity decisions change); native scheduler/liveness/GPU HOLD |

| 2026-12-29 | [DeepMD ASE R1 — model input cache identity](cases/2026-12-29-deepmd-ase-model-input-cache-identity-r1/README.md) | Source-derived CPU + immutable identity oracle | PASS 49,152 timepoints: old stale 19,538 (893 same-value), candidate 0; native DeepMD/ASE/GPU HOLD |

| 2026-12-29 | [llama.cpp R1 — GGUF shard alignment contract](cases/2026-12-29-llamacpp-gguf-shard-alignment-contract-r1/README.md) | Source-derived byte-level CPU + independent offset oracle | PASS 1,728 filesets; old 654 fail, 1,134 silent wrong tensors; candidate 0; native GGUF/model HOLD |

| 2026-12-29 | [MuJoCo sysid R1 — named-state time offset](cases/2026-12-29-mujoco-sysid-state-mapping-time-offset-r1/README.md) | Source-derived CPU + pre-frozen semantic column oracle | PASS 2,304 layouts; old wrong identity 2,304 (864 same-value), candidate 0; native MuJoCo HOLD |

| 2026-12-29 | [h5py R1 — variable-length numeric byte-order identity](cases/2026-12-29-h5py-vlen-numeric-byteorder-identity-r1/README.md) | Source-derived CPU + independent IEEE and integer oracle | PASS 4,368 cases; old 2,184 identity failures (172 same-value), candidate 0; native HDF5/NumPy HOLD |

| 2026-12-29 | [OpenCV PCA R1 — retained variance count](cases/2026-12-29-opencv-pca-retained-variance-count-r1/README.md) | Source-derived CPU + independent exact integer oracle | PASS 21,648 grid cases; old 7,128 count failures (5,676 shortfalls), candidate 0; finite precision counterexample; native OpenCV HOLD |

| 2026-12-29 | [vLLM R1 — partial first-block auxiliary row lineage](cases/2026-12-29-vllm-aux-partial-first-block-lineage-r1/README.md) | Source-derived CPU + independent row/interval oracle | PASS 15,768 labeled schedules, old 5,568 output failures, candidate 0; merged revision/native/GPU HOLD |

| 2026-12-29 | [PyTorch R1 — autograd inlined return identity](cases/2026-12-29-pytorch-autograd-inlined-alias-identity-r1/README.md) | Source-derived CPU + eager truth-table oracle | PASS candidate 0/480; old 432 identities differ despite same values; 168 dirty-grad legality HOLD, latest revision/native/GPU HOLD |
| 2026-12-29 | [LLVM R1 — PHI incoming context](cases/2026-12-29-llvm-phi-incoming-context-r1/README.md) | Source-derived CPU + independent bitstring oracle | PASS 17,916 arithmetic and 1,404 cache cases; 144 old exit-context and 108 first-edge cache wrong permits; candidate 0, native LLVM HOLD |
| 2026-12-29 | [Abstract source-evidence R1](cases/2026-12-29-abstract-evidence-source-identity-r1/README.md) | Generic synthetic finite logic (not native hardware or identification) | PASS 2,916; 6 accepted-summary rows still UNKNOWN; 972 derived-evidence false permits; native and real provenance HOLD |
| 2026-12-29 | [FreeCAD FEM R1 — Density prerequisite](cases/2026-12-29-freecad-fem-density-prerequisite-r1/README.md) | Generic source-derived CPU + independent writer key-read oracle | PASS 2,688; older guard 490 false permits, candidate 0; presence is not physical validity; native HOLD |
| 2026-12-29 | [Belady FIFO anomaly R1](cases/2026-12-29-belady-fifo-anomaly-r1/README.md) | Independent finite page-cache CPU model | PASS 136 DP cells and 22,980 canonical traces; FIFO 3→4 misses 9→10 at 12 references, 11→13 at 16; native timing HOLD |

- [ONNX AveragePool ceil padding R1](cases/2026-12-29-onnx-averagepool-ceil-padding-r1/) — 8,681 source-derived exact CPU cases; native runtime HOLD.

- [llama.cpp Jinja UTF-8 empty replace R1](cases/2026-12-29-llamacpp-jinja-utf8-empty-replace-r1/) — 126,045 source-derived CPU cases; old 73,520 invalid UTF-8 outputs, candidate 0; native runtime HOLD.

- [NumPy unwrap accumulation precision R1](cases/2026-12-29-numpy-unwrap-accumulation-precision-r1/) — 39,552 labeled histories, 296,688 observations; old 3,042 wrong finite values, candidate 0; 18 overflow HOLD, native NumPy HOLD.

- [FPGA abstract capacity/version contract R1](cases/2026-12-29-fpga-abstract-capacity-version-contract-r1/) — nine finite CPU replays; request/epoch/lane identity and capacity checks, 188 same-data wrong-tag results under injected early valid, hardware HOLD.

- [OpenCV convertTo width invariance R1](cases/2026-12-29-opencv-convert-width-invariance-r1/) — 43,252 source-derived observations; vector-grid 2,984 post-saturation mismatches, 67 raw errors masked, scalar and ideal FP64 0; native HOLD.

- [SymPy finite entropy zero support R1](cases/2026-12-30-sympy-finite-entropy-zero-support-r1/) — 35,880 finite CPU rows, old dictionary zero-term 10,392 NaN, candidate 0; native HOLD.

- [llama.cpp RoPE K-shift magnitude R1](cases/2026-12-30-llamacpp-rope-kshift-magnitude-r1/) — 3,872 exact synthetic keys; old 2,160 amplitude mismatches, corrected 0; native HOLD.

- [FreeCAD Netgen element schema R1](cases/2026-12-30-freecad-netgen-element-schema-r1/) — 8,040 synthetic labels, 22,800 rows; old compatibility model rejected 4,424, candidate 0; 120 invalid rows pass count-only; native HOLD.

- [Blender Metal subgroup count identity R1](cases/2026-12-30-blender-subgroup-count-identity-r1/) — 3,400 synthetic labels; old 1,843 wrong totals and 180 equal-total attribution errors, candidate 0; native Metal HOLD.

- [OpenVINO divide operand-order contract R1](cases/2026-12-30-openvino-divide-operand-contract-r1/) — 2,800 exact synthetic cases; old 700 false fusion-eligibility tags, 646 wrong outputs, 54 coincident whole outputs, candidate 0; native HOLD.

- [SciPy weighted quantile positive-support identity R1](cases/2026-12-30-scipy-weighted-quantile-support-identity-r1/) — 40,000 synthetic integer-frequency labels; each tie policy 3,900 wrong support, 1,530 same guarded value despite wrong support; filtered rank 0 mismatches; native HOLD.

- [Hong–Kung red-blue pebble R1](cases/2026-12-30-hong-kung-red-blue-pebble-r1/) — 64 synthetic DAGs × 4 capacities; two independent exact solvers, 256/256 agreement; six vertices/six edges can yield 3 vs 4 I/O at S=3; native HOLD.

- [OpenCV Pad2 crop-wrap identity R1](cases/2026-12-30-opencv-pad2-crop-wrap-identity-r1/) — 30,172 labels, 12,380 valid, 4,468 old identity failures and 830 same parity-valued cases, candidate 0; native HOLD.

- [vLLM Mamba softplus small-step R1](cases/2026-12-30-vllm-mamba-softplus-small-step-r1/) — 2,194 synthetic binary32 labels, 1,335 old zero-positive losses, candidate zero such losses and at most one ULP vs mathematical truth; native HOLD.

- [llama.cpp EXAONE NFC guard R1](cases/2026-12-30-llamacpp-exaone-nfc-r1/) — 87,832 finite pair-pretype labels, 21,950 old EXAONE-MOE canonical identity failures, 43,900 overbroad NFC mutations, candidate 0; real tokenizer HOLD.

- [llama.cpp lazy-load progress contract R1](cases/2026-12-30-llamacpp-lazy-load-progress-contract-r1/) — 61,440 synthetic cases, candidate 0 mismatches, old 24,960 eager-domain mismatches; 10,824 premature cleanup cases under naive eager gating; native HOLD.

- [vLLM KV pending-store event gate R1](cases/2026-12-30-vllm-pending-store-gate-r1/) — 15,120 event orders × 24 labels; 1,000 wrong-generation overlap orders without original-ID/all-rank gates, 240 after single-ACK gating, zero with original-ID/all-ACK. Equal bytes can obscure 1,000 identity mismatches; native HOLD.

- [Warp array_inner accumulator and replay identity R1](cases/2026-12-30-warp-array-inner-accumulator-r1/) — 56,160 finite numeric observations; default FP32 6,566 misrounded, wide sum only 4,960, wide products and sum zero; FP32 output alias persists; native HOLD.

- [FreeCAD TechDraw rational Bézier R1](cases/2026-12-30-freecad-rational-bezier-r1/) — 20,200 exact rational points and 16,160 circle sampling labels; endpoints equal while geometry deviates; sampled standard cubic can exceed fixed tolerance; native HOLD.

- [FreeCAD animation frame generation R1](cases/2026-12-30-freecad-frame-generation-r1/) — 28,224 synthetic labels, 141,120 receipt checks; identical frame payload and index do not establish generation/time identity. Native HOLD.

- [Docling heading marker identity R1](cases/2026-12-30-docling-heading-identity-r1/) — 16,200 finite abstract ordinal observations: 5,894 unique, 1,234 ambiguous, 9,072 inconsistent; native HOLD.

- [ExecuTorch RoPE theta identity R1](cases/2026-12-31-executorch-rope-theta-identity-r1/) — 89,056 finite mathematical labels; identical vector norms can conceal inconsistent frequency bases and changed relative scores; independent complex oracle passes; native HOLD.

- [OpenCV masked depth point identity R1](cases/2026-12-31-opencv-masked-depth-identity-r1/) — 4,096 finite raster settings; 236,928 rational coordinate checks; equal depth and unordered point set can conceal ordering differences; native HOLD.
- [Blender IndexMask selection identity R1](cases/2026-12-31-blender-indexmask-selection-identity-r1/) — 393,216 finite small selection settings and 360 boundary settings; count/sum equality does not establish original ID, universe and offset; native HOLD.

- [SciPy RGI grid orientation and dtype identity R1](cases/2026-12-31-scipy-rgi-grid-orientation-identity-r1/) — 920 finite grid settings and 173,760 analytic scalar checks; numerical agreement does not establish axis-label or dtype identity; native HOLD.


- [2026-12-31 FreeCAD Offscreen Buffer Identity R1](cases/2026-12-31-freecad-offscreen-buffer-identity-r1/) — 840 valid synthetic PNGs, encoding/pixel/provenance identity; CPU-only, native HOLD.

- [NumPy accumulate prefix identity R1](cases/2026-12-31-numpy-accumulate-prefix-identity-r1) — CPU finite prefix/crossing identity; native NumPy HOLD.

- [scikit-image shape index R1](cases/2026-12-31-skimage-shape-index-r1) — finite analytical Hessian sign/scale checks; native HOLD.

- [Pandas interval identity R1](./cases/2026-12-31-pandas-interval-identity-r1/README.md) — 104,040 synthetic point queries; 528 worlds preserve per-ID totals despite changed assignments. CPU-only, native HOLD.

- [Blackwell decision value R1](./cases/2026-12-31-blackwell-decision-value-r1/README.md) — 109,375 finite exact risk checks, same information/accuracy but decision value reverses with loss.

- [SymPy finite Range inclusion identity R1](./cases/2026-12-31-sympy-range-inclusion-identity-r1/README.md) — 153,664 finite set comparisons, endpoints alone fail 90 times; same set does not guarantee same traversal. CPU-only, native HOLD.

- [Matplotlib relative coordinate identity R1](./cases/2026-12-31-matplotlib-relative-coordinate-identity-r1/README.md) — 39,375 finite geometry cases; common translation has zero relative direction drift, 2,628 of 2,700 fixed-point center pairs differ in direction. CPU-only, native HOLD.

- [2026-12-31 SciPy Complex State Identity R1](cases/2026-12-31-scipy-complex-state-identity-r1/README.md): 15,120 finite recurrence configurations, 14,742 state pairs; 6,048 same real readout/different full state; 2,808 same real/initial norm but future real differs. Independent CPU finite math only; native SciPy HOLD. [Source PR #27438](https://github.com/scipy/scipy/pull/27438). [Replay ZIP](cases/2026-12-31-scipy-complex-state-identity-r1/archive.zip).

- [Matplotlib step path identity R1](cases/2026-12-31-matplotlib-step-geometry-r1/README.md) — 15,072 synthetic traces, 45,216 hold-mode rows, 44,280 distinct paths despite identical markers; CPU finite geometry PASS, native HOLD. [Source PR #32698](https://github.com/matplotlib/matplotlib/pull/32698). [Replay ZIP](cases/2026-12-31-matplotlib-step-geometry-r1/archive.zip).

- [PyVista extent identity R1](cases/2026-12-31-pyvista-extent-identity-r1/README.md) — 3,768 finite grids with identical geometry and field values, 3,600 changed global index maps; 816 partition cases restored by offset manifest. CPU finite only, native HOLD. [Source PR #9705](https://github.com/pyvista/pyvista/pull/9705). [Replay ZIP](cases/2026-12-31-pyvista-extent-identity-r1/archive.zip).

- [NumPy meshgrid axis identity R1](cases/2026-12-31-numpy-meshgrid-axis-identity-r1/README.md) — 336 finite grids; 63 nontrivial equal-shape symmetric cases hide 2,220 coordinate identity differences, CPU-only native HOLD. [Source PR #33838](https://github.com/numpy/numpy/pull/33838). [Replay ZIP](cases/2026-12-31-numpy-meshgrid-axis-identity-r1/archive.zip).

- [SciPy eigen target identity R1](cases/2026-12-31-scipy-eigen-target-identity-r1/README.md) — 1,512 exact rational matrices; 34,608 subsets with zero residual, 25,144 wrong largest-algebraic targets; boundary ties need separate projector semantics. Finite CPU only, native HOLD. [Source issue #26112](https://github.com/scipy/scipy/issues/26112). [Replay ZIP](cases/2026-12-31-scipy-eigen-target-identity-r1/archive.zip).

- [FreeCAD box selection contract R1](cases/2026-12-31-freecad-box-selection-contract-r1/README.md) — 29,160 synthetic closed-window polygon cases; 5,336 center-selected but not enclosed, 12,022 intersection cases have no vertex inside. Finite CPU PASS, native CAD HOLD. [Source issue #35365](https://github.com/FreeCAD/FreeCAD/issues/35365). [Replay ZIP](cases/2026-12-31-freecad-box-selection-contract-r1/archive.zip).

- [2026-12-31 Assembly occurrence / undo–redo identity R1](cases/2026-12-31-freecad-assembly-occurrence-identity-r1/README.md) — 50,000 self-authored synthetic rows, exact identity/BOM/visibility/cache gates; native FreeCAD HOLD.

- [2026-12-31 Animation Timebase Identity R1](cases/2026-12-31-freecad-animation-timebase-identity-r1/README.md) — rational sample/display time semantics and interior event identity; native FreeCAD HOLD.

- [2026-12-31 FreeCAD CSV Schema Identity R1](cases/2026-12-31-freecad-csv-schema-identity-r1/README.md): finite table contract test; 720 declared roundtrips, 384 same-shape delimiter ambiguities, 36 locale ambiguities; native HOLD.

- [2026-12-31 Benjamini–Yekutieli FDR dependence R1](cases/2026-12-31-benjamini-yekutieli-fdr-dependence-r1/README.md) — exact finite all-null distributions; identical valid marginal p-values, BH 5% vs 12.25% at m=6. [Replay ZIP](cases/2026-12-31-benjamini-yekutieli-fdr-dependence-r1/archive.zip); real-study dependence HOLD.

- [2026-12-31 Simplex feasible span R1](cases/2026-12-31-simplex-feasible-span-r1/README.md) — 30,940 synthetic bounded configurations; 23,560 clipped feasible but rank-deficient, zero in the inward-axis control. [Source PR #27522](https://github.com/scipy/scipy/pull/27522) and [Replay ZIP](cases/2026-12-31-simplex-feasible-span-r1/archive.zip). Native optimizer HOLD.

- [2026-12-31 Numeric kind capability identity R1](cases/2026-12-31-numeric-kind-capability-identity-r1/README.md) — 36,960 abstract catalog decisions; of 16,320 valid requests, copied labels preserve 3,264 exact identities and fail 10,368 capabilities. [Source PR #33896](https://github.com/numpy/numpy/pull/33896), [Replay ZIP](cases/2026-12-31-numeric-kind-capability-identity-r1/archive.zip); native compiler HOLD.

- [Expert residency decision value R1](cases/2027-01-01-expert-residency-decision-value-r1/README.md) — 46,656 synthetic routing rows, 512 borrowed-slot comparisons; more cached experts can lower reference-decision agreement, and 217 borrowing cases increase modeled cost. [Delta 1.0](https://github.com/musicurgy/delta-inference-engine/releases/tag/1.0), [Replay ZIP](cases/2027-01-01-expert-residency-decision-value-r1/archive.zip). Native/GPU HOLD.

- [2027-01-01 SVG affine composition contract R1](cases/2027-01-01-svg-affine-composition-contract-r1/README.md) — 2,744 exact synthetic transform triples; 1,372 reversed-order cases preserve area, distances and dimensions but misplace labeled vertices. 16/16 world 2 mm clearances, 1/16 local-first. [Source issue #4618](https://github.com/fonttools/fonttools/issues/4618), [replay ZIP](cases/2027-01-01-svg-affine-composition-contract-r1/archive.zip). Native SVG/Cricut HOLD.

- [Ordered selection work R1](cases/2027-01-01-kv-prefix-selection-work-r1/README.md) — 61,440 synthetic ordered selections; 65,536 two-query cases. Same count but different identity: 2,358 pairs; separate static filtering reduces modeled flag reads, not measured runtime. [Source draft proposal](https://github.com/vllm-project/vllm/pull/79284), [replay ZIP](cases/2027-01-01-kv-prefix-selection-work-r1/archive.zip). Native/GPU HOLD.

- [2027-01-01 Angular reference branch R1](cases/2027-01-01-angular-reference-branch-r1/README.md) — 450 synthetic circle-plane cases; 352 choices preserve circle/plane membership but change directed branch when swapped. [Original PR #35157](https://github.com/FreeCAD/FreeCAD/pull/35157), [replay ZIP](cases/2027-01-01-angular-reference-branch-r1/archive.zip). Native CAD/BRep HOLD.

- [2027-01-01 Dirichlet coefficient and source identity R1](cases/2027-01-01-dirichlet-coefficient-snapshot-r1/README.md) — 768 synthetic three-node conductive cases; 432 stale temperatures despite equal diagonal. 4,096 four-node cases; 2,048 preserve global heat balance but fail local balance after source-label swap. [Source PR #4866](https://github.com/FEniCS/dolfinx/pull/4866), [replay ZIP](cases/2027-01-01-dirichlet-coefficient-snapshot-r1/archive.zip). Native CFD HOLD.

- [2027-01-01 Conditional Independence and Decision Value R1](cases/2027-01-01-voi-conditional-independence-r1/README.md) — 11,664 binary conditional-independent sensor worlds. Mutual information submodularity violations 0; MAP success violations 2,936. [Source](https://las.inf.ethz.ch/files/krause05near.pdf), [replay ZIP](cases/2027-01-01-voi-conditional-independence-r1/archive.zip). Synthetic CPU PASS; real applications HOLD.

- [2027-01-01 Diagram Template Admissibility R1](cases/2027-01-01-diagram-admissibility-r1/README.md) — independent finite graph contracts: 4,160 graphs; 3,680 structurally admitted yet equal-count edge-ID swaps and reversals all detected by external ledger; same-label hub splitting changes identity. [Original svgdiagram](https://github.com/tonyzedginidze/svgdiagram), [replay ZIP](cases/2027-01-01-diagram-admissibility-r1/archive.zip). Native rendering HOLD.

- [Visible Segment Interval R1](cases/2027-01-01-visible-segment-interval-r1/README.md) — 22,500 independent exact geometric cases; 2,500 visible intervals with both endpoints outside the depth slab, 2,480 incorrect project-first controls on 9,375 positive-depth cases. [Original Three.js](https://github.com/mrdoob/three.js), [replay ZIP](cases/2027-01-01-visible-segment-interval-r1/archive.zip). Native renderer HOLD.

- [Box Selection Containment R1](cases/2027-01-01-box-selection-containment-r1/README.md) — 10,000 synthetic projected rectangle pairs and 30,000 window comparisons; 2,619 center-selected but not enclosed, 4,256 intersecting but center-outside. [Original FreeCAD](https://github.com/FreeCAD/FreeCAD), [replay ZIP](cases/2027-01-01-box-selection-containment-r1/archive.zip). Native CAD HOLD.

- [Quantization Weighted Objective R1](cases/2027-01-01-quantization-weighted-objective-r1/README.md) — 19,683 exact synthetic cases; 3,124 strict calibration gains reverse on held-out weights, including 528 positive-weight cases. [Original llama.cpp](https://github.com/ggml-org/llama.cpp), [replay ZIP](cases/2027-01-01-quantization-weighted-objective-r1/archive.zip). Native model/quantization HOLD.

- [Planar Basis Rank Contract R1](cases/2027-01-02-planar-basis-rank-contract-r1/README.md) — 15,625 basis pairs, 120,192 exact reconstructions, 77,760 naive independent projection failures; 352 nonzero collinear pairs. [Original PyVista](https://github.com/pyvista/pyvista), [replay ZIP](cases/2027-01-02-planar-basis-rank-contract-r1/archive.zip). Native VTK/UV HOLD.

- [Repeated Asset Work Identity R1](cases/2027-01-02-repeated-asset-work-identity-r1/README.md) — 164,256 legal synthetic request cases; 587,344→480,768 builds; returned geometry, transforms and instance identity preserved. [Original Three.js](https://github.com/mrdoob/three.js), [replay ZIP](cases/2027-01-02-repeated-asset-work-identity-r1/archive.zip). Native timing HOLD.

- [Correct Rounding Composition R1](cases/2027-01-02-correct-rounding-composition-r1/README.md) — 49,140 exact dyadic two-stage cases, 6,644 mismatches; 352/26,244 operation compositions differ, interval certificates verified. [Original Mathri](https://github.com/lifthrasiir/mathri), [replay ZIP](cases/2027-01-02-correct-rounding-composition-r1/archive.zip). Native Lean/C HOLD.

- [Distance Population Contract R1](cases/2027-01-02-distance-population-contract-r1/README.md) — 2,238 exact populations, 14,912 nonsingular pair comparisons, 246 threshold flips despite preserved rank/ties; [Original SciPy](https://github.com/scipy/scipy), [replay ZIP](cases/2027-01-02-distance-population-contract-r1/archive.zip). Native SciPy HOLD.

- [Simulation Playback Time Contract R1](cases/2027-01-02-simulation-playback-time-contract-r1/README.md) — 1,680 exact rational cases; 332 of 1,140 duration-and-endpoint passes omit solver samples. [Original FreeCAD](https://github.com/FreeCAD/FreeCAD), [replay ZIP](cases/2027-01-02-simulation-playback-time-contract-r1/archive.zip). Native CAD and codecs HOLD.

- [Unicode Length Unit Contract R1](cases/2027-01-02-unicode-length-unit-contract-r1/README.md) — 4,681 valid strings and 1,198,336 verified scalar slices; 47,764 valid but different byte-unit cuts, 117,594 incomplete encoding. [Original llama.cpp](https://github.com/ggml-org/llama.cpp), [replay ZIP](cases/2027-01-02-unicode-length-unit-contract-r1/archive.zip). Native tokenizer/rendering HOLD.

- [Render Artifact Commit Contract R1](cases/2027-01-02-render-artifact-commit-contract-r1/README.md) — 512 finite cases, save-only false acceptance 248; 2,016 partial two-frame batches falsely complete under any-frame rule. [Original Blender](https://github.com/blender/blender), [replay ZIP](cases/2027-01-02-render-artifact-commit-contract-r1/archive.zip). Native Blender and filesystem durability HOLD.

- [Voronoi Contact Dimension Contract R1](cases/2027-01-02-voronoi-contact-dimension-contract-r1/README.md) — 4,968 exact rational contact pairs, 558 point-only and 108 positive edges below the explicit 1/4 length threshold; [Original Mesa](https://github.com/mesa/mesa), [replay ZIP](cases/2027-01-02-voronoi-contact-dimension-contract-r1/archive.zip). Native and physical contact HOLD.

- [QEM Boundary Contract R1](cases/2027-01-02-qem-boundary-contract-r1/README.md) — 1,578 exact planar contraction candidates all basic QEM=0; 804 failed finite geometry gates, including 76 with intact boundary/area but degenerate faces. [Garland & Heckbert 1997](https://doi.org/10.1145/3596711.3596727), [replay ZIP](cases/2027-01-02-qem-boundary-contract-r1/archive.zip). Full algorithm, native CAD and physical validation HOLD.

- [Plastic History Contract R1](cases/2027-01-02-plastic-history-contract-r1/README.md) — 3,457 exact scalar histories/probe cases, 64 HOLD, 1,729/2,545 positive-hardening continuations differ despite identical endpoint strain/stress/net plastic strain; zero-hardening null 0/848. [Original MuJoCo](https://github.com/google-deepmind/mujoco), [replay ZIP](cases/2027-01-02-plastic-history-contract-r1/archive.zip). Native/physical HOLD.

| 2027-01-02 | [Threshold Equality Contract R1](cases/2027-01-02-threshold-equality-contract-r1/) | Synthetic CPU exact/quantized confidence gate + independent Decimal oracle | PASS (limited); quantized-only ID acceptance FAIL; native ONNX HOLD |

- [Singlet Relational Identifiability R1](cases/2027-01-02-singlet-relational-identifiability-r1/README.md) — four finite CPU replays: equal joint nested-cut counts on distinct candidate geometries, local/global identity gluing, erased-observer records, and conformal cone ambiguity. [Original manuscript](https://singlet.nightcitylabs.ai/). Conditional counterexamples only; physical verification HOLD.

- [Klein V4 Symmetry Formation R1](cases/2027-01-02-klein-v4-symmetry-formation-r1/README.md) — 524,284 fixed-width odd binary integers; 130,305 four-element orbits, 217 all-prime. A finite cyclic-survivor discrepancy (28 exact-nonzero vs 21 modulo 3), and composite Jacobi-cube controls. [Pinned source](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/tree/bf1880225beaeed783a319d158c704a8a99c9edd). General claims HOLD.

- [Interval Power Provenance Contract R1](cases/2027-01-02-interval-power-provenance-contract-r1/README.md) — 6,015 finite exact domain rows, 2,296 ambiguous under binary64-only observation; three co-encoded exponents can disagree on negative-base domain. [Original SymPy](https://github.com/sympy/sympy), [replay ZIP](cases/2027-01-02-interval-power-provenance-contract-r1/archive.zip). Native and numerical enclosure HOLD.

- [Klein V4 R1.1 — acceptance revision](cases/2027-01-02-klein-v4-symmetry-formation-r1-1/README.md) — three-platform original verification, 1,995 decisions with no error in the defined test set; detects 21→22 and 217→218 alterations. Curated public replay rerun 665/665; original R1 preserved. [ZIP](cases/2027-01-02-klein-v4-symmetry-formation-r1-1/archive.zip). General mathematics HOLD.

- [Graph Observability R2](cases/2027-01-02-graph-observability-r2/README.md) — six finite CPU studies of paid observations, hidden signature aliases, source independence, snapshot identity and observation perturbation. Exact full archive and replay, general open-world/physical claims HOLD. [ZIP](cases/2027-01-02-graph-observability-r2/archive.zip).
