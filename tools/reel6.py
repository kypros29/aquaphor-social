"""Branded reels from real footage: captions over the video, then a brand end card.
usage: python3 reel5.py <name>"""
import sys, asyncio, subprocess, os
from pathlib import Path
from playwright.async_api import async_playwright
from render6 import SRC, NAVY, CYAN, DROP, PH, up

HERE = Path(__file__).parent; V = HERE / "vid"; OUT = HERE / "out5"
ENC = ["-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30"]

REELS = {
 "r_1208": dict(src="IMG_4528.mov", speed=0.75, cut=(0, 7.5),
   caps=[(0.2, 6.2, "Αυτό κράτησε<br>το φίλτρο", "What the filter held back before it reached your taps"),
         (6.5, 10.0, "Και αυτό είναι<br>το καινούργιο", "And this is the new replacement filter")],
   end=("Ανταλλακτικά · Replacements", "Ώρα για<br>αλλαγή;", "Time for a change?", "Ερχόμαστε εμείς ή το παραγγέλνετε online.", "We come to you, or you order it online.")),
 "r_1210": dict(src="IMG_2219.mov", speed=1.0, cut=(0, 7.3),
   caps=[(0.2, 2.5, "Τι κρύβει αυτό<br>το ντουλάπι;", "What's inside this cabinet?"),
         (2.9, 7.2, "Αποσκληρυντής<br>+ προφίλτρο", "Softener + pre-filter: protection for the whole house")],
   end=("Όλο το σπίτι · Whole house", "Λιγότερα άλατα<br>σε κάθε βρύση", "Less limescale at every tap", "Το εγκαθιστούμε εμείς.", "We install it for you.")),
}

CSS = f'''*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;position:relative}}
.logo{{position:absolute;left:72px;top:170px;width:290px}}
.top{{position:absolute;left:0;top:0;width:1080px;height:520px;background:linear-gradient(180deg,rgba(3,30,69,.80),rgba(3,30,69,0))}}
.bot{{position:absolute;left:0;bottom:0;width:1080px;height:1000px;background:linear-gradient(0deg,{NAVY} 0%,rgba(3,30,69,.88) 38%,rgba(3,30,69,0) 100%)}}
.cap{{position:absolute;left:72px;right:72px;bottom:400px}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-weight:800;font-size:104px;line-height:1.03;letter-spacing:-.022em}}
.en{{font-size:40px;font-weight:500;color:#D6EEFF;margin-top:18px;line-height:1.25}}
.kick{{display:flex;align-items:center;gap:12px;font-weight:700;letter-spacing:.14em;font-size:28px;color:{CYAN};margin-bottom:22px}}
.foot{{position:absolute;left:72px;right:72px;bottom:270px;display:flex;justify-content:space-between;font-size:30px;font-weight:700;padding-top:22px;border-top:1.5px solid rgba(255,255,255,.25)}}
.foot span{{display:flex;align-items:center;gap:10px}}
.body{{font-size:38px;font-weight:600;margin-top:34px;line-height:1.3}} .body i{{display:block;font-style:normal;font-weight:400;font-size:32px;color:#C4DDF2;margin-top:8px}}
.cta{{margin-top:44px;display:inline-flex;align-items:center;gap:16px;padding:28px 48px;border-radius:999px;background:{CYAN};color:{NAVY};font-size:54px;font-weight:800}}
.wa{{font-size:36px;font-weight:600;margin-top:26px;color:#D6EEFF}}'''
FOOT = f'<div class="foot"><span>{DROP.format(s=34, c=CYAN)}Aquaphor Cyprus</span><span>{PH.format(c=CYAN)}80010220</span></div>'
LOGO = f'<img class="logo" src="{SRC}/aquaphor_en_white.png">'

def html(body, bg="transparent"):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{background:{bg}}}</style></head><body>{body}</body></html>'

