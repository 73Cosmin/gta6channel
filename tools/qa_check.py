#!/usr/bin/env python3
"""Automatic QA for finished videos and slideshows (config/quality_standards.json, strategy v7).

  python3 tools/qa_check.py media/edits/<file>.mp4 [--format video_9x16|edit_4x3] [--no-audio-ok]
  python3 tools/qa_check.py media/edits/<slides_dir>/

Video checks: resolution/aspect, duration window, fps, black frames, frozen frames, audio present + loudness,
first-3 s brightness, file size < 100 MB. Writes a preview sheet (hook / middle / end + phone crop) next to /tmp
and prints its path - the agent must still READ it (text cut off, watermark, captions).
Slideshow checks: every slide 1080x1350, slide count, cover brightness, writes a contact strip.
Exit code 0 = PASS (warnings allowed), 1 = FAIL -> do not publish.
"""
import json, os, re, subprocess, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = json.load(open(os.path.join(ROOT, "config", "quality_standards.json")))
fails, warns = [], []


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    return json.loads(r.stdout or "{}")


def mean_luma(path, t0, t1):
    r = run(["ffmpeg", "-v", "info", "-ss", str(t0), "-t", str(max(0.5, t1 - t0)), "-i", path,
             "-vf", "fps=2,scale=160:-2,signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"])
    vals = [float(v) for v in re.findall(r"YAVG=([0-9.]+)", r.stderr)]
    return sum(vals) / len(vals) if vals else None


