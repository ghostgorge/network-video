from kit import *

EPN = 7


def as_bubble(self, x, y, name, col, w=3.2, h=2.2):
    e = Ellipse(width=w, height=h, color=col).set_fill(col, 0.06).move_to(P(x, y))
    t = T(name, 24, col, True).next_to(e, UP, buff=0.05)
    return VGroup(e, t)


class E07C0(Ep):
    CID, EP, HOOK = "e07c0", EPN, True
    TITLE, SHORT = "BGP：连接整个互联网", "BGP"
    BEATS = ["互联网由数万个自治系统组成：运营商、云厂商、大企业，各自管理着自己的网络。",
             "它们之间交换路由，靠的只有一个协议：BGP，边界网关协议。",
             "这一集：自治系统与路径矢量、BGP 邻居、路径属性，以及选路原则。"]

    def b0(self):
        g = VGroup()
        rng = np.random.default_rng(4)
        for k in range(14):
            x, y = rng.uniform(-6, 6), rng.uniform(-2.0, 2.6)
            col = [TEAL, AMBER, PURPLEC, GREENC, BLUEC][k % 5]
            g.add(Ellipse(width=1.4, height=0.9, color=col).set_fill(col, 0.1).move_to(P(x, y)))
        self.run(LaggedStart(*[FadeIn(e, scale=0.5) for e in g], lag_ratio=0.08), rt=1.6)
        ls = VGroup(*[Line(g[i].get_center(), g[j].get_center(), color=GREYC, stroke_width=1.5, stroke_opacity=0.6).set_z_index(-1)
                      for i in range(14) for j in range(i + 1, 14) if np.linalg.norm(g[i].get_center() - g[j].get_center()) < 3.6])
        self.run(Create(ls), rt=1.0)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("BGP", PINKC, 120, (0, 1.0))
        self.say("Border Gateway Protocol · 边界网关协议", (0, -0.4), GREYC, 28)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("AS 与路径矢量", "AS_PATH 防环", TEAL), ("邻居", "TCP 179 · eBGP/iBGP", AMBER), ("路径属性", "Local_Pref · MED", PURPLEC),
                    ("选路原则", "逐条比较", GREENC)], y=0.5, rt=1.4, head_size=28, body_size=22)
        self.hold()


