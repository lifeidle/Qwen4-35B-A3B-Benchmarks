# Cross-model quantization quality comparison

> Data checked: 2026-12-06 · Interactive explorer: [quality-explorer.html](quality-explorer.html) · Machine-readable data: [assets/quality/data.json](assets/quality/data.json)

## Why this chart

A single model ships 20+ quant tiers from 2-bit to 8-bit, and different publishers (Unsloth, AtomicChat, ISTA-DASLab, Bartowski+SINQ, QUASAR-QAT) each have their own quant recipe. What users actually want: **under my VRAM budget, which model's which quant gives the best speed/quality balance.**

This chart places four locally-runnable popular models on the same "size × quality" plot, Artificial-Analysis-style. X is size (log scale), and the 24GB line marks the mainstream consumer GPU ceiling.

## ⚠️ Read this caveat first

1. Top-1 与 KLD 的参考基线、语料、上下文窗口在每个发布方都不同：Unsloth 用 11 套评测混合，AtomicChat 用 held-out 内部文档，SINQ 用 Wikitext-2 64K。跨曲线只能看形状（拐点位置），不能比绝对高低。
2. Flash-Next 的 n-gram 表（51.2B 参数）固定在 >=4bit，即使 Q8_0 的 Top-1 恢复率也只有 94.1%，与 27B 的 98.9% 不是同一标尺。
3. benchmark_retention 只有少数发布方给出绝对基准分，数据点稀疏；Inkling 行的参考是 Q8_0 而非 BF16，已单独标注。
4. Qwen4-35B-A3B 截至 2026-12-06 只有 Unsloth UD v3.1 与 AtomicChat（编辑版）有成表质量数据，GSQ-RCO/AP/SINQ/Bartowski 尚未发布。
5. 质量保持率 100% 以上的点（Flash-Next IQ3_S）属于基准方差，应理解为追平而非超过 BF16。

**In short**: compare **shape and knee** across curves, **absolute values** within a curve. For a rigorous two-recipe comparison, look for "identical-bytes showdowns" (AP vs Unsloth, SINQ vs Bartowski, Gyro vs ISTA/Unsloth) which carry paired confidence intervals.

## Chart 1: Top-1 agreement vs size

One curve = one publisher, one protocol. Y is the probability the quantized model picks the same next token as the reference (usually BF16).

![Top-1 vs size](assets/quality/quality-top1-vs-size.svg)

**Reading the knee**: where the curve shifts from steep to flat is the sweet spot. Qwen4 hits 91.83% Top-1 at 20.5GB / IQ4_XS; each additional few GB buys only a fraction of a point.

## Chart 2: Mean KLD vs size

Lower KL divergence is closer to the reference. But each publisher uses a different corpus and window (512 / 2K / 32K / 64K), so the same tier can differ 3–5x.

![KLD vs size](assets/quality/quality-kld-vs-size.svg)

## Chart 3: All 21 Qwen4 tiers

One B200 llama-bench run, identical protocol — the only chart here where absolute values can be compared safely.

![Qwen4 21 tiers](assets/quality/quality-qwen4-21tiers.svg)

BF16 accuracy is 95.3%. UD-IQ4_XS reaches 95.2% with 20.5GB resident weights, inside the ±1-point noise band; UD-Q5_K_S (25.9GB) even records 95.3%, but no longer fits a 24GB card.

## Chart 4: Benchmark retention vs size

The closest view to Artificial Analysis' "intelligence index": size vs capability retained. Few publishers report absolute scores, so points are sparse; the Inkling row uses Q8_0 rather than BF16.

![Retention vs size](assets/quality/quality-retention-vs-size.svg)

## Per-model data sources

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

## Benchmark retention detail

#### Qwen3.8-27B / ISTA GSQ-RCO

- Protocol: BF16 reference (GPQA 89.9 / LCB 85.7 / AIME25 100.0); mean of 3-task retention
- Source: [link](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| 2.16bpw | 7.27 | 75.2 |
| 2.49bpw | 8.37 | 90.8 |
| 2.75bpw | 9.26 | 93.9 |

#### Flash-Next / ISTA GSQ-RCO

- Protocol: BF16 task mean 93.12; retention = task mean / BF16
- Source: [link](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| Q2_0 2.40bpw | 66.4 | 95.7 |
| IQ2_XS 2.50bpw | 68 | 95.7 |
| IQ3_XXS 3.00bpw | 75.8 | 99.4 |
| IQ3_S 3.50bpw | 83.6 | 100.2 |

#### Inkling-2-Mini / QUASAR-QAT

- Protocol: vs Q8_0 (not BF16) on 6 benchmarks; mean of 6-task ratio
- Source: [link](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| IQ3_XXS | 11.66 | 99.1 |
| Q3_K_M | 13.63 | 99.5 |
| IQ4_XS | 15.68 | 99.6 |

## Picking a quant by hardware (speed + quality)

| VRAM | Recommended model + quant | Quality basis | Notes |
| --- | --- | --- | --- |
| 8–12 GB | Inkling-2-Mini IQ2_M / Qwen3.8-27B IQ2_XXS | Inkling Top-1 85.7%; 27B 79.4% | MoE small model clearly beats 27B dense here |
| 16 GB | Inkling-2-Mini IQ4_XS; Qwen3.8-27B IQ4_XS | Top-1 95.8% / 95.4% | 4-bit is the shared sweet spot |
| 24 GB | **Qwen4 UD-IQ4_XS** (20.5GB resident) | 95.2% accuracy (BF16 95.3%) | Only Qwen4 tier that fits fully and keeps near-full accuracy |
| 32 GB | Qwen4 UD-Q4_K_XL; Qwen3.8-27B Q6_K | Top-1 93.2% / 98.7% | More headroom for KV cache |
| 64 GB+ | Flash-Next GSQ-RCO IQ3_S | task mean 93.26≈BF16 93.12 | Large model only matches original at 3.5bpw |

> Quality data only answers "how similar to the original", not "how fast". For speed see [BENCHMARKS.en.md](BENCHMARKS.en.md); for combined choices see [README section 1](README.en.md#1-what-to-use-on-24gb).