async def shots(name, r):
    files = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        async def snap(key, h, bg="transparent"):
            f = HERE / f"tmp_{name}_{key}.html"; f.write_text(html(h, bg))
            await pg.goto(f.as_uri()); await pg.wait_for_load_state("networkidle")
            out = V / f"{name}_{key}.png"
            await pg.screenshot(path=str(out), type="png", omit_background=(bg == "transparent")); f.unlink(); files[key] = out
        await snap("base", f'<div class="top"></div><div class="bot"></div>{LOGO}{FOOT}')
        for i, (a, z, gr, en) in enumerate(r["caps"]):
            await snap(f"c{i}", f'<div class="cap"><h1>{gr}</h1><div class="en">{en}</div></div>')
        k, gr, en, bg_, be = r["end"]
        end = (f'{LOGO}<div class="cap" style="bottom:520px"><div class="kick">{DROP.format(s=30, c=CYAN)}{up(k)}</div><h1 style="font-size:124px">{gr}</h1><div class="en">{en}</div>'
               f'<div class="body">{bg_}<i>{be}</i></div><div class="cta">{PH.format(c=NAVY)}80010220</div><div class="wa">WhatsApp +357 97 903057</div></div>{FOOT}')
        await snap("end", end, f"radial-gradient(120% 90% at 85% 10%,#0E63B4 0%,#0A5BA8 28%,{NAVY} 75%)")
        await b.close()
    return files

def run(cmd):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + cmd)
    if r.returncode: sys.exit("ffmpeg failed")

def build(name):
    r = REELS[name]; f = asyncio.run(shots(name, r))
    a, z = r["cut"]; sp = r["speed"]
    main, endv, tmp = V / f"{name}_main.mp4", V / f"{name}_end.mp4", V / f"{name}.tmp.mp4"
    ins = ["-ss", str(a), "-t", str(z - a), "-i", str(V / r["src"]), "-i", str(f["base"])]
    fc = f"[0:v]setpts=PTS/{sp},fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=saturation=1.08:contrast=1.04[v0];[v0][1:v]overlay[v1]"
    last = "v1"
    for i, (t0, t1, *_r) in enumerate(r["caps"]):
        ins += ["-i", str(f[f"c{i}"])]
        fc += f";[{i + 2}:v]format=rgba,fade=in:st={t0}:d=0.35:alpha=1,fade=out:st={t1 - 0.3}:d=0.3:alpha=1[c{i}];[{last}][c{i}]overlay=enable='between(t,{t0},{t1})'[o{i}]"
        ins[-2:-2] = ["-loop", "1", "-t", str((z - a) / sp)]
        last = f"o{i}"
    run(ins + ["-filter_complex", fc, "-map", f"[{last}]", "-an"] + ENC + [str(main)])
    run(["-framerate", "30", "-i", str(f["end"]), "-vf", "format=yuv420p,loop=-1:1,trim=duration=3.2,fade=in:st=0:d=0.3"] + ENC + [str(endv)])
    lst = V / f"{name}.txt"; lst.write_text(f"file '{main}'\nfile '{endv}'\n")
    run(["-f", "concat", "-safe", "0", "-i", str(lst), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(tmp)])
    os.replace(tmp, OUT / f"{name}.mp4"); print("ok", name)

