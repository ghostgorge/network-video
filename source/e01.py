from kit import *

EPN = 1


class E01C0(Ep):
    CID, EP, HOOK = "e01c0", EPN, True
    TITLE, SHORT = "VLAN：把一张网切成多张网", "VLAN"
    BEATS = ["一家公司，几百台电脑都接在同一个交换网络里。",
             "只要有一台电脑发出广播，所有电脑都得停下来处理它。",
             "设备越多，广播越多，网络就越卡。这一集，我们用 VLAN 来解决这个问题。"]

    def b0(self):
        nodes = {"S": ("switch", None, (0, 1.6))}
        links = []
        for k in range(12):
            x = -5.5 + k * 1.0
            nodes[f"p{k}"] = ("pc", None, (x, -1.2 if k % 2 == 0 else -0.2), None, 0.55)
            links.append(("S", f"p{k}"))
        self.build(nodes, links, rt=2.0)
        self.hold()

    def b1(self):
        self.run(Indicate(self.N["p3"], color=AMBER), rt=0.5)
        self.flood("p3", AMBER, rt=1.8)
        self.run(*[Indicate(self.N[f"p{k}"], color=REDC, scale_factor=1.15) for k in range(12) if k != 3], rt=0.8)
        self.hold()

    def b2(self):
        for k in range(3):
            src = f"p{[0, 7, 10][k]}"
            self.flood(src, [AMBER, PINKC, GREENC][k], rt=1.0)
        t = self.big("VLAN", TEAL, 110, (0, 0.4))
        self.hold()


class E01C1(Ep):
    CID, EP, TITLE = "e01c1", EPN, "第一节 · 广播域"
    BEATS = ["先认识一个概念：广播域。",
             "电脑发 ARP 请求、DHCP 请求时，用的都是广播，目标 MAC 是全 F。",
             "交换机收到广播帧，会从除了入口以外的所有端口转发出去。",
             "所以，一台交换机连起来的所有设备，都在同一个广播域里。",
             "广播域越大，无关的广播就越多，既浪费带宽，也不安全。"]

    def b0(self):
        nodes = {"S": ("switch", "交换机", (0, 1.4))}
        names = ["A", "B", "C", "D", "E", "F"]
        for k, n in enumerate(names):
            nodes[n] = ("pc", f"电脑 {n}", (-5 + k * 2, -1.0), None, 0.8)
        self.build(nodes, [("S", n) for n in names], rt=1.6)
        self.hold()

    def b1(self):
        f = self.fields([("目的 MAC  FF-FF-FF-FF-FF-FF", 10, AMBER), ("源 MAC", 4, TEAL), ("类型", 2, BLUEC), ("ARP 请求", 4, GREENC)],
                        pos=(0, 2.45), size=18)
        self.M["f"] = f
        self.run(Indicate(f[0], color=AMBER), rt=0.6)
        self.hold()

    def b2(self):
        self.run(FadeOut(self.M["f"]), rt=0.3)
        self.go(["A", "S"], AMBER, rt=0.8)
        self.go_many([["S", n] for n in "BCDEF"], AMBER, rt=1.1)
        self.mark("A", "入口不转发", GREYC, DOWN, 18, buff=0.55)
        self.hold()

    def b3(self):
        box = DashedVMobject(RoundedRectangle(corner_radius=0.4, width=12.6, height=4.6).move_to(P(0, 0.2)).set_stroke(AMBER, 3), num_dashes=80)
        lab = tag("同一个广播域", AMBER, 26).move_to(P(0, 2.75))
        self.run(Create(box), FadeIn(lab, shift=DOWN * 0.2), rt=1.2)
        self.hold()

    def b4(self):
        self.wipe(0.4)
        nodes = {"S1": ("switch", None, (-3, 1.5), None, 0.8), "S2": ("switch", None, (3, 1.5), None, 0.8)}
        links = [("S1", "S2")]
        for k in range(10):
            sw = "S1" if k < 5 else "S2"
            nodes[f"p{k}"] = ("pc", None, (-6 + k * 1.33, -0.6 if k % 2 else -1.4), None, 0.5)
            links.append((sw, f"p{k}"))
        self.build(nodes, links, rt=1.0)
        meter_bg = RoundedRectangle(corner_radius=0.1, width=3.2, height=0.36).set_stroke(GREYC, 2).move_to(P(0, 2.3))
        fill = Rectangle(width=0.01, height=0.26).set_fill(REDC, 1).set_stroke(width=0).move_to(meter_bg).align_to(meter_bg, LEFT).shift(RIGHT * 0.05)
        ml = T("广播占用", 20, GREYC).next_to(meter_bg, LEFT, buff=0.2)
        self.add(meter_bg, fill, ml)
        for k, src in enumerate(["p1", "p6", "p9"]):
            self.flood(src, [AMBER, PINKC, GREENC][k], rt=0.8)
            self.run(fill.animate.stretch_to_fit_width(1.0 * (k + 1), about_edge=LEFT), rt=0.25)
        self.run(FadeIn(tag("浪费带宽", REDC, 22).move_to(P(-4.2, 2.9))), FadeIn(tag("广播可被任意监听", REDC, 22).move_to(P(4.2, 2.9))), rt=0.6)
        self.hold()


