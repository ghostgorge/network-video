from kit import *

EPN = 5
NET = {"R1": ("router", "R1", (-5.0, 0.8)), "R2": ("router", "R2", (-1.6, 2.0)), "R3": ("router", "R3", (-1.6, -1.1)),
       "R4": ("router", "R4", (2.0, 1.4)), "R5": ("router", "R5", (5.0, -0.4))}
NET_L = [("R1", "R2", 1), ("R1", "R3", 10), ("R2", "R3", 1), ("R2", "R4", 10), ("R3", "R4", 1), ("R3", "R5", 10), ("R4", "R5", 1)]


def lsdb(color=TEAL, s=1.0):
    g = VGroup(*[Ellipse(width=0.7, height=0.2).set_fill(PANEL, 1).set_stroke(color, 2) for _ in range(3)]).arrange(DOWN, buff=-0.05)
    return VGroup(g, T("LSDB", 14, color, True).next_to(g, RIGHT, buff=0.06)).scale(s)


class E05C0(Ep):
    CID, EP, HOOK = "e05c0", EPN, True
    TITLE, SHORT = "OSPF：开放式最短路径优先", "OSPF"
    BEATS = ["RIP 最多 15 跳，收敛又慢，撑不起中大型网络。",
             "OSPF，开放式最短路径优先，是企业网里最常用的路由协议，也是每个网络工程师的必修课。",
             "这一集：链路状态、邻居建立、DR 选举、区域划分，一次理清。"]

    def b0(self):
        dots = VGroup(*[Circle(0.15).set_fill(PANEL, 1).set_stroke(GREYC, 2) for _ in range(17)]).arrange(RIGHT, buff=0.38).move_to(P(0, 0.6))
        self.run(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.04), rt=0.8)
        self.run(dots[16].animate.set_stroke(REDC, 4), FadeIn(T("16 跳 = 不可达", 22, REDC).next_to(dots[16], DOWN, buff=0.2).shift(LEFT * 0.8)), rt=0.5)
        self.say("RIP：小网络专用", (0, -1.0), GREYC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("OSPF", TEAL, 120, (0, 1.0))
        self.say("Open Shortest Path First", (0, -0.4), GREYC, 30)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("链路状态", "LSA · LSDB · SPF", TEAL), ("邻居", "7 种状态", AMBER), ("DR / BDR", "多路访问网络", PURPLEC), ("区域", "Area 0 · LSA 类型", GREENC)],
                   y=0.5, rt=1.4, head_size=30, body_size=22)
        self.hold()