class E07C1(Ep):
    CID, EP, TITLE = "e07c1", EPN, "第一节 · AS 与路径矢量"
    BEATS = ["自治系统 AS，是由一个机构统一管理、使用统一路由策略的网络，用 AS 号来标识。",
             "AS 号分公有和私有：16 位的私有范围是 64512 到 65534，现在 32 位的 AS 号也已普遍使用。",
             "IGP 关心在一个 AS 内部怎么走最快；BGP 关心 AS 之间按照策略选哪条路。",
             "BGP 是路径矢量协议：每条路由都携带它经过的 AS 列表，叫 AS_PATH。",
             "如果收到的路由，AS_PATH 里已经有自己的 AS 号，说明绕回来了，直接丢弃。这就是 BGP 的防环机制。"]

    def b0(self):
        b = as_bubble(self, 0, 0.4, "AS 65001 · 某企业", TEAL, 5.2, 3.2)
        self.run(FadeIn(b), rt=0.6)
        self.build({"r1": ("router", None, (-1.4, 0.8), None, 0.8), "r2": ("router", None, (1.4, 0.8), None, 0.8), "r3": ("router", None, (0, -0.4), None, 0.8)},
                   [("r1", "r2"), ("r2", "r3"), ("r1", "r3")], rt=0.8)
        self.say("统一管理 · 统一路由策略", (0, -2.0), WHITEC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table(None, ["类型", "范围"], [["16 位 公有", "1 – 64511"], ["16 位 私有", "64512 – 65534"], ["32 位", "可达约 42 亿个"]],
                   (0, 0.7), PINKC, 24, [3.0, 3.6], rt=1.2, rowh=0.55)
        self.say("例：中国电信骨干 AS 4134 · 中国联通 AS 4837", (0, -1.4), GREYC, 24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        a = as_bubble(self, -3.3, 0.3, "AS 100", TEAL, 4.8, 3.2)
        b = as_bubble(self, 3.3, 0.3, "AS 200", AMBER, 4.8, 3.2)
        self.run(FadeIn(a), FadeIn(b), rt=0.5)
        self.build({"a1": ("router", None, (-4.6, 0.9), None, 0.7), "a2": ("router", None, (-3.6, -0.5), None, 0.7), "a3": ("router", None, (-1.8, 0.4), None, 0.7),
                    "b1": ("router", None, (1.8, 0.4), None, 0.7), "b2": ("router", None, (3.6, 1.0), None, 0.7), "b3": ("router", None, (4.6, -0.4), None, 0.7)},
                   [("a1", "a2"), ("a2", "a3"), ("a1", "a3"), ("b1", "b2"), ("b2", "b3"), ("b1", "b3")], rt=0.7)
        self.say("IGP：内部最快", (-3.3, -1.7), TEAL, 22, True)
        self.say("IGP", (3.3, -1.7), AMBER, 22, True)
        self.run(Create(self.link("a3", "b1", PINKC, 6)), FadeIn(tag("BGP：按策略选路", PINKC, 22).move_to(P(0, 2.2))), rt=0.7)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        pos = {"A": (-5.0, 0.6), "B": (-1.7, 0.6), "C": (1.7, 0.6), "D": (5.0, 0.6)}
        cols = {"A": TEAL, "B": AMBER, "C": PURPLEC, "D": GREENC}
        nums = {"A": "100", "B": "200", "C": "300", "D": "400"}
        for k, (x, y) in pos.items():
            self.add(as_bubble(self, x, y, f"AS {nums[k]}", cols[k], 2.8, 1.9))
            self.node(k, "router", None, P(x, y), None, 0.8)
            self.add(self.N[k])
        for a, b in [("A", "B"), ("B", "C"), ("C", "D")]:
            self.add(self.link(a, b, PINKC, 4))
        path = ["100"]
        prev = "A"
        for nxt in ["B", "C", "D"]:
            self.go([prev, nxt], PINKC, rt=0.7, text="10.0.0.0/8", s=0.85)
            path_str = {"B": "100", "C": "200 100", "D": "300 200 100"}[nxt]
            self.run(FadeIn(tag("AS_PATH: " + path_str, PINKC, 18).next_to(self.N[nxt], DOWN, buff=0.75)), rt=0.3)
            prev = nxt
        self.hold()

    def b4(self):
        arc = ArcBetweenPoints(self.c("D"), self.c("A"), angle=-PI / 2.6, color=REDC, stroke_width=3)
        self.run(Create(arc), rt=0.5)
        pk = packet(REDC, 0.85, "400 300 200 100").move_to(self.c("D"))
        self.add(pk)
        self.run(MoveAlongPath(pk, arc), rt=1.2)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), rt=0.3)
        self.say("看到自己的 AS 100 → 丢弃", (0, 2.6), REDC, 28, True)
        self.hold()


