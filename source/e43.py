from kit import *

EPN = 43
PROTOS = [("静态", GREYC), ("RIP", TEAL), ("OSPF", AMBER), ("IS-IS", PURPLEC), ("BGP", REDC)]


class E43C0(Ep):
    CID, EP, HOOK = "e43c0", EPN, True
    TITLE, SHORT = "对比篇 · 静态、RIP、OSPF 与 BGP 怎么选", "对比 · 路由协议选型"
    BEATS = ["静态路由、RIP、OSPF、IS-IS、BGP，网络工程师手上有一整套路由工具。可面对一张具体的网络，到底该用哪个？",
             "选路由协议，看的不是哪个更高级，而是四个问题：网络有多大？变化多不多？跨不跨组织？需要多精细的控制？",
             "这一集先横向对比几种协议，再看几个典型场景，最后总结一张选型表。"]

    def b0(self):
        g = VGroup(*[tag(p, c, 30) for p, c in PROTOS]).arrange(RIGHT, buff=0.45).move_to(P(0, 1.0))
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.2), rt=1.2)
        self.big("用哪个？", WHITEC, 50, (0, -0.4))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("规模", ["多少台设备"], TEAL), ("变化", ["拓扑是否常变"], AMBER), ("边界", ["跨不跨组织"], PURPLEC), ("控制", ["要多精细"], REDC)], y=0.5, rt=1.4, head_size=32, body_size=22)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("横向对比", "五种方式", TEAL), ("典型场景", "四个案例", AMBER), ("选型表", "一张总结", GREENC)], y=0.5, rt=1.1, head_size=32)
        self.hold()


class E43C1(Ep):
    CID, EP, TITLE = "e43c1", EPN, "第一节 · 横向对比"
    BEATS = ["静态路由：手工配置，不占带宽和 CPU，行为完全可控；但网络一变就要人工修改，只适合小网络或者出口默认路由。",
             "RIP：距离矢量协议，按跳数选路，最多 15 跳，收敛慢，容易出现环路问题。现在基本只在教学和一些老旧小网络里出现。",
             "OSPF 和 IS-IS：链路状态协议，每台路由器都掌握完整拓扑，按带宽算开销，收敛快、规模大，是企业和运营商内部网络的主力。",
             "BGP：路径矢量协议，不追求最快的路，而是靠丰富的属性做策略控制；收敛慢，但能承载几十万条路由，是自治系统之间唯一的选择。"]

    def b0(self):
        self.kp("静态路由", ["手工配置 · 零开销 · 完全可控", "网络变化 → 人工修改", "适合：小网络 · 出口默认路由 · 浮动备份"], GREYC)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("RIP", ["距离矢量 · 按跳数选路", "最大 15 跳 · 收敛慢 · 易环路", "现在：教学 · 老旧小网络"], TEAL)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.vs("OSPF", ["链路状态 · 完整拓扑", "按带宽算开销", "企业 · 数据中心"], "IS-IS", ["链路状态 · 完整拓扑", "TLV 扩展灵活", "运营商骨干"], lc=AMBER, rc=PURPLEC, y=0.6)
        self.say("收敛快 · 规模大 · 内部网络主力", (0, -1.5), GREENC, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.kp("BGP", ["路径矢量 · 不求最快，求可控", "丰富属性：Local Pref · AS_PATH · MED · Community", "承载几十万条路由 · AS 之间唯一选择"], REDC)
        self.hold()


class E43C2(Ep):
    CID, EP, TITLE = "e43c2", EPN, "第二节 · 典型场景"
    BEATS = ["场景一：只有几台路由器的小公司或分支机构。静态路由加一条默认路由就够了，简单可靠，出问题也一眼能看明白。",
             "场景二：几十到几百台设备的企业园区或数据中心。用 OSPF，单区域起步，规模大了再分区域；核心与出口之间配默认路由。",
             "场景三：多出口，同时接两家运营商，或者自己有公网地址段。出口和运营商之间跑 BGP，用属性控制进出流量走哪条线路。",
             "场景四：大型数据中心的 Spine-Leaf 架构。现在流行直接用 eBGP 当 IGP，每台设备一个 AS，配置统一，故障域小，扩展方便。"]

    def b0(self):
        self.build({"P": ("pc", None, (-5.0, 0.3), TEAL, 0.6), "R": ("router", "分支路由器", (-2.6, 0.3), AMBER, 0.8), "I": ("cloud", "ISP", (0, 0.3), GREYC, 0.8)},
                   [("P", "R"), ("R", "I")], rt=0.6)
        self.kp("静态 + 默认路由", ["几台路由器 · 拓扑固定", "ip route-static 0.0.0.0 0 …", "简单 · 一眼看明白"], GREYC, pos=(3.8, 0.4), w=5.6, size=21)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        nodes = {"C1": ("l3", None, (-4.2, 1.6), AMBER, 0.7), "C2": ("l3", None, (-2.0, 1.6), AMBER, 0.7)}
        nodes |= {f"a{k}": ("switch", None, (-5.4 + k * 1.2, 0.0), BLUEC, 0.55) for k in range(4)}
        self.build(nodes, [("C1", "C2")] + [(c, f"a{k}") for k in range(4) for c in ("C1", "C2")], rt=0.8)
        self.say("OSPF Area 0", (-3.1, -0.8), AMBER, 22, True)
        self.kp("企业园区 / 数据中心 → OSPF", ["几十到几百台设备", "单区域起步 · 规模大再分区", "出口：默认路由引入"], AMBER, pos=(3.4, 0.4), w=6.2, size=21)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"E": ("router", "出口", (-3.4, 0.3), AMBER, 0.85), "T": ("cloud", "电信", (-5.6, 1.8), REDC, 0.7), "U": ("cloud", "联通", (-1.2, 1.8), BLUEC, 0.7)},
                   [("E", "T", REDC), ("E", "U", BLUEC)], rt=0.6)
        self.say("eBGP × 2", (-3.4, -0.6), REDC, 22, True)
        self.kp("多出口 → BGP", ["双运营商 / 自有公网地址段", "Local Pref 控制出流量", "AS_PATH 预置 / MED 影响入流量"], REDC, pos=(3.4, 0.4), w=6.2, size=21)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        sp = {f"s{k}": ("l3", None, (-4.4 + k * 2.4, 1.7), PURPLEC, 0.6) for k in range(2)}
        lf = {f"l{k}": ("switch", f"AS 6510{k}", (-5.6 + k * 1.6, -0.2), BLUEC, 0.55) for k in range(4)}
        self.build(sp | lf, [(f"s{a}", f"l{b}") for a in range(2) for b in range(4)], rt=0.9)
        self.add(*[T(f"Spine · AS 6500{k}", 17, PURPLEC).next_to(self.N[f"s{k}"], UP, buff=0.1) for k in range(2)])
        self.kp("Spine-Leaf → eBGP", ["每台设备一个私有 AS", "配置统一 · 故障域小", "RFC 7938：BGP 作为数据中心 IGP"], PURPLEC, pos=(3.6, 0.4), w=5.8, size=21)
        self.hold()


