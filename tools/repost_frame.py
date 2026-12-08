#!/usr/bin/env python3
"""Own-design wrapper for a short X/creator clip (owner 2026-12-08): blurred fill + sharp band + white title boxes
+ pill + watermark + tiny credit. Original audio kept.  python3 tools/repost_frame.py config.json
Config: {"src": mp4, "title": ["LINE1","LINE2"], "pill": "▍GTA VI / ...", "credit": "...", "band_y": 560, "brighten": 0.08, "out": mp4}"""
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from brandmark import video_mark
C = json.load(open(sys.argv[1])); W, H = 1080, 1920
F8, F7 = "brand/fonts/TikTokSans-800.ttf", "brand/fonts/TikTokSans-700.ttf"
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
pf = ImageFont.truetype(F8, 30); pw = d.textlength(C["pill"], font=pf)
d.rounded_rectangle((130, 322, 130 + pw + 40, 322 + 54), 27, fill=(14, 12, 24, 190))
d.rectangle((142, 336, 147, 362), fill=(94, 230, 200)); d.text((160, 349), C["pill"].lstrip("▍"), font=pf, fill=(94, 230, 200), anchor="lm")
y = 400
if C.get("style") == "caption":   # funny clips: TikTok-style plain white caption with outline, over the footage (owner 2026-12-08)
    from PIL import ImageFilter
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); cy = C.get("caption_y", 900)
    for i, t in enumerate(C["title"]):
        size = C.get("cap_size", 72); f = ImageFont.truetype(F7, size)
        while d.textlength(t, font=f) > 940: size -= 2; f = ImageFont.truetype(F7, size)
        yy = cy + i * int(size * 1.2); sd.text((W / 2 + 2, yy + 5), t, font=f, fill=(0, 0, 0, 200), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 200))
        sh = sh.filter(ImageFilter.GaussianBlur(0)); 
    ov = Image.alpha_composite(ov, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(ov)
    for i, t in enumerate(C["title"]):
        size = C.get("cap_size", 72); f = ImageFont.truetype(F7, size)
        while d.textlength(t, font=f) > 940: size -= 2; f = ImageFont.truetype(F7, size)
        d.text((W / 2, cy + i * int(size * 1.2)), t, font=f, fill="white", anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 215))
C_titles = [] if C.get("style") == "caption" else C["title"]
for t in C_titles:
    size = 72; f = ImageFont.truetype(F8, size)
    while d.textlength(t, font=f) > 780: size -= 2; f = ImageFont.truetype(F8, size)
    w = d.textlength(t, font=f); x = (W - w) / 2
    d.rounded_rectangle((x - 28, y, x + w + 28, y + size + 36), 16, fill=(255, 255, 255, 255))
    d.text((W / 2, y + 20 + size / 2), t, font=f, fill=(10, 10, 14), anchor="mm"); y += size + 50
cf = ImageFont.truetype(F7, 18); d.text((124, 1545), C["credit"], font=cf, fill=(190, 190, 200, 210))
ov.save("/tmp/repost_ov.png")
by = C.get("band_y", 600); b = C.get("brighten", 0.06)
fc = (f"[0:v]split[a][c];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:6,eq=brightness=-0.05:saturation=1.3[bg];"
      f"[c]{C.get("crop","null")},scale=1080:-2:flags=lanczos,unsharp=5:5:0.6,eq=brightness={b}:contrast=1.08:gamma={C.get("gamma",1.12)}[fg];"
      f"[bg][fg]overlay=0:{by}[m];[m][1:v]overlay=0:0,{video_mark()}[v]")
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", C["src"], "-i", "/tmp/repost_ov.png", "-filter_complex", fc,
    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
    "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", C["out"]])
