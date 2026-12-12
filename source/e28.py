from kit import *

EPN = 28
TERM = dict(pos=(2.8, 0.45), w=8.0, rows=8)


def lab(self, rt=0.8):
    nodes = {"ISP": ("router", None, (-4.2, 2.2), GREYC, 0.75), "R1": ("router", None, (-4.2, 0.85), AMBER, 0.8), "SW": ("switch", None, (-4.2, -0.4), BLUEC, 0.7),
             "P1": ("pc", "PC1 .1", (-6.0, -1.5), TEAL, 0.6), "P2": ("pc", "PC2 .2", (-4.2, -1.5), TEAL, 0.6), "SV": ("server", "Web .100", (-2.4, -1.5), PURPLEC, 0.6)}
    self.build(nodes, [("ISP", "R1", REDC), ("R1", "SW"), ("SW", "P1"), ("SW", "P2"), ("SW", "SV")], rt=rt)
    self.add(T("ISP · 8.8.8.8", 17, GREYC).next_to(self.N["ISP"], RIGHT, buff=0.12), T("R1 出口", 17, AMBER).next_to(self.N["R1"], RIGHT, buff=0.12),
             T("192.168.1.0/24", 17, GREYC).next_to(self.N["SW"], RIGHT, buff=0.12))


class E28C0(Ep):
    CID, EP, HOOK = "e28c0", EPN, True
    TITLE, SHORT = "实验 · NAT 与 ACL 出口", "实验 · NAT/ACL"
    BEATS = ["内网是私有地址，上不了互联网；内网服务器又要让外面访问；还得管住谁能出去。",
             "这些都在出口路由器上完成：NAT 负责地址转换，ACL 负责流量控制。",
             "实验内容：默认路由、Easy IP、NAT Server，以及用 ACL 做访问控制。"]

    def b0(self):
        lab(self)
        self.bul(["私网地址 → 上不了公网", "内网服务器 → 要对外发布", "谁能出去 → 要能管"], (2.6, 0.4), 26, AMBER, rt=1.2, buff=0.45)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("NAT", ["地址转换", "出得去 · 进得来"], TEAL), ("ACL", ["流量控制", "谁能走 · 去哪儿"], AMBER)], y=0.5, w=4.8, rt=1.0, head_size=36, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("默认路由", "指向 ISP", TEAL), ("Easy IP", "内网上网", AMBER), ("NAT Server", "发布服务器", PURPLEC), ("ACL", "访问控制", REDC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E28C1(Ep):
    CID, EP, TITLE = "e28c1", EPN, "第一节 · 拓扑与默认路由"
    BEATS = ["内网 192.168.1.0/24，有两台 PC 和一台 Web 服务器；出口路由器 R1，外网口 202.100.1.1，连着运营商路由器 ISP。ISP 上用一个 Loopback 8.8.8.8 来模拟互联网。",
             "R1 首先要知道去互联网怎么走：配置一条默认路由，下一跳指向 ISP 的 202.100.1.2。",
             "这时从 PC1 ping 8.8.8.8 还是不通：报文能到 ISP，可 ISP 不认识私网地址，没有回程路由。"]

    def b0(self):
        lab(self)
        self.table(None, ["设备", "地址"], [["PC1 / PC2", "192.168.1.1 / .2"], ["Web 服务器", "192.168.1.100"], ["R1 内 / 外", ".254 / 202.100.1.1/30"], ["ISP", "202.100.1.2 · Lo 8.8.8.8"]],
                   (2.8, 0.4), TEAL, 20, [2.4, 4.4], rt=1.2, rowh=0.52)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self, 0.5)
        self.cli(["[R1]ip route-static 0.0.0.0 0 202.100.1.2", "[R1]display ip routing-table | include 0.0.0.0", "0.0.0.0/0   Static   60   0   RD   202.100.1.2   GE0/0/1"],
                 title="R1", rt=1.2, **TERM)
        self.cli_hl(1)
        self.hold()

    def b2(self):
        self.go(["P1", "SW", "R1", "ISP"], TEAL, rt=1.0, text="源 192.168.1.1", s=1.1)
        self.run(FadeIn(Cross(scale_factor=0.2, stroke_color=REDC).move_to((self.c("ISP") + self.c("R1")) / 2)), rt=0.3)
        self.cli_add(["PC>ping 8.8.8.8", "Request timeout!"], rt=0.6)
        self.say("ISP：私网地址？回不去", (2.8, -1.95), REDC, 22, True)
        self.hold()


