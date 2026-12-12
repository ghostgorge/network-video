from kit import *

EPN = 25


def lab(self, rt=0.7, extra=False):
    nodes = {"R1": ("router", None, (-4.7, 1.7), AMBER, 0.85), "SW": ("switch", None, (-4.7, 0.3), BLUEC, 0.8),
             "P1": ("pc", "PC1 .1", (-6.0, -1.2), TEAL, 0.7), "P2": ("pc", "PC2 .2", (-3.4, -1.2), TEAL, 0.7)}
    links = [("R1", "SW"), ("SW", "P1"), ("SW", "P2")]
    self.build(nodes, links, rt=rt)
    self.add(T("R1 · .254", 18, GREYC).next_to(self.N["R1"], RIGHT, buff=0.15), T("SW1", 18, GREYC).next_to(self.N["SW"], RIGHT, buff=0.15))


class E25C0(Ep):
    CID, EP, HOOK = "e25c0", EPN, True
    TITLE, SHORT = "实验篇 · 环境搭建与基础配置", "实验 · 基础配置"
    BEATS = ["前面二十四集讲的是原理。从这一集开始，我们动手。",
             "实验篇用华为 eNSP 模拟器，把每个知识点真正配一遍：敲得出来，看得见结果，验证得通。",
             "这一集：搭建实验环境、命令行视图、设备基础配置，以及 SSH 远程登录。"]

    def b0(self):
        self.big("原理 → 动手", AMBER, 80, (0, 0.6))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lab(self)
        self.cli(["<Huawei>system-view", "[Huawei]sysname R1", "[R1]interface GigabitEthernet0/0/0", "[R1-GigabitEthernet0/0/0]ip address 192.168.1.254 24"],
                 pos=(2.3, 0.4), w=8.6, rows=6, title="R1 · eNSP", rt=1.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("实验环境", "eNSP", TEAL), ("命令行视图", "用户 / 系统 / 接口", AMBER), ("基础配置", "命名 · 地址 · 保存", PURPLEC), ("远程登录", "SSH", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E25C1(Ep):
    CID, EP, TITLE = "e25c1", EPN, "第一节 · 实验环境"
    BEATS = ["eNSP 是华为免费的网络模拟器：拖出路由器、交换机和 PC，连好线直接启动，里面跑的是真实的 VRP 系统。",
             "它依赖 VirtualBox 和 WinPcap，建议使用官方推荐的版本组合。走思科方向，可以用 GNS3 或 Packet Tracer，思路完全一样。",
             "本集拓扑很简单：一台路由器 R1，一台交换机 SW1，两台 PC。",
             "养成习惯：先规划好设备名、接口和地址，写成一张表，再动手敲命令，实验会顺利很多。"]

    def b0(self):
        pal = RoundedRectangle(corner_radius=0.15, width=2.4, height=4.0).set_fill(PANEL, 0.95).set_stroke(GREYC, 2).move_to(P(-5.2, 0.4))
        items = VGroup(*[ICON[k](None, s=0.55) for k in ("router", "switch", "pc", "server", "cloud")]).arrange(DOWN, buff=0.22).move_to(pal)
        self.run(FadeIn(pal), LaggedStart(*[FadeIn(x) for x in items], lag_ratio=0.15), FadeIn(T("设备面板", 18, GREYC).next_to(pal, UP, buff=0.08)), rt=0.9)
        canvas = RoundedRectangle(corner_radius=0.15, width=8.6, height=4.0).set_fill("#0A0F1A", 0.9).set_stroke(GREYC, 2).move_to(P(1.6, 0.4))
        self.run(FadeIn(canvas), rt=0.3)
        r = items[0].copy()
        self.run(r.animate.move_to(P(0.0, 1.3)).scale(1.4), rt=0.7)
        sw = items[1].copy()
        self.run(sw.animate.move_to(P(2.8, 1.3)).scale(1.4), rt=0.6)
        ln = Line(P(0.4, 1.3), P(1.8, 1.3), color=GREYC, stroke_width=3)
        self.run(Create(ln), rt=0.3)
        self.run(FadeIn(tag("▶ 启动", GREENC, 20).move_to(P(1.6, -0.8))), rt=0.3)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("华为方向", ["eNSP", "VirtualBox + WinPcap"], AMBER), ("思科方向", ["GNS3 · Packet Tracer", "EVE-NG"], TEAL)], y=0.5, w=5.0, rt=1.0, body_size=22)
        self.say("工具不同 · 思路一样", (0, -1.4), GREENC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        nodes = {"R1": ("router", "R1", (0, 1.8), AMBER), "SW": ("switch", "SW1", (0, 0.4), BLUEC), "P1": ("pc", "PC1", (-2.6, -1.0), TEAL), "P2": ("pc", "PC2", (2.6, -1.0), TEAL)}
        self.build(nodes, [("R1", "SW"), ("SW", "P1"), ("SW", "P2")], rt=0.9)
        self.ptag("R1", "SW", "GE0/0/0", AMBER, 0.5, 0.9)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table("地址规划", ["设备", "接口", "地址", "网关"], [["R1", "GE0/0/0", "192.168.1.254/24", "—"], ["PC1", "Ethernet0/0/1", "192.168.1.1/24", ".254"],
                                                         ["PC2", "Ethernet0/0/1", "192.168.1.2/24", ".254"]],
                   (0, 0.4), TEAL, 22, [1.6, 2.8, 3.4, 1.4], rt=1.2, rowh=0.55)
        self.hold()


class E25C2(Ep):
    CID, EP, TITLE = "e25c2", EPN, "第二节 · 命令行视图"
    BEATS = ["设备启动后进入用户视图，提示符是尖括号，只能查看，不能修改配置。",
             "输入 system-view 进入系统视图，提示符变成方括号；再用 interface 进入接口视图，就可以配置具体接口了。",
             "quit 退回上一级，return 直接回到用户视图。",
             "记不住命令没关系：敲一半按 Tab 自动补全，输入问号就能看到可用的命令和参数。"]

    def ladder(self):
        g = VGroup(*[tag(t, c, 22) for t, c in [("<R1>  用户视图 · 只看", TEAL), ("[R1]  系统视图 · 全局配置", AMBER), ("[R1-GigabitEthernet0/0/0]  接口视图", PURPLEC)]])
        g.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(P(-4.3, 0.4))
        return g

    def b0(self):
        self.cli(["<R1>display version", "Huawei Versatile Routing Platform Software", "VRP (R) software, Version 5.130", "<R1>"], pos=(2.4, 0.4), w=8.4, rows=6, title="R1", rt=1.2)
        self.say("< > 用户视图", (-4.6, 0.4), TEAL, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        lad = self.ladder()
        self.run(FadeIn(lad[0]), rt=0.3)
        self.cli(["<R1>system-view", "[R1]interface GigabitEthernet 0/0/0", "[R1-GigabitEthernet0/0/0]"], pos=(3.7, 0.4), w=6.4, rows=6, title="R1", rt=0.8)
        self.run(FadeIn(lad[1], shift=DOWN * 0.2), rt=0.4)
        self.run(FadeIn(lad[2], shift=DOWN * 0.2), rt=0.4)
        self.hold()

    def b2(self):
        self.cli_add(["[R1-GigabitEthernet0/0/0]quit", "[R1]return", "<R1>"], rt=0.9)
        self.say("quit ↑ 一级    return ⇈ 用户视图", (-4.3, -1.6), GREENC, 22, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cli(["[R1]disp<Tab>", "[R1]display", "[R1]display ip ?", "  interface        Interface status and configuration", "  routing-table    IP routing table",
                  "  statistics       IP statistics"], pos=(0, 0.4), w=10.4, rows=7, title="Tab 补全 · ? 帮助", rt=1.6)
        self.hold()


class E25C3(Ep):
    CID, EP, TITLE = "e25c3", EPN, "第三节 · 基础配置"
    BEATS = ["第一步，改设备名：sysname R1，提示符马上就变了。",
             "第二步，配接口地址：进入 GE0/0/0，配置 192.168.1.254，掩码 24 位，再用 display ip interface brief 确认接口是 up 状态。",
             "第三步，在 PC 上配好地址和网关，从 PC ping 网关。能通，说明链路和地址都没问题。",
             "最后一定要保存：在用户视图输入 save，按 y 确认。不保存的话，设备一重启，配置就全没了。"]

    def b0(self):
        lab(self, 0.6)
        self.cli(["<Huawei>system-view", "[Huawei]sysname R1", "[R1]"], pos=(2.4, 0.4), w=8.4, rows=8, title="R1", rt=0.9)
        self.cli_hl(1, color=AMBER)
        self.hold()

    def b1(self):
        self.cli_add(["[R1]interface GigabitEthernet 0/0/0", "[R1-GigabitEthernet0/0/0]ip address 192.168.1.254 24", "[R1-GigabitEthernet0/0/0]quit",
                      "[R1]display ip interface brief", "GE0/0/0     192.168.1.254/24    up    up"], rt=1.8)
        self.cli_hl(1)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        lab(self, 0.5)
        self.cli(["PC>ipconfig", "IPv4 address......: 192.168.1.1", "Gateway...........: 192.168.1.254", "PC>ping 192.168.1.254",
                  "From 192.168.1.254: bytes=32 seq=1 ttl=255 time=31 ms", "From 192.168.1.254: bytes=32 seq=2 ttl=255 time=16 ms"],
                 pos=(2.4, 0.4), w=8.4, rows=8, title="PC1", rt=1.6)
        self.go(["P1", "SW", "R1"], GREENC, rt=0.8, text="ping", s=0.7)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cli(["<R1>save", "  The current configuration will be written to the device.", "  Are you sure to continue?[Y/N]y", "  Save the configuration successfully."],
                 pos=(0, 0.9), w=10.0, rows=5, title="R1", rt=1.2)
        self.cli_hl(1)
        self.say("不保存 = 重启即丢失", (0, -1.6), REDC, 28, True)
        self.hold()


class E25C4(Ep):
    CID, EP, TITLE = "e25c4", EPN, "第四节 · SSH 远程登录与小结"
    BEATS = ["实际工作中不会每次都插 Console 线，而是远程登录。Telnet 是明文的，现在都用 SSH。",
             "配置分三块：先生成 RSA 密钥对，开启 SSH 服务；再在 AAA 里创建用户，设置密码、权限级别和 SSH 服务类型；最后让 VTY 界面使用 AAA 认证，只允许 SSH 协议。",
             "测试时，可以在另一台路由器上执行 stelnet 命令登录；也可以用 Cloud 把实验网桥接到自己的电脑，用 PuTTY 登录。",
             "几个常用的查看命令：display current-configuration 看当前配置，display interface 看接口详情，display ip routing-table 看路由表。",
             "小结：用户视图看，系统视图改，接口视图配接口；改完记得保存，远程管理用 SSH。",
             "下一集实验：VLAN、Trunk 与 VLAN 间路由。"]

    def b0(self):
        self.build({"A": ("pc", "管理员", (-4.6, 0.4)), "R": ("router", "R1", (4.6, 0.4), AMBER)}, [("A", "R")], rt=0.5)
        self.go(["A", "R"], REDC, rt=0.7, text="Telnet · 明文", s=1.0)
        self.go(["A", "R"], GREENC, rt=0.7, text="SSH · 加密", s=1.0)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cli(["[R1]rsa local-key-pair create", "[R1]stelnet server enable", "[R1]aaa", "[R1-aaa]local-user admin password irreversible-cipher Huawei@123",
                  "[R1-aaa]local-user admin privilege level 15", "[R1-aaa]local-user admin service-type ssh", "[R1-aaa]quit",
                  "[R1]ssh user admin authentication-type password", "[R1]user-interface vty 0 4", "[R1-ui-vty0-4]authentication-mode aaa",
                  "[R1-ui-vty0-4]protocol inbound ssh"], pos=(0, 0.4), w=11.6, rows=11, size=17, title="R1 · SSH", rt=3.2, lh=0.36)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"C": ("router", "R2 · 客户端", (-4.8, 0.4), TEAL, 0.85), "R": ("router", "R1", (-1.6, 0.4), AMBER, 0.85)}, [("C", "R")], rt=0.4)
        self.cli(["[R2]stelnet 192.168.1.254", "Please input the username:admin", "Enter password:", "<R1>"], pos=(3.4, 0.4), w=6.4, rows=5, title="R2", rt=1.0)
        self.say("或：Cloud 桥接 → 电脑上用 PuTTY", (-3.2, -1.4), GREYC, 22, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["命令", "看什么"], [["display current-configuration", "当前全部配置"], ["display interface GE0/0/0", "接口状态 · 收发统计"],
                                            ["display ip interface brief", "接口地址一览"], ["display ip routing-table", "路由表"]],
                   (0, 0.6), AMBER, 22, [5.6, 3.6], rt=1.2, rowh=0.55)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("< >", ["用户视图 · 查看"], TEAL), ("[ ]", ["系统 / 接口视图 · 配置"], AMBER), ("save", ["一定要保存"], REDC), ("SSH", ["远程管理"], GREENC)],
                   y=0.3, rt=1.4, head_size=32, body_size=21)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集实验", (0, 1.8), GREYC, 30)
        self.big("VLAN · Trunk · VLAN 间路由", WHITEC, 58, (0, 0.5))
        self.hold()


CHAPTERS = [E25C0, E25C1, E25C2, E25C3, E25C4]