class E43C3(Ep):
    CID, EP, TITLE = "e43c3", EPN, "第三节 · 组合使用"
    BEATS = ["现实中很少只用一种协议。典型的企业网：内部跑 OSPF，出口跑 BGP，分支用静态路由，三者通过路由引入连起来。",
             "组合时有三个原则。第一，IGP 只承载内部路由，不要把互联网几十万条路由引入 OSPF，否则设备会被撑爆。",
             "第二，向下游只发需要的路由：出口向内部通常只引入一条默认路由，分支向总部只宣告自己的网段。",
             "第三，双向引入一定要用路由标记和策略过滤，防止路由回灌和环路，这就是第八集讲过的路由策略的用武之地。"]

    def b0(self):
        self.build({"B": ("router", "分支 · 静态", (-5.2, 0.4), GREYC, 0.75), "C": ("l3", "总部核心 · OSPF", (-1.4, 0.4), AMBER, 0.8),
                    "E": ("router", "出口 · BGP", (2.4, 0.4), REDC, 0.8), "I": ("cloud", "Internet", (5.4, 0.4), GREYC, 0.8)},
                   [("B", "C", GREYC), ("C", "E", AMBER), ("E", "I", REDC)], rt=0.9)
        self.M["j"] = self.say("路由引入把三者连起来", (0, -1.4), GREENC, 26, True)
        self.hold()

    def b1(self):
        self.go(["I", "E"], REDC, rt=0.6, text="几十万条", s=1.0)
        self.run(FadeIn(Cross(scale_factor=0.2, stroke_color=REDC).move_to((self.c("C") + self.c("E")) / 2)), rt=0.3)
        self.mark("C", "IGP 只装内部路由", AMBER, UP, 20, buff=0.4)
        self.hold()

    def b2(self):
        self.run(FadeOut(self.M["j"]), rt=0.2)
        self.go(["E", "C"], GREENC, rt=0.6, text="0.0.0.0/0", s=1.0)
        self.go(["B", "C"], TEAL, rt=0.6, text="10.8.0.0/16", s=1.1)
        self.say("向下游只发需要的", (0, -1.4), GREENC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.kp("双向引入", ["引入时打 tag：apply tag 100", "反方向过滤：if-match tag 100 → deny", "→ 第 8 集：路由策略"], PURPLEC)
        self.hold()


class E43C4(Ep):
    CID, EP, TITLE = "e43c4", EPN, "第四节 · 选型表与小结"
    BEATS = ["把选型浓缩成一张表：小网络和出口，用静态；企业内部，用 OSPF；运营商和超大规模，用 IS-IS；跨组织和多出口，用 BGP；RIP 只在老网络里维护。",
             "记住一句话：IGP 负责找最快的路，BGP 负责决定走谁的路。",
             "小结：先问规模、变化、边界和控制，再选协议；组合使用时，控制好引入的范围和方向。",
             "下一集，也是对比篇最后一集：GRE、IPsec、MPLS VPN 与 SD-WAN。"]

    def b0(self):
        self.table("选型表", ["场景", "推荐", "原因"], [["小网络 · 出口", "静态", "简单可控"], ["企业园区 / 数据中心", "OSPF", "熟悉 · 收敛快"], ["运营商 · 超大规模", "IS-IS", "规模 · 扩展"],
                                                 ["多出口 · 跨组织 · Spine-Leaf", "BGP", "策略控制"], ["老旧网络", "RIP", "仅维护"]], (0, 0.5), GREENC, 21, [4.4, 1.8, 3.2], rt=1.4, rowh=0.5)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.vs("IGP", ["找最快的路"], "BGP", ["决定走谁的路"], lc=AMBER, rc=REDC, y=0.6, size=30)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("先问", ["规模 · 变化", "边界 · 控制"], TEAL), ("再选", ["协议"], AMBER), ("组合", ["控制引入范围和方向"], GREENC)], y=0.5, rt=1.2, body_size=22)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.say("下一集 · 对比篇最终回", (0, 1.8), GREYC, 30)
        self.big("GRE · IPsec · MPLS VPN · SD-WAN", WHITEC, 52, (0, 0.5))
        self.hold()


CHAPTERS = [E43C0, E43C1, E43C2, E43C3, E43C4]
