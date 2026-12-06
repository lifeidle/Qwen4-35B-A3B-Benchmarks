# 新增实测候选清单（2026-12-06 跨源搜索）

> 用途：给 `BENCHMARKS.md` 第 1 节矩阵和「按引擎细分」章节的待入库候选。所有数字取自原始报告或明确标注了二手转述，**没有跨来源混算**。仓库现有矩阵为 18 行，采集日期 2026-12-04；本清单覆盖 12-04 至 12-05 新出现的数据。

## 0. 重大状态变化（优先处理）

**Strata 的 Qwen4-35B-A3B 支持已经正式发布**，不再是 HANDOFF.md / BENCHMARKS.md 里写的「未合并 PR」：

- Strata 0.2.26 起内置 `qwen4-35b-a3b` family；独立终端 CLI 需 0.1.74+，要用应用内置 CLI（`Programs\Strata\control\bin\strata.cmd`）。
- 官方三种 `.strata` 包：Compact 11.49 GB / 12 GiB 卡 / 一致性 89.3%；Balanced 22.64 GB / 24 GiB 卡 / 一致性 96.788%；Ultra 28.08 GB / 32 GiB 卡 / 一致性 97.6%。
- Balanced 的 Top-5 重合 99.983%，KL 漂移 0.026649，平均 4.85 bit/专家权重（36 条提示 × 160 token，Strata 官方口径）。
- PLE n-gram 表独立为 GGUF（Q4 11.52 GB / Q8_0 21.76 GB），MTP 0.38 GB sidecar，Loop 0.15 GB，Vision 0.89 GB（`.strata` 路径尚未开放）。
- 影响：BENCHMARKS.md 第 3 节 Strata 段、README 的「引擎边界」结论需要改写。

## 1. 有严格同机对照的高价值数据

### 1.1 RTX 5090 32GB + 128 GB RAM：Strata vs llama.cpp（Mykola Aleksandrov，12-05）

同一台机器、同一 prompt、引擎各自计时、GPU 独占、256K 窗口：

| 项目 | llama.cpp b12977（调优） | Strata 0.2.26（默认） |
| --- | ---: | ---: |
| Prefill 44K | **3,520 tok/s** | ~3,120 tok/s |
| Prefill 176K | **3,488 tok/s** | ~1,920 tok/s（0.55×） |
| Decode after 44K | 62.8 tok/s | **~157 tok/s（2.5×）** |
| Decode after 176K | 57.7 tok/s | **~133 tok/s（2.3×）** |
| 端到端 44K + 256 out | 17.2 s | **16.0 s** |
| 端到端 176K + 256 out | **55.0 s** | ~94 s |
| 上手成本 | 约 15 个 flag，一整晚调参 | 一条命令 |

条件：llama.cpp 用 UD-Q4_K_XL（33.8 GiB，前 20 层专家在 RAM，q8 KV，MTP depth 3，`--load-mode none`）；Strata 用 Ultra 包（28.1 GB `.strata`，PLE 以 21.8 GB Q8_0 GGUF 放 RAM，0.4 GB MTP，全部 10,240 专家驻留显存，int8 KV）。作者明确说明两者量化方案不同，应读作「引擎体验」对比而非量化公平对决。交叉点约 50K token：以下 Strata 赢，以上 llama.cpp 赢。

来源：https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4

### 1.2 RTX 4090D 24GB + 64 GB RAM：Strata Balanced（中文社区实测，12-05）

Strata 0.2.27 + q4_lite 0.1.74，PLE-Q4 + MTP，32K / int8 KV / `parallel 1`：

| 项目 | 数值 |
| --- | ---: |
| 对话生成（thinking high） | 132–143.3 tok/s |
| 持续解码 700 tok（thinking off） | **167.7 tok/s** |
| Prefill 512 / 4K / 16K | 1,572 / 1,581 / 1,490 tok/s |
| MTP 开→关（对话） | 132.5 → 103.8（+27.6%）；4K +36.3%；持续解码 +62.3% |
| 显存占用 32K / 128K | 25.45 / 25.53 GB（共 25.76 GB） |
| 专家驻留 32K / 128K | ~97% / 95.8%（9,813/10,240） |
| 128K needle 16K / 64K / 119K | 3/3 PASS，96.9–126.4 tok/s |
| 编程 / 数学 / 工具调用 | 5/7 / 4/5 / 2/2 |
| 对比 llama.cpp b12774 UD-Q4_K_M | 53–63 tok/s（提升 2.3–2.9×） |
| 119K 读完后的短请求 | 掉到 ~27 tok/s，回收 KV 后恢复 118–149 |