class E01C2(Ep):
    CID, EP, TITLE = "e01c2", EPN, "第二节 · VLAN 划分"
    BEATS = ["VLAN，虚拟局域网，就是在一台交换机上，用逻辑的方法切出多个互相隔离的网络。",
             "比如把财务部的端口划进 VLAN 10，研发部的端口划进 VLAN 20。",
             "现在财务的电脑再发广播，只有 VLAN 10 里的设备收得到。",
             "一个 VLAN，就是一个独立的广播域。",
             "代价是：不同 VLAN 之间，默认无法直接通信。这个问题，第四节来解决。"]

    def setup_topo(self):
        nodes = {"S": ("switch", "交换机", (0, 1.5), None, 1.2)}
        self.v10, self.v20 = ["A", "B", "C"], ["D", "E", "F"]
        for k, n in enumerate(self.v10 + self.v20):
            nodes[n] = ("pc", f"电脑 {n}", (-5.2 + k * 2.08, -1.0), None, 0.8)
        self.build(nodes, [("S", n) for n in self.v10 + self.v20], rt=1.4)

    def b0(self):
        self.setup_topo()
        self.hold()

    def b1(self):
        anims = []
        for n in self.v10:
            anims += [self.N[n][0].animate.set_stroke(TEAL, 4), self.e("S", n).animate.set_stroke(TEAL, 4)]
        for n in self.v20:
            anims += [self.N[n][0].animate.set_stroke(AMBER, 4), self.e("S", n).animate.set_stroke(AMBER, 4)]
        self.run(*anims, rt=0.8)
        t1 = tag("VLAN 10 · 财务部", TEAL, 24).move_to(P(-3.1, -2.35))
        t2 = tag("VLAN 20 · 研发部", AMBER, 24).move_to(P(3.1, -2.35))
        self.run(FadeIn(t1, shift=UP * 0.2), FadeIn(t2, shift=UP * 0.2), rt=0.7)
        self.M["t"] = VGroup(t1, t2)
        self.hold()

    def b2(self):
        self.flood("A", TEAL, rt=1.6, allowed={"S", "A", "B", "C"})
        self.run(*[Indicate(self.N[n], color=TEAL) for n in ("B", "C")], rt=0.6)
        self.flood("D", AMBER, rt=1.2, allowed={"S", "D", "E", "F"})
        self.hold()

    def b3(self):
        r1 = DashedVMobject(RoundedRectangle(corner_radius=0.3, width=6.0, height=2.0).move_to(P(-3.1, -1.05)).set_stroke(TEAL, 3), num_dashes=50)
        r2 = DashedVMobject(RoundedRectangle(corner_radius=0.3, width=6.0, height=2.0).move_to(P(3.1, -1.05)).set_stroke(AMBER, 3), num_dashes=50)
        self.run(Create(r1), Create(r2), FadeOut(self.M["t"]), rt=1.0)
        self.run(FadeIn(T("广播域 1", 24, TEAL, True).move_to(P(-5.0, 0.25))), FadeIn(T("广播域 2", 24, AMBER, True).move_to(P(5.0, 0.25))), rt=0.6)
        self.hold()

    def b4(self):
        pk = packet(TEAL, 0.9).move_to(self.c("C"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("S")), rt=0.7)
        x = Cross(scale_factor=0.3, stroke_color=REDC, stroke_width=8).move_to(self.c("S") + DOWN * 0.7)
        self.run(pk.animate.move_to(self.c("S") + DOWN * 0.7 + RIGHT * 0.2), rt=0.5)
        self.run(Create(x), pk.animate.set_opacity(0.2), rt=0.5)
        self.say("VLAN 10  ✕  VLAN 20", (0, 2.6), REDC, 30, True)
        self.hold()


