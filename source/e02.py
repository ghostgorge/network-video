from kit import *

EPN = 2
TRI = {"S1": ("switch", "SW1", (0, 1.9)), "S2": ("switch", "SW2", (-3.4, -0.7)), "S3": ("switch", "SW3", (3.4, -0.7))}
TRI_L = [("S1", "S2"), ("S1", "S3"), ("S2", "S3")]


def loop_path(self, order):
    pts = [self.c(n) for n in order] + [self.c(order[0])]
    return poly(*pts)


class E02C0(Ep):
    CID, EP, HOOK = "e02c0", EPN, True
    TITLE, SHORT = "广播风暴与生成树", "广播风暴与生成树"
    BEATS = ["为了防止一根网线断了全网中断，工程师在两台交换机之间又多拉了一根线。",
             "结果几秒钟之后，整个网络卡死，交换机指示灯疯狂闪烁。",
             "这就是广播风暴。这一集，我们搞懂它的成因，以及解决它的生成树协议。"]

    def b0(self):
        self.build({"A": ("switch", "SW1", (-3, 0.6), None, 1.3), "B": ("switch", "SW2", (3, 0.6), None, 1.3)}, [("A", "B")], rt=1.0)
        extra = CurvedArrow(self.c("A") + DOWN * 0.3, self.c("B") + DOWN * 0.3, angle=PI / 4, color=AMBER, stroke_width=4, tip_length=0.01)
        self.run(Create(extra), rt=1.2)
        self.M["x"] = extra
        self.say("多一根线 = 多一份保险？", (0, 2.4), AMBER, 30, True)
        self.hold()

    def b1(self):
        ring = VMobject().set_points_smoothly([self.c("A"), self.c("A") + (self.c("B") - self.c("A")) / 2 + UP * 0.05, self.c("B"),
                                               self.c("B") + DOWN * 0.3, (self.c("A") + self.c("B")) / 2 + DOWN * 1.15, self.c("A") + DOWN * 0.3, self.c("A")])
        pks = [packet(REDC, 0.8).move_to(self.c("A")) for _ in range(8)]
        self.add(*pks)
        self.run(LaggedStart(*[MoveAlongPath(p, ring, rate_func=linear) for p in pks], lag_ratio=0.12),
                 *[Wiggle(self.N[n], scale_value=1.05) for n in "AB"], rt=self.rest() - 0.2)
        self.remove(*pks)

    def b2(self):
        self.wipe(0.4)
        self.big("广播风暴", REDC, 90, (0, 0.9))
        self.say("解决方案：生成树协议 STP / RSTP / MSTP", (0, -0.6), TEAL, 32, True)
        self.hold()


