from kit import *

EPN = 4


class E04C0(Ep):
    CID, EP, HOOK = "e04c0", EPN, True
    TITLE, SHORT = "静态路由、动态路由与 RIP", "静态路由与 RIP"
    BEATS = ["数据包到了路由器，路由器只做一件事：查路由表，决定下一跳。",
             "可路由表里的条目是从哪来的？手工配置，还是自动学习？",
             "这一集，我们从路由表讲起，搞懂静态路由、动态路由，以及最经典的 RIP。"]

    def b0(self):
        self.build({"A": ("pc", None, (-5, 0.4)), "R": ("router", "路由器", (-1.5, 0.4), None, 1.3)}, [("A", "R")], rt=0.8)
        self.go(["A", "R"], AMBER, rt=0.8)
        self.table("路由表", ["目的网络", "下一跳"], [["10.1.1.0/24", "R3"], ["0.0.0.0/0", "ISP"]], (3.6, 0.6), AMBER, 22, [2.4, 1.6], rt=0.9)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("手工配置", "静态路由", TEAL), ("自动学习", "动态路由协议", AMBER)], y=0.5, w=4.6, rt=1.0, head_size=40, body_size=28)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.big("路由表 → 静态 → 动态 → RIP", WHITEC, 52, (0, 0.6))
        self.hold()


