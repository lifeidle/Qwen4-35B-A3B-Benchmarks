#!/usr/bin/env bash
# Qwen4-35B-A3B on a 24GB GPU, default quant UD-IQ4_XS.
# Requires llama.cpp master with Qwen4 support (ggml-org/llama.cpp#33626+).
set -euo pipefail

QUANT="${QUANT:-UD-IQ4_XS}"
CTX="${CTX:-32768}"
MTP="${MTP:-2}"
THINKING="${THINKING:-on}"
LLAMA_SERVER="${LLAMA_SERVER:-./llama.cpp/build/bin/llama-server}"

args=(
  -hf "unsloth/Qwen4-35B-A3B-GGUF:$QUANT"
  -ngl 999
  -fa on
  --jinja
  -c "$CTX"
  --load-mode mmap
  --lazy-mode on
  -ot per_layer_token_embd=CPU
)

if [ "$THINKING" = "off" ]; then
  args+=(--reasoning off --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5)
else
  args+=(--spec-type draft-mtp --spec-draft-n-max "$MTP" --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0)
fi

echo "Launching: $LLAMA_SERVER ${args[*]}"
exec "$LLAMA_SERVER" "${args[@]}"
