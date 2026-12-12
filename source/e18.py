from kit import *

EPN = 18


def ind(l):
    return l.lstrip(" ")


def indent(g, lines, step=0.14):
    for m, l in zip(g, lines):
        m.shift(RIGHT * step * (len(l) - len(l.lstrip(" "))))
    return g


def devs(self, n=4, y=-0.6, label=True):
    nodes = {}
    xs = np.linspace(-4.5, 4.5, n)
    for k, x in enumerate(xs):
        kind = ["router", "switch", "fw", "switch"][k % 4]
        nodes[f"d{k}"] = (kind, f"设备 {k + 1}" if label else None, (x, y), None, 0.8)
    return nodes


class E18C0(Ep):
    CID, EP, HOOK = "e18c0", EPN, True
    TITLE, SHORT = "运维与自动化", "运维与自动化"
    BEATS = ["网络搭好只是开始。时间对不上、日志找不到、故障半夜才发现、上百台设备要一台台改配置……",
             "运维的本事，决定了网络能不能稳定地跑下去。",
             "这一集讲：时间、日志和 SNMP，流量分析，快速故障检测，以及网络自动化。"]

    def b0(self):
        items = [("时间不同步", REDC), ("日志散落各处", AMBER), ("故障发现太晚", PURPLEC), ("手工改 100 台", PINKC)]
        g = VGroup(*[tag(t, c, 26) for t, c in items]).arrange_in_grid(rows=2, cols=2, buff=(0.6, 0.5)).move_to(P(0, 0.6))
        self.run(LaggedStart(*[FadeIn(x, scale=0.7) for x in g], lag_ratio=0.3), rt=1.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("可观测 · 可控 · 可自动化", TEAL, 56, (0, 0.6))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("NTP · Syslog · SNMP", "看得见", TEAL), ("NetFlow · Telemetry", "看得清", AMBER), ("BFD · NQA", "发现得快", PURPLEC), ("NETCONF · Python", "改得快", GREENC)],
                   y=0.5, rt=1.4, head_size=24, body_size=24)
        self.hold()