def check_video(path, fmt, no_audio_ok):
    info = probe(path)
    vs = [s for s in info.get("streams", []) if s.get("codec_type") == "video"]
    aus = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
    if not vs:
        fails.append("no video stream"); return
    v = vs[0]
    w, h = int(v["width"]), int(v["height"])
    dur = float(info["format"].get("duration", 0))
    num, den = (v.get("avg_frame_rate", "0/1").split("/") + ["1"])[:2]
    fps = float(num) / float(den or 1) if float(den or 1) else 0
    if fmt is None:
        fmt = "edit_4x3" if abs(w / h - 4 / 3) < 0.02 else "video_9x16"
    spec = Q["formats"][fmt]
    if [w, h] != spec["size"]:
        fails.append(f"size {w}x{h} != {spec['size'][0]}x{spec['size'][1]} ({fmt})")
    if not (spec["min_s"] <= dur <= spec["max_s"]):
        warns.append(f"duration {dur:.1f}s outside {spec['min_s']}-{spec['max_s']}s for {fmt}")
    if "fps" in spec and abs(fps - spec["fps"]) > 1:
        warns.append(f"fps {fps:.1f} != {spec['fps']}")
    mb = os.path.getsize(path) / 1e6
    if mb > Q["export"]["github_limit_mb"]:
        fails.append(f"file {mb:.0f} MB > {Q['export']['github_limit_mb']} MB (GitHub) - re-encode: {Q['export']['too_big']}")
    # black frames
    r = run(["ffmpeg", "-v", "info", "-i", path, "-vf", "blackdetect=d=0.3:pix_th=0.10", "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([0-9.]+) black_end:([0-9.]+)", r.stderr)
    for a, b in blacks:
        a, b = float(a), float(b)
        (fails if a < 0.5 else warns).append(f"black frames {a:.2f}-{b:.2f}s")
    # frozen frames (long static stretches)
    r = run(["ffmpeg", "-v", "info", "-i", path, "-vf", "scale=320:-2,freezedetect=n=0.003:d=2.5", "-an", "-f", "null", "-"])
    for a in re.findall(r"freeze_start: ([0-9.]+)", r.stderr):
        warns.append(f"frozen picture from {float(a):.1f}s (>=2.5 s) - intended still/card?")
    # audio
    if not aus:
        (warns if no_audio_ok else fails).append("no audio stream")
    else:
        r = run(["ffmpeg", "-v", "info", "-i", path, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
        m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r.stderr)
        tp = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r.stderr)
        if m:
            lufs = float(m[-1])
            if lufs < -40:
                fails.append(f"audio almost silent ({lufs:.1f} LUFS)")
            elif abs(lufs - Q["audio"]["loudness_target_lufs"]) > 4:
                warns.append(f"loudness {lufs:.1f} LUFS (target {Q['audio']['loudness_target_lufs']})")
        if tp and float(tp[-1]) > 0:
            warns.append(f"true peak {float(tp[-1]):.1f} dBFS > 0 (clipping)")
    # brightness of the opening
    lum = mean_luma(path, 0, min(3, dur))
    need = Q["brightness"]["first_3s_mean_luma_min"]
    if lum is not None and lum < need:
        (fails if lum < need - 25 else warns).append(f"opening too dark: mean luma {lum:.0f} < {need} (fix: {Q['brightness']['fix']})")
    # preview sheet
    out = f"/tmp/qa_{os.path.splitext(os.path.basename(path))[0]}.jpg"
    ts = [0.05, min(2.0, dur / 4), dur / 2, max(0, dur - 0.3)]
    tiles = []
    for i, t in enumerate(ts):
        f = f"/tmp/_qa_{i}.jpg"
        vf = "scale=270:-2" if fmt == "edit_4x3" else "crop=883:1920:98:0,scale=270:-2"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf", vf, f])
        if os.path.exists(f):
            tiles.append(f)
    if tiles:
        args = ["ffmpeg", "-v", "error", "-y"]
        for f in tiles:
            args += ["-i", f]
        args += ["-filter_complex", f"hstack=inputs={len(tiles)}" if len(tiles) > 1 else "null", out]
        run(args)
    print(f"  {w}x{h} {fps:.0f}fps {dur:.1f}s {mb:.1f}MB, opening luma {lum if lum is None else round(lum)}")
    print(f"  preview (hook / ~2s / middle / end{'' if fmt == 'edit_4x3' else ', phone crop'}): {out}  <- READ IT")


def check_slides(d):
    from PIL import Image, ImageStat
    files = sorted(glob.glob(os.path.join(d, "*.jpg")) + glob.glob(os.path.join(d, "*.png")))
    files = [f for f in files if re.match(r"\d+\.(jpg|png)$", os.path.basename(f))]
    spec = Q["formats"]["slide_4x5"]
    if not files:
        fails.append("no numbered slides (01.jpg ...)"); return
    if not (spec["slides_min"] <= len(files) <= spec["slides_max"]):
        warns.append(f"{len(files)} slides (expected {spec['slides_min']}-{spec['slides_max']})")
    for f in files:
        im = Image.open(f)
        if list(im.size) != spec["size"]:
            fails.append(f"{os.path.basename(f)} is {im.size[0]}x{im.size[1]}, not 1080x1350")
    cover = Image.open(files[0]).convert("L").resize((108, 135))
    lum = ImageStat.Stat(cover).mean[0]
    if lum < 60:
        warns.append(f"cover looks dark (mean luma {lum:.0f})")
    out = f"/tmp/qa_{os.path.basename(os.path.normpath(d))}.jpg"
    pick = files[:2] + files[len(files) // 2:len(files) // 2 + 1] + files[-1:]
    strip = Image.new("RGB", (216 * len(pick), 270), "black")
    for i, f in enumerate(pick):
        strip.paste(Image.open(f).convert("RGB").resize((216, 270)), (216 * i, 0))
    strip.save(out, quality=88)
    print(f"  {len(files)} slides, cover luma {lum:.0f}")
    print(f"  contact strip (cover / 2 / middle / end): {out}  <- READ IT (names, counter total, watermark, nothing cut off)")


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    path = a[0]
    fmt = a[a.index("--format") + 1] if "--format" in a else None
    print(f"QA {path}")
    if os.path.isdir(path):
        check_slides(path)
    else:
        check_video(path, fmt, "--no-audio-ok" in a)
    for w in warns:
        print("  WARN", w)
    for f in fails:
        print("  FAIL", f)
    print("QA:", "FAIL - do not publish" if fails else "PASS")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
