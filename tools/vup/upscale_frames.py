# Frame-by-frame AI upscale (Real-ESRGAN compact realesr-general-x4v3, model in /tmp, never in the repo).
# Usage: python3 tools/vup/upscale_frames.py <frames_dir> <out_dir>  (curl -sL -o /tmp/realesr-general-x4v3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth)
import sys,os,glob,torch,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from srvgg import load
from PIL import Image
torch.set_num_threads(4); m=load('/tmp/realesr-general-x4v3.pth')
src,dst=sys.argv[1],sys.argv[2]
fs=sorted(glob.glob(src+'/*.png'))
for i,f in enumerate(fs):
    o=os.path.join(dst,os.path.basename(f))
    if os.path.exists(o): continue
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255
    with torch.no_grad(): y=m(torch.from_numpy(a).permute(2,0,1)[None]).clamp(0,1)
    Image.fromarray((y[0].permute(1,2,0).numpy()*255).round().astype(np.uint8)).save(o, compress_level=1)
    if i%50==0: print(i,len(fs),flush=True)
print('done',flush=True)
