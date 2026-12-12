import json, os, subprocess, sys, time, urllib.request, importlib
from concurrent.futures import ThreadPoolExecutor
KEY = os.environ["XI_KEY"]; VOICE = "pTOe8BQRdydOEIgv0wFL"
mod = importlib.import_module(sys.argv[1])
redo = set(sys.argv[2:])
os.makedirs("audio", exist_ok=True)
from kit import TTS_FIX

def gen(job):
    path, text = job
    if path in redo and os.path.exists(path): os.remove(path)
    if os.path.exists(path) and os.path.getsize(path) > 3000: return path, "cached"
    for k, v in TTS_FIX.items(): text = text.replace(k, v)
    body = json.dumps({"text": text, "model_id": "eleven_v4", "language_code": "zh"}).encode()
    err = ""
    for a in range(5):
        try:
            req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
                                         data=body, headers={"xi-api-key": KEY, "Content-Type": "application/json"})
            d = urllib.request.urlopen(req, timeout=180).read()
            if len(d) > 3000:
                open(path, "wb").write(d); return path, "ok"
        except Exception as e: err = str(e)
        time.sleep(4 * (a + 1))
    return path, "FAILED " + err

jobs = [(f"audio/{c.CID}_{i}.mp3", t) for c in mod.CHAPTERS for i, t in enumerate(c.BEATS)]
with ThreadPoolExecutor(3) as ex:
    bad = [r for r in ex.map(gen, jobs) if r[1].startswith("FAILED")]
print("failed:", bad)
durs = json.load(open("durs.json")) if os.path.exists("durs.json") else {}
dur = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
for c in mod.CHAPTERS:
    durs[c.CID] = [round(dur(f"audio/{c.CID}_{i}.mp3"), 3) for i in range(len(c.BEATS))]
json.dump(durs, open("durs.json", "w"), indent=0)
tot = sum(sum(durs[c.CID]) for c in mod.CHAPTERS)
print({c.CID: round(sum(durs[c.CID]), 1) for c in mod.CHAPTERS}, "speech", round(tot, 1), "chars", sum(len(t) for _, t in jobs))