class E01C3(Ep):
    CID, EP, TITLE = "e01c3", EPN, "第三节 · Access 与 Trunk"
    BEATS = ["当 VLAN 跨越多台交换机，交换机之间的链路就要同时承载多个 VLAN。",
             "为了区分，帧里要插入一个 802.1Q 标签，一共 4 个字节。",
             "其中最关键的是 12 位的 VLAN ID，可用范围是 1 到 4094。",
             "连接电脑的端口叫 Access 口：帧进来时打上标签，出去时剥掉标签，电脑完全无感。",
             "交换机之间的端口叫 Trunk 口：允许多个 VLAN 的帧带着标签通过。",
             "Trunk 上还有一个缺省 VLAN，华为叫 PVID，思科叫 Native VLAN，它的帧通常不带标签。"]

    def topo(self):
        nodes = {"S1": ("switch", "SW1", (-2.6, 1.0)), "S2": ("switch", "SW2", (2.6, 1.0)),
                 "A": ("pc", "A · VLAN 10", (-5.2, -1.4), TEAL, 0.8), "B": ("pc", "B · VLAN 20", (-1.6, -1.4), AMBER, 0.8),
                 "C": ("pc", "C · VLAN 10", (1.6, -1.4), TEAL, 0.8), "D": ("pc", "D · VLAN 20", (5.2, -1.4), AMBER, 0.8)}
        self.build(nodes, [("S1", "S2", PURPLEC, 6), ("S1", "A", TEAL), ("S1", "B", AMBER), ("S2", "C", TEAL), ("S2", "D", AMBER)], rt=1.3)

    def b0(self):
        self.topo()
        self.go_many([["A", "S1", "S2", "C"], ["B", "S1", "S2", "D"]], TEAL, rt=1.6, lag=0.3)
        self.say("这条链路上的帧，属于哪个 VLAN？", (0, 2.4), AMBER, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.4)
        f = self.fields([("目的 MAC", 4, TEAL), ("源 MAC", 4, TEAL), ("802.1Q 标签", 4, AMBER), ("类型", 2, BLUEC), ("数据", 6, GREENC), ("FCS", 2, GREYC)],
                        pos=(0, 1.6), size=20, unit=0.6)
        self.M["f"] = f
        self.run(f[2].animate.shift(UP * 0.25), rt=0.4)
        b = Brace(f[2], DOWN, color=AMBER)
        self.run(FadeIn(b), FadeIn(T("4 字节", 24, AMBER).next_to(b, DOWN)), rt=0.6)
        self.M["b"] = b
        self.hold()

    def b2(self):
        q = self.fields([("TPID 0x8100 · 16 位", 7, AMBER), ("PRI 3", 2.2, PINKC), ("DEI 1", 1.6, GREYC), ("VLAN ID · 12 位", 6, TEAL)],
                        pos=(0, -0.6), size=19, unit=0.6)
        lines = VGroup(Line(self.M["f"][2].get_corner(DL), q.get_corner(UL), color=AMBER, stroke_width=2),
                       Line(self.M["f"][2].get_corner(DR), q.get_corner(UR), color=AMBER, stroke_width=2))
        self.run(Create(lines), rt=0.4)
        self.run(Indicate(q[3], color=TEAL, scale_factor=1.1), rt=0.7)
        self.say("2¹² = 4096 · 去掉 0 和 4095 → 可用 1–4094", (0, -1.75), TEAL, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.4)
        self.topo()
        self.run(*[FadeIn(tag("Access", TEAL if n in "AC" else AMBER, 18).move_to((self.c(n) + self.c("S1" if n in "AB" else "S2")) / 2))
                   for n in "ABCD"], rt=0.5)
        self.go(["A", "S1"], TEAL, rt=0.7, s=0.9)
        pk = packet(TEAL, 1.0, "10").move_to(self.c("S1"))
        self.add(pk)
        self.run(Flash(self.c("S1"), color=TEAL), rt=0.4)
        self.M["pk"] = pk
        self.hold()

    def b4(self):
        tr = tag("Trunk  允许 VLAN 10、20", PURPLEC, 20).move_to(P(0, 1.6))
        self.run(FadeIn(tr), rt=0.4)
        pk = self.M["pk"]
        pk2 = packet(AMBER, 1.0, "20").move_to(self.c("S1"))
        self.add(pk2)
        self.run(LaggedStart(pk.animate.move_to(self.c("S2")), pk2.animate.move_to(self.c("S2")), lag_ratio=0.3), rt=1.4)
        self.remove(pk, pk2)
        self.go_many([["S2", "C"]], TEAL, rt=0.6)
        self.go_many([["S2", "D"]], AMBER, rt=0.6)
        self.say("出 Access 口时剥掉标签", (2.6, -2.55), GREYC, 20)
        self.hold()

    def b5(self):
        pk = packet(GREYC, 1.0, "无标签").move_to(self.c("S1"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("S2")), rt=1.2)
        self.remove(pk)
        self.run(FadeIn(tag("华为 PVID  /  思科 Native VLAN · 默认 VLAN 1", GREYC, 20).move_to(P(0, 2.4))), rt=0.5)
        self.hold()