class E04C1(Ep):
    CID, EP, TITLE = "e04c1", EPN, "第一节 · 路由表与转发"
    BEATS = ["路由表的每一条，记录着目的网络、下一跳和出接口。",
             "查表遵循最长前缀匹配：同时匹配上多条时，掩码最长、也就是最精确的那条胜出。",
             "路由有三种来源：直连路由、静态路由和动态路由。",
             "不同来源给出了同一个目的网络，就比较优先级。华为叫路由优先级，思科叫管理距离，数值越小越可信。",
             "比如华为：直连 0，OSPF 10，静态 60，RIP 100；思科：直连 0，静态 1，OSPF 110，RIP 120。",
             "同一种协议算出多条路径时，再比较开销，开销最小的那条进入路由表。"]

    def b0(self):
        self.build({"R": ("router", "R1", (-5.3, 0.6), None, 1.3)}, rt=0.5)
        self.M["t"] = self.table("R1 路由表", ["目的网络", "下一跳", "出接口"],
                                 [["10.0.0.0/8", "12.1.1.2", "G0/0/1"], ["10.1.1.0/24", "13.1.1.2", "G0/0/2"], ["0.0.0.0/0", "100.1.1.1", "G0/0/0"]],
                                 (1.3, 0.6), AMBER, 24, [2.8, 2.4, 2.0], rt=1.2, rowh=0.55)
        self.hold()

    def b1(self):
        pk = tag("目的 10.1.1.5", PINKC, 24).move_to(P(-5.3, 2.4))
        self.run(FadeIn(pk, shift=DOWN * 0.2), rt=0.4)
        rows = self.M["t"].rows
        rs = [self.hl(rows[k], AMBER, rt=0.35) for k in (1, 2, 3)]
        self.run(*[FadeOut(r) for r in (rs[0], rs[2])], rs[1].animate.set_color(GREENC).set_stroke(width=5), rt=0.5)
        self.say("/24 最长 → 胜出", (1.3, -1.4), GREENC, 30, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("直连路由", ["接口配上 IP 并 UP", "自动生成"], GREENC), ("静态路由", ["管理员手工配置"], TEAL),
                    ("动态路由", ["RIP · OSPF · IS-IS · BGP", "协议自动学习"], AMBER)], y=0.5, rt=1.4)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        a = tag("OSPF 说：10.1.1.0/24 走 R2", AMBER, 26).move_to(P(-3.2, 1.6))
        b = tag("RIP 说：10.1.1.0/24 走 R3", PURPLEC, 26).move_to(P(3.2, 1.6))
        self.run(FadeIn(a, shift=RIGHT * 0.3), FadeIn(b, shift=LEFT * 0.3), rt=0.8)
        self.say("听谁的？比优先级 / 管理距离 · 越小越可信", (0, 0.2), WHITEC, 30, True)
        self.run(Indicate(a, color=GREENC, scale_factor=1.15), rt=0.6)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        tb = self.table(None, ["路由来源", "华为 优先级", "思科 管理距离"],
                        [["直连", "0", "0"], ["OSPF", "10", "110"], ["IS-IS", "15", "115"], ["静态", "60", "1"], ["RIP", "100", "120"],
                         ["BGP", "255", "eBGP 20 · iBGP 200"]], (0, 0.45), BLUEC, 23, [2.2, 2.4, 3.6], rt=1.6, rowh=0.5)
        self.hl(VGroup(tb.rows[4][1], tb.rows[4][2]), AMBER)
        self.say("注意：静态路由在两家厂商的排位不同", (0, -2.45), AMBER, 22)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.build({"A": ("router", "R1", (-5, 0)), "B": ("router", "R2", (0, 1.8)), "C": ("router", "R3", (0, -1.6)), "D": ("router", "R4", (5, 0))},
                   [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D")], rt=0.8)
        for a, b, t in [("A", "B", "10"), ("B", "D", "10"), ("A", "C", "50"), ("C", "D", "10")]:
            self.add(T(t, 24, GREYC).move_to(self.ppos(a, b, 0.5, 0.35)))
        self.paint("A", "B", GREENC)
        self.paint("B", "D", GREENC)
        self.say("开销 20 < 60 → 选上面", (0, 0.2), GREENC, 28, True)
        self.go(["A", "B", "D"], GREENC, rt=1.0)
        self.hold()


class E04C2(Ep):
    CID, EP, TITLE = "e04c2", EPN, "第二节 · 静态路由"
    BEATS = ["静态路由由管理员手工配置：去往某个网络，下一跳交给谁。",
             "目的地址全 0、掩码也是 0 的静态路由叫默认路由，能匹配所有地址，常用在网络出口。",
             "给备份路径配一条优先级更差的静态路由，平时不生效，主路径断了才顶上，这叫浮动静态路由。",
             "静态路由简单、可控、不占资源；但网络一大，手工维护就力不从心，也不能自动绕开故障。"]

    def b0(self):
        self.build({"L1": ("cloud", "192.168.1.0/24", (-5.4, 0.2), TEAL, 0.8), "R1": ("router", "R1", (-2.2, 0.2)),
                    "R2": ("router", "R2", (2.2, 0.2)), "L2": ("cloud", "10.0.0.0/24", (5.4, 0.2), AMBER, 0.8)},
                   [("L1", "R1"), ("R1", "R2"), ("R2", "L2")], rt=1.0)
        self.add(T("12.1.1.2", 20, GREYC).move_to(self.ppos("R2", "R1", 0.2, 0.35)))
        c1 = tag("华为  ip route-static 10.0.0.0 24 12.1.1.2", TEAL, 22).move_to(P(0, 2.3))
        c2 = tag("思科  ip route 10.0.0.0 255.255.255.0 12.1.1.2", GREYC, 22).move_to(P(0, -1.6))
        self.run(FadeIn(c1, shift=DOWN * 0.2), rt=0.6)
        self.run(FadeIn(c2, shift=UP * 0.2), rt=0.6)
        self.go(["L1", "R1", "R2", "L2"], AMBER, rt=1.4)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"L": ("cloud", "内网", (-5.2, 0.2), TEAL, 0.8), "R": ("router", "出口路由器", (-1.4, 0.2), None, 1.2),
                    "I": ("cloud", "Internet", (4.2, 0.2), None, 1.3)}, [("L", "R"), ("R", "I")], rt=0.8)
        self.say("ip route-static 0.0.0.0 0 100.1.1.1", (0, 2.3), AMBER, 28, True)
        for d in ["8.8.8.8", "1.1.1.1", "114.114.114.114"]:
            self.go(["L", "R", "I"], AMBER, rt=0.7, text=d, s=0.9)
        self.say("0.0.0.0/0 匹配一切，但掩码最短、最后才用", (0, -1.7), GREYC, 24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("router", "R1", (-4.6, 0.3)), "B": ("router", "R2", (4.6, 0.3))}, rt=0.5)
        main = Line(self.c("A"), self.c("B"), color=GREENC, stroke_width=5).set_z_index(-1)
        bk = ArcBetweenPoints(self.c("A"), self.c("B"), angle=PI / 3, color=GREYC, stroke_width=3).set_z_index(-1)
        bk_d = DashedVMobject(bk, num_dashes=40)
        self.run(Create(main), Create(bk_d), rt=0.7)
        self.add(tag("主：优先级 60", GREENC, 20).move_to(P(0, 0.75)), tag("备：优先级 100（浮动）", GREYC, 20).move_to(P(0, -2.0)))
        self.go([self.c("A"), self.c("B")], GREENC, rt=0.8)
        x = Cross(scale_factor=0.25, stroke_color=REDC, stroke_width=8).move_to(main.get_center())
        self.run(Create(x), main.animate.set_stroke(REDC, opacity=0.4), rt=0.5)
        bks = bk.copy().set_stroke(AMBER, 5)
        self.run(Create(bks), rt=0.5)
        pk = packet(AMBER, 0.9).move_to(self.c("A"))
        self.add(pk)
        self.run(MoveAlongPath(pk, bk), rt=1.0)
        self.remove(pk)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("优点", ["简单 · 可控", "不占 CPU 和带宽", "适合小网络、出口默认路由"], GREENC),
                    ("缺点", ["网络大了维护量爆炸", "拓扑变化不会自动收敛", "容易配错造成环路"], REDC)], y=0.4, w=5.2, rt=1.4)
        self.hold()


