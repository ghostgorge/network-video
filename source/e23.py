from kit import *

EPN = 23


class E23C0(Ep):
    CID, EP, HOOK = "e23c0", EPN, True
    TITLE, SHORT = "IPv6 路由与过渡技术", "IPv6 路由与过渡"
    BEATS = ["IPv4 地址早已分配殆尽，可网络不可能一夜之间全部换成 IPv6。",
             "未来很多年，两种协议都要共存：IPv6 的路由怎么跑？IPv6 孤岛之间怎么互通？只有 IPv6 的终端，怎么访问 IPv4 网站？",
             "这一集：地址配置回顾、IPv6 路由协议、双栈与隧道，以及 NAT64。"]

    def b0(self):
        self.big("IPv4 · 2³² ≈ 43 亿", REDC, 52, (0, 1.5))
        self.big("IPv6 · 2¹²⁸", GREENC, 60, (0, 0.0))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"A": ("cloud", "IPv6 孤岛", (-4.6, 0.8), GREENC, 0.85), "M": ("cloud", "IPv4 网络", (0, 0.8), BLUEC, 0.95), "B": ("cloud", "IPv6 孤岛", (4.6, 0.8), GREENC, 0.85)},
                   [("A", "M"), ("M", "B")], rt=0.8)
        self.say("？", (-2.3, 1.7), AMBER, 44, True)
        self.say("？", (2.3, 1.7), AMBER, 44, True)
        self.say("IPv6 终端 → IPv4 网站 ？", (0, -1.2), AMBER, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("回顾", "SLAAC · NDP", TEAL), ("路由", "OSPFv3 · BGP4+", AMBER), ("双栈 / 隧道", "6to4 · 6PE", PURPLEC), ("翻译", "NAT64 · DNS64", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E23C1(Ep):
    CID, EP, TITLE = "e23c1", EPN, "第一节 · 地址配置与邻居发现"
    BEATS = ["第三集讲过：IPv6 地址 128 位，前 64 位是前缀，后 64 位是接口标识。每个接口还有一个 FE80 开头的链路本地地址。",
             "IPv6 没有 ARP，由 ICMPv6 的邻居发现协议 NDP 代替：发邻居请求，收邻居通告，解析出对方的 MAC 地址。",
             "路由器周期性发送路由通告 RA，告诉终端前缀和网关。终端可以用 SLAAC 自己生成地址，也可以用 DHCPv6 来分配。",
             "所以在 IPv6 路由里，下一跳通常就是对方的链路本地地址。"]

    def b0(self):
        self.fields([("前缀 64 位 · 2001:db8:1:10", 10, TEAL), ("接口标识 64 位 · ::1a2b:3c4d", 10, AMBER)], pos=(0, 1.4), size=20, unit=0.55)
        self.say("链路本地地址：FE80::/10 · 每个接口自动生成 · 不出本链路", (0, 0.2), PURPLEC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"A": ("pc", "主机 A", (-4.6, 0.4)), "B": ("router", "网关", (4.6, 0.4))}, [("A", "B")], rt=0.5)
        self.go(["A", "B"], AMBER, rt=0.8, text="NS · 谁是 2001:db8:1:10::1？", s=1.8)
        self.go(["B", "A"], GREENC, rt=0.8, text="NA · 我的 MAC 是 …", s=1.6)
        self.say("NDP（ICMPv6）替代 ARP", (0, -1.4), TEAL, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"R": ("router", "路由器", (-4.4, 1.6)), "H": ("pc", "终端", (4.4, 1.6))}, [("R", "H")], rt=0.5)
        self.go(["R", "H"], PURPLEC, rt=0.8, text="RA · 前缀 2001:db8:1:10::/64", s=1.8)
        self.cards([("SLAAC", ["前缀 + 自生成接口标识", "无需服务器"], TEAL), ("DHCPv6", ["服务器分配", "便于审计"], AMBER)], y=-0.5, w=4.6, rt=0.9, head_size=26, body_size=20)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"A": ("router", "R1", (-3.6, 0.6)), "B": ("router", "R2", (3.6, 0.6))}, [("A", "B")], rt=0.5)
        self.mark("B", "FE80::2", PURPLEC, UP, 22)
        self.say("ipv6 route-static 2001:db8:20:: 64 GE0/0/1 FE80::2", (0, -1.0), PURPLEC, 22, True)
        self.hold()


