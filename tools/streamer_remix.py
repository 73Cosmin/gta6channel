"""Re-layout a stacked streamer clip (facecam top / gameplay bottom, 9:16) into an OWN edit, so TikTok does not mark it
'unoriginal' (owner test 2026-11-30 after the NickEh30 fire-circle restriction).

What it adds on top of the source:
  * new layout: big gameplay panel + facecam as a ringed circle (not the 1:1 stream layout), blurred gameplay background
  * own black/white hook box (house style, key word red), own one-word captions (Scribe timings), colour grade
  * slow push-in on every frame + hard punch-ins on the peaks
  * 'INSTANT REPLAY' of the peak at 0.5x with a zoom + whoosh/sfx at the end
  * progress bar, @ne0nleonida watermark, tiny credit bottom-left

Config (JSON):
  {"src": "...mp4", "out": "...mp4", "start": 2.2, "end": 18.6,
   "face": [x, y, size],            # square crop of the facecam in the SOURCE (top part)
   "game_y": 740,                   # first source row of the gameplay panel (below the source captions)
   "hook": ["WE JUST", "BROKE GTA 6"], "hook_red": "BROKE",
   "words": "words.json",           # Scribe [[w,s,e],...] in SOURCE time
   "punch": [[5.3, 6.6], [12.3, 13.6]],   # source-time windows with a hard zoom-in
   "replay": [5.0, 7.0], "replay_sfx": "media/sfx/omg.wav",
   "credit": "@nickeh30"}
Run: python3 tools/streamer_remix.py config.json
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from brandmark import video_mark

W, H, FPS = 1080, 1920, 30
PANEL_Y, PANEL_H = 700, 1180   # facecam 420 (owner 2026-11-30: 'Facecam bisschen groesser')
FONT = "brand/fonts/TikTokSans-800.ttf"
TEAL = (94, 230, 200)


def hook_png(lines, red, path, maxw=480):
    sz = 64
    while True:
        f = ImageFont.truetype(FONT, sz)
        lw = [ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(l, font=f) for l in lines]
        if max(lw) + 70 <= maxw or sz <= 40:
            break
        sz -= 2
    lh = int(sz * 1.28); bw, bh = int(max(lw)) + 70, lh * len(lines) + 40
    im = Image.new("RGBA", (bw + 12, bh + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, bw + 8, bh + 8), 22, fill=(0, 0, 0, 200))            # shadow
    d.rounded_rectangle((0, 0, bw, bh), 22, fill=(255, 255, 255, 255))
    for i, l in enumerate(lines):
        x = (bw - lw[i]) / 2; y = 20 + i * lh
        for tok in l.split(" "):
            col = (230, 30, 45) if tok == red else (10, 10, 10)
            d.text((x, y), tok, font=f, fill=col)
            x += d.textlength(tok + " ", font=f)
    im.save(path)
    return im.size


def circle_pngs(size, tmp):
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    m.save(f"{tmp}/mask.png")
    r = Image.new("RGBA", (size + 16, size + 16), (0, 0, 0, 0))
    ImageDraw.Draw(r).ellipse((0, 0, size + 15, size + 15), outline=TEAL + (255,), width=8)
    r.save(f"{tmp}/ring.png")


def label_png(text, path):
    f = ImageFont.truetype(FONT, 44)
    tw = int(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(text, font=f))
    im = Image.new("RGBA", (tw + 100, 76), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw + 99, 75), 38, fill=(225, 25, 40, 235))
    d.ellipse((24, 26, 48, 50), fill=(255, 255, 255))
    d.text((64, 38), text, font=f, fill="white", anchor="lm")
    im.save(path)


def esc(s):
    return s.replace("\\", "\\\\").replace("'", "’").replace(":", "\\:").replace("%", "\\%").replace(",", "\\,")


def main(cfg_path):
    C = json.load(open(cfg_path))
    tmp = tempfile.mkdtemp()
    s0, s1 = C["start"], C["end"]; T = s1 - s0
    fx, fy, fs = C["face"]; gy = C.get("game_y", 740); FACE = C.get("face_px", 420)
    hw, hh = hook_png(C["hook"], C.get("hook_red", ""), f"{tmp}/hook.png", maxw=W - FACE - 48 - 120 - 24)
    circle_pngs(FACE, tmp)
    label_png("INSTANT REPLAY", f"{tmp}/replay.png")
    words = json.load(open(C["words"])) if C.get("words") else []

    # zoom: slow push-in + hard punches (segment time)
    pz = "+".join(f"0.22*between(it,{a - s0:.2f},{b - s0:.2f})" for a, b in C.get("punch", [])) or "0"
    zexpr = f"1.0+0.06*it/{T:.2f}+{pz}"
    grade = "eq=contrast=1.06:saturation=1.15:brightness=0.02"

    def layout(trim_a, trim_b, z, speed, extra):
        fy0 = PANEL_Y - FACE - 22
        pts = f"setpts=(PTS-STARTPTS)*{speed}"
        return (
            f"[0:v]trim={trim_a}:{trim_b},{pts},fps={FPS},split=3[g0][g1][fc];"
            f"[g0]crop=1080:{1920 - gy}:0:{gy},scale=-2:{H},crop={W}:{H},boxblur=24:2,eq=brightness=-0.18[bg];"
            f"[g1]crop=1080:{PANEL_H}:0:{gy},{grade},scale=1620:1770,"
            f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{PANEL_H}:fps={FPS}[pn];"
            f"[fc]crop={fs}:{fs}:{fx}:{fy},scale={FACE}:{FACE},format=rgba[fc1];[fc1][2:v]alphamerge[face];"
            f"[bg][pn]overlay=0:{PANEL_Y}[a1];"
            f"[a1][face]overlay={W - FACE - 48}:{fy0}[a2];[a2][3:v]overlay={W - FACE - 56}:{fy0 - 8}[a3];"
            f"[a3][1:v]overlay=120:{fy0 + (FACE - hh) // 2}[a4];{extra}"
        )

    # --- main part ---
    cap = []
    for i, (w, a, b) in enumerate(words):
        if b < s0 or a > s1:
            continue
        nxt = words[i + 1][1] if i + 1 < len(words) else b + 0.4
        e = min(nxt, b + 0.45)
        cap.append(f"drawtext=fontfile={FONT}:text='{esc(w.upper().strip('.,'))}':fontsize=96:fontcolor=white:"
                   f"borderw=9:bordercolor=black:x=(w-tw)/2:y=1380:enable='between(t,{a - s0:.2f},{e - s0:.2f})'")
    credit = (f"drawtext=fontfile={FONT}:text='clip {esc(C['credit'])}':fontsize=26:fontcolor=white@0.8:"
              f"borderw=3:bordercolor=black@0.6:x=120:y=1515")
    marks = video_mark(x=120, y=PANEL_Y + 24, size=30)
    chain = ",".join(cap + [credit, marks])
    bar = (f"color=c=0x5EE6C8:s={W}x10:r={FPS}:d={T:.2f}[bc];"
           f"[a5][bc]overlay=x='-{W}+{W}*t/{T:.2f}':y=1556:eof_action=pass,format=yuv420p[v]")
    fc = layout(s0, s1, zexpr, 1, f"[a4]{chain}[a5];{bar}")
    fc += f";[0:a]atrim={s0}:{s1},asetpts=PTS-STARTPTS[aud]"
    main_mp4 = f"{tmp}/main.mp4"
    run(C, fc, main_mp4, tmp, T)

    # --- replay ---
    ra, rb = C["replay"]; RT = (rb - ra) * 2
    rz = f"1.32+0.06*it/{RT:.2f}"
    extra = (f"[a4][4:v]overlay=(W-w)/2:{PANEL_Y + 40}:enable='lt(mod(t,0.8),0.55)'[a5];"
             f"[a5]{video_mark(x=120, y=PANEL_Y + 140, size=30)},{credit},format=yuv420p[v]")
    fc = layout(ra, rb, rz, 2, extra)
    fc += (f";[0:a]atrim={ra}:{rb},asetpts=PTS-STARTPTS,atempo=0.5,volume=0.8[ra];"
           f"[5:a]volume=0.9[sx];[ra][sx]amix=inputs=2:duration=first:normalize=0[aud]")
    rep_mp4 = f"{tmp}/replay.mp4"
    run(C, fc, rep_mp4, tmp, RT, sfx=C.get("replay_sfx"))

    # --- concat + loudness ---
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", main_mp4, "-i", rep_mp4, "-filter_complex",
                    "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a];[a]loudnorm=I=-14:TP=-1.5:LRA=11[an]",
                    "-map", "[v]", "-map", "[an]", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
                    C["out"]], check=True)
    print("ok", C["out"])


def run(C, fc, out, tmp, dur, sfx=None):
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", C["src"], "-loop", "1", "-i", f"{tmp}/hook.png",
           "-loop", "1", "-i", f"{tmp}/mask.png", "-loop", "1", "-i", f"{tmp}/ring.png",
           "-loop", "1", "-i", f"{tmp}/replay.png"]
    if sfx:
        cmd += ["-i", sfx]
    cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[aud]", "-t", f"{dur:.2f}",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-c:a", "pcm_s16le", out.replace(".mp4", ".mov")]
    subprocess.run(cmd, check=True)
    os.replace(out.replace(".mp4", ".mov"), out)


if __name__ == "__main__":
    main(sys.argv[1])