class E05C1(Ep):
    CID, EP, TITLE = "e05c1", EPN, "第一节 · 链路状态与 SPF"
    BEATS = ["OSPF 是链路状态协议。每台路由器把自己的链路信息打包成 LSA，泛洪给区域里的所有路由器。",
             "大家收集到的 LSA 组成链路状态数据库 LSDB。同一个区域里，每台路由器的 LSDB 完全一样。",
             "然后每台路由器以自己为根，用 SPF 算法，也就是 Dijkstra 算法，算出到各个网络的最短路径树。",
             "开销用带宽计算：参考带宽除以接口带宽，带宽越大，开销越小。",
             "华为默认参考带宽是 100 兆，千兆和百兆接口算出来都是 1，所以实际部署常把参考带宽调大。"]

    def topo(self, costs=True):
        self.build(NET, [(a, b) for a, b, _ in NET_L], rt=1.0)
        if costs:
            self.add(*[T(str(c), 22, GREYC).move_to(self.ppos(a, b, 0.5, 0.3)) for a, b, c in NET_L])

    def b0(self):
        self.topo(False)
        for src, col in [("R1", TEAL), ("R4", AMBER)]:
            self.flood(src, col, rt=1.3, text="LSA")
        self.hold()

    def b1(self):
        dbs = [lsdb(TEAL, 1.0).next_to(self.N[n], UP, buff=0.1) for n in NET]
        self.run(LaggedStart(*[FadeIn(d, scale=0.5) for d in dbs], lag_ratio=0.15), rt=1.2)
        self.say("同一区域 · LSDB 完全一致", (0, -2.4), TEAL, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.topo(True)
        self.run(self.N["R1"][0].animate.set_stroke(AMBER, 5), FadeIn(tag("根", AMBER, 20).next_to(self.N["R1"], UP, buff=0.1)), rt=0.4)
        acc = {"R2": 1, "R3": 2, "R4": 3, "R5": 4}
        for a, b in [("R1", "R2"), ("R2", "R3"), ("R3", "R4"), ("R4", "R5")]:
            self.paint(a, b, AMBER, 7, rt=0.45)
            self.run(FadeIn(tag(f"总开销 {acc[b]}", AMBER, 18).next_to(self.N[b], UP if b in ("R2", "R4") else DOWN, buff=0.1 if b in ("R2", "R4") else 0.35)), rt=0.25)
        self.say("最短路径树 SPT", (3.6, 2.6), AMBER, 28, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("开销 = 参考带宽 ÷ 接口带宽", WHITEC, 52, (0, 1.4))
        self.table(None, ["接口带宽", "参考 100M", "参考 10G"], [["10 Mbps", "10", "1000"], ["100 Mbps", "1", "100"], ["1 Gbps", "1", "10"], ["10 Gbps", "1", "1"]],
                   (0, -0.6), TEAL, 22, [2.4, 2.4, 2.4], rt=1.2, rowh=0.44)
        self.hold()

    def b4(self):
        self.say("百兆和千兆都是 1 → 分不出好坏", (0, -2.55), REDC, 24, True)
        self.hold()


class E05C2(Ep):
    CID, EP, TITLE = "e05c2", EPN, "第二节 · 邻居与七种状态"
    BEATS = ["每台路由器有一个 Router ID，是它在 OSPF 里的身份证，通常手工指定，比如用 Loopback 地址。",
             "路由器每 10 秒发一次 Hello，组播地址是 224.0.0.5。40 秒收不到，就认为邻居失效。",
             "要建立邻居，区域号、Hello 和 Dead 时间、认证这些参数必须一致。",
             "邻居状态从 Down 开始；收到对方的 Hello，进入 Init；在对方的 Hello 里看到了自己，进入 2-Way，邻居关系建立。",
             "接着是 ExStart，协商主从；Exchange，交换数据库摘要；Loading，请求自己缺少的 LSA。",
             "数据库同步完成，进入 Full 状态，形成邻接关系。排错时，卡在哪个状态，就说明哪一步出了问题。"]

    def pair(self):
        self.build({"A": ("router", "R1 · RID 1.1.1.1", (-4.8, 1.6)), "B": ("router", "R2 · RID 2.2.2.2", (-0.6, 1.6))}, [("A", "B")], rt=0.7)

    def ladder(self):
        names = ["Down", "Init", "2-Way", "ExStart", "Exchange", "Loading", "Full"]
        g = VGroup()
        for n in names:
            r = RoundedRectangle(corner_radius=0.08, width=2.3, height=0.48).set_fill(PANEL, 1).set_stroke(GREYC, 2)
            g.add(VGroup(r, T(n, 22, GREYC, True).move_to(r)))
        g.arrange(DOWN, buff=0.1).move_to(P(4.6, 0.2))
        self.add(g)
        self.L = g

    def lit(self, k, col=AMBER):
        self.run(self.L[k][0].animate.set_stroke(col, 3).set_fill(col, 0.25), self.L[k][1].animate.set_color(WHITEC), rt=0.3)

    def b0(self):
        self.pair()
        self.say("Router ID：32 位，像 IP 地址一样书写", (-2.7, -0.2), WHITEC, 24, True)
        self.say("例：interface LoopBack0 → 1.1.1.1", (-2.7, -0.9), GREYC, 22)
        self.hold()

    def b1(self):
        for _ in range(2):
            self.go_many([["A", "B"], ["B", "A"]], TEAL, rt=0.8, text="Hello", s=0.8)
        self.say("Hello 10s · Dead 40s · 224.0.0.5", (-2.7, -1.6), TEAL, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.pair()
        rows = [["区域号", "0", "0"], ["Hello/Dead", "10/40", "10/40"], ["认证", "MD5 key1", "MD5 key1"]]
        self.table(None, ["参数", "R1", "R2"], rows, (-2.7, -0.6), TEAL, 22, [2.0, 1.8, 1.8], rt=1.0, rowh=0.45)
        self.say("任何一项不同 → 邻居起不来", (-2.7, -2.25), REDC, 22, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.pair()
        self.ladder()
        self.lit(0, GREYC)
        self.go(["A", "B"], TEAL, rt=0.6, text="Hello", s=0.8)
        self.lit(1)
        self.go(["B", "A"], TEAL, rt=0.6, text="Hello: 我见过 1.1.1.1", s=0.8)
        self.lit(2, GREENC)
        self.say("2-Way：邻居关系", (-2.7, -0.4), GREENC, 26, True)
        self.hold()

    def b4(self):
        self.lit(3)
        self.go_many([["A", "B"], ["B", "A"]], AMBER, rt=0.7, text="DD", s=0.8)
        self.say("RID 大的当主（Master）", (-2.7, -1.0), AMBER, 22)
        self.lit(4)
        self.go_many([["A", "B"], ["B", "A"]], AMBER, rt=0.7, text="DD 摘要", s=0.8)
        self.lit(5)
        self.go(["A", "B"], PURPLEC, rt=0.5, text="LSR", s=0.8)
        self.go(["B", "A"], PURPLEC, rt=0.5, text="LSU", s=0.8)
        self.go(["A", "B"], PURPLEC, rt=0.4, text="LSAck", s=0.8)
        self.hold()

    def b5(self):
        self.lit(6, GREENC)
        self.run(self.e("A", "B").animate.set_stroke(GREENC, 7), rt=0.4)
        self.say("Full：邻接关系 · LSDB 已同步", (-2.7, -1.7), GREENC, 26, True)
        self.hold()


class E05C3(Ep):
    CID, EP, TITLE = "e05c3", EPN, "第三节 · DR 与 BDR"
    BEATS = ["在以太网这样的多路访问网络里，如果每两台路由器都建立邻接，5 台就要 10 条，LSA 会大量重复。",
             "于是选出一台 DR 指定路由器，和一台 BDR 备份指定路由器。其他路由器只和它们建立完全邻接。",
             "其他路由器把更新发给组播地址 224.0.0.6，由 DR 再泛洪给所有人。",
             "选举先比接口优先级，默认是 1，设成 0 就不参与选举；优先级相同，再比 Router ID，大的优先。",
             "注意，DR 选举不抢占：已经选出的 DR，即使来了更优的路由器，也不会被替换，除非 DR 失效。"]

    def seg(self):
        xs = [-5, -2.5, 0, 2.5, 5]
        nodes = {f"R{k + 1}": ("router", f"R{k + 1}", (x, 1.4 if k % 2 == 0 else -1.0)) for k, x in enumerate(xs)}
        self.build(nodes, rt=0.8)
        self.names = list(nodes)

    def b0(self):
        self.seg()
        ls = []
        for i in range(5):
            for j in range(i + 1, 5):
                ls.append(self.link(self.names[i], self.names[j], REDC, 2))
        self.run(LaggedStart(*[Create(l) for l in ls], lag_ratio=0.08), rt=1.6)
        self.say("n(n−1)/2 = 10 条邻接", (0, 2.6), REDC, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.seg()
        self.run(self.N["R5"][0].animate.set_stroke(AMBER, 6), FadeIn(tag("DR", AMBER, 22).next_to(self.N["R5"], UP, buff=0.1)),
                 self.N["R4"][0].animate.set_stroke(PURPLEC, 6), FadeIn(tag("BDR", PURPLEC, 22).next_to(self.N["R4"], DOWN, buff=0.5)), rt=0.6)
        ls = []
        for n in ["R1", "R2", "R3"]:
            ls += [self.link(n, "R5", AMBER, 3), self.link(n, "R4", PURPLEC, 3)]
        ls.append(self.link("R4", "R5", GREENC, 3))
        self.run(LaggedStart(*[Create(l) for l in ls], lag_ratio=0.1), rt=1.2)
        self.say("DRother 之间只停在 2-Way", (0, 2.6), GREYC, 24)
        self.hold()

    def b2(self):
        self.go_many([["R2", "R5"], ["R2", "R4"]], TEAL, rt=0.8, text="224.0.0.6", s=0.8)
        self.go_many([["R5", n] for n in ["R1", "R2", "R3", "R4"]], AMBER, rt=1.0, text="224.0.0.5", s=0.8)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        tb = self.table(None, ["路由器", "接口优先级", "Router ID", "结果"],
                        [["R1", "1", "1.1.1.1", ""], ["R2", "0", "9.9.9.9", "不参选"], ["R3", "1", "3.3.3.3", ""], ["R4", "1", "4.4.4.4", "BDR"], ["R5", "1", "5.5.5.5", "DR"]],
                        (0, 0.6), TEAL, 22, [1.8, 2.2, 2.2, 1.6], rt=1.4, rowh=0.48)
        self.hl(tb.rows[5], AMBER)
        self.hl(tb.rows[4], PURPLEC)
        self.say("优先级大者胜 → 相同比 RID 大者胜 · 0 不参选", (0, -1.75), WHITEC, 24, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.seg()
        self.add(tag("DR", AMBER, 22).next_to(self.N["R5"], UP, buff=0.1))
        new = i_router("R6 · 优先级 255", s=1.0).move_to(P(0, 2.4))
        self.run(FadeIn(new, shift=DOWN * 0.3), rt=0.6)
        self.say("不抢占：DR 仍是 R5", (0, -2.3), AMBER, 28, True)
        self.hold()


class E05C4(Ep):
    CID, EP, TITLE = "e05c4", EPN, "第四节 · 区域与 LSA"
    BEATS = ["网络一大，LSDB 和 SPF 计算会越来越重。OSPF 用区域分层：骨干区域 Area 0 居中，其他区域都必须连到它。",
             "连接骨干区域和其他区域的路由器叫 ABR；把外部路由引入 OSPF 的路由器叫 ASBR。",
             "常见的 LSA 里，1 类 Router LSA 和 2 类 Network LSA 只在区域内泛洪，描述区域内部的拓扑。",
             "3 类 Summary LSA 由 ABR 生成，把一个区域的路由告诉其他区域；5 类由 ASBR 生成，描述外部路由；4 类告诉大家 ASBR 在哪。",
             "为了减负，可以把末端区域设成 Stub 区域，挡住 5 类 LSA，用一条默认路由代替。",
             "如果末端区域里还要引入外部路由，就用 NSSA：外部路由以 7 类 LSA 在区域内传播，到 ABR 再转成 5 类。",
             "小结：LSA 泛洪、LSDB 同步、SPF 计算，再加上区域分层，这就是 OSPF 的全部骨架。",
             "下一集：运营商骨干网更青睐的 IS-IS。"]

    def areas(self):
        a0 = Ellipse(width=4.6, height=3.6, color=AMBER).move_to(P(0, 0.4))
        a1 = Ellipse(width=4.0, height=3.0, color=TEAL).move_to(P(-4.6, 0.2))
        a2 = Ellipse(width=4.0, height=3.0, color=PURPLEC).move_to(P(4.6, 0.2))
        labs = VGroup(T("Area 0 骨干", 24, AMBER, True).next_to(a0, UP, buff=0.05), T("Area 1", 24, TEAL, True).next_to(a1, UP, buff=0.05),
                      T("Area 2", 24, PURPLEC, True).next_to(a2, UP, buff=0.05))
        self.run(Create(a0), Create(a1), Create(a2), FadeIn(labs), rt=1.0)
        self.build({"x1": ("router", None, (-5.2, 0.6), None, 0.7), "x2": ("router", None, (-4.6, -0.6), None, 0.7),
                    "ABR1": ("router", "ABR", (-2.4, 0.3), GREENC, 0.85), "c1": ("router", None, (0, 1.2), None, 0.7), "c2": ("router", None, (0, -0.4), None, 0.7),
                    "ABR2": ("router", "ABR", (2.4, 0.3), GREENC, 0.85), "y1": ("router", None, (4.6, 0.9), None, 0.7),
                    "ASBR": ("router", "ASBR", (5.0, -0.6), PINKC, 0.85), "EXT": ("cloud", "外部路由", (5.6, -2.3), PINKC, 0.6)},
                   [("x1", "x2"), ("x1", "ABR1"), ("x2", "ABR1"), ("ABR1", "c1"), ("ABR1", "c2"), ("c1", "c2"), ("c1", "ABR2"), ("c2", "ABR2"),
                    ("ABR2", "y1"), ("ABR2", "ASBR"), ("y1", "ASBR"), ("ASBR", "EXT", PINKC)], rt=1.2)
        self.A = (a0, a1, a2)

    def b0(self):
        self.areas()
        self.hold()

    def b1(self):
        self.run(Indicate(self.N["ABR1"], color=GREENC, scale_factor=1.3), Indicate(self.N["ABR2"], color=GREENC, scale_factor=1.3), rt=0.8)
        self.run(Indicate(self.N["ASBR"], color=PINKC, scale_factor=1.3), rt=0.8)
        self.hold()

    def b2(self):
        self.go_many([["x1", "x2"], ["x1", "ABR1"], ["x2", "ABR1"]], TEAL, rt=0.9, text="1/2 类", s=0.75)
        self.go_many([["c1", "c2"], ["c1", "ABR2"], ["c2", "ABR1"]], AMBER, rt=0.9, text="1/2 类", s=0.75)
        self.M["s12"] = self.say("1、2 类：不出区域", (0, -2.35), WHITEC, 24, True)
        self.hold()

    def b3(self):
        self.run(FadeOut(self.M["s12"]), rt=0.2)
        self.go(["ABR1", "c1", "ABR2", "y1"], GREENC, rt=1.2, text="3 类", s=0.8)
        self.go(["EXT", "ASBR", "ABR2", "c2", "ABR1", "x2"], PINKC, rt=1.6, text="5 类", s=0.8)
        self.go(["ABR2", "c1", "ABR1", "x1"], PURPLEC, rt=1.1, text="4 类", s=0.8)
        self.hold()

    def b4(self):
        self.run(self.A[1].animate.set_fill(TEAL, 0.12), FadeIn(tag("Stub 区域", TEAL, 22).move_to(P(-4.6, -1.65))), rt=0.5)
        pk = packet(PINKC, 0.8, "5 类").move_to(self.c("ABR1") + RIGHT * 0.6)
        self.add(pk)
        self.run(pk.animate.move_to(self.c("ABR1")), rt=0.4)
        self.run(FadeOut(pk, scale=0.3), Flash(self.c("ABR1"), color=REDC), rt=0.4)
        self.go(["ABR1", "x2"], TEAL, rt=0.7, text="默认路由", s=0.8)
        self.hold()

    def b5(self):
        self.run(self.A[2].animate.set_fill(PURPLEC, 0.12), FadeIn(tag("NSSA", PURPLEC, 22).move_to(P(3.6, 2.15))), rt=0.5)
        self.go(["EXT", "ASBR", "ABR2"], PURPLEC, rt=1.0, text="7 类", s=0.8)
        self.go(["ABR2", "c1", "ABR1"], PINKC, rt=1.0, text="转成 5 类", s=0.8)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.cards([("链路状态", ["LSA 泛洪", "LSDB 同步", "SPF 最短路径树"], TEAL), ("邻居", ["Hello 10/40", "2-Way → Full", "DR/BDR 不抢占"], AMBER),
                    ("区域", ["Area 0 骨干", "ABR · ASBR", "1/2/3/4/5/7 类 LSA", "Stub · NSSA"], PURPLEC)], y=0.3, rt=1.5)
        self.hold()

    def b7(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("IS-IS", WHITEC, 100, (0, 0.5))
        self.hold()


CHAPTERS = [E05C0, E05C1, E05C2, E05C3, E05C4]
