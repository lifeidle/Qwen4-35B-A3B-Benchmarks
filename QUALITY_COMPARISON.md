# 跨模型量化质量对比

> 数据核对：2026-12-06 · 交互式探索器见 [quality-explorer.html](quality-explorer.html) · 机器可读数据见 [assets/quality/data.json](assets/quality/data.json)

## 为什么需要这张图

同一个模型有 2-bit 到 8-bit 二十多个量化档，不同组织（Unsloth、AtomicChat、ISTA-DASLab、Bartowski+SINQ、QUASAR-QAT）又各有自己的量化配方。用户真正想知道的是：**在我的显存约束下，哪个模型的哪个量化档，能在速度和质量之间给出最好的平衡。**

这张图把四个能在本地跑的热门模型按「体积 × 质量」画在一起，风格类似 Artificial Analysis。横轴是体积（对数刻度），24GB 竖线标出主流消费显卡的显存上限。

## ⚠️ 口径警告（务必先读）

1. Top-1 与 KLD 的参考基线、语料、上下文窗口在每个发布方都不同：Unsloth 用 11 套评测混合，AtomicChat 用 held-out 内部文档，SINQ 用 Wikitext-2 64K。跨曲线只能看形状（拐点位置），不能比绝对高低。
2. Flash-Next 的 n-gram 表（51.2B 参数）固定在 >=4bit，即使 Q8_0 的 Top-1 恢复率也只有 94.1%，与 27B 的 98.9% 不是同一标尺。
3. benchmark_retention 只有少数发布方给出绝对基准分，数据点稀疏；Inkling 行的参考是 Q8_0 而非 BF16，已单独标注。
4. Qwen4-35B-A3B 截至 2026-12-06 只有 Unsloth UD v3.1 与 AtomicChat（编辑版）有成表质量数据，GSQ-RCO/AP/SINQ/Bartowski 尚未发布。
5. 质量保持率 100% 以上的点（Flash-Next IQ3_S）属于基准方差，应理解为追平而非超过 BF16。

**一句话**：跨曲线比较看**形状与拐点**，同曲线内比较看**绝对数值**。想严谨对比两个量化方案，优先看"同尺寸对决"（AP vs Unsloth、SINQ vs Bartowski、Gyro vs ISTA/Unsloth），这类设计有配对置信区间。

## 图 1：Top-1 一致率 vs 体积

每条曲线单一发布方、单一协议。纵轴是"与参考模型（多为 BF16）逐 token 首选一致的概率"。

![Top-1 vs 体积](assets/quality/quality-top1-vs-size.svg)

**拐点读法**：曲线从陡降变平缓处就是甜点。Qwen4 在 20.5GB / IQ4_XS 处 Top-1 达 91.83%，之后每加几 GB 只换零点几个百分点。

## 图 2：Mean KLD vs 体积

KL 散度越低越接近参考分布。注意不同发布方的 KLD 语料与窗口不同（512 / 2K / 32K / 64K），同档位可差 3–5 倍。

![KLD vs 体积](assets/quality/quality-kld-vs-size.svg)

## 图 3：Qwen4 全 21 档

同一次 B200 llama-bench 运行，口径完全一致，这是四张图里唯一可以放心比较绝对数值的。

![Qwen4 21 档](assets/quality/quality-qwen4-21tiers.svg)

BF16 准确率 95.3%。UD-IQ4_XS 用 20.5GB 驻留权重拿到 95.2%，落在 ±1 点噪声带内；UD-Q5_K_S（25.9GB）甚至记录到 95.3%，但已超出 24GB 卡。

## 图 4：基准分保持率 vs 体积

最接近 Artificial Analysis 的"智能指数"视图：把体积对"能力保留百分比"画出来。但只有少数发布方公布绝对基准分，点很稀疏；Inkling 行的参考是 Q8_0 而非 BF16。

![保持率 vs 体积](assets/quality/quality-retention-vs-size.svg)

## 各模型数据来源明细

#### Qwen4-35B-A3B / Unsloth UD v3.1

