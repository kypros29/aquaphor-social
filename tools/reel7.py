"""Reels v4 (night check 30 Dec 2026): real photos with captions, then the brand end card.
Changes against reel6.py: the hook is fully visible in the first frame (no fade from black), hard cuts between scenes,
end card fades from navy, no photo repeated from the December Reels more than needed.
usage: python reel7.py <name> ...   -> out7/<name>.mp4"""
import sys, subprocess, os
from pathlib import Path
from PIL import Image
from render7 import HERE, SRC, NAVY, CYAN, DROP, PH, OUT, up, shoot
V = HERE / "vid"; V.mkdir(exist_ok=True)
ENC = ["-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", "-threads", "1"]

CSS = f'''@import url("https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,100..900&display=block");
*{{margin:0;padding:0;box-sizing:border-box;font-optical-sizing:none;font-variation-settings:"opsz" 14}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;position:relative}}
.logo{{position:absolute;left:72px;top:170px;width:290px}}
.top{{position:absolute;left:0;top:0;width:1080px;height:520px;background:linear-gradient(180deg,rgba(3,30,69,.80),rgba(3,30,69,0))}}
.bot{{position:absolute;left:0;bottom:0;width:1080px;height:1000px;background:linear-gradient(0deg,{NAVY} 0%,rgba(3,30,69,.88) 38%,rgba(3,30,69,0) 100%)}}
.cap{{position:absolute;left:72px;right:72px;bottom:400px}}
h1{{font-weight:800;font-variation-settings:"opsz" 32;font-size:104px;line-height:1.03;letter-spacing:-.022em}}
.en{{font-size:40px;font-weight:500;color:#D6EEFF;margin-top:18px;line-height:1.25}}
.kick{{display:flex;align-items:center;gap:12px;font-weight:700;letter-spacing:.14em;font-size:28px;color:{CYAN};margin-bottom:22px}}
.foot{{position:absolute;left:72px;right:72px;bottom:270px;display:flex;justify-content:space-between;font-size:30px;font-weight:700;padding-top:22px;border-top:1.5px solid rgba(255,255,255,.25)}}
.foot span{{display:flex;align-items:center;gap:10px}}
.body{{font-size:38px;font-weight:600;margin-top:34px;line-height:1.3}} .body i{{display:block;font-style:normal;font-weight:400;font-size:32px;color:#C4DDF2;margin-top:8px}}
.cta{{margin-top:44px;display:inline-flex;align-items:center;gap:16px;padding:28px 48px;border-radius:999px;background:{CYAN};color:{NAVY};font-size:54px;font-weight:800}}
.wa{{font-size:44px;font-weight:700;margin-top:28px;color:#fff}}'''
FOOT = f'<div class="foot"><span>{DROP.format(s=34, c=CYAN)}Aquaphor Cyprus</span><span>{PH.format(c=CYAN)}80010220</span></div>'
LOGO = f'<img class="logo" src="{SRC}/aquaphor_en_white.png">'
PIC = ("Στείλτε φωτογραφία του χώρου στο WhatsApp.", "Send us a photo of your space on WhatsApp.")

# scene: photo, x% and y% of the crop, part of the photo used, seconds, Greek, English
REELS = {
 "r_0103": dict(scenes=[("real_7508.jpg", 100, 60, .70, 2.8, "Νέα χρονιά,<br>λιγότερα άλατα", "New year, less limescale"),
                        ("real_0405.jpg", 0, 71, .72, 2.4, "Στην αυλή", "In the yard"),
                        ("real_2148.jpg", 50, 60, .95, 2.4, "Κάτω από<br>τον πάγκο", "Under the counter"),
                        ("real_7720.jpg", 100, 80, .85, 2.4, "Ή μέσα<br>στο σπίτι", "Or inside the house")],
   end=("Αποσκληρυντής · Softener", "Λιγότερα<br>άλατα σε όλο<br>το σπίτι", "Less limescale in the whole house", *PIC)),
 "r_0109": dict(scenes=[("real_2310.jpg", 45, 50, 1, 2.8, "Ώρα για<br>ανταλλακτικό<br>φίλτρο;", "Time for a replacement filter?"),
                        ("real_2431.jpg", 50, 50, 1, 2.4, "Σας θυμίζουμε<br>εμείς", "We remind you"),
                        ("real_0005.jpg", 100, 70, .85, 2.6, "Ερχόμαστε και<br>το αλλάζουμε", "We come and change it"),
                        ("krany.jpg", 58, 85, .80, 2.6, "Ή το παραγγέλνετε<br>online", "Or you order it online")],
   end=("Ανταλλακτικά · Replacements", "Εμείς<br>ή online", "We come to you, or you order online", "Όπως σας βολεύει.", "Whatever suits you.")),
 "r_0115": dict(scenes=[("real_2085.jpg", 0, 20, .85, 2.8, "Πριν φτάσει<br>το νερό στις<br>βρύσες", "Before the water reaches your taps"),
                        ("real_1671.jpg", 50, 50, 1, 2.6, "Προφίλτρο:<br>άμμος, σκουριά", "Pre-filter: sand, rust, particles"),
                        ("real_1264.jpg", 100, 100, .80, 2.6, "Αποσκληρυντής:<br>λιγότερα άλατα", "Softener: less limescale"),
                        ("real_2217.jpg", 50, 60, .95, 2.6, "Προστασία για<br>όλο το σπίτι", "Protection for the whole house")],
   end=("Κεντρική παροχή · Main supply", "Τι χρειάζεται<br>το δικό σας<br>σπίτι;", "What does your home need?", *PIC)),
 "r_0121": dict(scenes=[("real_6014.jpg", 40, 80, .90, 2.8, "Πού μπαίνει ο<br>αποσκληρυντής;", "Where does the softener go?"),
                        ("real_6188.jpg", 10, 80, .90, 2.4, "Στην ταράτσα", "On the roof"),
                        ("real_7254.jpg", 45, 90, .90, 2.4, "Στον κήπο", "In the garden"),
                        ("real_2217.jpg", 50, 60, .95, 2.4, "Σε ντουλάπι", "In a cabinet"),
                        ("real_1264.jpg", 100, 100, .80, 2.4, "Δίπλα στην<br>παροχή", "Next to the main supply")],
   end=("Εγκαταστάσεις · Installations", "Και στο<br>δικό σας<br>σπίτι;", "And in your home?", *PIC)),
 "r_0127": dict(scenes=[("real_0005.jpg", 100, 70, .85, 2.8, "Και μετά την<br>εγκατάσταση;", "And after the installation?"),
                        ("real_2310.jpg", 45, 50, 1, 2.4, "Σας θυμίζουμε<br>το ανταλλακτικό<br>φίλτρο", "We remind you about the replacement filter"),
                        ("real_5551.jpg", 45, 90, .95, 2.4, "Αλάτι για τον<br>αποσκληρυντή", "Salt for the softener"),
                        ("real_6777.jpg", 40, 65, .85, 2.4, "Και ερχόμαστε<br>για σέρβις", "And we come back for service")],
   end=("Σέρβις · After-sales", "Μαζί σας<br>και μετά", "With you after the installation", "Σέρβις και ανταλλακτικά φίλτρα, ή online.", "Service and replacement filters, or online.")),
}