class E18C1(Ep):
    CID, EP, TITLE = "e18c1", EPN, "第一节 · 时间、日志与 SNMP"
    BEATS = ["第一件事是统一时间。所有设备通过 NTP 向时间服务器同步，用 UDP 123 端口。层级数越小，越接近权威时钟。",
             "时间一致，才能把多台设备的日志串起来排障；证书和认证，也依赖准确的时间。",
             "日志用 Syslog 集中送到日志服务器，分 0 到 7 八个级别：0 是紧急，3 是错误，4 是警告，6 是一般信息，7 是调试。",
             "设备状态靠 SNMP 采集：网管站轮询设备上的代理，读取 MIB 里的数据，比如接口流量和 CPU；出了问题，设备还会主动发 Trap 告警。",
             "SNMP v1 和 v2c 用明文的团体字，相当于明文密码；生产环境建议用 v3，支持认证和加密。"]

    def b0(self):
        self.build({"C": ("server", "原子钟 / GPS · 层级 0", (0, 2.3), AMBER, 0.7), "N": ("server", "NTP 服务器 · 层级 1", (0, 0.9), TEAL, 0.8)} | devs(self, 4, -1.0),
                   [("C", "N")] + [("N", f"d{k}") for k in range(4)], rt=1.0)
        self.go_many([["N", f"d{k}"] for k in range(4)], TEAL, rt=1.0, text="UDP 123", s=0.7)
        self.hold()

    def b1(self):
        for k in range(4):
            self.add(tag("10:23:05", GREENC, 16).next_to(self.N[f"d{k}"], DOWN, buff=0.35))
        self.say("时间一致 → 日志可关联 · 证书可校验", (4.4, 1.6), GREENC, 22, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table("Syslog 级别 · UDP 514", ["级别", "名称", "", "级别", "名称"],
                   [["0", "紧急 Emergency", "", "4", "警告 Warning"], ["1", "告警 Alert", "", "5", "通知 Notice"], ["2", "严重 Critical", "", "6", "信息 Informational"], ["3", "错误 Error", "", "7", "调试 Debug"]],
                   (0, 0.6), AMBER, 21, [0.9, 2.6, 0.4, 0.9, 2.9], rt=1.4, rowh=0.5)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"M": ("server", "网管站 NMS", (-4.6, 0.6), PURPLEC)} | devs(self, 3, 0.6), rt=0.6)
        for k in range(3):
            self.N[f"d{k}"].shift(RIGHT * 1.4)
        self.add(*[self.link("M", f"d{k}") for k in range(3)])
        self.go_many([["M", f"d{k}"] for k in range(3)], PURPLEC, rt=0.8, text="Get · UDP 161", s=0.7)
        self.go(["d1", "M"], REDC, rt=0.8, text="Trap 告警 · UDP 162", s=0.75)
        self.say("MIB：接口流量 · CPU · 内存 …", (0.6, -1.6), GREYC, 22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.table(None, ["版本", "认证", "加密"], [["v1 / v2c", "团体字（明文）", "✗"], ["v3", "用户名 + 认证算法", "✓"]], (0, 0.6), PURPLEC, 24, [2.2, 3.6, 1.6], rt=1.0, rowh=0.6)
        self.say("生产环境用 SNMPv3", (0, -1.0), GREENC, 28, True)
        self.hold()


class E18C2(Ep):
    CID, EP, TITLE = "e18c2", EPN, "第二节 · 流量分析与 Telemetry"
    BEATS = ["SNMP 能告诉你接口有多忙，却不知道是谁在用。",
             "NetFlow，华为叫 NetStream，按五元组统计每一条流：源和目的地址、源和目的端口、协议，再加上字节数和包数，送到分析平台。",
             "这样就能看到谁在占带宽、访问了哪里，也能发现异常的扫描和攻击。",
             "Telemetry 遥测更进一步：设备按秒、甚至更快的频率，主动把结构化数据推送给采集器，取代分钟级的 SNMP 轮询。"]

    def b0(self):
        bar = RoundedRectangle(corner_radius=0.1, width=8, height=0.6).set_stroke(GREYC, 2).move_to(P(0, 1.0))
        fill = Rectangle(width=7.0, height=0.5).set_fill(REDC, 0.8).set_stroke(width=0).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.05)
        self.run(Create(bar), GrowFromEdge(fill, LEFT), rt=0.8)
        self.say("出口 90% 占用 · 但是谁？", (0, -0.2), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table("NetFlow / NetStream 流记录", ["源 IP", "目的 IP", "源端口", "目的端口", "协议", "字节数"],
                   [["10.1.20.15", "203.0.113.8", "51234", "443", "TCP", "8.2 GB"], ["10.1.10.7", "198.51.100.3", "6881", "6881", "UDP", "3.1 GB"]],
                   (0, 0.6), AMBER, 20, [1.9, 2.1, 1.3, 1.4, 1.0, 1.4], rt=1.2, rowh=0.55)
        self.hold()

    def b2(self):
        top = VGroup(*[VGroup(T(n, 20, WHITEC), Rectangle(width=w, height=0.32).set_fill(c, 0.85).set_stroke(width=0)).arrange(RIGHT, buff=0.2)
                       for n, w, c in [("视频下载", 4.0, REDC), ("P2P", 2.4, AMBER), ("办公系统", 1.0, TEAL)]]).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(P(0, -1.6))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in top], lag_ratio=0.2), rt=0.9)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"M": ("server", "采集器", (-4.6, 0.6), PURPLEC)} | devs(self, 3, 0.6, False), rt=0.6)
        for k in range(3):
            self.N[f"d{k}"].shift(RIGHT * 1.4)
        self.add(*[self.link("M", f"d{k}") for k in range(3)])
        for _ in range(3):
            self.go_many([[f"d{k}", "M"] for k in range(3)], GREENC, rt=0.45, s=0.65)
        self.say("推模式 · 秒级 · 结构化（gRPC）", (0.6, -1.4), GREENC, 24, True)
        self.say("vs SNMP：拉模式 · 分钟级", (0.6, -2.1), GREYC, 22)
        self.hold()


