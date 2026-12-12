from kit import *

EPN = 3


def bits_row(self, groups, colors, pos, size=20, cell=0.34, show=True, rt=1.0):
    """groups: list of 8-char bit strings; colors: per-bit color list (len 32)"""
    g = VGroup()
    k = 0
    for gi, bits in enumerate(groups):
        oct_ = VGroup()
        for b in bits:
            sq = Square(cell).set_fill(colors[k], 0.25).set_stroke(colors[k], 1.5)
            oct_.add(VGroup(sq, T(b, size, WHITEC).move_to(sq)))
            k += 1
        oct_.arrange(RIGHT, buff=0.02)
        g.add(oct_)
    g.arrange(RIGHT, buff=0.18).move_to(P(*pos))
    if show:
        self.run(LaggedStart(*[FadeIn(o, shift=DOWN * 0.15) for o in g], lag_ratio=0.2), rt=rt)
    return g


def b8(n):
    return format(n, "08b")


class E03C0(Ep):
    CID, EP, HOOK = "e03c0", EPN, True
    TITLE, SHORT = "IP 编址、子网与 IPv6", "IP 编址与 IPv6"
    BEATS = ["上一集解决了二层的问题。可数据一旦要跨网段，就得靠 IP 地址来找路。",
             "192.168.1.10，后面跟着一个 24，这到底是什么意思？IPv4 地址又为什么会用光？",
             "这一集，我们把 IPv4 子网和 IPv6 一次讲透。"]

    def b0(self):
        self.build({"R": ("router", "路由器", (0, 0.6)), "A": ("pc", "192.168.1.10", (-4.5, 0.6)), "B": ("pc", "10.0.0.8", (4.5, 0.6))},
                   [("A", "R"), ("R", "B")], rt=1.0)
        self.go(["A", "R", "B"], AMBER, rt=1.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("192.168.1.10 / 24", WHITEC, 80, (0, 0.8))
        self.say("?", (5.3, 0.8), AMBER, 80, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        a = T("IPv4", 90, TEAL, True).move_to(P(-3, 0.5))
        b = T("IPv6", 90, AMBER, True).move_to(P(3, 0.5))
        ar = Arrow(P(-1.4, 0.5), P(1.4, 0.5), color=WHITEC, stroke_width=6)
        self.run(FadeIn(a), rt=0.5)
        self.run(GrowArrow(ar), FadeIn(b, shift=LEFT), rt=0.8)
        self.hold()


class E03C1(Ep):
    CID, EP, TITLE = "e03c1", EPN, "第一节 · IPv4 地址与掩码"
    BEATS = ["IPv4 地址一共 32 位，分成 4 段，每段 8 位，再写成十进制，这就是点分十进制。",
             "地址分两部分：前面是网络位，标识在哪个网络；后面是主机位，标识是哪台设备。",
             "子网掩码告诉我们哪几位是网络位。255.255.255.0，就是前 24 位为网络位，简写成斜杠 24。",
             "地址和掩码按位做与运算，就得到网络地址。网络地址相同的设备，处在同一个网段，可以直接通信。",
             "要访问别的网段，就把数据交给网关，也就是本网段出口路由器的地址。"]

    def b0(self):
        dec = VGroup(*[T(x, 52, WHITEC, True) for x in ["192", ".", "168", ".", "1", ".", "10"]]).arrange(RIGHT, buff=0.25).move_to(P(0, 2.2))
        self.run(Write(dec), rt=0.8)
        self.M["dec"] = dec
        self.M["bits"] = bits_row(self, [b8(192), b8(168), b8(1), b8(10)], [GREYC] * 32, (0, 0.9), rt=1.2)
        self.M["n32"] = self.say("32 位 = 4 × 8 位", (0, -0.2), GREYC, 24)
        self.hold()

    def b1(self):
        bits = self.M["bits"]
        anims = []
        for gi, o in enumerate(bits):
            for cell in o:
                col = TEAL if gi < 3 else AMBER
                anims.append(cell[0].animate.set_fill(col, 0.35).set_stroke(col, 2))
        self.run(*anims, FadeOut(self.M["n32"]), rt=0.8)
        b1 = Brace(VGroup(*bits[:3]), DOWN, color=TEAL)
        b2 = Brace(bits[3], DOWN, color=AMBER)
        self.run(FadeIn(b1), FadeIn(T("网络位：在哪个网络", 24, TEAL, True).next_to(b1, DOWN, buff=0.1)),
                 FadeIn(b2), FadeIn(T("主机位：哪台设备", 24, AMBER, True).next_to(b2, DOWN, buff=0.1)), rt=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.say("IP", (-6.0, 2.2), GREYC, 24)
        bits_row(self, [b8(192), b8(168), b8(1), b8(10)], [TEAL] * 24 + [AMBER] * 8, (0.4, 2.2), rt=0.5)
        self.say("掩码", (-6.0, 1.3), GREYC, 24)
        m = bits_row(self, ["11111111"] * 3 + ["00000000"], [TEAL] * 24 + [GREYC] * 8, (0.4, 1.3), rt=0.8)
        self.say("255.255.255.0   =   / 24", (0, 0.3), WHITEC, 34, True)
        self.hold()

    def b3(self):
        line = Line(P(-5.6, -0.25), P(6.2, -0.25), color=GREYC)
        self.run(Create(line), FadeIn(T("与 AND", 22, GREYC).move_to(P(-6.0, -0.25))), rt=0.4)
        self.say("网络", (-6.0, -0.8), GREYC, 24)
        bits_row(self, [b8(192), b8(168), b8(1), "00000000"], [TEAL] * 24 + [GREYC] * 8, (0.4, -0.8), rt=0.8)
        self.say("= 网络地址 192.168.1.0", (0, -1.8), TEAL, 32, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"A": ("pc", "192.168.1.10", (-5.2, 0.4)), "B": ("pc", "192.168.1.20", (-5.2, -1.6), None, 0.8),
                    "S": ("switch", None, (-2.6, -0.4), None, 0.8),
                    "R": ("router", "网关 192.168.1.1", (0.6, -0.4)), "C": ("pc", "10.0.0.8", (4.6, -0.4))},
                   [("A", "S"), ("B", "S"), ("S", "R"), ("R", "C")], rt=1.0)
        self.go(["A", "S", "B"], TEAL, rt=0.9)
        self.say("同网段：直接送", (-4, 1.6), TEAL, 22)
        self.go(["A", "S", "R", "C"], AMBER, rt=1.4)
        self.say("跨网段：交给网关", (2.6, 1.0), AMBER, 22)
        self.hold()


class E03C2(Ep):
    CID, EP, TITLE = "e03c2", EPN, "第二节 · 子网划分"
    BEATS = ["一个掩码 24 位的网段，有 254 个可用地址。如果部门只有 50 台电脑，就太浪费了。",
             "子网划分，就是向主机位借位。比如把 192.168.1.0 借 2 位，掩码变成 26 位，切出 4 个子网。",
             "每个子网 64 个地址：第一个是网络地址，最后一个是广播地址，真正可用的是 62 个。",
             "公式很简单：主机位有 n 位，可用地址就是 2 的 n 次方减 2。",
             "按需使用不同长度的掩码，叫 VLSM；反过来，把多个连续的小网段合并成一条路由，叫路由汇总。"]

    def b0(self):
        bar = RoundedRectangle(corner_radius=0.1, width=10, height=0.8).set_stroke(GREYC, 2).move_to(P(0, 0.8))
        used = Rectangle(width=10 * 50 / 254, height=0.7).set_fill(TEAL, 0.8).set_stroke(width=0).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.05)
        self.run(Create(bar), rt=0.4)
        self.run(GrowFromEdge(used, LEFT), rt=0.8)
        self.say("254 个可用地址", (0, 1.7), WHITEC, 28, True)
        self.say("只用 50 个", (-3.2, -0.1), TEAL, 24)
        self.say("浪费 204 个", (2.5, -0.1), REDC, 24)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        cols = [TEAL] * 24 + [PURPLEC] * 2 + [AMBER] * 6
        bits_row(self, [b8(192), b8(168), b8(1), "00000000"], cols, (0, 2.2), rt=0.8)
        self.say("借 2 位", (3.05, 2.85), PURPLEC, 22, True)
        self.say("/24  →  /26 · 2² = 4 个子网", (0, 1.25), WHITEC, 30, True)
        blocks = VGroup()
        for k, col in enumerate([TEAL, AMBER, PURPLEC, GREENC]):
            r = RoundedRectangle(corner_radius=0.1, width=2.9, height=0.8).set_fill(col, 0.2).set_stroke(col, 2)
            blocks.add(VGroup(r, T(f"192.168.1.{k * 64} /26", 22, WHITEC, True).move_to(r)))
        blocks.arrange(RIGHT, buff=0.2).move_to(P(0, 0.0))
        self.run(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in blocks], lag_ratio=0.2), rt=1.0)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        rows = [[f"192.168.1.{k * 64}", f".{k * 64 + 1} – .{k * 64 + 62}", f"192.168.1.{k * 64 + 63}"] for k in range(4)]
        tb = self.table(None, ["网络地址", "可用范围", "广播地址"], rows, (0, 0.8), TEAL, 22, [3.0, 2.8, 3.0], rt=1.4, rowh=0.5)
        self.hl(tb.rows[1], AMBER)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("可用地址 = 2ⁿ − 2", WHITEC, 70, (0, 1.2))
        self.say("n = 6  →  64 − 2 = 62", (0, -0.1), AMBER, 36, True)
        self.say("减去的 2 个：网络地址 + 广播地址", (0, -1.0), GREYC, 24)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        sizes = [("/26 · 62 台", 4.0, TEAL), ("/27 · 30 台", 2.0, AMBER), ("/28 · 14 台", 1.0, PURPLEC), ("/30 · 互联", 0.5, GREENC)]
        g = VGroup()
        for lab, w, col in sizes:
            r = Rectangle(width=w * 1.25, height=0.8).set_fill(col, 0.3).set_stroke(col, 2)
            g.add(VGroup(r, T(lab, 18, WHITEC, True).move_to(r)))
        g.arrange(RIGHT, buff=0.08).move_to(P(0, 1.8))
        self.run(LaggedStart(*[GrowFromEdge(x, LEFT) for x in g], lag_ratio=0.25), FadeIn(T("VLSM", 30, WHITEC, True).next_to(g, LEFT, buff=0.3)), rt=1.2)
        nets = VGroup(*[tag(f"192.168.{k}.0/24", BLUEC, 22) for k in range(4)]).arrange(DOWN, buff=0.12).move_to(P(-3.2, -0.6))
        self.run(LaggedStart(*[FadeIn(n) for n in nets], lag_ratio=0.15), rt=0.8)
        summ = tag("192.168.0.0/22", AMBER, 30).move_to(P(3.2, -0.6))
        ar = Arrow(P(-1.4, -0.6), P(1.3, -0.6), color=WHITEC)
        self.run(GrowArrow(ar), FadeIn(summ, shift=LEFT * 0.3), FadeIn(T("路由汇总", 24, AMBER, True).next_to(summ, UP, buff=0.15)), rt=0.9)
        self.hold()


