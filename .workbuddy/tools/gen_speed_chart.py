# -*- coding: utf-8 -*-
"""从 README 硬件速度速查表提炼代表性设备 × 引擎，画横向条形速度图（明/暗 × 中/英）。
数据均来自 README/BENCHMARKS 已收录的真实实测；seppia 的 HumanEval 短提示峰值不纳入常规对话对比。
"""
import os, io

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'decision')

# (设备, 引擎, 速度 tok/s, 备注)  —— 速度取表中代表性数值
ROWS = [
    ('RX 7600 8GB+60GB RAM', 'llama.cpp HIP', 28,   '24–31，全专家 CPU'),
    ('RTX 5060 Ti 16GB',     'Basalt',        104,  'NVFP4+MTP'),
    ('RTX 4070 12GB',        'Strata',        104,  'llama.cpp 同卡仅 46.5'),
    ('RTX 3090 24GB',        'llama.cpp',     109.6,'UD-IQ4_XS 基线'),
    ('RTX 5080 16GB',        'llama.cpp',     120,  'UD-IQ2_XXS'),
    ('RTX 4090D 24GB',       'Strata',        167.7,'Balanced+MTP 持续'),
    ('RTX 4090 24GB',        'llama.cpp',     149.6,'UD-Q4_K_XL+MTP1'),
    ('Mac M5 Ultra 96GB',    'Strata Metal',  150,  'UD-IQ4_XS'),
    ('RTX 3090 24GB',        'inference.rs',  141,  'UD-IQ4_XS，DFlash2 可到 265'),
    ('RTX 5090 Laptop 24GB', 'llama.cpp',     157,  '作者自测 84–157，代码 133–157'),
    ('B200',                 'llama.cpp',     172.3,'UD-IQ4_XS，准确率 95.2%'),
    ('RTX 5070 Ti 16GB',     'Strata fork',   180.2,'UD-IQ3_XXS+MTP，128K'),
    ('RTX 3090 24GB',        'FreeToken',     198,  'UD-IQ4_XS+MTP'),
    ('2× RTX 3090 48GB',     'vLLM FP8',      202.8,'TP2 + MTP3'),
    ('RTX 5090 32GB',        'llama.cpp',     224,  'UD-Q4_K_XL+MTP'),
    ('RTX 5090 32GB',        'Basalt',        351,  'NVFP4+MTP'),
    ('MI355X',               'SGLang',        494.3,'BF16+EAGLE'),
    ('MI355X',               'TokenSpeed',    673,  'MXFP4，GSM8K 94.5%'),
    ('Radeon AI PRO R9700',  'hrx-loom',      191,  'AMD 官方早期测试'),
    ('ASUS GX10 GB10',       'Infernix',      112.03,'NVFP4 MTP1，250K 召回'),
    ('Ryzen AI Max+ 395',    'hrx-loom',      92,   'AMD 官方'),
    ('Ryzen AI Max+ 395',    'Gufo',          82.1, 'UD-Q4_K_XL + 内置 MTP'),
    ('Mac M2 Max 64GB',      'oMLX',          73.1, 'oQ4e + MTP @1K'),
    ('RTX Spark 128GB',      'llama.cpp+MTP2',67.3, 'Unsloth Q4，57.8→67.3'),
    ('Mac M3 Ultra 512GB',   'Rapid-MLX',     66.6, '4-bit + MTP，5 次中位'),
    ('DGX Spark GB10',       'vLLM/SGLang',   49.1, 'RadixArk NVFP4 + MTP1/DFlash2'),
    ('Mac M1 Pro 32GB',      'oMLX',          36.7, 'oQ3e + MTP @1K'),
]
ROWS_EN = [
    ('RX 7600 8GB+60GB RAM', 'llama.cpp HIP', 28,   '24–31, all experts on CPU'),
    ('RTX 5060 Ti 16GB',     'Basalt',        104,  'NVFP4+MTP'),
    ('RTX 4070 12GB',        'Strata',        104,  'llama.cpp on same card: 46.5'),
    ('RTX 3090 24GB',        'llama.cpp',     109.6,'UD-IQ4_XS baseline'),
    ('RTX 5080 16GB',        'llama.cpp',     120,  'UD-IQ2_XXS'),
    ('RTX 4090 24GB',        'llama.cpp',     149.6,'UD-Q4_K_XL+MTP1'),
    ('Mac M5 Ultra 96GB',    'Strata Metal',  150,  'UD-IQ4_XS'),
    ('RTX 4090D 24GB',       'Strata',        167.7,'Balanced+MTP sustained'),
    ('RTX 3090 24GB',        'inference.rs',  141,  'UD-IQ4_XS, DFlash2 up to 265'),
    ('RTX 5090 Laptop 24GB', 'llama.cpp',     157,  'author run 84–157, code 133–157'),
    ('B200',                 'llama.cpp',     172.3,'UD-IQ4_XS, 95.2% accuracy'),
    ('RTX 5070 Ti 16GB',     'Strata fork',   180.2,'UD-IQ3_XXS+MTP, 128K'),
    ('RTX 3090 24GB',        'FreeToken',     198,  'UD-IQ4_XS+MTP'),
    ('2× RTX 3090 48GB',     'vLLM FP8',      202.8,'TP2 + MTP3'),
    ('RTX 5090 32GB',        'llama.cpp',     224,  'UD-Q4_K_XL+MTP'),
    ('RTX 5090 32GB',        'Basalt',        351,  'NVFP4+MTP'),
    ('MI355X',               'SGLang',        494.3,'BF16+EAGLE'),
    ('MI355X',               'TokenSpeed',    673,  'MXFP4, GSM8K 94.5%'),
    ('Radeon AI PRO R9700',  'hrx-loom',      191,  'AMD early test'),
    ('ASUS GX10 GB10',       'Infernix',      112.03,'NVFP4 MTP1, 250K recall'),
    ('Ryzen AI Max+ 395',    'hrx-loom',      92,   'AMD official'),
    ('Ryzen AI Max+ 395',    'Gufo',          82.1, 'UD-Q4_K_XL + MTP'),
    ('Mac M2 Max 64GB',      'oMLX',          73.1, 'oQ4e + MTP @1K'),
    ('RTX Spark 128GB',      'llama.cpp+MTP2',67.3, 'Unsloth Q4, 57.8->67.3'),
    ('Mac M3 Ultra 512GB',   'Rapid-MLX',     66.6, '4-bit + MTP, median'),
    ('DGX Spark GB10',       'vLLM/SGLang',   49.1, 'RadixArk NVFP4 + MTP1/DFlash2'),
    ('Mac M1 Pro 32GB',      'oMLX',          36.7, 'oQ3e + MTP @1K'),
]

