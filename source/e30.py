from kit import *

EPN = 30
TERM = dict(pos=(2.9, 0.45), w=7.8, rows=8)


def lab(self, rt=0.8):
    nodes = {"R1": ("router", None, (-5.6, 1.9), TEAL, 0.75), "R2": ("router", None, (-5.6, -0.2), TEAL, 0.75),
             "R4": ("router", None, (-3.0, 1.9), PURPLEC, 0.75), "R3": ("router", None, (-3.0, -0.2), AMBER, 0.75)}
    self.build(nodes, [("R1", "R2", TEAL, 4), ("R2", "R3"), ("R1", "R4"), ("R4", "R3")], rt=rt)
    boxes = VGroup(RoundedRectangle(corner_radius=0.2, width=1.5, height=3.2).set_stroke(TEAL, 2).set_fill(TEAL, 0.05).move_to(P(-5.6, 0.85)),
                   RoundedRectangle(corner_radius=0.2, width=1.5, height=1.2).set_stroke(PURPLEC, 2).set_fill(PURPLEC, 0.05).move_to(P(-3.0, 1.95)),
                   RoundedRectangle(corner_radius=0.2, width=1.5, height=1.2).set_stroke(AMBER, 2).set_fill(AMBER, 0.05).move_to(P(-3.0, -0.15))).set_z_index(-3)
    labs = VGroup(T("AS 100", 18, TEAL, True).next_to(boxes[0], DOWN, buff=0.08), T("AS 300", 18, PURPLEC, True).next_to(boxes[1], UP, buff=0.06),
                  T("AS 200", 18, AMBER, True).next_to(boxes[2], DOWN, buff=0.08),
                  T("R1", 17, WHITEC).next_to(self.N["R1"], LEFT, buff=0.1).shift(UP * 0.35), T("R2", 17, WHITEC).next_to(self.N["R2"], LEFT, buff=0.1).shift(UP * 0.35),
                  T("R4", 17, WHITEC).next_to(self.N["R4"], RIGHT, buff=0.1).shift(UP * 0.35), T("R3 · 3.3.3.3", 17, WHITEC).next_to(self.N["R3"], RIGHT, buff=0.1).shift(UP * 0.35))
    self.run(FadeIn(boxes), FadeIn(labs), rt=0.4)


class E30C0(Ep):
    CID, EP, HOOK = "e30c0", EPN, True
    TITLE, SHORT = "实验 · BGP", "实验 · BGP"
    BEATS = ["第七集讲了 BGP：自治系统之间交换路由的协议，也是整个互联网的骨架。",
             "这一集，动手搭一个由三个 AS 组成的小互联网：配好 iBGP 和 eBGP，发布路由，再用属性控制流量走哪个出口。",
             "实验内容：建立邻居、发布路由、下一跳问题，以及选路控制。"]

    def b0(self):
        self.build({f"a{k}": ("cloud", f"AS {n}", (x, y), c, 0.8) for k, (n, x, y, c) in enumerate([(100, -4.4, 1.4, TEAL), (200, 0, -0.4, AMBER), (300, 4.4, 1.4, PURPLEC)])},
                   [("a0", "a1"), ("a1", "a2"), ("a0", "a2")], rt=0.9)
        self.say("BGP = AS 之间的路由协议", (0, 2.4), WHITEC, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self)
        self.bul(["iBGP / eBGP 邻居", "发布路由", "属性控制出口"], (2.6, 0.5), 28, AMBER, rt=1.0, buff=0.45)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("建邻居", "peer · Established", TEAL), ("发布", "network", AMBER), ("下一跳", "next-hop-local", PURPLEC), ("选路", "Local Preference", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E30C1(Ep):
    CID, EP, TITLE = "e30c1", EPN, "第一节 · 拓扑与规划"
    BEATS = ["AS 100 里有两台路由器 R1 和 R2，内部跑 OSPF。R2 连着 AS 200 的 R3，R1 连着 AS 300 的 R4，R4 再连到 R3。",
             "R3 用 Loopback 3.3.3.3 代表 AS 200 里的业务网段。AS 100 去往它有两条路：经 R2 直达，或者经 R1 绕道 AS 300。",
             "先把 AS 100 内部的 OSPF 配好，确保 R1 和 R2 的 Loopback 互通，这是 iBGP 邻居的前提。"]

    def b0(self):
        lab(self)
        self.table(None, ["链路", "地址"], [["R1 — R2 · AS 内", "Lo 1.1.1.1 / 2.2.2.2"], ["R2 — R3", "10.0.23.0/24"], ["R1 — R4", "10.0.14.0/24"], ["R4 — R3", "10.0.34.0/24"]],
                   (2.9, 0.5), TEAL, 20, [3.2, 3.6], rt=1.2, rowh=0.52)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self, 0.5)
        self.go(["R2", "R3"], GREENC, rt=0.8, text="路径 A", s=0.8)
        self.go(["R1", "R4", "R3"], AMBER, rt=1.0, text="路径 B", s=0.8)
        self.bul(["A：AS_PATH = 200", "B：AS_PATH = 300 200"], (2.6, 0.5), 26, AMBER, rt=0.8, buff=0.45)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        lab(self, 0.5)
        self.cli(["[R1]ospf 1 router-id 1.1.1.1", "[R1-ospf-1]area 0", "[R1-ospf-1-area-0.0.0.0]network 1.1.1.1 0.0.0.0", "[R1-ospf-1-area-0.0.0.0]network 10.0.12.0 0.0.0.255",
                  "[R1]ping -a 1.1.1.1 2.2.2.2", "  Reply from 2.2.2.2: bytes=56 Sequence=1 ttl=255"], title="R1", rt=1.8, **TERM)
        self.cli_hl(1)
        self.hold()


