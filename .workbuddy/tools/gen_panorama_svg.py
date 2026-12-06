# -*- coding: utf-8 -*-
"""从 assets/decision/data.json 画静态全景散点图（明/暗两版），供 README 顶部直接展示。
横轴=体积GB(对数)，纵轴=估算可比分=同侪位置×保真度。实心圆=主机构，菱形=补充机构。
"""
import json, io, os, math

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(io.open(os.path.join(ROOT, 'assets', 'decision', 'data.json'), encoding='utf-8'))
OUT = os.path.join(ROOT, 'assets', 'decision')

mi = {m['name']: m['index'] for m in D['baseModels']}
m_by = {m['name']: m['color'] for m in D['baseModels']}
def est(q): return mi[q['model']] * q['fidelity'] / 100.0

W, H = 1000, 610
L, R, T, B = 70, 980, 74, 500
LO, HI = 35, 100  # y 范围（补充机构低档保真度可低至 ~38 分，需留空间）

def sx(gb, log=True):
    lo, hi = (math.log10(5), math.log10(200)) if log else (5, 200)
    v = math.log10(max(gb, 5)) if log else gb
    return L + (v - lo) / (hi - lo) * (R - L)

def sy(v): return B - (v - LO) / (HI - LO) * (B - T)

def draw(dark):
    bg = '#0d1117' if dark else '#ffffff'
    fg = '#e6edf3' if dark else '#1f2328'
    muted = '#8b949e' if dark else '#656d76'
    grid = '#30363d' if dark else '#d8dee4'
    accent = '#82aaff' if dark else '#2563eb'
    h = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Model selection panorama: size vs estimated comparable score">']
    h.append(f'<rect width="{W}" height="{H}" fill="{bg}"/>')
    h.append(f'<text x="{L}" y="30" font-size="19" font-weight="700" fill="{fg}">选型全景：体积 × 估算质量（同侪位置 × 量化保真度）</text>')
    h.append(f'<text x="{L}" y="52" font-size="12" fill="{muted}">实心圆=主机构实测面板 · 菱形=补充机构面板 · 竖虚线=24GB 单卡显存上限 · 越靠右上=同体积质量越高</text>')
    # 横向网格 + Y 轴
    for v in range(35, 101, 5):
        y = sy(v)
        h.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="{grid}" stroke-width="1"/>')
        h.append(f'<text x="{L-10}" y="{y+4:.1f}" font-size="12" fill="{muted}" text-anchor="end">{v}</text>')
    # X 轴刻度（对数）
    ticks = [5, 8, 12, 16, 20, 24, 32, 48, 64, 96, 160]
    for t in ticks:
        x = sx(t)
        h.append(f'<line x1="{x:.1f}" y1="{B}" x2="{x:.1f}" y2="{B+6}" stroke="{muted}"/>')
        h.append(f'<text x="{x:.1f}" y="{B+22}" font-size="12" fill="{muted}" text-anchor="middle">{t}</text>')
    h.append(f'<text x="{(L+R)/2:.0f}" y="{B+44}" font-size="12.5" fill="{muted}" text-anchor="middle">权重体积 GB（对数轴）</text>')
    h.append(f'<text x="16" y="{(T+B)/2:.0f}" transform="rotate(-90 16 {(T+B)/2:.0f})" font-size="12.5" fill="{muted}" text-anchor="middle">估算可比分（四模型同侪位置 × 保真度）</text>')
    # 24GB 线
    x24 = sx(24)
    h.append(f'<line x1="{x24:.1f}" y1="{T}" x2="{x24:.1f}" y2="{B}" stroke="{accent}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    h.append(f'<text x="{x24+6:.1f}" y="{T+14}" font-size="12" fill="{accent}" font-weight="700">24GB</text>')
    # 按「模型 × 机构面板」分组，每组建一条线（Artificial Analysis 风格）
    groups = {}
    for q in D['quants']:
        key = q['model'] + '||' + q['panel']
        groups.setdefault(key, {'model': q['model'], 'panel': q['panel'],
                                'primary': q['primary'], 'pts': []})['pts'].append(q)
    for g in groups.values():
        pts = sorted(g['pts'], key=lambda z: z['gb'])
        if len(pts) < 2: continue
        col = m_by[g['model']]
        dash = ' stroke-dasharray="5 3"' if g['primary'] is False else ''
        opacity = .5 if g['primary'] is False else .8
        width = 1.6 if g['primary'] is False else 2.2
        coords = ' '.join(f'{sx(q["gb"]):.1f},{sy(est(q)):.1f}' for q in pts)
        h.append(f'<polyline points="{coords}" fill="none" stroke="{col}" stroke-opacity="{opacity}" stroke-width="{width}"{dash} stroke-linejoin="round"/>')
    # 点（主机构实心圆 / 补充机构菱形）
    for q in D['quants']:
        x, y = sx(q['gb']), sy(est(q))
        col = m_by[q['model']]
        if q['primary'] is not False:
            h.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{col}" fill-opacity="0.82" stroke="{bg}" stroke-width="1.2"/>')
        else:
            s = 5
            h.append(f'<polygon points="{x:.1f},{y-s:.1f} {x+s:.1f},{y:.1f} {x:.1f},{y+s:.1f} {x-s:.1f},{y:.1f}" fill="{col}" fill-opacity="0.72" stroke="{bg}" stroke-width="1.2"/>')
    # ---- 右下角静态彩色图例（GitHub README 的 <img> 不执行 JS，故用图例代替悬停） ----
    short_model = {
        'Qwen4-35B-A3B': '千问4-35B',
        'Qwen3.8-27B': '千问3.8-27B',
        'Inkling2 Mini': 'Inkling2 Mini',
        'Qwen3.8-Flash-Next': '千问3.8 Flash-Next',
    }
    short_prov = {
        'Unsloth Dynamic v3.1': 'Unsloth',
        'Unsloth Dynamic v3.1（ISTA 同协议复测）': 'Unsloth@ISTA',
        'ISTA-DASLab GSQ-RCO': 'ISTA GSQ',
        'KarLexAI KLX（个人仓库）': 'KLX',
        'superalesha（300任务+Agentic）': 'superalesha',
        'LookAtMyQuant（个人仓库）': 'LAMQ',
        'QUASAR-QAT': 'QUASAR',
    }
    lx, ly, lw = 655, 264, 312
    nlines = len(D['panels'])
    rowh = 20
    boxh = 34 + nlines * rowh + 8
    h.append('<rect x="%d" y="%d" width="%d" height="%d" rx="7" fill="%s" fill-opacity="0.94" stroke="%s" stroke-width="1"/>' % (lx-8, ly, lw, boxh, bg, grid))
    h.append('<text x="%d" y="%d" font-size="12" font-weight="700" fill="%s">图例 · 每条线 = 模型 × 量化机构</text>' % (lx, ly+19, fg))
    # 图例按模型聚合排序：Qwen4 → 27B → Inkling → Flash，同模型内主机构优先
    model_order = {'Qwen4-35B-A3B': 0, 'Qwen3.8-27B': 1, 'Inkling2 Mini': 2, 'Qwen3.8-Flash-Next': 3}
    panels_sorted = sorted(D['panels'],
                           key=lambda p: (model_order.get(p['model'], 9), 0 if p['primary'] else 1))
    for i, p in enumerate(panels_sorted):
        yy = ly + 34 + i * rowh
        col = m_by[p['model']]
        dash = ' stroke-dasharray="4 3"' if p['primary'] is False else ''
        sm = short_model.get(p['model'], p['model'])
        sp = short_prov.get(p['provider'], p['provider'])
        tiers = p['tiers']
        label = sm + ' × ' + sp + ' (' + str(tiers) + ')'
        h.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="2.4"%s/>' % (lx, yy-4, lx+26, yy-4, col, dash))
        h.append('<circle cx="%d" cy="%.1f" r="3" fill="%s"/>' % (lx+13, yy-4, col))
        h.append('<text x="%d" y="%.1f" font-size="11" fill="%s">%s</text>' % (lx+32, yy, fg, label))
    # 图注放底部（不再压在点上）；右下角标仓库地址
    h.append(f'<text x="{L}" y="{H-42}" font-size="11" fill="{muted}">图例框内：同色=同模型，实线=主机构 / 虚线=补充机构，括号为档数。每条线 = 同一模型同一机构的不同量化档（按体积连）。</text>')
    h.append(f'<text x="{L}" y="{H-18}" font-size="11" fill="{muted}">方向性估算，非实测绝对分。数据 2026-12-06。</text>')
    h.append(f'<text x="{W-20}" y="{H-18}" font-size="11" fill="{muted}" text-anchor="end">https://github.com/lifeidle/Qwen4-35B-A3B-Benchmarks</text>')
    h.append('</svg>')
    return '\n'.join(h)

for dark, name in [(False, 'panorama.svg'), (True, 'panorama-dark.svg')]:
    p = os.path.join(OUT, name)
    io.open(p, 'w', encoding='utf-8').write(draw(dark))
    print('written', p, 'bytes', os.path.getsize(p))
