from kit import *

EPN = 26


def lab(self, rt=0.7):
    nodes = {"SW2": ("l3", None, (-4.0, 1.8), PURPLEC, 0.8), "P3": ("pc", "PC3 · V10", (-5.9, 1.8), TEAL, 0.65), "SW1": ("switch", None, (-4.0, 0.2), BLUEC, 0.8),
             "P1": ("pc", "PC1 · V10", (-5.3, -1.3), TEAL, 0.65), "P2": ("pc", "PC2 · V20", (-2.8, -1.3), AMBER, 0.65)}
    self.build(nodes, [("SW2", "P3"), ("SW2", "SW1", AMBER, 5), ("SW1", "P1"), ("SW1", "P2")], rt=rt)
    self.add(T("SW2 核心", 18, GREYC).next_to(self.N["SW2"], RIGHT, buff=0.12), T("SW1 接入", 18, GREYC).next_to(self.N["SW1"], RIGHT, buff=0.12))


TERM = dict(pos=(2.5, 0.4), w=8.4, rows=9)


class E26C0(Ep):
    CID, EP, HOOK = "e26c0", EPN, True
    TITLE, SHORT = "实验 · VLAN、Trunk 与 VLAN 间路由", "实验 · VLAN"
    BEATS = ["第一集讲过 VLAN 的原理：把一台交换机切成多个互相隔离的广播域。",
             "这一集把它真正配出来：划 VLAN、配 Trunk，再让不同 VLAN 之间能够互访。",
             "实验拓扑：两台交换机，三台 PC。SW1 是接入交换机，SW2 是核心三层交换机。"]

    def b0(self):
        sw = i_switch("一台交换机", BLUEC, 1.6).move_to(P(0, 1.2))
        self.run(FadeIn(sw), rt=0.4)
        a = RoundedRectangle(corner_radius=0.2, width=3.6, height=1.5).set_stroke(TEAL, 3).set_fill(TEAL, 0.08).move_to(P(-2.2, -0.9))
        b = RoundedRectangle(corner_radius=0.2, width=3.6, height=1.5).set_stroke(AMBER, 3).set_fill(AMBER, 0.08).move_to(P(2.2, -0.9))
        self.run(Create(a), Create(b), FadeIn(T("VLAN 10", 26, TEAL, True).move_to(a)), FadeIn(T("VLAN 20", 26, AMBER, True).move_to(b)), rt=0.8)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("划 VLAN", "access", TEAL), ("配 Trunk", "allow-pass", AMBER), ("VLAN 间路由", "VLANIF / 单臂", PURPLEC)], y=0.5, rt=1.1, head_size=34)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        lab(self)
        self.table("地址规划", ["主机", "VLAN", "地址", "网关"], [["PC1", "10", "192.168.10.1", ".10.254"], ["PC3", "10", "192.168.10.3", ".10.254"], ["PC2", "20", "192.168.20.2", ".20.254"]],
                   (2.6, 0.5), TEAL, 21, [1.4, 1.2, 2.8, 1.8], rt=1.0, rowh=0.5)
        self.hold()


class E26C1(Ep):
    CID, EP, TITLE = "e26c1", EPN, "第一节 · 划分 VLAN"
    BEATS = ["先看规划：PC1 和 PC3 属于 VLAN 10，网段 192.168.10.0；PC2 属于 VLAN 20，网段 192.168.20.0。",
             "在 SW1 上，用 vlan batch 10 20，一次创建两个 VLAN。",
             "然后进入接口，类型设为 access，再指定所属 VLAN：GE0/0/1 划入 VLAN 10，GE0/0/2 划入 VLAN 20。",
             "用 display vlan 检查：每个 VLAN 包含哪些端口，一目了然。"]

    def b0(self):
        lab(self)
        self.hl(self.N["P1"], TEAL)
        self.hl(self.N["P3"], TEAL)
        self.hl(self.N["P2"], AMBER)
        self.say("VLAN 10 · 192.168.10.0/24", (2.4, 0.9), TEAL, 26, True)
        self.say("VLAN 20 · 192.168.20.0/24", (2.4, -0.2), AMBER, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self, 0.4)
        self.cli(["<SW1>system-view", "[SW1]vlan batch 10 20"], title="SW1", rt=0.7, **TERM)
        self.cli_hl(1, color=AMBER)
        self.hold()

    def b2(self):
        self.cli_add(["[SW1]interface GigabitEthernet 0/0/1", "[SW1-GigabitEthernet0/0/1]port link-type access", "[SW1-GigabitEthernet0/0/1]port default vlan 10",
                      "[SW1]interface GigabitEthernet 0/0/2", "[SW1-GigabitEthernet0/0/2]port link-type access", "[SW1-GigabitEthernet0/0/2]port default vlan 20"], rt=2.2)
        self.hold()

    def b3(self):
        self.cli_add(["[SW1]display vlan", "VID  Type     Ports", "10   common   UT:GE0/0/1(U)", "20   common   UT:GE0/0/2(U)"], rt=1.2)
        self.cli_hl(2)
        self.cli_hl(1)
        self.hold()