坑：Windows WDDM 预留 1.5 GB；128K 时 22.64 GB 权重 + KV + 工作内存放不下，会溢出专家；模型首次加载 101 s（校验 SHA-256），第二次 50 s。

来源：https://mp.weixin.qq.com/s?__biz=MzAxNDMyODIzNA==&mid=2453330553&idx=1&sn=0d2a00ebe72030090615618856dbce3b

### 1.3 2× RTX 3090 48GB：vLLM / exllamav3 / llama.cpp 三引擎对比（llamaperf，12-05）

同一台机器、100 轮 coding agent 会话回放、2K→250K token、decode 取 3 次中位数：

| 引擎 / 量化 | 48K decode | 全深度 decode | 48K prefill | 全深度 prefill |
| --- | ---: | ---: | ---: | ---: |
| vLLM FP8 + FP8 KV + MTP3（TP=2, 4 slots） | **202.8** | 192.7 @262K | 6,903 | 6,621 |
| exllamav3/TabbyAPI EXL3 5.13 bpw | 150.0 | 138.5 | **7,333** | 6,975 |
| llama.cpp UD-Q8_K_XL | 121.7 | 80.5（2K 时 137 → 249K 时 58） | 3,411 | 2,910 |

条件：vLLM 用官方 FP8 权重，19 GiB n-gram 表在 RAM，46.0 GiB 显存 + 42.0 GiB RAM，冷启动 105 s；关闭 MTP 后 vLLM 掉到 111–116 tok/s。来源：https://llamaperf.com/report/ff85ada4-b70f-41a4-8570-09ee351b8923

### 1.4 2× RTX 3090：Tech2wild W4A16 + FP8 PLE（GitHub 原始仓库，12-04）

W4A16 INT4 专家（group 32，data-free）+ Qwen 官方 FP8 n-gram 表从 NVMe 读，vLLM qwen4 镜像 TP2 + NVLink，每卡 12.0 GiB 权重：

| 配置 | 散文 | 代码 | 备注 |
| --- | ---: | ---: | --- |
| MTP1，131K，BF16 KV | 163.8 | 187.1 | 4 streams 499 / 572 聚合；TTFT 1.1 s @9.1K |
| MTP1 无 NVLink | 151.1 | — | 开 P2P 172.5（+14%） |
| DFlash2 k=7，262K，BF16 KV | 152.2 | **329.4** | 代码接受长度 4.40；同条件 A/B 比 MTP1 快 76% |
| DFlash2 k=7，491K，FP8 KV | 150.7 | 322.6 | 420K needle 3/3 |
| MTP off | 118.6 | — | 基线 |

质量：6 段固定文本平均 NLL 0.979（FP8 参考 0.987），Top-1 一致 92.7%。DFlash2 需要本地 vLLM patch + RadixArk drafter（卡片未标注许可证）。

来源：https://github.com/tonyd2wild/Qwen4-35B-A3B-RTX3090 · https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE

## 2. 其他新增单卡 / 硬件数据

### 2.1 NVIDIA

