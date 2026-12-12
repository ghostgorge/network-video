import subprocess, sys, importlib
from PIL import Image
from kit import timeline_for
mod = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else "480p15"
m = importlib.import_module(mod)
names = sys.argv[3].split(",") if len(sys.argv) > 3 else [c.__name__ for c in m.CHAPTERS]
ims = []
for c in m.CHAPTERS:
    if c.__name__ not in names: continue
    slots, _ = timeline_for(c)
    for st, ln in slots:
        import os
        if not os.path.exists(f"media/videos/{mod}/{q}/{c.__name__}.mp4"): print("MISSING", c.__name__); break
        subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(st+ln*0.88),"-i",f"media/videos/{mod}/{q}/{c.__name__}.mp4","-frames:v","1","-vf","scale=640:-1","/tmp/k.jpg"])
        ims.append(Image.open("/tmp/k.jpg").copy())
cols = 4; rows = (len(ims)+cols-1)//cols
for part in range(0, rows, 4):
    sub = ims[part*cols:(part+4)*cols]
    r = (len(sub)+cols-1)//cols
    s = Image.new("RGB", (640*cols, 360*r))
    for i, im in enumerate(sub): s.paste(im, ((i%cols)*640, (i//cols)*360))
    s.save(f"chk_{mod}_{part//4}.jpg", quality=78)
    print(f"chk_{mod}_{part//4}.jpg")