class E02C1(Ep):
    CID, EP, TITLE = "e02c1", EPN, "第一节 · 环路与广播风暴"
    BEATS = ["三台交换机两两相连，形成了一个环。",
             "电脑发出一个广播，每台交换机都会把它从其他端口转发出去。",
             "以太网帧里没有 TTL 这样的寿命字段，广播帧会在环里无限循环。",
             "每转一圈还会被复制一次，很快就占满带宽、耗尽交换机的 CPU，这就是广播风暴。",
             "同时，交换机会从不同端口反复学到同一个 MAC 地址，MAC 表来回震荡。"]

    def b0(self):
        self.build({**TRI, "A": ("pc", "电脑 A", (-5.8, -2.0), None, 0.8)}, TRI_L + [("S2", "A")], rt=1.4)
        self.hold()

    def b1(self):
        self.go(["A", "S2"], AMBER, rt=0.7)
        self.go_many([["S2", "S1"], ["S2", "S3"]], AMBER, rt=0.9)
        self.go_many([["S1", "S3"], ["S3", "S1"]], AMBER, rt=0.9)
        self.hold()

    def b2(self):
        cw = loop_path(self, ["S1", "S3", "S2"])
        ccw = loop_path(self, ["S1", "S2", "S3"])
        p1, p2 = packet(AMBER, 0.9).move_to(self.c("S1")), packet(PINKC, 0.9).move_to(self.c("S1"))
        self.add(p1, p2)
        t = tag("以太网帧没有 TTL → 永不消亡", REDC, 24).move_to(P(0, 0.35))
        self.run(FadeIn(t), rt=0.4)
        for _ in range(2):
            self.run(MoveAlongPath(p1, cw, rate_func=linear), MoveAlongPath(p2, ccw, rate_func=linear), rt=max(0.3, self.rest() / 2))
        self.remove(p1, p2)
        self.M["t"] = t

    def b3(self):
        cw = loop_path(self, ["S1", "S3", "S2"])
        ccw = loop_path(self, ["S1", "S2", "S3"])
        pks, anims = [], []
        for k in range(14):
            p = packet([AMBER, PINKC, REDC][k % 3], 0.75).move_to(self.c("S1"))
            pks.append(p)
            anims.append(MoveAlongPath(p, cw if k % 2 else ccw, rate_func=linear))
        self.add(*pks)
        bars = VGroup(*[VGroup(T(n, 20, GREYC), RoundedRectangle(corner_radius=0.06, width=2.6, height=0.26).set_stroke(GREYC, 1)).arrange(RIGHT, buff=0.2)
                        for n in ("带宽", "CPU")]).arrange(DOWN, buff=0.18, aligned_edge=RIGHT).move_to(P(5.0, 2.5))
        fills = VGroup(*[Rectangle(width=2.5, height=0.18).set_fill(REDC, 1).set_stroke(width=0).move_to(b[1]) for b in bars])
        for f in fills:
            f.stretch(0.02, 0, about_edge=LEFT)
        self.add(bars, fills)
        self.run(LaggedStart(*anims, lag_ratio=0.08), *[f.animate.stretch(50, 0, about_edge=LEFT) for f in fills],
                 *[self.e(a, b).animate.set_stroke(REDC, 7) for a, b in TRI_L], rt=self.rest() - 0.1)
        self.remove(*pks)

    def b4(self):
        tb = self.table("SW1 的 MAC 表", ["MAC 地址", "端口"], [["电脑 A", "G0/0/1"]], (-4.9, 1.2), BLUEC, 22, [1.8, 1.6], rt=0.6, rowh=0.42)
        cell = tb.rows[1][1]
        for k in range(5):
            new = T("G0/0/2" if k % 2 == 0 else "G0/0/1", 22, REDC if k % 2 == 0 else WHITEC).move_to(cell)
            self.run(Transform(cell, new), rt=0.35)
        self.run(FadeIn(tag("MAC 表震荡", REDC, 22).next_to(tb, DOWN, buff=0.2)), rt=0.4)
        self.hold()