class E07C2(Ep):
    CID, EP, TITLE = "e07c2", EPN, "第二节 · 邻居：eBGP 与 iBGP"
    BEATS = ["BGP 的邻居需要手工指定，基于 TCP 179 端口建立连接，可靠传输交给 TCP 负责。",
             "邻居状态从 Idle 开始，经过 Connect、Active、OpenSent、OpenConfirm，最终到 Established，才能交换路由。",
             "不同 AS 之间的邻居叫 eBGP，通常直连；同一 AS 内部的邻居叫 iBGP，通常用 Loopback 地址建立，靠 IGP 保证可达。",
             "iBGP 有一条规则：从 iBGP 邻居学来的路由，不再传给其他 iBGP 邻居，防止 AS 内部出现环路。",
             "所以 AS 内部要么全互联，n 台需要 n 乘 n 减 1 除以 2 条会话；要么用路由反射器 RR，大家只和 RR 建邻居。",
             "还要注意：路由从 eBGP 传进 iBGP 时，下一跳默认不变，常要把下一跳改成自己，否则内部路由器可能到不了下一跳。"]

    def b0(self):
        self.build({"A": ("router", "R1 · AS 100", (-3.6, 0.8), None, 1.2), "B": ("router", "R2 · AS 200", (3.6, 0.8), None, 1.2)}, [("A", "B", PINKC, 5)], rt=0.7)
        for t, d in [("SYN", 1), ("SYN-ACK", -1), ("ACK", 1)]:
            self.go(["A", "B"] if d > 0 else ["B", "A"], GREYC, rt=0.5, text=t, s=0.8)
        self.say("TCP 179 · peer 手工指定", (0, -0.9), PINKC, 30, True)
        self.hold()

    def b1(self):
        names = ["Idle", "Connect", "Active", "OpenSent", "OpenConfirm", "Established"]
        g = VGroup()
        for n in names:
            r = RoundedRectangle(corner_radius=0.08, width=1.95, height=0.55).set_fill(PANEL, 1).set_stroke(GREYC, 2)
            g.add(VGroup(r, T(n, 20, WHITEC, True).move_to(r)))
        g.arrange(RIGHT, buff=0.12).move_to(P(0, -2.0))
        self.add(g)
        for k in range(6):
            col = GREENC if k == 5 else AMBER
            self.run(g[k][0].animate.set_stroke(col, 3).set_fill(col, 0.25), rt=max(0.15, self.rest() / (6 - k) * 0.6))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.add(as_bubble(self, -2.6, 0.3, "AS 100", TEAL, 6.6, 4.0), as_bubble(self, 4.6, 0.3, "AS 200", AMBER, 3.0, 2.4))
        self.build({"a1": ("router", "RTA", (-4.6, 1.2)), "a2": ("router", "RTB", (-4.6, -0.8)), "a3": ("router", "RTC", (-0.6, 0.3)),
                    "b1": ("router", "RTD", (4.6, 0.3))}, [("a1", "a2"), ("a2", "a3"), ("a1", "a3")], rt=0.7)
        e = self.link("a3", "b1", PINKC, 6)
        self.run(Create(e), FadeIn(tag("eBGP · 直连", PINKC, 20).move_to(P(2.0, 1.0))), rt=0.5)
        ib = DashedLine(self.c("a1") + RIGHT * 0.1, self.c("a3"), color=TEAL, stroke_width=4).shift(UP * 0.18)
        self.run(Create(ib), FadeIn(tag("iBGP · Loopback 建邻", TEAL, 20).move_to(P(-2.6, -1.95))), rt=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.add(as_bubble(self, 0, 0.3, "AS 100", TEAL, 11.0, 4.2))
        self.build({"E": ("router", "边界 R1", (-4.4, 0.3)), "M": ("router", "R2", (0, 0.3)), "F": ("router", "R3", (4.4, 0.3))}, rt=0.5)
        l1 = DashedLine(self.c("E"), self.c("M"), color=TEAL, stroke_width=4)
        l2 = DashedLine(self.c("M"), self.c("F"), color=TEAL, stroke_width=4)
        self.run(Create(l1), Create(l2), rt=0.4)
        self.go(["E", "M"], PINKC, rt=0.8, text="iBGP 学到", s=0.85)
        pk = packet(PINKC, 0.85).move_to(self.c("M"))
        self.add(pk)
        self.run(pk.animate.move_to((self.c("M") + self.c("F")) / 2), rt=0.5)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), rt=0.3)
        self.say("不转给其他 iBGP 邻居", (0, -1.4), REDC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        pts = [(-5.2 + np.cos(a) * 1.7, 0.3 + np.sin(a) * 1.7) for a in np.linspace(0, TAU, 5, endpoint=False)]
        nodes = {f"m{k}": ("router", None, p, None, 0.6) for k, p in enumerate(pts)}
        self.build(nodes, [(f"m{i}", f"m{j}", REDC, 2) for i in range(5) for j in range(i + 1, 5)], rt=1.0)
        self.say("全互联：10 条会话", (-5.2, -2.1), REDC, 22, True)
        pts2 = [(3.6 + np.cos(a) * 2.0, 0.3 + np.sin(a) * 1.7) for a in np.linspace(0, TAU, 4, endpoint=False)]
        n2 = {"RR": ("router", "RR", (3.6, 0.3), GREENC, 0.8)} | {f"c{k}": ("router", None, p, None, 0.6) for k, p in enumerate(pts2)}
        self.build(n2, [("RR", f"c{k}", GREENC, 3) for k in range(4)], rt=0.8)
        self.say("路由反射器：4 条会话", (3.6, -2.1), GREENC, 22, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.add(as_bubble(self, -1.8, 0.3, "AS 100", TEAL, 8.2, 3.6), as_bubble(self, 5.2, 0.3, "AS 200", AMBER, 2.6, 2.2))
        self.build({"I": ("router", "内部 R3", (-4.8, 0.3)), "E": ("router", "边界 R1", (1.0, 0.3)), "X": ("router", "R4 · 12.1.1.2", (5.2, 0.3))},
                   [("E", "X", PINKC, 5)], rt=0.6)
        self.run(Create(DashedLine(self.c("I"), self.c("E"), color=TEAL, stroke_width=4)), rt=0.3)
        self.go(["X", "E"], PINKC, rt=0.6, text="NH 12.1.1.2", s=0.85)
        self.go(["E", "I"], PINKC, rt=0.7, text="NH 仍是 12.1.1.2", s=0.85)
        self.say("R3：12.1.1.2 不可达？", (-4.8, -1.5), REDC, 22, True)
        self.say("华为 next-hop-local · 思科 next-hop-self", (2.2, -1.9), GREENC, 24, True)
        self.hold()


class E07C3(Ep):
    CID, EP, TITLE = "e07c3", EPN, "第三节 · 路径属性"
    BEATS = ["BGP 选路靠的是路径属性。最常用的有下面这几个。",
             "AS_PATH：经过的 AS 列表，越短越优。还可以重复添加自己的 AS 号，故意让路径看起来更长。",
             "LOCAL_PREF 本地优先级：只在 AS 内部传递，默认 100，越大越优，用来控制流量从哪个出口出去。",
             "MED：告诉邻居 AS，希望流量从哪个入口进来，默认 0，越小越优。",
             "此外还有 NEXT_HOP 下一跳、ORIGIN 起源类型，以及 Community 团体属性。团体属性就像给路由贴标签，方便批量做策略。"]

    def b0(self):
        self.M["c"] = self.cards([("AS_PATH", "越短越优", PINKC), ("LOCAL_PREF", "越大越优 · AS 内", TEAL), ("MED", "越小越优 · 给邻居", AMBER),
                                  ("其他", ["NEXT_HOP · ORIGIN", "Community"], PURPLEC)], y=0.4, rt=1.3, head_size=28, body_size=20)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        a = tag("AS_PATH: 200 100", PINKC, 30).move_to(P(-3.2, 1.2))
        b = tag("AS_PATH: 300 100 100 100", GREYC, 30).move_to(P(3.2, 1.2))
        self.run(FadeIn(a), FadeIn(b), rt=0.6)
        self.run(Indicate(a, color=GREENC), rt=0.5)
        self.say("AS-Path Prepend：重复添加自己的 AS，让路径变长", (0, -0.3), WHITEC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.add(as_bubble(self, -1.8, 0.3, "AS 65001 企业", TEAL, 7.4, 4.2))
        self.build({"I": ("router", "内部", (-4.4, 0.3)), "E1": ("router", "出口 1", (0.6, 1.4)), "E2": ("router", "出口 2", (0.6, -0.8)),
                    "T": ("cloud", "电信", (4.6, 1.4), TEAL, 0.7), "U": ("cloud", "联通", (4.6, -0.8), AMBER, 0.7)},
                   [("I", "E1"), ("I", "E2"), ("E1", "T"), ("E2", "U")], rt=0.8)
        self.mark("E1", "LP 200", GREENC, UP, 20)
        self.mark("E2", "LP 100", GREYC, DOWN, 20, buff=0.45)
        self.go(["I", "E1", "T"], GREENC, rt=1.1)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.add(as_bubble(self, -3.6, 0.3, "AS 100", TEAL, 4.4, 4.0), as_bubble(self, 3.6, 0.3, "AS 200", AMBER, 4.4, 4.0))
        self.build({"a1": ("router", "入口 1", (-2.4, 1.3)), "a2": ("router", "入口 2", (-2.4, -0.7)), "b1": ("router", None, (2.4, 1.3)), "b2": ("router", None, (2.4, -0.7))},
                   [("a1", "b1", PINKC), ("a2", "b2", PINKC)], rt=0.7)
        self.go(["a1", "b1"], TEAL, rt=0.6, text="MED 10", s=0.85)
        self.go(["a2", "b2"], GREYC, rt=0.6, text="MED 50", s=0.85)
        self.go(["b1", "a1"], GREENC, rt=0.8, text="流量进来", s=0.85)
        self.say("MED 小的入口优先", (0, -2.0), GREENC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.table(None, ["属性", "含义", "要点"], [["NEXT_HOP", "下一跳地址", "必须可达"], ["ORIGIN", "路由起源", "IGP ＞ EGP ＞ 不完整"], ["Community", "团体标签", "如 100:1 · 批量做策略"]],
                   (0, 0.6), PURPLEC, 22, [2.4, 2.6, 3.8], rt=1.4, rowh=0.6)
        self.hold()


class E07C4(Ep):
    CID, EP, TITLE = "e07c4", EPN, "第四节 · 选路原则"
    BEATS = ["到同一个目的地有多条 BGP 路由时，按固定顺序逐条比较，一旦分出胜负，就不再往下比。",
             "首先，下一跳不可达的路由直接忽略。华为先比协议首选值 PrefVal，思科先比 Weight，都是只在本机有效，越大越优。",
             "然后：本地优先级大的优；本地始发的优；AS_PATH 短的优；起源类型 IGP 优于 EGP，优于不完整。",
             "接着：MED 小的优；eBGP 路由优于 iBGP 路由；到下一跳的 IGP 开销小的优；最后比 Router ID，小的优。",
             "举个例子：企业有电信、联通两个出口。把电信进来的路由本地优先级设成 200，内部访问外网的流量就都从电信出去。",
             "再在发给联通的路由上，用 AS_PATH 预附加把路径拉长，外面进来的流量也会更倾向走电信。",
             "小结：AS 内部用 IGP，AS 之间用 BGP；邻居靠 TCP，属性定选路，策略定流量。",
             "下一集：路由策略、路由引入与策略路由。"]

    STEPS = ["① 下一跳可达", "② PrefVal / Weight 大", "③ LOCAL_PREF 大", "④ 本地始发", "⑤ AS_PATH 短", "⑥ ORIGIN：i > e > ?",
             "⑦ MED 小", "⑧ eBGP 优于 iBGP", "⑨ 到下一跳 IGP 开销小", "⑩ Router ID 小"]

    def ladder(self):
        g = VGroup()
        for s in self.STEPS:
            r = RoundedRectangle(corner_radius=0.08, width=4.6, height=0.44).set_fill(PANEL, 1).set_stroke(GREYC, 1.5)
            g.add(VGroup(r, T(s, 21, GREYC, True).move_to(r)))
        g.arrange(DOWN, buff=0.07).move_to(P(0, 0.3))
        self.add(g)
        self.L = g

    def lit(self, ks, rt=1.0):
        anims = []
        for k in ks:
            anims += [self.L[k][0].animate.set_stroke(PINKC, 2.5).set_fill(PINKC, 0.2), self.L[k][1].animate.set_color(WHITEC)]
        self.run(LaggedStart(*anims, lag_ratio=0.15), rt=rt)

    def b0(self):
        self.ladder()
        self.say("逐条比较", (-4.8, 0.7), PINKC, 30, True)
        self.say("分出胜负即停", (-4.8, 0.0), PINKC, 30, True)
        self.hold()

    def b1(self):
        self.lit([0, 1], 1.2)
        self.hold()

    def b2(self):
        self.lit([2, 3, 4, 5], 2.4)
        self.hold()

    def b3(self):
        self.lit([6, 7, 8, 9], 2.4)
        self.hold()

    def topo(self):
        self.add(as_bubble(self, -2.4, 0.2, "AS 65001 企业", TEAL, 6.8, 4.2))
        self.build({"I": ("router", "内部", (-4.6, 0.2)), "E1": ("router", "R1", (-0.6, 1.3)), "E2": ("router", "R2", (-0.6, -0.9)),
                    "T": ("cloud", "电信", (4.4, 1.3), TEAL, 0.75), "U": ("cloud", "联通", (4.4, -0.9), AMBER, 0.75)},
                   [("I", "E1"), ("I", "E2"), ("E1", "T"), ("E2", "U")], rt=0.8)

    def b4(self):
        self.wipe(0.3)
        self.topo()
        self.mark("E1", "入方向路由 LP 200", GREENC, UP, 20)
        self.go(["I", "E1", "T"], GREENC, rt=1.2, text="出方向", s=0.85)
        self.hold()

    def b5(self):
        self.mark("E2", "出方向通告 AS_PATH 65001 65001 65001", AMBER, DOWN, 18, buff=0.45)
        self.go(["T", "E1", "I"], GREENC, rt=1.2, text="入方向", s=0.85)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.cards([("AS 与路径矢量", ["AS_PATH 防环"], TEAL), ("邻居", ["TCP 179", "iBGP 水平分割 · RR"], AMBER),
                    ("选路", ["LP 控制出 · MED/Prepend 影响入", "10 步逐条比较"], PINKC)], y=0.3, rt=1.4)
        self.hold()

    def b7(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("路由策略与策略路由", WHITEC, 62, (0, 0.5))
        self.hold()


CHAPTERS = [E07C0, E07C1, E07C2, E07C3, E07C4]
