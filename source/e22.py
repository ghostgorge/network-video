from kit import *

EPN = 22


def seq_arrows(self, rows, xl=-4.0, xr=4.0, y0=1.7, dy=0.55, size=18):
    out = VGroup()
    for k, (t, col, d) in enumerate(rows):
        y = y0 - k * dy
        a, b = (P(xl, y), P(xr, y - 0.15)) if d > 0 else (P(xr, y), P(xl, y - 0.15))
        ar = Arrow(a, b, color=col, buff=0, stroke_width=4)
        lab = T(t, size, col, True).next_to(ar, UP, buff=0.0)
        self.run(GrowArrow(ar), FadeIn(lab), rt=0.45)
        out.add(VGroup(ar, lab))
    return out


def ends(self):
    self.build({"A": ("pc", "发送方", (-5.4, 0.3)), "B": ("server", "接收方", (5.4, 0.3), PURPLEC)}, rt=0.5)


class E22C0(Ep):
    CID, EP, HOOK = "e22c0", EPN, True
    TITLE, SHORT = "TCP 深入：窗口与拥塞控制", "TCP 深入"
    BEATS = ["同样是百兆宽带，为什么下载有时飞快，有时却慢得像蜗牛？",
             "答案藏在 TCP 里：它要在可靠、高效、不把网络挤爆之间不断权衡。",
             "这一集：可靠传输、滑动窗口、拥塞控制，以及 MSS 与 MTU。"]

    def b0(self):
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 100, 25], x_length=8.5, y_length=3.2, tips=False,
                  axis_config={"color": GREYC, "stroke_width": 2, "include_ticks": False}).move_to(P(0, 0.4))
        self.run(Create(ax), FadeIn(T("Mbps", 18, GREYC).next_to(ax, LEFT, buff=0.1).shift(UP * 1.2)), rt=0.5)
        ys = [5, 40, 92, 88, 20, 15, 60, 95, 30, 8, 70]
        curve = ax.plot_line_graph(list(range(11)), ys, line_color=AMBER, add_vertex_dots=False, stroke_width=4)
        self.run(Create(curve), rt=1.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("可靠", ["不丢 · 不乱 · 不重"], TEAL), ("高效", ["尽量把带宽用满"], AMBER), ("公平", ["别把网络挤爆"], PURPLEC)], y=0.5, rt=1.2, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("可靠传输", "序号 · 确认 · 重传", TEAL), ("滑动窗口", "流量控制", AMBER), ("拥塞控制", "慢启动 · 拥塞避免", PURPLEC), ("MSS / MTU", "隧道必踩的坑", GREENC)],
                   y=0.5, rt=1.3, head_size=30)
        self.hold()


class E22C1(Ep):
    CID, EP, TITLE = "e22c1", EPN, "第一节 · 可靠传输"
    BEATS = ["IP 只负责尽力而为地送，丢了、乱了、重复了都不管。TCP 在它之上，建立起可靠的连接。",
             "每个字节都有序号。接收方回 ACK，告诉对方下一个想要第几号，也就说明前面的都收到了。",
             "每发出一个报文，都会启动重传计时器；超时还没收到确认，就重发。",
             "更快的办法是快速重传：连续收到三个重复的 ACK，说明中间丢了一个，不用等超时，立刻重发。",
             "连接结束时四次挥手：双方各自发送 FIN，各自确认。主动关闭的一方还要再等一段时间，这叫 TIME_WAIT。"]

    def b0(self):
        self.fields([("IP 头", 3, GREYC), ("TCP 头 · 序号 / 确认号 / 窗口", 8, TEAL), ("数据", 5, AMBER)], pos=(0, 1.2), size=20, unit=0.65)
        self.cards([("IP", ["尽力而为", "会丢 · 会乱"], GREYC), ("TCP", ["面向连接", "可靠 · 有序"], TEAL)], y=-0.6, w=4.4, rt=0.9, head_size=30, body_size=22)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        ends(self)
        seq_arrows(self, [("Seq = 1 · 1000 字节", AMBER, 1), ("Seq = 1001 · 1000 字节", AMBER, 1), ("ACK = 2001（下一个要 2001）", GREENC, -1)])
        self.hold()

    def b2(self):
        self.wipe(0.3)
        ends(self)
        seq_arrows(self, [("Seq = 2001", AMBER, 1)], y0=1.7)
        x = Cross(scale_factor=0.2, stroke_color=REDC).move_to(P(1.6, 1.65))
        self.run(Create(x), rt=0.3)
        clock = VGroup(Circle(0.35, color=PURPLEC, stroke_width=3), Line(ORIGIN, UP * 0.25, color=PURPLEC, stroke_width=3)).move_to(P(-4.0, 0.3))
        self.run(FadeIn(clock), Rotate(clock[1], -TAU, about_point=clock[0].get_center()), rt=1.0)
        self.say("RTO 超时", (-4.0, -0.5), PURPLEC, 22, True)
        seq_arrows(self, [("重传 Seq = 2001", GREENC, 1)], y0=-1.0)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        ends(self)
        seq_arrows(self, [("Seq 2001  ✗ 丢失", REDC, 1), ("Seq 3001 · 4001 · 5001", AMBER, 1), ("ACK 2001  ×3 重复", PURPLEC, -1), ("立刻重传 Seq 2001", GREENC, 1)], dy=0.62)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        ends(self)
        seq_arrows(self, [("FIN", TEAL, 1), ("ACK", TEAL, -1), ("FIN", AMBER, -1), ("ACK", AMBER, 1)], dy=0.55)
        self.say("TIME_WAIT · 2MSL", (-4.6, -1.6), PURPLEC, 22, True)
        self.hold()


