from kit import *

EPN = 29
TERM = dict(pos=(2.9, 0.45), w=7.8, rows=8)


def lab(self, rt=0.8):
    nodes = {"SW1": ("l3", None, (-5.4, 1.8), PURPLEC, 0.75), "SW2": ("l3", None, (-2.4, 1.8), PURPLEC, 0.75), "SW3": ("switch", None, (-3.9, 0.2), BLUEC, 0.75),
             "P1": ("pc", "PC1 · V10", (-5.1, -1.3), TEAL, 0.6), "P2": ("pc", "PC2 · V20", (-2.7, -1.3), AMBER, 0.6)}
    self.build(nodes, [("SW1", "SW2", GREYC, 5), ("SW1", "SW3"), ("SW2", "SW3"), ("SW3", "P1"), ("SW3", "P2")], rt=rt)
    self.add(T("SW1 核心", 18, GREYC).next_to(self.N["SW1"], UP, buff=0.1), T("SW2 核心", 18, GREYC).next_to(self.N["SW2"], UP, buff=0.1),
             T("SW3 接入", 18, GREYC).next_to(self.N["SW3"], RIGHT, buff=0.12))


def block(self, a, b, f=0.75, color=REDC):
    p = self.c(a) + (self.c(b) - self.c(a)) * f
    x = VGroup(Circle(0.13, color=color, stroke_width=4).set_fill(BG, 1), Line(LEFT * 0.09, RIGHT * 0.09, color=color, stroke_width=4)).move_to(p).set_z_index(6)
    self.run(FadeIn(x, scale=1.6), rt=0.3)
    return x