class E01C4(Ep):
    CID, EP, TITLE = "e01c4", EPN, "第四节 · VLAN 间通信"
    BEATS = ["不同 VLAN 要通信，必须经过三层设备，也就是路由。",
             "早期的做法叫单臂路由：路由器只用一根线，接到交换机的 Trunk 口。",
             "这根线上划出多个子接口，每个子接口当一个 VLAN 的网关。",
             "缺点是所有跨 VLAN 的流量，都挤在这一根线上，容易成为瓶颈。",
             "现在更常用三层交换机：给每个 VLAN 建一个 VLANIF 接口，作为网关。",
             "跨 VLAN 的流量直接在交换机内部转发，又快又省事。",
             "小结：VLAN 隔离广播域，Trunk 承载多个 VLAN，三层设备打通 VLAN 之间。",
             "下一集：为了可靠多拉一根线，为什么会让整个网络瘫痪？我们聊广播风暴和生成树。"]

    def b0(self):
        self.build({"A": ("pc", "VLAN 10", (-4, -0.6), TEAL), "B": ("pc", "VLAN 20", (4, -0.6), AMBER)}, rt=0.8)
        self.say("?", (0, -0.4), REDC, 70, True)
        self.big("需要路由", TEAL, 56, (0, 1.6))
        self.hold()

    def b1(self):
        self.wipe(0.4)
        self.build({"R": ("router", "路由器", (0, 2.0)), "S": ("switch", "交换机", (0, 0.0)),
                    "A": ("pc", "A · VLAN 10", (-4.2, -1.6), TEAL, 0.85), "B": ("pc", "B · VLAN 20", (4.2, -1.6), AMBER, 0.85)},
                   [("R", "S", PURPLEC, 7), ("S", "A", TEAL), ("S", "B", AMBER)], rt=1.2)
        self.run(FadeIn(tag("Trunk · 一根线", PURPLEC, 20).move_to(P(1.4, 1.0))), rt=0.4)
        self.hold()

    def b2(self):
        g1 = tag("G0/0/1.10 · 网关 192.168.10.1", TEAL, 20).move_to(P(-3.4, 2.4))
        g2 = tag("G0/0/1.20 · 网关 192.168.20.1", AMBER, 20).move_to(P(3.4, 2.4))
        self.run(FadeIn(g1, shift=RIGHT * 0.3), FadeIn(g2, shift=LEFT * 0.3), rt=0.7)
        self.go(["A", "S", "R"], TEAL, rt=1.0, text="10")
        self.go(["R", "S", "B"], AMBER, rt=1.0, text="20")
        self.hold()

    def b3(self):
        self.go_many([["A", "S", "R", "S", "B"]] * 6, TEAL, rt=2.2, lag=0.12)
        self.run(self.e("R", "S").animate.set_stroke(REDC, 9), FadeIn(tag("瓶颈", REDC, 24).move_to(P(-1.2, 1.0))), rt=0.6)
        self.hold()

    def b4(self):
        self.wipe(0.4)
        self.build({"L": ("l3", "三层交换机", (0, 0.6), None, 1.3),
                    "A": ("pc", "A · VLAN 10", (-4.2, -1.6), TEAL, 0.85), "B": ("pc", "B · VLAN 20", (4.2, -1.6), AMBER, 0.85)},
                   [("L", "A", TEAL), ("L", "B", AMBER)], rt=1.0)
        self.table(None, ["接口", "IP 地址（网关）"], [["Vlanif10", "192.168.10.1"], ["Vlanif20", "192.168.20.1"]], (0, 2.35),
                   PURPLEC, 20, [2.0, 2.8], rt=0.9, rowh=0.38)
        self.hold()

    def b5(self):
        self.go(["A", "L", "B"], TEAL, rt=1.2, extra=[Flash(self.c("L"), color=PURPLEC, flash_radius=1.2)])
        self.run(FadeIn(tag("华为 VLANIF  ·  思科 SVI", PURPLEC, 22).move_to(P(4.4, 0.6))), rt=0.5)
        self.hold()

    def b6(self):
        self.wipe(0.4)
        self.cards([("VLAN", ["隔离广播域", "一个 VLAN = 一个广播域"], TEAL),
                    ("Access / Trunk", ["Access 接终端，无感打标签", "Trunk 带 802.1Q 标签过多 VLAN"], PURPLEC),
                    ("三层路由", ["单臂路由：子接口", "三层交换：VLANIF / SVI"], AMBER)], y=0.2, rt=1.6)
        self.hold()

    def b7(self):
        self.wipe(0.4)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("广播风暴与生成树", WHITEC, 64, (0, 0.6))
        loop = Circle(radius=0.9, color=REDC, stroke_width=5).move_to(P(0, -1.2))
        self.run(Create(loop), rt=0.6)
        pk = packet(REDC, 0.8).move_to(loop.point_from_proportion(0))
        self.add(pk)
        self.run(MoveAlongPath(pk, loop, rate_func=linear), rt=max(0.1, self.rest()))


CHAPTERS = [E01C0, E01C1, E01C2, E01C3, E01C4]
