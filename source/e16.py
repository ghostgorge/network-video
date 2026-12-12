from kit import *

EPN = 16


def sites(self, labels=("分支内网", "总部内网")):
    self.build({"L": ("cloud", labels[0], (-5.6, 0.3), TEAL, 0.75), "A": ("router", "分支出口 1.1.1.1", (-2.8, 0.3)),
                "I": ("cloud", "Internet", (0.2, 0.3), None, 0.9), "B": ("router", "总部出口 2.2.2.2", (3.2, 0.3)),
                "R": ("cloud", labels[1], (5.9, 0.3), AMBER, 0.75)},
               [("L", "A"), ("A", "I"), ("I", "B"), ("B", "R")], rt=1.0)


class E16C0(Ep):
    CID, EP, HOOK = "e16c0", EPN, True
    TITLE, SHORT = "VPN：GRE 与 IPsec", "GRE 与 IPsec VPN"
    BEATS = ["分支机构要连回总部。专线又贵、开通又慢，能不能直接走便宜的互联网？",
             "问题是互联网不可信：数据可能被偷看、被篡改，私网地址也根本过不去。",
             "这一集：用 GRE 打隧道，用 IPsec 加密，再看看远程办公常用的 SSL VPN。"]

    def b0(self):
        sites(self)
        self.go(["L", "A", "I", "B", "R"], TEAL, rt=1.6)
        self.hold()

    def b1(self):
        self.build({"X": ("pc", "窃听者", (0.2, -1.8), REDC, 0.7)}, [("X", "I", REDC)], rt=0.4)
        self.go(["I", "X"], REDC, rt=0.7, text="偷看 / 篡改", s=0.8)
        pk = packet(TEAL, 0.85, "目的 10.1.1.5").move_to(self.c("A"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("I")), rt=0.6)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), FadeIn(tag("私网地址不能上公网", REDC, 20).move_to(P(0.2, 1.7))), rt=0.5)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("GRE", "打隧道", TEAL), ("IPsec", "加密 · 认证", AMBER), ("IKE", "自动协商密钥", PURPLEC), ("SSL VPN", "远程办公", GREENC)], y=0.5, rt=1.3, head_size=32)
        self.hold()


class E16C1(Ep):
    CID, EP, TITLE = "e16c1", EPN, "第一节 · 隧道与 GRE"
    BEATS = ["VPN 的核心思想是隧道：把私网报文整个装进一个新的公网报文里，穿过互联网，到了对端再拆出来。",
             "GRE，通用路由封装，是最简单的隧道协议：在原始报文外面加一个 GRE 头，再加一个新的 IP 头，协议号是 47。",
             "两端各建一个 Tunnel 接口，指定源和目的公网地址，两个私网之间，就像有了一根虚拟的直连线。",
             "GRE 能承载组播，所以 OSPF 这类路由协议，可以直接跑在隧道上。",
             "但 GRE 不加密，也不做认证，数据在互联网上仍然是明文。"]

    def b0(self):
        sites(self)
        tube = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=6.4, height=0.5).set_stroke(AMBER, 3).move_to(P(0.2, 0.3)), num_dashes=50).set_z_index(5)
        self.run(Create(tube), FadeIn(T("隧道", 24, AMBER, True).move_to(P(0.2, 1.3))), rt=0.6)
        pk = packet(TEAL, 0.8, "私网").move_to(self.c("A")).set_z_index(6)
        self.add(pk)
        self.run(Transform(pk, packet(AMBER, 0.85, "公网 [ 私网 ]").move_to(self.c("A")).set_z_index(6)), rt=0.4)
        self.run(pk.animate.move_to(self.c("B")), rt=1.0)
        self.run(Transform(pk, packet(TEAL, 0.8, "私网").move_to(self.c("B")).set_z_index(6)), rt=0.4)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.fields([("新 IP 头 · 协议 47", 6, AMBER), ("GRE 头", 3, PURPLEC), ("原始 IP 头", 4, TEAL), ("数据", 4, GREYC)], pos=(0, 1.2), size=20, unit=0.6)
        self.say("新 IP：1.1.1.1 → 2.2.2.2    原 IP：192.168.1.x → 10.1.x.x", (0, 0.0), WHITEC, 24, True)
        self.say("额外开销 24 字节起 · 注意 MTU", (0, -0.8), GREYC, 22)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        sites(self)
        t = Line(self.c("A") + UP * 0.9, self.c("B") + UP * 0.9, color=AMBER, stroke_width=6)
        self.run(Create(t), FadeIn(tag("Tunnel0 · 172.16.0.1 ⇄ 172.16.0.2", AMBER, 20).move_to(P(0.2, 1.75))), rt=0.7)
        self.say("source 1.1.1.1 · destination 2.2.2.2", (0.2, -1.0), GREYC, 22)
        self.hold()

    def b3(self):
        self.go([self.c("A") + UP * 0.9, self.c("B") + UP * 0.9], GREENC, rt=0.8, text="OSPF Hello", s=0.8)
        self.go([self.c("B") + UP * 0.9, self.c("A") + UP * 0.9], GREENC, rt=0.8, text="OSPF Hello", s=0.8)
        self.say("组播 ✓ · 路由协议可以跑在隧道上", (0.2, -2.2), GREENC, 24, True)
        self.hold()

    def b4(self):
        self.build({"X": ("pc", "窃听者", (3.4, -1.6), REDC, 0.7)}, [("X", "I", REDC)], rt=0.4)
        self.go(["I", "X"], REDC, rt=0.8, text="明文可读", s=0.8)
        self.hold()


