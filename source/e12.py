from kit import *

EPN = 12
FULL = {"T": ("cloud", "电信", (-2.6, 2.75), TEAL, 0.6), "U": ("cloud", "联通", (2.6, 2.75), AMBER, 0.6),
        "FW": ("fw", "出口防火墙", (0, 1.45), None, 0.8), "DMZ": ("server", "DMZ Web", (4.7, 1.45), None, 0.7),
        "C1": ("l3", "核心 1", (-2.4, 0.15), None, 0.9), "C2": ("l3", "核心 2", (2.4, 0.15), None, 0.9),
        "A1": ("switch", "接入 1", (-3.6, -1.15), None, 0.75), "A2": ("switch", "接入 2", (3.6, -1.15), None, 0.75),
        "P1": ("pc", "VLAN 10", (-4.8, -2.15), TEAL, 0.55), "P2": ("pc", "VLAN 20", (-2.4, -2.15), AMBER, 0.55),
        "P3": ("pc", "VLAN 10", (2.4, -2.15), TEAL, 0.55), "P4": ("pc", "VLAN 20", (4.8, -2.15), AMBER, 0.55)}
FULL_L = [("T", "FW", TEAL), ("U", "FW", AMBER), ("FW", "DMZ"), ("FW", "C1"), ("FW", "C2"), ("C1", "C2", PURPLEC, 6),
          ("C1", "A1"), ("C1", "A2"), ("C2", "A1"), ("C2", "A2"), ("A1", "P1", TEAL), ("A1", "P2", AMBER), ("A2", "P3", TEAL), ("A2", "P4", AMBER)]


def full(self, keys=None, rt=1.2):
    keys = keys or list(FULL)
    nodes = {k: v for k, v in FULL.items() if k in keys}
    links = [l for l in FULL_L if l[0] in keys and l[1] in keys]
    self.build(nodes, links, rt=rt)