class E28C2(Ep):
    CID, EP, TITLE = "e28c2", EPN, "第二节 · Easy IP 出口 NAT"
    BEATS = ["解决办法是源地址转换。出口只有一个公网地址时，用 Easy IP：直接借用出接口的地址。",
             "先用 ACL 2000 定义哪些地址需要转换，放行 192.168.1.0/24；然后在出接口 GE0/0/1 上执行 nat outbound 2000。",
             "再 ping 8.8.8.8，通了。display nat session all 能看到转换表：内网地址和端口，被换成了 202.100.1.1 加一个新端口。",
             "如果申请了一段公网地址，就用 nat address-group 定义地址池，再在 nat outbound 后面引用它。"]

    def b0(self):
        lab(self)
        pk = packet(TEAL, 1.1, "192.168.1.1").move_to(self.c("R1"))
        self.add(pk)
        self.run(Transform(pk, packet(AMBER, 1.1, "202.100.1.1").move_to(self.c("R1"))), rt=0.6)
        self.run(pk.animate.move_to(self.c("ISP")), rt=0.6)
        self.remove(pk)
        self.say("Easy IP = 借出接口地址", (2.7, 0.4), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self, 0.5)
        self.cli(["[R1]acl 2000", "[R1-acl-basic-2000]rule 5 permit source 192.168.1.0 0.0.0.255", "[R1]interface GigabitEthernet 0/0/1",
                  "[R1-GigabitEthernet0/0/1]nat outbound 2000"], title="R1", rt=1.4, **TERM)
        self.cli_hl(1, color=AMBER)
        self.hold()

    def b2(self):
        self.go(["P1", "SW", "R1", "ISP"], GREENC, rt=0.8, text="ping ✓", s=0.8)
        self.cli_add(["[R1]display nat session all", "  SrcAddr : 192.168.1.1     SrcPort : 52011", "  New SrcAddr : 202.100.1.1  New SrcPort : 10264"], rt=1.0)
        self.cli_hl(1)
        self.hold()

    def b3(self):
        self.cli_add(["[R1]nat address-group 1 202.100.10.1 202.100.10.5", "[R1-GigabitEthernet0/0/1]nat outbound 2000 address-group 1"], rt=0.9)
        self.say("地址池 NAPT", (2.8, -1.95), PURPLEC, 22, True)
        self.hold()


class E28C3(Ep):
    CID, EP, TITLE = "e28c3", EPN, "第三节 · NAT Server 发布服务器"
    BEATS = ["内网 Web 服务器 192.168.1.100 要让互联网访问，就要做目的地址转换，华为叫 NAT Server。",
             "在出接口上配置：协议 TCP，公网侧使用当前接口地址的 80 端口，映射到内网 192.168.1.100 的 80 端口。外面访问出口地址的 80 端口，就会被转到服务器上。",
             "验证：在 ISP 上执行 telnet 202.100.1.1 80，连接成功；display nat server 也能看到这条映射已经生效。"]

    def b0(self):
        lab(self)
        self.go(["ISP", "R1"], AMBER, rt=0.7, text="→ 202.100.1.1:80", s=1.4)
        self.go(["R1", "SW", "SV"], PURPLEC, rt=0.8, text="→ .100:80", s=1.1)
        self.say("目的地址转换", (2.7, 0.4), PURPLEC, 30, True)
        self.hold()

    def b1(self):
        self.cli(["[R1]interface GigabitEthernet 0/0/1", "[R1-GigabitEthernet0/0/1]nat server protocol tcp",
                  "    global current-interface www inside 192.168.1.100 www"], title="R1", rt=1.2, **TERM)
        self.hold()

    def b2(self):
        self.cli_add(["<ISP>telnet 202.100.1.1 80", "  Trying 202.100.1.1 ... Connected to 202.100.1.1 ...", "[R1]display nat server",
                      "  Global IP/Port : 202.100.1.1/80(www)", "  Inside IP/Port : 192.168.1.100/80(www)"], rt=1.5)
        self.cli_hl(1)
        self.hold()


