# -*- coding: utf-8 -*-
"""家用 / 小企业设备跑 Qwen4-35B-A3B 的实测速度图（中英 × 明暗四版）。

只收录 Qwen4-35B-A3B 量化 / 低精度公开实测；不再使用 Qwen3-30B-A3B 代理基准。
口径不同，仅看量级。来源见 README 表格与图下注释。
"""
import os, io

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'decision')

# (设备, 引擎/量化, 速度 tok/s, 类别, 来源注)
ROWS = [
    ('Radeon AI PRO R9700 32GB',        'hrx-loom 0.3.0 · quantized',        191.0,  'amd',    'AMD blog'),
    ('Mac M5 Ultra 96GB',               'Strata Metal · UD-IQ4_XS',          150.0,  'apple',  'Strata PR #7774'),
    ('ASUS Ascent GX10 GB10 128GB',     'Infernix NVFP4 · MTP1',             112.03, 'nvidia', 'HF discussion'),
    ('Ryzen AI Max+ PRO 395 128GB',     'AMD hrx-loom 0.3.0',                92.0,   'amd',    'AMD blog'),
    ('Ryzen AI Max+ PRO 395 128GB',     'Gufo UD-Q4_K_XL · MTP',             82.1,   'amd',    'GitHub gufo'),
    ('Mac M2 Max 64GB',                 'oMLX oQ4e · MTP',                   73.1,   'apple',  'oMLX session'),
    ('MSI EdgeMesa RTX Spark 128GB',    'Unsloth Q4 · llama.cpp MTP2',       67.3,   'nvidia', 'Frandroid'),
    ('Mac M3 Ultra 512GB',              'Rapid-MLX 4-bit · MTP',             66.6,   'apple',  'Rapid-MLX 1.1.4'),
    ('DGX Spark GB10 128GB',            'RadixArk NVFP4 · SGLang DFlash2',    49.1,   'nvidia', 'GitHub tonyd2wild'),
    ('DGX Spark GB10 128GB',            'RadixArk NVFP4 · vLLM MTP1',         48.06,  'nvidia', 'GitHub tonyd2wild'),
    ('Mac M1 Pro 32GB',                 'oMLX oQ3e · MTP',                   36.7,   'apple',  'oMLX session'),
]
ROWS_EN = ROWS

CAT_COLOR = {
    'light': {'apple': '#57606a', 'amd': '#cf222e', 'nvidia': '#0969da'},
    'dark':  {'apple': '#adbac7', 'amd': '#f85149', 'nvidia': '#58a6ff'},
}
CAT_LABEL = {
    'zh': [('apple', 'Apple Silicon'), ('amd', 'AMD Ryzen AI Max+ / Radeon'),
           ('nvidia', 'NVIDIA GB10 / RTX Spark')],
    'en': [('apple', 'Apple Silicon'), ('amd', 'AMD Ryzen AI Max+ / Radeon'),
           ('nvidia', 'NVIDIA GB10 / RTX Spark')],
}

W, H = 1120, 790
LBL_X, BAR_X, BAR_MAX = 460, 477, 958
TOP = 118
ROWH = (H - TOP - 132) / len(ROWS)
VMAX = 200

