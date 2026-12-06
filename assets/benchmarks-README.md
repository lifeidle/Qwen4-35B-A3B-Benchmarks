# 实测记录模板 / Benchmark log template

按同一格式追加一行，方便横向比较。不同机器的数据不要混在一行里。
Append one row per run. Keep machines and configs comparable.

| Date | GPU | VRAM | RAM | OS / Driver | llama.cpp build | Quant | Context | KV | MTP | VRAM used | Prefill tok/s | Decode tok/s | Command |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-04 | RTX 5090 Laptop | 24 GB | TODO | Windows 11 / TODO | master b12973+ | UD-IQ4_XS | 32768 | fp16 | depth 2 | TODO | TODO | TODO | `bash run-24gb.sh` |

测量建议 / Measurement notes:

- 编码：thinking off，greedy，先预热再取 5 次中位数。
- 速度用 `llama-bench -fa on`，pp4096 看预填充、tg128 看解码。
- 显存填峰值，不要填空闲值；同时记录是否开了 `--moe-cache-mib`。
- 换量化或上下文长度时新起一行，不要覆盖旧数据。
- 一键启动脚本见 [`../run-24gb.sh`](run-24gb.sh) / [`../run-24gb.ps1`](run-24gb.ps1)。

数据来源：本仓库表格引用 [Unsloth 官方指南](https://unsloth.ai/docs/models/qwen4)，官方数据来自 B200 / A100 / RTX 5090 32GB，不等同于 24GB 笔记本卡，请实测补充。
