#!/usr/bin/env python3
"""Remove a creator's burned-in centre caption (white word + dark outline) from a video band with cv2.inpaint.
  python3 tools/inpaint_words.py src.mp4 out.mp4 crop_y crop_h  [y0 y1]    (video is cropped to crop_y..crop_y+crop_h; strip y0..y1 inside the crop)
"""
import subprocess, sys, numpy as np, cv2
src, out, cy, ch = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
y0, y1 = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (290, 390)
W = int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0", src]).split()[0])
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"crop={W}:{ch}:0:{cy}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{ch}", "-r", "30", "-i", "-", "-i", src,
                       "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", out], stdin=subprocess.PIPE)
k = np.ones((5, 5), np.uint8); n = 0
while True:
    buf = rd.stdout.read(W * ch * 3)
    if len(buf) < W * ch * 3: break
    f = np.frombuffer(buf, np.uint8).reshape(ch, W, 3).copy(); reg = f[y0:y1]
    white = (reg.min(2) > 220).astype(np.uint8); dark = (reg.max(2) < 55).astype(np.uint8)
    near_d = cv2.dilate(dark, np.ones((5, 5), np.uint8)); near_w = cv2.dilate(white, np.ones((5, 5), np.uint8))
    core = (white & near_d) | (dark & near_w)          # text = white pixels touching a dark outline (and that outline)
    core = cv2.morphologyEx(core, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    if core.sum() > 30:
        ys, xs = np.where(core > 0); pad = 7
        bx0, bx1, by0, by1 = max(0, xs.min() - pad), min(W, xs.max() + pad), max(0, ys.min() - pad), min(y1 - y0, ys.max() + pad)
        m = np.zeros_like(core); sel = ((reg.min(2) > 200) | (reg.max(2) < 70)).astype(np.uint8)   # bright or dark pixels inside the word box
        m[by0:by1, bx0:bx1] = sel[by0:by1, bx0:bx1]; m = cv2.dilate(m, np.ones((9, 9), np.uint8))
        f[y0:y1] = cv2.inpaint(reg, m * 255, 4, cv2.INPAINT_TELEA)
    wr.stdin.write(f.tobytes()); n += 1
wr.stdin.close(); wr.wait(); print("frames", n)
