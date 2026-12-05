# Cross-model quantization quality · same-benchmark absolute score matrix

> Collected 2026-12-06 · 8 same-protocol panels · 66 quant variants · 4 models

## Why panels instead of one big table

No single publisher has tested every model × every quant with one identical harness. Merging numbers from different sources means **cross-protocol mixing** — a single-run AIME25 100% is not the same as 93–96% over 14 repeats, and LiveCodeBench at 96K context differs from 128K.

So this doc is split into **8 panels**, each locking one publisher and one **test protocol**. Rows inside a panel are strictly comparable; across panels compare only shape and turning points.

Two tables serve different needs:

- **Absolute-score table**: raw published numbers (**bold** = best in column).
- **Relative-baseline table**: score ÷ baseline ×100 (PPL inverted); **100% = parity**, >100% = beats the source model. The profile charts use these values so different units (points / PPL / Elo) can share one axis.

⚠️ Full caveats at the end.

## Panel index

| # | Panel | Tests | Variants | Baseline |
|---:|---|---:|---:|---|
| 1 | [Qwen3.8-27B · ISTA GSQ-RCO](#p1) | 7 | 8 | BF16 |
| 2 | [Qwen3.8-Flash-Next · ISTA GSQ-RCO](#p2) | 5 | 5 | BF16 |
| 3 | [Qwen4-35B-A3B · Unsloth UD v3.1](#p3) | 4 | 22 | BF16 / UD-Q8_K_XL |
| 4 | [四大模型原权重 · Qwen 官方基准](#p4) | 12 | 4 | Qwen4-35B-A3B |
| 5 | [Inkling-2-Mini · QUASAR-QAT](#p5) | 6 | 4 | Q8_0 |
| 6 | [Inkling-2-Mini · LookAtMyQuant（个人仓库）](#p6) | 2 | 6 | BF16 教师 |
| 7 | [Qwen3.8-27B · KLX GGUF（个人仓库）](#p7) | 3 | 6 | BF16 |
| 8 | [Qwen3.8-27B · 300任务 + Agentic 阶梯（个人评测）](#p8) | 2 | 11 | BF16 / 阶梯最高档 |

<a id="p1"></a>
## 1. Qwen3.8-27B · ISTA GSQ-RCO

- Protocol：发布方自评：3 项推理基准 AIME25 / GPQA-Diamond / LiveCodeBench v6，加 Wikitext2/C4/FineWeb-Edu PPL 与 5 项 zero-shot 均分。基线为同卡 BF16（53.8GB）。UD 三档为 ISTA 同协议复测对照。
- Source：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) · [Unsloth 反驳](https://unsloth.ai/docs/models/qwen3.8.md)
- Caveat：UD 行数字来自 ISTA 协议，Unsloth 对 AIME25/LCB 结论有异议（见 caveats）。

### 1.1 Absolute scores

| 量化版本 | AIME25<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> | LiveCodeBench v6<br><sub>分</sub> | Zero-shot 5项均分<br><sub>分</sub> | WikiText-2 PPL<br><sub>PPL↓</sub> | C4 PPL<br><sub>PPL↓</sub> | FineWeb-Edu PPL<br><sub>PPL↓</sub> |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>53.8 GB</sub> | **100** | **89.9** | **85.71** | 74.34 | **7.05** | **11.45** | **8.14** |
| GSQ IQ2_XS <sub>(ISTA)</sub><br><sub>8.4 GB</sub> | 96.67 | 84.85 | 76.57 | 74.54 | 7.69 | 12.98 | 9.19 |
| GSQ IQ2_S <sub>(ISTA)</sub><br><sub>9.3 GB</sub> | **100** | 86.36 | 82.29 | **75.7** | 7.39 | 12.40 | 8.80 |
| GSQ IQ3_XXS <sub>(ISTA)</sub><br><sub>10.1 GB</sub> | **100** | 88.89 | 84.57 | 74.81 | 7.20 | 12.13 | 8.59 |
| GSQ IQ3_S <sub>(ISTA 推荐)</sub><br><sub>11.8 GB</sub> | **100** | 89.39 | **85.71** | 74.47 | 7.07 | 11.76 | 8.34 |
| UD-IQ2_S <sub>(Unsloth@ISTA)</sub><br><sub>8.4 GB</sub> | 86.67 | 76.26 | 72 | 73.8 | 8.02 | 12.78 | 9.08 |
| UD-Q2_K_XL <sub>(Unsloth@ISTA)</sub><br><sub>9.8 GB</sub> | **100** | 86.87 | 82.28 | 74.37 | 7.54 | 12.25 | 8.69 |
| UD-IQ3_S <sub>(Unsloth@ISTA)</sub><br><sub>12 GB</sub> | 96.67 | **89.9** | 84 | 75.49 | 7.16 | 11.75 | 8.34 |

### 1.2 Relative to baseline % (chart data)

| 量化版本 | AIME25 | GPQA-Diamond | LiveCodeBench v6 | Zero-shot 5项均分 | WikiText-2 PPL | C4 PPL | FineWeb-Edu PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ IQ2_XS | 96.7% | 94.4% | 89.3% | 100.3% | 91.7% | 88.2% | 88.6% |
| GSQ IQ2_S | 100.0% | 96.1% | 96.0% | 101.8% | 95.4% | 92.3% | 92.5% |
| GSQ IQ3_XXS | 100.0% | 98.9% | 98.7% | 100.6% | 97.9% | 94.4% | 94.8% |
| GSQ IQ3_S | 100.0% | 99.4% | 100.0% | 100.2% | 99.7% | 97.4% | 97.6% |
| UD-IQ2_S | 86.7% | 84.8% | 84.0% | 99.3% | 87.9% | 89.6% | 89.6% |
| UD-Q2_K_XL | 100.0% | 96.6% | 96.0% | 100.0% | 93.5% | 93.5% | 93.7% |
| UD-IQ3_S | 96.7% | 100.0% | 98.0% | 101.5% | 98.5% | 97.4% | 97.6% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-gsq-dark.svg"><img src="assets/bench_matrix/bm-q27-gsq.svg" alt="Qwen3.8-27B · ISTA GSQ-RCO"></picture>

<p align="center"><sub>UD 行数字来自 ISTA 协议，Unsloth 对 AIME25/LCB 结论有异议（见 caveats）。</sub></p>

<a id="p2"></a>
## 2. Qwen3.8-Flash-Next · ISTA GSQ-RCO

- Protocol：同 27B 面板：AIME25 / GPQA-Diamond / LiveCodeBench v6 + 三项任务均值 + 5 项 zero-shot 均分。基线 BF16（354GB，含 n-gram 分片）。xhigh 推理强度。
- Source：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- Caveat：IQ3_S 的 zero-shot 未评测；ZS/任务均值略超 100% 属一个标准误内方差，应读作追平。

### 2.1 Absolute scores

| 量化版本 | AIME25<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> | LiveCodeBench v6<br><sub>分</sub> | 三项任务均值<br><sub>分</sub> | Zero-shot 5项均分<br><sub>分</sub> |
|---|---:|---:|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>354 GB</sub> | **100** | 91.92 | **87.43** | 93.12 | 76.94 |
| GSQ Q2_0 <sub>(吞吐优先)</sub><br><sub>66.4 GB</sub> | 96.67 | 89.39 | 81.14 | 89.07 | **78** |
| GSQ IQ2_XS <sub>(ISTA)</sub><br><sub>68 GB</sub> | 96.67 | 87.37 | 83.43 | 89.16 | 77.16 |
| GSQ IQ3_XXS <sub>(ISTA)</sub><br><sub>75.8 GB</sub> | **100** | 91.41 | 86.29 | 92.57 | 77.23 |
| GSQ IQ3_S <sub>(ISTA 推荐)</sub><br><sub>83.6 GB</sub> | **100** | **92.93** | 86.86 | **93.26** | — |

### 2.2 Relative to baseline % (chart data)

| 量化版本 | AIME25 | GPQA-Diamond | LiveCodeBench v6 | 三项任务均值 | Zero-shot 5项均分 |
|---|---:|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ Q2_0 | 96.7% | 97.2% | 92.8% | 95.7% | 101.4% |
| GSQ IQ2_XS | 96.7% | 95.1% | 95.4% | 95.7% | 100.3% |
| GSQ IQ3_XXS | 100.0% | 99.4% | 98.7% | 99.4% | 100.4% |
| GSQ IQ3_S | 100.0% | 101.1% | 99.3% | 100.2% | — |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-flash-gsq-dark.svg"><img src="assets/bench_matrix/bm-flash-gsq.svg" alt="Qwen3.8-Flash-Next · ISTA GSQ-RCO"></picture>

<p align="center"><sub>IQ3_S 的 zero-shot 未评测；ZS/任务均值略超 100% 属一个标准误内方差，应读作追平。</sub></p>

<a id="p3"></a>
## 3. Qwen4-35B-A3B · Unsloth UD v3.1

- Protocol：三类测试同协议（A100/B200, thinking on）：① 4-Bench 准确率 = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro 汇总 300题×4采样，BF16=95.3；② BFCL v3 AST 工具调用 200题×2；③ 视觉 ChartQA/DocVQA/TextVQA 各100题。后两项参考为 UD-Q8_K_XL。
- Source：[Unsloth](https://unsloth.ai/docs/models/qwen4)
- Caveat：Qwen4 官方未发布 AIME25/GPQA 等分项量化分，只有 4 项汇总；故不能与 ISTA 单项面板拼接。BFCL/视觉基线为 UD-Q8_K_XL 非 BF16。

### 3.1 Absolute scores

| 量化版本 | 4-Bench 准确率<br><sub>%</sub> | BFCL v3 工具调用<br><sub>分</sub> | 视觉3项总分<br><sub>分</sub> | Top-1 一致率<br><sub>%</sub> |
|---|---:|---:|---:|---:|
| BF16 原模型 <sub>(acc 基线)</sub><br><sub>70.1 GB</sub> | **95.3** | — | — | **100** |
| UD-IQ1_S<br><sub>9.8 GB</sub> | 89.6 | 0.818 | — | 80.1 |
| UD-IQ1_M<br><sub>10.8 GB</sub> | 93.4 | 0.840 | — | 81.99 |
| UD-IQ2_XXS<br><sub>11.9 GB</sub> | 93.6 | 0.860 | — | 84 |
| UD-IQ2_XS<br><sub>13 GB</sub> | 93.8 | 0.875 | — | 85.42 |
| UD-IQ2_S<br><sub>14 GB</sub> | 94.7 | 0.873 | — | 86.8 |
| UD-IQ2_M<br><sub>15.1 GB</sub> | 94.3 | 0.868 | — | 88 |
| UD-Q2_K_XL<br><sub>16.2 GB</sub> | 94.8 | 0.873 | — | 88.98 |
| UD-IQ3_XXS<br><sub>17.2 GB</sub> | 94.8 | 0.868 | — | 89.96 |
| UD-IQ3_S<br><sub>18.3 GB</sub> | 94.7 | 0.863 | — | 90.66 |
| UD-Q3_K_XL<br><sub>19.4 GB</sub> | 94 | 0.868 | — | 91.39 |
| UD-IQ4_XS <sub>(24GB 首选)</sub><br><sub>20.5 GB</sub> | 95.2 | 0.868 | — | 91.83 |
| UD-IQ4_NL<br><sub>21.6 GB</sub> | 95 | **0.885** | — | 92.34 |
| UD-Q4_K_S<br><sub>22.7 GB</sub> | 94.5 | — | — | 92.72 |
| UD-Q4_K_M<br><sub>23.7 GB</sub> | 94.4 | — | 0.880 | 93.2 |
| UD-Q4_K_XL<br><sub>24.7 GB</sub> | 95 | 0.863 | 0.880 | 93.2 |
| UD-Q5_K_S<br><sub>25.9 GB</sub> | **95.3** | — | 0.877 | 93.78 |
| UD-Q5_K_M <sub>(视觉最高)</sub><br><sub>27 GB</sub> | 95.2 | — | **0.888** | 94 |
| UD-Q5_K_XL<br><sub>27.8 GB</sub> | 95 | — | 0.868 | 94.2 |
| UD-Q6_K<br><sub>29.2 GB</sub> | **95.3** | — | 0.883 | 94.35 |
| UD-Q6_K_XL<br><sub>30.5 GB</sub> | 94.9 | — | 0.874 | 94.52 |
| UD-Q8_K_XL <sub>(参考)</sub><br><sub>40.5 GB</sub> | 94.8 | 0.870 | 0.873 | 95.49 |

### 3.2 Relative to baseline % (chart data)

| 量化版本 | 4-Bench 准确率 | BFCL v3 工具调用 | 视觉3项总分 | Top-1 一致率 |
|---|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | — | — | 100.0% |
| UD-IQ1_S | 94.0% | 94.0% | — | 80.1% |
| UD-IQ1_M | 98.0% | 96.6% | — | 82.0% |
| UD-IQ2_XXS | 98.2% | 98.9% | — | 84.0% |
| UD-IQ2_XS | 98.4% | 100.6% | — | 85.4% |
| UD-IQ2_S | 99.4% | 100.3% | — | 86.8% |
| UD-IQ2_M | 99.0% | 99.8% | — | 88.0% |
| UD-Q2_K_XL | 99.5% | 100.3% | — | 89.0% |
| UD-IQ3_XXS | 99.5% | 99.8% | — | 90.0% |
| UD-IQ3_S | 99.4% | 99.2% | — | 90.7% |
| UD-Q3_K_XL | 98.6% | 99.8% | — | 91.4% |
| UD-IQ4_XS | 99.9% | 99.8% | — | 91.8% |
| UD-IQ4_NL | 99.7% | 101.7% | — | 92.3% |
| UD-Q4_K_S | 99.2% | — | — | 92.7% |
| UD-Q4_K_M | 99.1% | — | 100.8% | 93.2% |
| UD-Q4_K_XL | 99.7% | 99.2% | 100.8% | 93.2% |
| UD-Q5_K_S | 100.0% | — | 100.5% | 93.8% |
| UD-Q5_K_M | 99.9% | — | 101.7% | 94.0% |
| UD-Q5_K_XL | 99.7% | — | 99.4% | 94.2% |
| UD-Q6_K | 100.0% | — | 101.1% | 94.3% |
| UD-Q6_K_XL | 99.6% | — | 100.1% | 94.5% |
| UD-Q8_K_XL | 99.5% | 100.0% | 100.0% | 95.5% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-ud-dark.svg"><img src="assets/bench_matrix/bm-qwen4-ud.svg" alt="Qwen4-35B-A3B · Unsloth UD v3.1"></picture>

<p align="center"><sub>Qwen4 官方未发布 AIME25/GPQA 等分项量化分，只有 4 项汇总；故不能与 ISTA 单项面板拼接。BFCL/视觉基线为 UD-Q8_K_XL 非 BF16。</sub></p>

<a id="p4"></a>
## 4. Four models, original weights · Qwen official benchmarks

- Protocol：四个模型的 BF16 原权重，同一套 agentic / 通用基准（Qwen 官方发布，Unsloth 整理）。这是「原模型参照」面板，回答「哪个模型在哪个测试上有优势」。
- Source：[Qwen 官方](https://unsloth.ai/docs/models/qwen4)
- Caveat：这些是 BF16 原模型分数，不是量化版；AA-Briefcase 是 Elo 分（量纲不同，连线图中单独归一化）。

### 4.1 Absolute scores

| 量化版本 | Terminal Bench 4.1<br><sub>分</sub> | DeepSWE v1.1<br><sub>分</sub> | FrontierCode 2.0<br><sub>分</sub> | NL2Repo<br><sub>分</sub> | APEX Agents 1.1<br><sub>分</sub> | Work360<br><sub>分</sub> | AA-Briefcase (Elo)<br><sub>Elo</sub> | AutomationBench-AA<br><sub>分</sub> | HealthBench Pro<br><sub>分</sub> | GPQA<br><sub>分</sub> | Chartography<br><sub>分</sub> | VideoIndex<br><sub>分</sub> |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B <sub>(基线)</sub> | 21.2 | **61.8** | 16.1 | **51.7** | 59 | 42.9 | 1486 | **57.9** | **47.4** | 86.9 | **27.8** | **52.9** |
| Qwen3.8-Flash-Next | **24.2** | 58.7 | **27.1** | 48.1 | **61** | **43.7** | **1567** | 55.9 | 34.8 | **91.7** | 24.6 | 51.4 |
| Qwen3.8-27B | 5.6 | 42.2 | 14.9 | 42.3 | 47.5 | 37.1 | 1391 | 48.2 | 29.8 | 89.2 | **27.8** | 51.9 |
| Inkling2 Mini | 5.6 | 48.2 | 15.1 | 41.8 | 50.9 | 30.4 | 1263 | 41.8 | 45.7 | 86.9 | 22.1 | 44 |

### 4.2 Relative to baseline % (chart data)

| 量化版本 | Terminal Bench 4.1 | DeepSWE v1.1 | FrontierCode 2.0 | NL2Repo | APEX Agents 1.1 | Work360 | AA-Briefcase (Elo) | AutomationBench-AA | HealthBench Pro | GPQA | Chartography | VideoIndex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Qwen3.8-Flash-Next | 114.2% | 95.0% | 168.3% | 93.0% | 103.4% | 101.9% | 105.5% | 96.5% | 73.4% | 105.5% | 88.5% | 97.2% |
| Qwen3.8-27B | 26.4% | 68.3% | 92.5% | 81.8% | 80.5% | 86.5% | 93.6% | 83.2% | 62.9% | 102.6% | 100.0% | 98.1% |
| Inkling2 Mini | 26.4% | 78.0% | 93.8% | 80.9% | 86.3% | 70.9% | 85.0% | 72.2% | 96.4% | 100.0% | 79.5% | 83.2% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-official-dark.svg"><img src="assets/bench_matrix/bm-qwen4-official.svg" alt="Four models, original weights · Qwen official benchmarks"></picture>

<p align="center"><sub>这些是 BF16 原模型分数，不是量化版；AA-Briefcase 是 Elo 分（量纲不同，连线图中单独归一化）。</sub></p>

<a id="p5"></a>
## 5. Inkling-2-Mini · QUASAR-QAT

- Protocol：6 项通用基准：GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond。参考为 Q8_0（27.82GB），非 BF16。
- Source：[QUASAR-QAT](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- Caveat：参考是 Q8_0；IQ4_XS 在 6 项上与 Q8_0 差异在误差范围内，但 IFEval 略低（91.7 vs 93.5）。

### 5.1 Absolute scores

| 量化版本 | GSM8K<br><sub>分</sub> | MMLU-Pro<br><sub>分</sub> | IFEval<br><sub>分</sub> | HumanEval+<br><sub>分</sub> | MBPP+<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS<br><sub>11.66 GB</sub> | 96.8 | 81.5 | 93 | 91.5 | **82.5** | 79.3 |
| Q3_K_M<br><sub>13.63 GB</sub> | 97 | 81.8 | 93.2 | 93.3 | 81.7 | 79.7 |
| IQ4_XS <sub>(甜点)</sub><br><sub>15.68 GB</sub> | **97.3** | **82.8** | 91.7 | 93.3 | 81.2 | **80.5** |
| Q8_0 <sub>(参考)</sub><br><sub>27.82 GB</sub> | 96.9 | 82.4 | **93.5** | **94.5** | 81.7 | 80.3 |

### 5.2 Relative to baseline % (chart data)

| 量化版本 | GSM8K | MMLU-Pro | IFEval | HumanEval+ | MBPP+ | GPQA-Diamond |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS | 99.9% | 98.9% | 99.5% | 96.8% | 101.0% | 98.8% |
| Q3_K_M | 100.1% | 99.3% | 99.7% | 98.7% | 100.0% | 99.3% |
| IQ4_XS | 100.4% | 100.5% | 98.1% | 98.7% | 99.4% | 100.2% |
| Q8_0 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-ink-quasar-dark.svg"><img src="assets/bench_matrix/bm-ink-quasar.svg" alt="Inkling-2-Mini · QUASAR-QAT"></picture>

<p align="center"><sub>参考是 Q8_0；IQ4_XS 在 6 项上与 Q8_0 差异在误差范围内，但 IFEval 略低（91.7 vs 93.5）。</sub></p>

<a id="p6"></a>
## 6. Inkling-2-Mini · LookAtMyQuant (personal repo)

- Protocol：同一 harness：GSM8K test[:200] 与 HumanEval 164 题，贪心，reasoning off。对比 LAMQ 自研 5.4/8.9GB 与 Unsloth UD 三档，基线为 BF16 教师 18.89GB。
- Source：[ShinMegamiBoson](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)
- Caveat：作者单人自测，样本仅 200/164 题，噪声大；HF 模型卡另称 92.5% GSM8K 是不同 thinking token 上限口径，不可混用。

### 6.1 Absolute scores

| 量化版本 | GSM8K (200)<br><sub>%</sub> | HumanEval (164)<br><sub>%</sub> |
|---|---:|---:|
| BF16 教师 <sub>(基线)</sub><br><sub>18.89 GB</sub> | 73.5 | 40.2 |
| LAMQ 5.4GB <sub>(SQYFR)</sub><br><sub>5.38 GB</sub> | 67 | 36.6 |
| UD-IQ1_S <sub>(Unsloth)</sub><br><sub>7.76 GB</sub> | 63.5 | 28 |
| LAMQ 8.9GB <sub>(SQYFR)</sub><br><sub>8.87 GB</sub> | **74** | 35.4 |
| UD-Q2_K_XL <sub>(Unsloth)</sub><br><sub>9.14 GB</sub> | 66 | 29.9 |
| UD-IQ3_XXS <sub>(Unsloth)</sub><br><sub>11.66 GB</sub> | **74** | **41.5** |

### 6.2 Relative to baseline % (chart data)

| 量化版本 | GSM8K (200) | HumanEval (164) |
|---|---:|---:|
| BF16 教师 | 100.0% | 100.0% |
| LAMQ 5.4GB | 91.2% | 91.0% |
| UD-IQ1_S | 86.4% | 69.7% |
| LAMQ 8.9GB | 100.7% | 88.1% |
| UD-Q2_K_XL | 89.8% | 74.4% |
| UD-IQ3_XXS | 100.7% | 103.2% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-ink-lamq-dark.svg"><img src="assets/bench_matrix/bm-ink-lamq.svg" alt="Inkling-2-Mini · LookAtMyQuant (personal repo)"></picture>

<p align="center"><sub>作者单人自测，样本仅 200/164 题，噪声大；HF 模型卡另称 92.5% GSM8K 是不同 thinking token 上限口径，不可混用。</sub></p>

<a id="p7"></a>
## 7. Qwen3.8-27B · KLX GGUF (personal repo)

- Protocol：同一 harness：AIME 2025+2026 合并集 / IFEval / MATH-500，thinking on。KLX 五档 + BF16（约54GB）。同表附与 Unsloth/ISTA 同尺寸文件的配对差值（±1 SE）。
- Source：[KarLexAI](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF)
- Caveat：AIME 是 2025+2026 合并集，与 ISTA 的 AIME25 不同子集；与 Unsloth 的配对在 10–11 月 UD3.1 更新后，三档旧文件对比尚未重跑。

### 7.1 Absolute scores

| 量化版本 | AIME 25+26<br><sub>分</sub> | IFEval<br><sub>分</sub> | MATH-500<br><sub>分</sub> |
|---|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>54 GB</sub> | **96** | 93.4 | **99.2** |
| KLX IQ1_S<br><sub>6.19 GB</sub> | 53.8 | 50.5 | 87.8 |
| KLX IQ2_XXS<br><sub>7.21 GB</sub> | 82.7 | 88.5 | 98.4 |
| KLX IQ2_XS<br><sub>8 GB</sub> | 89.4 | 93.5 | 97.8 |
| KLX IQ3_XXS <sub>(近满血)</sub><br><sub>10.93 GB</sub> | 94.2 | **94.3** | 99 |
| KLX IQ4_XS <sub>(最接近)</sub><br><sub>14.25 GB</sub> | 95.2 | **94.3** | 98.8 |

### 7.2 Relative to baseline % (chart data)

| 量化版本 | AIME 25+26 | IFEval | MATH-500 |
|---|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% |
| KLX IQ1_S | 56.0% | 54.1% | 88.5% |
| KLX IQ2_XXS | 86.1% | 94.8% | 99.2% |
| KLX IQ2_XS | 93.1% | 100.1% | 98.6% |
| KLX IQ3_XXS | 98.1% | 101.0% | 99.8% |
| KLX IQ4_XS | 99.2% | 101.0% | 99.6% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-klx-dark.svg"><img src="assets/bench_matrix/bm-q27-klx.svg" alt="Qwen3.8-27B · KLX GGUF (personal repo)"></picture>

<p align="center"><sub>AIME 是 2025+2026 合并集，与 ISTA 的 AIME25 不同子集；与 Unsloth 的配对在 10–11 月 UD3.1 更新后，三档旧文件对比尚未重跑。</sub></p>

<a id="p8"></a>
## 8. Qwen3.8-27B · 300-task + Agentic ladder (community)

- Protocol：300 冻结任务通过率（maximum thinking, 配对 BF16）+ 独立 240 任务 agentic 阶梯（满分720，噪声底约3分）。
- Source：[@superalesha](https://vramcalculator.com/qwen-3-8-27b-quantization)
- Caveat：agentic 阶梯 BF16 未跑；通过率中三档空缺（未跑该集合）。p 值显示 4bit 以上与 BF16 差异无统计显著性。

### 8.1 Absolute scores

| 量化版本 | 300任务通过率<br><sub>%</sub> | Agentic /720<br><sub>分</sub> |
|---|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>54.7 GB</sub> | 80.3 | — |
| FP8<br><sub>30.9 GB</sub> | **81.3** | 647 |
| UD-Q6_K_M<br><sub>23.1 GB</sub> | 80.8 | — |
| UD-Q4_K_XL <sub>(阶梯最高)</sub><br><sub>17.6 GB</sub> | 79.6 | **660** |
| UD-Q4_K_M<br><sub>16.5 GB</sub> | — | 652 |
| UD-IQ4_XS<br><sub>14.3 GB</sub> | — | 650 |
| UD-Q3_K_XL<br><sub>13.1 GB</sub> | 79.9 | 643 |
| UD-Q2_K_XL<br><sub>9.8 GB</sub> | 79.4 | 629 |
| UD-IQ2_S<br><sub>8.4 GB</sub> | — | — |
| UD-IQ2_XXS <sub>(avoid)</sub><br><sub>7.3 GB</sub> | — | — |
| UD-IQ1_M <sub>(非压缩模型)</sub><br><sub>6.7 GB</sub> | 43 | — |

### 8.2 Relative to baseline % (chart data)

| 量化版本 | 300任务通过率 | Agentic /720 |
|---|---:|---:|
| BF16 原模型 | 100.0% | — |
| FP8 | 101.2% | 98.0% |
| UD-Q6_K_M | 100.6% | — |
| UD-Q4_K_XL | 99.1% | 100.0% |
| UD-Q4_K_M | — | 98.8% |
| UD-IQ4_XS | — | 98.5% |
| UD-Q3_K_XL | 99.5% | 97.4% |
| UD-Q2_K_XL | 98.9% | 95.3% |
| UD-IQ2_S | — | — |
| UD-IQ2_XXS | — | — |
| UD-IQ1_M | 53.5% | — |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-superalesha-dark.svg"><img src="assets/bench_matrix/bm-q27-superalesha.svg" alt="Qwen3.8-27B · 300-task + Agentic ladder (community)"></picture>

<p align="center"><sub>agentic 阶梯 BF16 未跑；通过率中三档空缺（未跑该集合）。p 值显示 4bit 以上与 BF16 差异无统计显著性。</sub></p>

## ⚠️ Caveats

- Qwen4-35B-A3B publishes only a 4-task aggregate accuracy (GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, 300Q×4), no per-task split — it cannot share a row with single benchmarks like AIME25/GPQA-D.
- UD rows in the ISTA panel are ISTA's own re-measurement of Unsloth files, not Unsloth's published numbers; Unsloth disputes AIME25 (single run vs 93–96% over 14) and LCB (96K vs 128K context).
- Inkling QUASAR panel references Q8_0, not BF16; LookAtMyQuant uses reasoning off, greedy, 200-item GSM8K — noisy.
- KLX uses a combined AIME 2025+2026 set and MATH-500, a different subset from ISTA's AIME25.
- The Qwen4 four-model table is BF16 original weights (not quantized), included as the "original model reference".

## Takeaways

- **4-bit is the knee**: 27B GSQ IQ3_S (3.5bpw, 11.8GB) matches BF16 exactly on AIME25/LCB; Flash-Next IQ3_S task mean 93.26 edges out BF16 93.12.
- **10 points at the same size**: at 8.4GB, 27B GSQ IQ2_XS scores 96.67 AIME25 vs UD-IQ2_S 86.67 (both sides dispute the harness).
- **Don't crush small models**: Inkling 5.4GB HumanEval 36.6% vs BF16 40.2%, Unsloth 7.76GB IQ1_S only 28%; 3-bit IQ3_XXS hits 41.5%, just above the teacher.
- **1-bit is not compression**: 27B UD-IQ1_M at 6.7GB scores 43.0% pass vs BF16 80.3% (p<0.0001).
- **Personal repos shine**: KLX IQ3_XXS 10.93GB beats BF16 on IFEval (94.3 vs 93.4); LAMQ 8.9GB ties BF16 on GSM8K.
- **Original models**: Qwen4-35B-A3B leads on DeepSWE/NL2Repo/Work360; Flash-Next leads on Terminal Bench/FrontierCode/GPQA/Elo.
