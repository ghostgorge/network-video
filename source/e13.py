from kit import *

EPN = 13
CHAIN = {"CE1": ("router", "CE1 · 客户 A", (-6.0, 0.2), TEAL, 0.8), "PE1": ("router", "PE1", (-3.4, 0.2), GREENC),
         "P1": ("router", "P1", (-1.0, 0.2)), "P2": ("router", "P2", (1.4, 0.2)), "PE2": ("router", "PE2", (3.8, 0.2), GREENC),
         "CE2": ("router", "CE2 · 客户 A", (6.2, 0.2), TEAL, 0.8)}
CHAIN_L = [("CE1", "PE1"), ("PE1", "P1", PURPLEC, 5), ("P1", "P2", PURPLEC, 5), ("P2", "PE2", PURPLEC, 5), ("PE2", "CE2")]


def cloud_box(self):
    box = RoundedRectangle(corner_radius=0.5, width=8.8, height=2.6).set_fill(PURPLEC, 0.05).set_stroke(PURPLEC, 2).move_to(P(0.2, 0.2))
    self.add(box, T("运营商 MPLS 骨干", 22, PURPLEC, True).next_to(box, UP, buff=0.08, aligned_edge=LEFT))


class E13C0(Ep):
    CID, EP, HOOK = "e13c0", EPN, True
    TITLE, SHORT = "MPLS 与 MPLS VPN", "MPLS 与 MPLS VPN"
    BEATS = ["一家企业在北京、上海、广州都有分支，想让它们像在同一个内网里一样互通。",
             "运营商用一张骨干网，同时服务成千上万家这样的企业，地址还可能互相重叠。这靠的就是 MPLS VPN。",
             "这一集：MPLS 的标签转发、LDP，以及 VRF、RD、RT 和 MP-BGP 组成的 MPLS VPN。"]

    def b0(self):
        self.build({"B": ("cloud", "北京", (-4.6, 1.2), TEAL, 0.8), "S": ("cloud", "上海", (4.6, 1.2), TEAL, 0.8), "G": ("cloud", "广州", (0, -1.5), TEAL, 0.8)}, rt=0.8)
        for a, b in [("B", "S"), ("B", "G"), ("S", "G")]:
            self.add(self.link(a, b, TEAL, 3, dashed=True))
        self.go_many([["B", "S"], ["G", "B"]], TEAL, rt=1.4, s=0.8)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        box = RoundedRectangle(corner_radius=0.5, width=6.0, height=3.0).set_fill(PURPLEC, 0.06).set_stroke(PURPLEC, 2).move_to(P(0, 0.4))
        self.run(FadeIn(box), FadeIn(T("运营商骨干", 24, PURPLEC, True).move_to(P(0, 0.4))), rt=0.5)
        for k, (name, col) in enumerate([("企业 A · 10.1.0.0/16", TEAL), ("企业 B · 10.1.0.0/16", AMBER), ("企业 C · 192.168.0.0/16", GREENC)]):
            self.run(FadeIn(tag(name, col, 20).move_to(P(-5.0 if k != 1 else 5.0, 1.6 - k * 1.3 if k != 1 else 0.4))), rt=0.3)
        self.say("地址重叠也能隔离", (0, -1.6), AMBER, 28, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("标签转发", "Label · LSP", PURPLEC), ("LDP", "分发标签", TEAL), ("VRF", "每客户一张路由表", AMBER), ("RD / RT · MP-BGP", "VPN 路由传递", GREENC)],
                   y=0.5, rt=1.4, head_size=28, body_size=22)
        self.hold()