class E26C2(Ep):
    CID, EP, TITLE = "e26c2", EPN, "第二节 · 配置 Trunk"
    BEATS = ["两台交换机之间的链路要承载多个 VLAN，就得配成 Trunk。",
             "SW1 和 SW2 的 GE0/0/24 都要配：类型改成 trunk，并允许 VLAN 10 和 20 通过。华为默认只放行 VLAN 1，忘了放行，是最常见的错误。",
             "SW2 上同样创建 VLAN 10 和 20，把 PC3 的端口划进 VLAN 10。这时 PC1 ping PC3，跨交换机、同一个 VLAN，可以通。",
             "但 PC1 ping PC2 不通：它们在不同的 VLAN，也就是不同的网段，需要三层设备帮忙转发。"]

    def b0(self):
        lab(self)
        self.ptag("SW2", "SW1", "GE0/0/24 · Trunk", AMBER, 0.5, 1.2)
        self.go(["SW1", "SW2"], TEAL, rt=0.7, text="V10", s=0.75)
        self.go(["SW1", "SW2"], AMBER, rt=0.7, text="V20", s=0.75)
        self.hold()

    def b1(self):
        self.cli(["[SW1]interface GigabitEthernet 0/0/24", "[SW1-GigabitEthernet0/0/24]port link-type trunk", "[SW1-GigabitEthernet0/0/24]port trunk allow-pass vlan 10 20",
                  "! SW2 的 GE0/0/24 做同样配置"], title="SW1 / SW2", rt=1.4, **TERM)
        self.cli_hl(2, color=AMBER)
        self.hold()

    def b2(self):
        self.cli_add(["[SW2]vlan batch 10 20", "[SW2]interface GigabitEthernet 0/0/1", "[SW2-GigabitEthernet0/0/1]port link-type access",
                      "[SW2-GigabitEthernet0/0/1]port default vlan 10"], rt=1.2)
        self.go(["P1", "SW1", "SW2", "P3"], GREENC, rt=1.0, text="ping ✓", s=0.75)
        self.hold()

    def b3(self):
        self.go(["P1", "SW1", self.c("SW1") + RIGHT * 0.6 + DOWN * 0.4], REDC, rt=0.6, text="ping", s=0.7)
        self.run(FadeIn(Cross(scale_factor=0.18, stroke_color=REDC).move_to(self.c("SW1") + RIGHT * 0.7 + DOWN * 0.5)), rt=0.3)
        self.say("不同 VLAN = 不同网段 → 需要三层", (2.5, -2.0), REDC, 22, True)
        self.hold()