PHOTO = {
 "r_1215": dict(scenes=[("full-image_kitchen-eco_4k_s.jpg", "62%", 3.0, "3 λάθη με τα<br>φίλτρα νερού", "3 common water-filter mistakes"),
                        ("pro_dwm101s.jpg", "62%", 2.8, "1. Ξεχνάτε το<br>ανταλλακτικό φίλτρο", "Forgetting the replacement filter"),
                        ("katalog_Morion_101s_final_4k_s.jpg", "50%", 2.8, "2. Λάθος φίλτρο<br>για το νερό σας", "The wrong filter for your water"),
                        ("real_0005.jpg", "60%", 2.8, "3. Εγκατάσταση<br>χωρίς τεχνικό", "Installing without a technician")],
   end=("Συμβουλή · Tip", "Εμείς<br>φροντίζουμε<br>για όλα", "We take care of it all", "Εγκατάσταση, σέρβις και ανταλλακτικά φίλτρα.", "Installation, service and replacement filters.")),
 "r_1217": dict(scenes=[("krany_Morion_101s_cover_4k_s.jpg", "50%", 3.0, "Ποιο φίλτρο<br>μου ταιριάζει;", "Which filter is right for me?"),
                        ("katalog_ECO_Pro_final_4k_s.jpg", "72%", 3.0, "Καλύτερη γεύση<br>στο πόσιμο νερό", "Better taste: an under-sink filter"),
                        ("katalog_Morion_101s_final_4k_s.jpg", "50%", 3.0, "Το πιο λεπτό<br>φιλτράρισμα", "The finest filtration: reverse osmosis"),
                        ("pro_a800.jpg", "80%", 3.0, "Λιγότερα άλατα<br>σε όλο το σπίτι", "Less limescale everywhere: a softener")],
   end=("Ερώτηση · Question", "Δεν είστε<br>σίγουροι;", "Not sure?", "Ρωτήστε μας και σας λέμε τι σας ταιριάζει.", "Ask us and we'll tell you what fits.")),
 "r_1222": dict(scenes=[("real_5997.jpg", "50%", 3.0, "Ο αποσκληρυντής<br>χωράει παντού", "A softener fits anywhere"),
                        ("real_7254.jpg", "50%", 2.4, "Στον κήπο", "In the garden"),
                        ("real_6188.jpg", "50%", 2.4, "Στην ταράτσα", "On the roof"),
                        ("real_2217.jpg", "50%", 2.4, "Σε ένα ντουλάπι", "In a cabinet"),
                        ("real_1264.jpg", "50%", 2.4, "Σε μια γωνιά<br>του σπιτιού", "In a corner of the house")],
   end=("Εγκαταστάσεις · Installations", "Και στο<br>δικό σας<br>σπίτι", "And in your home too", "Βρίσκουμε μαζί τη σωστή θέση.", "Together we find the right spot.")),
}

