# Qwen4-35B-A3B 实测矩阵：量化 × 硬件 × 引擎

![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue?style=flat-square) ![Stars](https://img.shields.io/github/stars/lifeidle/Qwen4-35B-A3B-Benchmarks?style=flat-square) ![Last commit](https://img.shields.io/github/last-commit/lifeidle/Qwen4-35B-A3B-Benchmarks?style=flat-square) ![31 data rows](https://img.shields.io/badge/18-data%20rows-blue?style=flat-square) ![12 engines](https://img.shields.io/badge/12-engines-purple?style=flat-square) ![9 charts](https://img.shields.io/badge/9-charts-orange?style=flat-square) ![21 quants](https://img.shields.io/badge/21-quants-green?style=flat-square)

[English](README.en.md) · 简体中文

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" alt="Qwen4-35B-A3B benchmark matrix overview">
</picture>

**关键词 / Keywords:** Qwen4-35B-A3B benchmark, quantization matrix, speed and quality comparison, GGUF, Unsloth, llama.cpp, Basalt, Strata, vLLM, SGLang, TokenSpeed, FreeToken, RTX 3090, RTX 5090, RTX 5060 Ti, V100, Mac M5, MI355X, B200, MTP, Engram, 千问4 量化 速度 对比.

> 公开实测的「量化档 × 硬件 × 引擎」速查表。图表均支持明暗主题。**完整数据 → [BENCHMARKS.md](BENCHMARKS.md)**（[English](BENCHMARKS.en.md)）。

> 🎯 **不知道选哪个模型 / 量化档？** 打开 [选型对决器 decision.html](decision.html)：结论先行——24GB 单卡为什么推荐 Qwen4-35B-A3B 的 Q4 档，而不是 27B / Inkling / Flash-Next；上方全景散点图按「体积 × 估算质量」直接挑甜点，下方对决台可任意换两档看谁赢。方法：Qwen 官方 12 项同尺子基准定模型底子 × 各家保真度定档位损失（跨评测集的方向性估算，非精确实测分）。[数据源](assets/decision/data.json)

### 硬件速度速查

> 各来源提示词、KV 精度、批处理不同，**不是同一基准**；只看量级，严格对比去 BENCHMARKS。

| 硬件 | 引擎 | 量化 | 解码 tok/s | 质量 / 条件 | 来源 |
| --- | --- | --- | ---: | --- | --- |
| 8GB + 大内存 | Unsloth Desktop | 4-bit + 专家缓存 | 95 | 128GB 内存 | [Unsloth](https://unsloth.ai/docs/models/qwen4) |
| RX 7600 8GB + 60GB RAM | llama.cpp HIP | Q4_K_XL + q4_0 KV | 24–31 | 全专家 CPU，64K；prefill 394 | [llamaperf](https://llamaperf.com/report/443fac61-2aa9-4480-8975-6ae88be0daa5) |
| RTX 4070 12GB（2014 Xeon） | Strata 0.2.26 | ggml-org Q4_K_M | **104** | llama.cpp 同卡仅 46.5；专家缓存命中 90.9% | [实测](https://wpnews.pro/news/qwen4-on-a-2014-xeon-reaches-104-tokens-per-second-strata-against-llama-cpp) |
| RTX 5060 Ti 16GB | Basalt | NVFP4 + MTP | 104 对话 | 专家命中 99.5% | [PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| RTX 5070 Ti 16GB | Strata fork | UD-IQ3_XXS + MTP | 180.2 中位 | 128K，8h33m agent 长跑 387 万 token | [llamaperf](https://llamaperf.com/report/93582c93-a393-4de3-b35c-5099193a74f0) |
| RTX 5080 16GB | llama.cpp | UD-IQ2_XXS | ~120 | 128K 上下文 | [Jfish123](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) |
| RTX 3090 24GB | llama.cpp | UD-IQ4_XS | 109.6 | b12973 基线，57K | [repo](https://github.com/UnsignedChad/qwen4-freetoken-mtp) |
| RTX 3090 24GB | FreeToken | UD-IQ4_XS + Q8_0 MTP | **198.0** | 96/96 greedy 一致 | [repo](https://github.com/UnsignedChad/qwen4-freetoken-mtp) |
| RTX 3090 24GB | inference.rs | UD-IQ4_XS | 141 → MTP2 189 → DFlash2 **265** | 128K 上下文 | [llamaperf](https://llamaperf.com/report/94929935-5e8d-4b59-9d07-98228a99f368) |
| RTX 3090 24GiB | seppia | UD-IQ4_XS + seal2 + DFlash2 | 峰值 598.3 | 1M 上下文 22.4 GiB，needle 2/2 | [repo](https://github.com/sfumato-ai/seppia) |
| RTX 4090D 24GB | Strata 0.2.27 | Balanced + MTP | 132–143，持续 **167.7** | MTP +27.6–62.3%；显存 25.45/25.76 GB | [实测](https://mp.weixin.qq.com/s?__biz=MzAxNDMyODIzNA==&mid=2453330553&idx=1&sn=0d2a00ebe72030090615618856dbce3b) |
| RTX 4090 24GB | llama.cpp b12973 | UD-Q4_K_XL + MTP1 | 149.6 | prefill 5,233 @32K | [llamaperf](https://llamaperf.com/report/5e26a1ef-0321-4e6a-b057-3aef937a5cdf) |
| RTX 4090 24GiB | seppia | UD-IQ4_XS + seal2 + DFlash2 | 峰值 **854.3** | 1M 上下文 23.0 GiB；HumanEval 短提示峰值 | [repo](https://github.com/sfumato-ai/seppia) |
| **RTX 5090 Laptop 24GB** | **llama.cpp b12973（作者自测）** | **UD-IQ4_XS + MTP depth 1** | **84–157（代码 133–157）** | 30K 预填充 3,766 tok/s；MTP +22.5% | [自测仓库](https://github.com/lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB) |
| Mac M5 Ultra 96GB | Strata Metal | UD-IQ4_XS | ~150，MTP 后 147–230 | 200K 召回正确 | [PR 评论](https://github.com/Niko1221/Strata/pull/7774#issuecomment-7400735313) |
| 3× V100 16GB | Strata | UD-Q4_K_M | 104.3 | q4_lite，1M 上下文 | [PR #7774](https://github.com/Niko1221/Strata/pull/7774) |
| RTX 5090 32GB | llama.cpp | UD-Q4_K_XL + MTP | 224.0 code | depth 2 | [Unsloth](https://unsloth.ai/docs/models/qwen4) |
| RTX 5090 32GB | Strata 0.2.26 Ultra | `.strata` Ultra | 157/133 @44K/176K | 比调优 llama.cpp 快 2.3–2.5×；prefill 反过来慢 1.8× | [实测](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4) |
| RTX 5090 32GB | Basalt | NVFP4 + MTP | **351 对话 / 439 结构化** | KLD 0.0196–0.0230 | [PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| 2× RTX 3090 48GB | vLLM FP8 TP2 | FP8 + FP8 KV + MTP3 | **202.8** | prefill 6,903 @262K；DFlash2 代码 329.4 | [llamaperf](https://llamaperf.com/report/ff85ada4-b70f-41a4-8570-09ee351b8923) |
| B200 | llama.cpp | UD-IQ4_XS | 172.3 | 准确率 95.2% | [Unsloth](https://unsloth.ai/docs/models/qwen4) |
| MI355X | TokenSpeed | MXFP4 | **673 / user** | GSM8K 94.5% | [PR #4173](https://github.com/lightseekorg/tokenspeed/pull/4173) |
| MI355X | SGLang | BF16 + EAGLE | 494.3（c1） | ISL 8192 / OSL 1024 | [PR #254](https://github.com/sgl-project/sgl-amd-mono/pull/254) |

## TL;DR

- **24GB 选 `UD-IQ4_XS`**：驻留 20.5 GB、准确率 95.2%（BF16 95.3%），开专家缓存 131–138 tok/s。
- **引擎差异可达 2 倍**：同一张 3090 上 llama.cpp 109.6 → FreeToken fused 198.0 tok/s；作者自测 5090 Laptop 24GB 最高 **157.3 tok/s**，MTP 增益 +22.5%。
- **同硬件换引擎收益更大**：Strata 0.2.26+ 在 4090D 上 167.7 tok/s（llama.cpp 同卡 53–63）；2014 Xeon + RTX 4070 上 104 vs llama.cpp 46.5。**长 prefill / RAG 场景反过来用 llama.cpp**（交叉点约 50K token）。
- **Strata 已正式支持 Qwen4**（0.2.26 起，不再是 PR）：Compact 11.49GB / Balanced 22.64GB / Ultra 28.08GB 三档，PLE 查表独立放内存。
- **1M 上下文已能在单张 24GB 卡跑通**：[seppia](https://github.com/sfumato-ai/seppia) 用 UD-IQ4_XS + seal2 KV，4090 占 23.0 GiB、3090 占 22.4 GiB，needle 2/2。⚠️ 它公布的 854/598 tok/s 是 HumanEval 短提示 + DFlash2 块扩散峰值，不能当常规对话速度。

**常见叫法 / Aliases**（便于搜索）：

| 写法 | 说明 |
| --- | --- |
| `Qwen4-35B-A3B` | 官方 Hugging Face 仓库名 |
| `Qwen 4 35B A3B` | 带空格的常见写法 |
| `千问4 35B A3B` / `通义千问4` | 中文搜索常用 |
| `Qwen4 A3B` | 简称 |
| `qwen4exp` | llama.cpp / Strata / Basalt 内部的架构代号 |

### 关键图表：量化损失一览

图表来自 [Unsloth 官方 Qwen4 指南](https://unsloth.ai/docs/models/qwen4)，版权归 Unsloth。先看这四张，就能直观看出各档位的精度代价；更多图表见第 2 节。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-accuracy-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-accuracy-vs-size.png">
  <img src="assets/qwen4-accuracy-vs-size.png" alt="准确率 vs 下载体积">
</picture>
*准确率：BF16 为 95.3%，UD-IQ4_XS 95.2% 已落在 ±1 点噪声带内。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-kld-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-kld-vs-size.png">
  <img src="assets/qwen4-kld-vs-size.png" alt="Mean KLD vs 下载体积">
</picture>
*平均 KL 散度（11 个评测集）：UD-IQ4_XS 0.0532，UD-Q4_K_XL 0.0375，越低越好。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-kld-vs-size-no-engram.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-kld-vs-size-no-engram.png">
  <img src="assets/qwen4-kld-vs-size-no-engram.png" alt="Mean KLD vs 权重体积（Engram 不计入）">
</picture>
*去掉 Engram 后只算驻留权重——这才是 24GB 卡真正要装进显存的量。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-top1-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-top1-vs-size.png">
  <img src="assets/qwen4-top1-vs-size.png" alt="Top-1 一致率 vs 下载体积">
</picture>
*与 BF16 逐 token 的 Top-1 一致率：4-bit 约 92%，8-bit 约 95.5%。*

> 模型：阿里 Qwen4-35B-A3B（2026-12-03 开源，Apache-2.0）
> 架构：35B 总参 / 3B 激活 MoE + 20B n-gram 嵌入（Engram/PLE）+ 2B MTP，原生 1M 上下文，文本/图像/视频
> 本仓库收集公开来源的实测：量化档位、硬件、引擎三维交叉下的速度与质量。完整数据与来源见 [BENCHMARKS.md](BENCHMARKS.md)。

## 1. 先说 24GB 怎么选

Unsloth 官方建议：**24GB 设备（RTX 4090 / RX 7900 XTX / 24GB 级显卡）从 `UD-IQ4_XS` 开始**。

| 用途 | 推荐量化 | 权重驻留（Engram 放 SSD） | 下载体积 | 精度 |
| --- | --- | ---: | ---: | --- |
| 24GB 默认主力 | **UD-IQ4_XS** | 20.5 GB | 32.0 GB | 95.2%（BF16 95.3%） |
| 想留更多 KV/视觉余量 | UD-IQ3_XXS | 17.2 GB | 28.7 GB | 94.8% |
| 更长上下文/更高精度但对速度敏感 | UD-Q3_K_XL | 19.4 GB | 30.9 GB | 94.0% |
| 32GB 卡才建议 | UD-Q4_K_XL | 24.7 GB | 36.2 GB | 95.0% |

关键点：一张 24GB 卡**看的是「权重驻留」这一列，不是下载体积**。Engram 查表（11.5 GB，IQ4_NL）可以留在 SSD 按需读取，不占显存。UD-Q4_K_XL 的 24.7 GB 已经超过 24GB，会挤压 KV Cache，不适合作为 24GB 首选。

Unsloth 给的整机内存档位（RAM+VRAM 或统一内存）：1-bit 10–11 GB / 2-bit 12–16 GB / 3-bit 17–19 GB / **4-bit 21–25 GB** / 5-bit 26–28 GB / 6-bit 29–31 GB / 8-bit 41 GB。

### 硬件档位速查

| 显存 / 内存 | 可用量化 | 实测参考 | 说明 |
| --- | --- | --- | --- |
| 8GB + 大内存 | Unsloth 4-bit + `--moe-cache-mib` | 95 tok/s（128GB 内存） | 专家缓存把溢出专家留在内存 |
| 16GB | `UD-IQ2_XXS` / `UD-IQ1_M` | RTX 5080 约 120 / 89 tok/s；5060 Ti Basalt 104–139 | Jfish123 已有 128K / 256K 配置 |
| 24GB | **`UD-IQ4_XS`** | 3090 FreeToken 198 tok/s；官方缓存 131–138 | 本仓库主力档位 |
| 32GB+ | `UD-Q4_K_XL` + MTP | 5090 llama.cpp 224 tok/s；Basalt 351–439 | 全专家可驻留 |
| 64GB+ 统一内存 | MLX 4-bit / `UD-Q6_K_XL` | M5 Max MLX 69–75 tok/s | Mac 路线 |
| 服务器卡 | NVFP4 / MXFP4 / BF16 | MI355X 494–673 tok/s；B200 172–195 | 见 BENCHMARKS 矩阵 |

## 2. Unsloth Dynamic v3.1 GGUF 全量对照

精度：GSM8K、MATH-500、CRUXEval-O、MMLU-Pro 共 300 题，thinking on，BF16 = 95.3%。
速度：llama-bench，单张 B200，`-fa on`、Engram 在 CPU，pp4096 = 预填充，tg128 = 解码（tok/s）。
Mean KLD / Top-1 是对 BF16 的统计；越小/越大越好。

| 量化 | Engram 表 | 下载体积 | 权重驻留 | 准确率 | Top-1 | KLD | pp4096 | tg128 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| UD-IQ1_S | IQ4_NL / 11.5 GB | 21.3 GB | 9.8 GB | 89.6% | 80.10% | 0.3008 | 6887 | 168.2 |
| UD-IQ1_M | IQ4_NL / 11.5 GB | 22.3 GB | 10.8 GB | 93.4% | 81.99% | 0.2458 | 6697 | 165.9 |
| UD-IQ2_XXS | IQ4_NL / 11.5 GB | 23.4 GB | 11.9 GB | 93.6% | 84.00% | 0.1935 | 6942 | 165.0 |
| UD-IQ2_XS | IQ4_NL / 11.5 GB | 24.5 GB | 13.0 GB | 93.8% | 85.42% | 0.1616 | 6647 | 162.4 |
| UD-IQ2_S | IQ4_NL / 11.5 GB | 25.5 GB | 14.0 GB | 94.7% | 86.80% | 0.1312 | 6431 | 157.3 |
| UD-IQ2_M | IQ4_NL / 11.5 GB | 26.6 GB | 15.1 GB | 94.3% | 88.00% | 0.1084 | 6511 | 156.9 |
| UD-Q2_K_XL | IQ4_NL / 11.5 GB | 27.7 GB | 16.2 GB | 94.8% | 88.98% | 0.0928 | 6588 | 159.0 |
| UD-IQ3_XXS | IQ4_NL / 11.5 GB | 28.7 GB | 17.2 GB | 94.8% | 89.96% | 0.0760 | 6881 | 163.1 |
| UD-IQ3_S | IQ4_NL / 11.5 GB | 29.8 GB | 18.3 GB | 94.7% | 90.66% | 0.0664 | 6561 | 168.0 |
| UD-Q3_K_XL | IQ4_NL / 11.5 GB | 30.9 GB | 19.4 GB | 94.0% | 91.39% | 0.0569 | 6606 | 170.6 |
| **UD-IQ4_XS** | IQ4_NL / 11.5 GB | 32.0 GB | **20.5 GB** | **95.2%** | 91.83% | 0.0532 | 6148 | 172.3 |
| UD-IQ4_NL | IQ4_NL / 11.5 GB | 33.1 GB | 21.6 GB | 95.0% | 92.34% | 0.0474 | 7075 | 171.8 |
| UD-Q4_K_S | IQ4_NL / 11.5 GB | 34.2 GB | 22.7 GB | 94.5% | 92.72% | 0.0429 | 6159 | 171.4 |
| UD-Q4_K_M | IQ4_NL / 11.5 GB | 35.2 GB | 23.7 GB | 94.4% | 93.20% | 0.0387 | 7450 | 169.7 |
| UD-Q4_K_XL | IQ4_NL / 11.5 GB | 36.2 GB | 24.7 GB | 95.0% | 93.20% | 0.0375 | 7533 | 167.3 |
| UD-Q5_K_S | Q5_1 / 15.4 GB | 41.3 GB | 25.9 GB | 95.3% | 93.78% | 0.0319 | 6503 | 168.7 |
| UD-Q5_K_M | Q5_1 / 15.4 GB | 42.4 GB | 27.0 GB | 95.2% | 94.00% | 0.0292 | 6849 | 169.1 |
| UD-Q5_K_XL | Q5_1 / 15.4 GB | 43.2 GB | 27.8 GB | 95.0% | 94.20% | 0.0278 | 6698 | 168.7 |
| UD-Q6_K | Q8_0 / 21.8 GB | 50.9 GB | 29.2 GB | 95.3% | 94.35% | 0.0259 | 6816 | 167.0 |
| UD-Q6_K_XL | Q8_0 / 21.8 GB | 52.2 GB | 30.5 GB | 94.9% | 94.52% | 0.0247 | 7119 | 167.9 |
| UD-Q8_K_XL | Q8_0 / 21.8 GB | 62.3 GB | 40.5 GB | 94.8% | 95.49% | 0.0171 | 7727 | 152.5 |

结论：**4-bit 是甜点**。UD-IQ4_XS 只差 BF16 0.1 个百分点；再往上加比特，主指标基本不动，只是 KLD/Top-1 好看一些。RULER 32K/64K/128K 长文检索里，UD-IQ3_XXS、UD-IQ4_XS、UD-Q4_K_XL、UD-Q8_K_XL 都是 1.000。

### 更多量化图表

同样来自 [Unsloth 官方指南](https://unsloth.ai/docs/models/qwen4)，版权归 Unsloth；关键四张已放在页面顶部，这里补充其余对比。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-accuracy-per-benchmark-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-accuracy-per-benchmark-vs-size.png">
  <img src="assets/qwen4-accuracy-per-benchmark-vs-size.png" alt="分基准准确率 vs 下载体积">
</picture>
*四个基准分别对比 BF16，4-bit 档已经非常接近。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-top1-vs-size-no-engram.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-top1-vs-size-no-engram.png">
  <img src="assets/qwen4-top1-vs-size-no-engram.png" alt="Top-1 一致率 vs 权重体积（Engram 不计入）">
</picture>
*Engram 放 SSD 后，Top-1 一致率对驻留权重的曲线。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-mlx-kld-vs-gguf-r2.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-mlx-kld-vs-gguf-r2.png">
  <img src="assets/qwen4-mlx-kld-vs-gguf-r2.png" alt="MLX 4-bit 与 GGUF 的 KLD 对比">
</picture>
*Unsloth MLX 4-bit 的 KLD 明显低于标准 MLX 4-bit 转换，且与部分 GGUF 档位相当。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-35b-a3b-official-benchmarks.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-35b-a3b-official-benchmarks.png">
  <img src="assets/qwen4-35b-a3b-official-benchmarks.png" alt="官方 Benchmark 对比">
</picture>
*Qwen 官方基准：Qwen4-35B-A3B 与 Qwen3.8-Flash-Next、Qwen3.8-27B、Inkling2 Mini 的对比。*

### 跨模型量化质量对比（新）

除了 Qwen4 自家各档，这里把四个能在本地跑的热门模型按「体积 × 质量」放到同一张图上，风格类似 Artificial Analysis。先说清楚**口径**：每条曲线来自单一发布方的单一评测协议，参考基线/语料/上下文都不同，**只比较曲线形状和拐点位置，不跨曲线比绝对高度**。

**交互式探索器**（离线可用，可切指标、开关曲线、悬停看每个点）：[quality-explorer.html](quality-explorer.html) · [数据源 data.json](assets/quality/data.json)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quality/quality-top1-vs-size-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/quality/quality-top1-vs-size.svg">
  <img src="assets/quality/quality-top1-vs-size.svg" alt="Top-1 一致率 vs 体积（跨模型）">
</picture>
*Top-1 一致率 vs 体积。虚线为同模型另一种量化方案；竖线是 24GB 显存上限。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quality/quality-kld-vs-size-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/quality/quality-kld-vs-size.svg">
  <img src="assets/quality/quality-kld-vs-size.svg" alt="Mean KLD vs 体积（跨模型）">
</picture>
*Mean KL 散度 vs 体积，越低越好。KLD 对罕见尖峰 token 敏感，建议曲线内比较。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quality/quality-qwen4-21tiers-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/quality/quality-qwen4-21tiers.svg">
  <img src="assets/quality/quality-qwen4-21tiers.svg" alt="Qwen4 全 21 档质量曲线">
</picture>
*Qwen4 全 21 档：Top-1 与 300 题准确率同图，BF16 = 95.3%。甜点在 IQ4_XS（20.5GB / 95.2%）。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quality/quality-retention-vs-size-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/quality/quality-retention-vs-size.svg">
  <img src="assets/quality/quality-retention-vs-size.svg" alt="基准分保持率 vs 体积">
</picture>
*基准分相对 BF16 的保持率——最接近 Artificial Analysis 的视图。只有少数发布方公布绝对分，点较稀疏；Inkling 行参考是 Q8_0 而非 BF16。*

关键读法：① 曲线由陡变平处 = 甜点档；② 24GB 竖线左侧才能整卡驻留；③ 同模型实线/虚线谁在上方，谁的量化方案更保真；④ 各发布方Top-1 天花板不同（Flash-Next 因 n-gram 表固定在 ≥4bit，Q8_0 也只有 94.1%），不可用高度直接排序。完整数据表与口径见 [QUALITY_COMPARISON.md](QUALITY_COMPARISON.md)。

### 同测试绝对分数矩阵（新）

上面的曲线按**体积**横比质量；这里换一个更严格的维度：**把评测锁定为同一测试集**，横轴是测试项、每条线是一个量化版本，直接看「谁在哪个测试上得分更高」。

- **离线交互探索器**：[`benchmark-matrix.html`](benchmark-matrix.html) —— 8 个面板切换，连线图 / 绝对分数表 / 相对基线表三视图，点图例开关曲线、悬停看原始分。
- **双语明细**：[`BENCHMARK_MATRIX.md`](BENCHMARK_MATRIX.md) —— 每面板两张表（原始分 + 相对基线 %）+ 明细图 + 全部口径警告。
- **8 个同协议面板**：27B/ISTA GSQ-RCO（7 项 × 8 档）、Flash-Next/ISTA（5×5）、Qwen4/Unsloth UD v3.1（4×22，含 BFCL 与视觉）、四模型原权重官方基准（12×4）、Inkling/QUASAR（6×4）、Inkling/LookAtMyQuant（2×6）、27B/KLX（3×6）、27B/300 任务 + Agentic 阶梯（2×11）——共 **66 个量化版本**。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-gsq-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/bench_matrix/bm-q27-gsq.svg">
  <img src="assets/bench_matrix/bm-q27-gsq.svg" alt="27B 各量化档在同组测试上的分数曲线">
</picture>
*Qwen3.8-27B / ISTA 面板：7 项测试同协议，GSQ IQ3_S（3.5bpw / 11.8GB）在 AIME25 与 LCB 上追平 BF16。*

> **口径边界**：没有任何发布方用同一套测试测过所有模型 × 所有量化档。面板内可严格横比，**面板间只比形状不比绝对高低**。连线图纵轴 = 相对基线 %（100 = 追平原模型），因此分 / PPL / Elo 不同量纲能同图。关键争议：ISTA 面板里 UD 行是 ISTA 复测，Unsloth 公开反驳其 AIME25 单次 100% 与 LCB 的 96K 上下文预算。

## 3. 速度：MTP 与 24GB 专家缓存

**24GB 显存下的专家缓存**（Unsloth Desktop，`--moe-cache-mib`，4-bit 解码 tok/s）：

| 显存 | 开缓存 | 不开缓存 |
| --- | ---: | ---: |
| 24 GB | **131–138**（约 2 倍） | 69–72 |
| 16 GB | 127 | 70 |
| 8 GB | 95 | 53 |

**MTP 投机解码**（UD-Q4_K_XL，greedy、thinking off，解码 tok/s；官方只给了 32GB 5090 数据，24GB 卡可按比例参考）：

| 设备 | 无 draft（code / prose） | n-max 1 | n-max 3 |
| --- | --- | ---: | ---: |
| RTX 5090 32GB | 174.9 / 168.6 | 224.0 / 205.3 | 221.2 / 174.9 |
| Mac M5 Max 128GB | 91.2 / 91.2 | 118.5 / 111.1 | 118.8 / 95.9 |

接受率：depth 1 ≈ 0.89，depth 2 ≈ 0.68，depth 3 ≈ 0.48–0.51。**depth 2 是推荐默认值**（`--spec-draft-n-max 2`），3/4 反而变慢。所有 GGUF 都内置 MTP 头，不需要单独 MTP 文件；头精度按量化档为 Q4_K/Q5_K/Q6_K/Q8_0/BF16（0.49–1.72 GB）。

### 按你的硬件找方案（2026-12-06 社区实测）

> 每行是一条**同机同配置**的实测路线：硬件 → 引擎 → 量化/精度 → 关键参数 → 结果。数字不可跨行直接比较，但可以按硬件对号入座后照参数复现；完整条件见 [BENCHMARKS 第 1 节](BENCHMARKS.md#1-矩阵总览)。

| 你的硬件 | 引擎 | 量化 / 精度 | 关键参数与方法 | 实测结果 | 适用 |
| --- | --- | --- | --- | --- | --- |
| 8–12GB + 32–60GB RAM | llama.cpp HIP | Q4_K_XL，q8_0 KV | `--n-cpu-moe 99`，MTP2，micro-batch 2048 | 24–31 tok/s，prefill 394（RX 7600 8GB） | 低端入门 |
| 12GB（笔记本） | Strata / llama.cpp | UD-IQ4_XS | Strata 专家缓存比 llama.cpp 的 `-ncmoe` 快 1.9–2.2× | 104 tok/s（4070 12GB，2014 Xeon） | 老卡复活 |
| 16GB + 32GB RAM | Strata fork | UD-IQ3_XXS，int8 KV | 128K ctx + MTP，suffix drafting | 中位 180.2 tok/s，MTP 接受 66.5% | coding agent |
| 16GB + 64GB RAM | llama.cpp | UD-Q4_K_XL + MTP | 256K ctx，q8 KV；MTP 在 12GB 卡上无收益 | 45 tok/s（Cline，代码库无幻觉） | 长上下文 |
| 24GB（3090/4090） | llama.cpp | **UD-IQ4_XS**，Q8 KV | `--moe-cache-mib`、`--load-mode none`、MTP depth 2 | 131–170 tok/s，专家缓存约 2× | 日常主力 |
| 24GB（4090D） | **Strata 0.2.27 q4_lite** | Balanced 22.64GB + PLE-Q4 | `--kv int8 --mtp on --context 32k`，专家驻留 ~97% | 132–143 对话，167.7 持续解码 | 要速度 |
| 24GB + 大内存 | **seppia** | UD-IQ4_XS + seal2 KV | `--embed-host --quant kv=seal2 --ctx 1048576` + DFlash2 | **1M 上下文 23.0 GiB**，needle 2/2 | 超长上下文 |
| 32GB（5090） | llama.cpp | UD-Q4_K_XL + MTP | depth 2，全专家驻留 | 224 code tok/s | 高质量 |
| 32GB（5090） | Strata 0.2.26 Ultra | `.strata` Ultra + Q8_0 PLE | 一条 `launch` 命令，int8 KV | 157/133 tok/s；比调优 llama.cpp 快 2.3–2.5× | 不想调参 |
| 32GB（5090） | Basalt | NVFP4 pack + MTP | 仅 Blackwell sm_120 | 351 对话 / 439 结构化 | 峰值吞吐 |
| 2× 3090 48GB | vLLM qwen4 镜像 | W4A16 INT4 + FP8 PLE + DFlash2 | TP2 + NVLink，MTP1 / DFlash2 k=7 | 163.8–329.4 tok/s，4 流 499–855 | 多卡高并发 |
| 36–64GB Mac | oMLX v0.8.5 | oQ4e + MTP | SSD n-gram offload，Lightning MTP | 127 @1K，峰值 149.5 @16K（M5 Max 36GB） | Mac 首选 |
| 16GB Mac mini M4 | llama.cpp | UD-IQ2_XXS | `-ot per_layer_token_embd=CPU`，16K ctx | 31 tok/s，prefill 335，20 次零错误 | Mac 下限 |

**调参三条铁律**：① 20B 的 Engram/PLE 表永远放内存或 SSD，别塞显存；② KV 精度按显存余量选，q4_0 有时比 q8_0 快（避免挤掉专家）；③ MTP 深度先用 2，专家一溢出到 CPU 就回落到 1。引擎分工：**prefill 密集型（RAG/长文读取）用 llama.cpp，decode 密集型（聊天/agent）用 Strata 或 DFlash2。**

## 4. Engram 表可换档（mix & match）

最后一个 GGUF 分片就是 Engram 表，`engram/` 目录里有其他精度的同名表，任意量化都能换：

| 表 | 大小 | 相对 BF16 RMSE | KLD（配 UD-Q4_K_XL） |
| --- | ---: | ---: | ---: |
| BF16 | 40.96 GB | 0 | 0.0319 |
| Q8_0 | 21.76 GB | 0.0053 | 0.0325 |
| Q5_1 | 15.36 GB | 0.0377 | 0.0321 |
| IQ4_NL | 11.52 GB | 0.0758 | 0.0334 |

换表能拿「精度换显存/内存」。新版 llama.cpp 用 `--ple` 指定表；旧版可用 `engram/set_split.py` 把表 stamped 成 2/2 分片。注意先移走原表分片。

## 5. 其他格式

- **MLX 4-bit**（`unsloth/Qwen4-35B-A3B-MLX-4bit`）：34.0 GB，纯文本，无视觉、无 MTP。M5 Max 128GB 实测 512 token 提示词：预填充 2711 tok/s、解码 75 tok/s、峰值 35.0 GB；4096 token 提示词：3977 / 69 tok/s、峰值 36.2 GB。KLD 0.0432，比标准 MLX 4-bit（0.3356）好很多。
- **Basalt / Strata**：**Strata 已从 0.2.26 起正式支持 Qwen4**（`qwen4-35b-a3b` family，CLI 0.1.74+，见下方速查），不再需要 PR。Basalt 仍只有未合并 PR [#1263](https://github.com/jesdga95/basalt/pull/1263)：16GB RTX 5060 Ti 实测 13.7 GiB 在卡 + 6.0 GiB 专家在内存，约 100–139 tok/s，且只支持 Blackwell（sm_120）。**24GB 最省事的路线仍是 GGUF + llama.cpp；追求解码速度可换 Strata。**

## 6. 24GB 还能跑的其他量化来源

除上面的 Unsloth 全系 GGUF，2026-12-04 又查到这些能塞进 24GB 的档位，按可靠度排序：

| 来源 | 档位 | 下载 / 驻留 | 24GB 可行性 | 备注 |
| --- | --- | --- | --- | --- |
| [ggml-org 官方 GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) | Q4_K_M | 36.0 GB / **驻留 21.9 GB** | 能，但 KV 余量比 UD-IQ4_XS 少 | imatrix 校准；KLD 0.1252、top-token 87.9%，明显差于 UD-IQ4_XS 的 0.0532 / 91.83%；MTP 是单独 sidecar |
| [Jfish123 Smart-16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) | UD-IQ2_XXS + IQ4_NL Engram | 权重 11.9 GB + 表 11.5 GB（表留盘/RAM） | 能，余量很大 | 实测 RTX 5080 16GB、128K 上下文、约 120 tok/s；但 2-bit，质量下降；本质是 Unsloth 权重 + 调好的参数 |
| [Jfish123 256K-16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF) | UD-IQ1_M + IQ4_NL Engram | 权重 10.8 GB + 表 11.5 GB | 能，余量很大 | 实测 16GB 卡 262K 上下文、约 89 tok/s、预填充约 3900 tok/s；1-bit 档，只适合要超长上下文 |
| 社区单文件 GGUF（[Heretic](https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF)、Uncensored 等） | IQ2_M / IQ3_M | 22.4–25.8 GB 单文件 | 22GB 档勉强，25GB 档不行 | 未做 Engram 拆分，KV 余量小；属于衍生权重，来源/质量自担 |
| [Basalt NVFP4 pack](https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt) | NVFP4 + 专家在 RAM | pack 42.2 GB，16GB 卡实测 13.7 GiB 驻留 | 5090 Laptop（Blackwell）理论可行，但要未合并 PR | 需 Basalt `qwen4-35b` 分支 + CUDA 13；16GB RTX 5060 Ti 实测 100–139 tok/s，24GB 应更宽松 |

结论：
- 想“能跑且质量最好”：仍是 **UD-IQ4_XS**。
- 想用“官方 GGUF、不要 Unsloth 双文件”：**ggml-org Q4_K_M** 可跑，但质量指标明显差一档，24GB 上 KV 余量也小。
- 想直接抄“超长上下文 / 16GB 配置”：Jfish123 两个仓是实测配置，代价是 1–2 bit。
- 截至今天没找到 ISTA-DASLab 的 Qwen4 量化；Ollama 虽已 Day-0 适配，但没查到公开的体积/速度表。

## 7. 24GB 启动示例（llama.cpp）

Qwen4 支持进入 llama.cpp 主线自 [#33626](https://github.com/ggml-org/llama.cpp/pull/33626) 起，请编译最新 master。

```bash
# 思考模式（写代码 / Agent 推荐）
./llama.cpp/build/bin/llama-server \
  -hf unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS \
  -ngl 999 -fa on --jinja -c 32768 \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --spec-type draft-mtp --spec-draft-n-max 2 \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0
```

```bash
# 非思考模式
./llama.cpp/build/bin/llama-server \
  -hf unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS \
  -ngl 999 -fa on --jinja -c 32768 \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --reasoning off \
  --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5
```

一键脚本：[`run-24gb.sh`](run-24gb.sh) / [`run-24gb.ps1`](run-24gb.ps1)，参数可用环境变量覆盖。实测请按 [`benchmarks/README.md`](benchmarks/README.md) 的表格追加一行。

坑位提醒：
- 关思考要用顶层 `reasoning_effort` 或启动参数 `--reasoning off`，不要放进 `chat_template_kwargs`，会 500。
- 专家溢出到内存时把 `--spec-draft-n-max` 从 2 改回 1。
- 多轮 Agent 保持默认 high 思考档，low 单轮快但容易返工，总耗时更长。
- 长视频把 `video_preprocessor_config.json` 的 `longest_edge` 调到 469762048（约 224K 视频 token）；不需要识图可加 `--no-mmproj` 省显存。

## 8. 常见问题 / FAQ

**Q：`UD-IQ4_XS` 和 `UD-Q4_K_XL` 在 24GB 上选哪个？**
A：选 `UD-IQ4_XS`。它驻留 20.5 GB，能留约 3 GB 给 KV Cache 和视觉编码器；`UD-Q4_K_XL` 驻留 24.7 GB，已经超了，会挤压上下文。

**Q：传了 `{"chat_template_kwargs":{"reasoning_effort":"off"}}` 后 HTTP 500？**
A：这是嵌套字段冲突。改用顶层 `{"reasoning_effort":"off"}`，或启动参数 `--reasoning off`。

**Q：`verify: needs the profile-filled VRAM expert tier` / `no expert profile for qwen4exp-40x256` 是显存不够吗？**
A：不是。这是缺 expert profile，报错文案有误导性。Basalt 用 `--expert-profile` 指定 profile 文件即可（见 Basalt [issue #1264](https://github.com/jesdga95/basalt/issues/1264)）。

**Q：`fused_gr_read_multi: invalid arguments` 导致引擎退出？**
A：Qwen4 的 2048 宽非 Flash 形状，batch window 超过 8 行会触发。临时用 `--max-running 1`，等 Basalt PR #1262 / #1263 合并。

**Q：专家溢出到内存后 MTP 反而变慢？**
A：把 `--spec-draft-n-max` 从 2 改回 1；depth 3/4 更慢，官方实测 depth 2 是甜点。

**Q：24GB 能跑满 1M 上下文吗？**
A：GGUF 路线要把 Engram 放 SSD 并用 int8 KV，能否跑满取决于 RAM 和 SSD。官方 1M 数据是在 128GB 内存或多卡上测的；16GB 单卡的实测配置见 Jfish123 的 128K / 256K 仓。

**Q：RTX 3090 / 4090 能用 Basalt 吗？**
A：不能。Basalt 只支持 Blackwell（sm_120，RTX 50 系）；3090 / 4090 请走 llama.cpp 或 Strata。

## 9. 更新记录 / Changelog

- 2026-12-04：初版。收录 Unsloth 21 档全量表、24GB 选档、MTP / Engram 说明、其他 24GB 量化来源、8 张 Unsloth 官方图表；仓库改名并加上中英切换、SEO 描述 / Topics / 别名表 / FAQ、基准记录模板与一键脚本。
- 2026-12-04：改版为「量化 × 硬件 × 引擎」综合实测库；新增 [BENCHMARKS.md](BENCHMARKS.md) / [BENCHMARKS.en.md](BENCHMARKS.en.md)，收录 RTX 3090 / 5090 / 5060 Ti、V100、Mac M5、MI355X、B200 上 llama.cpp / Basalt / Strata / FreeToken / TokenSpeed / SGLang / vLLM 的公开实测；仓库更名为 `Qwen4-35B-A3B-Benchmarks`。
- 2026-12-04：加入作者自测 RTX 5090 Laptop 24GB（llama.cpp b12973 + UD-IQ4_XS + MTP depth 1）：预填充 3,391–4,033 tok/s、解码最高 157.3 tok/s、MTP +22.5%、显存 20,960/24,463 MiB；含 8 张明暗自适应图表与原始数据链接。
- 2026-12-06：跨源补入 13 条实测（矩阵 18 → 31 行），新增 Strata 正式支持（0.2.26+）、seppia 单卡 1M 上下文、2×3090 三引擎横评、2014 Xeon 老卡对照、oMLX / LM Studio / RX 7600 等个人实测；新增「按你的硬件找方案」速查表，并修正 Strata 已从 PR 转为正式发布的过时结论。
- 2026-12-06：新增跨模型量化质量对比——Qwen4-35B-A3B / Qwen3.8-27B / Inkling-2-Mini / Qwen3.8-Flash-Next 的 Top-1 / KLD / 基准保持率曲线（Artificial Analysis 风格），含 4 张明暗自适应 SVG、离线交互探索器 `quality-explorer.html` 与双语 `QUALITY_COMPARISON.md`；明确跨发布方口径不可直接比较。
- 2026-12-06：新增「同测试绝对分数矩阵」——8 个同协议面板 / 66 个量化版本，横轴测试项、每版本一条连线；含离线交互探索器 `benchmark-matrix.html`、双语 `BENCHMARK_MATRIX.md`、16 张明暗 SVG。数据源含 ISTA GSQ-RCO 官方三项推理基准绝对分、Qwen4 官方四模型基准、KLX / LAMQ 个人仓库配对评测；逐条标注口径与争议。
- 2026-12-06：新增 [选型对决器 decision.html](decision.html)——把"选哪个模型 / 量化档"变成可拍板结论：结论卡片置顶（为什么 24GB 选 Qwen4 Q4 而非 27B / Inkling / Flash-Next）、全景散点图（体积 × 估算可比分，24GB 竖线）、任意两档对决台与不等式判定。方法为 Qwen 官方 12 项同尺子基准 × 各家保真度，跨评测集方向性估算；数据源 `assets/decision/data.json`。

## 10. 数据来源

- 项目文档：[项目总结](PROJECT_SUMMARY.md) · [AI 交接文档](HANDOFF.md)
- [Unsloth: Qwen4-35B-A3B 运行指南](https://unsloth.ai/docs/models/qwen4)（量化表、速度、MTP、Engram 换档、24GB 建议）
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)（官方 Q4_K_M / Q6_K / Q8_0 与 KLD 数据）
- [Jfish123 16GB 配置](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) / [256K 配置](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF)（实测启动参数）
- [sfumato-ai/seppia](https://github.com/sfumato-ai/seppia)（C++ 裸引擎，单张 24GiB 卡 1M 上下文）· [tonyd2wild](https://github.com/tonyd2wild/Qwen4-35B-A3B-RTX3090)（W4A16 + DFlash2）
- [llamaperf Qwen4 模型页](https://llamaperf.com/model/qwen4) · [Mykola Aleksandrov 5090 引擎横评](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4) · [2014 Xeon Strata vs llama.cpp](https://wpnews.pro/news/qwen4-on-a-2014-xeon-reaches-104-tokens-per-second-strata-against-llama-cpp)
- 质量对比数据源：[AtomicChat 27B](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF) · [Bartowski+SINQ 27B](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ) · [QUASAR-QAT Inkling-2-Mini](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) · [AtomicChat Inkling-2-Mini](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF) · [Unsloth Flash-Next D3.1](https://www.unsloth.ai/docs/zh/ji-chu/dynamic-3.0-ggufs) · [ISTA GSQ-RCO](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- 同测试分数矩阵数据源：[ISTA 27B GSQ-RCO](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) · [ISTA Flash-Next GSQ-RCO](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) · [Unsloth 对 ISTA 的反驳](https://unsloth.ai/docs/models/qwen3.8.md) · [KLX 27B（个人仓库）](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) · [LAMQ Inkling 5.4GB（个人仓库）](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) · [27B 300 任务 + Agentic 评测](https://vramcalculator.com/qwen-3-8-27b-quantization) · [GSQ-RCO 完整表格转载](https://eogee.com/article/226)
- 骨架/引擎状态：Strata 0.2.26+ 已正式支持；Basalt 仍是 [PR #1263](https://github.com/jesdga95/basalt/pull/1263)

> 数据核对时间：2026-12-04，2026-12-06 增补。引擎和量化档更新很快，引用数字请以链接原文为准。⚠️ 峰值（短提示 + 块扩散草稿）不等于常规解码速度。