| 硬件 | 引擎 / 量化 | 解码 tok/s | Prefill | 条件与来源 |
| --- | --- | ---: | ---: | --- |
| RTX 5090 32GB | Strata 0.2.26 + UD-IQ3_XXS @40K | 297 散文 / 328 代码 | — | BigMoeOnEdge 对照 239/307；Compact pack 无 MTP 206，有 MTP 268。来源：https://llamaperf.com/report/121571d9-ffb1-4a94-8729-70e8abd05305 |
| RTX 5090 32GB | SGLang NVFP4 + MTP3 | 248.7 端到端 | TTFT 1.381 s | 显存峰值 27.72 GiB；SGLang 官方 recipe |
| RTX 4090 24GB | llama.cpp b12973 + UD-Q4_K_XL @32K | 149.6（MTP1，无 MTP 127.6） | 5,233 | 24.7 GB 文件 + 11.5 GB engram 在 RAM，专家 offload。来源：https://llamaperf.com/report/5e26a1ef-0321-4e6a-b057-3aef937a5cdf |
| RTX 3090 24GB + 128 GB DDR4 | inference.rs + UD-IQ4_XS（32.04 GB） | 141（代码/散文） @128K | — | MTP2 181–189 代码 / 149 散文；DFlash2 3 drafts 265 代码 / 172 散文；KLD 0.0652。来源：https://llamaperf.com/report/94929935-5e8d-4b59-9d07-98228a99f368 |
| RTX 3080 Ti | Strata UD-IQ4_XS | 142.3 | — | 12-05；llamAmpere 同卡 UD-IQ4_XS 53–67 |
| RTX 5070 Ti 16GB | Basalt NVFP4 + CUDA 13.1 | 峰值 298.6 | — | 32 GB RAM 机器默认设置几乎吃满内存；Windows 编译需 VS2022 工具集 |
| RTX 5070 Ti + 5800X3D | 自主 coding agent 8h33m | 中位 180.2 | 中位 928.9 | 387 万 token、2,794 请求、MTP 接受 66.5%；61% 输出为「deferred work」 |
| RTX 5070 Laptop | UD-Q4_K_S @131K | 55–60 | — | llamaperf 12-05 |
| RTX 4070 Laptop 8GB | Basalt-Ada UD-Q4_K_XL @131K | 67–80，峰值 97 | 961 | llamaperf 12-05 |
| RTX 3060 12GB + 32 GB | llama.cpp UD-IQ4_XS + MTP | 30–40（均 36.4） | ~330 | 与仓库现有 12GB 数据一致，新增 KV/缓存细节 |
| 2× RTX 3060 12GB | llama.cpp UD-IQ4_XS + q4_0 KV @8K | 89.9 | 1,190 | 层切分；张量切分 85.9；128K 降到 58.5；4/40 层 offload 会从 77 崩到 12。来源：https://llamaperf.com/report/6b8ef608-7fde-4a10-8a79-381994724334 |
| RTX 2080 Ti 22GB | llama.cpp，200K→8K→q4_0 KV→MTP | 8 → 25.9 → 72.6 → 80 | — | q8_0 KV 反而只有 54.5（挤掉专家权重）。来源：https://post.smzdm.com/p/a70grlwd |
| RTX Pro 6000 Blackwell 96GB | Infernix NVFP4-Dense8 | 255.6 | — | 1K ctx；llamaperf 12-05 |
| RTX Pro 6000 Blackwell 96GB | SGLang NVFP4 + MTP | 400.9 decode / 204.2 端到端 | TTFT 2.1 s | n-gram 表移系统内存后 381.5（-4.8%，省 19 GiB） |
| RTX Pro 6000 Blackwell 96GB | vLLM FP8 vs llama.cpp Q8_0 | ~200 / 117–128 | 1.6 s / 11.6 s @24K | 8 并发聚合 790 / 305；30 题 agent 评测 74/90（Qwen3.8-27B 79，Flash-Next 77） |
| RTX A5000 24GB | 4-bit | 104.2 | — | llamaperf 硬件中位数 |
| 2× RTX 5080 | llama.cpp BF16 @1M | 10.0 | — | 极限上下文，12-05 |
| GTX 950M | BigMoeOnEdge Q4_K_M @16K | 2.9 | — | 低端下限数据点 |
| Tesla P40 24GB | Strata 0.2.26 | 70 | — | 社区实测，引擎适配决定上限 |

### 2.2 Apple Silicon（oMLX / MLX / llama.cpp / WebGPU）

