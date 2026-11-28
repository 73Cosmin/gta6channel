#!/usr/bin/env python3
"""Funny 9:16 gameplay montage with SFX hits (owner 2026-11-28, dirt-bike races: kicks / getting kicked / stunts /
overtakes / finish, 'this mode is gonna be diabolical in online 🤣🤣').

Layout: blurred fill background, sharp gameplay band (4:3 crop of the 16:9 source, 1080x810) in the middle, owner-style
title (black TikTok Sans on white rounded boxes, + colour emoji) above the band, @ne0nleonida watermark.
Every HIT (kick) = punch-in zoom on the victim + white flash + shake, optional freeze frame and slow-mo, SFX on the frame.

Usage: python3 tools/race_edit.py media/configs/<name>.json
{
 "out": "media/edits/x.mp4",
 "title": ["this mode is gonna be", "diabolical in online 🤣🤣"],
 "style": "cuts" | "edit",          # edit = xfade transitions (fadewhite/hblur/zoomin...), grade, more shake
 "game_db": -4, "music": null, "music_db": -16, "music_start": 0,
 "segments": [
   {"src": "media/raw/clips/dirtbike/a.mp4", "a": 71.9, "b": 73.9, "speed": 1.0, "cx": 0.4,
    "trans": "fadewhite", "tdur": 0.25,                          # edit style: transition INTO this segment
    "hits": [{"t": 72.55, "x": 0.25, "y": 0.55, "z": 1.7, "freeze": 0.3, "slow": [0.5, 0.35], "sfx": "fortnite_pump_shotgun"}],
    "sfx": [{"name": "cat_laugh", "t": 73.1, "db": -6}]}         # t = SOURCE time inside [a, b]
 ]
}
x/y of a hit = victim position as a fraction of the 4:3 band. slow = [seconds of source after the hit, speed].
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brandmark import video_mark

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
C = json.load(open(sys.argv[1]))
W, H, BW, BH, BY, FPS = 1080, 1920, 1080, 810, 600, 60
EDIT = C.get("style") == "edit"
tmp = tempfile.mkdtemp(prefix="race_")
SFX = {s["name"]: s.get("path", f"media/sfx/{s['name']}.wav") for s in json.load(open("media/sfx/catalog.json"))["sounds"]}
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p"]


def run(cmd):
    subprocess.run([str(c) for c in cmd], check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


# ---------- pieces ----------
def piece(src, s0, s1, speed, z0, z1, x, y, cx, n, flash=False, shake=0.0, freeze=False, grade=False):
    """Render one band piece (1080x810 + stereo audio). Zoom eases z0 -> z1 towards (x, y) of the band."""
    out = f"{tmp}/p{n:03d}.mp4"
    srcw = 1440  # 4:3 crop width of the 1920x1080 source
    sx0 = max(0, min(1920 - srcw, cx * 1920 - srcw / 2))
    outdur = (s1 - s0) / speed if not freeze else s1
    # hard punch-in (z0 == z1 everywhere: a size-changing scale breaks the following crop)
    e = f"min(1,t/0.12)" if z0 != z1 else "1"
    Z = f"({z0}+({z1}-{z0})*{e})"
    shx = f"+{shake}*sin(t*70)*exp(-t*6)*{BW}" if shake else ""
    shy = f"+{shake}*cos(t*55)*exp(-t*6)*{BH}" if shake else ""
    # zoom = per-frame upscale (eval=frame), then a fixed-size crop that follows the target point
    crop = (f"scale=w='trunc({BW}*{Z}/2)*2':h='trunc({BH}*{Z}/2)*2':eval=frame:flags=lanczos,"
            f"crop={BW}:{BH}:x='max(0,min(iw-{BW},{x}*iw-{BW}/2{shx}))':y='max(0,min(ih-{BH},{y}*ih-{BH}/2{shy}))'")
    g = ",eq=contrast=1.08:saturation=1.18:gamma=1.03" if grade else ""
    if freeze:
        vf = (f"[0:v]trim=start={s0}:duration=0.05,setpts=PTS-STARTPTS,loop=loop={int(s1 * FPS)}:size=1,"
              f"setpts=N/{FPS}/TB,crop={srcw}:1080:{sx0}:0,scale={BW}:{BH}:flags=lanczos,{crop}{g},"
              f"trim=duration={s1},fps={FPS}[v]")
        af = f"anullsrc=r=48000:cl=stereo,atrim=duration={s1}[a]"
        inputs = ["-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        af = f"[1:a]atrim=duration={s1}[a]"
    else:
        vf = (f"[0:v]trim=start={s0}:end={s1},setpts=(PTS-STARTPTS)/{speed},fps={FPS},crop={srcw}:1080:{sx0}:0,"
              f"scale={BW}:{BH}:flags=lanczos,{crop}{g}[v]")
        tempo, sp = [], speed
        while sp < 0.5:
            tempo.append("atempo=0.5"); sp /= 0.5
        while sp > 2.0:
            tempo.append("atempo=2.0"); sp /= 2.0
        tempo.append(f"atempo={sp:.4f}")
        af = (f"[0:a]atrim=start={s0}:end={s1},asetpts=PTS-STARTPTS,{','.join(tempo)},"
              f"aresample=48000,aformat=channel_layouts=stereo[a]")
        inputs = ["-i", src]
    if flash:
        vf = vf[:-3] + f",drawbox=x=0:y=0:w=iw:h=ih:color=white@0.7:t=fill:enable='lt(t,0.034)'," \
                       f"drawbox=x=0:y=0:w=iw:h=ih:color=white@0.3:t=fill:enable='between(t,0.034,0.084)'[v]"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", f"{vf};{af}",
         "-map", "[v]", "-map", "[a]", "-t", f"{outdur:.3f}", *ENC, "-c:a", "pcm_s16le", out])
    return out, dur(out)


def build_segment(si, seg):
    """Returns (path, duration, sfx list [(name, out_t, db)]) for one segment."""
    src, a, b, sp = seg["src"], seg["a"], seg["b"], seg.get("speed", 1.0)
    cx = seg.get("cx", 0.5)
    hits = sorted(seg.get("hits", []), key=lambda h: h["t"])
    parts, maps, sfx, t_out, n = [], [], [], 0.0, si * 100
    cur = a
    zoom_hold = None
    for h in hits:
        # normal run up to the hit
        if h["t"] > cur:
            p, d = piece(src, cur, h["t"], sp, 1, 1, 0.5, 0.5, cx, n, grade=EDIT); n += 1
            parts.append(p); maps.append((cur, h["t"], t_out, sp)); t_out += d
        sfx.append((h["sfx"], t_out, h.get("db", -2))) if h.get("sfx") else None
        z = h.get("z", 1.6)
        if h.get("freeze"):
            p, d = piece(src, h["t"], h["freeze"], 1, z, z, h["x"], h["y"], cx, n, flash=True, shake=0.012,
                         freeze=True, grade=EDIT); n += 1
            parts.append(p); t_out += d
            first_flash = False
        else:
            first_flash = True
        sl = h.get("slow", [0.4, 0.5 if EDIT else 1.0])
        end = min(b, h["t"] + sl[0])
        p, d = piece(src, h["t"], end, sl[1], z if not first_flash else 1, z, h["x"], h["y"], cx, n,
                     flash=first_flash, shake=0.02 if EDIT else 0.012, grade=EDIT); n += 1
        parts.append(p); maps.append((h["t"], end, t_out, sl[1])); t_out += d
        cur = end
    if cur < b - 0.02:
        zl = 1.0
        p, d = piece(src, cur, b, sp, zl, zl, 0.5, 0.5, cx, n, grade=EDIT); n += 1
        parts.append(p); maps.append((cur, b, t_out, sp)); t_out += d
    for s in seg.get("sfx", []):
        for s0, s1, o0, spd in maps:
            if s0 <= s["t"] <= s1 + 1e-6:
                sfx.append((s["name"], o0 + (s["t"] - s0) / spd, s.get("db", -4)))
                break
    lst = f"{tmp}/seg{si}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = f"{tmp}/seg{si}.mp4"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         *ENC, "-c:a", "pcm_s16le", out])
    return out, dur(out), sfx


# ---------- title ----------
def title_png(lines):
    f = ImageFont.truetype("brand/fonts/TikTokSans-700.ttf", 58)
    ef = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109, layout_engine=ImageFont.Layout.BASIC)
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y, lh, padx, pady = 0, 92, 26, 14
    for ln in lines:
        txt = "".join(ch for ch in ln if ord(ch) < 0x2000).rstrip()
        emo = "".join(ch for ch in ln if ord(ch) >= 0x2000)
        tw = d.textlength(txt, font=f)
        es = 58 if emo else 0
        ew = (len(emo) * es * 1.12 + 10) if emo else 0
        bw = tw + ew + 2 * padx
        x0 = (W - bw) / 2
        d.rounded_rectangle((x0, y, x0 + bw, y + lh - 10), 18, fill=(255, 255, 255, 255))
        d.text((x0 + padx, y + (lh - 10) / 2), txt, font=f, fill=(0, 0, 0, 255), anchor="lm")
        if emo:
            e = Image.new("RGBA", (int(len(emo) * 140), 140), (0, 0, 0, 0))
            ImageDraw.Draw(e).text((0, 0), emo, font=ef, embedded_color=True)
            e = e.crop(e.getbbox()).resize((int(len(emo) * es * 1.12), es), Image.LANCZOS)
            im.alpha_composite(e, (int(x0 + padx + tw + 10), int(y + (lh - 10 - es) / 2)))
        y += lh
    im = im.crop((0, 0, W, y))
    p = f"{tmp}/title.png"; im.save(p); return p, y


# ---------- build ----------
segs = [build_segment(i, s) for i, s in enumerate(C["segments"])]
# join segments: cuts (concat) or xfade transitions (edit style)
if not EDIT:
    lst = f"{tmp}/all.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p, _, _ in segs))
    band = f"{tmp}/band.mp4"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, *ENC,
         "-c:a", "pcm_s16le", band])
    sfx, t = [], 0.0
    for p, d, s in segs:
        sfx += [(n, t + o, db) for n, o, db in s]; t += d
else:
    ins, fv, fa, t, sfx = [], [], [], 0.0, []
    for i, (p, d, s) in enumerate(segs):
        ins += ["-i", p]
    prev_v, prev_a, total = "[0:v]", "[0:a]", segs[0][1]
    sfx += segs[0][2]
    for i in range(1, len(segs)):
        sg = C["segments"][i]; td = sg.get("tdur", 0.25); tr = sg.get("trans", "fadewhite")
        off = total - td
        fv.append(f"{prev_v}[{i}:v]xfade=transition={tr}:duration={td}:offset={off:.3f}[v{i}]")
        fa.append(f"{prev_a}[{i}:a]acrossfade=d={td}[a{i}]")
        sfx += [(n, off + o, db) for n, o, db in segs[i][2]]
        prev_v, prev_a, total = f"[v{i}]", f"[a{i}]", total + segs[i][1] - td
    band = f"{tmp}/band.mp4"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fv + fa),
         "-map", prev_v, "-map", prev_a, *ENC, "-c:a", "pcm_s16le", band])

total = dur(band)
tp, th = title_png(C["title"])
ty = BY - th - 40
# video: blurred fill + band + title + watermark
fc = (f"[0:v]split[b0][b1];[b0]scale=-2:{H},crop={W}:{H},boxblur=28:2,eq=brightness=-0.12:saturation=1.1[bg];"
      f"[bg][b1]overlay=0:{BY}[c];[c][1:v]overlay=0:{ty}[d];[d]{video_mark()}[v]")
# audio: game audio + sfx (+ optional music)
ains, afc, labels = ["-i", band, "-loop", "1", "-i", tp], [], []
k = 2
afc.append(f"[0:a]volume={C.get('game_db', -4)}dB[g]"); labels.append("[g]")
for name, t, db in sfx:
    ains += ["-i", SFX[name]]; ms = int(max(0, t) * 1000)
    afc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{k}]")
    labels.append(f"[s{k}]"); k += 1
if C.get("music"):
    ains += ["-ss", str(C.get("music_start", 0)), "-i", C["music"]]
    afc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={C.get('music_db', -16)}dB,"
               f"afade=t=out:st={total - 1.2:.2f}:d=1.2[m]"); labels.append("[m]"); k += 1
afc.append("".join(labels) + f"amix=inputs={len(labels)}:duration=first:normalize=0,"
           "loudnorm=I=-14:TP=-1.0:LRA=11,aresample=48000[a]")
os.makedirs(os.path.dirname(C["out"]), exist_ok=True)
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ains, "-filter_complex", fc + ";" + ";".join(afc),
     "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", *ENC, "-r", FPS, "-c:a", "aac", "-b:a", "320k",
     "-movflags", "+faststart", C["out"]])
print(f"ok -> {C['out']}  ({total:.1f} s, {len(sfx)} sfx)")
for n, t, db in sfx:
    print(f"   {t:6.2f}s  {n} ({db} dB)")
