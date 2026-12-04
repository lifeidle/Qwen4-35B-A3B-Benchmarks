# Qwen4-35B-A3B benchmark matrix: quantization × hardware × engine

简体中文 · [English](BENCHMARKS.en.md) · Back to [README](README.en.md)

> Method: every number is taken from a public GitHub / Hugging Face repo, official model card or community report and kept as reported - **no cross-source recalculation**. Higher tok/s is better. Quality columns keep each source's own metric (accuracy / KLD / Top-1 / agreement).
> Prompt length, KV precision, reasoning effort and batch size differ between sources; check the "Context / conditions" column before comparing.

## 0. Author's own run: RTX 5090 Laptop 24GB

> **Measured by this repo's author**, source: [lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB](https://github.com/lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB). llama.cpp b12973, Windows x64 CUDA 13.5, UD-IQ4_XS, MTP depth 1, Q8 KV, 32K context, engram/PLE table in host RAM. One run per scenario; the source repo estimates +/-5-10% error.

| Scenario | Prompt tok | Completion tok | Prefill tok/s | Decode tok/s | Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| Short chat, cold | 38 | 99 | 126.6 | 89.8 | draft 40/59 accepted |
| Short chat, warm | 30 | 31 | 50.6 | 84.2 | Too few output tokens, overhead dominates |
| Prompt 2K | 2,127 | 127 | 3,390.8 | 112.9 | Unique prefix, no cache reuse |
| Prompt 8K | 8,275 | 14 | 4,032.7 | 79.5 | Only 14 output tokens, decode value is low |
| Prompt 16K | 16,438 | 128 | 4,008.7 | 90.9 | Prefill stays at 3.4-4.0k |
| Prompt 29K | 30,059 | 128 | 3,765.7 | 96.3 | Long documents remain practical |
| Code / reasoning off | 46 | 345 | 230.3 | 133.4 | - |
| Code / reasoning low | 45 | 398 | 193.0 | 148.6 | MTP 193/204 accepted |
| Code / reasoning high | 45 | 611 | 302.1 | **157.3** | Best: 611 tokens / 4.05 s |
| Concurrency 1 / 2 / 4 | - | 158 / 283 / 444 | - | aggregate 122.7 / 146.5 / **156.3** | Per-request 139.6 / 95.0 / 55.3 tok/s |
| MTP off -> on (code low) | 45 | 307 -> 398 | 82.5 -> 193.0 | 121.3 -> **148.6** | **+22.5%**, ~94.6% draft acceptance |
| VRAM | - | - | - | - | **20,960 / 24,463 MiB (85.7%)** |

Takeaway: on a 24GB laptop 5090 you do **not** need to fit all 30GB into VRAM - keep the 20B engram/PLE table in host RAM. UD-IQ4_XS uses ~20.5GB weights plus Q8 KV, occupying 20.96 GiB with 3.5 GiB left. Prefill is a stable 3.4-4.0k tok/s from 2K to 30K; code/reasoning decode is 133-157 tok/s; MTP adds +22.5% on the same task.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/prefill-by-length.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/prefill-by-length.svg">
  <img src="assets/author/prefill-by-length.svg" alt="Prefill by prompt length">
</picture>
*Prefill: 3.4-4.0k tok/s from 2K to 30K.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/decode-by-scenario.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/decode-by-scenario.svg">
  <img src="assets/author/decode-by-scenario.svg" alt="Decode by scenario">
</picture>
*Decode: 133-157 tok/s on code/reasoning; short chat is lower because it emits few tokens.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/mtp-on-off.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/mtp-on-off.svg">
  <img src="assets/author/mtp-on-off.svg" alt="MTP on vs off">
</picture>
*MTP on/off: 121.3 -> 148.6 tok/s on the same task (+22.5%).*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/concurrency.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/concurrency.svg">
  <img src="assets/author/concurrency.svg" alt="Concurrency scaling">
</picture>
*Concurrency: aggregate 123 -> 156 tok/s, but each request slows down.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/vram-budget.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/vram-budget.svg">
  <img src="assets/author/vram-budget.svg" alt="VRAM budget">