class E02C2(Ep):
    CID, EP, TITLE = "e02c2", EPN, "第二节 · STP 生成树"
    BEATS = ["解决办法是生成树协议 STP：在逻辑上阻塞某些端口，把环变成一棵没有环的树。",
             "第一步，选根桥。交换机之间互发 BPDU，比较桥 ID，桥 ID 最小的当根桥。",
             "桥 ID 由优先级加 MAC 地址组成。优先级默认 32768，先比优先级，相同再比 MAC，越小越优。",
             "第二步，每台非根交换机选出一个根端口，也就是到根桥路径开销最小的端口。",
             "第三步，每条链路上选出一个指定端口，负责向这条链路转发数据。",
             "剩下既不是根端口、也不是指定端口的端口，就被阻塞。环路消失了。",
             "如果正在使用的链路断了，被阻塞的端口会重新计算并打开，自动接替。"]

    def b0(self):
        self.build({**TRI, "A": ("pc", "电脑 A", (-5.8, -2.0), None, 0.8)}, TRI_L + [("S2", "A")], rt=1.2)
        self.run(self.e("S2", "S3").animate.set_stroke(GREYC, 2, opacity=0.35), rt=0.8)
        self.M["tree"] = self.say("环  →  树", (0, 0.3), TEAL, 40, True)
        self.hold()

    def b1(self):
        self.run(self.e("S2", "S3").animate.set_stroke(GREYC, 3, opacity=1), FadeOut(self.M["tree"]), rt=0.3)
        for _ in range(2):
            self.go_many([["S1", "S2"], ["S1", "S3"], ["S2", "S3"], ["S3", "S2"], ["S2", "S1"], ["S3", "S1"]], BLUEC, rt=0.8, text="BPDU", s=0.7)
        crown = tag("根桥", AMBER, 24).next_to(self.N["S1"], UP, buff=0.1)
        self.run(FadeIn(crown, shift=DOWN * 0.2), self.N["S1"][0].animate.set_stroke(AMBER, 5), rt=0.5)
        self.hold()

    def b2(self):
        tb = self.table(None, ["交换机", "优先级", "MAC 地址"], [["SW1", "4096", "00e0-fc11-1111"], ["SW2", "32768", "00e0-fc22-2222"],
                                                         ["SW3", "32768", "00e0-fc33-3333"]], (4.3, 2.3), BLUEC, 20, [1.3, 1.3, 2.4], rt=1.0, rowh=0.4)
        self.hl(tb.rows[1], AMBER)
        self.say("桥 ID = 优先级 + MAC · 越小越优", (-3.6, 2.6), WHITEC, 24, True)
        self.hold()

    def b3(self):
        self.ptag("S2", "S1", "RP 根端口", TEAL, 0.22, 0.45)
        self.ptag("S3", "S1", "RP 根端口", TEAL, 0.22, -0.45)
        self.go(["S2", "S1"], TEAL, rt=0.6, s=0.6)
        self.go(["S3", "S1"], TEAL, rt=0.6, s=0.6)
        self.hold()

    def b4(self):
        self.ptag("S1", "S2", "DP", GREENC, 0.33, -0.38)
        self.ptag("S1", "S3", "DP", GREENC, 0.33, 0.38)
        self.ptag("S2", "S3", "DP 指定端口", GREENC, 0.2, -0.38)
        self.say("SW2 桥 ID 更小，它的端口当选指定端口", (0, -2.35), GREYC, 20)
        self.hold()

    def b5(self):
        x = Cross(scale_factor=0.2, stroke_color=REDC, stroke_width=7).move_to(self.ppos("S3", "S2", 0.18, 0))
        self.run(Create(x), self.e("S2", "S3").animate.set_stroke(GREYC, 2, opacity=0.4), rt=0.5)
        self.ptag("S3", "S2", "阻塞", REDC, 0.2, 0.42)
        self.go(["A", "S2"], AMBER, rt=0.5)
        self.go_many([["S2", "S1", "S3"]], AMBER, rt=1.0)
        self.say("广播只走树，不再兜圈", (0, 0.3), GREENC, 26, True)
        self.hold()

    def b6(self):
        c = self.cross("S1", "S3", rt=0.4)
        self.run(self.e("S2", "S3").animate.set_stroke(GREENC, 6, opacity=1), rt=0.6)
        self.go(["S3", "S2", "S1"], GREENC, rt=1.2)
        self.hold()


