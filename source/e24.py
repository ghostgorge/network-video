from kit import *

EPN = 24


def chain(self, n=5, y=0.6, labels=None, x0=-5.2, dx=2.6):
    nodes = {f"r{k}": ("router", (labels[k] if labels else f"R{k + 1}"), (x0 + k * dx, y)) for k in range(n)}
    self.build(nodes, [(f"r{k}", f"r{k + 1}") for k in range(n - 1)], rt=0.8)


class E24C0(Ep):
    CID, EP, HOOK = "e24c0", EPN, True
    TITLE, SHORT = "SR、SRv6 与 SD-WAN", "SR · SRv6 · SD-WAN"
    BEATS = ["第十三集里，MPLS 要靠 LDP 分发标签，做流量工程还得再加 RSVP-TE，协议一层叠一层。",
             "能不能让源头直接在报文里写好路线，中间设备照着走就行？这就是段路由。",
             "这一集：SR-MPLS、SRv6、SD-WAN，以及整个系列的总结。"]

    def b0(self):
        stack = VGroup(*[tag(t, c, 26) for t, c in [("IGP · OSPF / IS-IS", TEAL), ("LDP · 分发标签", AMBER), ("RSVP-TE · 流量工程", PURPLEC), ("BGP · VPN", BLUEC)]]).arrange(DOWN, buff=0.18).move_to(P(0, 0.6))
        self.run(LaggedStart(*[FadeIn(x, shift=DOWN * 0.3) for x in stack], lag_ratio=0.3), rt=1.4)
        self.say("协议越叠越多", (4.4, 0.6), REDC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        chain(self)
        pk = VGroup(packet(AMBER, 1.0, "R3"), packet(PURPLEC, 1.0, "R5"), packet(GREENC, 1.0, "数据")).arrange(RIGHT, buff=0.04).move_to(self.c("r0") + UP * 0.9)
        self.run(FadeIn(pk), FadeIn(T("头端写好路线", 22, AMBER, True).next_to(pk, UP, buff=0.12)), rt=0.5)
        self.run(pk.animate.move_to(self.c("r4") + UP * 0.9), rt=1.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("SR-MPLS", "标签当段", TEAL), ("SRv6", "IPv6 地址当段", GREENC), ("SD-WAN", "企业广域网", AMBER), ("总结", "24 集回顾", PURPLEC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E24C1(Ep):
    CID, EP, TITLE = "e24c1", EPN, "第一节 · 段路由 SR"
    BEATS = ["段路由的思想是源路由：头端把要经过的路径，编成一串段 ID 压进报文；中间节点只看最外层的那个段，照着做就行。",
             "节点段代表一台设备，意思是沿最短路径走到它；邻接段代表一条具体的链路。两者组合，就能精确指定任意路径。",
             "段 ID 由 IS-IS 或 OSPF 的扩展直接通告，不再需要 LDP 和 RSVP-TE。协议少了一大半，路径状态只保存在头端。",
             "SR-MPLS 沿用 MPLS 标签作为段 ID，现有设备升级软件就能支持；再配合 TI-LFA，链路故障可以在 50 毫秒内切到备份路径。"]

    def topo(self):
        nodes = {"A": ("router", "头端 A", (-5.4, 0.4)), "B": ("router", "B · 16002", (-2.6, 1.6)), "C": ("router", "C · 16003", (0.2, 1.6)),
                 "D": ("router", "D · 16004", (-1.2, -0.8)), "E": ("router", "E · 16005", (1.8, -0.8)), "Z": ("router", "尾端 Z", (4.8, 0.4))}
        self.build(nodes, [("A", "B"), ("B", "C"), ("C", "Z"), ("A", "D"), ("D", "E"), ("E", "Z")], rt=0.8)

    def b0(self):
        self.topo()
        st = VGroup(*[tag(t, c, 20) for t, c in [("16003", AMBER), ("16005", PURPLEC), ("数据", GREENC)]]).arrange(DOWN, buff=0.06).move_to(P(-5.4, 2.1))
        self.run(FadeIn(st), rt=0.4)
        self.go(["A", "B", "C"], AMBER, rt=0.9, text="→ C", s=0.8)
        self.go(["C", "Z", "E"], PURPLEC, rt=0.8, text="→ E", s=0.8)
        self.go(["E", "Z"], GREENC, rt=0.5, s=0.8)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.topo()
        self.say("节点段 Node SID：沿最短路径到达该节点", (-2.6, 2.6), AMBER, 22, True)
        self.paint("D", "E", PURPLEC, 7)
        self.say("邻接段 Adj SID：指定 D→E 这条链路", (2.6, -1.9), PURPLEC, 22, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("以前", ["IGP + LDP + RSVP-TE", "每台设备维护隧道状态"], REDC), ("SR", ["IGP 扩展通告 SID", "状态只在头端"], GREENC)], y=0.5, w=5.2, rt=1.1, body_size=22)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.topo()
        self.go(["A", "B", "C", "Z"], TEAL, rt=0.9, s=0.8)
        self.cross("B", "C")
        self.go(["A", "D", "E", "Z"], GREENC, rt=1.0, text="TI-LFA", s=0.9)
        self.say("< 50 ms 切换", (-4.6, -1.4), GREENC, 24, True)
        self.hold()


class E24C2(Ep):
    CID, EP, TITLE = "e24c2", EPN, "第二节 · SRv6"
    BEATS = ["SRv6 更进一步：段 ID 直接就是 IPv6 地址，写在 IPv6 的扩展头 SRH 里，不再需要 MPLS。",
             "每个 SID 128 位，分为定位器和功能两部分：定位器负责把报文路由到那台设备，功能告诉它到了之后做什么，比如查哪张 VPN 路由表。",
             "报文每到达一个段终点，就把下一个 SID 换到目的地址；中间普通的 IPv6 路由器，只需要正常转发。",
             "SRv6 统一了承载：VPN、流量工程、跨域连接，都在一张 IPv6 网络上完成，这也是运营商 IP 网络演进的方向。"]

    def b0(self):
        self.fields([("IPv6 头 · 目的 = 当前 SID", 6, TEAL), ("SRH · SID 列表", 6, GREENC), ("原始报文", 5, GREYC)], pos=(0, 1.2), size=20, unit=0.65)
        self.say("没有 MPLS 标签 · 纯 IPv6", (0, 0.0), GREENC, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.fields([("Locator · 2001:db8:4:: /64", 9, TEAL), ("Function · ::100", 5, AMBER)], pos=(0, 1.3), size=20, unit=0.65)
        self.cards([("Locator", ["可路由的前缀", "找到那台设备"], TEAL), ("Function", ["End · 转发到下一段", "End.DT4 · 查 VPN 表"], AMBER)], y=-0.4, w=4.8, rt=0.9, head_size=26, body_size=21)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        chain(self, 4, 0.2, ["头端", "SID 节点 B", "普通 v6 路由器", "SID 节点 D"], x0=-5.0, dx=3.3)
        da = self.say("DA = B", (-3.4, 1.8), TEAL, 24, True)
        self.go(["r0", "r1"], TEAL, rt=0.7, s=0.8)
        self.run(Transform(da, T("DA = D", 24, AMBER, True).move_to(da)), rt=0.3)
        self.go(["r1", "r2", "r3"], AMBER, rt=1.2, s=0.8)
        self.mark("r2", "只按 DA 转发", GREYC, UP, 18)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("L3VPN / EVPN", ["一张网承载"], TEAL), ("流量工程", ["SRv6 Policy"], AMBER), ("跨域", ["IPv6 可达即可"], PURPLEC)], y=0.6, rt=1.2, body_size=22)
        self.say("IPv6 + SRv6 = 运营商网络的演进方向", (0, -1.3), GREENC, 26, True)
        self.hold()


class E24C3(Ep):
    CID, EP, TITLE = "e24c3", EPN, "第三节 · SD-WAN"
    BEATS = ["企业分支越来越多，业务大量上云，全部走 MPLS 专线，又贵又不灵活。",
             "SD-WAN 把专线、互联网宽带、4G 和 5G 等多条链路统一管理，在上面建立加密的覆盖网络。",
             "核心是按应用选路：控制器实时测量每条链路的时延、丢包和抖动。视频会议走质量最好的，普通上网走便宜的宽带，某条链路变差就自动切换。",
             "新分支开通也很简单：设备寄到现场，插上网线，自动连上控制器下载配置，这叫零接触开局。",
             "SD-WAN 面向企业广域网，SRv6 面向运营商承载网；两者也可以结合，用 SRv6 为企业提供有质量保障的专线切片。"]

    def topo(self):
        self.build({"B": ("router", "分支 CPE", (-4.8, 0.3)), "H": ("router", "总部 / 云", (4.8, 0.3)), "C": ("server", "SD-WAN 控制器", (0, 2.2), GREENC, 0.8)}, rt=0.6)
        ls = VGroup()
        for k, (t, c) in enumerate([("MPLS 专线", PURPLEC), ("Internet 宽带", TEAL), ("5G", AMBER)]):
            y = 0.9 - k * 0.6
            L = Line(P(-4.2, y), P(4.2, y), color=c, stroke_width=4)
            ls.add(VGroup(L, T(t, 18, c, True).next_to(L, UP, buff=0.02).shift(LEFT * 2.6)))
        self.run(LaggedStart(*[Create(x) for x in ls], lag_ratio=0.2), rt=0.8)
        self.lines = ls

    def b0(self):
        self.build({f"b{k}": ("router", None, (-5.0 + k * 2.0, -0.6), AMBER, 0.7) for k in range(5)} | {"H": ("router", "总部", (-1.0, 1.8))},
                   [(f"b{k}", "H", PURPLEC) for k in range(5)], rt=0.8)
        self.build({"S": ("cloud", "SaaS / 公有云", (4.6, 1.8), TEAL, 0.8)}, rt=0.4)
        self.say("专线：贵 · 开通慢 · 上云绕路", (0, -1.8), REDC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.topo()
        lock = VGroup(RoundedRectangle(corner_radius=0.05, width=0.34, height=0.28).set_fill(GREENC, 1).set_stroke(width=0),
                      Arc(radius=0.12, start_angle=0, angle=PI, color=GREENC, stroke_width=5).shift(UP * 0.2)).move_to(P(2.6, 0.9))
        self.run(FadeIn(lock.copy()), FadeIn(lock.copy().move_to(P(2.6, 0.3))), FadeIn(lock.copy().move_to(P(2.6, -0.3))), rt=0.4)
        self.say("统一管理 · 加密 Overlay", (0, -1.4), GREENC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.topo()
        self.go(["C", "B"], GREENC, rt=0.4, text="策略", s=0.8)
        self.go([P(-4.2, 0.9), P(4.2, 0.9)], PURPLEC, rt=0.8, text="视频会议", s=1.0)
        self.go([P(-4.2, 0.3), P(4.2, 0.3)], TEAL, rt=0.8, text="普通上网", s=1.0)
        self.run(self.lines[0][0].animate.set_stroke(REDC, opacity=0.5), FadeIn(T("丢包 5%", 18, REDC, True).move_to(P(0, 1.2))), rt=0.4)
        self.go([P(-4.2, -0.3), P(4.2, -0.3)], AMBER, rt=0.8, text="视频会议 → 5G", s=1.3)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"N": ("router", "新分支设备", (-4.6, 0.4), AMBER), "I": ("cloud", "Internet", (0, 0.4), None, 0.8), "C": ("server", "控制器", (4.6, 0.4), GREENC)},
                   [("N", "I"), ("I", "C")], rt=0.6)
        self.go(["N", "I", "C"], AMBER, rt=0.8, text="我上线了", s=0.9)
        self.go(["C", "I", "N"], GREENC, rt=0.8, text="配置 + 证书", s=1.0)
        self.say("零接触开局 ZTP", (0, -1.3), GREENC, 28, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("SD-WAN", ["企业广域网", "按应用选路"], AMBER), ("SRv6", ["运营商承载网", "可编程路径"], GREENC)], y=0.8, w=4.6, rt=0.9, body_size=22)
        self.big("SRv6 切片 + SD-WAN = 有保障的企业专线", TEAL, 32, (0, -1.0))
        self.hold()


