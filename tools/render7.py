"""render6.py for Windows: Inter from Google Fonts (opsz 32 = Inter Display), bigger WhatsApp number, partial carousels.
Aquaphor Cyprus brand system v2. One master look for posts, carousel slides and stories.
usage: python render7.py [day ids...]   -> out7/<id>_post.jpg, _story.jpg, _s1.jpg ..."""
import sys, json, subprocess
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from content7 import DAYS

SRC = (HERE / "src").as_uri()
OUT = HERE / "out7"; OUT.mkdir(exist_ok=True)
PHONE = "80010220"
NAVY, BLUE, CYAN, GOLD = "#031E45", "#0A5BA8", "#5FE0FF", "#F4C95D"

DROP = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2C12 2 5 10.2 5 15a7 7 0 0 0 14 0c0-4.8-7-13-7-13z" fill="{c}"/></svg>'
PH = '<svg width="30" height="30" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z" fill="{c}"/></svg>'

def flake(x, y, r, o):
    arms = "".join(f'<line x1="{x}" y1="{y}" x2="{x + r * c:.1f}" y2="{y + r * s:.1f}"/>' for c, s in ((1,0),(.5,.866),(-.5,.866),(-1,0),(-.5,-.866),(.5,-.866)))
    return f'<g stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="{o}">{arms}</g>'

def festive(W, H, low=False):
    pts = [(930, 250, 16, .55), (1010, 420, 11, .4), (840, 520, 9, .35), (70, 330, 12, .4), (980, 700, 13, .4), (120, 600, 9, .3)]
    if H > 1400: pts += [(960, 1000, 14, .4), (90, 900, 11, .3)]
    star = f'<g transform="translate({W-150},{(175 if low else 90) if H<1400 else (300 if low else 190)})"><path d="M0-34 L9-10 34-10 14 6 22 32 0 16 -22 32 -14 6 -34-10 -9-10Z" fill="{GOLD}"/></g>'
    return f'<svg width="{W}" height="{H}" style="position:absolute;inset:0;z-index:5;pointer-events:none">{star}{"".join(flake(*p) for p in pts)}</svg>'

import unicodedata
def up(t):
    return "".join(ch for ch in unicodedata.normalize("NFD", t.upper()) if unicodedata.category(ch) != "Mn")

def base_css(W, H, acc):
    return f'''@import url("https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,100..900&display=block");
@font-face{{font-family:InterNum;src:url("{SRC}/Inter-Bold.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box;font-optical-sizing:none;font-variation-settings:"opsz" 14}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Inter,"DejaVu Sans",sans-serif;color:#fff;background:{NAVY};position:relative}}
.logo{{position:absolute;left:72px;width:270px;z-index:6}}
.kick{{display:inline-flex;align-items:center;gap:12px;font-weight:700;letter-spacing:.14em;font-size:24px;color:{acc}}}
h1{{font-family:Inter,sans-serif;font-variation-settings:"opsz" 32;font-weight:800;line-height:1.03;letter-spacing:-.022em;margin-top:18px}}
.en{{font-size:35px;font-weight:500;color:#D6EEFF;margin-top:16px;line-height:1.25}}
.body{{margin-top:22px;font-size:31px;font-weight:600;line-height:1.3}} .body i{{display:block;font-style:normal;font-weight:400;font-size:26px;color:#C4DDF2;margin-top:6px}}
.chips{{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}}
.chip{{background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.22);backdrop-filter:blur(6px);padding:12px 22px;border-radius:999px;font-size:26px;color:#D6EEFF}} .chip b{{color:#fff;font-weight:700}}
.cta{{margin-top:34px;display:inline-flex;align-items:center;gap:14px;padding:22px 38px;border-radius:999px;background:{acc};color:{NAVY};font-size:33px;font-weight:800}}
.foot{{position:absolute;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:700;padding-top:22px;border-top:1.5px solid rgba(255,255,255,.22);z-index:6}}
.foot span{{display:flex;align-items:center;gap:10px}}'''

def foot(acc, bottom):
    return f'<div class="foot" style="bottom:{bottom}px"><span>{DROP.format(s=32, c=acc)}Aquaphor Cyprus</span><span>{PH.format(c=acc)}{PHONE}</span></div>'

def textblock(c, acc, tsize):
    h = f'<div class="kick">{DROP.format(s=26, c=acc)}{up(c["kicker"])}</div>'
    h += f'<h1 style="font-size:{c.get("size", tsize)}px">{c["gr"]}</h1><div class="en">{c["en"]}</div>'
    if c.get("body"): h += f'<div class="body">{c["body"][0]}<i>{c["body"][1]}</i></div>'
    if c.get("chips"): h += '<div class="chips">' + "".join(f'<span class="chip"><b>{g}</b> · {e}</span>' for g, e in c["chips"]) + "</div>"
    if c.get("cta"): h += f'<div class="cta">{c["cta"]}</div>'
    return h

def hero(c, kind, x):
    """Full-bleed photo with a navy fade; all the copy sits bottom-left."""
    W, H = (1080, 1350) if kind == "post" else (1080, 1920)
    acc = GOLD if x else CYAN
    top = 60 if kind == "post" else 170
    bottom = 54 if kind == "post" else 270
    pad = 150 if kind == "post" else 380
    hp = c.get("hp", 800 if kind == "post" else 1120)
    css = base_css(W, H, acc) + f'''
body{{background:linear-gradient(180deg,{NAVY} 0%,#04295A 100%)}}
.ph{{position:absolute;left:0;top:0;width:{W}px;height:{hp}px;background:url("{SRC}/{c["photo"]}") {c.get("pos", "50% 50%")}/cover no-repeat}}
.sh{{position:absolute;left:0;top:0;width:{W}px;height:{hp + 2}px;background:linear-gradient(180deg,rgba(3,30,69,.74) 0%,rgba(3,30,69,0) 24%,rgba(3,30,69,0) 58%,rgba(3,30,69,.82) 86%,{NAVY} 100%)}}
.txt{{position:absolute;left:72px;right:72px;bottom:{pad}px;z-index:6}}'''
    body = f'<div class="ph"></div><div class="sh"></div><img class="logo" style="top:{top}px" src="{SRC}/aquaphor_en_white.png"><div class="txt">{textblock(c, acc, 88 if kind == "post" else 96)}</div>{foot(acc, bottom)}' + (festive(W, H) if x else "")
    return W, H, css, body

