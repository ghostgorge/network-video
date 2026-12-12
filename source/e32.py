from kit import *

EPN = 32
TERM = dict(pos=(2.9, 0.45), w=7.8, rows=8)


def steps_bar(self, k):
    names = ["现象", "排查", "根因", "修复"]
    g = VGroup(*[tag(n, [REDC, AMBER, PURPLEC, GREENC][i], 18, 0.35 if i == k else 0.05) for i, n in enumerate(names)]).arrange(RIGHT, buff=0.2).move_to(P(-4.3, 2.55))
    for i, x in enumerate(g):
        x.set_opacity(1 if i == k else 0.35)
    self.add(g)
    return g


def storm_lab(self, rt=0.7):
    nodes = {"SW": ("switch", None, (-4.3, 1.1), BLUEC, 0.85), "A": ("pc", None, (-6.0, -0.8), TEAL, 0.6), "B": ("pc", None, (-4.3, -0.8), TEAL, 0.6), "C": ("pc", None, (-2.6, -0.8), TEAL, 0.6)}
    self.build(nodes, [("SW", "A"), ("SW", "B"), ("SW", "C")], rt=rt)
    self.add(T("接入交换机", 17, GREYC).next_to(self.N["SW"], UP, buff=0.08))


class E32C0(Ep):
    CID, EP, HOOK = "e32c0", EPN, True
    TITLE, SHORT = "排错篇 · 二层故障", "排错 · 二层"
    BEATS = ["二层故障最大的特点：来得快，范围大。一个环路，几秒钟就能让整栋楼断网。",
             "这一集用四个真实场景练手：广播风暴、VLAN 不通、MAC 地址漂移、端口异常。",
             "每个场景都按四步走：现象、排查、根因、修复。"]

    def b0(self):
        storm_lab(self)
        self.flood("SW", REDC, rt=0.8)
        self.flood("SW", REDC, rt=0.6)
        self.say("几秒钟 · 整栋楼断网", (2.6, 0.5), REDC, 32, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("广播风暴", "环路", REDC), ("VLAN 不通", "Trunk 放行", AMBER), ("MAC 漂移", "环路 / 私接", PURPLEC), ("端口异常", "双工 · 错包", TEAL)], y=0.5, rt=1.3, head_size=30)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        g = VGroup(*[tag(n, c, 30) for n, c in [("现象", REDC), ("排查", AMBER), ("根因", PURPLEC), ("修复", GREENC)]]).arrange(RIGHT, buff=0.8).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.1, color=GREYC) for k in range(3)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.2), rt=1.2)
        self.hold()