class E22C2(Ep):
    CID, EP, TITLE = "e22c2", EPN, "第二节 · 滑动窗口"
    BEATS = ["如果发一个包就等一次确认，大部分时间都浪费在等待上。滑动窗口允许一次连续发出多个报文。",
             "窗口内的数据可以直接发出；收到确认后，窗口向前滑动，新的数据进入窗口。",
             "窗口多大由接收方决定：它在每个 ACK 里通告自己还能收多少。这叫流量控制，防止把接收方撑爆。",
             "吞吐量的上限，大约等于窗口除以往返时延。窗口 64KB、往返 100 毫秒，最快也只有 5Mbps 左右；长距离高带宽链路，要开启窗口扩大选项。"]

    def strip(self, n=12, y=0.6):
        g = VGroup(*[VGroup(Rectangle(width=0.8, height=0.6).set_fill(PANEL, 1).set_stroke(GREYC, 2), T(str(k + 1), 20, WHITEC)) for k in range(n)]).arrange(RIGHT, buff=0.06).move_to(P(0, y))
        return g

    def b0(self):
        ends(self)
        seq_arrows(self, [("1", AMBER, 1), ("ACK", GREENC, -1), ("2", AMBER, 1), ("ACK", GREENC, -1)], y0=1.8, dy=0.5)
        self.say("停等：大部分时间在等", (0, -1.4), REDC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        st = self.strip()
        self.run(FadeIn(st), rt=0.4)
        win = SurroundingRectangle(VGroup(*st[0:4]), color=AMBER, buff=0.08, stroke_width=5)
        lab = T("发送窗口 = 4", 22, AMBER, True).next_to(win, UP, buff=0.15)
        self.run(Create(win), FadeIn(lab), rt=0.4)
        for k in range(4):
            self.run(st[k][0].animate.set_fill(AMBER, 0.5), rt=0.12)
        for k in range(3):
            self.run(st[k][0].animate.set_fill(GREENC, 0.6), win.animate.shift(RIGHT * 0.86), lab.animate.shift(RIGHT * 0.86), rt=0.4)
            self.run(st[k + 4][0].animate.set_fill(AMBER, 0.5), rt=0.15)
        self.add(VGroup(T("■ 已确认", 18, GREENC), T("■ 已发送未确认", 18, AMBER), T("■ 未发送", 18, GREYC)).arrange(RIGHT, buff=0.6).move_to(P(0, -0.6)))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        ends(self)
        seq_arrows(self, [("ACK · Window = 8000", GREENC, -1), ("ACK · Window = 2000（快满了）", AMBER, -1), ("ACK · Window = 0（暂停！）", REDC, -1)], dy=0.62)
        self.say("流量控制 = 接收方说了算", (0, -1.5), TEAL, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("吞吐量 ≈ 窗口 ÷ RTT", AMBER, 52, (0, 1.6))
        self.say("64 KB × 8 ÷ 0.1 s ≈ 5 Mbps", (0, 0.4), WHITEC, 30, True)
        self.say("Window Scale 选项 → 窗口可达 1 GB", (0, -0.7), GREENC, 26, True)
        self.hold()


class E22C3(Ep):
    CID, EP, TITLE = "e22c3", EPN, "第三节 · 拥塞控制"
    BEATS = ["流量控制照顾接收方，拥塞控制照顾的是整个网络。发送方自己维护一个拥塞窗口，实际发送量取两个窗口中较小的那个。",
             "开始时慢启动：拥塞窗口从很小开始，每个往返翻一倍，指数增长。",
             "到达门限后进入拥塞避免：每个往返只加一，线性增长，小心试探。",
             "一旦丢包，就认为网络拥塞，门限减半。如果是超时，窗口直接降回起点；如果是三个重复 ACK，就快速恢复，从门限附近继续。",
             "于是有了这条锯齿形的曲线。如今 Linux 默认使用 CUBIC；谷歌的 BBR 则通过测量带宽和时延来控速，不再依赖丢包。"]

    def axes(self):
        ax = Axes(x_range=[0, 24, 2], y_range=[0, 40, 8], x_length=10.5, y_length=3.6, tips=False,
                  axis_config={"color": GREYC, "stroke_width": 2, "include_ticks": False}).move_to(P(0.3, 0.3))
        self.run(Create(ax), FadeIn(T("cwnd", 20, GREYC).next_to(ax, LEFT, buff=0.1).shift(UP * 1.4)), FadeIn(T("RTT →", 20, GREYC).next_to(ax, DOWN, buff=0.1).shift(RIGHT * 4.6)), rt=0.5)
        self.ax = ax
        return ax

    def seg(self, xs, ys, col, rt):
        g = self.ax.plot_line_graph(xs, ys, line_color=col, add_vertex_dots=True, vertex_dot_radius=0.05, stroke_width=4)
        self.run(Create(g), rt=rt)
        return g

    def b0(self):
        self.cards([("rwnd", ["接收窗口", "接收方通告"], TEAL), ("cwnd", ["拥塞窗口", "发送方估计"], PURPLEC)], y=0.9, w=4.2, rt=0.9, head_size=32, body_size=22)
        self.big("发送量 = min(rwnd, cwnd)", AMBER, 44, (0, -1.1))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        ax = self.axes()
        th = DashedLine(ax.c2p(0, 16), ax.c2p(24, 16), color=AMBER, stroke_width=2)
        self.run(Create(th), FadeIn(T("ssthresh 16", 18, AMBER).next_to(ax.c2p(0, 16), LEFT, buff=0.1)), rt=0.4)
        self.M["th"] = th
        self.seg([0, 1, 2, 3, 4], [1, 2, 4, 8, 16], TEAL, 1.2)
        self.say("慢启动 · ×2", (-3.4, 0.9), TEAL, 22, True)
        self.hold()

    def b2(self):
        self.seg([4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28], GREENC, 1.6)
        self.say("拥塞避免 · +1", (-1.4, 1.3), GREENC, 22, True)
        self.hold()

    def b3(self):
        x = Cross(scale_factor=0.15, stroke_color=REDC, stroke_width=5).move_to(self.ax.c2p(16, 28))
        self.run(Create(x), FadeIn(T("丢包", 18, REDC, True).next_to(x, UP, buff=0.05)), rt=0.4)
        th2 = DashedLine(self.ax.c2p(16, 14), self.ax.c2p(24, 14), color=REDC, stroke_width=2)
        self.run(Create(th2), FadeIn(T("门限减半 → 14", 18, REDC).next_to(th2, DOWN, buff=0.08).shift(RIGHT * 1.6)), rt=0.4)
        self.seg([16, 17, 18, 19, 20, 21, 22, 23], [14, 15, 16, 17, 18, 19, 20, 21], AMBER, 1.0)
        self.say("快速恢复（3 个重复 ACK）", (4.4, 1.5), AMBER, 20, True)
        ghost = self.ax.plot_line_graph([16, 17, 18, 19], [1, 2, 4, 8], line_color=REDC, add_vertex_dots=False, stroke_width=2).set_stroke(opacity=0.6)
        self.run(Create(ghost), FadeIn(T("超时：回到 1", 18, REDC).move_to(self.ax.c2p(20.5, 5))), rt=0.6)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("Reno", ["经典锯齿", "丢包 → 减半"], GREYC), ("CUBIC", ["Linux 默认", "三次函数增长"], TEAL), ("BBR", ["测带宽 + 时延", "不靠丢包"], GREENC)], y=0.5, rt=1.2, body_size=22)
        self.hold()