# 引擎大类 → 颜色（明暗各一）
ENGINE_GROUP = {
    'llama.cpp': 'llama', 'llama.cpp HIP': 'llama', 'llama.cpp+MTP2': 'llama',
    'Strata': 'strata', 'Strata Metal': 'strata', 'Strata fork': 'strata',
    'Basalt': 'basalt',
    'FreeToken': 'spec', 'inference.rs': 'spec', 'Infernix': 'spec',
    'Gufo': 'llama', 'oMLX': 'spec', 'Rapid-MLX': 'spec', 'hrx-loom': 'spec',
    'vLLM FP8': 'serve', 'vLLM/SGLang': 'serve', 'SGLang': 'serve', 'TokenSpeed': 'serve',
}
COLORS = {
    'light': {'llama':'#0969da','strata':'#1a7f37','basalt':'#9a6700','spec':'#8250df','serve':'#cf222e'},
    'dark':  {'llama':'#58a6ff','strata':'#3fb950','basalt':'#d29922','spec':'#bc8cff','serve':'#f85149'},
}
GROUP_LABEL = {
    'zh': [('llama','llama.cpp / Gufo'),('strata','Strata'),('basalt','Basalt'),
           ('spec','推测解码 MTP/DFlash2（FreeToken、Infernix、oMLX、hrx-loom 等）'),
           ('serve','服务引擎 vLLM/SGLang/TokenSpeed')],
    'en': [('llama','llama.cpp / Gufo'),('strata','Strata'),('basalt','Basalt'),
           ('spec','Speculative MTP/DFlash2 (FreeToken, Infernix, oMLX, hrx-loom)'),
           ('serve','Serving vLLM/SGLang/TokenSpeed')],
}

W, H = 1120, 990
LBL_X, BAR_X, BAR_MAX = 395, 411, 1060     # 标签右对齐 x，条起点，条最大右端
TOP = 142
ROWH = (H - TOP - 86) / len(ROWS)
VMAX = 700

