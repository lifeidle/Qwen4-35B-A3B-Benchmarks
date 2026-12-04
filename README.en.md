# Qwen4-35B-A3B Benchmark Matrix: Quantization × Hardware × Engine

![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue?style=flat-square) ![Stars](https://img.shields.io/github/stars/lifeidle/Qwen4-35B-A3B-Benchmarks?style=flat-square) ![Last commit](https://img.shields.io/github/last-commit/lifeidle/Qwen4-35B-A3B-Benchmarks?style=flat-square) ![18 data rows](https://img.shields.io/badge/18-data%20rows-blue?style=flat-square) ![9 engines](https://img.shields.io/badge/9-engines-purple?style=flat-square) ![9 charts](https://img.shields.io/badge/9-charts-orange?style=flat-square) ![21 quants](https://img.shields.io/badge/21-quants-green?style=flat-square)

English · [简体中文](README.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" alt="Qwen4-35B-A3B benchmark matrix overview">
</picture>

**Keywords:** Qwen4-35B-A3B benchmark, quantization matrix, speed and quality comparison, GGUF, Unsloth, llama.cpp, Basalt, Strata, vLLM, SGLang, TokenSpeed, FreeToken, RTX 3090, RTX 5090, RTX 5060 Ti, V100, Mac M5, MI355X, B200, MTP, Engram, 千问4 量化 速度 对比.

> One purpose: turn public Qwen4-35B-A3B measurements across the "quant × hardware × engine" axes into one lookup table. All charts ship in **light and dark variants** and follow your system theme.

## At a glance

| Question | Go to | Answer |
| --- | --- | --- |
| Which quant for 24GB? | [Section 1](#1-what-to-use-on-24gb) | `UD-IQ4_XS`: 20.5 GB resident, 95.2% accuracy |
| Which engine is fastest on one card? | [Speed leaderboard](#speed-leaderboard) | RTX 3090: FreeToken fused 198.0 vs llama.cpp 109.6 tok/s |
| How much quality does quantization cost? | [Key charts](#key-charts-quantization-loss-at-a-glance) | 4-bit is inside BF16's ±1 point noise band |
| Where is the full data? | [BENCHMARKS.md](BENCHMARKS.md) | 18 rows, 9 engines, 7 hardware classes, all sourced |
| Will my hardware run it? | [Hardware tiers](#hardware-tiers-at-a-glance) | 8GB / 16GB / 24GB / 32GB+ all have measurements |

## Quick navigation

| Section | What is inside |
| --- | --- |
| [1. What to use on 24GB](#1-what-to-use-on-24gb) | Quant choice, VRAM budget, launch flags |
| [2. All 21 Unsloth quants](#2-all-unsloth-dynamic-v31-ggufs) | Size / resident / accuracy / KLD / speed |
| [3. Speed and MTP](#3-speed-mtp-and-24gb-expert-cache) | Expert cache, speculative decoding, depth |
| [4. Engram swapping](#4-engram-tables-swappable-mix--match) | SSD vs RAM, quality for memory |
| [5-6. Other formats and quants](#5-other-formats) | ggml-org, Jfish123, Basalt NVFP4 |
| [7. One-command scripts](#7-llamacpp-launch-example-for-24gb) | `run-24gb.sh` / `run-24gb.ps1` |
| [8. FAQ](#8-faq) | Exact error strings and fixes |
| [BENCHMARKS.md](BENCHMARKS.md) | Full cross-hardware / cross-engine matrix |

### Speed leaderboard

> Sources use different prompts, KV precision and batch sizes. **Not one benchmark** - use it for magnitude only; strict comparison is in [BENCHMARKS.md](BENCHMARKS.md).

| # | Hardware | Engine | Quant | Decode tok/s | Conditions |
| ---: | --- | --- | --- | ---: | --- |
| 1 | MI355X | TokenSpeed | MXFP4 | 673 / user | c1, GSM8K 94.5% |
| 2 | MI355X | SGLang | BF16 + EAGLE | 494.3 (c1) | ISL 8192 / OSL 1024 |
| 3 | RTX 5090 32GB | Basalt | NVFP4 + MTP | 439 structured | 262K context |
| 4 | RTX 5090 32GB | Basalt | NVFP4 + MTP | 351 chat | 262K context |
| 5 | RTX 5090 32GB | llama.cpp | UD-Q4_K_XL + MTP | 224.0 code | 32GB card, depth 2 |
| 6 | RTX 3090 24GB | FreeToken | UD-IQ4_XS + Q8_0 MTP | 198.0 fused | 57K context |
| 7 | B200 | llama.cpp | UD-IQ4_XS | 172.3 | tg128, engram on CPU |
| 8 | 3× V100 16GB | Strata | UD-Q4_K_M | 104.3 | q4_lite, 32K |

## TL;DR

- **This repo collects public measurements**: speed and quality of Qwen4-35B-A3B across quantizations, hardware and inference engines. Full matrix: **[BENCHMARKS.md](BENCHMARKS.md)** ([English](BENCHMARKS.en.md)).
- For 24GB consumer cards, `UD-IQ4_XS` is still the default (20.5 GB resident, 95.2% accuracy, 131-138 tok/s with cache), but the matrix also covers RTX 3090 / 5090 / 5060 Ti, V100, Mac M5, MI355X and B200.
- Speed varies widely: RTX 3090 llama.cpp baseline 109.6 tok/s vs FreeToken fused 198.0; RTX 5090 Basalt NVFP4 chat 351; MI355X TokenSpeed 673 tok/s/user.

### Matrix at a glance

| Hardware | Engine | Quant | Decode tok/s | Quality | Source |
| --- | --- | --- | ---: | --- | --- |
| RTX 3090 24GB | llama.cpp / FreeToken | UD-IQ4_XS | 109.6 -> 198.0 (fused) | 96/96 greedy parity | [repo](https://github.com/UnsignedChad/qwen4-freetoken-mtp) |
| RTX 5090 32GB | Basalt | NVFP4 + MTP | 351 chat | KLD 0.0196-0.0230 | [PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| RTX 5060 Ti 16GB | Basalt | NVFP4 + MTP | 104 chat | 99.5% expert hit rate | [PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| 3× V100 16GB | Strata | UD-Q4_K_M | 100.6-104.3 | 1M needle correct | [PR #7774](https://github.com/Niko1221/Strata/pull/7774) |
| Mac M5 Ultra 96GB | Strata Metal | UD-IQ4_XS | ~150, 147-230 with MTP | 200K passphrase found | [PR comment](https://github.com/Niko1221/Strata/pull/7774#issuecomment-7400735313) |
| MI355X | TokenSpeed | MXFP4 | 673 / user | GSM8K 94.5% | [PR #4173](https://github.com/lightseekorg/tokenspeed/pull/4173) |

**Aliases** (for search):

| Spelling | Meaning |
| --- | --- |
| `Qwen4-35B-A3B` | Official Hugging Face repo name |
| `Qwen 4 35B A3B` | Common spaced form |
| `千问4 35B A3B` / `通义千问4` | Common Chinese search terms |
| `Qwen4 A3B` | Short form |
| `qwen4exp` | Internal architecture id in llama.cpp / Strata / Basalt |

### Key charts: quantization loss at a glance

Charts from the [official Unsloth Qwen4 guide](https://unsloth.ai/docs/models/qwen4); copyright stays with Unsloth. These four show the quality cost of each tier; more charts are in section 2.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-accuracy-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-accuracy-vs-size.png">
  <img src="assets/qwen4-accuracy-vs-size.png" alt="Accuracy vs download size">
</picture>
*Accuracy: BF16 95.3%, UD-IQ4_XS 95.2% - already inside the ±1 point noise band.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-kld-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-kld-vs-size.png">
  <img src="assets/qwen4-kld-vs-size.png" alt="Mean KLD vs download size">
</picture>
*Mean KL divergence over 11 evaluation sets: UD-IQ4_XS 0.0532, UD-Q4_K_XL 0.0375; lower is better.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-kld-vs-size-no-engram.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-kld-vs-size-no-engram.png">
  <img src="assets/qwen4-kld-vs-size-no-engram.png" alt="Mean KLD vs weight size without Engram">
</picture>
*With Engram on SSD, only resident weights are counted - what actually has to fit in 24GB VRAM.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-top1-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-top1-vs-size.png">
  <img src="assets/qwen4-top1-vs-size.png" alt="Top-1 agreement vs download size">
</picture>
*Token-by-token Top-1 agreement with BF16: about 92% at 4-bit, 95.5% at 8-bit.*

> Model: Alibaba Qwen4-35B-A3B (open-sourced 2026-12-03, Apache-2.0)
> Architecture: 35B total / 3B active MoE + 20B n-gram embedding (Engram/PLE) + 2B MTP, native 1M context, text / image / video
> Scope of this repo: public measurements crossing quantization tiers, hardware and engines. Full data and sources: [BENCHMARKS.md](BENCHMARKS.md).

## 1. What to use on 24GB

Unsloth's official recommendation: **start with `UD-IQ4_XS` on 24GB devices (RTX 4090 / RX 7900 XTX / other 24GB-class GPUs)**.

| Use case | Quant | Resident weights (Engram on SSD) | Download | Accuracy |
| --- | --- | ---: | ---: | --- |
| Default for 24GB | **UD-IQ4_XS** | 20.5 GB | 32.0 GB | 95.2% (BF16 95.3%) |
| More headroom for KV / vision | UD-IQ3_XXS | 17.2 GB | 28.7 GB | 94.8% |
| Longer context, better scores, speed matters less | UD-Q3_K_XL | 19.4 GB | 30.9 GB | 94.0% |
| Only for 32GB cards | UD-Q4_K_XL | 24.7 GB | 36.2 GB | 95.0% |

The column that matters on a 24GB card is **resident weights**, not download size. The Engram lookup table (11.5 GB, IQ4_NL) can stay on SSD and be read on demand, so it does not consume VRAM. UD-Q4_K_XL needs 24.7 GB of resident weights, already above 24GB, and squeezes the KV cache.

Unsloth's total memory tiers (RAM+VRAM, or unified memory): 1-bit 10–11 GB / 2-bit 12–16 GB / 3-bit 17–19 GB / **4-bit 21–25 GB** / 5-bit 26–28 GB / 6-bit 29–31 GB / 8-bit 41 GB.

### Hardware tiers at a glance

| VRAM / memory | Usable quants | Measured reference | Notes |
| --- | --- | --- | --- |
| 8GB + big RAM | Unsloth 4-bit + `--moe-cache-mib` | 95 tok/s with 128GB RAM | Expert cache holds spilled experts in RAM |
| 16GB | `UD-IQ2_XXS` / `UD-IQ1_M` | RTX 5080 ~120 / 89 tok/s; 5060 Ti Basalt 104-139 | Jfish123 has 128K / 256K configs |
| 24GB | **`UD-IQ4_XS`** | RTX 3090 FreeToken 198 tok/s; official cache 131-138 | Main tier of this repo |
| 32GB+ | `UD-Q4_K_XL` + MTP | RTX 5090 llama.cpp 224 tok/s; Basalt 351-439 | All experts can be resident |
| 64GB+ unified | MLX 4-bit / `UD-Q6_K_XL` | M5 Max MLX 69-75 tok/s | Mac path |
| Server GPUs | NVFP4 / MXFP4 / BF16 | MI355X 494-673 tok/s; B200 172-195 | See BENCHMARKS matrix |

## 2. All Unsloth Dynamic v3.1 GGUFs

Accuracy is the mean over GSM8K, MATH-500, CRUXEval-O and MMLU-Pro, 300 questions, thinking on; BF16 = 95.3%.
Speed is llama-bench on a single B200 with `-fa on` and the Engram on CPU; pp4096 = prompt processing, tg128 = decode (tok/s).
Mean KLD / Top-1 are measured against BF16; lower KLD and higher Top-1 are better.

| Quant | Engram table | Download | Resident weights | Accuracy | Top-1 | KLD | pp4096 | tg128 |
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

Takeaway: **4-bit is the sweet spot.** UD-IQ4_XS is only 0.1 point below BF16; going higher in bit depth barely moves the accuracy score and mainly improves KLD / Top-1. On RULER long-context retrieval at 32K / 64K / 128K, UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL and UD-Q8_K_XL all score 1.000.

### More quantization charts

Also from the [official Unsloth guide](https://unsloth.ai/docs/models/qwen4); copyright stays with Unsloth. The four key charts are at the top of this page; here are the remaining comparisons.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-accuracy-per-benchmark-vs-size.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-accuracy-per-benchmark-vs-size.png">
  <img src="assets/qwen4-accuracy-per-benchmark-vs-size.png" alt="Per-benchmark accuracy vs download size">
</picture>
*Each benchmark against BF16; 4-bit is already very close.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-top1-vs-size-no-engram.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-top1-vs-size-no-engram.png">
  <img src="assets/qwen4-top1-vs-size-no-engram.png" alt="Top-1 agreement vs weight size without Engram">
</picture>
*With Engram on SSD: Top-1 agreement against resident weight size.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-mlx-kld-vs-gguf-r2.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-mlx-kld-vs-gguf-r2.png">
  <img src="assets/qwen4-mlx-kld-vs-gguf-r2.png" alt="MLX 4-bit vs GGUF KLD">
</picture>
*Unsloth's MLX 4-bit has much lower KLD than a standard MLX 4-bit conversion and matches several GGUF tiers.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-35b-a3b-official-benchmarks.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-35b-a3b-official-benchmarks.png">
  <img src="assets/qwen4-35b-a3b-official-benchmarks.png" alt="Official benchmarks">
</picture>
*Qwen's official benchmark comparison: Qwen4-35B-A3B vs Qwen3.8-Flash-Next, Qwen3.8-27B and Inkling2 Mini.*

## 3. Speed: MTP and 24GB expert cache

**Expert cache on 24GB VRAM** (Unsloth Desktop, `--moe-cache-mib`, 4-bit decode tok/s):

| VRAM | Cache on | Cache off |
| --- | ---: | ---: |
| 24 GB | **131–138** (about 2x) | 69–72 |
| 16 GB | 127 | 70 |
| 8 GB | 95 | 53 |

**MTP speculative decoding** (UD-Q4_K_XL, greedy, thinking off, decode tok/s; official numbers are for a 32GB 5090, use as a directional reference for 24GB cards):

| Device | No draft (code / prose) | n-max 1 | n-max 3 |
| --- | --- | ---: | ---: |
| RTX 5090 32GB | 174.9 / 168.6 | 224.0 / 205.3 | 221.2 / 174.9 |
| Mac M5 Max 128GB | 91.2 / 91.2 | 118.5 / 111.1 | 118.8 / 95.9 |

Acceptance rate: about 0.89 at depth 1, 0.68 at depth 2, 0.48–0.51 at depth 3. **Depth 2 is the recommended default** (`--spec-draft-n-max 2`); depth 3 and 4 are slower. Every GGUF includes the MTP head, so there is no separate MTP file; the head is Q4_K / Q5_K / Q6_K / Q8_0 / BF16 (0.49–1.72 GB) depending on the quant.

## 4. Swappable Engram tables (mix & match)

The last GGUF shard is the Engram table; the `engram/` folder has the same table at other precisions, and any quant can swap it in:

| Table | Size | Relative RMSE vs BF16 | KLD with UD-Q4_K_XL |
| --- | ---: | ---: | ---: |
| BF16 | 40.96 GB | 0 | 0.0319 |
| Q8_0 | 21.76 GB | 0.0053 | 0.0325 |
| Q5_1 | 15.36 GB | 0.0377 | 0.0321 |
| IQ4_NL | 11.52 GB | 0.0758 | 0.0334 |

Swapping trades accuracy for memory. Recent llama.cpp uses `--ple`; older builds can use `engram/set_split.py` to stamp the table as shard 2 of 2. Move the original table shard aside first.

## 5. Other formats

- **MLX 4-bit** (`unsloth/Qwen4-35B-A3B-MLX-4bit`): 34.0 GB, text only, no vision encoder and no MTP. On a MacBook Pro M5 Max (128GB), 512-token prompt: 2,711 tok/s prefill, 75 tok/s decode, 35.0 GB peak; 4,096-token prompt: 3,977 / 69 tok/s, 36.2 GB peak. KLD 0.0432, far better than a standard MLX 4-bit conversion (0.3356).
- **Basalt / Strata**: neither engine lists Qwen4 on `main` yet; both have support PRs opened on 2026-12-04 that are still unmerged (Strata [#7774](https://github.com/Niko1221/Strata/pull/7774), Basalt [#1263](https://github.com/jesdga95/basalt/pull/1263)). The Basalt PR measured a 16GB RTX 5060 Ti (13.7 GiB on card + 6.0 GiB experts in RAM, ~100–139 tok/s), but Basalt requires Blackwell GPUs; the Strata PR measured 1–3 Tesla V100 16GB. **For 24GB today, GGUF + llama.cpp is still the least painful route.**

## 6. Other quant sources that fit 24GB

Besides the full Unsloth GGUF lineup above, these are the other 24GB-capable options found on 2026-12-04, ordered by reliability:

| Source | Quant | Download / resident | 24GB verdict | Notes |
| --- | --- | ---: | --- | --- |
| [ggml-org official GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) | Q4_K_M | 36.0 GB / **21.9 GB resident** | Fits, but less KV headroom than UD-IQ4_XS | imatrix-calibrated; KLD 0.1252, top-token 87.9%, clearly behind UD-IQ4_XS at 0.0532 / 91.83%; MTP is a separate sidecar |
| [Jfish123 Smart-16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) | UD-IQ2_XXS + IQ4_NL Engram | 11.9 GB weights + 11.5 GB table (disk/RAM) | Fits with lots of headroom | Measured on an RTX 5080 16GB, 128K context, ~120 tok/s; but 2-bit, so quality drops; Unsloth weights + tuned settings |
| [Jfish123 256K-16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF) | UD-IQ1_M + IQ4_NL Engram | 10.8 GB weights + 11.5 GB table | Fits with lots of headroom | Measured on a 16GB card at 262K context, ~89 tok/s and ~3,900 tok/s prefill; 1-bit class, only for very long context |
| Community single-file GGUFs ([Heretic](https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF), Uncensored, etc.) | IQ2_M / IQ3_M | 22.4–25.8 GB single file | 22GB barely fits, 25GB does not | No Engram split, small KV headroom; derivative weights, verify provenance and quality yourself |
| [Basalt NVFP4 pack](https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt) | NVFP4 + experts in RAM | 42.2 GB pack, 13.7 GiB resident on a 16GB card | Theoretically works on a 5090 Laptop (Blackwell), but needs an unmerged PR | Requires the Basalt `qwen4-35b` branch + CUDA 13; 16GB RTX 5060 Ti measured at 100–139 tok/s, 24GB should be roomier |

Takeaways:
- Best "works and keeps quality": still **UD-IQ4_XS**.
- Want an official GGUF without Unsloth's two-file layout: **ggml-org Q4_K_M** fits, but quality metrics are a clear tier lower and KV headroom on 24GB is tight.
- Want a measured long-context / 16GB recipe to copy: the two Jfish123 repos work, at the cost of 1–2 bit quality.
- No ISTA-DASLab Qwen4 quant found so far; Ollama has day-0 support, but no public size/speed table was found.

## 7. llama.cpp launch example for 24GB

Qwen4 support entered llama.cpp mainline in [#33626](https://github.com/ggml-org/llama.cpp/pull/33626); build the latest master.

```bash
# Thinking mode (recommended for coding / agents)
./llama.cpp/build/bin/llama-server \
  -hf unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS \
  -ngl 999 -fa on --jinja -c 32768 \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --spec-type draft-mtp --spec-draft-n-max 2 \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0
```

```bash
# Non-thinking mode
./llama.cpp/build/bin/llama-server \
  -hf unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS \
  -ngl 999 -fa on --jinja -c 32768 \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --reasoning off \
  --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5
```

One-command launchers: [`run-24gb.sh`](run-24gb.sh) / [`run-24gb.ps1`](run-24gb.ps1), with overridable parameters. For measurements, append a row using [`benchmarks/README.md`](benchmarks/README.md).

Gotchas:
- Disable thinking with top-level `reasoning_effort` or `--reasoning off`; putting it in `chat_template_kwargs` causes HTTP 500.
- If experts spill to CPU RAM, change `--spec-draft-n-max` from 2 to 1.
- Keep the default `high` reasoning level for multi-turn agents; `low` is faster per turn but often needs more retries.
- For long video, set `longest_edge` to 469762048 in `video_preprocessor_config.json` (about 224K video tokens); add `--no-mmproj` if you do not need vision.

## 8. FAQ

**Q: `UD-IQ4_XS` or `UD-Q4_K_XL` on 24GB?**
A: `UD-IQ4_XS`. It uses 20.5 GB resident weights and leaves about 3 GB for KV cache and the vision encoder. `UD-Q4_K_XL` needs 24.7 GB, already over the limit, and squeezes context.

**Q: HTTP 500 after sending `{"chat_template_kwargs":{"reasoning_effort":"off"}}`?**
A: That nested field conflicts. Use top-level `{"reasoning_effort":"off"}` or the launch flag `--reasoning off`.

**Q: `verify: needs the profile-filled VRAM expert tier` / `no expert profile for qwen4exp-40x256` - is VRAM short?**
A: No. The expert profile is missing and the message is misleading. Pass `--expert-profile` in Basalt (see [issue #1264](https://github.com/jesdga95/basalt/issues/1264)).

**Q: Engine exits with `fused_gr_read_multi: invalid arguments`?**
A: Qwen4's 2048-wide non-Flash shape breaks when a batch window exceeds 8 rows. Workaround: `--max-running 1`, until Basalt PR #1262 / #1263 is merged.

**Q: MTP gets slower once experts spill to CPU RAM?**
A: Change `--spec-draft-n-max` from 2 to 1; depth 3 and 4 are slower. Official measurements put the sweet spot at depth 2.

**Q: Can 24GB run the full 1M context?**
A: With GGUF you need Engram on SSD and int8 KV; whether 1M fits depends on RAM and SSD speed. Official 1M numbers were measured with 128GB RAM or multiple cards. For 16GB single-card setups, see the Jfish123 128K / 256K repos.

**Q: Can RTX 3090 / 4090 run Basalt?**
A: No. Basalt only supports Blackwell (sm_120, RTX 50 series); 3090 / 4090 should use llama.cpp or Strata.

## 9. Changelog

- 2026-12-04: Initial version. Full Unsloth 21-quant table, 24GB recommendations, MTP / Engram notes, other 24GB quant sources, 8 official Unsloth charts; repo renamed and given bilingual READMEs, SEO description / topics / aliases / FAQ, benchmark template and one-command scripts.
- 2026-12-04: Rebuilt as a quantization × hardware × engine benchmark library. Added [BENCHMARKS.md](BENCHMARKS.md) / [BENCHMARKS.en.md](BENCHMARKS.en.md) with public measurements on RTX 3090 / 5090 / 5060 Ti, V100, Mac M5, MI355X and B200 across llama.cpp / Basalt / Strata / FreeToken / TokenSpeed / SGLang / vLLM; repo renamed to `Qwen4-35B-A3B-Benchmarks`.

## 10. Sources

- [Unsloth: Qwen4-35B-A3B run guide](https://unsloth.ai/docs/models/qwen4) (quant table, speeds, MTP, Engram swapping, 24GB advice)
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) (official Q4_K_M / Q6_K / Q8_0 and KLD numbers)
- [Jfish123 16GB setup](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) / [256K setup](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF) (measured launch configs)
- Engine status: the Strata / Basalt PR links above

> Checked 2026-12-04, the day after release. Engines and quants move fast; refer to the linked sources for the latest numbers.
