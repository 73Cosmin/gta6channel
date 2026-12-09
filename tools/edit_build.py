#!/usr/bin/env python3
"""GTA EDIT builder (owner 2026-11-28: '/edit - ich will Edits genau in diesem Stil', ref tiktok @hoboedits1 'best mission..?'
3.3M views / 679K likes, 21 s). Style of the reference:
  * 4:3 landscape 1440x1080 60 fps, cinematic dark teal/orange grade;
  * hard beat cuts (~1 per bar early, longer holds later), XFADE transitions: white flash / whip blur / zoom;
  * every shot moves: slow punch-in zoom + slight camera TILT (rotation, black corners show) + optional shake;
  * GTA WANTED-STAR HUD top-right that climbs (1 -> 6 stars) as the edit escalates + small red icons;
  * red/blue POLICE-LIGHT glow bleeding in from the top edge, pulsing on the beat;
  * lyric/impact WORDS in the GTA 'Pricedown' font (white, dark outline) e.g. 'down', 'wanted' + stars;
  * MATCH CUT to official artwork of the same character/pose (brand/artwork) and back to gameplay;
  * music only (owner can swap to the trending sound in-app), ends on a black end card ('MADE BY ...').

Usage: python3 tools/edit_build.py media/configs/<date>_edit_<slug>.json
config:
{
 "out": "media/edits/<date>_edit_<slug>.mp4",
 "size": [1440, 1080], "fps": 60,
 "music": "media/music/phonk_mentality_01.mp3", "music_start": 0.0,
 "grade": "teal_orange",                 # teal_orange | warm | cold | none
 "lights": true,                          # police glow on top edge
 "end_card": ["MADE BY", "NE0N"], "end_secs": 2.0,
 "segments": [
   {"src": "media/raw/clips/x.mp4", "a": 3.0, "dur": 1.05, "speed": 1.0,
    "zoom": [1.0, 1.12], "x": 0.5, "y": 0.5, "tilt": [-2, 1.5], "shake": 0,
    "gamma": 1.0, "stars": 1, "word": {"text": "down", "t": [0.1, 0.9], "size": 120},
    "trans": "flash"},                    # transition INTO this segment: cut | flash | whip | zoom | fade
   {"src": "brand/artwork/Jason_and_Lucia_Robbery.jpg", "dur": 1.6, "crop": [0, 0.3, 1, 0.75],
    "zoom": [1.0, 1.08], "stars": 4, "word": {"text": "wanted", "stars": 4}, "trans": "whip"}
 ]
}
Images (jpg/png) are used as still frames (artwork match cuts); "crop" = [x0, y0, x1, y1] fractions.
The Pricedown font is NOT in the repo (Typodermic EULA: no redistribution) - it is downloaded to /tmp on first use.
"""
import json, math, os, subprocess, sys, tempfile, zipfile, io, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brandmark import video_mark   # channel watermark (owner 2026-11-28)

C = json.load(open(sys.argv[1]))
W, H = C.get("size", [1440, 1080]); FPS = C.get("fps", 60)
tmp = tempfile.mkdtemp(prefix="edit_")
TT8 = "brand/fonts/TikTokSans-800.ttf"


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def pricedown():
    p = "/tmp/pricedown/Pricedown Bl.otf"
    if not os.path.exists(p):
        os.makedirs("/tmp/pricedown", exist_ok=True)
        req = urllib.request.Request("https://dl.dafont.com/dl/?f=pricedown", headers={"User-Agent": "Mozilla/5.0"})
        zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req).read())).extractall("/tmp/pricedown")
    return p


# ---------- overlay PNGs ----------
def star(d, cx, cy, r, fill, outline):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=3)


def hud_png(n, total=6):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = H * 0.026; gap = r * 2.15; x0 = W - 40 - gap * (total - 1) - r; y = 44 + r
    for k in range(total):
        filled = k >= total - n
        star(d, x0 + k * gap, y, r, (255, 255, 255, 255) if filled else (0, 0, 0, 60), None if filled else (255, 255, 255, 70))
    # small red icons under the stars (like the reference), count grows with the stars
    ic = min(3, max(0, n - 1)); ir = r * 0.62
    for k in range(ic):
        cx = W - 40 - r - k * ir * 2.5; cy = y + r + ir + 10
        d.ellipse((cx - ir, cy - ir, cx + ir, cy + ir), fill=(130, 14, 14, 235))
    return im.filter(ImageFilter.GaussianBlur(0.4))


