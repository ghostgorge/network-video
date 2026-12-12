from kit import *

EPN = 41


class E41C0(Ep):
    CID, EP, HOOK = "e41c0", EPN, True
    TITLE, SHORT = "对比篇 · OSPF vs IS-IS", "对比 · OSPF vs IS-IS"
    BEATS = ["企业网几乎都用 OSPF，运营商骨干网却偏爱 IS-IS。同样是链路状态协议，为什么会这样分工？",
             "它们的核心算法一模一样，都是 SPF；真正的差别，在封装、区域设计和扩展方式上。",
             "这一集逐项对比：协议基础、区域设计、扩展能力，最后给出选型建议。"]

    def b0(self):
        self.vs("OSPF", ["企业园区", "数据中心"], "IS-IS", ["运营商骨干", "大型 IP 承载网"], lc=TEAL, rc=PURPLEC, rt=1.2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("同一个 SPF 算法", GREENC, 56, (0, 1.2))
        self.say("差别在：封装 · 区域 · 扩展", (0, -0.1), AMBER, 30, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("协议基础", "封装 · 报文", TEAL), ("区域设计", "边界在哪", AMBER), ("扩展能力", "TLV · IPv6 · SR", PURPLEC), ("选型", "怎么选", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E41C1(Ep):
    CID, EP, TITLE = "e41c1", EPN, "第一节 · 协议基础"
    BEATS = ["封装：OSPF 跑在 IP 之上，协议号 89；IS-IS 直接封装在数据链路层，不依赖 IP，所以 IP 层出问题时它照样能工作。",
             "地址：OSPF 用 Router ID 标识路由器；IS-IS 用 NET 地址，里面包含区域号和系统 ID。",
             "报文：OSPF 有五种报文和十几种 LSA 类型；IS-IS 只有 Hello、LSP 和序列号报文，所有信息都装在 TLV 里，结构更简单。",
             "DR 选举：OSPF 有 DR 和 BDR，优先级为 0 的不参选，而且不可抢占；IS-IS 叫 DIS，没有备份，可以抢占；DIS 发送 Hello 的间隔只有普通路由器的三分之一，所以 DIS 故障能被更快发现。"]

    def b0(self):
        a = self.fields([("链路层", 2.4, GREYC), ("IP · 协议号 89", 3.6, TEAL), ("OSPF", 3, TEAL)], pos=(0, 1.5), size=18, unit=0.6)
        b = self.fields([("链路层", 2.4, GREYC), ("IS-IS（直接承载）", 6.6, PURPLEC)], pos=(0, 0.4), size=18, unit=0.6)
        self.say("IS-IS 不依赖 IP → IP 层出问题也能工作", (0, -0.7), PURPLEC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.vs("OSPF", ["router-id 1.1.1.1", "32 位，形如 IP 地址"], "IS-IS", ["network-entity 49.0001.0000.0000.0001.00", "区域号 + 系统 ID + 00"], lc=TEAL, rc=PURPLEC, y=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.vs("OSPF", ["5 种报文", "1/2/3/4/5/7 类 LSA……", "结构固定"], "IS-IS", ["Hello · LSP · SNP", "所有信息装进 TLV", "结构简单"], lc=TEAL, rc=PURPLEC, y=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["", "OSPF", "IS-IS"], [["名称", "DR / BDR", "DIS（无备份）"], ["抢占", "不可抢占", "可以抢占"], ["Hello 间隔", "10 秒（广播网）", "DIS 3.3 秒 · 普通 10 秒"]],
                   (0, 0.6), AMBER, 22, [2.6, 3.8, 4.4], rt=1.2, rowh=0.6)
        self.hold()


class E41C2(Ep):
    CID, EP, TITLE = "e41c2", EPN, "第二节 · 区域设计"
    BEATS = ["区域边界：OSPF 的边界在路由器上，一台 ABR 的不同接口属于不同区域；IS-IS 的边界在链路上，一台路由器整体属于一个区域。",
             "骨干：OSPF 必须有 Area 0，所有非骨干区域都要和它相连；IS-IS 的骨干是连续的 Level-2 路由器，可以穿过多个区域。",
             "区域间路由：OSPF 的 ABR 用 3 类 LSA 把明细路由传进来；IS-IS 的 Level-1 区域默认只收到一条默认路由，区域内更简洁，但可能选到次优路径，需要时可以做路由渗透。",
             "所以 IS-IS 的区域设计更灵活，适合大规模扁平网络；OSPF 的层次更清晰，适合企业那种有明确核心和分支的结构。"]

    def b0(self):
        self.say("OSPF：边界在路由器", (-3.6, 2.4), TEAL, 24, True)
        self.build({"a": ("router", None, (-5.4, 1.0), TEAL, 0.65), "b": ("router", "ABR", (-3.6, 1.0), AMBER, 0.7), "c": ("router", None, (-1.8, 1.0), TEAL, 0.65)},
                   [("a", "b", TEAL), ("b", "c", AMBER)], rt=0.5)
        self.add(T("Area 1", 18, TEAL).move_to(P(-4.5, 0.4)), T("Area 0", 18, AMBER).move_to(P(-2.7, 0.4)))
        self.say("IS-IS：边界在链路", (3.6, 2.4), PURPLEC, 24, True)
        self.build({"x": ("router", "区域 49.0001", (1.8, 1.0), PURPLEC, 0.65), "y": ("router", "区域 49.0002", (5.4, 1.0), GREENC, 0.65)}, [("x", "y", AMBER)], rt=0.5)
        self.say("↑ 边界", (3.6, 0.4), AMBER, 20, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.vs("OSPF 骨干", ["必须有 Area 0", "非骨干区域必须连 Area 0"], "IS-IS 骨干", ["连续的 Level-2 路由器", "可以跨越多个区域"], lc=TEAL, rc=PURPLEC, y=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.vs("OSPF 区域间", ["ABR 发 3 类 LSA", "明细路由都传进来"], "IS-IS Level-1", ["默认只有一条默认路由", "更简洁 · 可能次优", "需要时做路由渗透"], lc=TEAL, rc=PURPLEC, y=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("IS-IS", ["区域灵活", "大规模 · 扁平"], PURPLEC), ("OSPF", ["层次清晰", "核心 + 分支"], TEAL)], y=0.5, w=4.8, rt=1.0, head_size=34, body_size=24)
        self.hold()


class E41C3(Ep):
    CID, EP, TITLE = "e41c3", EPN, "第三节 · 扩展能力"
    BEATS = ["IPv6：OSPF 要单独跑一个新版本 OSPFv3；IS-IS 只要加几个 TLV，一套协议同时承载 IPv4 和 IPv6。",
             "新功能：IS-IS 靠 TLV 扩展，加一种新能力就是加一种 TLV，旧设备不认识可以直接忽略；OSPF 加功能往往要引入新的 LSA 类型。",
             "规模：IS-IS 的报文更少、泛洪更高效，单个区域能容纳上千台路由器；OSPF 单区域通常建议控制在一两百台以内。",
             "所以 SR、SRv6、流量工程这些运营商的新技术，往往在 IS-IS 上最先成熟。当然，OSPF 现在也都能支持。"]

    def b0(self):
        self.vs("OSPF", ["IPv4：OSPFv2", "IPv6：OSPFv3（另一套进程）"], "IS-IS", ["同一个进程", "加 TLV 232 / 236 即可"], lc=TEAL, rc=PURPLEC, y=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        tl = VGroup(*[tag(t, c, 22) for t, c in [("TLV 1 区域", PURPLEC), ("TLV 22 邻居", PURPLEC), ("TLV 135 IPv4", PURPLEC), ("TLV 236 IPv6", GREENC), ("SR 子 TLV", AMBER)]]).arrange(RIGHT, buff=0.25).move_to(P(0, 1.3))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in tl], lag_ratio=0.2), rt=1.1)
        self.say("新能力 = 新 TLV · 旧设备不认识就忽略", (0, 0.2), PURPLEC, 26, True)
        self.say("OSPF：往往要新的 LSA 类型", (0, -0.8), TEAL, 24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["", "OSPF", "IS-IS"], [["单区域规模（经验值）", "一两百台以内", "上千台"], ["报文种类", "多", "少"], ["泛洪效率", "一般", "高"]],
                   (0, 0.6), AMBER, 22, [3.6, 3.4, 3.4], rt=1.1, rowh=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        g = VGroup(*[tag(t, PURPLEC, 26) for t in ["SR-MPLS", "SRv6", "流量工程", "Flex-Algo"]]).arrange(RIGHT, buff=0.4).move_to(P(0, 1.2))
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), rt=1.0)
        self.say("往往在 IS-IS 上最先成熟 · OSPF 现在也都支持", (0, 0.0), WHITEC, 26, True)
        self.hold()


class E41C4(Ep):
    CID, EP, TITLE = "e41c4", EPN, "第四节 · 选型建议与小结"
    BEATS = ["怎么选？企业园区、数据中心、中小规模网络，用 OSPF：资料多、工程师熟悉、排错方便，几乎所有设备都支持。",
             "运营商骨干、大型承载网、计划部署 SR 和 SRv6 的网络，用 IS-IS：规模大、稳定、扩展方便。",
             "两者也常常共存：骨干跑 IS-IS，接入和企业侧跑 OSPF，边界上做路由引入，注意加上路由标记，防止回灌形成环路。",
             "小结：算法相同，封装不同；OSPF 边界在设备，IS-IS 边界在链路；IS-IS 靠 TLV 扩展，更适合超大规模。",
             "下一集对比篇：VRRP、堆叠与 M-LAG。"]

    def b0(self):
        self.kp("选 OSPF", ["企业园区 · 数据中心 · 中小规模", "资料多 · 工程师熟悉 · 排错方便", "几乎所有设备都支持"], TEAL)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("选 IS-IS", ["运营商骨干 · 大型 IP 承载网", "规模大 · 稳定", "计划部署 SR / SRv6"], PURPLEC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"B": ("cloud", "骨干 · IS-IS", (-3.2, 0.8), PURPLEC, 0.95), "E": ("router", "边界", (0, 0.8), AMBER, 0.8), "C": ("cloud", "企业 · OSPF", (3.2, 0.8), TEAL, 0.95)},
                   [("B", "E"), ("E", "C")], rt=0.7)
        self.mark("E", "双向引入 + 路由标记防回灌", AMBER, DOWN, 20, buff=0.5)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["", "OSPF", "IS-IS"], [["算法", "SPF", "SPF"], ["封装", "IP 协议号 89", "数据链路层"], ["区域边界", "在路由器上", "在链路上"], ["扩展", "新 LSA / OSPFv3", "TLV"], ["典型场景", "企业 · 数据中心", "运营商 · 大规模"]],
                   (0, 0.5), GREENC, 21, [2.4, 3.8, 3.8], rt=1.3, rowh=0.5)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 对比篇", (0, 1.8), GREYC, 30)
        self.big("VRRP · 堆叠 · M-LAG", WHITEC, 66, (0, 0.5))
        self.hold()


CHAPTERS = [E41C0, E41C1, E41C2, E41C3, E41C4]
