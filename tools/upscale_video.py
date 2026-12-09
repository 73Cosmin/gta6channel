#!/usr/bin/env python3
"""Real-ESRGAN general-x4v3 (small SRVGGNetCompact, CPU, no basicsr) video upscaler.
  python3 tools/upscale_video.py model.pth in.mp4 out.mp4 [out_w out_h] [--ss S --t T]
Frames x4 then Lanczos to out size (default x2). Model: github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth (keep OUTSIDE the repo)."""
import sys, subprocess, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image

class SRVGG(nn.Module):
    def __init__(s, nf=64, nc=32, up=4):
        super().__init__(); s.up = up; b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
        for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
        b += [nn.Conv2d(nf, 3 * up * up, 3, 1, 1)]; s.body = nn.ModuleList(b)
    def forward(s, x):
        o = x
        for l in s.body: o = l(o)
        return F.pixel_shuffle(o, s.up) + F.interpolate(x, scale_factor=s.up, mode="nearest")

def load(p):
    m = SRVGG(); sd = torch.load(p, map_location="cpu"); sd = sd.get("params", sd.get("params_ema", sd)); m.load_state_dict(sd, strict=True); return m.eval()

if __name__ == "__main__":
    a = [x for x in sys.argv[1:]]; ss = t = None
    if "--ss" in a: i = a.index("--ss"); ss = a[i + 1]; del a[i:i + 2]
    if "--t" in a: i = a.index("--t"); t = a[i + 1]; del a[i:i + 2]
    model, src, out = a[0], a[1], a[2]
    torch.set_num_threads(4); m = load(model).to(memory_format=torch.channels_last)   # channels_last + bf16 autocast = ~5x faster on CPU
    pr = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().strip().split(",")
    W, H = int(pr[0]), int(pr[1]); OW, OH = (int(a[3]), int(a[4])) if len(a) > 4 else (W * 2, H * 2)
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", ss] if ss else []) + (["-t", t] if t else []) + ["-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    rd = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-",
                           "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    n = 0
    while True:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        x = torch.from_numpy(np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()).permute(2, 0, 1).float().div(255)[None]
        with torch.inference_mode(), torch.autocast('cpu', dtype=torch.bfloat16): y = m(x.contiguous(memory_format=torch.channels_last))[0].float().clamp(0, 1).mul(255).byte().permute(1, 2, 0).contiguous().numpy()
        wr.stdin.write(np.array(Image.fromarray(y).resize((OW, OH), Image.LANCZOS)).tobytes()); n += 1
        if n % 50 == 0: print("frames", n, flush=True)
    wr.stdin.close(); wr.wait(); print("done", n)