def build_photos(name):
    r = PHOTO[name]; rr = dict(caps=[(0, 0, g, e) for (_p, _x, _d, g, e) in r["scenes"]], end=r["end"])
    f = asyncio.run(shots(name, rr)); parts = []
    from PIL import Image
    for i, (p, x, d, g, e) in enumerate(r["scenes"]):
        im = Image.open(HERE / "src" / p).convert("RGB"); sc = max(1296 / im.width, 2304 / im.height)   # 1.2x canvas for a slow push-in
        im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        left = round((im.width - 1296) * float(x.strip("%")) / 100); im = im.crop((left, (im.height - 2304) // 2, left + 1296, (im.height - 2304) // 2 + 2304))
        still = V / f"{name}_p{i}.jpg"; im.save(still, quality=93)
        n = round(d * 30); out = V / f"{name}_s{i}.mp4"
        fc = (f"[0:v]scale=w='1296-216*n/{n}':h=-2:eval=frame,crop=1080:1920[z];[z][1:v]overlay[b];"
              f"[2:v]format=rgba,fade=in:st=0.15:d=0.35:alpha=1[c];[b][c]overlay,fade=in:st=0:d=0.25,format=yuv420p[o]")
        fc = (f"[0:v]zoompan=z='1+0.12*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30[z];[z][1:v]overlay[b];"
              f"[2:v]format=rgba,fade=in:st=0.15:d=0.35:alpha=1[c];[b][c]overlay,fade=in:st=0:d=0.25,format=yuv420p[o]")
        run(["-i", str(still), "-loop", "1", "-t", str(d), "-i", str(f["base"]), "-loop", "1", "-t", str(d), "-i", str(f[f"c{i}"]),
             "-filter_complex", fc, "-map", "[o]", "-t", str(d), "-an"] + ENC + [str(out)])
        parts.append(out)
    endv, tmp = V / f"{name}_end.mp4", V / f"{name}.tmp.mp4"
    run(["-framerate", "30", "-i", str(f["end"]), "-vf", "format=yuv420p,loop=-1:1,trim=duration=3.2,fade=in:st=0:d=0.3"] + ENC + [str(endv)])
    lst = V / f"{name}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts + [endv]))
    run(["-f", "concat", "-safe", "0", "-i", str(lst), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(tmp)])
    os.replace(tmp, OUT / f"{name}.mp4"); print("ok", name)

PHOTO = {
 "r_0103": dict(scenes=[("real_5997.jpg", "50%", 3.0, "Νέα χρονιά,<br>λιγότερα άλατα", "New year, less limescale"),
                        ("real_1408.jpg", "50%", 2.6, "Στην ταράτσα", "On the roof"),
                        ("real_7254.jpg", "50%", 2.6, "Στον κήπο", "In the garden"),
                        ("real_2217.jpg", "50%", 2.6, "Σε ντουλάπι", "In a cabinet"),
                        ("real_7720.jpg", "50%", 2.6, "Σε μια γωνιά<br>του σπιτιού", "In a corner of the house")],
   end=("Αποσκληρυντής · Softener", "Λιγότερα<br>άλατα σε όλο<br>το σπίτι", "Less limescale in the whole house", "Το εγκαθιστούμε εμείς.", "We install it for you.")),
 "r_0109": dict(scenes=[("real_2310.jpg", "50%", 3.0, "Ώρα για<br>ανταλλακτικό<br>φίλτρο;", "Time for a replacement filter?"),
                        ("real_2431.jpg", "50%", 2.8, "Σας θυμίζουμε<br>εμείς", "We remind you"),
                        ("real_0005.jpg", "55%", 2.8, "Ερχόμαστε και<br>το αλλάζουμε", "We come and change it"),
                        ("krany_Morion_101s_cover_4k_s.jpg", "50%", 2.8, "Ή το παραγγέλνετε<br>online", "Or you order it online")],
   end=("Ανταλλακτικά · Replacements", "Εμείς<br>ή online", "We come to you, or you order online", "Όπως σας βολεύει.", "Whatever suits you.")),
 "r_0115": dict(scenes=[("real_1671.jpg", "50%", 3.0, "Πριν φτάσει<br>το νερό στις<br>βρύσες", "Before the water reaches your taps"),
                        ("real_6777.jpg", "50%", 2.8, "Προφίλτρο:<br>άμμος, σκουριά", "Pre-filter: sand, rust, particles"),
                        ("real_1264.jpg", "50%", 2.8, "Αποσκληρυντής:<br>λιγότερα άλατα", "Softener: less limescale"),
                        ("real_2217.jpg", "50%", 2.8, "Προστασία για<br>όλο το σπίτι", "Protection for the whole house")],
   end=("Κεντρική παροχή · Main supply", "Από την<br>είσοδο του<br>νερού", "From where the water comes in", "Πραγματικές εγκαταστάσεις μας στην Κύπρο.", "Real installations of ours in Cyprus.")),
 "r_0121": dict(scenes=[("real_6014.jpg", "50%", 3.0, "Χωράει<br>παντού", "A softener fits anywhere"),
                        ("real_5997.jpg", "50%", 2.6, "Σε βεράντα", "On a veranda"),
                        ("real_1408.jpg", "50%", 2.6, "Στην ταράτσα", "On the roof"),
                        ("real_7254.jpg", "50%", 2.6, "Στον κήπο", "In the garden"),
                        ("real_1264.jpg", "50%", 2.6, "Δίπλα στην<br>παροχή", "Next to the main supply")],
   end=("Εγκαταστάσεις · Installations", "Και στο<br>δικό σας<br>σπίτι", "And in your home too", "Βρίσκουμε μαζί τη σωστή θέση.", "Together we find the right spot.")),
 "r_0127": dict(scenes=[("real_2217.jpg", "50%", 3.0, "Βρίσκουμε τη<br>σωστή θέση", "We find the right spot"),
                        ("real_0005.jpg", "55%", 2.8, "Το εγκαθιστούμε<br>εμείς", "We install it"),
                        ("real_5551.jpg", "50%", 2.8, "Αλάτι για τον<br>αποσκληρυντή", "Salt for the softener"),
                        ("real_7720.jpg", "50%", 2.8, "Και ερχόμαστε<br>για σέρβις", "And we come back for service")],
   end=("Σέρβις · After-sales", "Μαζί σας<br>και μετά", "With you after the installation", "Σέρβις, ανταλλακτικά φίλτρα, ή online.", "Service, replacement filters, or order online.")),
}

if __name__ == "__main__":
    for n in sys.argv[1:]: (build_photos if n in PHOTO else build)(n)