class E18C3(Ep):
    CID, EP, TITLE = "e18c3", EPN, "第三节 · BFD 与 NQA"
    BEATS = ["路由协议发现邻居故障，往往要几十秒，比如 OSPF 默认要等 40 秒。对业务来说，太慢了。",
             "BFD，双向转发检测，是一个极轻量的探测协议，毫秒级就能发现链路或邻居故障。",
             "BFD 本身不做决策，它把检测结果通知给 OSPF、BGP、静态路由和 VRRP，让它们立刻切换。",
             "NQA，思科叫 IP SLA，则是主动探测质量：时延、抖动、丢包，甚至 HTTP 和 DNS 是否正常。",
             "第 10 集里的双出口自动切换，就是用 NQA 联动静态路由实现的。"]

    def pair(self):
        self.build({"A": ("router", "R1", (-3.6, 0.8), None, 1.1), "B": ("router", "R2", (3.6, 0.8), None, 1.1), "M": ("switch", "中间设备", (0, 0.8), None, 0.8)},
                   [("A", "M"), ("M", "B")], rt=0.6)

    def b0(self):
        self.pair()
        self.cross("M", "B", rt=0.3)
        t = tag("OSPF 等待中 … 40 秒", REDC, 26).move_to(P(0, -0.8))
        self.run(FadeIn(t), rt=0.4)
        self.say("A 与 B 不直连：链路断了 A 却感知不到", (0, 2.4), AMBER, 22, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.pair()
        for _ in range(3):
            self.go_many([["A", "M", "B"], ["B", "M", "A"]], GREENC, rt=0.35, text="BFD", s=0.65)
        self.cross("M", "B", rt=0.3)
        self.say("毫秒级发现故障", (0, -0.8), GREENC, 30, True)
        self.hold()

    def b2(self):
        g = VGroup(*[tag(t, c, 22) for t, c in [("OSPF", AMBER), ("BGP", PINKC), ("静态路由", TEAL), ("VRRP", PURPLEC)]]).arrange(RIGHT, buff=0.3).move_to(P(0, -2.0))
        ar = Arrow(P(0, -1.2), P(0, -1.65), color=GREENC, buff=0)
        self.run(GrowArrow(ar), LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.15), rt=0.8)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"R": ("router", "出口路由器", (-3.6, 0.6)), "I": ("cloud", "Internet", (0.6, 0.6), None, 0.9), "W": ("server", "探测目标", (4.4, 0.6))},
                   [("R", "I"), ("I", "W")], rt=0.6)
        self.go(["R", "I", "W"], AMBER, rt=0.8, text="ICMP / HTTP / DNS 探测", s=0.8)
        self.go(["W", "I", "R"], AMBER, rt=0.8, s=0.8)
        self.table(None, ["时延", "抖动", "丢包"], [["23 ms", "2 ms", "0%"]], (0, -1.5), AMBER, 22, [1.6, 1.6, 1.6], rt=0.6, rowh=0.45)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"R": ("router", "出口", (-2.4, 0.4)), "T": ("cloud", "电信", (2.6, 1.6), TEAL, 0.75), "U": ("cloud", "联通", (2.6, -0.8), AMBER, 0.75)},
                   [("R", "T", TEAL, 4), ("R", "U", AMBER, 4)], rt=0.6)
        self.go(["R", "T"], TEAL, rt=0.5, text="NQA", s=0.75)
        self.cross("R", "T", rt=0.3)
        self.go(["R", "U"], AMBER, rt=0.8, text="静态路由切换", s=0.8)
        self.say("回顾第 10 集", (-4.6, 2.4), GREYC, 22)
        self.hold()