class E29C0(Ep):
    CID, EP, HOOK = "e29c0", EPN, True
    TITLE, SHORT = "实验 · MSTP 与 VRRP 高可用", "实验 · 高可用"
    BEATS = ["第二集讲了生成树，第九集讲了 VRRP。真正的园区网，这两个总是一起出现。",
             "核心双机、接入双上联：任何一台核心交换机、任何一条链路坏了，业务都不能断。",
             "这一集：配置 MSTP 多实例、VRRP 双主备，把两者对齐，最后做一次故障切换测试。"]

    def b0(self):
        self.cards([("第 2 集", ["生成树 · 防环"], TEAL), ("第 9 集", ["VRRP · 网关冗余"], AMBER)], y=0.6, w=4.6, rt=0.9, head_size=30, body_size=24)
        self.say("园区网：总是一起用", (0, -1.2), GREENC, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self)
        self.cross("SW1", "SW3")
        self.go(["P1", "SW3", "SW2"], GREENC, rt=0.9, text="不断网", s=0.9)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("MSTP", "多实例分担", TEAL), ("VRRP", "双主备网关", AMBER), ("对齐", "根桥 = Master", PURPLEC), ("故障测试", "切换验证", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E29C1(Ep):
    CID, EP, TITLE = "e29c1", EPN, "第一节 · 拓扑与规划"
    BEATS = ["两台核心交换机 SW1、SW2 互联，接入交换机 SW3 同时上联两台核心，三条链路构成一个环。VLAN 10 和 VLAN 20 的用户都挂在 SW3 下面。",
             "规划：VLAN 10 的流量走 SW1，VLAN 20 的流量走 SW2。两台核心各分担一半，又互为备份。",
             "所以 MSTP 实例 1 包含 VLAN 10，根桥是 SW1；实例 2 包含 VLAN 20，根桥是 SW2。VRRP 也一样：VLAN 10 的主网关在 SW1，VLAN 20 的主网关在 SW2。"]

    def b0(self):
        lab(self)
        tri = Polygon(self.c("SW1"), self.c("SW2"), self.c("SW3"), color=AMBER, stroke_width=3).set_fill(AMBER, 0.06)
        self.run(Create(tri), rt=0.6)
        self.say("三条链路 = 一个环", (2.6, 0.4), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self, 0.5)
        self.go(["P1", "SW3", "SW1"], TEAL, rt=0.8, text="V10", s=0.75)
        self.go(["P2", "SW3", "SW2"], AMBER, rt=0.8, text="V20", s=0.75)
        self.M["lb"] = self.say("负载分担 + 互为备份", (2.6, 0.4), GREENC, 30, True)
        self.hold()

    def b2(self):
        self.run(FadeOut(self.M["lb"]), rt=0.2)
        self.table("规划", ["", "VLAN 10", "VLAN 20"], [["MSTP 实例", "实例 1", "实例 2"], ["根桥", "SW1", "SW2"], ["VRRP Master", "SW1 · .10.254", "SW2 · .20.254"]],
                   (2.8, 0.4), PURPLEC, 21, [2.4, 2.4, 2.4], rt=1.2, rowh=0.55)
        self.hold()


class E29C2(Ep):
    CID, EP, TITLE = "e29c2", EPN, "第二节 · 配置 MSTP"
    BEATS = ["三台交换机都进入 MST 域视图，配置相同的域名、修订级别和实例映射，最后激活。这几项必须完全一致，否则会被当成不同的域。",
             "在 SW1 上，把实例 1 设为主根、实例 2 设为备份根；SW2 反过来。",
             "display stp brief 查看 SW3：实例 1 里，去往 SW2 的端口被阻塞；实例 2 里，阻塞的是去往 SW1 的端口。两个 VLAN，各走一条路。"]

    def b0(self):
        lab(self)
        self.cli(["[SW1]stp region-configuration", "[SW1-mst-region]region-name CAMPUS", "[SW1-mst-region]instance 1 vlan 10", "[SW1-mst-region]instance 2 vlan 20",
                  "[SW1-mst-region]active region-configuration", "! SW2、SW3 配置完全相同"], title="SW1 / SW2 / SW3", rt=2.0, **TERM)
        self.hold()

    def b1(self):
        self.cli_add(["[SW1]stp instance 1 root primary", "[SW1]stp instance 2 root secondary", "[SW2]stp instance 1 root secondary", "[SW2]stp instance 2 root primary"], rt=1.4)
        self.mark("SW1", "实例 1 根", TEAL, UP, 18, buff=0.45)
        self.mark("SW2", "实例 2 根", AMBER, UP, 18, buff=0.45)
        self.hold()

    def b2(self):
        self.cli_add(["[SW3]display stp brief", " MSTID  Port      Role  STP State", "   1    GE0/0/2   ALTE  DISCARDING", "   2    GE0/0/1   ALTE  DISCARDING"], rt=1.2)
        self.cli_hl(2, color=TEAL)
        self.cli_hl(1, color=AMBER)
        b1 = block(self, "SW3", "SW2", 0.3, TEAL)
        b2 = block(self, "SW3", "SW1", 0.3, AMBER)
        self.go(["P1", "SW3", "SW1"], TEAL, rt=0.7, text="V10", s=0.7)
        self.go(["P2", "SW3", "SW2"], AMBER, rt=0.7, text="V20", s=0.7)
        self.hold()


class E29C3(Ep):
    CID, EP, TITLE = "e29c3", EPN, "第三节 · 配置 VRRP"
    BEATS = ["在 SW1 的 VLANIF10 上配置 VRRP 备份组 10，虚拟地址 192.168.10.254，优先级调高到 120，成为 Master；VLANIF20 上的备份组 20 保持默认优先级 100。",
             "SW2 正好相反：备份组 20 的优先级调到 120，备份组 10 保持默认。PC 的网关统一写虚拟地址。",
             "再配上行接口监视：一旦 SW1 的上行链路断了，就把优先级降低 30，让 SW2 接管，避免流量走进死胡同。",
             "display vrrp brief：SW1 在组 10 是 Master，在组 20 是 Backup。"]

    def b0(self):
        lab(self)
        self.cli(["[SW1]interface Vlanif 10", "[SW1-Vlanif10]ip address 192.168.10.1 24", "[SW1-Vlanif10]vrrp vrid 10 virtual-ip 192.168.10.254",
                  "[SW1-Vlanif10]vrrp vrid 10 priority 120", "[SW1]interface Vlanif 20", "[SW1-Vlanif20]vrrp vrid 20 virtual-ip 192.168.20.254"], title="SW1", rt=2.0, **TERM)
        self.cli_hl(3, color=AMBER)
        self.hold()

    def b1(self):
        self.cli_add(["[SW2-Vlanif20]vrrp vrid 20 priority 120", "! PC 网关 = 虚拟地址 .254"], rt=0.8)
        self.mark("SW1", "V10 Master", TEAL, UP, 18, buff=0.45)
        self.mark("SW2", "V20 Master", AMBER, UP, 18, buff=0.45)
        self.hold()

    def b2(self):
        self.cli_add(["[SW1-Vlanif10]vrrp vrid 10 track interface", "    GigabitEthernet 0/0/24 reduced 30"], rt=0.7)
        self.cli_hl(1)
        self.say("上行断 → 120 - 30 = 90 < 100 → 让位", (2.9, -1.95), GREENC, 22, True)
        self.hold()

    def b3(self):
        self.cli_add(["[SW1]display vrrp brief", "VRID  State    Interface  Virtual IP", "10    Master   Vlanif10   192.168.10.254", "20    Backup   Vlanif20   192.168.20.254"], rt=1.2)
        self.cli_hl(2)
        self.hold()


class E29C4(Ep):
    CID, EP, TITLE = "e29c4", EPN, "第四节 · 故障测试与小结"
    BEATS = ["测试：PC1 持续 ping 外网，然后把 SW1 关机。",
             "生成树重新计算，阻塞端口转为转发；VRRP 在三秒多之后发现 Master 失联，SW2 升为 Master。ping 只丢了几个包，业务很快恢复。",
             "关键一点：MSTP 的根桥和 VRRP 的 Master 要落在同一台设备上，否则流量会多绕一跳，甚至来回穿越核心互联链路。",
             "小结：MSTP 多实例分担二层，VRRP 双主备分担网关，两者对齐，再加上行监视。",
             "下一集，实验篇最后一集：BGP。"]

    def b0(self):
        lab(self)
        self.cli(["PC>ping 8.8.8.8 -t", "From 8.8.8.8: bytes=32 seq=1 ttl=253 time=31 ms", "From 8.8.8.8: bytes=32 seq=2 ttl=253 time=16 ms"], title="PC1", rt=1.0, **TERM)
        self.go(["P1", "SW3", "SW1"], TEAL, rt=0.7, s=0.7)
        self.hold()

    def b1(self):
        self.run(self.N["SW1"].animate.set_opacity(0.25), self.e("SW1", "SW3").animate.set_stroke(REDC, opacity=0.4), self.e("SW1", "SW2").animate.set_stroke(REDC, opacity=0.4), rt=0.5)
        self.cli_add(["Request timeout!", "Request timeout!", "[SW2]VRRP 10: Backup → Master", "From 8.8.8.8: bytes=32 seq=6 ttl=253 time=20 ms"], rt=1.6)
        self.cli_hl(2, color=AMBER)
        self.go(["P1", "SW3", "SW2"], GREENC, rt=0.8, text="恢复", s=0.75)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("对齐 ✓", ["根桥 = Master", "流量一跳到网关"], GREENC), ("错位 ✗", ["根桥 SW1 · Master SW2", "绕行核心互联链路"], REDC)], y=0.5, w=5.0, rt=1.0, body_size=22)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["功能", "关键命令"], [["MST 域", "region-name · instance 1 vlan 10 · active"], ["根桥", "stp instance 1 root primary"],
                                          ["VRRP", "vrrp vrid 10 virtual-ip … · priority 120"], ["上行监视", "vrrp vrid 10 track interface … reduced 30"]],
                   (0, 0.5), PURPLEC, 21, [2.4, 8.2], rt=1.2, rowh=0.55)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 实验篇最终回", (0, 1.8), GREYC, 30)
        self.big("BGP 实验", WHITEC, 72, (0, 0.5))
        self.hold()


CHAPTERS = [E29C0, E29C1, E29C2, E29C3, E29C4]