class E12C0(Ep):
    CID, EP, HOOK = "e12c0", EPN, True
    TITLE, SHORT = "综合实战：搭一张完整的企业网", "综合实战"
    BEATS = ["十一集下来，VLAN、生成树、路由协议、NAT、安全，一个个概念都讲过了。",
             "但在真实的网络里，它们是同时工作、互相配合的。",
             "这最后一集，我们从零搭一张中型企业网，再跟着一个数据包，走完全程。"]

    def b0(self):
        words = ["VLAN", "STP/MSTP", "IPv6", "RIP", "OSPF", "IS-IS", "BGP", "路由策略", "VRRP", "NAT", "ACL", "防火墙"]
        cols = [TEAL, AMBER, PURPLEC, GREENC, BLUEC, PINKC]
        g = VGroup(*[tag(w, cols[k % 6], 24) for k, w in enumerate(words)])
        g.arrange_in_grid(rows=3, cols=4, buff=(0.5, 0.45)).move_to(P(0, 0.4))
        self.run(LaggedStart(*[FadeIn(x, scale=0.6) for x in g], lag_ratio=0.08), rt=1.8)
        self.M["g"] = g
        self.hold()

    def b1(self):
        g = self.M["g"]
        self.run(*[x.animate.scale(0.6).move_to(P(np.cos(k * TAU / 12) * 4.2, np.sin(k * TAU / 12) * 2.2 + 0.3)) for k, x in enumerate(g)], rt=1.0)
        ls = VGroup(*[Line(g[i].get_center(), g[j].get_center(), stroke_width=1.5, color=GREYC, stroke_opacity=0.5).set_z_index(-1)
                      for i in range(12) for j in range(i + 1, 12) if (j - i) in (1, 4, 5)])
        self.run(Create(ls), rt=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        full(self, rt=2.0)
        self.hold()


class E12C1(Ep):
    CID, EP, TITLE = "e12c1", EPN, "第一节 · 分层架构与 VLAN"
    BEATS = ["园区网通常分三层：接入层连接终端，汇聚层汇总流量、执行策略，核心层负责高速转发。中小规模的网络，常把汇聚和核心合并。",
             "接入交换机下划分 VLAN：比如 VLAN 10 办公，VLAN 20 研发，VLAN 30 访客，每个 VLAN 对应一个子网。",
             "接入到核心的上行链路配置成 Trunk，只放行需要的 VLAN。",
             "地址规划要整齐：办公用 10.1.10.0，研发用 10.1.20.0，掩码都是 24 位，方便后面做路由汇总和 ACL。"]

    def b0(self):
        full(self, ["C1", "C2", "A1", "A2", "P1", "P2", "P3", "P4", "FW"], rt=1.2)
        for y, t, c in [(1.45, "出口", REDC), (0.15, "核心 / 汇聚", PURPLEC), (-1.15, "接入", BLUEC)]:
            self.add(T(t, 22, c, True).move_to(P(-6.2, y)))
        self.hold()

    def b1(self):
        t = self.table(None, ["VLAN", "用途", "网段"], [["10", "办公", "10.1.10.0/24"], ["20", "研发", "10.1.20.0/24"], ["30", "访客", "10.1.30.0/24"]],
                       (4.6, 1.75), TEAL, 18, [1.0, 1.2, 2.2], rt=0.9, rowh=0.3)
        self.hold()

    def b2(self):
        anims = [self.e(a, b).animate.set_stroke(PURPLEC, 5) for a, b in [("C1", "A1"), ("C1", "A2"), ("C2", "A1"), ("C2", "A2")]]
        self.run(*anims, rt=0.6)
        self.add(tag("Trunk · 允许 10 20 30", PURPLEC, 18).move_to(P(0, -0.85)))
        self.go_many([["P1", "A1", "C1"], ["P4", "A2", "C2"]], TEAL, rt=1.0, text="带标签", s=0.7)
        self.hold()

    def b3(self):
        self.say("10.1.0.0/16 汇总 → 一条路由搞定", (-3.6, 2.4), GREENC, 22, True)
        self.hold()


class E12C2(Ep):
    CID, EP, TITLE = "e12c2", EPN, "第二节 · 二层可靠：MSTP、VRRP 与 Eth-Trunk"
    BEATS = ["两台核心交换机之间用 Eth-Trunk 捆绑多条链路，既加带宽，又防单链路故障。",
             "每台接入交换机双上行到两台核心，形成了环路，由 MSTP 来破环。",
             "VLAN 10 映射到实例 1，根桥是核心 1；VLAN 20 映射到实例 2，根桥是核心 2。",
             "同时配置 VRRP：VLAN 10 的网关 Master 在核心 1，VLAN 20 的在核心 2，和 MSTP 根桥一一对齐。",
             "这样，任意一台核心、任意一条上行断掉，业务都能自动切换。"]

    def b0(self):
        full(self, ["C1", "C2", "A1", "A2", "P1", "P2", "P3", "P4"], rt=1.0)
        self.add(Ellipse(width=0.9, height=0.9, color=WHITEC).move_to(P(0, 0.15)), tag("Eth-Trunk", PURPLEC, 20).move_to(P(0, 0.85)))
        self.go_many([["C1", "C2"], ["C2", "C1"]], PURPLEC, rt=0.9, s=0.7)
        self.hold()

    def b1(self):
        for a, b in [("A1", "C1"), ("A1", "C2"), ("A2", "C1"), ("A2", "C2")]:
            self.paint(a, b, REDC, 4, rt=0.2)
        self.M["loop"] = self.say("环路！", (0, -0.5), REDC, 26, True)
        self.hold()

    def b2(self):
        self.run(*[self.e(a, b).animate.set_stroke(GREYC, 3) for a, b in [("A1", "C1"), ("A1", "C2"), ("A2", "C1"), ("A2", "C2")]], FadeOut(self.M["loop"]), rt=0.3)
        o = 0.1
        t1 = VGroup(*[Line(self.c(a) + LEFT * o, self.c("C1") + LEFT * o, color=TEAL, stroke_width=5).set_z_index(-1) for a in ("A1", "A2")])
        t2 = VGroup(*[Line(self.c(a) + RIGHT * o, self.c("C2") + RIGHT * o, color=AMBER, stroke_width=5).set_z_index(-1) for a in ("A1", "A2")])
        self.run(Create(t1), FadeIn(tag("实例 1 根 · VLAN 10", TEAL, 18).next_to(self.N["C1"], UP, buff=0.1)), rt=0.7)
        self.run(Create(t2), FadeIn(tag("实例 2 根 · VLAN 20", AMBER, 18).next_to(self.N["C2"], UP, buff=0.1)), rt=0.7)
        self.hold()

    def b3(self):
        self.add(tag("VRRP 1 Master", TEAL, 18).next_to(self.N["C1"], LEFT, buff=0.15), tag("VRRP 2 Master", AMBER, 18).next_to(self.N["C2"], RIGHT, buff=0.15))
        self.go_many([["P1", "A1", "C1"], ["P3", "A2", "C1"]], TEAL, rt=0.9, s=0.7)
        self.go_many([["P2", "A1", "C2"], ["P4", "A2", "C2"]], AMBER, rt=0.9, s=0.7)
        self.hold()

    def b4(self):
        self.run(Create(Cross(self.N["C1"], stroke_color=REDC, stroke_width=7)), self.N["C1"].animate.set_opacity(0.35), rt=0.5)
        self.go_many([["P1", "A1", "C2"], ["P3", "A2", "C2"]], GREENC, rt=1.0, s=0.7)
        self.say("核心 1 故障 → 核心 2 接管 VLAN 10", (0, 2.5), GREENC, 24, True)
        self.hold()


class E12C3(Ep):
    CID, EP, TITLE = "e12c3", EPN, "第三节 · 三层互通：OSPF"
    BEATS = ["核心交换机和出口防火墙之间运行 OSPF。规模不大时，全部放在 Area 0 就可以。",
             "各个业务网段宣告进 OSPF，核心上还可以做路由汇总，减少路由条目。",
             "出口设备在 OSPF 里下发一条默认路由，内网所有访问外网的流量，都沿着它走向出口。",
             "链路故障时，OSPF 会自动重新计算路径；再配合 BFD，故障检测可以做到毫秒级。"]

    def b0(self):
        full(self, ["FW", "C1", "C2", "A1", "A2"], rt=1.0)
        area = Ellipse(width=7.4, height=2.8, color=AMBER).move_to(P(0, 0.8))
        self.run(Create(area), FadeIn(T("OSPF Area 0", 22, AMBER, True).move_to(P(4.6, 1.9))), rt=0.7)
        self.flood("FW", AMBER, rt=1.0, allowed={"FW", "C1", "C2"}, text="LSA")
        self.hold()

    def b1(self):
        self.go_many([["C1", "FW"], ["C2", "FW"]], TEAL, rt=0.9, text="10.1.0.0/16", s=0.75)
        self.hold()

    def b2(self):
        self.go_many([["FW", "C1", "A1"], ["FW", "C2", "A2"]], GREENC, rt=1.2, text="0.0.0.0/0", s=0.75)
        self.say("default-route-advertise", (0, 2.6), GREENC, 22, True)
        self.hold()

    def b3(self):
        self.cross("FW", "C1", rt=0.4)
        self.go(["A1", "C1", "C2", "FW"], GREENC, rt=1.2, s=0.8)
        self.say("OSPF 重算 · BFD 毫秒级检测", (0, -2.4), GREENC, 22, True)
        self.hold()


class E12C4(Ep):
    CID, EP, TITLE = "e12c4", EPN, "第四节 · 出口与安全"
    BEATS = ["出口防火墙划分安全区域：内网是 Trust，互联网是 Untrust，对外服务器放在 DMZ。",
             "安全策略只放行必要的流量，状态检测自动放行回程。",
             "出口同时接入电信和联通，按运营商地址库选路，各自做 NAPT。",
             "DMZ 里的 Web 服务器，用 NAT Server 映射到公网地址，对外提供服务。",
             "接入层开启 DHCP Snooping、IPSG 和 DAI；访客 VLAN 再用 ACL 禁止访问内部网段。",
             "最后，整张网络开启 IPv6 双栈，为未来做好准备。"]

    def b0(self):
        full(self, rt=1.2)
        self.add(tag("Untrust", REDC, 18).move_to(P(0, 2.75)), tag("DMZ", AMBER, 18).move_to(P(4.7, 2.2)), tag("Trust", GREENC, 18).move_to(P(-1.2, 0.85)))
        self.hold()

    def b1(self):
        self.go(["P2", "A1", "C2", "FW", "U"], GREENC, rt=1.2, s=0.75)
        pk = packet(REDC, 0.75).move_to(self.c("T"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("FW") + UP * 0.4), rt=0.5)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), rt=0.3)
        self.remove(pk)
        self.hold()

    def b2(self):
        self.mark("T", "电信地址 → 电信口 NAPT", TEAL, LEFT, 16, buff=0.1)
        self.mark("U", "联通地址 → 联通口 NAPT", AMBER, RIGHT, 16, buff=0.1)
        self.hold()

    def b3(self):
        self.go(["U", "FW", "DMZ"], PINKC, rt=1.1, text="公网:80 → Web", s=0.75)
        self.hold()

    def b4(self):
        self.add(tag("Snooping · IPSG · DAI", GREENC, 16).move_to(P(-5.6, -0.4)))
        self.mark("A2", "访客 ACL", REDC, RIGHT, 16, buff=0.1)
        self.hold()

    def b5(self):
        self.say("IPv4 + IPv6 双栈", (0, -0.6), PURPLEC, 26, True)
        self.hold()