def slide(c, i, n, x, H=1350):
    """Carousel slide on brand navy: optional photo card, big number, one idea."""
    W = 1080; st = H > 1400
    acc = GOLD if x else CYAN
    css = base_css(W, H, acc) + f'''
body{{background:radial-gradient(120% 90% at 85% 10%,#0E63B4 0%,{BLUE} 28%,{NAVY} 75%)}}
.ring{{position:absolute;border-radius:50%;border:2px solid rgba(255,255,255,.10)}}
.pg{{position:absolute;right:72px;top:66px;font-size:26px;font-weight:700;color:#D6EEFF;z-index:6}}
.card{{position:absolute;left:72px;right:72px;top:170px;height:{c.get("ph", 500)}px;border-radius:36px;background:url("{SRC}/{c.get("photo", "")}") {c.get("pos", "50% 50%")}/cover no-repeat;box-shadow:0 30px 60px rgba(0,0,0,.35)}}
.num{{font-family:InterNum,Inter,sans-serif;font-weight:700;font-size:120px;line-height:.9;color:transparent;-webkit-text-stroke:3px {acc};margin-bottom:26px}}
.numbig{{position:absolute;left:60px;top:210px;font-family:Inter,sans-serif;font-variation-settings:"opsz" 32;font-weight:800;font-size:470px;line-height:.9;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:4px {acc};opacity:.95}}
.dropbig{{position:absolute;right:40px;top:250px;opacity:.16}}
.txt{{position:absolute;left:72px;right:72px;bottom:{520 if st else 170}px;z-index:6}}
.swipe{{position:absolute;right:72px;bottom:150px;font-size:26px;font-weight:700;color:{acc};z-index:7}}
.big{{font-size:60px;font-weight:800;margin-top:26px;display:flex;align-items:center;gap:18px}} .big small{{font-size:46px;font-weight:700;color:#fff;white-space:nowrap}}'''
    rings = '<div class="ring" style="width:620px;height:620px;right:-220px;top:-200px"></div><div class="ring" style="width:300px;height:300px;left:-110px;bottom:260px"></div>'
    t = ""
    if c.get("photo"): t += '<div class="card"></div>'
    inner = ""
    if c.get("num") and c.get("photo"): inner = f'<div class="num">{c["num"]}</div>'
    elif c.get("num"): t += f'<div class="numbig">{c["num"]}</div><div class="dropbig">{DROP.format(s=420, c="#fff")}</div>'
    elif not c.get("photo"): t += f'<div class="dropbig" style="right:auto;left:40px;top:170px;opacity:.9">{DROP.format(s=330, c=acc)}</div>'
    inner += textblock(c, acc, c.get("size", 76))
    if c.get("contact"):
        inner += f'<div class="big">{PH.format(c=acc)}80010220</div><div class="big">WhatsApp <small>+357 97 903057</small></div>'
    sw = ""
    pg = f'<div class="pg">{i}/{n}{" · Σύρετε →" if i < n else ""}</div>' if n > 1 else ""
    if st: t = t.replace("top:170px", "top:420px").replace("top:250px", "top:420px")
    body = f'{rings}<img class="logo" style="top:{170 if st else 60}px" src="{SRC}/aquaphor_en_white.png">{pg}{t}<div class="txt">{inner}</div>{sw}{foot(acc, 270 if st else 54)}' + (festive(W, H, True) if x else "")
    return W, H, css, body

def pages(d):
    x = d.get("x", False); out = []
    if "post" in d: out.append((f'{d["id"]}_post', slide(d["post"], 1, 1, x) if d["post"].get("plain") else hero(d["post"], "post", x)))
    if "story" in d: out.append((f'{d["id"]}_story', slide(d["story"], 1, 1, x, 1920) if d["story"].get("plain") else hero(d["story"], "story", x)))
    for i, s in enumerate(d.get("slides", []), 1):
        if s is None: continue   # unchanged slide, copied from v3
        out.append((f'{d["id"]}_s{i}', hero(s, "post", x) if s.get("cover") else slide(s, i, len(d["slides"]), x)))
    return out

def shoot(jobs):
    """Node Playwright takes the pictures (Python Playwright is not on this computer)."""
    lst = HERE / "jobs.json"; lst.write_text(json.dumps(jobs), encoding="utf-8")
    r = subprocess.run(["node", str(HERE / "shot.js"), str(lst)])
    lst.unlink()
    for j in jobs: Path(j["html"]).unlink()
    if r.returncode: sys.exit("screenshots failed")

def main(only):
    jobs = []
    for d in DAYS:
        if only and d["id"] not in only: continue
        for name, (W, H, css, body) in pages(d):
            f = HERE / f"tmp_{name}.html"
            f.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>', encoding="utf-8")
            jobs.append(dict(html=str(f), w=W, h=H, out=str(OUT / f"{name}.jpg")))
    shoot(jobs)
if __name__ == "__main__":
    main(sys.argv[1:])