class E28C4(Ep):
    CID, EP, TITLE = "e28c4", EPN, "第四节 · ACL 访问控制与小结"
    BEATS = ["新需求：PC2 不允许上互联网。用高级 ACL 3000：规则 5 拒绝源地址 192.168.1.2，规则 10 允许其他所有流量。",
             "然后在 R1 的内网口 GE0/0/0 入方向调用。结果：PC2 ping 8.8.8.8 失败，PC1 照常。PC2 访问内网服务器走的是交换机，不经过 R1，所以不受影响。",
             "注意：ACL 自上而下匹配，命中就停；traffic-filter 对没匹配上的流量默认放行，所以要拒绝的规则一定写在前面。",
             "小结：默认路由指向运营商，Easy IP 让内网上网，NAT Server 发布服务器，ACL 管住谁能出去。",
             "下一集实验：MSTP 与 VRRP 高可用。"]

    def b0(self):
        lab(self)
        self.cli(["[R1]acl 3000", "[R1-acl-adv-3000]rule 5 deny ip source 192.168.1.2 0", "[R1-acl-adv-3000]rule 10 permit ip"], title="R1", rt=1.1, **TERM)
        self.hold()

    def b1(self):
        self.cli_add(["[R1]interface GigabitEthernet 0/0/0", "[R1-GigabitEthernet0/0/0]traffic-filter inbound acl 3000"], rt=0.8)
        self.go(["P2", "SW", "R1"], REDC, rt=0.7, text="PC2", s=0.8)
        self.run(FadeIn(Cross(scale_factor=0.18, stroke_color=REDC).move_to(self.c("R1") + DOWN * 0.4)), rt=0.3)
        self.go(["P1", "SW", "R1", "ISP"], GREENC, rt=0.8, text="PC1 ✓", s=0.8)
        self.go(["P2", "SW", "SV"], GREENC, rt=0.6, text="内网 ✓", s=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        rows = VGroup(*[tag(t, c, 24) for t, c in [("rule 5   deny   192.168.1.2", REDC), ("rule 10  permit any", GREENC), ("未匹配 → traffic-filter 默认放行", GREYC)]]).arrange(DOWN, buff=0.35).move_to(P(0, 0.7))
        self.run(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in rows], lag_ratio=0.3), rt=1.0)
        ar = Arrow(P(-4.6, 1.6), P(-4.6, -0.2), color=AMBER)
        self.run(GrowArrow(ar), FadeIn(T("自上而下\n命中即停", 22, AMBER, True).next_to(ar, LEFT, buff=0.15)), rt=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["需求", "命令"], [["去互联网", "ip route-static 0.0.0.0 0 202.100.1.2"], ["内网上网", "acl 2000 · nat outbound 2000"],
                                          ["发布服务器", "nat server protocol tcp global current-interface www inside …"], ["禁止 PC2 上网", "acl 3000 · traffic-filter inbound acl 3000"]],
                   (0, 0.5), TEAL, 20, [2.6, 8.6], rt=1.2, rowh=0.55)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集实验", (0, 1.8), GREYC, 30)
        self.big("MSTP 与 VRRP 高可用", WHITEC, 64, (0, 0.5))
        self.hold()


CHAPTERS = [E28C0, E28C1, E28C2, E28C3, E28C4]
