import sys, pathlib
sys.path.insert(0, '/home/claude/investeste-simplu-media/tools')
from playwright.sync_api import sync_playwright
import render
fmt = sys.argv[1]; out = sys.argv[2]
H = 1920 if fmt == 'tt' else 1350
css = render.TT if fmt == 'tt' else render.CSS
top = 270 if fmt == 'tt' else 110
ph = 720 if fmt == 'tt' else 680
fade0 = ph - 240 if fmt == 'tt' else ph - 260
pos = '62% 0%'
title = 'A murit Warren Buffett, la 96 de ani. <span class="accent">Uite de ce a fost cel mai mare investitor.</span>'
sub = 'Ce poți învăța de la el, cu bani puțini.'
dots = "".join(f'<div class="dot{" on" if k==0 else ""}"></div>' for k in range(9))
extra = f"""
.photo{{position:absolute;left:0;top:{top}px;width:1080px;height:{ph}px;z-index:0}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:{pos};filter:grayscale(1) contrast(1.12) brightness(.95)}}
.photo:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#141414 0px,rgba(20,20,20,0) 70px,rgba(20,20,20,0) {fade0}px,#141414 {ph}px)}}
.main{{justify-content:flex-end!important;padding-bottom:{60 if fmt=='tt' else 30}px}}
h1{{font-size:{92 if fmt=='tt' else 80}px!important}}
p{{color:#cfc9bd!important;font-size:{42 if fmt=='tt' else 38}px!important}}
.top{{color:#d6d0c2!important}}
"""
html = (f'<html><head><style>{css}{extra}</style></head><body style="background:#141414;color:#f3efe6">'
        f'<div class="photo"><img src="file:///tmp/claude-0/cov/wb.jpg"></div>'
        f'<div class="top"><span class="brand"><b class="mk">is</b>investește <b style="color:#f08a00">simplu</b></span><span>1/9</span></div>'
        f'<div class="main"><h1>{title}</h1><p style="margin-top:{30 if fmt=="tt" else 24}px">{sub}</p></div>'
        f'<div class="bottom"><div class="dots">{dots}</div><span>Glisează →</span></div></body></html>')
pathlib.Path('/tmp/claude-0/cov/c.html').write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width":1080,"height":H})
    pg.goto('file:///tmp/claude-0/cov/c.html'); pg.wait_for_timeout(400)
    pg.screenshot(path=out, type='jpeg', quality=92); b.close()