class E13C1(Ep):
    CID, EP, TITLE = "e13c1", EPN, "第一节 · 标签与 MPLS 基本概念"
    BEATS = ["MPLS，多协议标签交换。它在二层帧头和 IP 头之间插入一个标签，所以常被叫作 2.5 层。",
             "标签头一共 4 个字节：20 位标签值，3 位优先级，1 位栈底标志，还有 8 位 TTL。",
             "标签可以叠加成标签栈，栈底标志为 1 的，就是最里面的那一层。",
             "进入 MPLS 网络的边缘路由器叫入口 LER，中间的叫 LSR，离开时的叫出口 LER。数据走过的标签路径叫 LSP。",
             "具有相同转发方式的一类报文叫 FEC，比如去往同一个目的网段的报文，就属于同一个 FEC。"]

    def b0(self):
        f = self.fields([("二层帧头", 4, BLUEC), ("MPLS 标签", 4, PURPLEC), ("IP 头", 4, GREENC), ("数据", 6, GREYC)], pos=(0, 1.6), size=22, unit=0.6)
        self.run(f[1].animate.shift(UP * 0.25), rt=0.4)
        self.say("2.5 层", (f[1].get_center()[0], 0.6), PURPLEC, 34, True)
        self.M["f"] = f
        self.hold()

    def b1(self):
        q = self.fields([("Label · 20 位", 8, PURPLEC), ("TC/EXP 3", 2.6, PINKC), ("S 1", 1.4, AMBER), ("TTL · 8 位", 4, TEAL)], pos=(0, -0.7), size=20, unit=0.6)
        f = self.M["f"]
        self.run(Create(Line(f[1].get_corner(DL), q.get_corner(UL), color=PURPLEC, stroke_width=2)),
                 Create(Line(f[1].get_corner(DR), q.get_corner(UR), color=PURPLEC, stroke_width=2)), rt=0.4)
        self.say("共 32 位 = 4 字节", (0, -1.7), WHITEC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        st = self.fields([("二层", 3, BLUEC), ("外层标签 S=0", 5, PURPLEC), ("内层标签 S=1", 5, AMBER), ("IP", 3, GREENC), ("数据", 4, GREYC)], pos=(0, 0.8), size=20, unit=0.6)
        b = Brace(VGroup(st[1], st[2]), DOWN, color=WHITEC)
        self.run(FadeIn(b), FadeIn(T("标签栈", 26, WHITEC, True).next_to(b, DOWN, buff=0.1)), rt=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        cloud_box(self)
        self.build({k: v for k, v in CHAIN.items() if k not in ("CE1", "CE2")} | {"A": ("pc", None, (-6.0, 0.2), None, 0.6), "B": ("pc", None, (6.2, 0.2), None, 0.6)},
                   [("A", "PE1"), ("PE1", "P1", PURPLEC, 5), ("P1", "P2", PURPLEC, 5), ("P2", "PE2", PURPLEC, 5), ("PE2", "B")], rt=1.0)
        self.mark("PE1", "入口 LER", GREENC, DOWN, 18, buff=0.45)
        self.mark("P1", "LSR", PURPLEC, DOWN, 18, buff=0.45)
        self.mark("P2", "LSR", PURPLEC, DOWN, 18, buff=0.45)
        self.mark("PE2", "出口 LER", GREENC, DOWN, 18, buff=0.45)
        lsp = Arrow(P(-3.4, 1.0), P(3.8, 1.0), color=AMBER, buff=0, stroke_width=5)
        self.run(GrowArrow(lsp), FadeIn(T("LSP 标签交换路径", 22, AMBER, True).next_to(lsp, UP, buff=0.05)), rt=0.7)
        self.hold()

    def b4(self):
        self.go_many([["A", "PE1", "P1", "P2", "PE2", "B"]] * 3, AMBER, rt=2.0, lag=0.2, s=0.75)
        self.say("FEC：去 10.2.0.0/16 的一类报文", (0, -2.3), AMBER, 24, True)
        self.hold()


class E13C2(Ep):
    CID, EP, TITLE = "e13c2", EPN, "第二节 · LDP 与标签转发"
    BEATS = ["标签由 LDP，标签分发协议，在相邻路由器之间自动分配和通告，它借助 IGP 学到的路由，为每个 FEC 建立 LSP。",
             "转发时有三个动作：入口压入标签，叫 Push；中间设备只看标签、换成下一跳要的新标签，叫 Swap；出口弹出标签，叫 Pop。",
             "中间设备不用查 IP 路由表，只查标签转发表，按标签直接转发。",
             "还有一个优化叫倒数第二跳弹出 PHP：出口设备事先通告一个特殊的隐式空标签，倒数第二跳就提前把标签剥掉，出口设备只需查一次 IP 表。",
             "如今 MPLS 的价值，主要不在提速，而在于它能承载 VPN 和流量工程这些上层业务。"]

    def chain(self):
        cloud_box(self)
        self.build({k: v for k, v in CHAIN.items() if k not in ("CE1", "CE2")} | {"A": ("pc", None, (-6.0, 0.2), None, 0.6), "B": ("pc", "10.2.0.0/16", (6.2, 0.2), None, 0.6)},
                   [("A", "PE1"), ("PE1", "P1", PURPLEC, 5), ("P1", "P2", PURPLEC, 5), ("P2", "PE2", PURPLEC, 5), ("PE2", "B")], rt=0.9)

    def b0(self):
        self.chain()
        for a, b, lab in [("PE2", "P2", "10.2/16 用标签 3"), ("P2", "P1", "用 1030"), ("P1", "PE1", "用 1021")]:
            self.go([a, b], TEAL, rt=0.7, text=lab, s=0.8)
        self.say("LDP：UDP 646 发现邻居 · TCP 646 建会话", (0.2, -2.3), TEAL, 22, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.chain()
        pk = packet(GREENC, 0.9, "IP").move_to(self.c("A"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("PE1")), rt=0.5)
        steps = [("PE1", "P1", "1021", "Push"), ("P1", "P2", "1030", "Swap"), ("P2", "PE2", "IP", "Pop")]
        for a, b, lab, act in steps:
            new = packet(PURPLEC if lab != "IP" else GREENC, 0.9, lab).move_to(self.c(a))
            self.run(Transform(pk, new), FadeIn(tag(act, AMBER, 20).next_to(self.N[a], UP, buff=0.1)), rt=0.5)
            self.run(pk.animate.move_to(self.c(b)), rt=0.6)
        self.run(pk.animate.move_to(self.c("B")), rt=0.5)
        self.remove(pk)
        self.hold()

    def b2(self):
        self.table("P1 的标签转发表", ["入标签", "出标签", "下一跳"], [["1021", "1030", "P2"]], (0.2, -2.2), PURPLEC, 20, [1.6, 1.6, 1.6], rt=0.8, rowh=0.36)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.chain()
        self.go(["PE2", "P2"], TEAL, rt=0.8, text="隐式空标签 3", s=0.8)
        pk = packet(PURPLEC, 0.9, "1030").move_to(self.c("P1"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("P2")), rt=0.6)
        self.run(Transform(pk, packet(GREENC, 0.9, "IP").move_to(self.c("P2"))), FadeIn(tag("倒数第二跳弹出", AMBER, 20).next_to(self.N["P2"], UP, buff=0.1)), rt=0.5)
        self.run(pk.animate.move_to(self.c("PE2")), rt=0.6)
        self.run(FadeIn(tag("只查一次 IP 表", GREENC, 20).next_to(self.N["PE2"], UP, buff=0.1)), rt=0.4)
        self.remove(pk)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("MPLS VPN", ["企业互联", "地址重叠也能隔离"], GREENC), ("MPLS TE", ["流量工程", "指定路径 · 预留带宽"], AMBER), ("基础", ["LSP 隧道", "与 IP 路由解耦"], PURPLEC)],
                   y=0.4, rt=1.3)
        self.hold()


class E13C3(Ep):
    CID, EP, TITLE = "e13c3", EPN, "第三节 · MPLS VPN 架构"
    BEATS = ["MPLS VPN 里有三种角色：CE 是客户边缘设备，PE 是运营商边缘设备，P 是运营商骨干内部设备。",
             "P 设备只做标签转发，根本不知道有哪些客户、哪些 VPN 路由，所以骨干网非常轻松。",
             "关键在 PE：它为每个客户建一个 VRF，也就是一张独立的虚拟路由表。",
             "客户 A 和客户 B 都用 10.1.0.0，但它们在 PE 上各自的 VRF 里，互不干扰。",
             "CE 和 PE 之间可以跑静态路由、OSPF 或 BGP，CE 完全不需要了解 MPLS。"]

    def topo(self):
        cloud_box(self)
        self.build({"CA1": ("router", "A 北京", (-6.0, 1.2), TEAL, 0.75), "CB1": ("router", "B 北京", (-6.0, -0.8), AMBER, 0.75),
                    "PE1": ("router", "PE1", (-3.4, 0.2), GREENC), "P1": ("router", "P", (-0.6, 0.9)), "P2": ("router", "P", (1.6, -0.5)),
                    "PE2": ("router", "PE2", (3.8, 0.2), GREENC), "CA2": ("router", "A 上海", (6.2, 1.2), TEAL, 0.75), "CB2": ("router", "B 上海", (6.2, -0.8), AMBER, 0.75)},
                   [("CA1", "PE1", TEAL), ("CB1", "PE1", AMBER), ("PE1", "P1", PURPLEC, 5), ("P1", "P2", PURPLEC, 5), ("PE1", "P2", PURPLEC, 5),
                    ("P1", "PE2", PURPLEC, 5), ("P2", "PE2", PURPLEC, 5), ("PE2", "CA2", TEAL), ("PE2", "CB2", AMBER)], rt=1.2)

    def b0(self):
        self.topo()
        self.add(tag("CE", TEAL, 18).move_to(P(-6.0, 2.1)), tag("PE", GREENC, 18).move_to(P(-3.4, 1.15)), tag("P", PURPLEC, 18).move_to(P(-0.6, 1.8)))
        self.hold()

    def b1(self):
        self.go_many([["PE1", "P1", "PE2"], ["PE1", "P2", "PE2"]], PURPLEC, rt=1.2, text="只看标签", s=0.75)
        self.say("P：不知道任何客户路由", (0.4, -1.75), PURPLEC, 22, True)
        self.hold()

    def b2(self):
        v1 = tag("VRF A", TEAL, 20).next_to(self.N["PE1"], UP, buff=0.15).shift(LEFT * 0.5)
        v2 = tag("VRF B", AMBER, 20).next_to(self.N["PE1"], DOWN, buff=0.45).shift(LEFT * 0.5)
        self.run(FadeIn(v1), FadeIn(v2), rt=0.5)
        self.run(FadeIn(tag("VRF A", TEAL, 20).next_to(self.N["PE2"], UP, buff=0.15).shift(RIGHT * 0.5)),
                 FadeIn(tag("VRF B", AMBER, 20).next_to(self.N["PE2"], DOWN, buff=0.45).shift(RIGHT * 0.5)), rt=0.5)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table("PE1 · VRF A", ["目的", "下一跳"], [["10.1.0.0/16", "CE A 北京"], ["10.2.0.0/16", "PE2"]], (-3.4, 0.6), TEAL, 22, [2.4, 2.0], rt=0.8, rowh=0.5)
        self.table("PE1 · VRF B", ["目的", "下一跳"], [["10.1.0.0/16", "CE B 北京"], ["10.9.0.0/16", "PE2"]], (3.4, 0.6), AMBER, 22, [2.4, 2.0], rt=0.8, rowh=0.5)
        self.say("同样的 10.1.0.0/16 · 各管各的", (0, -1.4), WHITEC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"C": ("router", "CE", (-3.0, 0.6), TEAL), "P": ("router", "PE", (3.0, 0.6), GREENC)}, [("C", "P", TEAL, 4)], rt=0.6)
        self.say("静态 · OSPF · BGP 任选", (0, 1.55), TEAL, 26, True)
        self.say("CE 不需要懂 MPLS", (0, -0.8), WHITEC, 28, True)
        self.hold()