| 硬件 | 引擎 / 量化 | 解码 tok/s | Prefill | 来源 |
| --- | --- | ---: | ---: | --- |
| M5 Ultra 256GB | Superfluid 4-bit | 280.0 | — | llamaperf 12-05 |
| M3 Ultra 80c 512GB | oMLX v0.8.5 oQ4e + MTP | 127.5 @1K（16K 94.8 / 195K 87.3） | 2,003 @4K | 批量 8×313.1；峰值内存 33.9→40.9 GB。https://getrigbase.com/builds/omlx-m3-ultra-80c-512gb-qwen4-35b-a3b-oq4e-mtp |
| M5 Max 32c 36GB | oMLX oQ4e + MTP | 127.0 @1K（16K 峰值 149.5） | 3,138 @4K | oQ3e 100.8，峰值仅 18→22.4 GB。https://getrigbase.com/builds/omlx-m5-max-32c-36gb-qwen4-35b-a3b-oq4e-mtp |
| M5 Max 128GB | warpgrid NVFP4 | 110.1 | — | llamaperf 12-05 |
| M4 Pro 20c 64GB | oMLX oQ4e + MTP | 73.9 @1K（关 MTP 64.6，oQ3e 58.5） | 734 @4K | 批量 4×121.6。https://getrigbase.com/builds/omlx-m4-pro-20c-64gb-qwen4-35b-a3b-oq4e-mtp |
| M4 Max | WebGPU + UD-Q2_K_XL | 105.4（31 tok prompt）/ 85.0 @4K / 78.3 @8K | 388.6–987.7 | 浏览器自定义 kernel，TTFT 79.8 ms。https://llamaperf.com/report/5746df0d-3d0d-4e75-8a25-5612bc7d319d |
| M4 Pro 24GB | Inco Splash UD-IQ3_XXS | 66.0 | 6,218 @4K | llamaperf 12-05 |
| Mac mini M4 16GB | llama.cpp UD-IQ2_XXS + 词表固定 CPU | 31.0（16K 满上下文 30.5） | 335 | 20 次请求零错误；**16GB Mac 最低可用配置** |
| M1 Pro 32GB | — | 23–29 @45K–94K | — | llamaperf 12-05 |
| M5 24GB | Strata | 35–40 | — | llamaperf 12-05 |

### 2.3 AMD / 其他

| 硬件 | 引擎 / 量化 | 解码 tok/s | Prefill | 备注 |
| --- | --- | ---: | ---: | --- |
| Radeon AI PRO R9700 32GB | Radiance IQ4R-V4 | 213.3 | 7,276 @64K | llamaperf 12-05 |
| Strix Halo 192GB | llama.cpp UD-Q4_K_XL | 80.6 | 2,146 @2K | llamaperf 12-05 |
| Strix Halo 128GB | llama.cpp Q4_K_XL | 70.0 | — | llamaperf 硬件中位 61.6（3 次） |
| Radeon 890M | Strata Q4 @2K | 45.8 | 426.2 | llamaperf 12-05 |
| 2× W6800 32GB | llama.cpp Q5_K_S + q8_0 KV @120K | 42.0 | — | 用户怀疑 ROCm/Vulkan 仍有优化空间 |
| DGX Spark / GB10 128GB | RadixArk NVFP4 · vLLM MTP1 / SGLang DFlash2 | 48.06 / 49.10 单流；4 并发 140.9 | — | 已入库：github.com/tonyd2wild/Qwen4-35B-A3B-DGX-Spark 原始 README |
| H100 80GB | vLLM FP8，显存 39.7 GB | 500+ 单流（估算） | — | 非实测，不入库 |

## 3. 优化手段的新发现（适合补 README FAQ）