class E18C4(Ep):
    CID, EP, TITLE = "e18c4", EPN, "第四节 · NETCONF、YANG 与自动化"
    BEATS = ["一百台设备改同一条配置，一台台登录敲命令，又慢又容易出错。",
             "NETCONF 是标准的网络配置协议，基于 SSH，端口 830，用结构化的 XML 来读写配置。",
             "它支持事务：先把配置写进候选配置库，校验无误再一次性提交，出了错还能整体回滚。",
             "配置的数据结构由 YANG 模型来定义，就像一份规范的表格模板，机器能直接读懂。",
             "再用 Python 配合 Netmiko、ncclient 这些库，就能批量下发配置、自动巡检和备份。",
             "再往前一步是 SDN：控制器集中管理整网，管理员只表达意图，控制器自动计算并下发配置。",
             "从第一集的 VLAN，到今天的自动化，网络的骨架和血肉都讲完了。进阶篇到此结束，感谢一路陪伴。"]

    def b0(self):
        g = VGroup(*[i_switch(s=0.45).move_to(P(-5.4 + (k % 10) * 1.2, 1.8 - (k // 10) * 0.7)) for k in range(40)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.02), rt=1.0)
        self.build({"E": ("pc", "工程师", (0, -1.4), AMBER)}, rt=0.3)
        for k in (0, 1, 2):
            self.go([self.c("E"), g[k].get_center()], AMBER, rt=0.5, text="手敲", s=0.6)
        self.say("还剩 97 台 …", (3.2, -1.4), REDC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        xml = VGroup(*[T(ind(l), 22, c) for l, c in [("<config>", TEAL), ("  <interfaces>", TEAL), ("    <interface>", TEAL), ("      <name>GE0/0/1</name>", WHITEC),
                                                ("      <description>To-Core</description>", WHITEC), ("    </interface>", TEAL), ("  </interfaces>", TEAL), ("</config>", TEAL)]]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        indent(xml, ["<config>", "  <interfaces>", "    <interface>", "      <name>", "      <description>", "    </interface>", "  </interfaces>", "</config>"])
        box = SurroundingRectangle(xml, buff=0.3, corner_radius=0.15).set_fill(PANEL, 0.95).set_stroke(TEAL, 2)
        VGroup(box, xml).move_to(P(-2.4, 0.4))
        self.run(FadeIn(box), LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in xml], lag_ratio=0.08), rt=1.2)
        self.say("NETCONF", (3.4, 1.4), TEAL, 44, True)
        self.say("SSH · 端口 830 · XML", (3.4, 0.4), WHITEC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        st = [("编辑候选库 candidate", AMBER), ("校验 validate", PURPLEC), ("提交 commit → running", GREENC)]
        g = VGroup(*[tag(t, c, 24) for t, c in st]).arrange(RIGHT, buff=0.5).move_to(P(0, 1.0))
        ars = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.08, color=GREYC) for k in range(2)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.3), Create(ars), rt=1.0)
        rb = CurvedArrow(g[2].get_bottom() + DOWN * 0.1, g[0].get_bottom() + DOWN * 0.1, angle=-PI / 4, color=REDC)
        self.run(Create(rb), FadeIn(T("出错 → 整体回滚", 22, REDC, True).move_to(P(0, -1.0))), rt=0.7)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        lines = ["container interfaces {", "  list interface {", "    key \"name\";", "    leaf name        { type string; }", "    leaf description { type string; }", "    leaf enabled     { type boolean; }", "  }", "}"]
        code = VGroup(*[T(ind(l), 22, PURPLEC if "{" in l and "leaf" not in l else WHITEC) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        indent(code, lines)
        box = SurroundingRectangle(code, buff=0.3, corner_radius=0.15).set_fill(PANEL, 0.95).set_stroke(PURPLEC, 2)
        VGroup(box, code).move_to(P(-2.0, 0.4))
        self.run(FadeIn(box), LaggedStart(*[FadeIn(l) for l in code], lag_ratio=0.08), rt=1.2)
        self.say("YANG：数据模型", (3.8, 1.0), PURPLEC, 34, True)
        self.say("规定能配什么、什么类型", (3.8, 0.1), WHITEC, 22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        code = ["from netmiko import ConnectHandler", "for ip in devices:", "    conn = ConnectHandler(device_type=\"huawei\", host=ip, ...)", "    conn.send_config_set([\"ntp-service unicast-server 10.0.0.1\"])",
                "    backup = conn.send_command(\"display current-configuration\")"]
        g = VGroup(*[T(ind(l), 20, GREENC if l.startswith(("from", "for")) else WHITEC) for l in code]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        indent(g, code, 0.1)
        box = SurroundingRectangle(g, buff=0.3, corner_radius=0.15).set_fill(PANEL, 0.95).set_stroke(GREENC, 2)
        VGroup(box, g).move_to(P(0, 1.0))
        self.run(FadeIn(box), LaggedStart(*[FadeIn(l) for l in g], lag_ratio=0.1), rt=1.2)
        self.say("批量配置 · 自动巡检 · 配置备份", (0, -1.4), GREENC, 26, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.build({"C": ("server", "SDN 控制器", (0, 1.9), GREENC), "U": ("pc", "管理员：我要 A 到 B 走低时延", (-4.4, 1.9), AMBER)} | devs(self, 4, -1.0, False),
                   [("U", "C")] + [("C", f"d{k}") for k in range(4)], rt=0.9)
        self.go(["U", "C"], AMBER, rt=0.6, text="意图", s=0.8)
        self.go_many([["C", f"d{k}"] for k in range(4)], GREENC, rt=0.9, text="自动下发", s=0.7)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        eps = ["13 MPLS VPN", "14 QoS", "15 组播", "16 GRE/IPsec", "17 数据中心", "18 运维自动化"]
        g = VGroup(*[tag(e, [TEAL, AMBER, PURPLEC, GREENC, BLUEC, PINKC][k], 22) for k, e in enumerate(eps)]).arrange_in_grid(rows=2, cols=3, buff=(0.4, 0.35)).move_to(P(0, -0.2))
        self.say("网络从入门到精通 · 进阶篇", (0, 2.1), WHITEC, 40, True)
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.12), rt=1.5)
        self.hold()


CHAPTERS = [E18C0, E18C1, E18C2, E18C3, E18C4]
