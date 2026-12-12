"""Publishing assets from finished episodes: SRT subtitles, covers, 9:16 clips (one per section)."""
import glob, importlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from kit import timeline_for, wrap_sub, DURS, GAP

FONT_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_M = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
F = lambda sz, b=True: ImageFont.truetype(FONT_B if b else FONT_M, sz, index=2)
BG, TEAL, AMBER, GREY, WHITE, PURPLE = (11, 18, 32), (56, 214, 230), (255, 184, 77), (140, 155, 180), (238, 243, 250), (167, 139, 250)
OUT = "out"
os.makedirs(f"{OUT}/srt", exist_ok=True)
os.makedirs(f"{OUT}/covers", exist_ok=True)
os.makedirs(f"{OUT}/shorts", exist_ok=True)
os.makedirs("build/shorts", exist_ok=True)


def vdur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def episodes():
    eps = []
    for n in range(1, 61):
        try:
            m = importlib.import_module(f"e{n:02d}")
        except ModuleNotFoundError:
            continue
        files = glob.glob(f"{OUT}/第{n:02d}集_*.mp4")
        if not files:
            continue
        chs, off = [], 0.0
        for k, c in enumerate(m.CHAPTERS):
            d = vdur(f"media/videos/e{n:02d}/1080p30/{c.__name__}.mp4")
            chs.append(dict(cls=c, start=off, dur=d))
            off += d + (1.0 if k < len(m.CHAPTERS) - 1 else 0)
        eps.append(dict(n=n, file=files[0], title=m.CHAPTERS[0].TITLE, short=m.CHAPTERS[0].SHORT, chapters=chs))
    return eps


def ts(t, sep=","):
    h, r = divmod(max(t, 0), 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)) % 1000:03d}"


def cues(ep, ch_filter=None):
    out = []
    for ch in ep["chapters"]:
        if ch_filter is not None and ch is not ch_filter:
            continue
        c = ch["cls"]
        slots, _ = timeline_for(c)
        base = ch["start"] if ch_filter is None else 0.0
        for (st, ln), text in zip(slots, c.BEATS):
            out.append((base + st, base + st + ln - 0.05, text))
    return out


def write_srt(ep):
    lines = []
    for i, (a, b, t) in enumerate(cues(ep), 1):
        lines += [str(i), f"{ts(a)} --> {ts(b)}", "\n".join(wrap_sub(t)), ""]
    p = f"{OUT}/srt/{os.path.basename(ep['file'])[:-4]}.srt"
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    return p


def grid(img, step=54, col=(22, 34, 58)):
    d = ImageDraw.Draw(img)
    for x in range(0, img.width, step):
        d.line([(x, 0), (x, img.height)], fill=col)
    for y in range(0, img.height, step):
        d.line([(0, y), (img.width, y)], fill=col)


def center(d, y, text, font, fill, W):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)


def cover(ep):
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), BG)
    grid(im, 60)
    d = ImageDraw.Draw(im)
    big = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(big).text((1180, 300), f"{ep['n']:02d}", font=F(560), fill=(56, 214, 230, 40))
    im = Image.alpha_composite(im.convert("RGBA"), big).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 18, H], fill=AMBER)
    d.text((120, 120), "网络从入门到精通", font=F(54), fill=AMBER)
    d.text((120, 210), f"第 {ep['n']} 集", font=F(64), fill=TEAL)
    title = ep["title"]
    size = 132 if len(title) <= 10 else (104 if len(title) <= 14 else 84)
    d.text((120, 330), title, font=F(size), fill=WHITE)
    d.rectangle([120, 360 + size + 40, 420, 360 + size + 52], fill=AMBER)
    y = 360 + size + 110
    for ch in ep["chapters"][1:]:
        d.text((120, y), "—  " + ch["cls"].TITLE.split(" · ")[1], font=F(40, False), fill=GREY)
        y += 62
    p = f"{OUT}/covers/第{ep['n']:02d}集_封面.png"
    im.save(p)
    return p


def short_bg(ep, ch, idx, total):
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), BG)
    grid(im)
    d = ImageDraw.Draw(im)
    center(d, 150, "网络从入门到精通", F(50), AMBER, W)
    center(d, 240, f"第 {ep['n']} 集 · {ep['short']}", F(58), TEAL, W)
    sect = "开场" if ch["cls"].HOOK else ch["cls"].TITLE.split(" · ")[1]
    size = 92 if len(sect) <= 9 else (74 if len(sect) <= 13 else 60)
    center(d, 360, sect, F(size), WHITE, W)
    d.rectangle([W / 2 - 120, 360 + size + 40, W / 2 + 120, 360 + size + 50], fill=AMBER)
    # video frame border
    d.rounded_rectangle([18, 598, W - 18, 598 + 476], radius=16, outline=(56, 214, 230), width=4)
    center(d, 1760, f"本集第 {idx + 1} / {total} 段 · 完整版见合集", F(34, False), GREY, W)
    p = f"build/shorts/bg_{ep['n']:02d}_{idx}.png"
    im.save(p)
    return p


def ass_for(ep, ch):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Noto Sans CJK SC,62,&H00FAF3EE,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,3,0,8,70,70,1150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for a, b, t in cues(ep, ch):
        ev.append(f"Dialogue: 0,{ts(a, '.')[:-1]},{ts(b, '.')[:-1]},Sub,,0,0,0,,{t.rstrip('，。')}")
    p = f"build/shorts/sub_{ep['n']:02d}_{ep['chapters'].index(ch)}.ass"
    open(p, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
    return p


def make_short(job):
    ep, k = job
    ch = ep["chapters"][k]
    sect = "开场" if ch["cls"].HOOK else ch["cls"].TITLE.split(" · ")[1].replace("：", "_").replace(" ", "").replace("/", "_").replace("、", "_")
    out = f"{OUT}/shorts/第{ep['n']:02d}集_{k}_{sect}.mp4"
    if os.path.exists(out):
        return out, "cached"
    bg = short_bg(ep, ch, k, len(ep["chapters"]))
    ass = ass_for(ep, ch)
    tmp = out[:-4] + ".tmp.mp4"
    fc = (f"[0:v]crop=1920:840:0:0,scale=1060:464[v];[1:v][v]overlay=10:604,subtitles={ass}[o]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ch['start']:.3f}", "-t", f"{ch['dur']:.3f}", "-i", ep["file"], "-loop", "1", "-framerate", "30", "-i", bg,
           "-filter_complex", fc, "-map", "[o]", "-map", "0:a", "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
           "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", tmp]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode == 0:
        os.replace(tmp, out)
        return out, "ok"
    return out, "FAIL " + r.stderr[-300:]


if __name__ == "__main__":
    what = sys.argv[1]
    eps = episodes()
    only = set(int(x) for x in sys.argv[2:]) if len(sys.argv) > 2 else None
    if only:
        eps = [e for e in eps if e["n"] in only]
    if what == "srt":
        for e in eps:
            print(write_srt(e))
    elif what == "covers":
        for e in eps:
            print(cover(e))
    elif what == "shorts":
        jobs = [(e, k) for e in eps for k in range(len(e["chapters"]))]
        with ThreadPoolExecutor(2) as ex:
            for out, st in ex.map(make_short, jobs):
                print(out, st, flush=True)
    elif what == "index":
        json.dump([dict(n=e["n"], title=e["title"], file=e["file"], chapters=[(c["cls"].__name__, round(c["start"], 2), round(c["dur"], 2)) for c in e["chapters"]]) for e in eps],
                  open("build/index.json", "w"), ensure_ascii=False, indent=1)
        print(len(eps), "episodes")