class E12C5(Ep):
    CID, EP, TITLE = "e12c5", EPN, "第五节 · 一个数据包的旅程"
    BEATS = ["现在，研发部的一台电脑要访问一个外部网站。我们跟着它走一遍。",
             "第一步，通过 DHCP 拿到地址和网关，再由 DNS 把域名解析成 IP 地址。",
             "第二步，目标不在本网段，电脑用 ARP 找到网关的虚拟 MAC；数据帧在接入交换机被打上 VLAN 20 的标签，沿着 MSTP 实例 2 的树，送到核心 2。",
             "第三步，核心 2 作为 VRRP Master 收下报文，查 OSPF 学到的默认路由，交给出口防火墙。",
             "第四步，防火墙匹配安全策略放行，建立会话；按地址库选择联通出口，做 NAPT 转换。",
             "第五步，报文进入运营商网络，在 BGP 的指引下，穿过一个个自治系统，到达网站。",
             "回程报文命中会话表和 NAT 表，原路返回。整个过程，往往只要几十毫秒。",
             "从 VLAN 到 BGP，从 NAT 到防火墙，这就是一张网络的全貌。感谢一路陪伴，《网络从入门到精通》系列到此完结。"]

    def step(self, txt):
        t = tag(txt, AMBER, 20).move_to(P(-5.3, 1.6))
        if "st" in self.M:
            self.run(Transform(self.M["st"], t), rt=0.3)
        else:
            self.M["st"] = t
            self.run(FadeIn(t), rt=0.3)

    def b0(self):
        full(self, rt=1.2)
        self.run(Indicate(self.N["P2"], color=AMBER, scale_factor=1.4), rt=0.6)
        self.hold()

    def b1(self):
        self.step("① DHCP · DNS")
        self.go(["P2", "A1", "C2"], TEAL, rt=0.6, text="DHCP", s=0.7)
        self.go(["C2", "A1", "P2"], TEAL, rt=0.6, text="10.1.20.15", s=0.7)
        self.go(["P2", "A1", "C2", "FW"], PURPLEC, rt=0.6, text="DNS", s=0.7)
        self.go(["FW", "C2", "A1", "P2"], PURPLEC, rt=0.6, text="93.184.215.14", s=0.7)
        self.hold()

    def b2(self):
        self.step("② ARP · VLAN 20 · MSTP")
        self.go(["P2", "A1"], AMBER, rt=0.6, text="ARP 网关?", s=0.7)
        self.go(["A1", "C2"], AMBER, rt=1.0, text="VLAN 20", s=0.8)
        self.hold()

    def b3(self):
        self.step("③ VRRP · OSPF 默认路由")
        self.run(Flash(self.c("C2"), color=AMBER, flash_radius=0.7), rt=0.4)
        self.go(["C2", "FW"], GREENC, rt=0.9, text="0.0.0.0/0", s=0.8)
        self.hold()

    def b4(self):
        self.step("④ 安全策略 · 会话 · NAPT")
        self.run(Flash(self.c("FW"), color=REDC, flash_radius=0.7), rt=0.4)
        self.go(["FW", "U"], AMBER, rt=1.0, text="源 → 联通公网地址", s=0.8)
        self.hold()

    def b5(self):
        self.step("⑤ BGP · 跨越 AS")
        self.wipe(0.3)
        for k, (x, n, c) in enumerate([(-5.0, "AS 4837", AMBER), (-1.7, "AS xxx", PURPLEC), (1.7, "AS yyy", BLUEC), (5.0, "网站 AS", GREENC)]):
            e = Ellipse(width=2.8, height=1.8, color=c).set_fill(c, 0.06).move_to(P(x, 0.5))
            self.add(e, T(n, 22, c, True).next_to(e, UP, buff=0.05))
            self.node(f"a{k}", "router" if k < 3 else "server", None, P(x, 0.5), None, 0.8)
            self.add(self.N[f"a{k}"])
        for k in range(3):
            self.add(self.link(f"a{k}", f"a{k + 1}", PINKC, 4))
        self.go(["a0", "a1", "a2", "a3"], AMBER, rt=1.6, s=0.85)
        self.hold()

    def b6(self):
        self.go(["a3", "a2", "a1", "a0"], GREENC, rt=1.2, s=0.85, text="回程")
        self.say("命中会话表 + NAT 表 → 原路返回 · 几十毫秒", (0, -1.6), GREENC, 26, True)
        self.hold()

    def b7(self):
        self.wipe(0.3)
        eps = ["VLAN", "生成树", "IP 与 IPv6", "静态/RIP", "OSPF", "IS-IS", "BGP", "路由策略", "VRRP/负载", "NAT/出口", "安全", "综合实战"]
        g = VGroup(*[tag(f"{k + 1:02d} {e}", [TEAL, AMBER, PURPLEC, GREENC][k % 4], 20) for k, e in enumerate(eps)])
        g.arrange_in_grid(rows=3, cols=4, buff=(0.35, 0.3)).move_to(P(0, -0.2))
        self.say("网络从入门到精通 · 全 12 集", (0, 2.2), WHITEC, 40, True)
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.08), rt=2.0)
        self.hold()


CHAPTERS = [E12C0, E12C1, E12C2, E12C3, E12C4, E12C5]