class E32C1(Ep):
    CID, EP, TITLE = "e32c1", EPN, "第一节 · 场景一：广播风暴"
    BEATS = ["现象：整层楼突然全部断网，交换机所有指示灯疯狂闪烁，登录设备也非常卡。",
             "排查：display interface 看到广播报文数量猛增，端口利用率接近百分之百；display cpu-usage 显示 CPU 也被打满了。",
             "根因：有人把一根网线的两头，插在了同一台交换机上，而这台接入交换机没有开启生成树。",
             "修复：先拔掉环路线缆止血；再开启 STP，接终端的端口设为边缘端口，开启 BPDU 保护，还可以配合广播风暴抑制。"]

    def b0(self):
        steps_bar(self, 0)
        storm_lab(self)
        for _ in range(2):
            self.flood("SW", REDC, rt=0.6)
        self.say("全部断网 · 指示灯狂闪", (2.6, 0.5), REDC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        storm_lab(self, 0.4)
        self.cli(["[SW1]display interface GigabitEthernet 0/0/1", "  Input bandwidth utilization : 99.8%", "  Broadcast : 18233521   ↑↑↑", "[SW1]display cpu-usage",
                  "  CPU Usage : 98%"], title="SW1", rt=1.4, **TERM)
        self.cli_hl(3, color=REDC)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        storm_lab(self, 0.4)
        lp = ArcBetweenPoints(self.c("SW") + RIGHT * 0.5 + DOWN * 0.2, self.c("SW") + RIGHT * 0.75 + DOWN * 0.2, angle=-PI * 1.6, color=REDC, stroke_width=5)
        self.run(Create(lp), rt=0.6)
        self.say("同一台交换机 · 两头都插上", (2.6, 0.9), REDC, 28, True)
        self.say("且未开启 STP", (2.6, 0.0), AMBER, 28, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps_bar(self, 3)
        storm_lab(self, 0.4)
        self.cli(["! 1. 拔线止血", "[SW1]stp enable", "[SW1]stp bpdu-protection", "[SW1-GigabitEthernet0/0/2]stp edged-port enable",
                  "[SW1-GigabitEthernet0/0/2]broadcast-suppression 5"], title="SW1", rt=1.6, **TERM)
        self.go_many([["SW", "A"], ["SW", "B"], ["SW", "C"]], GREENC, rt=0.6, s=0.6)
        self.hold()


class E32C2(Ep):
    CID, EP, TITLE = "e32c2", EPN, "第二节 · 场景二：跨交换机同 VLAN 不通"
    BEATS = ["现象：新开通的 VLAN 30，同一台交换机下的电脑互相能通，跨到另一台交换机就不通。",
             "排查：两边 display vlan 都有 VLAN 30，端口也划对了；再看互联口的 display port vlan，Trunk 允许列表里没有 30。",
             "根因：Trunk 没有放行 VLAN 30。这是二层故障里最常见的一种。",
             "修复：在两端 Trunk 上放行 VLAN 30。顺便检查两端的 PVID 是否一致，否则不带标签的流量会跑进错误的 VLAN。"]

    def lab(self, rt=0.7):
        nodes = {"S1": ("switch", None, (-5.4, 1.0), BLUEC, 0.75), "S2": ("switch", None, (-2.9, 1.0), BLUEC, 0.75),
                 "A": ("pc", "A · V30", (-6.0, -0.8), PURPLEC, 0.6), "B": ("pc", "B · V30", (-4.8, -0.8), PURPLEC, 0.6), "C": ("pc", "C · V30", (-2.9, -0.8), PURPLEC, 0.6)}
        self.build(nodes, [("S1", "S2", AMBER, 5), ("S1", "A"), ("S1", "B"), ("S2", "C")], rt=rt)
        self.add(T("SW1", 17, GREYC).next_to(self.N["S1"], UP, buff=0.08), T("SW2", 17, GREYC).next_to(self.N["S2"], UP, buff=0.08))

    def b0(self):
        steps_bar(self, 0)
        self.lab()
        self.go(["A", "S1", "B"], GREENC, rt=0.7, text="✓", s=0.6)
        self.go(["A", "S1", self.c("S1") + RIGHT * 0.9], REDC, rt=0.6, s=0.6)
        self.run(FadeIn(Cross(scale_factor=0.16, stroke_color=REDC).move_to(self.c("S1") + RIGHT * 1.1)), rt=0.3)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        self.lab(0.4)
        self.cli(["[SW1]display vlan 30", "  30   common   UT:GE0/0/1(U)  GE0/0/2(U)", "[SW1]display port vlan GigabitEthernet 0/0/24", "  GE0/0/24   trunk   1   1 10 20"],
                 title="SW1", rt=1.3, **TERM)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        steps_bar(self, 2)
        self.ptag("S1", "S2", "allow: 1 10 20 · 没有 30", REDC, 0.5, 1.0)
        self.hold()

    def b3(self):
        steps_bar(self, 3)
        self.cli_add(["[SW1-GigabitEthernet0/0/24]port trunk allow-pass vlan 30", "! SW2 同样放行；两端 PVID 保持一致"], rt=0.8)
        self.go(["A", "S1", "S2", "C"], GREENC, rt=0.9, text="✓", s=0.6)
        self.hold()


class E32C3(Ep):
    CID, EP, TITLE = "e32c3", EPN, "第三节 · 场景三：MAC 地址漂移"
    BEATS = ["现象：网络时断时续，日志里不停出现 MAC 地址漂移的告警。",
             "排查：display mac-address flapping record，看到同一个 MAC 在两个端口之间来回跳。",
             "根因有两种可能：一是存在环路，报文从两个方向回到交换机；二是有人私接了设备，或者地址被仿冒。",
             "修复：找到漂移涉及的两个端口，顺着线查到环路点或私接设备。还可以配置漂移检测，发现后自动关闭端口，作为保护。"]

    def lab(self, rt=0.7):
        nodes = {"SW": ("switch", None, (-4.3, 1.4), BLUEC, 0.85), "P": ("pc", "5489-98a1-0001", (-5.8, -0.6), TEAL, 0.6), "H": ("switch", "私接 HUB？", (-2.8, -0.6), REDC, 0.55)}
        self.build(nodes, [("SW", "P"), ("SW", "H", REDC)], rt=rt)
        self.add(T("GE0/0/1", 16, GREYC).move_to(self.ppos("SW", "P", 0.45, -0.5)), T("GE0/0/5", 16, GREYC).move_to(self.ppos("SW", "H", 0.45, 0.5)))

    def b0(self):
        steps_bar(self, 0)
        self.lab()
        self.cli(["%MAC/4/MAC_FLAPPING: MAC 5489-98a1-0001 VLAN 10", "  is flapping between GE0/0/1 and GE0/0/5"], title="日志", rt=0.9, **TERM)
        self.hold()

    def b1(self):
        steps_bar(self, 1)
        self.cli_add(["[SW1]display mac-address flapping record", "  VLAN  MAC-Address      Orig-Port  Move-Port  MoveNum", "  10    5489-98a1-0001   GE0/0/1    GE0/0/5    152"], rt=1.1)
        self.cli_hl(1, color=REDC)
        dot = Dot(radius=0.12, color=AMBER).move_to(self.c("P"))
        self.add(dot)
        for tgt in ("H", "P", "H"):
            self.run(dot.animate.move_to(self.c(tgt)), rt=0.3)
        self.remove(dot)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        self.cards([("环路", ["报文从两个方向", "回到交换机"], REDC), ("私接 / 仿冒", ["HUB · 无线路由", "伪造 MAC"], AMBER)], y=0.3, w=4.6, rt=1.0, body_size=22)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps_bar(self, 3)
        self.lab(0.4)
        self.cli(["! 顺着 GE0/0/5 查线 → 发现私接 HUB", "[SW1-GigabitEthernet0/0/5]mac-address flapping", "    action error-down", "[SW1]error-down auto-recovery cause", "    mac-address-flapping interval 300"],
                 title="SW1", rt=1.2, **TERM)
        self.cross("SW", "H")
        self.hold()


class E32C4(Ep):
    CID, EP, TITLE = "e32c4", EPN, "第四节 · 场景四：端口异常与小结"
    BEATS = ["现象：某个用户网速特别慢、丢包严重，可链路一直是 up。",
             "排查：display interface 看到 CRC 错包不断增长；再看双工：一端是自协商千兆全双工，另一端被强制成了百兆半双工。",
             "根因：两端速率双工不匹配，也可能是线缆、水晶头质量差。修复：两端统一自协商，必要时更换线缆，再观察错包计数不再增长。",
             "小结：二层排查四问：有没有环路？VLAN 放没放行？MAC 稳不稳定？物理口干不干净？",
             "下一集排错篇：三层故障。"]

    def b0(self):
        steps_bar(self, 0)
        self.build({"P": ("pc", "用户", (-5.8, 0.6), TEAL, 0.7), "SW": ("switch", "GE0/0/3 · up", (-3.0, 0.6), BLUEC, 0.8)}, [("P", "SW")], rt=0.5)
        self.go(["P", "SW"], AMBER, rt=1.4, text="慢…", s=0.8, rf=linear)
        self.say("链路 up · 但慢且丢包", (2.6, 0.5), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        self.build({"P": ("pc", "用户 · 1000M 全双工", (-5.6, 0.6), TEAL, 0.7), "SW": ("switch", "100M 半双工", (-3.0, 0.6), REDC, 0.8)}, [("P", "SW", REDC)], rt=0.4)
        self.cli(["[SW1]display interface GigabitEthernet 0/0/3", "  Speed : 100,  Duplex : HALF,  Negotiation : DISABLE", "  CRC : 25638   ↑", "  Input error : 31207"], title="SW1", rt=1.3, **TERM)
        self.cli_hl(3, color=REDC)
        self.cli_hl(2, color=REDC)
        self.hold()

    def b2(self):
        steps_bar(self, 3)
        self.cli_add(["[SW1-GigabitEthernet0/0/3]negotiation auto", "! 更换跳线后观察", "  CRC : 25638   (不再增长)"], rt=1.0)
        self.cli_hl(1)
        self.paint("P", "SW", GREENC)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("环路？", ["STP · 边缘端口"], REDC), ("放行？", ["allow-pass vlan"], AMBER), ("MAC 稳？", ["flapping record"], PURPLEC), ("物理口？", ["CRC · 双工"], TEAL)],
                   y=0.4, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 排错篇", (0, 1.8), GREYC, 30)
        self.big("三层故障", WHITEC, 72, (0, 0.5))
        self.hold()


CHAPTERS = [E32C0, E32C1, E32C2, E32C3, E32C4]