def draw(lang, dark):
    pal = CAT_COLOR['dark' if dark else 'light']
    bg = '#0d1117' if dark else '#ffffff'
    fg = '#e6edf3' if dark else '#1f2328'
    muted = '#8b949e' if dark else '#656d76'
    grid = '#30363d' if dark else '#d8dee4'
    track = '#21262d' if dark else '#f0f3f6'
    title = ('家用 / 小企业设备：Qwen4-35B-A3B 实测速度（量化 / 低精度）' if lang == 'zh'
             else 'Home / small-office devices: Qwen4-35B-A3B measured speed (quantized / low precision)')
    sub = ('只收录 Qwen4-35B-A3B；各来源提示词、量化、KV 精度、并发与上下文不同，仅看量级，勿直接横比'
           if lang == 'zh' else
           'Qwen4-35B-A3B only; prompts, quants, KV precision, concurrency and context differ — magnitude only')
    h = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Qwen4-35B-A3B speed by home and small-office device">']
    h.append(f'<rect width="{W}" height="{H}" fill="{bg}"/>')
    h.append(f'<text x="24" y="34" font-size="18" font-weight="700" fill="{fg}">{title}</text>')
    h.append(f'<text x="24" y="58" font-size="12" fill="{muted}">{sub}</text>')
    lx = 24
    for i, (g, glabel) in enumerate(CAT_LABEL[lang]):
        xx = lx + i * 300
        h.append(f'<rect x="{xx}" y="76" width="14" height="11" rx="2" fill="{pal[g]}"/>')
        h.append(f'<text x="{xx+20}" y="86" font-size="11.5" fill="{fg}">{glabel}</text>')
    for t in range(0, VMAX + 1, 25):
        x = BAR_X + t / VMAX * (BAR_MAX - BAR_X)
        h.append(f'<line x1="{x:.1f}" y1="{TOP-6}" x2="{x:.1f}" y2="{H-112}" stroke="{grid}" stroke-width="1"/>')
        h.append(f'<text x="{x:.1f}" y="{TOP-12}" font-size="11" fill="{muted}" text-anchor="middle">{t}</text>')
    h.append(f'<text x="{(BAR_X+BAR_MAX)/2:.0f}" y="{H-96}" font-size="12" fill="{muted}" text-anchor="middle">tok/s</text>')
    for rank, (dev, eng, spd, cat, src) in enumerate(sorted(ROWS, key=lambda z: -z[2])):
        y = TOP + rank * ROWH
        bw = spd / VMAX * (BAR_MAX - BAR_X)
        col = pal[cat]
        cy = y + ROWH * 0.52
        h.append(f'<rect x="{BAR_X}" y="{y+3:.1f}" width="{BAR_MAX-BAR_X:.1f}" height="{ROWH-9:.1f}" rx="4" fill="{track}"/>')
        h.append(f'<rect x="{BAR_X}" y="{y+3:.1f}" width="{bw:.1f}" height="{ROWH-9:.1f}" rx="4" fill="{col}" fill-opacity="0.9"/>')
        h.append(f'<text x="{LBL_X-8}" y="{cy:.1f}" font-size="11.2" fill="{fg}" text-anchor="end">{dev} · {eng}</text>')
        h.append(f'<text x="{BAR_X+bw+8:.1f}" y="{cy:.1f}" font-size="12" font-weight="700" fill="{col}">{spd:g}</text>')
        h.append(f'<text x="{BAR_X+bw+8:.1f}" y="{cy+12:.1f}" font-size="9" fill="{muted}">{src}</text>')
    if lang == 'zh':
        f1 = ('注：ASUS GX10 为 384-token / 3 prompts / 6 次中位；DGX Spark 为 512-token / 3 次均值；'
              'RTX Spark 为 llama.cpp + MTP2。口径不同，勿直接横比。')
        f2 = ('PRO 495（192GB）截至 2026-12-06 未找到 Qwen4-35B-A3B 公开单流速度，故不列柱。'
              '来源：AMD 官方、Frandroid、HF 讨论、GitHub gufo / tonyd2wild、oMLX、Rapid-MLX。')
    else:
        f1 = ('Note: ASUS GX10 = 384-token / 3 prompts / 6-run median; DGX Spark = 512-token / 3-run mean; '
              'RTX Spark = llama.cpp + MTP2. Different protocols — not directly comparable.')
        f2 = ('No public Qwen4-35B-A3B single-stream figure was found for PRO 495 (192GB) as of 2026-12-06, so no bar is shown. '
              'Sources: AMD, Frandroid, HF discussion, GitHub gufo / tonyd2wild, oMLX, Rapid-MLX.')
    h.append(f'<text x="24" y="{H-62}" font-size="10.5" fill="{muted}">{f1}</text>')
    h.append(f'<text x="24" y="{H-34}" font-size="10.5" fill="{muted}">{f2}</text>')
    h.append('</svg>')
    return '\n'.join(h)

for lang, suffix in [('zh', ''), ('en', '-en')]:
    for dark, dname in [(False, ''), (True, '-dark')]:
        name = f'unified-speed{suffix}{dname}.svg'
        p = os.path.join(OUT, name)
        io.open(p, 'w', encoding='utf-8').write(draw(lang, dark))
        print('written', name, os.path.getsize(p))