1. **`--load-mode none`**：llama.cpp 上几乎翻倍 prefill，对比默认 mmap 加载（Mykola 调优结论）。
2. **expert cache 大小与 mmap**：RTX 3090 256K + Q8 KV，无缓存 32.7 → 12 GB+mmap 94.4 → 14 GB+mmap 98.5 → 14 GB 不用 mmap **109.7 tok/s**（22.1 GB 显存 / 38 GB RAM / 零 swap）。
3. **KV 精度不是越高越好**：2080 Ti 上 q4_0 KV 72.6 tok/s，q8_0 只有 54.5——后者占的显存把专家权重挤了出去。
4. **DFlash2 > MTP**：Tech2wild 2×3090 同条件 A/B，代码 330.2 vs 187.1（+76%）；推理 3090 上 DFlash2 265 vs MTP2 189。代价是需要 patch 和 drafter。
5. **MTP 深度甜点仍是 2**：全量驻留显存时 depth 2 最快，3/4 变慢；专家溢出到 CPU 必须回落到 1。Strata 4090D 实测 MTP 对 prefill 基本无影响，对 decode +27.6%~62.3%。
6. **llama.cpp 构建版本**：必须合入 Qwen4 PR #33626 之后，首个支持构建 B12969；旧构建加载失败或混合注意力有 bug。
7. **vLLM 坑**：默认 `max_num_seqs=1024` 在部分 offload 场景报 "Mamba cache blocks" 启动失败；官方镜像 CUDA 13.2 在 13.0 驱动上可跑。
8. **Windows 8–12 GB 卡**：避免溢出到 Shared GPU Memory，留 ~1.5 GB 显存余量，否则掉到 7–15 tok/s。
9. **Strata 坑**：Qwen4 family 仅 0.2.26+；旧独立 CLI 0.1.59 看不到模型；`.strata` 包走 `strata-q4-lite.exe`，GGUF 走 `strata.exe`；128 GB RAM 机器会自动选 Q8_0 PLE（下载量从 ~40 GB 涨到 ~50 GB）；`drafts_offered` 指标在本版本不可靠，要看引擎日志。

## 4. 口径警告（入库前必读）

- llamaperf 硬件榜上的 **RTX 5090 512.9 t/s** 是单次极值，与 SGLang 官方 248.7、无 MTP 347 明显不是同一测试条件，**不能当基准**。
- 本清单中二手转述（媒体/聚合站）的数据没有原始仓库链接的，暂不建议入库；已标注来源链接的均可直接引用。
- 所有数据集中在发布后 48 小时（12-04~12-05），引擎迭代很快，尤其 Strata 0.2.27 / exllamav3 / oMLX 仍在变。
- 30 题 agent 评测、Hermes Agent 负载等属于不同测试套件，不能与 Unsloth 21 档质量表混算。

## 4b. 个人用户仓库 / 老机器实测（第二轮深挖）

### sfumato-ai/seppia —— C++20/CUDA 裸引擎，单张 24GiB 卡 1M 上下文

仓库：https://github.com/sfumato-ai/seppia （早期 beta，MIT 类开源，无 Python）。UD-IQ4_XS + `--embed-host`（n-gram 表 0.00 GiB 显存）+ SealKV 2-bit KV + CUDA Graphs，256 output token，temperature 0，300W 显卡，Francesco/llm-serving-bench v3.3。

| 硬件 | 模式 | KV | 显存 | HumanEval code | mt_bench | 备注 |
| --- | --- | --- | ---: | ---: | ---: | --- |
| RTX 4090 24GiB | Plain | bf16 | 19.3 GiB | 232.0 tok/s | — | 基线 |
| RTX 4090 | Native MTP | bf16 | 20.1 GiB | 394.6（2.54 tok/verify） | — | 零下载 |
| RTX 4090 | DFlash2 | seal2 | 19.4 GiB | 798.0（6.17） | 375.1 | 1M-ready |
| RTX 4090 | Hybrid DFlash2 | bf16 | 20.0 GiB | **854.3（6.18）** | — | 峰值，短提示 |
| RTX 3090 24GiB | Plain | bf16 | 18.8 GiB | 159.8 | — | — |
| RTX 3090 | DFlash2 | bf16 | 19.4 GiB | **598.3（6.19）** | 239.6 | 同 UD-IQ4_XS |
| RTX 3090 | DFlash2 | seal2 | 19.3 GiB | 593.2 | 229.1 | 512K 深度 326.2 tok/s |