def run(cmd):
    if subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + [str(c) for c in cmd]).returncode: sys.exit("ffmpeg failed")

def shots(name, r):
    files, jobs = {}, []
    def snap(key, h, bg="transparent"):
        f = HERE / f"tmp_{name}_{key}.html"
        f.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{background:{bg}}}</style></head><body>{h}</body></html>', encoding="utf-8")
        files[key] = V / f"{name}_{key}.png"
        jobs.append(dict(html=str(f), w=1080, h=1920, out=str(files[key]), png=True, clear=bg == "transparent"))
    base = f'<div class="top"></div><div class="bot"></div>{LOGO}{FOOT}'
    snap("base", base)
    for i, (*_x, gr, en) in enumerate(r["scenes"]):
        snap(f"c{i}", f'<div class="cap"><h1>{gr}</h1><div class="en">{en}</div></div>')
    k, gr, en, bg_, be = r["end"]
    snap("end", f'{LOGO}<div class="cap" style="bottom:520px"><div class="kick">{DROP.format(s=30, c=CYAN)}{up(k)}</div><h1 style="font-size:120px">{gr}</h1><div class="en">{en}</div>'
         f'<div class="body">{bg_}<i>{be}</i></div><div class="cta">{PH.format(c=NAVY)}80010220</div><div class="wa">WhatsApp +357 97 903057</div></div>{FOOT}',
         f"radial-gradient(120% 90% at 85% 10%,#0E63B4 0%,#0A5BA8 28%,{NAVY} 75%)")
    shoot(jobs); return files

def frame(p, x, y, z):
    """The whole 3:4 photo (or a part z of it, placed by x/y %) in the top 75%, melting into navy under the caption."""
    im = Image.open(p).convert("RGB"); w = min(im.width, im.height * 3 / 4) * z; h = w * 4 / 3
    l, t = (im.width - w) * x / 100, (im.height - h) * y / 100
    im = im.crop((round(l), round(t), round(l + w), round(t + h))).resize((2160, 2880), Image.LANCZOS)
    mask = Image.new("L", (1, 2880), 255)
    for k in range(900): mask.putpixel((0, 1980 + k), round(255 * (1 - k / 899) ** 1.3))
    out = Image.new("RGB", (2160, 3840), NAVY); out.paste(im, (0, 0), mask.resize((2160, 2880))); return out

def build(name):
    r = REELS[name]; f = shots(name, r); parts = []
    for i, (p, x, y, z, d, *_t) in enumerate(r["scenes"]):
        still = V / f"{name}_p{i}.jpg"; frame(HERE / "src" / p, x, y, z).save(still, quality=93)
        n = round(d * 30); out = V / f"{name}_s{i}.mp4"
        cap = "format=rgba" + ("" if i == 0 else ",fade=in:st=0.05:d=0.25:alpha=1")
        fc = (f"[0:v]zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30[z];[z][1:v]overlay[b];"
              f"[2:v]{cap}[c];[b][c]overlay,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]")
        run(["-i", still, "-loop", "1", "-framerate", "30", "-t", d, "-i", f["base"], "-loop", "1", "-framerate", "30", "-t", d, "-i", f[f"c{i}"],
             "-filter_complex", fc, "-map", "[o]", "-frames:v", n, "-an"] + ENC + ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out])
        parts.append(out)
    endv, tmp = V / f"{name}_end.mp4", V / f"{name}.tmp.mp4"
    run(["-loop", "1", "-framerate", "30", "-t", "3.4", "-i", f["end"], "-vf", f"fade=in:st=0:d=0.25:color=0x{NAVY[1:]},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"]
        + ENC + ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", endv])
    lst = V / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts + [endv]), encoding="utf-8")
    run(["-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", tmp])
    os.replace(tmp, OUT / f"{name}.mp4"); print("ok", name, flush=True)

if __name__ == "__main__":
    for n in sys.argv[1:] or REELS: build(n)