class E23C2(Ep):
    CID, EP, TITLE = "e23c2", EPN, "第二节 · IPv6 路由协议"
    BEATS = ["静态路由照样能配：目的前缀，加上出接口和下一跳。",
             "RIPng 是 RIP 的 IPv6 版本，使用 UDP 521 端口，组播地址 FF02::9。",
             "OSPFv3 为 IPv6 重新设计：基于链路而不是基于网段运行；认证交给 IPv6 的扩展头；新增 8 类和 9 类 LSA 来承载前缀。",
             "IS-IS 天生和 IP 无关，只要增加两个新的 TLV，就能同时承载 IPv4 和 IPv6，这也是运营商偏爱它的原因之一。",
             "BGP 通过多协议扩展支持 IPv6，也叫 BGP4+：IPv6 前缀作为新的地址族，放在 MP_REACH 属性里通告。"]

    def b0(self):
        self.table(None, ["协议", "IPv4", "IPv6"], [["静态", "ip route-static", "ipv6 route-static"], ["RIP", "RIPv2", "RIPng"], ["OSPF", "OSPFv2", "OSPFv3"],
                                               ["IS-IS", "IS-IS", "IS-IS + TLV"], ["BGP", "BGP-4", "MP-BGP / BGP4+"]],
                   (0, 0.6), TEAL, 22, [2.2, 3.4, 3.8], rt=1.4, rowh=0.52)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"A": ("router", "R1", (-4.0, 0.6)), "B": ("router", "R2", (0, 0.6)), "C": ("router", "R3", (4.0, 0.6))}, [("A", "B"), ("B", "C")], rt=0.6)
        self.go_many([["B", "A"], ["B", "C"]], TEAL, rt=0.8, text="FF02::9", s=0.9)
        self.say("RIPng · UDP 521", (0, -1.2), TEAL, 28, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("基于链路", ["一条链路可多前缀", "邻居用 FE80 建立"], TEAL), ("认证", ["交给 IPsec / 认证尾"], AMBER), ("新 LSA", ["8 类 Link-LSA", "9 类 Intra-Area-Prefix"], PURPLEC)],
                   y=0.5, rt=1.3, body_size=21)
        self.say("OSPFv3 · 拓扑与地址分离", (0, -1.4), WHITEC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        g = self.fields([("IS-IS PDU", 4, PURPLEC), ("TLV 135 · IPv4", 4, BLUEC), ("TLV 232 · IPv6 接口地址", 5, GREENC), ("TLV 236 · IPv6 可达", 5, GREENC)], pos=(0, 1.0), size=18, unit=0.6)
        self.say("加 TLV 即可 · 一套协议同时算两种路由", (0, -0.2), GREENC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"A": ("router", "AS 100", (-4.0, 0.8)), "B": ("router", "AS 200", (4.0, 0.8))}, [("A", "B", PURPLEC, 4)], rt=0.5)
        self.go(["A", "B"], PURPLEC, rt=1.0, text="Update · MP_REACH_NLRI · AFI=IPv6", s=2.2)
        self.say("address-family ipv6 unicast · peer … enable", (0, -1.0), PURPLEC, 22, True)
        self.hold()