class E02C3(Ep):
    CID, EP, TITLE = "e02c3", EPN, "第三节 · RSTP 快速收敛"
    BEATS = ["STP 的问题是慢。端口从阻塞到转发，要经过侦听和学习两个阶段，故障后通常要 30 到 50 秒才能恢复。",
             "RSTP，快速生成树，把收敛时间缩短到秒级。",
             "它增加了替代端口和备份端口：根端口一断，替代端口立刻顶上。",
             "交换机之间用 P/A 机制，也就是提议和同意，快速协商，不用再傻等计时器。",
             "连接电脑的端口可以设为边缘端口，一插上就直接进入转发状态。"]

    def b0(self):
        stages = [("阻塞", REDC, 2.2), ("侦听 15s", AMBER, 3.0), ("学习 15s", AMBER, 3.0), ("转发", GREENC, 2.2)]
        g = VGroup()
        for name, col, w in stages:
            r = RoundedRectangle(corner_radius=0.12, width=w, height=0.8).set_fill(col, 0.2).set_stroke(col, 2)
            g.add(VGroup(r, T(name, 26, WHITEC, True).move_to(r)))
        g.arrange(RIGHT, buff=0.25).move_to(P(0, 1.0))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in g], lag_ratio=0.3), rt=1.6)
        self.big("30 – 50 秒", REDC, 72, (0, -0.8))
        self.hold()

    def b1(self):
        self.wipe(0.4)
        self.big("RSTP", TEAL, 100, (0, 0.9))
        self.say("802.1w · 收敛到秒级", (0, -0.5), WHITEC, 32, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build(TRI, TRI_L, rt=0.8)
        self.ptag("S3", "S1", "RP", TEAL, 0.22, -0.4)
        alt = self.ptag("S3", "S2", "AP 替代端口", PURPLEC, 0.2, 0.42)
        self.run(self.e("S2", "S3").animate.set_stroke(GREYC, 2, opacity=0.4), rt=0.3)
        self.cross("S1", "S3", rt=0.4)
        self.run(self.e("S2", "S3").animate.set_stroke(GREENC, 6, opacity=1), Flash(alt, color=GREENC), rt=0.5)
        self.say("立即切换", (3.2, 0.6), GREENC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"A": ("switch", "上游交换机", (-3.5, 0.6), None, 1.2), "B": ("switch", "下游交换机", (3.5, 0.6), None, 1.2)}, [("A", "B")], rt=0.6)
        a1 = Arrow(self.c("A") + UP * 0.5 + RIGHT, self.c("B") + UP * 0.5 + LEFT, color=AMBER, buff=0)
        a2 = Arrow(self.c("B") + DOWN * 0.5 + LEFT, self.c("A") + DOWN * 0.5 + RIGHT, color=GREENC, buff=0)
        self.run(GrowArrow(a1), FadeIn(T("Proposal 提议", 24, AMBER, True).next_to(a1, UP, buff=0.1)), rt=0.8)
        self.run(GrowArrow(a2), FadeIn(T("Agreement 同意", 24, GREENC, True).next_to(a2, DOWN, buff=0.1)), rt=0.8)
        self.run(self.e("A", "B").animate.set_stroke(GREENC, 6), rt=0.4)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"S": ("switch", "交换机", (-1.5, 0.8), None, 1.2)}, rt=0.4)
        pc = i_pc("电脑", s=1.0).move_to(P(3.5, 0.8))
        self.add(pc)
        self.N["P"] = pc
        ln = Line(self.c("S"), pc.core.get_center(), color=GREYC, stroke_width=4).set_z_index(-1)
        self.run(FadeIn(pc, shift=LEFT), Create(ln), rt=0.6)
        self.run(ln.animate.set_stroke(GREENC, 6), rt=0.3)
        self.say("边缘端口 Edge Port：立即转发", (1.0, -0.8), GREENC, 30, True)
        self.say("思科叫 PortFast", (1.0, -1.6), GREYC, 22)
        self.hold()