</picture>
*VRAM: 20,960 / 24,463 MiB; engram table stays in host RAM.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/quant-accuracy-vram.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/quant-accuracy-vram.svg">
  <img src="assets/author/quant-accuracy-vram.svg" alt="Quant accuracy vs VRAM">
</picture>
*Quant choice: UD-IQ4_XS at 95.2% accuracy and 20.5 GB weights.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/engine-decision.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/engine-decision.svg">
  <img src="assets/author/engine-decision.svg" alt="Engine selection">
</picture>
*Engine selection: Strata pack had mismatched expert geometry, Basalt's Windows archive lacked the converter, so official llama.cpp nightly was used.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/author/dark/public-benchmark-comparison.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/author/public-benchmark-comparison.svg">
  <img src="assets/author/public-benchmark-comparison.svg" alt="Public benchmark comparison">
</picture>
*Comparison with public numbers (different hardware and methods - indicative only).*

**Not tested**: partial expert offload with `--moe-cache-mib`, MTP depth 2/3, vision `mmproj`, 64K+ context, Q4 KV, multi-GPU, formal quality benchmarks (PPL / GSM8K / BFCL). Raw JSON and repro scripts: [source repo](https://github.com/lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB/tree/main/benchmarks).

## 1. Matrix overview

| # | Hardware | Engine | Quant / precision | Context | Decode tok/s | Prefill tok/s | Quality | VRAM / RAM | Source |
| ---: | --- | --- | --- | ---: | --- | ---: | --- | --- | --- |
| **★** | **RTX 5090 Laptop 24GB** | **llama.cpp b12973** | **UD-IQ4_XS + MTP depth 1, Q8 KV** | **32K** | **84-157 (code/reasoning 133-157)** | **3,391-4,033 @2K-16K; 3,766 @30K** | **MTP +22.5%, ~94.6% draft acceptance** | **20,960 / 24,463 MiB (85.7%)** | **[Author's own run](https://github.com/lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB)** |
| 1 | B200 | llama.cpp | Unsloth UD-IQ4_XS | - | 172.3 (tg128) | 6,148 (pp4096) | 95.2% accuracy, KLD 0.0532, Top-1 91.83% | 20.5 GB resident | [Unsloth guide](https://unsloth.ai/docs/models/qwen4) |
| 2 | B200 | llama.cpp | Unsloth UD-Q4_K_XL | - | 167.3 | 7,533 | 95.0%, KLD 0.0375, Top-1 93.20% | 24.7 GB resident | [Unsloth guide](https://unsloth.ai/docs/models/qwen4) |
| 3 | RTX 5090 32GB | llama.cpp | UD-Q4_K_XL + MTP | - | 224.0 code / 205.3 prose (no draft 174.9 / 168.6) | - | depth 2 acceptance 0.68 | 32 GB | [Unsloth guide](https://unsloth.ai/docs/models/qwen4) |
| 4 | RTX 5090 32GB | Basalt | NVFP4 pack + MTP | 262K | 351 chat / 439 structured / 298 prose (MTP off 242) | 16,390 @16.7K | KLD 0.0196-0.0230, Top-1 95.2-95.7% | all experts resident | [Basalt PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| 5 | RTX 5090 32GB | Basalt / llama.cpp | UD-Q4_K_M GGUF | 512 | 206.4 / 204.6; llama.cpp b12973 187.5 / 190.2, +MTP 219.9 / 207.3 | - | coherent output, no quality suite | 21.4 GiB loaded | [Basalt PR #1258](https://github.com/jesdga95/basalt/pull/1258) |
| 6 | RTX 5060 Ti 16GB | Basalt | NVFP4 pack + MTP | - | 104 chat / 139 structured / 100 prose | - | expert hit rate 99.5% | 13.7 GiB card + 6.0 GiB RAM | [Basalt PR #1263](https://github.com/jesdga95/basalt/pull/1263) |
| 7 | RTX 3090 24GB | llama.cpp | UD-Q4_K_XL, F16 KV, draft-MTP, `-cmoe` offload | 35K | 60.0 | - | xhigh reasoning, generated in opencode | 24 GB | [llamaperf report](https://llamaperf.com/report/61a14a43-e42d-4358-9f70-664768f3463a) |
| 8 | RTX 3090 24GB | llama.cpp b12973 | UD-IQ4_XS | 57,344 | 109.6 baseline / 147.6 native MTP | 2,371 / 2,179 | 96/96 greedy MTP parity | 24 GiB + 32 GiB DDR3 RAM | [UnsignedChad/qwen4-freetoken-mtp](https://github.com/UnsignedChad/qwen4-freetoken-mtp) |
| 9 | RTX 3090 24GB | FreeToken 0.2.3 | UD-IQ4_XS + external Q8_0 MTP head | 8K / 57K | 177.0 offload / **198.0 fused** | 148 / **3,678** | 96/96 greedy parity, 103/168 proposed accepted | same as above | [same repo](https://github.com/UnsignedChad/qwen4-freetoken-mtp) |
| 10 | RTX 5080 16GB | llama.cpp | UD-IQ2_XXS + IQ4_NL Engram | 131K | ~120 | - | 2-bit, quality drops | 11.9 GB weights + 11.5 GB table on disk/RAM | [Jfish123 Smart-16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) |
| 11 | RTX 5080 16GB | llama.cpp | UD-IQ1_M + IQ4_NL Engram | 262K | ~89 | ~3,900 | 1-bit class, for very long context only | 10.8 GB + 11.5 GB | [Jfish123 256K-16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF) |
| 12 | 3× V100 16GB | Strata q4_lite | UD-Q4_K_M | 32K-1M | 100.6-104.3; 110-120 at 1M | 4K 2,550-2,626 / 16K 4,490-4,756 / long 2,883 | needle retrieval correct | 48 GiB total VRAM | [Strata PR #7774](https://github.com/Niko1221/Strata/pull/7774) |
| 13 | 1× V100 16GB | Strata q4_lite | UD-Q4_K_M | 256K | 77.8 | 2,498-2,606 | - | 16 GiB | [Strata PR #7774](https://github.com/Niko1221/Strata/pull/7774) |
| 14 | Mac M5 Ultra 96GB | Strata Metal | UD-IQ4_XS | 200K | ~150 no draft; MTP 147 / 167 / 215 / 230 | 4,700 @200K | 200K passphrase found | 23-26 GiB wired | [Strata PR comment](https://github.com/Niko1221/Strata/pull/7774#issuecomment-7400735313) |
| 15 | Mac M5 Max 128GB | MLX | Unsloth MLX 4-bit | 512 / 4,096 | 75 / 69 | 2,711 / 3,977 | KLD 0.0432, Top-1 92.80%, PPL +3.94% | peak 35.0 / 36.2 GB | [Unsloth guide](https://unsloth.ai/docs/models/qwen4) |
| 16 | MI355X (gfx950) | TokenSpeed | AMD Quark MXFP4 + monokernel | 8K/1K | 673 / user (c1), TTFT 0.115 s | - | GSM8K 94.5%, batch16 TPOT 5.0->3.2 ms | server class | [TokenSpeed PR #4173](https://github.com/lightseekorg/tokenspeed/pull/4173) |
| 17 | MI355X | SGLang | BF16 + EAGLE monokernel | ISL 8192 / OSL 1024 | c1 494.3 (+41.6%), c4 1,007.8 (+11.1%) | - | P90 interactivity +22-28% | server class | [sgl-amd PR #254](https://github.com/sgl-project/sgl-amd-mono/pull/254) |
| 18 | 2× B200 | vLLM Dynamo | FP8 recipe | 1M | throughput not published | - | text/image/video/tool calls pass | 2×B200 | [Dynamo PR #20058](https://github.com/ai-dynamo/dynamo/pull/20058) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/qwen4-rtx3090-freetoken.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/qwen4-rtx3090-freetoken.png">
  <img src="assets/qwen4-rtx3090-freetoken.png" alt="RTX 3090 multi-engine comparison">
</picture>
*Chart from the UnsignedChad repo; see rows 8-9 above for the setup.*

## 2. Quantization quality baseline (Unsloth, all 21 tiers)

Same llama-bench setup on a B200; full table in [README section 2](README.en.md#2-all-unsloth-dynamic-v31-ggufs). Key inflection points:

| Quant | Accuracy | KLD | Top-1 | pp4096 | tg128 | Resident weights |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| UD-IQ3_XXS | 94.8% | 0.0760 | 89.96% | 6,881 | 163.1 | 17.2 GB |
| UD-IQ4_XS | 95.2% | 0.0532 | 91.83% | 6,148 | 172.3 | 20.5 GB |
| UD-Q4_K_XL | 95.0% | 0.0375 | 93.20% | 7,533 | 167.3 | 24.7 GB |
| UD-Q6_K_XL | 94.9% | 0.0247 | 94.52% | 7,119 | 167.9 | 30.5 GB |
| UD-Q8_K_XL | 94.8% | 0.0171 | 95.49% | 7,727 | 152.5 | 40.5 GB |

BF16 reference accuracy: 95.3%. 4-bit is already inside the 1-point noise band.

## 3. Detail by engine

**llama.cpp**
- 24GB consumer GPUs with `--moe-cache-mib`: 131-138 tok/s; without 69-72; 16GB 127, 8GB 95.
- MTP depth 2 is fastest (`--spec-draft-n-max 2`); depth 3/4 are slower. Drop to 1 when experts spill to CPU RAM.
- RTX 3090 with UD-IQ4_XS: baseline 109.6 -> native MTP 147.6 -> FreeToken fused 198.0 tok/s.
- RTX 3090 with UD-Q4_K_XL + `-cmoe` + draft-MTP: 60 tok/s at 35K context (single community report).

**Basalt**
- NVFP4 pack: 5090 32GB 351 tok/s chat; 16GB RTX 5060 Ti 104 tok/s, expert hit rate 99.5%.
- Can run Unsloth GGUFs directly (UD-Q4_K_M), but PR #1258 is unmerged; a missing profile reports misleading VRAM errors, see FAQ.
- Blackwell only (sm_120).

**Strata**
- q4_lite geometry + UD-Q4_K_M: 1-3× V100 16GB measured 77.8-104.3 tok/s; Mac Metal UD-IQ4_XS ~150 tok/s, 147-230 with MTP.
- 1M-context needle correct, 3.09 GiB pinned KV; MTP sidecar not ported yet.

**Server engines (not consumer GPUs)**
- TokenSpeed MI355X MXFP4: 673 tok/s/user, GSM8K 94.5%.
- SGLang MI355X BF16 EAGLE monokernel: +41.6% throughput at c1, +11.1% at c4.
- vLLM Dynamo 2×B200 FP8: functional validation passed, throughput not published.

## 4. How to contribute a row

Use the template in [`benchmarks/README.md`](benchmarks/README.md): GPU / VRAM / RAM / driver / engine version / quant / context / KV precision / MTP depth / peak VRAM / pp / tg / command / source link. Rules:
- one config per row; never mix prompt lengths or batch sizes;
- keep original numbers, do not round into "about";
- prefer a public repo or issue link over a paraphrase.

## 5. Sources

- **[Author's own measurements: RTX 5090 Laptop 24GB](https://github.com/lifeidle/Qwen4-35B-A3B-5090-Laptop-24GB)** (raw `results.json`, repro scripts, 8 charts)
- [Unsloth Qwen4 guide](https://unsloth.ai/docs/models/qwen4) and [model repo](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [ggml-org official GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [Strata PR #7774](https://github.com/Niko1221/Strata/pull/7774)
- [Basalt PR #1263](https://github.com/jesdga95/basalt/pull/1263) · [PR #1258](https://github.com/jesdga95/basalt/pull/1258) · [issue #1256](https://github.com/jesdga95/basalt/issues/1256)
- [UnsignedChad/qwen4-freetoken-mtp](https://github.com/UnsignedChad/qwen4-freetoken-mtp)
- [Jfish123 16GB](https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF) · [256K](https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF)
- [llamaperf RTX 3090 report](https://llamaperf.com/report/61a14a43-e42d-4358-9f70-664768f3463a)
- [TokenSpeed PR #4173](https://github.com/lightseekorg/tokenspeed/pull/4173) · [sgl-amd PR #254](https://github.com/sgl-project/sgl-amd-mono/pull/254) · [Dynamo PR #20058](https://github.com/ai-dynamo/dynamo/pull/20058)

> Collected 2026-12-04. Engines and quants change fast; refer to the linked sources for the latest numbers.
