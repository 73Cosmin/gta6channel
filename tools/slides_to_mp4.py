#!/usr/bin/env python3
"""Render a finished 4:5 slideshow (01.jpg, 02.jpg ...) into a 9:16 MP4 for test TT-MP4-004 (analytics/experiments.csv).

  python3 tools/slides_to_mp4.py media/edits/<slides_dir> media/edits/<name>_mp4.mp4 [--music media/music/synthwave_trap_01.mp3]
         [--secs 2.6] [--cover-secs 3.2] [--vol 0.9]

Each slide: blurred, darkened copy of itself as the 1080x1920 background, the sharp slide scaled to 860x1075 inside the TikTok safe zone (x 110-970), slow push-in,
0.35 s crossfades, music baked in (fade in/out, loudnorm -14 LUFS) -> can be posted with schedulingType automatic.
The watermark is already on every slide (builders) - nothing is added. Export CRF 16 / slow (config/quality_standards.json).
"""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def arg(name, default):
    a = sys.argv
    return type(default)(a[a.index(name) + 1]) if name in a else default


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    d, out = sys.argv[1], sys.argv[2]
    music = arg("--music", os.path.join(ROOT, "media/music/synthwave_trap_01.mp3"))
    secs, cover, vol, xf = arg("--secs", 2.6), arg("--cover-secs", 3.2), arg("--vol", 0.9), 0.35
    slides = sorted(f for f in glob.glob(os.path.join(d, "*.jpg")) + glob.glob(os.path.join(d, "*.png"))
                    if re.match(r"\d+\.(jpg|png)$", os.path.basename(f)))
    if len(slides) < 2:
        sys.exit("need at least 2 numbered slides")
    durs = [cover] + [secs] * (len(slides) - 1)
    fps = 30
    args = ["ffmpeg", "-v", "error", "-y"]
    for f, t in zip(slides, durs):
        args += ["-loop", "1", "-t", f"{t + xf:.2f}", "-framerate", str(fps), "-i", f]
    args += ["-stream_loop", "-1", "-i", music]
    parts = []
    for i, t in enumerate(durs):
        n = int((t + xf) * fps)
        parts.append(
            f"[{i}:v]split=2[b{i}][f{i}];"
            f"[b{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg{i}];"
            f"[f{i}]scale=2160:-2:flags=lanczos,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=860x1075:fps={fps}[z{i}];"
            f"[bg{i}][z{i}]overlay=110:420,format=yuv420p,setsar=1[s{i}]")
    chain, last, off = [], "s0", 0.0
    for i in range(1, len(durs)):
        off += durs[i - 1]
        chain.append(f"[{last}][s{i}]xfade=transition=fade:duration={xf}:offset={off:.2f}[x{i}]")
        last = f"x{i}"
    total = sum(durs) + xf
    a = len(slides)
    fc = ";".join(parts + chain) + (
        f";[{a}:a]atrim=0:{total:.2f},volume={vol},afade=t=in:d=0.4,afade=t=out:st={total - 1.2:.2f}:d=1.2,"
        f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    args += ["-filter_complex", fc, "-map", f"[{last}]", "-map", "[aout]", "-t", f"{total:.2f}",
             "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    r = subprocess.run(args)
    if r.returncode:
        sys.exit("ffmpeg failed")
    print(f"wrote {out} ({len(slides)} slides, {total:.1f} s) - run tools/qa_check.py on it")


if __name__ == "__main__":
    main()