class E13C4(Ep):
    CID, EP, TITLE = "e13c4", EPN, "第四节 · RD、RT 与 MP-BGP"
    BEATS = ["PE 之间要交换各个 VPN 的路由，用的是 MP-BGP，多协议 BGP。",
             "可两个客户的路由都是 10.1.0.0，怎么区分？给它加上 8 字节的 RD，路由区分符，组成 VPNv4 路由，就全局唯一了。",
             "RD 只负责区分，决定路由进哪个 VRF 的，是 RT，路由目标。PE 发出路由时带上出方向 RT，对端按入方向 RT 决定导入哪个 VRF。",
             "数据转发用两层标签：外层是公网标签，由 LDP 分配，负责把报文送到对端 PE；内层是私网标签，由 MP-BGP 分配，告诉对端 PE 交给哪个 VRF。",
             "小结：P 只看外层标签，PE 用 VRF 隔离客户，RD 让路由唯一，RT 决定路由去向。",
             "下一集：带宽不够时，谁先走？QoS 服务质量。"]

    def b0(self):
        self.build({"A": ("router", "PE1", (-3.6, 0.4), GREENC, 1.2), "B": ("router", "PE2", (3.6, 0.4), GREENC, 1.2)}, rt=0.5)
        l = DashedLine(self.c("A"), self.c("B"), color=PINKC, stroke_width=5)
        self.run(Create(l), FadeIn(tag("MP-BGP 邻居（通常用 Loopback）", PINKC, 22).move_to(P(0, 1.4))), rt=0.7)
        self.go(["A", "B"], PINKC, rt=1.0, text="VPN 路由", s=0.85)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        a = self.fields([("RD 100:1", 4, TEAL), ("10.1.0.0/16", 5, WHITEC)], pos=(-3.2, 1.0), size=22, unit=0.6)
        b = self.fields([("RD 100:2", 4, AMBER), ("10.1.0.0/16", 5, WHITEC)], pos=(3.2, 1.0), size=22, unit=0.6)
        self.say("RD 8 字节 + IPv4 4 字节 = VPNv4 路由", (0, -0.2), WHITEC, 26, True)
        self.say("两条路由不再冲突", (0, -1.0), GREENC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("router", "PE1", (-3.8, 0.3), GREENC, 1.1), "B": ("router", "PE2", (3.8, 0.3), GREENC, 1.1)}, rt=0.4)
        imp = tag("VRF A · import RT 100:1", TEAL, 20).move_to(P(3.8, 1.5))
        self.add(tag("VRF A · export RT 100:1", TEAL, 20).move_to(P(-3.8, 1.5)), imp, tag("VRF B · import RT 100:2", AMBER, 20).move_to(P(3.8, -1.0)))
        self.go(["A", "B"], TEAL, rt=1.0, text="RT 100:1", s=0.85)
        self.run(Indicate(imp, color=TEAL), rt=0.4)
        self.say("RT 匹配 → 导入 VRF A", (0, 0.3), TEAL, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        cloud_box(self)
        self.build({"PE1": ("router", "PE1", (-3.4, 0.2), GREENC), "P1": ("router", "P", (0.2, 0.2)), "PE2": ("router", "PE2", (3.8, 0.2), GREENC)},
                   [("PE1", "P1", PURPLEC, 5), ("P1", "PE2", PURPLEC, 5)], rt=0.6)
        f = self.fields([("外层 · 公网标签（LDP）", 7, PURPLEC), ("内层 · 私网标签（MP-BGP）", 7, AMBER), ("客户 IP 报文", 4, GREENC)], pos=(0.2, 2.5), size=18, unit=0.6)
        self.go(["PE1", "P1", "PE2"], PURPLEC, rt=1.4, text="外层 + 内层", s=0.85)
        self.run(FadeIn(tag("看内层标签 → VRF A", AMBER, 20).next_to(self.N["PE2"], DOWN, buff=0.45)), rt=0.4)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("P", ["只看外层标签"], PURPLEC), ("PE · VRF", ["每客户一张路由表"], GREENC), ("RD", ["让路由唯一"], TEAL), ("RT", ["决定导入哪个 VRF"], AMBER)],
                   y=0.3, rt=1.4, head_size=30, body_size=22)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("QoS 服务质量", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E13C0, E13C1, E13C2, E13C3, E13C4]
