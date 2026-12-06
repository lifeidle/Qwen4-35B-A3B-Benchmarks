# -*- coding: utf-8 -*-
"""用 Edge headless 把 README 顶部 SVG 渲染成 2x PNG（微信可分享，无损）。

先跑 gen_panorama_svg.py / gen_speed_chart.py 生成最新 SVG，再跑本脚本。
hero 图无生成器，直接由 assets/hero-*.svg 渲染。
"""
import os, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EDGE = r'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'

# (相对路径, SVG viewBox 宽, 高) —— 截图为 2 倍分辨率
JOBS = [
    ('assets/hero-light.svg', 1200, 300),
    ('assets/hero-dark.svg', 1200, 300),
    ('assets/decision/panorama.svg', 1000, 610),
    ('assets/decision/panorama-dark.svg', 1000, 610),
    ('assets/decision/speed-by-hardware.svg', 1120, 990),
    ('assets/decision/speed-by-hardware-dark.svg', 1120, 990),
    ('assets/decision/speed-by-hardware-en.svg', 1120, 990),
    ('assets/decision/speed-by-hardware-en-dark.svg', 1120, 990),
]

tmpdir = tempfile.mkdtemp(prefix='svg2png_')
for i, (rel, w, h) in enumerate(JOBS):
    src = os.path.join(ROOT, rel)
    out = os.path.splitext(src)[0] + '.png'
    url = 'file:///' + src.replace('\\', '/')
    cmd = [EDGE, '--headless', '--disable-gpu', '--hide-scrollbars', '--disable-extensions',
           '--no-first-run', f'--user-data-dir={os.path.join(tmpdir, str(i))}',
           '--force-device-scale-factor=2', f'--window-size={w},{h}',
           f'--screenshot={out}', url]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('PNG', rel, os.path.getsize(out))