- 协议：B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on
- 体积口径：resident weights (engram 11.5GB on SSD, not counted)
- 来源：[unsloth.ai](https://unsloth.ai/docs/models/qwen4)
| 量化 | 体积 GB | Top-1 % | KLD ↓ | 准确率 % |
|---:|---:|---:|---:|---:|
| IQ1_S | 9.8 | 80.1 | 0.3008 | 89.6 |
| IQ1_M | 10.8 | 81.99 | 0.2458 | 93.4 |
| IQ2_XXS | 11.9 | 84 | 0.1935 | 93.6 |
| IQ2_XS | 13 | 85.42 | 0.1616 | 93.8 |
| IQ2_S | 14 | 86.8 | 0.1312 | 94.7 |
| IQ2_M | 15.1 | 88 | 0.1084 | 94.3 |
| Q2_K_XL | 16.2 | 88.98 | 0.0928 | 94.8 |
| IQ3_XXS | 17.2 | 89.96 | 0.076 | 94.8 |
| IQ3_S | 18.3 | 90.66 | 0.0664 | 94.7 |
| Q3_K_XL | 19.4 | 91.39 | 0.0569 | 94 |
| IQ4_XS | 20.5 | 91.83 | 0.0532 | 95.2 |
| IQ4_NL | 21.6 | 92.34 | 0.0474 | 95 |
| Q4_K_S | 22.7 | 92.72 | 0.0429 | 94.5 |
| Q4_K_M | 23.7 | 93.2 | 0.0387 | 94.4 |
| Q4_K_XL | 24.7 | 93.2 | 0.0375 | 95 |
| Q5_K_S | 25.9 | 93.78 | 0.0319 | 95.3 |
| Q5_K_M | 27 | 94 | 0.0292 | 95.2 |
| Q5_K_XL | 27.8 | 94.2 | 0.0278 | 95 |
| Q6_K | 29.2 | 94.35 | 0.0259 | 95.3 |
| Q6_K_XL | 30.5 | 94.52 | 0.0247 | 94.9 |
| Q8_K_XL | 40.5 | 95.49 | 0.0171 | 94.8 |
#### Qwen3.8-27B / AtomicChat AD

- 协议：H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ2_XXS | 9 | 79.44 | 0.2566 |
| IQ2_S | 11.1 | 87.18 | 0.0983 |
| IQ3_XXS | 12.1 | 89.13 | 0.0697 |
| IQ3_S | 13.8 | 92.41 | 0.0325 |
| IQ4_XS | 16.5 | 95.39 | 0.0125 |
| Q4_K_M | 17.1 | 95.59 | 0.0113 |
| Q5/Q4 | 18.6 | 96.43 | 0.0073 |
| Q5_K_M | 20.2 | 97.34 | 0.0042 |
| Q6_K | 25 | 98.67 | 0.0011 |
| Q8_0 | 28.9 | 98.92 | 0.0006 |

#### Qwen3.8-27B / Bartowski + SINQ

- 协议：Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ2_XXS | 8.89 | 79.73 | 0.2927 |
| IQ2_XS | 9.09 | 81.24 | 0.2589 |
| IQ2_S | 9.69 | 82.54 | 0.2228 |
| IQ2_M | 10.53 | 84.95 | 0.1848 |
| Q2_K | 10.83 | 84.84 | 0.1724 |
| IQ3_XXS | 12.33 | 89.42 | 0.0886 |
| Q3_K_S | 12.75 | 90.21 | 0.0819 |
| Q3_K_M | 13.41 | 91.01 | 0.0699 |
| Q3_K_L | 14.13 | 91.88 | 0.0581 |
| IQ4_XS | 15.48 | 94.92 | 0.0295 |
| Q4_K_M | 17.44 | — | 0.0139 |
| Q6_K | 23.86 | — | 0.003 |
#### Inkling-2-Mini / AtomicChat AD

- 协议：H100, self BF16 reference, 4096-token neutral windows
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ1_S | 6.88 | 79.5 | 0.278 |
| IQ1_M | 7.26 | 81.1 | 0.236 |
| IQ2_M | 8.67 | 85.7 | 0.13 |
| IQ3_S | 13.34 | 94.2 | 0.0205 |
| IQ4_XS | 15 | 95.8 | 0.0101 |
| Q4_K | 16.53 | 96.3 | 0.008 |
| Q5_K | 19.07 | 97.1 | 0.0052 |
| Q6_K | 23.79 | 97.6 | 0.0037 |
| Q8_0 | 27.74 | 97.7 | 0.0033 |

#### Inkling-2-Mini / QUASAR-QAT

- 协议：A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ3_XXS | 11.66 | — | 0.0271 |
| Q3_K_M | 13.63 | — | 0.0159 |
| IQ4_XS | 15.68 | — | 0.0095 |
| Q8_0 | 27.82 | — | 0.0033 |
#### Qwen3.8-Flash-Next / Unsloth D3.1

- 协议：BF16 full 355GB reference; mean KLD over 10 quants; Top-1 recovery rate (n-gram table fixed >=4bit)
- 体积口径：total size incl. n-gram shard
- 来源：[www.unsloth.ai](https://www.unsloth.ai/docs/zh/ji-chu/dynamic-3.0-ggufs)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ1_S | 72.5 | 77.33 | 0.3961 |
| IQ1_M | 74.5 | 79.69 | 0.3147 |
| Q2_K_XL | 78.9 | 82.72 | 0.2246 |
| IQ3_XXS | 82 | 85.41 | 0.1651 |
| Q3_K_XL | 90 | 88.32 | 0.1065 |
| IQ4_XS | 93.7 | 89.55 | 0.0836 |
| Q4_K_XL | 111.3 | 92.26 | 0.0469 |
| Q5_K_XL | 158.3 | 93.68 | 0.0304 |
| Q6_K_XL | 169.2 | 94.09 | 0.0271 |
| Q8_0 | 188.2 | 94.12 | 0.0266 |

#### Qwen3.8-Flash-Next / ISTA GSQ-RCO

- 协议：BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12
- 体积口径：total download incl. n-gram shard
- 来源：[huggingface.co](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| 量化 | bpw | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|---:|
| Q2_0 | 66.4 | 2.4 | — | 0.4244 |
| IQ2_XS | 68 | 2.5 | — | 0.3413 |
| IQ3_XXS | 75.8 | 3 | — | 0.2401 |
| IQ3_S | 83.6 | 3.5 | — | 0.1447 |

## 基准分保持率明细


#### Qwen3.8-27B / ISTA GSQ-RCO

- 协议：BF16 reference (GPQA 89.9 / LCB 85.7 / AIME25 100.0); mean of 3-task retention
- 来源：[链接](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| 2.16bpw | 7.27 | 75.2 |
| 2.49bpw | 8.37 | 90.8 |
| 2.75bpw | 9.26 | 93.9 |

#### Flash-Next / ISTA GSQ-RCO

- 协议：BF16 task mean 93.12; retention = task mean / BF16
- 来源：[链接](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| Q2_0 2.40bpw | 66.4 | 95.7 |
| IQ2_XS 2.50bpw | 68 | 95.7 |
| IQ3_XXS 3.00bpw | 75.8 | 99.4 |
| IQ3_S 3.50bpw | 83.6 | 100.2 |

#### Inkling-2-Mini / QUASAR-QAT

- 协议：vs Q8_0 (not BF16) on 6 benchmarks; mean of 6-task ratio
- 来源：[链接](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| IQ3_XXS | 11.66 | 99.1 |
| Q3_K_M | 13.63 | 99.5 |
| IQ4_XS | 15.68 | 99.6 |

## 按硬件选量化（结合速度与质量）

| 显存 | 推荐模型 + 量化 | 质量依据 | 说明 |
| --- | --- | --- | --- |
| 8–12 GB | Inkling-2-Mini IQ2_M / Qwen3.8-27B IQ2_XXS | Inkling Top-1 85.7%；27B 79.4% | MoE 小模型在这个档位明显优于 27B dense |
| 16 GB | Inkling-2-Mini IQ4_XS；Qwen3.8-27B IQ4_XS | Top-1 95.8% / 95.4% | 4-bit 是两者共同甜点 |
| 24 GB | **Qwen4 UD-IQ4_XS**（20.5GB 驻留） | 准确率 95.2%（BF16 95.3%） | 唯一能整卡驻留且保留近满精度的 Qwen4 档 |
| 32 GB | Qwen4 UD-Q4_K_XL；Qwen3.8-27B Q6_K | Top-1 93.2% / 98.7% | 可给 KV cache 留更多余量 |
| 64 GB+ | Flash-Next GSQ-RCO IQ3_S | 任务均分 93.26≈BF16 93.12 | 大模型只有在 3.5bpw 才追平原版 |

> 质量数据只回答"和原版有多像"，不回答"生成有多快"。速度见 [BENCHMARKS.md](BENCHMARKS.md)；把两者结合的选择见 [README 第 1 节](README.md#1-先说-24gb-怎么选)。