class E30C2(Ep):
    CID, EP, TITLE = "e30c2", EPN, "第二节 · 建立 BGP 邻居"
    BEATS = ["iBGP 邻居用 Loopback 地址建立：R1 上 peer 2.2.2.2，AS 号 100，并指定 LoopBack0 作为连接源地址。这样只要内部有一条路通，邻居就不会断。",
             "eBGP 邻居通常用直连地址：R2 上 peer 10.0.23.3，AS 号 200。R1 和 R4、R4 和 R3 也一样配置。",
             "display bgp peer：所有邻居状态都是 Established，说明 TCP 179 连接已经建立，路由开始交换。"]

    def b0(self):
        lab(self)
        self.cli(["[R1]bgp 100", "[R1-bgp]router-id 1.1.1.1", "[R1-bgp]peer 2.2.2.2 as-number 100", "[R1-bgp]peer 2.2.2.2 connect-interface LoopBack0"], title="R1", rt=1.4, **TERM)
        self.cli_hl(1, color=AMBER)
        self.paint("R1", "R2", GREENC, 6)
        self.hold()

    def b1(self):
        self.cli_add(["[R2-bgp]peer 10.0.23.3 as-number 200", "[R1-bgp]peer 10.0.14.4 as-number 300", "! R4、R3 上对应配置"], rt=1.0)
        for a, b in [("R2", "R3"), ("R1", "R4"), ("R4", "R3")]:
            self.paint(a, b, AMBER, 5, rt=0.25)
        self.hold()

    def b2(self):
        self.cli_add(["[R1]display bgp peer", " Peer        AS    Up/Down    State", " 2.2.2.2     100   00:05:21   Established", " 10.0.14.4   300   00:04:58   Established"], rt=1.2)
        self.cli_hl(2)
        self.cli_hl(1)
        self.hold()