冷 prefill（LongBench-v2，0% prefix cache）：4090 fp8 4K **18,891 tok/s** / 16K 17,379；4090 seal2 512K **12,733 tok/s**（同时 394.6–476.7 decode，21.7 GiB）；3090 bf16 4K 8,845 / 16K 7,557；3090 seal2 512K 5,304（270.7–326.2 decode）。

**1M 上下文**：RTX 4090 + DFlash2 + seal2 全部装进 **23.0 GiB**，1,009,499 / 1,009,494 token 两处 needle 2/2 通过；RTX 3090 1M 占 22.4 GiB。实时录屏 1,596 token / 3.47 s = 470.0 tok/s。

**12/16 GiB 低显存**（RTX 3090 + vram_balloon 模拟硬上限，per-expert GPU LRU）：
- 16 GiB：缓存 183–192/256 专家，命中率 95.3–97.6%，峰值 15.2 GiB，plain 149.0 → DFlash2 **470.9 tok/s**
- 12 GiB：缓存 120–129/256，命中 83.4–90.5%，11.2 GiB，plain 125.3 → 原生 MTP 162.1 → DFlash2 **280.9 tok/s**
- 12 GiB + 32K prompt：冷 prefill 3,355 tok/s，DFlash2 224.2 tok/s @11.3 GiB
- 18/18 top-1 一致，KL=0.000e+00（与 24GiB 路径逐位一致）

同引擎横评（3090、UD-IQ4_XS）：llama.cpp fresh code 4,085 tok/s；tqllm 2.0.0 278.0（MTP）、8K 冷 prefill 4,903、250K 4,387、最大 262K；seppia 598.3（DFlash2）、8K 7,667、512K 5,304、最大 1,048,576。

> ⚠️ 口径：854/598 tok/s 是 HumanEval 短提示 + 块扩散草稿的**峰值**，与 llama.cpp 的 32K 长上下文数字不可直接比较。入库时必须写清 suite 和 drafter。

### Gian Luca Bailo —— 2014 年 X99 / Xeon + 二手卡，Strata vs llama.cpp

来源：https://wpnews.pro/news/qwen4-on-a-2014-xeon-reaches-104-tokens-per-second-strata-against-llama-cpp （作者本人跑的每一组，非转述）

机器：2014 Xeon X99 主板 €179 + 128 GB 二手服务器内存 €100。模型文件 `ggml-org` Q4_K_M，thinking off，视觉编码器在 CPU（Strata）/ 纯文本（llama.cpp）。llama.cpp b12974 + CUDA 12.9；Strata 0.2.26 + 8-bit KV + `--spec 2` + 自动专家缓存。

| 配置 | Strata | llama.cpp | 备注 |
| --- | ---: | ---: | --- |
| RTX 4070 单卡 64K | **104.0 tok/s** | 46.5 tok/s | 2.2×；关掉 suffix draft 后 Strata 仍 98.3（2.1×）→ 增益来自专家缓存不是草稿 |
| RTX 3060 单卡 | — | — | Strata 1.9× llama.cpp |
| 4070 + 3060 双卡 256K | 75 tok/s（248K prompt 读 93 s） | 21 tok/s（读 4 分 49 秒） | Strata 层切分 0–20 / 21–39，专家缓存命中 99.9% |
| 4070 + 3060 MTP2 @20K | 88.7 | **91.9** | 32K 时 MTP 头装不下 |
| 长上下文 256K / 504K / 1M（空 KV） | 92.5 / 87（1M） | — | 4070 单卡 64K 93–95 |
| 248K prompt 后的 400-token 回答 | 75 | 33（128K、8-bit KV） | Strata 每层 KV 20,480 驻留显存，其余从 pinned RAM 流式读取 |
| 功耗 / token | **2.9 J**（306 W 整机） | 4.5 J（210 W） | 4070 单卡 |

质量对照：12 道 Python 题 × 18 轮，216 个答案/引擎，Strata 59→与 llama.cpp 差距仅 3 个答案（约 1.4 个百分点），失败集中在同样两道题；Strata 耗时只有 llama.cpp 的 43%（单卡 4070）。Strata 启动 24–33 s（llama.cpp 6 s），占 40–52 GB RAM（13 GB n-gram 表 locked）。

### 其他个人真机数据点