class E26C3(Ep):
    CID, EP, TITLE = "e26c3", EPN, "第三节 · VLAN 间路由"
    BEATS = ["在三层交换机 SW2 上创建 VLANIF 接口，它就是这个 VLAN 的网关：VLANIF10 配 192.168.10.254，VLANIF20 配 192.168.20.254。",
             "当然，SW2 也要能收到 VLAN 20 的流量：Trunk 已经放行了 VLAN 20。PC 把网关指向各自的 VLANIF 地址，再从 PC1 ping PC2，通了。",
             "display ip routing-table 能看到两条直连路由，三层交换机就是靠它们在 VLAN 之间转发的。",
             "如果手上只有二层交换机和一台路由器，也可以用单臂路由：在路由器接口下建子接口，配置 dot1q 终结、地址，并开启 ARP 广播。"]

    def b0(self):
        lab(self)
        self.cli(["[SW2]interface Vlanif 10", "[SW2-Vlanif10]ip address 192.168.10.254 24", "[SW2-Vlanif10]quit", "[SW2]interface Vlanif 20",
                  "[SW2-Vlanif20]ip address 192.168.20.254 24"], title="SW2", rt=1.6, **TERM)
        self.mark("SW2", "VLANIF10 · VLANIF20", PURPLEC, UP, 18)
        self.hold()

    def b1(self):
        self.go(["P1", "SW1", "SW2"], TEAL, rt=0.7, text="V10", s=0.7)
        self.go(["SW2", "SW1", "P2"], AMBER, rt=0.7, text="V20", s=0.7)
        self.cli_add(["PC>ping 192.168.20.2", "From 192.168.20.2: bytes=32 seq=1 ttl=127 time=47 ms"], rt=0.8)
        self.cli_hl(1)
        self.hold()

    def b2(self):
        self.cli_add(["[SW2]display ip routing-table", "192.168.10.0/24   Direct  0  0  D  192.168.10.254  Vlanif10", "192.168.20.0/24   Direct  0  0  D  192.168.20.254  Vlanif20"], rt=1.1)
        self.cli_hl(2)
        self.cli_hl(1)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"R": ("router", "R1 · 单臂", (-4.4, 1.6), AMBER, 0.85), "S": ("switch", None, (-4.4, 0.0), BLUEC, 0.8),
                    "A": ("pc", "V10", (-5.6, -1.4), TEAL, 0.6), "B": ("pc", "V20", (-3.2, -1.4), AMBER, 0.6)},
                   [("R", "S", AMBER, 5), ("S", "A"), ("S", "B")], rt=0.6)
        self.add(T("二层交换机", 18, GREYC).next_to(self.N["S"], RIGHT, buff=0.12))
        self.cli(["[R1]interface GigabitEthernet 0/0/0.10", "[R1-GigabitEthernet0/0/0.10]dot1q termination vid 10", "[R1-GigabitEthernet0/0/0.10]ip address 192.168.10.254 24",
                  "[R1-GigabitEthernet0/0/0.10]arp broadcast enable", "! .20 子接口同理"], title="R1", rt=1.6, **TERM)
        self.go(["A", "S", "R", "S", "B"], GREENC, rt=1.2, s=0.7)
        self.hold()


class E26C4(Ep):
    CID, EP, TITLE = "e26c4", EPN, "第四节 · 验证与小结"
    BEATS = ["排错三板斧：display vlan 看端口归属，display port vlan 看 Trunk 放行了哪些 VLAN，display mac-address 看 MAC 地址学到了没有。",
             "最常见的错误有四个：Trunk 没放行对应 VLAN；PC 网关写错；access 端口划错 VLAN；两端链路类型不一致。",
             "小结：vlan batch 建 VLAN，access 接终端，trunk 连交换机，VLANIF 做网关。",
             "下一集实验：OSPF 多区域。"]

    def b0(self):
        self.cli(["[SW1]display port vlan", "Port        Link Type   PVID   Trunk VLAN List", "GE0/0/1     access      10     -", "GE0/0/2     access      20     -",
                  "GE0/0/24    trunk       1      1 10 20", "[SW1]display mac-address", "5489-98xx-0001   10   GE0/0/1   dynamic", "5489-98xx-0002   20   GE0/0/2   dynamic"],
                 pos=(0, 0.4), w=11.0, rows=9, title="SW1", rt=2.2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("Trunk 未放行", ["allow-pass vlan"], REDC), ("网关写错", ["PC 配置"], AMBER), ("VLAN 划错", ["port default vlan"], PURPLEC), ("类型不一致", ["access ⇄ trunk"], BLUEC)],
                   y=0.4, rt=1.4, head_size=26, body_size=21)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["要做什么", "命令"], [["创建 VLAN", "vlan batch 10 20"], ["接终端", "port link-type access · port default vlan 10"],
                                            ["连交换机", "port link-type trunk · port trunk allow-pass vlan 10 20"], ["做网关", "interface Vlanif 10 · ip address …"]],
                   (0, 0.5), TEAL, 21, [2.4, 8.0], rt=1.2, rowh=0.55)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.say("下一集实验", (0, 1.8), GREYC, 30)
        self.big("OSPF 多区域", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E26C0, E26C1, E26C2, E26C3, E26C4]