def draw(rows, lang, dark):
    pal = COLORS['dark' if dark else 'light']
    bg = '#0d1117' if dark else '#ffffff'
    fg = '#e6edf3' if dark else '#1f2328'
    muted = '#8b949e' if dark else '#656d76'
    grid = '#30363d' if dark else '#d8dee4'
    track = '#21262d' if dark else '#f0f3f6'
    title = ('代表设备解码速度：硬件 × 引擎（Qwen4-35B-A3B，越长越快）' if lang == 'zh'
             else 'Decode speed by device × engine (Qwen4-35B-A3B, longer = faster)')
    sub = ('同一张卡换引擎可差约 2 倍；各来源提示词 / KV 精度 / 批处理不同，仅看量级，严格对比见 BENCHMARKS'
           if lang == 'zh' else
           'Same card, different engine can differ ~2×; prompts / KV precision / batches differ — magnitude only, see BENCHMARKS')
    h = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Decode speed by device and engine">']
    h.append(f'<rect width="{W}" height="{H}" fill="{bg}"/>')
    h.append(f'<text x="24" y="34" font-size="19" font-weight="700" fill="{fg}">{title}</text>')
    h.append(f'<text x="24" y="58" font-size="12" fill="{muted}">{sub}</text>')
    # 图例（引擎大类，两行排布）
    for i, (g, glabel) in enumerate(GROUP_LABEL[lang]):
        xx = 24 + (i % 3) * 366
        yy = 82 + (i // 3) * 22
        h.append(f'<rect x="{xx}" y="{yy}" width="14" height="11" rx="2" fill="{pal[g]}"/>')
        h.append(f'<text x="{xx+20}" y="{yy+10}" font-size="11.5" fill="{fg}">{glabel}</text>')
    # X 轴刻度
    for t in range(0, VMAX + 1, 100):
        x = BAR_X + t / VMAX * (BAR_MAX - BAR_X)
        h.append(f'<line x1="{x:.1f}" y1="{TOP-6}" x2="{x:.1f}" y2="{H-70}" stroke="{grid}" stroke-width="1"/>')
        h.append(f'<text x="{x:.1f}" y="{TOP-12}" font-size="11" fill="{muted}" text-anchor="middle">{t}</text>')
    h.append(f'<text x="{(BAR_X+BAR_MAX)/2:.0f}" y="{H-54}" font-size="12" fill="{muted}" text-anchor="middle">tok/s</text>')
    # 条形（按速度降序，最快在上）
    order = sorted(enumerate(rows), key=lambda z: -z[1][2])
    for rank, (_, (dev, eng, spd, note)) in enumerate(order):
        y = TOP + rank * ROWH
        bw = spd / VMAX * (BAR_MAX - BAR_X)
        col = pal[ENGINE_GROUP[eng]]
        cy = y + ROWH * 0.56
        h.append(f'<text x="{LBL_X-8}" y="{cy:.1f}" font-size="12" fill="{fg}" text-anchor="end">{dev} · {eng}</text>')
        h.append(f'<rect x="{BAR_X}" y="{y+3:.1f}" width="{bw:.1f}" height="{ROWH-9:.1f}" rx="4" fill="{col}" fill-opacity="0.9"/>')
        h.append(f'<text x="{BAR_X+bw+8:.1f}" y="{cy:.1f}" font-size="12" font-weight="700" fill="{col}">{spd:g}</text>')
    # 脚注
    foot = ('注：seppia 598/854 为 HumanEval 短提示峰值（非对话速度），未纳入；PRO 495（192GB）无 Qwen4 公开单流数字，未列入。数据 2026-12-06。'
            if lang == 'zh' else
            'Note: seppia 598/854 are HumanEval short-prompt peaks (not chat speed), excluded; no public Qwen4 single-stream figure for PRO 495 (192GB). Data 2026-12-06.')
    h.append(f'<text x="24" y="{H-42}" font-size="11" fill="{muted}">{foot}</text>')
    h.append(f'<text x="{W-24}" y="{H-14}" font-size="11" fill="{muted}" text-anchor="end">https://github.com/lifeidle/Qwen4-35B-A3B-Benchmarks</text>')
    h.append('</svg>')
    return '\n'.join(h)

for lang, rows, suffix in [('zh', ROWS, ''), ('en', ROWS_EN, '-en')]:
    for dark, dname in [(False, ''), (True, '-dark')]:
        name = f'speed-by-hardware{suffix}{dname}.svg'
        p = os.path.join(OUT, name)
        io.open(p, 'w', encoding='utf-8').write(draw(rows, lang, dark))
        print('written', name, os.path.getsize(p))
