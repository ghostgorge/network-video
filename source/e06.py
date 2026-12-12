from kit import *

EPN = 6


class E06C0(Ep):
    CID, EP, HOOK = "e06c0", EPN, True
    TITLE, SHORT = "IS-IS：运营商骨干的选择", "IS-IS"
    BEATS = ["OSPF 很强，但全球很多大型运营商的骨干网，用的却是另一个链路状态协议：IS-IS。",
             "它出身于 OSI 体系，设计简洁，扩展性极强。",
             "这一集：IS-IS 的地址、层级、报文和 DIS，以及它和 OSPF 到底有什么不同。"]

    def b0(self):
        nodes = {f"r{k}": ("router", None, (np.cos(k * TAU / 7) * 4.6, np.sin(k * TAU / 7) * 1.8 + 0.4), None, 0.8) for k in range(7)}
        links = [(f"r{k}", f"r{(k + 1) % 7}") for k in range(7)] + [("r0", "r3"), ("r1", "r5"), ("r2", "r6")]
        self.build(nodes, links, rt=1.4)
        self.flood("r0", TEAL, rt=1.6, text="LSP")
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("IS-IS", TEAL, 110, (0, 1.0))
        self.say("Intermediate System to Intermediate System", (0, -0.4), GREYC, 28)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("NET 地址", "区域 · 系统 ID", TEAL), ("两级结构", "Level-1 / Level-2", AMBER), ("报文与 DIS", "LSP · CSNP · PSNP", PURPLEC),
                    ("对比 OSPF", "TLV 扩展性", GREENC)], y=0.5, rt=1.4, head_size=30, body_size=22)
        self.hold()