class E04C3(Ep):
    CID, EP, TITLE = "e04c3", EPN, "第三节 · 动态路由的分类"
    BEATS = ["动态路由协议让路由器之间互相交换信息，自动学习路由，网络一变，自动重新计算。",
             "按作用范围分：自治系统内部用的叫 IGP，比如 RIP、OSPF、IS-IS；自治系统之间用的叫 EGP，今天就是 BGP。",
             "按算法分，一类是距离矢量协议：只知道方向和距离，靠邻居一站一站转述，就像问路。",
             "另一类是链路状态协议：每台路由器都掌握整张拓扑图，自己算出最短路径，就像看地图。"]

    def b0(self):
        self.build({"A": ("router", "R1", (-4.5, 0.4)), "B": ("router", "R2", (0, 1.8)), "C": ("router", "R3", (0, -1.4)), "D": ("router", "R4", (4.5, 0.4))},
                   [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D"), ("B", "C")], rt=0.9)
        self.go_many([["A", "B"], ["B", "A"], ["C", "D"], ["D", "C"], ["B", "C"], ["A", "C"]], BLUEC, rt=0.9, text="更新", s=0.7)
        self.cross("B", "D")
        self.paint("B", "C", GREENC)
        self.paint("C", "D", GREENC)
        self.go(["A", "B", "C", "D"], GREENC, rt=1.0)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        as1 = Ellipse(width=5.4, height=3.6, color=TEAL).move_to(P(-3.3, 0.3))
        as2 = Ellipse(width=5.4, height=3.6, color=AMBER).move_to(P(3.3, 0.3))
        self.run(Create(as1), Create(as2), FadeIn(T("AS 100", 26, TEAL, True).next_to(as1, UP, buff=0.1)),
                 FadeIn(T("AS 200", 26, AMBER, True).next_to(as2, UP, buff=0.1)), rt=0.8)
        self.build({"a1": ("router", None, (-4.5, 0.9), None, 0.7), "a2": ("router", None, (-3.6, -0.5), None, 0.7), "a3": ("router", None, (-1.6, 0.3), None, 0.7),
                    "b1": ("router", None, (1.6, 0.3), None, 0.7), "b2": ("router", None, (3.6, 1.0), None, 0.7), "b3": ("router", None, (4.5, -0.4), None, 0.7)},
                   [("a1", "a2"), ("a2", "a3"), ("a1", "a3"), ("b1", "b2"), ("b2", "b3"), ("b1", "b3")], rt=0.8)
        self.say("IGP：RIP · OSPF · IS-IS", (-3.3, -1.0), TEAL, 22, True)
        self.say("IGP", (3.3, -1.0), AMBER, 22, True)
        l = self.link("a3", "b1", PINKC, 6)
        self.run(Create(l), FadeIn(tag("EGP：BGP", PINKC, 24).move_to(P(0, 1.2))), rt=0.7)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        names = ["R1", "R2", "R3", "R4"]
        self.build({n: ("router", n, (-5 + k * 3, 0.6)) for k, n in enumerate(names)} | {"N": ("cloud", "网络 X", (5.6, 0.6), AMBER, 0.6)},
                   [("R1", "R2"), ("R2", "R3"), ("R3", "R4"), ("R4", "N")], rt=0.8)
        for k, (a, b) in enumerate([("R4", "R3"), ("R3", "R2"), ("R2", "R1")]):
            bub = bubble(f"X 往我这走，{k + 1} 跳", 20, AMBER).next_to(self.N[a], UP, buff=0.25)
            self.run(FadeIn(bub, scale=0.7), rt=0.3)
            self.go([a, b], AMBER, rt=0.5, s=0.7)
        self.say("只知道「方向 + 距离」", (0, -1.6), AMBER, 28, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        mini = VGroup(*[Dot(p, radius=0.07, color=TEAL) for p in [P(-0.5, 0.3), P(0.5, 0.4), P(0, -0.3), P(0.6, -0.4)]])
        ml = VGroup(*[Line(mini[a].get_center(), mini[b].get_center(), stroke_width=2, color=TEAL) for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)]])
        mp = VGroup(ml, mini, RoundedRectangle(corner_radius=0.1, width=1.6, height=1.2).set_stroke(TEAL, 2)).move_to(P(0, 2.1))
        self.run(FadeIn(mp), FadeIn(T("整张拓扑图", 22, TEAL).next_to(mp, RIGHT, buff=0.2)), rt=0.5)
        self.build({"A": ("router", "R1", (-4.5, -0.8)), "B": ("router", "R2", (-1.5, -0.8)), "C": ("router", "R3", (1.5, -0.8)), "D": ("router", "R4", (4.5, -0.8))},
                   [("A", "B"), ("B", "C"), ("C", "D")], rt=0.6)
        self.run(*[TransformFromCopy(mp, mp.copy().scale(0.45).next_to(self.N[n], UP, buff=0.15)) for n in "ABCD"], rt=1.0)
        self.say("人手一张地图，各自算最短路径", (0, -2.3), TEAL, 26, True)
        self.hold()


class E04C4(Ep):
    CID, EP, TITLE = "e04c4", EPN, "第四节 · RIP 路由信息协议"
    BEATS = ["RIP 是最经典的距离矢量协议，用跳数作为开销，每经过一台路由器，跳数加 1。",
             "最大有效跳数是 15，16 跳就表示不可达，所以 RIP 只适合小型网络。",
             "RIP 每 30 秒把自己的路由表发给邻居。邻居收到后把跳数加 1，选更优的写进自己的表。",
             "距离矢量的隐患是路由环路：一条网络失效后，路由器可能互相学到错误的路由，跳数越加越大，这叫计数到无穷。",
             "RIP 用几种办法防环。水平分割：从哪个接口学到的路由，就不再从这个接口发回去。",
             "毒性逆转：发回去也行，但把跳数标成 16，明确告诉对方不可达。触发更新：一有变化立刻通告，不等 30 秒。",
             "RIPv2 支持无类路由和认证，用组播地址 224.0.0.9 发送更新，比 RIPv1 的广播更省资源。",
             "下一集：企业网里最重要的内部网关协议，OSPF。"]

    def chain(self):
        self.build({"R1": ("router", "R1", (-4.8, 0.6)), "R2": ("router", "R2", (-1.6, 0.6)), "R3": ("router", "R3", (1.6, 0.6)),
                    "N": ("cloud", "网络 N", (5.0, 0.6), AMBER, 0.7)}, [("R1", "R2"), ("R2", "R3"), ("R3", "N")], rt=0.8)

    def b0(self):
        self.chain()
        for n, h in [("R3", 1), ("R2", 2), ("R1", 3)]:
            self.mark(n, f"到 N：{h} 跳", TEAL, DOWN, 20, buff=0.45, rt=0.35)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        dots = VGroup(*[Circle(0.17).set_fill(PANEL, 1).set_stroke(AMBER if k < 16 else REDC, 3) for k in range(17)]).arrange(RIGHT, buff=0.42).move_to(P(0, 0.8))
        lines = VGroup(*[Line(dots[k].get_center(), dots[k + 1].get_center(), color=GREYC, stroke_width=2).set_z_index(-1) for k in range(16)])
        self.run(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05), Create(lines), rt=1.0)
        self.add(T("15 跳 · 可达", 22, GREENC).next_to(dots[15], DOWN, buff=0.25), T("16 跳 = 不可达", 22, REDC, True).next_to(dots[16], UP, buff=0.25))
        self.say("RIP 只适合小网络", (0, -1.2), AMBER, 32, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.chain()
        timer = tag("每 30 秒", BLUEC, 22).move_to(P(0, 2.4))
        self.run(FadeIn(timer), rt=0.3)
        self.go(["R3", "R2"], BLUEC, rt=0.8, text="N:1", s=0.9)
        self.mark("R2", "N：1+1 = 2 跳 → 写入", GREENC, DOWN, 20, buff=0.45)
        self.go(["R2", "R1"], BLUEC, rt=0.8, text="N:2", s=0.9)
        self.mark("R1", "N：3 跳", GREENC, DOWN, 20, buff=0.45)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.chain()
        self.cross("R3", "N", rt=0.4)
        m3 = tag("R3：N 不可达", REDC, 20).next_to(self.N["R3"], DOWN, buff=0.45)
        self.run(FadeIn(m3), rt=0.3)
        m2 = tag("R2：N 2 跳", AMBER, 20).next_to(self.N["R2"], DOWN, buff=0.45)
        self.run(FadeIn(m2), rt=0.3)
        for k in range(4):
            a, b = ("R2", "R3") if k % 2 == 0 else ("R3", "R2")
            self.go([a, b], REDC, rt=0.45, text=f"N:{2 + k}", s=0.85)
            tgt = m3 if b == "R3" else m2
            new = tag(f"{'R3' if b == 'R3' else 'R2'}：N {3 + k} 跳", REDC, 20).move_to(tgt)
            self.run(Transform(tgt, new), rt=0.2)
        self.say("…… 一直加到 16 才停 · 计数到无穷", (0, 2.4), REDC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.chain()
        ar = Arrow(self.c("R2") + UP * 0.6, self.c("R3") + UP * 0.6, color=GREYC, buff=0.4)
        self.go(["R3", "R2"], TEAL, rt=0.7, text="N:1")
        self.run(GrowArrow(ar), FadeIn(T("N 的路由", 20, GREYC).next_to(ar, UP, buff=0.05)), rt=0.5)
        x = Cross(ar, stroke_color=REDC, stroke_width=6)
        self.run(Create(x), rt=0.4)
        self.say("水平分割：不往学到的接口发回去", (0, -1.6), TEAL, 28, True)
        self.hold()

    def b5(self):
        self.go(["R2", "R3"], PINKC, rt=0.8, text="N:16")
        self.say("毒性逆转：发回去，但标 16", (0, -2.3), PINKC, 24, True)
        self.cross("R3", "N", rt=0.3)
        bolt = T("⚡ 触发更新：立即通告", 28, AMBER, True).move_to(P(0, 2.4))
        self.run(FadeIn(bolt, scale=1.3), rt=0.4)
        self.go_many([["R3", "R2", "R1"]], AMBER, rt=0.8, text="N:16")
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.table(None, ["", "RIPv1", "RIPv2"], [["路由类型", "有类", "无类 · 支持 VLSM"], ["更新方式", "广播", "组播 224.0.0.9"], ["认证", "不支持", "支持"]],
                   (0, 0.6), TEAL, 24, [2.2, 2.4, 3.6], rt=1.4, rowh=0.6)
        self.hold()

    def b7(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("OSPF", WHITEC, 100, (0, 0.5))
        self.hold()


CHAPTERS = [E04C0, E04C1, E04C2, E04C3, E04C4]