class E23C3(Ep):
    CID, EP, TITLE = "e23c3", EPN, "第三节 · 双栈与隧道"
    BEATS = ["过渡技术大致分三类：双栈、隧道、翻译。",
             "双栈最简单：设备同时运行 IPv4 和 IPv6，各走各的路。这是目前最主流的方案，代价是每台设备都要维护两套地址和路由。",
             "两个 IPv6 孤岛之间隔着 IPv4 网络，就用隧道：把 IPv6 报文装进 IPv4 报文里穿过去，比如手工隧道、GRE 隧道、6to4。",
             "运营商常用 6PE：核心网保持 IPv4 MPLS 不动，只在边缘 PE 上开启 IPv6，用 MP-BGP 交换 IPv6 路由，靠标签穿越核心。"]

    def b0(self):
        self.cards([("双栈", "两套都跑", TEAL), ("隧道", "v6 装进 v4", AMBER), ("翻译", "v6 ⇄ v4", GREENC)], y=0.5, rt=1.1, head_size=36, body_size=24)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"H": ("pc", "双栈终端", (-5.0, 0.4)), "R": ("router", "双栈路由器", (0, 0.4)), "S4": ("server", "IPv4 站点", (5.0, 1.6), BLUEC, 0.8),
                    "S6": ("server", "IPv6 站点", (5.0, -0.8), GREENC, 0.8)}, [("H", "R"), ("R", "S4"), ("R", "S6")], rt=0.7)
        self.go(["H", "R", "S4"], BLUEC, rt=0.9, text="IPv4", s=0.8)
        self.go(["H", "R", "S6"], GREENC, rt=0.9, text="IPv6", s=0.8)
        self.say("主流 · 但要两套地址", (-2.2, -1.5), AMBER, 22, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("cloud", "IPv6 孤岛", (-5.4, 0.6), GREENC, 0.75), "R1": ("router", "隧道端点", (-2.6, 0.6)), "M": ("cloud", "IPv4 网络", (0.3, 0.6), BLUEC, 0.85),
                    "R2": ("router", "隧道端点", (3.2, 0.6)), "B": ("cloud", "IPv6 孤岛", (5.8, 0.6), GREENC, 0.75)},
                   [("A", "R1"), ("R1", "M"), ("M", "R2"), ("R2", "B")], rt=0.8)
        pk = packet(GREENC, 0.85, "v6").move_to(self.c("A"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("R1")), rt=0.4)
        self.run(Transform(pk, packet(BLUEC, 0.95, "v4 [ v6 ]").move_to(self.c("R1"))), rt=0.3)
        self.run(pk.animate.move_to(self.c("R2")), rt=0.8)
        self.run(Transform(pk, packet(GREENC, 0.85, "v6").move_to(self.c("R2"))), rt=0.3)
        self.run(pk.animate.move_to(self.c("B")), rt=0.4)
        self.run(FadeOut(pk), rt=0.2)
        self.say("手工隧道 · GRE · 6to4（协议号 41）", (0, -1.3), AMBER, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        nodes = {"C1": ("cloud", "IPv6 客户", (-5.6, 0.4), GREENC, 0.7), "P1": ("router", "6PE", (-3.0, 0.4), PURPLEC), "P": ("router", "P · 只懂 IPv4", (0.2, 0.4), GREYC),
                 "P2": ("router", "6PE", (3.4, 0.4), PURPLEC), "C2": ("cloud", "IPv6 客户", (5.9, 0.4), GREENC, 0.7)}
        self.build(nodes, [("C1", "P1"), ("P1", "P", BLUEC, 5), ("P", "P2", BLUEC, 5), ("P2", "C2")], rt=0.8)
        arc = ArcBetweenPoints(self.c("P1") + UP * 0.5, self.c("P2") + UP * 0.5, angle=-PI / 3, color=PURPLEC, stroke_width=3)
        self.run(Create(arc), FadeIn(T("MP-BGP · IPv6 路由 + 标签", 20, PURPLEC, True).next_to(arc, UP, buff=0.05)), rt=0.6)
        self.go(["C1", "P1", "P", "P2", "C2"], GREENC, rt=1.4, text="[标签] v6", s=1.0)
        self.say("核心 IPv4 MPLS 不动", (0.2, -1.3), BLUEC, 24, True)
        self.hold()


class E23C4(Ep):
    CID, EP, TITLE = "e23c4", EPN, "第四节 · NAT64 与小结"
    BEATS = ["终端只有 IPv6，却要访问只有 IPv4 的网站，就需要翻译：NAT64 加 DNS64。",
             "终端查询域名，DNS64 发现只有 A 记录，就把前缀 64:ff9b::/96 和 IPv4 地址拼在一起，合成一个 AAAA 地址返回。",
             "终端把报文发往这个地址，NAT64 网关把 IPv6 报文翻译成 IPv4 发给网站；回程再反向翻译。",
             "企业实际部署，通常是互联网出口和数据中心先做双栈，园区内网逐步推进，对外业务通过负载均衡同时提供 IPv4 和 IPv6 访问。",
             "小结：每种路由协议都有了 IPv6 版本；过渡靠双栈、隧道和翻译三种手段，其中双栈最主流。",
             "下一集，也是知识补全篇的最后一集：SR、SRv6 与 SD-WAN。"]

    def topo(self):
        self.build({"H": ("pc", "纯 IPv6 终端", (-5.2, 0.3), GREENC), "D": ("server", "DNS64", (-1.6, 1.8), AMBER, 0.85), "N": ("router", "NAT64 网关", (0.6, 0.3), PURPLEC),
                    "W": ("server", "IPv4 网站 93.184.216.34", (4.8, 0.3), BLUEC)}, [("H", "D"), ("H", "N"), ("N", "W")], rt=0.8)

    def b0(self):
        self.topo()
        self.M["t"] = self.say("NAT64 + DNS64", (0, -1.4), AMBER, 32, True)
        self.hold()

    def b1(self):
        self.run(FadeOut(self.M["t"]), rt=0.2)
        self.go(["H", "D"], TEAL, rt=0.5, text="AAAA?", s=0.8)
        self.mark("D", "只有 A 记录", GREYC, RIGHT, 18)
        self.go(["D", "H"], AMBER, rt=0.7, text="64:ff9b::5db8:d822", s=1.7)
        self.say("64:ff9b::/96 + 93.184.216.34", (1.2, -1.4), AMBER, 24, True)
        self.hold()

    def b2(self):
        pk = packet(GREENC, 0.9, "IPv6").move_to(self.c("H"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("N")), rt=0.6)
        self.run(Transform(pk, packet(BLUEC, 0.9, "IPv4").move_to(self.c("N"))), rt=0.3)
        self.run(pk.animate.move_to(self.c("W")), rt=0.6)
        self.remove(pk)
        self.go(["W", "N"], BLUEC, rt=0.5, text="IPv4", s=0.8)
        self.go(["N", "H"], GREENC, rt=0.5, text="IPv6", s=0.8)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps = [("① 互联网出口", "双栈 · 申请 IPv6 地址段", TEAL), ("② 数据中心", "服务器 / 负载均衡双栈", AMBER), ("③ 园区内网", "分区域逐步推进", PURPLEC), ("④ 对外业务", "v4 / v6 同时可访问", GREENC)]
        self.cards([(a, b, c) for a, b, c in steps], y=0.5, rt=1.4, head_size=26, body_size=20)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("路由", ["OSPFv3 · IS-IS TLV", "BGP4+"], TEAL), ("双栈", ["最主流"], AMBER), ("隧道", ["6to4 · 6PE"], PURPLEC), ("翻译", ["NAT64 + DNS64"], GREENC)],
                   y=0.3, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集 · 知识补全篇最终回", (0, 1.8), GREYC, 30)
        self.big("SR · SRv6 · SD-WAN", WHITEC, 66, (0, 0.5))
        self.hold()


CHAPTERS = [E23C0, E23C1, E23C2, E23C3, E23C4]
