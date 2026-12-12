from kit import *

EPN = 17


def fabric(self, n_leaf=4, rt=1.2, show_srv=True):
    nodes = {"S1": ("switch", "Spine 1", (-2.0, 1.9), PURPLEC, 0.9), "S2": ("switch", "Spine 2", (2.0, 1.9), PURPLEC, 0.9)}
    xs = np.linspace(-5.0, 5.0, n_leaf)
    links = []
    for k, x in enumerate(xs):
        nodes[f"L{k}"] = ("switch", f"Leaf {k + 1}", (x, 0.0), TEAL, 0.8)
        links += [("S1", f"L{k}"), ("S2", f"L{k}")]
        if show_srv:
            nodes[f"v{k}"] = ("server", None, (x, -1.6), None, 0.55)
            links.append((f"L{k}", f"v{k}"))
    self.build(nodes, links, rt=rt)


class E17C0(Ep):
    CID, EP, HOOK = "e17c0", EPN, True
    TITLE, SHORT = "数据中心网络", "数据中心网络"
    BEATS = ["云计算时代，一个数据中心里有成千上万台服务器，它们之间的流量，远远超过进出数据中心的流量。",
             "传统的三层架构加生成树，已经扛不住了。",
             "这一集：Spine-Leaf 架构、堆叠与 M-LAG、VXLAN，以及 BGP EVPN。"]

    def b0(self):
        g = VGroup(*[i_server(s=0.45).move_to(P(-6 + (k % 12) * 1.08, 1.8 - (k // 12) * 1.1)) for k in range(36)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.02), rt=1.4)
        rng = np.random.default_rng(5)
        for _ in range(2):
            ks = rng.choice(36, 12, replace=False)
            self.go_many([[g[ks[i]].get_center(), g[ks[i + 1]].get_center()] for i in range(0, 12, 2)], AMBER, rt=0.9, s=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"C": ("l3", "核心", (0, 2.0)), "A1": ("switch", "汇聚", (-3, 0.6)), "A2": ("switch", "汇聚", (3, 0.6)),
                    "e1": ("switch", None, (-4.4, -0.8), None, 0.7), "e2": ("switch", None, (-1.6, -0.8), None, 0.7), "e3": ("switch", None, (1.6, -0.8), None, 0.7), "e4": ("switch", None, (4.4, -0.8), None, 0.7)},
                   [("C", "A1"), ("C", "A2"), ("A1", "e1"), ("A1", "e2"), ("A2", "e3"), ("A2", "e4"), ("A1", "e3"), ("A2", "e2")], rt=0.9)
        for a, b in [("A1", "e3"), ("A2", "e2")]:
            self.cross(a, b, rt=0.3)
        self.go(["e1", "A1", "C", "A2", "e4"], REDC, rt=1.2, s=0.8)
        self.say("路径长 · 一半链路被 STP 阻塞", (0, -2.1), REDC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("Spine-Leaf", "两层 · ECMP", PURPLEC), ("堆叠 / M-LAG", "接入冗余", TEAL), ("VXLAN", "大二层 Overlay", AMBER), ("BGP EVPN", "控制平面", GREENC)], y=0.5, rt=1.3, head_size=28)
        self.hold()


class E17C1(Ep):
    CID, EP, TITLE = "e17c1", EPN, "第一节 · 东西向流量与 Spine-Leaf"
    BEATS = ["用户访问数据中心的流量叫南北向；服务器之间互相调用、同步数据，叫东西向，如今占了绝大部分。",
             "传统三层架构里，东西向流量要层层往上绕，路径长；生成树还会阻塞一部分链路。",
             "Spine-Leaf 架构只有两层：每台 Leaf 都连到每台 Spine，服务器接在 Leaf 上。",
             "任意两台服务器之间，都是 Leaf、Spine、Leaf，路径长度一致；多台 Spine 之间做等价多路径，链路全部用上。",
             "Leaf 和 Spine 之间跑三层路由，比如 OSPF 或 BGP，不再需要生成树。容量不够，加 Spine 就行，这叫横向扩展。"]

    def b0(self):
        self.build({"U": ("cloud", "用户", (0, 2.4), None, 0.7), "D": ("l3", "数据中心", (0, 0.9)),
                    "a": ("server", None, (-3.0, -0.8), None, 0.7), "b": ("server", None, (-1.0, -0.8), None, 0.7), "c": ("server", None, (1.0, -0.8), None, 0.7), "d": ("server", None, (3.0, -0.8), None, 0.7)},
                   [("U", "D"), ("D", "a"), ("D", "b"), ("D", "c"), ("D", "d")], rt=0.8)
        self.go(["U", "D", "b"], TEAL, rt=0.8, text="南北向", s=0.8)
        for _ in range(2):
            self.go_many([["a", "D", "c"], ["b", "D", "d"], ["d", "D", "a"]], AMBER, rt=0.8, text="东西向", s=0.7)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"C": ("l3", "核心", (0, 2.0)), "A1": ("switch", "汇聚", (-3, 0.6)), "A2": ("switch", "汇聚", (3, 0.6)),
                    "e1": ("switch", "接入", (-4.4, -0.8), None, 0.7), "e4": ("switch", "接入", (4.4, -0.8), None, 0.7)},
                   [("C", "A1"), ("C", "A2"), ("A1", "e1"), ("A2", "e4"), ("A1", "e4")], rt=0.8)
        self.cross("A1", "e4", rt=0.3)
        self.go(["e1", "A1", "C", "A2", "e4"], REDC, rt=1.2, s=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        fabric(self, rt=1.4)
        self.hold()

    def b3(self):
        self.go_many([["v0", "L0", "S1", "L3", "v3"], ["v0", "L0", "S2", "L3", "v3"]], GREENC, rt=1.4, s=0.75)
        self.M["lsl"] = self.say("Leaf → Spine → Leaf · 两条等价路径同时用", (0, -2.45), GREENC, 22, True)
        self.hold()

    def b4(self):
        self.run(FadeOut(self.M["lsl"]), rt=0.2)
        self.say("Underlay：OSPF / BGP · 无 STP", (0, 2.85), PURPLEC, 22, True)
        n = self.node("S3", "switch", "Spine 3 新增", P(5.5, 1.9), PURPLEC, 0.9)
        ls = [self.link("S3", f"L{k}", PURPLEC, 2) for k in range(4)]
        self.run(FadeIn(n, shift=LEFT), LaggedStart(*[Create(l) for l in ls], lag_ratio=0.15), rt=0.9)
        self.hold()


class E17C2(Ep):
    CID, EP, TITLE = "e17c2", EPN, "第二节 · 堆叠与 M-LAG"
    BEATS = ["服务器通常双上行接到两台 Leaf，既要冗余，又希望两条链路同时工作。",
             "第一种办法是堆叠：把多台交换机虚拟成一台，华为叫 iStack 和 CSS，思科叫 StackWise 和 VSS。只有一个控制平面，管理简单。",
             "缺点是：它们本质上是一台设备，一次软件升级或一个软件故障，可能影响整个堆叠。",
             "第二种是 M-LAG，思科叫 vPC：两台设备仍然独立，各有控制平面，通过 peer-link 同步信息，对服务器呈现为一个链路聚合。",
             "M-LAG 可以一台一台地升级，业务不中断，所以在数据中心越来越常用。"]

    def pair(self):
        self.build({"A": ("switch", "Leaf A", (-2.4, 1.2), TEAL), "B": ("switch", "Leaf B", (2.4, 1.2), TEAL), "V": ("server", "服务器", (0, -1.2))},
                   [("A", "V"), ("B", "V")], rt=0.7)

    def b0(self):
        self.pair()
        self.go_many([["V", "A"], ["V", "B"]], GREENC, rt=1.0, s=0.8)
        self.say("双上行 · 都想用起来", (0, -2.4), GREENC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.pair()
        box = RoundedRectangle(corner_radius=0.3, width=7.4, height=1.4).set_stroke(AMBER, 3).move_to(P(0, 1.2))
        self.run(Create(box), FadeIn(tag("逻辑上 = 1 台 · 1 个控制平面", AMBER, 22).move_to(P(0, 2.35))), rt=0.7)
        self.add(self.link("A", "B", AMBER, 6))
        self.say("华为 iStack / CSS", (4.6, -0.6), AMBER, 22, True)
        self.say("思科 StackWise / VSS", (4.6, -1.2), AMBER, 22, True)
        self.hold()

    def b2(self):
        self.run(Wiggle(self.N["A"]), Wiggle(self.N["B"]), FadeIn(tag("升级 / 故障 → 整体受影响", REDC, 22).move_to(P(0, 0.2))), rt=0.8)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.pair()
        pl = self.link("A", "B", PURPLEC, 6)
        self.run(Create(pl), FadeIn(tag("peer-link", PURPLEC, 20).move_to(P(0, 1.7))), rt=0.5)
        self.add(tag("控制平面 1", TEAL, 18).next_to(self.N["A"], LEFT, buff=0.15), tag("控制平面 2", TEAL, 18).next_to(self.N["B"], RIGHT, buff=0.15))
        el = Ellipse(width=5.4, height=1.0, color=GREENC).move_to(P(0, 0.0))
        self.run(Create(el), FadeIn(T("服务器看到：一个 LAG", 22, GREENC, True).move_to(P(-4.4, -0.9))), rt=0.6)
        self.say("思科 vPC", (4.6, -0.4), GREYC, 22)
        self.hold()

    def b4(self):
        self.run(self.N["A"].animate.set_opacity(0.35), FadeIn(tag("升级中", AMBER, 20).next_to(self.N["A"], UP, buff=0.1)), rt=0.5)
        self.go(["V", "B"], GREENC, rt=0.8, s=0.8)
        self.say("业务不中断", (2.6, -0.6), GREENC, 24, True)
        self.hold()


class E17C3(Ep):
    CID, EP, TITLE = "e17c3", EPN, "第三节 · VXLAN"
    BEATS = ["虚拟机要在不同机柜、甚至不同机房之间迁移，IP 地址还不能变，这需要一个很大的二层网络。",
             "但 VLAN 只有 4094 个，而且大二层意味着大广播域，还有生成树的老问题。",
             "VXLAN 的思路是：底层是稳定的三层 IP 网络，叫 Underlay；在它上面用隧道搭出虚拟的二层网络，叫 Overlay。",
             "它把原始的以太网帧，整个封装进 UDP 报文，目的端口 4789，所以叫 MAC in UDP。",
             "VXLAN 用 24 位的 VNI 标识网段，能有一千六百多万个，远超 VLAN 的 4094。",
             "负责封装和解封装的设备叫 VTEP，通常就是 Leaf。注意封装会多出 50 字节，Underlay 的 MTU 要调大。"]

    def b0(self):
        fabric(self, rt=1.0)
        vm = tag("VM 10.1.1.5", AMBER, 20).next_to(self.N["v0"], DOWN, buff=0.1)
        self.add(vm)
        self.run(vm.animate.next_to(self.N["v3"], DOWN, buff=0.1), rt=1.4)
        self.say("迁移后 IP 不变 → 需要大二层", (0, 2.85), AMBER, 22, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("VLAN ≤ 4094", REDC, 70, (0, 1.0))
        self.say("大二层 = 大广播域 + STP", (0, -0.4), REDC, 28, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        fabric(self, rt=0.8)
        ov = RoundedRectangle(corner_radius=0.3, width=11.6, height=0.9).set_stroke(AMBER, 3).set_fill(AMBER, 0.06).move_to(P(0, -0.85))
        self.run(FadeIn(ov), FadeIn(T("Overlay：虚拟二层 · VXLAN 隧道", 22, AMBER, True).move_to(ov)), rt=0.6)
        self.say("Underlay：三层 IP Fabric", (4.6, 2.85), PURPLEC, 22, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.fields([("外层 MAC", 3, GREYC), ("外层 IP", 3, PURPLEC), ("UDP 4789", 3, BLUEC), ("VXLAN 头 · VNI", 3.5, AMBER), ("原始以太网帧", 6, TEAL)], pos=(0, 1.2), size=19, unit=0.6)
        self.say("MAC in UDP", (0, 0.1), AMBER, 40, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.table(None, ["", "VLAN", "VXLAN"], [["标识长度", "12 位", "24 位 VNI"], ["数量", "4094", "约 1600 万"], ["承载", "二层", "三层 IP 网络上"]], (0, 0.6), AMBER, 26, [2.6, 2.4, 3.4], rt=1.2, rowh=0.65)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        fabric(self, rt=0.8)
        for k in (0, 3):
            self.add(tag("VTEP", AMBER, 18).next_to(self.N[f"L{k}"], LEFT if k == 0 else RIGHT, buff=0.1))
        pk = packet(TEAL, 0.8, "帧").move_to(self.c("v0"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("L0")), rt=0.5)
        self.run(Transform(pk, packet(AMBER, 0.85, "UDP [ 帧 ]").move_to(self.c("L0"))), rt=0.3)
        self.run(MoveAlongPath(pk, poly(self.c("L0"), self.c("S1"), self.c("L3"))), rt=0.9)
        self.run(Transform(pk, packet(TEAL, 0.8, "帧").move_to(self.c("L3"))), rt=0.3)
        self.run(pk.animate.move_to(self.c("v3")), rt=0.4)
        self.remove(pk)
        self.say("+50 字节 → 调大 MTU", (0, 2.85), REDC, 22, True)
        self.hold()


class E17C4(Ep):
    CID, EP, TITLE = "e17c4", EPN, "第四节 · BGP EVPN 与分布式网关"
    BEATS = ["VXLAN 早期靠泛洪来学习 MAC 地址，效率低。现在普遍用 BGP EVPN 作为控制平面。",
             "每台 VTEP 学到本地主机的 MAC 和 IP，就通过 BGP 的 2 类路由通告给其他 VTEP，不用再泛洪学习。",
             "3 类路由用来自动发现同一网段的 VTEP，建立广播类流量的复制列表；5 类路由用来传递 IP 网段路由。",
             "有了 MAC 和 IP 的对应关系，Leaf 还能直接代答 ARP，大大减少广播，这叫 ARP 抑制。",
             "分布式网关：每台 Leaf 上都配置相同的网关 IP 和 MAC，虚拟机迁移到哪，网关就在身边，三层流量在第一跳就完成转发。",
             "小结：Spine-Leaf 打底，M-LAG 保接入，VXLAN 搭大二层，EVPN 做控制平面。",
             "下一集是进阶篇的最后一集：网络运维与自动化。"]

    def b0(self):
        fabric(self, rt=0.8)
        self.flood("v0", REDC, rt=1.2, text="泛洪")
        self.say("BGP EVPN 控制平面 · Spine 常做路由反射器", (0, 2.85), GREENC, 22, True)
        self.hold()

    def b1(self):
        self.go(["L0", "S1"], GREENC, rt=0.6, text="Type 2 · MAC + IP", s=0.75)
        self.go_many([["S1", f"L{k}"] for k in (1, 2, 3)], GREENC, rt=0.8, s=0.7, text="Type 2")
        self.table(None, ["MAC", "IP", "VTEP"], [["00:aa:01", "10.1.1.5", "Leaf 1"]], (5.1, 1.1), GREENC, 18, [1.2, 1.3, 1.0], rt=0.6, rowh=0.34)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["EVPN 路由", "作用"], [["Type 2", "MAC / IP 通告"], ["Type 3", "发现 VTEP · BUM 复制列表"], ["Type 5", "IP 网段路由"]], (0, 0.6), GREENC, 24, [2.6, 5.4], rt=1.2, rowh=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        fabric(self, rt=0.8)
        self.go(["v1", "L1"], AMBER, rt=0.6, text="ARP 谁是 10.1.1.5?", s=0.75)
        self.go(["L1", "v1"], GREENC, rt=0.6, text="代答 00:aa:01", s=0.75)
        self.say("ARP 抑制：广播不出 Leaf", (0, 2.85), GREENC, 22, True)
        self.hold()

    def b4(self):
        for k in range(4):
            self.add(tag("网关 10.1.1.1", TEAL, 16).next_to(self.N[f"L{k}"], DOWN, buff=0.04).shift(UP * 0.0 + RIGHT * 0.9))
        vm = tag("VM", AMBER, 18).next_to(self.N["v0"], LEFT, buff=0.1)
        self.add(vm)
        self.run(vm.animate.next_to(self.N["v2"], LEFT, buff=0.1), rt=1.0)
        self.go(["v2", "L2"], TEAL, rt=0.5, text="第一跳网关", s=0.75)
        self.say("分布式网关：每台 Leaf 都是网关", (0, -2.45), TEAL, 22, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.cards([("Spine-Leaf", ["两层 · ECMP · 横向扩展"], PURPLEC), ("M-LAG", ["跨设备聚合 · 独立升级"], TEAL), ("VXLAN", ["MAC in UDP · VNI 1600 万"], AMBER), ("EVPN", ["Type 2/3/5 · 分布式网关"], GREENC)],
                   y=0.3, rt=1.4, head_size=28, body_size=20)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("运维与自动化", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E17C0, E17C1, E17C2, E17C3, E17C4]