class E22C4(Ep):
    CID, EP, TITLE = "e22c4", EPN, "第四节 · MSS、MTU 与小结"
    BEATS = ["以太网的 MTU 通常是 1500 字节。减去 20 字节 IP 头、20 字节 TCP 头，一个 TCP 段最多携带 1460 字节数据，这叫 MSS。",
             "隧道会额外加头：PPPoE 加 8 字节，GRE、IPsec 加得更多。报文超过 MTU 又不允许分片，就会被丢弃，表现为 ping 得通，网页却打不开。",
             "解决办法是在隧道或拨号接口上调整 TCP MSS，比如设成 1400，让两端在握手时就协商出更小的报文。",
             "排查技巧：用 ping 带上不分片标志，指定包的大小，逐步试出路径上最小的 MTU。",
             "小结：序号和确认保证可靠，滑动窗口提高效率，拥塞控制保护网络，MSS 要和 MTU 配合好。",
             "下一集：IPv6 路由与过渡技术。"]

    def b0(self):
        g = self.fields([("IP 头 20", 2, GREYC), ("TCP 头 20", 2, TEAL), ("数据 · MSS 1460", 14.6, AMBER)], pos=(0, 0.9), size=20, unit=0.6)
        br = BraceBetweenPoints(g.get_corner(DL), g.get_corner(DR), DOWN, color=WHITEC)
        self.run(GrowFromCenter(br), FadeIn(T("MTU 1500", 26, WHITEC, True).next_to(br, DOWN, buff=0.1)), rt=0.5)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.fields([("新 IP 20", 2, PURPLEC), ("GRE 4", 1, PURPLEC), ("ESP 头尾 ≈ 50", 3, AMBER), ("原 IP 20", 2, GREYC), ("TCP 20", 2, TEAL), ("数据 1460", 10, AMBER)], pos=(0, 1.6), size=17, unit=0.6)
        self.say("> 1500 · DF 不许分片 → 丢弃", (0, 0.6), REDC, 26, True)
        self.cards([("ping", ["小包 ✓"], GREENC), ("打开网页", ["大包 ✗ 卡住"], REDC)], y=-0.8, w=3.6, rt=0.8, head_size=26, body_size=22)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("pc", "客户端", (-5.0, 0.4)), "R": ("router", "Tunnel0", (0, 0.4)), "S": ("server", "服务器", (5.0, 0.4), PURPLEC)}, [("A", "R"), ("R", "S", AMBER, 6)], rt=0.6)
        self.mark("R", "tcp adjust-mss 1400", AMBER, UP, 22)
        self.go(["A", "R"], TEAL, rt=0.6, text="SYN MSS 1460", s=1.2)
        self.go(["R", "S"], GREENC, rt=0.6, text="SYN MSS 1400", s=1.2)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        rows = [("ping -f -l 1472 10.1.1.1", "需要分片，但设置了 DF", REDC), ("ping -f -l 1400 10.1.1.1", "回复 ✓", GREENC), ("ping -f -l 1436 10.1.1.1", "回复 ✓ → 路径 MTU ≈ 1464", AMBER)]
        g = VGroup()
        for c, r, col in rows:
            g.add(VGroup(T("> " + c, 22, WHITEC), T(r, 20, col, True)).arrange(DOWN, aligned_edge=LEFT, buff=0.08))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        box = SurroundingRectangle(g, buff=0.3, corner_radius=0.15).set_fill(PANEL, 0.95).set_stroke(GREENC, 2)
        VGroup(box, g).move_to(P(0, 0.6))
        self.run(FadeIn(box), LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.4), rt=1.4)
        self.say("Linux：ping -M do -s 1472", (0, -1.6), GREYC, 20)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("可靠", ["序号 · ACK · 重传"], TEAL), ("滑动窗口", ["流量控制"], AMBER), ("拥塞控制", ["慢启动 · 避免 · 恢复"], PURPLEC), ("MSS", ["≤ MTU - 40"], GREENC)],
                   y=0.3, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("IPv6 路由与过渡", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E22C0, E22C1, E22C2, E22C3, E22C4]