class E06C1(Ep):
    CID, EP, TITLE = "e06c1", EPN, "第一节 · 来历与 NET 地址"
    BEATS = ["IS-IS 原本是 OSI 协议栈里，为 CLNP 设计的路由协议，后来扩展成集成 IS-IS，也能承载 IP 路由。",
             "它直接运行在数据链路层之上，不依赖 IP，这让它更难被基于 IP 的攻击影响。",
             "IS-IS 用 NET 地址标识路由器，比如：49.0001.0000.0000.0001.00。",
             "前面是区域号；中间 6 个字节是系统 ID，在整个路由域里必须唯一；最后的 00 叫 NSEL。",
             "系统 ID 常用 Loopback 地址换算：1.1.1.1 每段补齐 3 位，变成 001.001.001.001，再按 4 位一组重排，就是 0010.0100.1001。"]

    def b0(self):
        a = tag("OSI · CLNP 路由", GREYC, 28).move_to(P(-4.0, 0.8))
        b = tag("集成 IS-IS", TEAL, 28).move_to(P(0, 0.8))
        c = tag("IP 路由", AMBER, 28).move_to(P(4.0, 0.8))
        self.run(FadeIn(a), rt=0.5)
        self.run(GrowArrow(Arrow(a.get_right(), b.get_left(), buff=0.15)), FadeIn(b), rt=0.7)
        self.run(GrowArrow(Arrow(b.get_right(), c.get_left(), buff=0.15)), FadeIn(c), rt=0.7)
        self.say("RFC 1195 · 同时支持 CLNP 和 IP", (0, -0.6), GREYC, 24)
        self.hold()

    def b1(self):
        self.wipe(0.3)

        def stack(items, x, title):
            g = VGroup()
            for t, col in items:
                r = RoundedRectangle(corner_radius=0.08, width=3.4, height=0.62).set_fill(col, 0.25).set_stroke(col, 2)
                g.add(VGroup(r, T(t, 22, WHITEC, True).move_to(r)))
            g.arrange(DOWN, buff=0.08).move_to(P(x, 0.4))
            return VGroup(T(title, 26, WHITEC, True).next_to(g, UP, buff=0.25), g)
        o = stack([("OSPF", AMBER), ("IP（协议号 89）", BLUEC), ("数据链路层", GREYC)], -3.2, "OSPF")
        i = stack([("IS-IS", TEAL), ("数据链路层", GREYC)], 3.2, "IS-IS")
        self.run(FadeIn(o, shift=UP * 0.2), rt=0.7)
        self.run(FadeIn(i, shift=UP * 0.2), rt=0.7)
        self.say("不跑在 IP 上 → 更难被 IP 攻击", (3.2, -1.7), TEAL, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        parts = [("49.0001", AMBER), (".", WHITEC), ("0000.0000.0001", TEAL), (".", WHITEC), ("00", PURPLEC)]
        g = VGroup(*[T(t, 60, c, True) for t, c in parts]).arrange(RIGHT, buff=0.05).move_to(P(0, 1.0))
        self.run(Write(g), rt=1.2)
        self.M["g"] = g
        self.hold()

    def b3(self):
        g = self.M["g"]
        for idx, txt, col in [(0, "区域号", AMBER), (2, "系统 ID · 6 字节 · 全域唯一", TEAL), (4, "NSEL", PURPLEC)]:
            br = Brace(g[idx], DOWN, color=col)
            self.run(FadeIn(br), FadeIn(T(txt, 24, col, True).next_to(br, DOWN, buff=0.1)), rt=0.5)
        self.say("49 开头 = 私有地址，最常用", (0, -1.4), GREYC, 22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        rows = [("Loopback0", "1.1.1.1", WHITEC), ("每段补齐 3 位", "001.001.001.001", AMBER), ("4 位一组", "0010.0100.1001", TEAL)]
        ys = [1.8, 0.6, -0.6]
        for (lab, val, col), y in zip(rows, ys):
            self.run(FadeIn(T(lab, 26, GREYC).move_to(P(-3.4, y))), FadeIn(T(val, 40, col, True).move_to(P(1.6, y))), rt=0.6)
        self.say("NET：49.0001.0010.0100.1001.00", (0, -1.8), GREENC, 30, True)
        self.hold()


class E06C2(Ep):
    CID, EP, TITLE = "e06c2", EPN, "第二节 · Level-1 与 Level-2"
    BEATS = ["IS-IS 也分层，但不叫骨干区域，而是分成两个级别。",
             "Level-1 路由器只负责区域内部，只维护本区域的链路状态数据库。",
             "Level-2 路由器负责区域之间。所有 Level-2 和 Level-1-2 路由器连续相连，构成骨干。",
             "Level-1-2 路由器同时参与两个级别，作用类似 OSPF 的 ABR。华为和思科的路由器，默认都是 Level-1-2。",
             "区域内的 Level-1 路由器要访问区域外，会沿着默认路由，走向最近的 Level-1-2 路由器。",
             "最大的区别：OSPF 的区域边界在路由器上；IS-IS 的边界在链路上，一台路由器整体只属于一个区域。"]

    def topo(self):
        a1 = Ellipse(width=4.6, height=3.6, color=TEAL).move_to(P(-4.3, 0.2))
        a2 = Ellipse(width=4.6, height=3.6, color=PURPLEC).move_to(P(4.3, 0.2))
        a3 = Ellipse(width=3.0, height=2.6, color=AMBER).move_to(P(0, 1.3))
        self.run(Create(a1), Create(a2), Create(a3), FadeIn(T("区域 49.0001", 22, TEAL, True).next_to(a1, DOWN, buff=0.05)),
                 FadeIn(T("区域 49.0002", 22, PURPLEC, True).next_to(a2, DOWN, buff=0.05)), FadeIn(T("区域 49.0003", 22, AMBER, True).next_to(a3, UP, buff=0.05)), rt=0.9)
        self.build({"a": ("router", "L1", (-5.4, 0.8), TEAL, 0.8), "b": ("router", "L1", (-5.0, -0.6), TEAL, 0.8), "c": ("router", "L1/2", (-2.9, 0.2), GREENC, 0.85),
                    "m": ("router", "L2", (0, 1.2), AMBER, 0.85),
                    "d": ("router", "L1/2", (2.9, 0.2), GREENC, 0.85), "e": ("router", "L1", (5.0, 0.9), PURPLEC, 0.8), "f": ("router", "L1", (5.2, -0.6), PURPLEC, 0.8)},
                   [("a", "b"), ("a", "c"), ("b", "c"), ("c", "m"), ("m", "d"), ("c", "d"), ("d", "e"), ("d", "f"), ("e", "f")], rt=1.0)
        self.A = (a1, a2, a3)

    def b0(self):
        self.topo()
        self.hold()

    def b1(self):
        for n in "ab":
            self.run(Indicate(self.N[n], color=TEAL), rt=0.35)
        self.go_many([["a", "b"], ["b", "c"], ["a", "c"]], TEAL, rt=0.9, text="L1 LSP", s=0.7)
        self.say("Level-1：只管本区域", (-4.3, 2.4), TEAL, 24, True)
        self.hold()

    def b2(self):
        for a, b in [("c", "m"), ("m", "d"), ("c", "d")]:
            self.paint(a, b, AMBER, 7, rt=0.35)
        self.say("Level-2 骨干：必须连续", (0, -1.4), AMBER, 26, True)
        self.hold()

    def b3(self):
        self.run(Indicate(self.N["c"], color=GREENC, scale_factor=1.3), Indicate(self.N["d"], color=GREENC, scale_factor=1.3), rt=0.8)
        self.say("Level-1-2 ≈ OSPF 的 ABR · 默认级别", (0, -2.1), GREENC, 24, True)
        self.hold()

    def b4(self):
        self.go(["a", "c"], TEAL, rt=0.8, text="默认路由 → 最近的 L1/2", s=0.85)
        self.go(["c", "m", "d", "e"], AMBER, rt=1.2, s=0.85)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        # OSPF: boundary through the router
        o1 = Ellipse(width=3.4, height=2.6, color=TEAL).move_to(P(-4.8, 0.4))
        o0 = Ellipse(width=3.4, height=2.6, color=AMBER).move_to(P(-2.2, 0.4))
        r = i_router("ABR", s=0.9).move_to(P(-3.5, 0.4))
        self.run(Create(o1), Create(o0), FadeIn(r), FadeIn(T("OSPF：边界在路由器上", 24, WHITEC, True).move_to(P(-3.5, 2.3))), rt=0.8)
        i1 = Ellipse(width=2.6, height=2.6, color=TEAL).move_to(P(2.4, 0.4))
        i2 = Ellipse(width=2.6, height=2.6, color=PURPLEC).move_to(P(5.4, 0.4))
        r1 = i_router("L1/2", s=0.8).move_to(P(2.6, 0.4))
        r2 = i_router("L1/2", s=0.8).move_to(P(5.2, 0.4))
        ln = Line(r1.core.get_center(), r2.core.get_center(), color=AMBER, stroke_width=6).set_z_index(-1)
        self.run(Create(i1), Create(i2), FadeIn(r1), FadeIn(r2), Create(ln), FadeIn(T("IS-IS：边界在链路上", 24, WHITEC, True).move_to(P(3.9, 2.3))), rt=0.9)
        self.run(Indicate(ln, color=AMBER), rt=0.6)
        self.hold()


class E06C3(Ep):
    CID, EP, TITLE = "e06c3", EPN, "第三节 · 报文与 DIS"
    BEATS = ["IS-IS 有三类报文。Hello 报文，用来建立和维持邻居。",
             "LSP，链路状态报文，相当于 OSPF 的 LSA，携带拓扑和路由信息。",
             "SNP，序列号报文：CSNP 是一份完整的目录，PSNP 用来请求和确认，靠它们保证数据库同步。",
             "在广播网络里，IS-IS 会选一个 DIS，作用类似 OSPF 的 DR。",
             "不同的是：DIS 的优先级默认是 64，相同再比 MAC 地址；它可以抢占，而且没有备份 DIS。",
             "DIS 每 10 秒发一次 CSNP，其他路由器对照目录，发现缺了什么，就用 PSNP 去要。"]

    def b0(self):
        self.M["c"] = self.cards([("Hello", ["建立和维持邻居", "也叫 IIH"], TEAL), ("LSP", ["链路状态报文", "≈ OSPF 的 LSA"], AMBER),
                                  ("SNP", ["CSNP：完整目录", "PSNP：请求 / 确认"], PURPLEC)], y=0.5, rt=1.2)
        for k in (1, 2):
            self.M["c"][k].set_opacity(0.25)
        self.hold()

    def b1(self):
        self.run(self.M["c"][1].animate.set_opacity(1), self.M["c"][0].animate.set_opacity(0.25), rt=0.5)
        self.hold()

    def b2(self):
        self.run(self.M["c"][2].animate.set_opacity(1), self.M["c"][1].animate.set_opacity(0.25), rt=0.5)
        self.hold()

    def seg(self):
        bus = Line(P(-5.5, -0.2), P(5.5, -0.2), color=BLUEC, stroke_width=5)
        self.run(Create(bus), rt=0.4)
        nodes = {}
        for k, x in enumerate([-4.2, -1.4, 1.4, 4.2]):
            nodes[f"R{k + 1}"] = ("router", f"R{k + 1}", (x, 1.5))
        self.build(nodes, rt=0.6)
        self.run(*[Create(Line(self.c(n), P(self.c(n)[0], -0.2), color=BLUEC, stroke_width=3).set_z_index(-1)) for n in nodes], rt=0.4)

    def b3(self):
        self.wipe(0.3)
        self.seg()
        self.run(self.N["R3"][0].animate.set_stroke(AMBER, 6), FadeIn(tag("DIS", AMBER, 24).next_to(self.N["R3"], UP, buff=0.1)), rt=0.6)
        self.hold()

    def b4(self):
        tb = self.table(None, ["", "OSPF DR", "IS-IS DIS"], [["默认优先级", "1", "64"], ["相同时比", "Router ID", "MAC 地址"], ["抢占", "不抢占", "可抢占"], ["备份", "有 BDR", "无备份"]],
                        (0, -1.6), AMBER, 21, [2.2, 2.2, 2.2], rt=1.2, rowh=0.38)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.seg()
        self.add(tag("DIS", AMBER, 24).next_to(self.N["R3"], UP, buff=0.1))
        self.go_many([["R3", n] for n in ("R1", "R2", "R4")], AMBER, rt=1.0, text="CSNP 目录", s=0.8)
        self.say("我缺 LSP 2-1", (self.c("R1")[0], -1.0), REDC, 22)
        self.go(["R1", "R3"], PURPLEC, rt=0.8, text="PSNP 请求", s=0.8)
        self.go(["R3", "R1"], TEAL, rt=0.8, text="LSP", s=0.8)
        self.hold()


class E06C4(Ep):
    CID, EP, TITLE = "e06c4", EPN, "第四节 · IS-IS 与 OSPF 对比"
    BEATS = ["IS-IS 最大的优势是 TLV 结构：要加新功能，只需要定义新的 TLV，协议本身不用改。",
             "比如支持 IPv6，IS-IS 加两个 TLV 就行；OSPF 却要另起一个版本，也就是 OSPFv3。",
             "所以在运营商骨干网，以及 Segment Routing 这类新技术里，IS-IS 非常受欢迎。",
             "对比一下：两者都是链路状态、都用 SPF；OSPF 跑在 IP 上，IS-IS 跑在链路层；OSPF 边界在路由器，IS-IS 边界在链路；DR 不抢占，DIS 可以抢占。",
             "小结：会了 OSPF，再理解 NET 地址、两级结构和 DIS，IS-IS 就不难了。",
             "下一集：连接整个互联网的协议，BGP。"]

    def b0(self):
        g = self.fields([("Type", 3, TEAL), ("Length", 3, AMBER), ("Value", 8, PURPLEC)], pos=(0, 1.6), size=24, unit=0.6)
        self.say("每个信息块都是 TLV", (0, 0.6), WHITEC, 28, True)
        stack = VGroup(*[tag(t, c, 22) for t, c in [("TLV 128 · IPv4 内部可达", TEAL), ("TLV 22 · 扩展 IS 可达", AMBER), ("TLV 135 · 扩展 IP 可达", PURPLEC)]]).arrange(DOWN, buff=0.12).move_to(P(0, -1.0))
        self.run(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in stack], lag_ratio=0.2), rt=1.0)
        self.M["st"] = stack
        self.hold()

    def b1(self):
        new = VGroup(tag("TLV 232 · IPv6 接口地址", GREENC, 22), tag("TLV 236 · IPv6 可达", GREENC, 22)).arrange(DOWN, buff=0.12).next_to(self.M["st"], RIGHT, buff=0.6)
        self.run(FadeIn(new, shift=LEFT * 0.4), rt=0.7)
        self.say("IS-IS：加 TLV 即可", (3.8, -2.35), GREENC, 22, True)
        self.say("OSPF：另起 OSPFv3", (-3.8, -2.35), AMBER, 22, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("运营商骨干", "大规模 · 稳定", TEAL), ("Segment Routing", "SR / SRv6", AMBER), ("流量工程", "TE 扩展 TLV", PURPLEC)], y=0.5, rt=1.2)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["", "OSPF", "IS-IS"], [["算法", "链路状态 · SPF", "链路状态 · SPF"], ["承载", "IP（协议 89）", "数据链路层"], ["区域边界", "在路由器上", "在链路上"],
                                               ["选举", "DR/BDR · 不抢占", "DIS · 可抢占 · 无备份"], ["IPv6", "OSPFv3", "新增 TLV"], ["常见场景", "企业网", "运营商骨干"]],
                   (0, 0.45), TEAL, 22, [2.2, 3.2, 3.6], rt=2.0, rowh=0.5)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("NET 地址", ["区域号 + 系统 ID + 00"], TEAL), ("两级结构", ["L1 / L2 / L1-2", "边界在链路"], AMBER), ("同步", ["LSP · CSNP · PSNP", "DIS 可抢占"], PURPLEC)], y=0.3, rt=1.3)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("BGP", WHITEC, 110, (0, 0.5))
        self.hold()


CHAPTERS = [E06C0, E06C1, E06C2, E06C3, E06C4]