class E16C2(Ep):
    CID, EP, TITLE = "e16c2", EPN, "第二节 · IPsec 基础"
    BEATS = ["IPsec 为 IP 通信提供四种保护：机密性，别人看不懂；完整性，被改了能发现；身份认证，确认对方是谁；还有防重放。",
             "它有两个安全协议。AH 只做认证和完整性校验，不加密；而且它会校验外层 IP 头，一经过 NAT 就会失效。",
             "ESP 既加密又校验，是实际中最常用的，协议号是 50。",
             "封装模式有两种：传输模式只保护载荷，保留原 IP 头，多用于主机之间；隧道模式把整个原始报文加密，再加上新的 IP 头，用于站点之间。",
             "用什么算法、什么密钥，由一组参数约定好，叫安全联盟 SA。SA 是单向的，双向通信需要一对。"]

    def b0(self):
        self.cards([("机密性", ["加密", "AES"], TEAL), ("完整性", ["改了能发现", "SHA-256"], AMBER), ("身份认证", ["确认对方"], PURPLEC), ("防重放", ["序列号"], GREENC)], y=0.5, rt=1.3, head_size=32)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.fields([("IP 头（被校验）", 5, REDC), ("AH 头", 3, PURPLEC), ("数据（明文）", 6, GREYC)], pos=(0, 1.3), size=20, unit=0.6)
        self.say("AH · 协议 51 · 不加密", (0, 0.3), PURPLEC, 28, True)
        self.say("NAT 改了 IP 头 → 校验失败", (0, -0.5), REDC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.fields([("IP 头", 4, GREYC), ("ESP 头", 3, AMBER), ("数据（已加密）", 7, TEAL), ("ESP 尾 + 校验", 4, AMBER)], pos=(0, 1.3), size=20, unit=0.6)
        self.say("ESP · 协议 50 · 加密 + 校验 · 最常用", (0, 0.2), AMBER, 28, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.say("传输模式", (-5.4, 1.8), TEAL, 26, True)
        self.fields([("原 IP 头", 4, GREYC), ("ESP", 2, AMBER), ("TCP + 数据 · 加密", 7, TEAL), ("ESP 尾", 2, AMBER)], pos=(0.8, 1.8), size=19, unit=0.6)
        self.say("隧道模式", (-5.4, 0.3), PURPLEC, 26, True)
        self.fields([("新 IP 头", 4, AMBER), ("ESP", 2, AMBER), ("原 IP 头 + TCP + 数据 · 加密", 9, PURPLEC), ("ESP 尾", 2, AMBER)], pos=(1.4, 0.3), size=19, unit=0.6)
        self.say("主机之间 → 传输模式    站点之间 → 隧道模式", (0, -1.2), WHITEC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"A": ("router", "分支", (-4.0, 0.4), None, 1.1), "B": ("router", "总部", (4.0, 0.4), None, 1.1)}, rt=0.5)
        a1 = Arrow(self.c("A") + UP * 0.5 + RIGHT * 0.7, self.c("B") + UP * 0.5 + LEFT * 0.7, color=TEAL)
        a2 = Arrow(self.c("B") + DOWN * 0.5 + LEFT * 0.7, self.c("A") + DOWN * 0.5 + RIGHT * 0.7, color=AMBER)
        self.run(GrowArrow(a1), FadeIn(T("SA 1 · SPI 0x1001 · ESP AES-256 / SHA-256", 20, TEAL).next_to(a1, UP, buff=0.08)), rt=0.6)
        self.run(GrowArrow(a2), FadeIn(T("SA 2 · SPI 0x2001", 20, AMBER).next_to(a2, DOWN, buff=0.08)), rt=0.6)
        self.say("SA 单向 → 双向需要一对", (0, -1.8), WHITEC, 26, True)
        self.hold()


class E16C3(Ep):
    CID, EP, TITLE = "e16c3", EPN, "第三节 · IKE 协商"
    BEATS = ["SA 的参数和密钥，如果手工配置，既麻烦又不安全。实际中都由 IKE，互联网密钥交换协议，自动协商，使用 UDP 500 端口。",
             "IKEv1 分两个阶段。第一阶段：协商算法，用 DH 交换安全地算出共享密钥，再用预共享密钥或证书认证对方，建立 IKE SA，也就是一条安全的管理通道。",
             "第二阶段：在这条管理通道里，快速协商出真正保护数据的 IPsec SA。",
             "IKEv2 更简洁，四个消息就能同时建好 IKE SA，和第一对 IPsec SA。",
             "哪些流量需要加密，用 ACL 来定义，叫感兴趣流。中间如果有 NAT，IKE 会自动检测，把 ESP 封装进 UDP 4500 端口，这叫 NAT 穿越。"]

    def pair(self):
        self.build({"A": ("router", "分支", (-4.4, 1.4), None, 1.1), "B": ("router", "总部", (4.4, 1.4), None, 1.1)}, rt=0.5)

    def b0(self):
        self.pair()
        self.M["ike"] = self.say("IKE · UDP 500 · 自动协商 SA 和密钥", (0, 0.0), PURPLEC, 30, True)
        self.hold()

    def msg(self, txt, d, y, col):
        a, b = (self.c("A"), self.c("B")) if d > 0 else (self.c("B"), self.c("A"))
        ar = Arrow(P(a[0] + (0.8 if d > 0 else -0.8), y), P(b[0] - (0.8 if d > 0 else -0.8), y - 0.25), color=col, buff=0, stroke_width=4)
        self.run(GrowArrow(ar), FadeIn(T(txt, 18, col).next_to(ar, UP, buff=0.03)), rt=0.45)

    def b1(self):
        self.run(FadeOut(self.M["ike"]), rt=0.3)
        self.say("阶段一 · 建 IKE SA", (-5.6, 0.2), AMBER, 22, True)
        y = 0.4
        for k, (t, c) in enumerate([("协商算法", TEAL), ("协商算法", TEAL), ("DH 交换", AMBER), ("DH 交换", AMBER), ("身份认证（PSK / 证书）", PURPLEC), ("身份认证", PURPLEC)]):
            self.msg(t, 1 if k % 2 == 0 else -1, y - k * 0.42, c)
        self.hold()

    def b2(self):
        tube = RoundedRectangle(corner_radius=0.2, width=7.0, height=0.5).set_stroke(AMBER, 3).set_fill(AMBER, 0.08).move_to(P(0, -2.4))
        self.run(Create(tube), FadeIn(T("IKE SA 管理通道 → 阶段二协商 IPsec SA", 20, AMBER, True).move_to(tube)), rt=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.pair()
        self.say("IKEv2", (-5.6, 0.2), GREENC, 24, True)
        for k, (t, c) in enumerate([("IKE_SA_INIT", TEAL), ("IKE_SA_INIT", TEAL), ("IKE_AUTH + 第一对 IPsec SA", GREENC), ("IKE_AUTH", GREENC)]):
            self.msg(t, 1 if k % 2 == 0 else -1, 0.4 - k * 0.55, c)
        self.say("4 个消息搞定", (0, -2.2), GREENC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        sites(self)
        self.say("acl 3000 · rule permit ip source 192.168.1.0 0.0.0.255 destination 10.1.0.0 0.0.255.255", (0, 2.4), TEAL, 18, True)
        self.build({"N": ("router", "NAT 设备", (-1.1, -1.4), GREYC, 0.8)}, rt=0.4)
        self.go(["A", "I", "B"], AMBER, rt=1.1, text="UDP 4500 [ ESP ]", s=0.85)
        self.say("NAT 穿越 NAT-T", (2.4, -1.3), AMBER, 22, True)
        self.hold()


class E16C4(Ep):
    CID, EP, TITLE = "e16c4", EPN, "第四节 · GRE over IPsec 与 SSL VPN"
    BEATS = ["IPsec 本身不擅长承载组播，路由协议跑不起来；GRE 能跑路由协议，却不加密。",
             "把两者结合：先用 GRE 封装，让 OSPF 在隧道里运行；再用 IPsec 加密整个 GRE 报文。这就是 GRE over IPsec。",
             "员工在家远程办公，常用 SSL VPN：基于 TLS，用浏览器或一个轻量客户端就能接入，不用复杂配置。",
             "对比一下：站点到站点，用 IPsec 或 GRE over IPsec；个人远程接入，用 SSL VPN。",
             "小结：GRE 打隧道，IPsec 保安全，IKE 管钥匙，SSL VPN 服务远程用户。",
             "下一集：数据中心网络，Spine-Leaf、M-LAG、VXLAN 与 EVPN。"]

    def b0(self):
        self.table(None, ["", "GRE", "IPsec"], [["组播 / 路由协议", "✓", "✗"], ["加密", "✗", "✓"]], (0, 0.8), PURPLEC, 26, [3.2, 2.0, 2.0], rt=1.0, rowh=0.65)
        self.say("取长补短？", (0, -1.0), AMBER, 32, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.fields([("新 IP 头", 3.5, GREYC), ("ESP", 2, AMBER), ("GRE 外层 IP", 3.5, PURPLEC), ("GRE", 2, PURPLEC), ("OSPF / 业务报文", 5, TEAL), ("ESP 尾", 2, AMBER)],
                    pos=(0, 1.4), size=18, unit=0.6)
        self.say("IPsec 加密 ↓ 整个 GRE 报文", (0, 0.4), AMBER, 26, True)
        self.build({"A": ("router", "分支", (-3.8, -1.3)), "B": ("router", "总部", (3.8, -1.3))}, [("A", "B", AMBER, 6)], rt=0.5)
        self.go(["A", "B"], GREENC, rt=0.9, text="OSPF 在里面跑", s=0.85)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"H": ("pc", "居家员工", (-4.8, 0.4), GREENC), "I": ("cloud", "Internet", (-0.8, 0.4), None, 0.9), "G": ("fw", "SSL VPN 网关", (2.6, 0.4)), "S": ("server", "内网系统", (5.6, 0.4))},
                   [("H", "I"), ("I", "G"), ("G", "S")], rt=0.8)
        self.add(VGroup(RoundedRectangle(corner_radius=0.05, width=0.36, height=0.3).set_fill(GREENC, 1).set_stroke(width=0),
                                      Arc(radius=0.13, start_angle=0, angle=PI, color=GREENC, stroke_width=5).shift(UP * 0.22)).move_to(P(-0.8, 1.5)))
        self.go(["H", "I", "G", "S"], GREENC, rt=1.4, text="TLS", s=0.85)
        self.say("浏览器 / 轻量客户端即可接入", (0, -1.6), GREENC, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("站点到站点", ["IPsec", "GRE over IPsec", "分支 ⇄ 总部"], AMBER), ("远程接入", ["SSL VPN", "（或 L2TP over IPsec）", "个人 ⇄ 公司"], GREENC)], y=0.4, w=5.4, rt=1.2, body_size=24)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("GRE", ["打隧道 · 能跑组播"], TEAL), ("IPsec", ["ESP 加密 · 隧道模式"], AMBER), ("IKE", ["两阶段 · NAT-T"], PURPLEC), ("SSL VPN", ["远程用户"], GREENC)],
                   y=0.3, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("数据中心网络", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E16C0, E16C1, E16C2, E16C3, E16C4]
