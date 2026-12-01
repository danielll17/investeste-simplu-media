import json, sys, pathlib
from playwright.sync_api import sync_playwright

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:'Inter',sans-serif;background:#f3efe6;color:#141414;
 display:flex;flex-direction:column;padding:96px 88px;position:relative;overflow:hidden}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;
 background:radial-gradient(circle,rgba(240,138,0,.18),transparent 65%);top:-300px;right:-350px}
.top{display:flex;justify-content:space-between;font-size:30px;color:#9a958a;font-weight:500;z-index:1}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;z-index:1}
.num{font-size:150px;font-weight:800;color:#f08a00;line-height:1;margin-bottom:28px}
h1{font-size:104px;font-weight:800;line-height:1.02;letter-spacing:-3px}
h2{font-size:78px;font-weight:800;line-height:1.08;letter-spacing:-2px;margin-bottom:40px}
p{font-size:44px;line-height:1.35;color:#5b574f;font-weight:400}
.accent{color:#f08a00}
.cta{margin-top:56px;display:inline-block;background:#f08a00;color:#fff;font-weight:800;
 font-size:46px;padding:30px 48px;border-radius:24px;align-self:flex-start}
.bottom{display:flex;justify-content:space-between;align-items:center;font-size:28px;color:#9a958a;z-index:1}
.dots{display:flex;gap:12px}.dot{width:14px;height:14px;border-radius:50%;background:#d6d0c2}
.dot.on{background:#f08a00;width:40px;border-radius:7px}
.brand{display:flex;align-items:center;gap:14px;color:inherit;font-weight:700;font-size:32px}.mk{display:inline-flex;width:48px;height:48px;border-radius:13px;background:#f08a00;color:#fff;font-weight:900;font-size:28px;align-items:center;justify-content:center}
.disc{font-size:26px;color:#9a958a;margin-top:40px}
"""

def slide_html(s, i, n, handle, css, swipe_on=True):
    dots = "".join(f'<div class="dot{" on" if k==i else ""}"></div>' for k in range(n))
    if s["type"] == "cover":
        body = f'<h1>{s["title"]}</h1><p style="margin-top:40px">{s["sub"]}</p>'
    elif s["type"] == "text":
        body = f'<h2>{s["title"]}</h2><p>{s["text"]}</p>'
    elif s["type"] == "step":
        body = f'<div class="num">{s["num"]}</div><h2>{s["title"]}</h2><p>{s["text"]}</p>'
    else:
        body = (f'<h2>{s["title"]}</h2><p>{s["text"]}</p>'
                f'<div class="cta">{s["cta"]}</div><div class="disc">{s["disc"]}</div>')
    cover = ' style="background:#141414;color:#f3efe6"' if s["type"]=="cover" else ""
    swipe = "Glisează →" if (i < n-1 and swipe_on) else ""
    return (f'<html><head><style>{css}</style></head><body{cover}><div class="glow"></div>'
            f'<div class="top"><span class="brand"><b class="mk">is</b>investește <b style="color:#f08a00">simplu</b></span><span>{i+1}/{n}</span></div>'
            f'<div class="main">{body}</div>'
            f'<div class="bottom"><div class="dots">{dots}</div><span>{swipe}</span></div></body></html>')

TT = CSS.replace('height:1350px','height:1920px').replace('padding:96px 88px','padding:180px 120px 420px 88px')

def main(spec_path, out_dir, fmt="ig"):
    css, h = (TT, 1920) if fmt in ("tt","reel") else (CSS, 1350)
    spec = json.loads(pathlib.Path(spec_path).read_text())
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width":1080,"height":h})
        for i, s in enumerate(slides):
            pg.set_content(slide_html(s, i, len(slides), spec["handle"], css, fmt != "reel"))
            pg.wait_for_timeout(150)
            pg.screenshot(path=str(out/f"slide_{i+1}.png"))
        b.close()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "ig")