class E02C4(Ep):
    CID, EP, TITLE = "e02c4", EPN, "第四节 · MSTP 多实例"
    BEATS = ["不管 STP 还是 RSTP，整个网络只有一棵树，被阻塞的链路就一直闲着。",
             "MSTP，多生成树协议，允许建立多个实例，每个实例都是一棵独立的树。",
             "把 VLAN 10 映射到实例 1，让 SW1 当根；把 VLAN 20 映射到实例 2，让 SW2 当根。",
             "这样，两条上行链路分别为不同的 VLAN 转发，带宽全用上了，还能互为备份。",
             "注意：同一个 MST 域里的交换机，域名、修订级别和 VLAN 映射关系必须完全一致。",
             "小结：环路带来冗余，也带来风暴。STP 剪掉环，RSTP 提速度，MSTP 做负载分担。",
             "下一集：IP 地址、子网划分，以及 IPv6。"]

    def topo(self):
        self.build({"S1": ("switch", "SW1 核心", (-3.2, 1.7)), "S2": ("switch", "SW2 核心", (3.2, 1.7)), "S3": ("switch", "SW3 接入", (0, -0.6)),
                    "A": ("pc", "VLAN 10", (-2.0, -2.2), TEAL, 0.75), "B": ("pc", "VLAN 20", (2.0, -2.2), AMBER, 0.75)},
                   [("S1", "S2"), ("S1", "S3"), ("S2", "S3"), ("S3", "A", TEAL), ("S3", "B", AMBER)], rt=1.0)

    def b0(self):
        self.topo()
        self.run(self.e("S2", "S3").animate.set_stroke(GREYC, 2, opacity=0.3), rt=0.4)
        self.go_many([["A", "S3", "S1"], ["B", "S3", "S1"]], TEAL, rt=1.4, lag=0.3)
        self.M["idle"] = self.ptag("S3", "S2", "闲置", REDC, 0.5, 0.45, rt=0.4)
        self.hold()

    def b1(self):
        self.table(None, ["实例", "VLAN", "根桥"], [["实例 1", "VLAN 10", "SW1"], ["实例 2", "VLAN 20", "SW2"]], (4.9, -1.9), PURPLEC, 20,
                   [1.3, 1.4, 1.1], rt=1.0, rowh=0.38)
        self.hold()

    def b2(self):
        self.run(self.e("S2", "S3").animate.set_stroke(GREYC, 3, opacity=1), FadeOut(self.M["idle"]), rt=0.3)
        o = 0.12
        t1 = Line(self.c("S3") + LEFT * o, self.c("S1") + LEFT * o, color=TEAL, stroke_width=6).set_z_index(-1)
        t2 = Line(self.c("S3") + RIGHT * o, self.c("S2") + RIGHT * o, color=AMBER, stroke_width=6).set_z_index(-1)
        self.run(Create(t1), FadeIn(tag("实例 1 根", TEAL, 18).next_to(self.N["S1"], UP, buff=0.08)), rt=0.8)
        self.run(Create(t2), FadeIn(tag("实例 2 根", AMBER, 18).next_to(self.N["S2"], UP, buff=0.08)), rt=0.8)
        self.hold()

    def b3(self):
        for _ in range(2):
            pa = packet(TEAL, 0.85).move_to(self.c("A"))
            pb = packet(AMBER, 0.85).move_to(self.c("B"))
            self.add(pa, pb)
            self.run(MoveAlongPath(pa, poly(self.c("A"), self.c("S3"), self.c("S1"))), MoveAlongPath(pb, poly(self.c("B"), self.c("S3"), self.c("S2"))), rt=1.3)
            self.remove(pa, pb)
        self.say("两条上行都在转发 · 互为备份", (0, 2.85), GREENC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.4)
        self.cards([("域名", "region-name", TEAL), ("修订级别", "revision-level", AMBER), ("VLAN 映射表", "instance ↔ vlan", PURPLEC)], y=0.6, rt=1.2)
        self.say("三者一致，才属于同一个 MST 域", (0, -1.3), WHITEC, 28, True)
        self.say("华为交换机默认就运行 MSTP 模式", (0, -2.0), GREYC, 22)
        self.hold()

    def b5(self):
        self.wipe(0.4)
        self.cards([("STP", ["选根桥、根端口、指定端口", "阻塞多余端口，剪掉环"], TEAL),
                    ("RSTP", ["替代端口 · P/A 机制", "边缘端口 · 秒级收敛"], AMBER),
                    ("MSTP", ["多实例 · VLAN 映射", "不同实例不同根，负载分担"], PURPLEC)], y=0.3, rt=1.5)
        self.hold()

    def b6(self):
        self.wipe(0.4)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("IP 编址与 IPv6", WHITEC, 64, (0, 0.6))
        self.say("192.168.1.0 / 24   ·   2001:db8::/32", (0, -0.8), TEAL, 30)
        self.hold()


CHAPTERS = [E02C0, E02C1, E02C2, E02C3, E02C4]