class E24C4(Ep):
    CID, EP, TITLE = "e24c4", EPN, "第四节 · 系列总结"
    BEATS = ["到这里，网络从入门到精通，二十四集全部结束。我们一起回顾一下这条路线。",
             "基础篇：从 VLAN、生成树到 IP 编址，再到静态路由、RIP、OSPF、IS-IS 和 BGP，学会了数据怎么找路。",
             "接着是路由策略、VRRP 与负载均衡、NAT、ACL 和防火墙，让网络可靠、可控、安全。",
             "进阶篇：MPLS VPN、QoS、组播、IPsec、数据中心和自动化；知识补全篇：无线、认证、应用协议、TCP、IPv6 过渡和 SRv6。",
             "学网络最好的方法是动手：用 eNSP 或 GNS3 把每一集的拓扑搭起来，抓包看一看，理解会深得多。",
             "感谢一路陪伴。网络从入门到精通，我们下个系列再见。"]

    def tgrid(self, names, cols, color, y):
        g = VGroup(*[tag(n, color, 20) for n in names]).arrange_in_grid(cols=cols, buff=(0.3, 0.25)).move_to(P(0, y))
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.08), rt=1.4)
        return g

    def b0(self):
        self.big("24", AMBER, 140, (0, 0.9))
        self.say("集 · 全部完结", (0, -0.6), WHITEC, 32, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.say("基础篇 · 数据怎么找路", (0, 2.2), TEAL, 28, True)
        self.tgrid(["01 VLAN", "02 生成树", "03 IP 编址", "04 静态 / RIP", "05 OSPF", "06 IS-IS", "07 BGP"], 4, TEAL, 0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.say("基础篇 · 可靠 · 可控 · 安全", (0, 2.2), AMBER, 28, True)
        self.tgrid(["08 路由策略", "09 VRRP / 负载均衡", "10 NAT / 出口", "11 ACL / 防火墙", "12 综合实战"], 3, AMBER, 0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.say("进阶篇", (-3.4, 2.2), PURPLEC, 26, True)
        g1 = VGroup(*[tag(n, PURPLEC, 18) for n in ["13 MPLS VPN", "14 QoS", "15 组播", "16 IPsec", "17 数据中心", "18 自动化"]]).arrange_in_grid(cols=2, buff=(0.25, 0.2)).move_to(P(-3.4, 0.4))
        self.say("知识补全篇", (3.4, 2.2), GREENC, 26, True)
        g2 = VGroup(*[tag(n, GREENC, 18) for n in ["19 WLAN", "20 802.1X", "21 DHCP/DNS", "22 TCP", "23 IPv6 过渡", "24 SRv6"]]).arrange_in_grid(cols=2, buff=(0.25, 0.2)).move_to(P(3.4, 0.4))
        self.run(LaggedStart(*[FadeIn(x) for x in g1], lag_ratio=0.1), LaggedStart(*[FadeIn(x) for x in g2], lag_ratio=0.1), rt=1.6)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("搭拓扑", ["eNSP / GNS3", "照着每集画"], TEAL), ("抓包", ["Wireshark", "看报文字段"], AMBER), ("排错", ["故意弄坏", "再修好它"], GREENC)], y=0.5, rt=1.3, body_size=22)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.big("网络从入门到精通", WHITEC, 72, (0, 0.9))
        self.say("感谢一路陪伴 · 下个系列再见", (0, -0.5), AMBER, 30, True)
        self.hold()


CHAPTERS = [E24C0, E24C1, E24C2, E24C3, E24C4]