class E30C3(Ep):
    CID, EP, TITLE = "e30c3", EPN, "第三节 · 发布路由与下一跳"
    BEATS = ["BGP 不会自动发布路由，要用 network 把路由表里已有的网段宣告出去：在 R3 上 network 3.3.3.3，掩码 32 位。",
             "看 R1 的 BGP 表：经 R2 学来的那条，下一跳还是 10.0.23.3，R1 根本不认识这个地址，路由无效；R1 只能走经 R4 的那一条。",
             "原因是 iBGP 默认不修改下一跳。解决办法：在 R2 上对 R1 配置 next-hop-local，把下一跳改成 R2 自己。",
             "再看 R1：两条路径都有效了，最优的经过 R2，因为它的 AS_PATH 只有一个 200，更短。"]

    def b0(self):
        lab(self)
        self.cli(["[R3-bgp]network 3.3.3.3 32"], title="R3", rt=0.5, **TERM)
        self.go_many([["R3", "R2"], ["R3", "R4"]], AMBER, rt=0.8, text="3.3.3.3", s=0.9)
        self.go(["R4", "R1"], AMBER, rt=0.6, text="3.3.3.3", s=0.9)
        self.hold()

    def b1(self):
        self.cli_add(["[R1]display bgp routing-table", "     Network       NextHop     LocPrf   Path", "   i 3.3.3.3/32    10.0.23.3   100      200i", " *>  3.3.3.3/32    10.0.14.4            300 200i"], rt=1.3)
        self.cli_hl(2, color=REDC)
        self.hold()

    def b2(self):
        self.cli_add(["[R2-bgp]peer 1.1.1.1 next-hop-local"], rt=0.5)
        self.cli_hl(1, color=AMBER)
        self.go(["R2", "R1"], GREENC, rt=0.8, text="NH = 2.2.2.2", s=1.1)
        self.hold()

    def b3(self):
        self.cli_add([" *>i 3.3.3.3/32    2.2.2.2     100      200i", " *   3.3.3.3/32    10.0.14.4            300 200i"], rt=0.9)
        self.cli_hl(2)
        self.go(["R1", "R2", "R3"], GREENC, rt=1.0, text="最优", s=0.8)
        self.hold()


class E30C4(Ep):
    CID, EP, TITLE = "e30c4", EPN, "第四节 · 选路控制与小结"
    BEATS = ["新需求：AS 100 去往 3.3.3.3 的流量，改走 R1，经 AS 300 出去。用本地优先级：它在 AS 内部传递，值越大越优先，默认是 100。",
             "在 R1 上写一个路由策略，把本地优先级设为 200，应用在来自 R4 的入方向。",
             "结果：R1 和 R2 都改选经过 R4 的路径。AS_PATH 虽然更长，但本地优先级的比较排在 AS_PATH 之前。",
             "小结：iBGP 用 Loopback 建邻居，eBGP 用直连地址；network 发布路由；注意 next-hop-local；用本地优先级控制出口。",
             "实验篇到这里结束。下一集开始排错篇：遇到故障，该从哪里下手。"]

    def b0(self):
        lab(self)
        self.table("BGP 选路（前几步）", ["顺序", "属性", "规则"], [["1", "Preferred-Value", "大优（华为私有）"], ["2", "Local Preference", "大优 · AS 内传递"], ["3", "本地起源", "优先"], ["4", "AS_PATH", "短优"]],
                   (2.9, 0.4), PURPLEC, 20, [1.0, 3.0, 3.2], rt=1.3, rowh=0.5)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self, 0.4)
        self.cli(["[R1]route-policy VIA_R4 permit node 10", "[R1-route-policy]apply local-preference 200", "[R1]bgp 100",
                  "[R1-bgp]peer 10.0.14.4 route-policy VIA_R4 import", "[R1-bgp]peer 2.2.2.2 next-hop-local", "! R2 才能用 R1 作为下一跳"], title="R1", rt=1.6, **TERM)
        self.cli_hl(4, color=AMBER)
        self.hold()

    def b2(self):
        self.cli_add(["[R1]display bgp routing-table", " *>  3.3.3.3/32    10.0.14.4   200      300 200i", " * i 3.3.3.3/32    2.2.2.2     100      200i"], rt=1.0)
        self.cli_hl(2)
        self.go(["R2", "R1", "R4", "R3"], PURPLEC, rt=1.4, text="LP 200", s=0.9)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["要点", "命令"], [["iBGP 邻居", "peer 2.2.2.2 as-number 100 · connect-interface LoopBack0"], ["eBGP 邻居", "peer 10.0.23.3 as-number 200"],
                                          ["发布路由", "network 3.3.3.3 32"], ["下一跳", "peer 1.1.1.1 next-hop-local"], ["控制出口", "apply local-preference 200 · import"]],
                   (0, 0.5), TEAL, 20, [2.4, 8.4], rt=1.3, rowh=0.52)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("实验篇完结 · 下一集", (0, 1.8), GREYC, 30)
        self.big("排错篇 · 排错方法论", WHITEC, 64, (0, 0.5))
        self.hold()


CHAPTERS = [E30C0, E30C1, E30C2, E30C3, E30C4]