class E03C3(Ep):
    CID, EP, TITLE = "e03c3", EPN, "第三节 · 为什么需要 IPv6"
    BEATS = ["32 位地址理论上只有约 43 亿个，全球的 IPv4 公网地址已经分配殆尽。",
             "NAT 让很多设备共用一个公网地址，但也破坏了端到端通信。根本的办法是 IPv6。",
             "IPv6 地址长 128 位，数量多到可以给地球上的每一粒沙子都分配地址。",
             "它用冒号分成 8 段，每段 16 位，用十六进制书写。",
             "两条缩写规则：每段开头的 0 可以省略；连续全 0 的段可以用双冒号代替，但一个地址里只能用一次。",
             "IPv6 同样用前缀长度表示网络部分，局域网通常用 64 位前缀，后 64 位是接口标识。"]

    def b0(self):
        self.big("2³² ≈ 43 亿", WHITEC, 80, (0, 1.0))
        self.say("IPv4 公网地址 · 已分配殆尽", (0, -0.4), REDC, 32, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        nodes = {"N": ("router", "NAT", (0, 0.6)), "I": ("cloud", "Internet", (4.4, 0.6), None, 1.1)}
        links = [("N", "I")]
        for k in range(4):
            nodes[f"p{k}"] = ("pc", f"192.168.1.{k + 2}", (-4.6, 2.0 - k * 1.1), None, 0.6)
            links.append(("N", f"p{k}"))
        self.build(nodes, links, rt=1.0)
        self.say("共用 1 个公网 IP", (2.2, 1.65), AMBER, 22)
        self.go_many([[f"p{k}", "N", "I"] for k in range(4)], AMBER, rt=1.3, lag=0.15)
        self.say("外部无法直接找到内部主机", (0, -2.2), REDC, 24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.big("2¹²⁸ ≈ 3.4 × 10³⁸", AMBER, 76, (0, 1.0))
        self.say("128 位 · 几乎用不完", (0, -0.4), WHITEC, 32, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        segs = ["2001", "0DB8", "0000", "0000", "0008", "0800", "200C", "417A"]
        g = VGroup()
        for k, s in enumerate(segs):
            r = RoundedRectangle(corner_radius=0.08, width=1.35, height=0.75).set_fill(AMBER if k < 4 else TEAL, 0.18).set_stroke(AMBER if k < 4 else TEAL, 2)
            g.add(VGroup(r, T(s, 28, WHITEC, True).move_to(r)))
        g.arrange(RIGHT, buff=0.12).move_to(P(0, 1.6))
        self.run(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in g], lag_ratio=0.1), rt=1.0)
        self.M["g"] = g
        self.say("8 段 × 16 位 · 十六进制", (0, 0.6), GREYC, 26)
        self.hold()

    def b4(self):
        a = T("2001:0DB8:0000:0000:0008:0800:200C:417A", 36, WHITEC, True).move_to(P(0, -0.3))
        b = T("2001:DB8:0:0:8:800:200C:417A", 36, AMBER, True).move_to(P(0, -1.0))
        c = T("2001:DB8::8:800:200C:417A", 40, GREENC, True).move_to(P(0, -1.8))
        self.run(FadeIn(a), rt=0.5)
        self.run(TransformFromCopy(a, b), FadeIn(T("① 省略前导 0", 22, AMBER).next_to(b, RIGHT, buff=0.3)), rt=1.0)
        self.run(TransformFromCopy(b, c), FadeIn(T("② 连续 0 用 :: 一次", 22, GREENC).next_to(c, RIGHT, buff=0.3)), rt=1.0)
        self.hold()

    def b5(self):
        g = self.M["g"]
        b1 = Brace(VGroup(*g[:4]), UP, color=AMBER)
        b2 = Brace(VGroup(*g[4:]), UP, color=TEAL)
        self.run(FadeIn(b1), FadeIn(T("前缀 64 位：在哪个网络", 22, AMBER, True).next_to(b1, UP, buff=0.08)),
                 FadeIn(b2), FadeIn(T("接口标识 64 位：哪台设备", 22, TEAL, True).next_to(b2, UP, buff=0.08)), rt=0.9)
        self.hold()


class E03C4(Ep):
    CID, EP, TITLE = "e03c4", EPN, "第四节 · IPv6 地址类型与自动配置"
    BEATS = ["IPv6 没有广播。常见的地址有三类：全球单播、链路本地和组播。",
             "全球单播地址以 2 或 3 开头，相当于 IPv4 的公网地址，可以在互联网上路由。",
             "链路本地地址以 FE80 开头，每个接口都会自动生成，只在本链路有效，路由协议的邻居就靠它通信。",
             "组播地址以 FF 开头，原来广播做的事，交给组播来完成。",
             "IPv4 的 ARP 被 NDP 邻居发现协议取代，它用 ICMPv6 消息来解析地址、发现路由器。",
             "路由器通告网络前缀，主机自己生成接口标识，拼起来就是完整地址。这叫 SLAAC，无状态地址自动配置。",
             "从 IPv4 过渡到 IPv6，最常用双栈，也就是设备同时运行两种协议；还可以用隧道，穿越只支持 IPv4 的网络。",
             "下一集：数据包到了路由器，它怎么决定往哪走？静态路由、动态路由与 RIP。"]

    def b0(self):
        self.M["c"] = self.cards([("全球单播", ["2000::/3", "≈ 公网地址"], AMBER), ("链路本地", ["FE80::/10", "仅本链路有效"], TEAL),
                                  ("组播", ["FF00::/8", "取代广播"], PURPLEC)], y=0.5, rt=1.4)
        self.M["nb"] = self.say("IPv6 没有广播地址", (0, -1.8), REDC, 26, True)
        self.hold()

    def b1(self):
        self.run(FadeOut(self.M["nb"]), self.M["c"][0].animate.scale(1.08), self.M["c"][1].animate.set_opacity(0.3), self.M["c"][2].animate.set_opacity(0.3), rt=0.6)
        self.say("例：2001:DB8:1::10 · 互联网可达", (0, -1.8), AMBER, 24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("router", "R1", (-3, 0.6)), "B": ("router", "R2", (3, 0.6))}, [("A", "B")], rt=0.6)
        self.mark("A", "FE80::1", TEAL, UP, 22)
        self.mark("B", "FE80::2", TEAL, UP, 22)
        self.go_many([["A", "B"], ["B", "A"]], TEAL, rt=1.0, text="Hello", s=0.8)
        self.say("自动生成 · 不出本链路 · 路由协议邻居用它通信", (0, -1.3), WHITEC, 24)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        nodes = {"S": ("pc", "发送者", (-4.5, 0.4))}
        links = []
        for k in range(4):
            nodes[f"r{k}"] = ("pc", "组成员" if k % 2 == 0 else "非成员", (3.0, 2.0 - k * 1.1), PURPLEC if k % 2 == 0 else GREYC, 0.6)
        self.build(nodes, rt=0.8)
        self.go_many([["S", "r0"], ["S", "r2"]], PURPLEC, rt=1.2, text="FF02::1:2")
        self.say("只送给加入该组的接口", (-0.6, -1.9), PURPLEC, 24)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"A": ("pc", "主机 A", (-4, 0.2)), "B": ("pc", "主机 B", (4, 0.2)), "R": ("router", "路由器", (0, 2.2), None, 0.8)},
                   [("A", "B"), ("A", "R")], rt=0.8)
        self.go(["A", "B"], PURPLEC, rt=0.9, text="NS 邻居请求")
        self.go(["B", "A"], GREENC, rt=0.9, text="NA 邻居通告")
        self.go(["A", "R"], AMBER, rt=0.6, text="RS")
        self.go(["R", "A"], AMBER, rt=0.6, text="RA")
        self.say("NDP 基于 ICMPv6 · 取代 ARP", (0, -1.5), WHITEC, 26, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.build({"R": ("router", "路由器", (-4, 1.0)), "H": ("pc", "主机", (4, 1.0))}, [("R", "H")], rt=0.6)
        self.go(["R", "H"], AMBER, rt=0.9, text="RA · 前缀 2001:DB8:1::/64")
        p = tag("2001:DB8:1:0", AMBER, 24).move_to(P(-1.8, -0.8))
        i = tag("接口标识（EUI-64 或随机）", TEAL, 24).move_to(P(2.6, -0.8))
        self.run(FadeIn(p), FadeIn(i), rt=0.6)
        full = tag("2001:DB8:1::21E:10FF:FE2A:3B4C", GREENC, 28).move_to(P(0, -2.0))
        self.run(TransformFromCopy(VGroup(p, i), full), rt=0.9)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        ds = VGroup(*[RoundedRectangle(corner_radius=0.1, width=2.2, height=0.6).set_fill(c, 0.25).set_stroke(c, 2) for c in (TEAL, AMBER)]).arrange(DOWN, buff=0.1)
        lab = VGroup(T("IPv4", 22, WHITEC, True).move_to(ds[0]), T("IPv6", 22, WHITEC, True).move_to(ds[1]))
        dsg = VGroup(ds, lab).move_to(P(-4.2, 0.8))
        self.run(FadeIn(dsg), FadeIn(T("双栈", 28, WHITEC, True).next_to(dsg, UP, buff=0.2)), rt=0.8)
        self.build({"A": ("cloud", None, (0.5, 0.3), AMBER, 0.6), "M": ("cloud", None, (3.4, 0.3), TEAL, 0.9),
                    "B": ("cloud", None, (6.3, 0.3), AMBER, 0.6)}, rt=0.8)
        labs = VGroup(T("IPv6", 22, AMBER, True).move_to(P(0.5, 1.15)), T("IPv4 网络", 22, TEAL, True).move_to(P(3.4, 1.35)),
                      T("IPv6", 22, AMBER, True).move_to(P(6.3, 1.15)))
        tube = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=5.4, height=0.42).set_stroke(AMBER, 3).move_to(P(3.4, 0.25)), num_dashes=40).set_z_index(5)
        self.run(FadeIn(labs), Create(tube), FadeIn(T("隧道：IPv6 包封装在 IPv4 里", 24, AMBER, True).move_to(P(3.4, -0.9))), rt=0.8)
        pk = packet(AMBER, 0.8, "v6").move_to(P(0.9, 0.25)).set_z_index(6)
        self.add(pk)
        self.run(pk.animate.move_to(P(5.9, 0.25)), rt=1.2)
        self.hold()

    def b7(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("静态路由 · 动态路由 · RIP", WHITEC, 58, (0, 0.6))
        self.hold()


CHAPTERS = [E03C0, E03C1, E03C2, E03C3, E03C4]
