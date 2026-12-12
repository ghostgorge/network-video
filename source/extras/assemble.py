"""3D cube transitions between chapters, narration mix, and final assembly."""
import subprocess, os, json, math, sys
import numpy as np, cv2
from common import timeline, DURS, GAP
from script import CHAPTERS

W, H, FPS = 1920, 1080, 30
TR = 1.0  # transition seconds
IDS = [c["id"] for c in CHAPTERS]
VID = "media/videos/chapters/1080p30/{}.mp4"
BGC = (0x20, 0x12, 0x0B)  # BGR of #0B1220
os.makedirs("build", exist_ok=True)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])


def grab(path, last):
    out = "build/_g.png"
    if last:
        run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.1", "-i", path, "-frames:v", "1", "-update", "1", out])
    else:
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-frames:v", "1", out])
    return cv2.imread(out)


def cube_frames(a, b, n):
    """rotate a cube 90 degrees left: face a leaves, face b (on the right side) arrives"""
    half = W / 2
    src = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    bgf = np.zeros((H, W, 3), np.uint8)
    bgf[:] = BGC
    for i in range(n):
        t = (i + 1) / (n + 1)
        e = 0.5 - 0.5 * math.cos(math.pi * t)
        ang = e * math.pi / 2
        D = 2.2 * W + 0.9 * W * math.sin(math.pi * t)  # camera pulls back mid-turn
        f = 2.2 * W * 1.0  # focal so that the front face fills the frame at rest
        img = bgf.copy()
        faces = []
        for face, base in ((a, 0.0), (b, math.pi / 2)):
            th = base - ang  # face normal angle around the y axis
            nz = math.cos(th)
            if nz <= 0.01:
                continue
            pts = []
            for (u, v) in ((-half, -H / 2), (half, -H / 2), (half, H / 2), (-half, H / 2)):
                # face plane: centre at distance half from the cube centre along its normal
                x = half * math.sin(th) + u * math.cos(th)
                z = half * math.cos(th) - u * math.sin(th)
                zc = D - (z - half) - 0.0
                s = f / zc
                pts.append([W / 2 + x * s, H / 2 + v * s])
            faces.append((nz, face, np.float32(pts)))
        faces.sort(key=lambda q: q[0])
        for nz, face, pts in faces:
            M = cv2.getPerspectiveTransform(src, pts)
            shade = cv2.convertScaleAbs(face, alpha=0.45 + 0.55 * nz, beta=0)
            warped = cv2.warpPerspective(shade, M, (W, H))
            mask = cv2.warpPerspective(np.full((H, W), 255, np.uint8), M, (W, H))
            cv2.copyTo(warped, mask, img)
            cv2.polylines(img, [pts.astype(np.int32)], True, (230, 214, 56), 2, cv2.LINE_AA)
        yield img


def make_transition(k, a_path, b_path):
    out = f"build/tr{k}.mp4"
    tmp = f"build/tr{k}.tmp.mp4"
    a, b = grab(a_path, True), grab(b_path, False)
    n = int(TR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for fr in cube_frames(a, b, n):
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    return out


def whoosh():
    out = "build/whoosh.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anoisesrc=d={TR}:c=pink:r=44100:a=0.5",
         "-af", f"highpass=f=300,lowpass=f=5000,afade=t=in:d={TR*0.5},afade=t=out:st={TR*0.5}:d={TR*0.5},volume=0.35",
         "-ac", "2", out])
    return out


def chapter_audio(cid):
    slots, _ = timeline(cid)
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                           VID.format(cid.upper())]))
    out = f"build/{cid}.wav"
    ins, fl = [], []
    for i, (st, _) in enumerate(slots):
        ins += ["-i", f"audio/{cid}_{i}.mp3"]
        fl.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(st*1000)}:all=1[a{i}]")
    n = len(slots)
    fl.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,apad,atrim=0:{total:.3f}[o]")
    run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "[o]", "-ar", "44100", out])
    return out


def main():
    parts_v, parts_a = [], []
    wh = whoosh()
    for k, cid in enumerate(IDS):
        parts_v.append(VID.format(cid.upper()))
        parts_a.append(chapter_audio(cid))
        if k < len(IDS) - 1:
            parts_v.append(make_transition(k, VID.format(cid.upper()), VID.format(IDS[k + 1].upper())))
            parts_a.append(wh)
    with open("build/v.txt", "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts_v)
    with open("build/a.txt", "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts_a)
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/v.txt", "-c", "copy", "build/video.mp4"])
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/a.txt",
         "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "build/audio.wav"])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", "build/video.mp4", "-i", "build/audio.wav", "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "build/final.tmp.mp4"])
    os.replace("build/final.tmp.mp4", "计算机网络入门_分章讲解.mp4")
    # chapter markers for the person
    t = 0.0
    marks = []
    for k, cid in enumerate(IDS):
        _, total = timeline(cid)
        marks.append((t, CHAPTERS[k]["title"]))
        t += total + (TR if k < len(IDS) - 1 else 0)
    with open("章节时间点.txt", "w") as f:
        for st, name in marks:
            f.write(f"{int(st//60):02d}:{int(st%60):02d}  {name}\n")
    print("total", round(t, 2))


if __name__ == "__main__":
    main()