def lights_png(phase):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = im.load()
    red, blue = ((230, 20, 30), (25, 60, 240)) if phase == 0 else ((25, 60, 240), (230, 20, 30))
    gh = int(H * 0.22)
    g = Image.new("RGBA", (W, gh), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(gh):
        a = int(120 * (1 - y / gh) ** 2.4)
        for half, col in ((0, red), (1, blue)):
            gd.line((half * W // 2, y, half * W // 2 + W // 2, y), fill=col + (a,))
    g = g.filter(ImageFilter.GaussianBlur(40)); im.alpha_composite(g, (0, 0))
    return im


def word_png(text, size=130, stars=0):
    f = ImageFont.truetype(pricedown(), size)
    tw = f.getbbox(text)[2]; th = int(size * 1.25)
    sh = int(size * 0.75) if stars else 0
    im = Image.new("RGBA", (int(tw + 60), th + sh + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((30, 20), text, font=f, fill=(255, 255, 255, 255), stroke_width=max(4, size // 18), stroke_fill=(20, 10, 20, 255))
    for k in range(stars):
        star(d, im.width / 2 + (k - (stars - 1) / 2) * size * 0.42, 20 + th + sh * 0.35, size * 0.19, (255, 255, 255, 255), None)
    sh_im = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh_im.paste((0, 0, 0, 140), (0, 0), im.split()[3])
    out = Image.new("RGBA", (im.width + 12, im.height + 12), (0, 0, 0, 0))
    out.alpha_composite(sh_im.filter(ImageFilter.GaussianBlur(5)), (8, 10)); out.alpha_composite(im, (0, 0))
    return out


GRADES = {
    "teal_orange": "eq=contrast=1.12:saturation=1.15:gamma={g},colorbalance=rs=.06:gs=-.01:bs=-.08:rh=-.05:bh=.07",
    "warm": "eq=contrast=1.1:saturation=1.1:gamma={g},colorbalance=rs=.08:bs=-.07",
    "cold": "eq=contrast=1.1:saturation=1.05:gamma={g},colorbalance=bs=.08:rs=-.04",
    "none": "eq=gamma={g}",
}

# ---------- segments ----------
hud_cache, seg_files, durs = {}, [], []
L0 = os.path.join(tmp, "l0.png"); L1 = os.path.join(tmp, "l1.png")
if C.get("lights", True):
    lights_png(0).save(L0); lights_png(1).save(L1)
for i, s in enumerate(C["segments"]):
    dur = float(s["dur"]); sp = float(s.get("speed", 1.0)); g = s.get("gamma", 1.0)
    z0, z1 = s.get("zoom", [1.0, 1.08]); t0, t1 = s.get("tilt", [0, 0]); shake = s.get("shake", 0)
    is_img = s["src"].lower().endswith((".jpg", ".jpeg", ".png"))
    inp = []
    if is_img:
        im = Image.open(s["src"]).convert("RGB")
        if s.get("crop"):
            x0, y0, x1, y1 = s["crop"]; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
        p = os.path.join(tmp, f"still{i}.png"); im.save(p)
        inp = ["-loop", "1", "-framerate", FPS, "-t", f"{dur:.3f}", "-i", p]; pre = ""
    else:
        inp = ["-ss", f"{s.get('a', 0):.3f}", "-t", f"{dur * sp + 0.05:.3f}", "-i", s["src"]]
        pre = f"setpts=PTS/{sp}," if sp != 1 else ""
    # 2x cover canvas -> per-frame zoom via zoompan (frame-accurate), tilt via rotate, shake via crop jitter
    nfr = max(1, int(round(dur * FPS)))
    zexpr = f"{z0}+({z1}-{z0})*on/{nfr}"
    sx, sy = s.get("x", 0.5), s.get("y", 0.5)
    vf = (f"{pre}fps={FPS},scale={2 * W}:{2 * H}:force_original_aspect_ratio=increase:flags=lanczos,crop={2 * W}:{2 * H},"
          f"zoompan=z='{zexpr}':x='(iw-iw/zoom)*{sx}':y='(ih-ih/zoom)*{sy}':d=1:s={W}x{H}:fps={FPS},"
          f"rotate=a='({t0}+({t1}-{t0})*t/{dur:.3f})*PI/180':fillcolor=black,")
    if shake:
        vf += f"pad={W + 2 * shake}:{H + 2 * shake}:{shake}:{shake},crop={W}:{H}:'{shake}+{shake}*sin(t*37)':'{shake}+{shake}*cos(t*29)',"
    vf += GRADES[C.get("grade", "teal_orange")].format(g=g) + ",unsharp=5:5:0.6,format=yuv420p"
    raw = os.path.join(tmp, f"r{i:02d}.mp4")
    run("ffmpeg", "-v", "error", "-y", *inp, "-vf", vf, "-t", f"{dur:.3f}", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "14", raw)
    # overlays: lights (pulse on 0.5 s beat), wanted HUD, word
    ov_in, fg, cur, k = [], [], "0:v", 1
    if C.get("lights", True):
        ov_in += ["-loop", "1", "-i", L0, "-loop", "1", "-i", L1]
        fg.append(f"[{cur}][{k}:v]overlay=0:0:shortest=1:enable='lt(mod(t,0.5),0.25)'[a{k}]"); cur = f"a{k}"; k += 1
        fg.append(f"[{cur}][{k}:v]overlay=0:0:shortest=1:enable='gte(mod(t,0.5),0.25)'[a{k}]"); cur = f"a{k}"; k += 1
    n = s.get("stars", 0)
    if n:
        hp = hud_cache.get(n)
        if not hp:
            hp = os.path.join(tmp, f"hud{n}.png"); hud_png(n).save(hp); hud_cache[n] = hp
        ov_in += ["-loop", "1", "-i", hp]; fg.append(f"[{cur}][{k}:v]overlay=0:0:shortest=1[a{k}]"); cur = f"a{k}"; k += 1
    if s.get("word"):
        wd = s["word"]; wp = os.path.join(tmp, f"w{i}.png")
        wi = word_png(wd["text"], wd.get("size", 130), wd.get("stars", 0)); wi.save(wp)
        wt = wd.get("t", [0, dur]); wy = int(wd.get("y", 0.42) * H - wi.height / 2)
        ov_in += ["-loop", "1", "-i", wp]
        fg.append(f"[{cur}][{k}:v]overlay=(W-w)/2:{wy}:shortest=1:enable='between(t,{wt[0]},{wt[1]})'[a{k}]"); cur = f"a{k}"; k += 1
    seg = os.path.join(tmp, f"s{i:02d}.mp4")
    if fg:
        run("ffmpeg", "-v", "error", "-y", "-i", raw, *ov_in, "-filter_complex", ";".join(fg), "-map", f"[{cur}]",
            "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", seg)
    else:
        seg = raw
    seg_files.append(seg); durs.append(dur)

# ---------- end card ----------
if C.get("end_card"):
    ec = Image.new("RGB", (W, H), (4, 4, 8)); d = ImageDraw.Draw(ec); f1 = ImageFont.truetype(TT8, int(H * 0.035)); f2 = ImageFont.truetype(pricedown(), int(H * 0.09))
    l1, l2 = C["end_card"][:2]
    d.text((W / 2, H * 0.47), l1, font=f1, fill=(255, 255, 255), anchor="ms")
    d.text((W / 2, H * 0.47 + H * 0.085), l2, font=f2, fill=(255, 255, 255), anchor="ms", stroke_width=3, stroke_fill=(30, 10, 30))
    if len(C["end_card"]) > 2:   # optional series line under the name (brand_rules: 'LEONIDA AFTER DARK')
        d.text((W / 2, H * 0.47 + H * 0.15), C["end_card"][2], font=ImageFont.truetype(TT8, int(H * 0.03)), fill=(0x5E, 0xE6, 0xC8), anchor="ms")
    ep = os.path.join(tmp, "end.png"); ec.save(ep); ed = float(C.get("end_secs", 2.0))
    es = os.path.join(tmp, "end.mp4")
    run("ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", FPS, "-t", f"{ed:.3f}", "-i", ep, "-vf", "format=yuv420p",
        "-c:v", "libx264", "-preset", "fast", "-crf", "14", es)
    C["segments"].append({"trans": "fade"}); seg_files.append(es); durs.append(ed)

# ---------- chain with xfade ----------
XF = {"flash": ("fadewhite", 0.18), "whip": ("hblur", 0.16), "zoom": ("zoomin", 0.2), "fade": ("fade", 0.25)}
inputs = []
for f in seg_files:
    inputs += ["-i", f]
fg, cur, acc = [], "0:v", durs[0]
for i in range(1, len(seg_files)):
    tr = C["segments"][i].get("trans", "cut")
    if tr in XF:
        name, td = XF[tr]
        fg.append(f"[{cur}][{i}:v]xfade=transition={name}:duration={td}:offset={acc - td:.3f}[x{i}]"); acc += durs[i] - td
    else:
        fg.append(f"[{cur}][{i}:v]concat=n=2:v=1:a=0[x{i}]"); acc += durs[i]
    cur = f"x{i}"
total = acc
wm = video_mark(x=36, y=H - 70, size=30)   # @ne0nleonida, bottom-left (4:3 frame: stars own the top-right)
fg.append(f"[{cur}]{wm},format=yuv420p[vout]")
music = C.get("music")
if music:
    inputs += ["-ss", str(C.get("music_start", 0)), "-i", music]
    fg.append(f"[{len(seg_files)}:a]atrim=0:{total:.3f},afade=t=out:st={max(0, total - 1.2):.3f}:d=1.2,loudnorm=I=-14:TP=-1.5[aout]")
    amap = ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
else:
    amap = []
run("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fg), "-map", "[vout]", *amap, "-t", f"{total:.3f}",
    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-maxrate", "16M", "-bufsize", "32M", "-r", FPS, "-movflags", "+faststart", C["out"])
print("ok", C["out"], f"{total:.2f}s", len(C["segments"]), "segments")
