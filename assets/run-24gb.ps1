# Qwen4-35B-A3B on a 24GB GPU, default quant UD-IQ4_XS.
# Requires llama.cpp master with Qwen4 support (ggml-org/llama.cpp#33626+).
param(
    [string]$Quant = 'UD-IQ4_XS',
    [int]$Ctx = 32768,
    [int]$Mtp = 2,
    [string]$Thinking = 'on',
    [string]$LlamaServer = '.\llama.cpp\build\bin\llama-server.exe'
)

$cliArgs = @(
    '-hf', "unsloth/Qwen4-35B-A3B-GGUF:$Quant",
    '-ngl', '999',
    '-fa', 'on',
    '--jinja',
    '-c', "$Ctx",
    '--load-mode', 'mmap',
    '--lazy-mode', 'on',
    '-ot', 'per_layer_token_embd=CPU'
)

if ($Thinking -eq 'off') {
    $cliArgs += @('--reasoning', 'off', '--temp', '0.7', '--top-p', '0.8', '--top-k', '20', '--min-p', '0.0', '--presence-penalty', '1.5')
} else {
    $cliArgs += @('--spec-type', 'draft-mtp', '--spec-draft-n-max', "$Mtp", '--temp', '1.0', '--top-p', '0.95', '--top-k', '20', '--min-p', '0.0')
}

Write-Host "Launching: $LlamaServer $($cliArgs -join ' ')"
& $LlamaServer @cliArgs