- **RTX 4090 + 32 GB RAM，LM Studio，UD-IQ4_XS @165,888 ctx**：67–84 tok/s（中位 76），q8_0 KV、`--n-cpu-moe 6`；252,665 输入 token（含图）TTFT 76.8 s；MTP 只把代码 74→93、散文 72→78。https://llamaperf.com/report/c556d1bd-8f4a-486a-b8d0-8a9dac0b9224
- **RX 7600 8GB + 60 GB RAM，llama.cpp HIP，Q4_K_XL @64K**：24–31 tok/s、prefill 394（`--n-cpu-moe 99` 全专家 CPU + MTP2）；micro-batch 512→2048 让 prefill 157→394；TurboQuant KV 无收益，反慢约 20%。https://llamaperf.com/report/443fac61-2aa9-4480-8975-6ae88be0daa5
- **RTX 3060 6GB 笔记本 + 32 GB**：UD-IQ4_XS 调好专家分配后 23.35 tok/s（6–8GB 卡跑通的下限数据点）。
- **RTX 3090 单卡 Strata @256K**：80–85 tok/s（128 GB DDR4），用户无法复现某 fork 宣称的 319.6。https://llamaperf.com/report/377de295-7636-4f45-a272-516625380db6
- **个人仓库量化质量数据**：`AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` 提供 8 档 imatrix 量化 + `results.jsonl`（top-1 / KLD / 拒答），但这是反审查编辑版，KLD 不能与 Unsloth 原版 21 档混算；适合作为「小仓库也公开质量指标」的例子。https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics

## 5. 建议优先入库的 8 行

1. RTX 4090D 24GB / Strata 0.2.27 Balanced / 32K int8 KV MTP → 132–143 对话、167.7 持续解码（2.3–2.9× llama.cpp）
2. RTX 5090 32GB / Strata 0.2.26 Ultra vs llama.cpp b12977 → decode 2.3–2.5×、prefill llama 快 1.8×（严格对照）
3. 2× RTX 3090 / vLLM FP8 TP2 → 202.8 decode、6,903 prefill @262K（对比 exllamav3 150、llama.cpp 121.7）
4. 2× RTX 3090 / Tech2wild W4A16 + DFlash2 → 329.4 代码（+76% vs MTP1）
5. RTX 3090 24GB / inference.rs UD-IQ4_XS → 141 → MTP2 189 → DFlash2 265
6. RTX 4090 24GB / llama.cpp b12973 UD-Q4_K_XL → 149.6 / 5,233 prefill @32K
7. M5 Max 36GB / oMLX oQ4e + MTP → 127.0 @1K，峰值 149.5 @16K
8. 2× RTX 3060 12GB / llama.cpp UD-IQ4_XS q4_0 KV → 89.9 / 1,190 @8K

## 6. 采集来源

- https://llamaperf.com/model/qwen4 （页面显示 110 条报告，本页 20 条）
- https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4
- https://mp.weixin.qq.com/s?__biz=MzAxNDMyODIzNA==&mid=2453330553&idx=1&sn=0d2a00ebe72030090615618856dbce3b
- https://github.com/tonyd2wild/Qwen4-35B-A3B-RTX3090
- https://getrigbase.com/builds/tony-2x-rtx-3090-qwen4-35b-a3b-rtx3090
- https://getrigbase.com/builds/omlx-m3-ultra-80c-512gb-qwen4-35b-a3b-oq4e-mtp
- https://getrigbase.com/builds/omlx-m5-max-32c-36gb-qwen4-35b-a3b-oq4e-mtp
- https://getrigbase.com/builds/omlx-m4-pro-20c-64gb-qwen4-35b-a3b-oq4e-mtp
- https://qdna.fr/en/blog/qwen4-27b-qwen4-max
- https://neuralwire.co/articles/performance-and-testing-results-for-qwen4-models-released
- https://blog.csdn.net/m0_52144241/article/details/171868098
- https://post.smzdm.com/p/a70grlwd

> 采集日期：2026-12-06。本文件是候选清单，尚未写入 BENCHMARKS.md 或推送远端。
