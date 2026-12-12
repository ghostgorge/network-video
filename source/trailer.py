import json, os, subprocess, urllib.request
from PIL import Image, ImageDraw
from publish import episodes, F, grid, center, BG, TEAL, AMBER, GREY, WHITE

W, H = 1920, 1080
os.makedirs("build/trailer", exist_ok=True)
TEXT = ("为什么换了一台交换机，整个楼层的网络就瘫了？为什么两条线路，流量却只走一条？"
        "这套系列，从一根网线讲起：VLAN、生成树、OSPF、IS-IS、BGP，NAT、ACL、防火墙，VRRP 和负载均衡。"
        "再往上，是 MPLS VPN、QoS、组播、IPsec、数据中心和网络自动化；还有无线、802.1X、TCP、IPv6 过渡和 SRv6。"
        "然后动手：在 eNSP 里一条条敲出配置；遇到故障，学会分层排查；最后，把知识整理成考点，迎接认证和面试。"
        "三十九集动画，由浅入深，把网络彻底讲清楚。网络从入门到精通，现在开始。")
SEG = 1.4


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-800:])


def card(path, lines):
    im = Image.new("RGB", (W, H), BG)
    grid(im, 60)
    d = ImageDraw.Draw(im)
    for y, t, sz, col in lines:
        center(d, y, t, F(sz), col, W)
    im.save(path)


def label(path, n, short):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = f"第 {n} 集 · {short}"
    w = d.textlength(t, font=F(44))
    d.rounded_rectangle([60, H - 150, 60 + w + 60, H - 70], radius=16, fill=(11, 18, 32, 220), outline=AMBER, width=3)
    d.text((90, H - 140), t, font=F(44), fill=WHITE)
    im.save(path)


def still(png, dur, out):
    run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", png, "-vf", f"format=yuv420p,loop=-1:1,trim=duration={dur},fade=t=in:d=0.4,fade=t=out:st={dur - 0.4}:d=0.4",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", out])


eps = episodes()
parts = []
card("build/trailer/intro.png", [(330, "网络从入门到精通", 120, WHITE), (520, "39 集动画 · 原理 · 实验 · 排错 · 备考", 44, AMBER)])
still("build/trailer/intro.png", 3.0, "build/trailer/p_intro.mp4")
parts.append("build/trailer/p_intro.mp4")
for e in eps:
    ch = e["chapters"][2]
    t0 = ch["start"] + ch["dur"] * 0.45
    lp = f"build/trailer/l{e['n']}.png"
    label(lp, e["n"], e["short"])
    out = f"build/trailer/p{e['n']:02d}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.2f}", "-t", f"{SEG}", "-i", e["file"], "-i", lp, "-filter_complex",
         "[0:v]crop=1920:840:0:0,pad=1920:1080:0:0:color=0x0B1220[v];[v][1:v]overlay=0:0,format=yuv420p[o]", "-map", "[o]", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", "30", out])
    parts.append(out)
names = [f"{e['n']:02d} {e['short']}" for e in eps]
lines = [(90, "网络从入门到精通", 64, WHITE)]
for r in range(10):
    lines.append((200 + r * 64, "   ".join(names[r * 4:r * 4 + 4]), 28, [TEAL, AMBER, GREY][r % 3]))
lines.append((880, "现在开始", 52, AMBER))
card("build/trailer/outro.png", lines)
still("build/trailer/outro.png", 6.0, "build/trailer/p_outro.mp4")
parts.append("build/trailer/p_outro.mp4")
open("build/trailer/list.txt", "w").writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/trailer/list.txt", "-c", "copy", "build/trailer/video.mp4"])

vo = "build/trailer/vo.mp3"
if not os.path.exists(vo):
    body = json.dumps({"text": TEXT, "model_id": "eleven_v4", "language_code": "zh"}).encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/pTOe8BQRdydOEIgv0wFL?output_format=mp3_44100_128", data=body,
                                 headers={"xi-api-key": os.environ["XI_KEY"], "Content-Type": "application/json"})
    open(vo, "wb").write(urllib.request.urlopen(req, timeout=180).read())
vd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "build/trailer/video.mp4"]))
ad = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo]))
print("video", round(vd, 1), "voice", round(ad, 1))
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "build/trailer/video.mp4", "-i", vo, "-filter_complex",
     f"[1:a]adelay=600:all=1,apad,atrim=0:{vd:.2f},loudnorm=I=-16[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", "out/系列预告片.mp4"])
print("ok")
