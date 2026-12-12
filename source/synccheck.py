import re, subprocess, sys, importlib
import publish
n = int(sys.argv[1])
ep = [e for e in publish.episodes() if e["n"] == n][0]
out = subprocess.run(["ffmpeg", "-i", ep["file"], "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True).stderr
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
worst = 0
for a, b, t in publish.cues(ep):
    near = min(ends, key=lambda e: abs(e - a)) if ends else 0
    worst = max(worst, abs(near - a))
print(f"ep{n}: {len(publish.cues(ep))} cues, max onset offset {worst:.3f}s, duration {publish.vdur(ep['file']):.1f}s")
