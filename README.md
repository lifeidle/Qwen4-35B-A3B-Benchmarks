# Qwen4-35B-A3B 实测矩阵：量化 × 硬件 × 引擎

![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue?style=flat-square) ![Stars](https://img.shields.io/github/stars/lifeidle/Qwen4-35B-A3B-Benchmarks?style=flat-square) ![Last commit](https://img.shields.io/github/last-commit/lifeidle/Qwen4-35B-A3B-Benchmarks?style=flat-square) ![18 data rows](https://img.shields.io/badge/18-data%20rows-blue?style=flat-square) ![9 engines](https://img.shields.io/badge/9-engines-purple?style=flat-square) ![9 charts](https://img.shields.io/badge/9-charts-orange?style=flat-square) ![21 quants](https://img.shields.io/badge/21-quants-green?style=flat-square)

[English](README.en.md) · 简体中文

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" alt="Qwen4-35B-A3B benchmark matrix overview">
</picture>

**关键词 / Keywords:** Qwen4-35B-A3B benchmark, quantization matrix, speed and quality comparison, GGUF, Unsloth, llama.cpp, Basalt, Strata, vLLM, SGLang, TokenSpeed, FreeToken, RTX 3090, RTX 5090, RTX 5060 Ti, V100, Mac M5, MI355X, B200, MTP, Engram, 千问4 量化 速度 对比.

> 本仓库只做一件事：把公开来源里 Qwen4-35B-A3B 的「量化档 × 硬件 × 推理引擎」实测，整理成一张能直接查的表。图表均提供**明暗两套**，跟随系统主题自动切换。

## 一眼看懂

| 你想知道 | 直接看这里 | 结论 |
| --- | --- | --- |
| 24GB 卡选哪个量化？ | [第 1 节](#1-先说-24gb-怎么选) | `UD-IQ4_XS`：驻留 20.5 GB，准确率 95.2% |
| 同一张卡哪个引擎最快？ | [速度排行榜](#速度排行榜) | 3090 上 FreeToken fused 198.0 vs llama.cpp 109.6 tok/s |
| 量化掉多少质量？ | [关键图表](#关键图表量化损失一览) | 4-bit 已在 BF16 ±1 点噪声带内 |
| 全量数据在哪？ | [BENCHMARKS.md](BENCHMARKS.md) | 18 行、9 引擎、7 类硬件，逐条附来源 |
| 我的配置能不能跑？ | [硬件档位表](#硬件档位速查) | 8GB / 16GB / 24GB / 32GB+ 都有实测 |

## 快速导航

| 章节 | 内容 |
| --- | --- |
| [1. 24GB 怎么选](#1-先说-24gb-怎么选) | 选档、显存预算、启动参数 |
| [2. Unsloth 21 档全量表](#2-unsloth-dynamic-v31-gguf-全量对照) | 体积 / 驻留 / 准确率 / KLD / 速度 |
| [3. 速度与 MTP](#3-速度mtp-与-24gb-专家缓存) | 专家缓存、投机解码、深度选择 |
| [4. Engram 换档](#4-engram-表可换档mix--match) | SSD vs 内存，质量换显存 |
| [5–6. 其他格式与量化来源](#5-其他格式) | ggml-org、Jfish123、Basalt NVFP4 |
| [7. 一键脚本](#7-24gb-启动示例llamacpp) | `run-24gb.sh` / `run-24gb.ps1` |
| [8. FAQ](#8-常见问题--faq) | 报错原文与排查 |
| [BENCHMARKS.md](BENCHMARKS.md) | 完整跨硬件 / 跨引擎矩阵 |

### 速度排行榜

> 各来源的提示词、KV 精度、批处理不同，**不是同一基准**，只用于快速感受量级；严格对比请看 [BENCHMARKS.md](BENCHMARKS.md)。

| 排名 | 硬件 | 引擎 | 量化 | 解码 tok/s | 条件 |
| ---: | --- | --- | --- | ---: | --- |
| 1 | MI355X | TokenSpeed | MXFP4 | 673 / user | c1，GSM8K 94.5% |
| 2 | MI355X | SGLang | BF16 + EAGLE | 494.3（c1） | ISL 8192 / OSL 1024 |
| 3 | RTX 5090 32GB | Basalt | NVFP4 + MTP | 439 结构化 | 262K 上下文 |
| 4 | RTX 5090 32GB | Basalt | NVFP4 + MTP | 351 对话 | 262K 上下文 |
| 5 | RTX 5090 32GB | llama.cpp | UD-Q4_K_XL + MTP | 224.0 code | 32GB 卡，depth 2 |
| 6 | RTX 3090 24GB | FreeToken | UD-IQ4_XS + Q8_0 MTP | 198.0 fused | 57K 上下文 |
| 7 | B200 | llama.cpp | UD-IQ4_XS | 172.3 | tg128，engram 在 CPU |
| 8 | 3× V100 16GB | Strata | UD-Q4_K_M | 104.3 | q4_lite，32K |

## TL;DR

- **本仓库收集公开实测**：不同量化、不同硬件、不同推理引擎下 Qwen4-35B-A3B 的速度与质量，完整矩阵见 **[BENCHMARKS.md](BENCHMARKS.md)**（[English](BENCHMARKS.en.md)）。
- 24GB 消费卡仍推荐 `UD-IQ4_XS`（驻留 20.5 GB、准确率 95.2%、开缓存 131–138 tok/s）；但这里同时给出 3090 / 5090 / 5060 Ti / V100 / M5 / MI355X / B200 的数字。
- 速度差异很大：3090 上 llama.cpp 基线 109.6 tok/s、FreeToken fused 198.0；5090 上 Basalt NVFP4 对话 351；MI355X TokenSpeed 673 tok/s/user。

### 实测矩阵速览

| 硬件 | 引擎 | 量化 | 解码 tok/s | 质量 | 来源 |
| --- | --- | --- | ---: | --- | --- |
| RTX 3090 24GB | llama.cpp / FreeToken | UD-IQ4_XS | 109.6 → 198.0（fused） | 96/96 greedy 一致 | [repo](https://github.com/UnsignedChad/qwen4-freetoken-mtp) |
| RTX 5090 32GB | Basalt | NVFP4 + MTP | 351 对话 | KLD 0.0196–0.0230 | [PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| RTX 5060 Ti 16GB | Basalt | NVFP4 + MTP | 104 对话 | 专家命中 99.5% | [PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| 3× V100 16GB | Strata | UD-Q4_K_M | 100.6–104.3 | 1M needle 召回正确 | [PR #7774](https://github.com/Niko1221/Strata/pull/7774) |
| Mac M5 Ultra 96GB | Strata Metal | UD-IQ4_XS | ~150，MTP 后 147–230 | 200K 召回正确 | [PR 评论](https://github.com/Niko1221/Strata/pull/7774#issuecomment-7400735313) |
| MI355X | TokenSpeed | MXFP4 | 673 / user | GSM8K 94.5% | [PR #4173](https://github.com/lightseekorg/tokenspeed/pull/4173) |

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
- **Basalt / Strata**：两个引擎目前 main 分支都还没正式收录 Qwen4，只有 2026-12-04 当天新开、未合并的 PR（Strata [#7774](https://github.com/Niko1221/Strata/pull/7774)，Basalt [#1263](https://github.com/jesdga95/basalt/pull/1263)）。Basalt PR 实测 16GB RTX 5060 Ti 可跑（13.7 GiB 在卡 + 6.0 GiB 专家在内存，约 100–139 tok/s），但 Basalt 只支持 Blackwell；Strata PR 实测 1–3 张 V100 16GB。**24GB 当前最省事的路线仍是 GGUF + llama.cpp。**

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

## 10. 数据来源

- [Unsloth: Qwen4-35B-A3B 运行指南](https://unsloth.ai/docs/models/qwen4)（量化表、速度、MTP、Engram 换档、24GB 建议）
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)（官方 Q4_K_M / Q6_K / Q8_0 与 KLD 数据）
- [Jfish123 16GB 配置](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) / [256K 配置](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF)（实测启动参数）
- 骨架/引擎状态：见上面 Strata / Basalt 的 PR 链接

> 数据核对时间：2026-12-04（模型发布次日）。引擎和量化档更新很快，引用数字请以链接原文为准。
