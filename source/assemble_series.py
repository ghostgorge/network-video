import subprocess, os, sys, math, importlib
import numpy as np, cv2
W, H, FPS, TR = 1920, 1080, 30, 1.0
BGC = (0x20, 0x12, 0x0B)
modname, outname = sys.argv[1], sys.argv[2]
mod = importlib.import_module(modname)
from kit import timeline_for
os.makedirs("build", exist_ok=True)
VID = lambda c: f"media/videos/{modname}/1080p30/{c.__name__}.mp4"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-1500:])

def vdur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))

def grab(path, last):
    run(["ffmpeg","-y","-loglevel","error"] + (["-sseof","-0.1"] if last else []) + ["-i",path,"-frames:v","1","-update","1","build/_g.png"])
    return cv2.imread("build/_g.png")

def cube(a, b, n):
    half = W / 2; src = np.float32([[0,0],[W,0],[W,H],[0,H]])
    base = np.zeros((H,W,3),np.uint8); base[:] = BGC
    for i in range(n):
        t = (i+1)/(n+1); e = 0.5-0.5*math.cos(math.pi*t); ang = e*math.pi/2
        D = 2.2*W + 0.9*W*math.sin(math.pi*t); f = 2.2*W
        img = base.copy(); faces = []
        for face, b0 in ((a,0.0),(b,math.pi/2)):
            th = b0-ang; nz = math.cos(th)
            if nz <= 0.01: continue
            pts = []
            for u,v in ((-half,-H/2),(half,-H/2),(half,H/2),(-half,H/2)):
                x = half*math.sin(th)+u*math.cos(th); z = half*math.cos(th)-u*math.sin(th)
                s = f/(D-(z-half)); pts.append([W/2+x*s, H/2+v*s])
            faces.append((nz, face, np.float32(pts)))
        for nz, face, pts in sorted(faces, key=lambda q:q[0]):
            M = cv2.getPerspectiveTransform(src, pts)
            sh = cv2.convertScaleAbs(face, alpha=0.45+0.55*nz, beta=0)
            cv2.copyTo(cv2.warpPerspective(sh,M,(W,H)), cv2.warpPerspective(np.full((H,W),255,np.uint8),M,(W,H)), img)
            cv2.polylines(img,[pts.astype(np.int32)],True,(230,214,56),2,cv2.LINE_AA)
        yield img

def transition(k, a, b):
    out, tmp = f"build/{modname}_tr{k}.mp4", f"build/{modname}_tr{k}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                          "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
    for fr in cube(grab(a,True), grab(b,False), int(TR*FPS)): p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait()==0: os.replace(tmp,out)
    return out

def chapter_audio(c):
    slots,_ = timeline_for(c); total = vdur(VID(c)); out = f"build/{c.CID}.wav"
    ins, fl = [], []
    for i,(st,_) in enumerate(slots):
        ins += ["-i", f"audio/{c.CID}_{i}.mp3"]
        fl.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(st*1000)}:all=1[a{i}]")
    n = len(slots)
    fl.append("".join(f"[a{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0:duration=longest,apad,atrim=0:{total:.3f}[o]")
    run(["ffmpeg","-y","-loglevel","error",*ins,"-filter_complex",";".join(fl),"-map","[o]","-ar","44100",out])
    return out

if not os.path.exists("build/whoosh.wav"):
    run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i",f"anoisesrc=d={TR}:c=pink:r=44100:a=0.5","-af",
         f"highpass=f=300,lowpass=f=5000,afade=t=in:d={TR/2},afade=t=out:st={TR/2}:d={TR/2},volume=0.35","-ac","2","build/whoosh.wav"])
V, A, marks, t = [], [], [], 0.0
for k, c in enumerate(mod.CHAPTERS):
    V.append(VID(c)); A.append(chapter_audio(c)); marks.append((t, c.SHORT if c.HOOK else c.TITLE))
    t += vdur(VID(c))
    if k < len(mod.CHAPTERS)-1:
        V.append(transition(k, VID(c), VID(mod.CHAPTERS[k+1]))); A.append("build/whoosh.wav"); t += TR
open(f"build/{modname}_v.txt","w").writelines(f"file '{os.path.abspath(p)}'\n" for p in V)
open(f"build/{modname}_a.txt","w").writelines(f"file '{os.path.abspath(p)}'\n" for p in A)
run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"build/{modname}_v.txt","-c","copy",f"build/{modname}_video.mp4"])
run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"build/{modname}_a.txt","-af","loudnorm=I=-16:TP=-1.5","-ar","44100",f"build/{modname}_audio.wav"])
os.makedirs("out", exist_ok=True)
run(["ffmpeg","-y","-loglevel","error","-i",f"build/{modname}_video.mp4","-i",f"build/{modname}_audio.wav","-map","0:v","-map","1:a",
     "-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",f"build/{modname}_final.mp4"])
os.replace(f"build/{modname}_final.mp4", f"out/{outname}.mp4")
with open(f"out/{outname}_章节.txt","w") as f:
    for st,name in marks: f.write(f"{int(st//60):02d}:{int(st%60):02d}  {name}\n")
print(outname, "length", round(t,1))
