# Qwen4-35B-A3B Benchmarks — Project summary

简体中文 · [English](PROJECT_SUMMARY.en.md) · [AI handoff](HANDOFF.en.md)

> In one line: public and author-measured Qwen4-35B-A3B results organized as one lookup table across quantization tier × hardware × inference engine.

## Why this repo exists

Qwen4-35B-A3B was open-sourced on 2026-12-03: 35B total / 3B active, a 20B n-gram Engram lookup table and a 2B MTP head, with native 1M context. Many quantizations and engine ports appeared immediately, but the numbers were scattered across Unsloth docs, ggml-org model cards, Strata / Basalt / TokenSpeed / SGLang PRs and community repos, with incompatible methodologies.

This repo only indexes and organizes data. **It never recalculates across sources**: every number keeps its original conditions and source link.

## What is here

| Item | Scope |
| --- | --- |
| Public benchmark matrix | 18 rows covering RTX 3090 / 5090 / 5060 Ti / V100 / Mac M5 / MI355X / B200 |
| Author's own run | ★ 1 row: RTX 5090 Laptop 24GB, llama.cpp b12973 + UD-IQ4_XS |
| Quant tiers | All 21 Unsloth Dynamic v3.1 quants with size, resident memory, accuracy, KLD and Top-1 |
| Engines | llama.cpp, Unsloth Desktop, Basalt, Strata, FreeToken, TokenSpeed, SGLang, vLLM, MLX |
| Charts | 17 charts (9 public + 8 author), each in light and dark variants, plus a light/dark hero banner |
| Docs | Bilingual README and BENCHMARKS, project summary, AI handoff |
| Tools | `run-24gb.sh` / `run-24gb.ps1`, measurement template, FAQ |

Repo: https://github.com/lifeidle/Qwen4-35B-A3B-Benchmarks

## Key conclusions

1. **For 24GB consumer cards, use `UD-IQ4_XS`**: 20.5 GB resident weights, 95.2% accuracy (BF16 95.3%), 131-138 tok/s with the expert cache on. Do not use the 24.7 GB resident `UD-Q4_K_XL` as the 24GB default.
2. **4-bit is the quality inflection point**: UD-IQ4_XS is already inside BF16's ±1 point noise band. Higher bit depths mostly improve KLD / Top-1, not headline accuracy.
3. **Engine choice can double speed**: on the same RTX 3090, llama.cpp baseline 109.6 vs FreeToken fused 198.0 tok/s. MTP depth 2 is usually the sweet spot; drop to 1 when experts spill to CPU RAM.
4. **Author's own run (most trustworthy)**: RTX 5090 Laptop 24GB + 63.4 GiB RAM, prefill 3,391-4,033 tok/s from 2K to 30K, code/reasoning decode 133-157 tok/s (peak 157.3), MTP +22.5%, VRAM 20,960/24,463 MiB (85.7%), concurrency 1/2/4 aggregate 122.7/146.5/156.3 tok/s.
5. **Engine boundaries**: Basalt is Blackwell-only (sm_120); Strata's Qwen4 support is still in an unmerged PR; 3090/4090 should use llama.cpp.
6. **Server data**: MI355X TokenSpeed MXFP4 673 tok/s/user, SGLang BF16 EAGLE +41.6% at c1; 2×B200 vLLM functionally validated but no published throughput.

## File map

- `README.md` / `README.en.md`: homepage with the top "Hardware speed lookup" table, theme-aware charts, TL;DR, FAQ and launch examples.
- `BENCHMARKS.md` / `BENCHMARKS.en.md`: full data. Section 0 is the author's own run, section 1 the 18-row public matrix, followed by per-engine detail and sources.
- `benchmarks/README.md`: template and measurement rules for adding a row.
- `assets/`: light/dark banners, Unsloth charts plus dark variants, author charts plus dark variants.
- `run-24gb.sh` / `run-24gb.ps1`: one-command launchers defaulting to UD-IQ4_XS.
- `PROJECT_SUMMARY.md` / `HANDOFF.md`: this file and the AI handoff, each with an English version.

## Sources

[Unsloth guide](https://unsloth.ai/docs/models/qwen4), [ggml-org official GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF), [Strata PR #7774](https://github.com/Niko1221/Strata/pull/7774), [Basalt PR #1263](https://github.com/jesdga95/basalt/pull/1263), [UnsignedChad/qwen4-freetoken-mtp](https://github.com/UnsignedChad/qwen4-freetoken-mtp), [Jfish123](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF), [llamaperf](https://llamaperf.com/report/61a14a43-e42d-4358-9f70-664768f3463a), [TokenSpeed PR #4173](https://github.com/lightseekorg/tokenspeed/pull/4173), [sgl-amd PR #254](https://github.com/sgl-project/sgl-amd-mono/pull/254), [Dynamo PR #20058](https://github.com/ai-dynamo/dynamo/pull/20058), and the author's own repo [Qwen4-35B-A3B-5090-Laptop-24GB](https://github.com/lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB).

## Status and next steps

- Current: repo live and synchronized; author's measurements integrated.
- To add: public speed tables for Ollama / LiteRT-LM; more 24GB GPUs (3090/4090 laptop); MTP depth 2/3, vision, 64K+ context; formal quality baselines (PPL/GSM8K/BFCL).
- Scope note: this repo indexes data only. Benchmarking happens in the author's measurement repo.
