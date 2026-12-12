from kit import *

EPN = 11


class E11C0(Ep):
    CID, EP, HOOK = "e11c0", EPN, True
    TITLE, SHORT = "ACL、防火墙与地址绑定", "网络安全"
    BEATS = ["网络连通只是第一步。谁能访问谁？哪些流量必须拦下？内网有人冒充网关怎么办？",
             "这一集讲网络安全的三道防线：ACL、防火墙，以及接入层的地址绑定。",
             "从路由器上的一条规则，到防火墙的安全区域，再到交换机端口上的防护。"]

    def b0(self):
        self.build({"A": ("pc", "访客", (-5, 1.2), GREYC), "B": ("pc", "攻击者", (-5, -1.0), REDC), "R": ("router", None, (-1.2, 0.1)),
                    "S": ("server", "财务服务器", (4.4, 0.1))}, [("A", "R"), ("B", "R"), ("R", "S")], rt=0.9)
        self.go(["A", "R", "S"], GREYC, rt=1.0, text="?", s=0.85)
        self.go(["B", "R"], REDC, rt=0.7, text="我是网关", s=0.85)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("ACL", "按规则过滤", TEAL), ("防火墙", "按会话放行", AMBER), ("地址绑定", "IP · MAC · 端口对得上", GREENC)], y=0.5, rt=1.2)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"R": ("router", "路由器 ACL", (-4.4, 0.5)), "F": ("fw", "防火墙", (0, 0.5)), "S": ("switch", "交换机端口", (4.4, 0.5))}, rt=1.0)
        self.hold()


class E11C1(Ep):
    CID, EP, TITLE = "e11c1", EPN, "第一节 · ACL 访问控制列表"
    BEATS = ["ACL 由一条条规则组成，每条规则说明：匹配什么样的报文，是允许还是拒绝。",
             "华为的基本 ACL，编号 2000 到 2999，只能匹配源地址；高级 ACL，编号 3000 到 3999，可以匹配源和目的地址、协议和端口。思科对应的是标准和扩展 ACL。",
             "ACL 用反掩码表示范围：0 表示必须匹配，1 表示不关心。比如 192.168.1.0 加上 0.0.0.255，就代表整个 192.168.1 网段。",
             "规则按编号从小到大匹配，一旦命中就停止，所以规则的顺序非常重要。",
             "末尾的默认动作要特别注意：思科 ACL 末尾隐含拒绝所有；华为设备做流量过滤时，没有命中任何规则的报文，默认放行。",
             "ACL 要应用到接口的某个方向才生效，入方向或出方向。一般建议：高级 ACL 尽量靠近源，基本 ACL 靠近目的。"]

    def rules(self):
        rows = [("rule 5", "deny", "tcp 源 192.168.2.0/24 → 10.1.1.10 端口 3389"), ("rule 10", "permit", "ip 源 192.168.2.0/24 → 10.1.1.0/24"),
                ("rule 15", "deny", "ip 源 any → 10.1.1.0/24")]
        g = VGroup()
        for n, act, desc in rows:
            col = REDC if act == "deny" else GREENC
            r = RoundedRectangle(corner_radius=0.1, width=10.6, height=0.62).set_fill(col, 0.08).set_stroke(col, 2)
            t = VGroup(T(n, 22, GREYC, True), T(act, 24, col, True), T(desc, 22, WHITEC)).arrange(RIGHT, buff=0.5)
            g.add(VGroup(r, t.move_to(r)))
        g.arrange(DOWN, buff=0.15).move_to(P(0, 0.6))
        return g

    def b0(self):
        g = self.rules()
        self.run(FadeIn(T("acl 3000", 26, AMBER, True).move_to(P(-4.6, 2.0))), LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in g], lag_ratio=0.25), rt=1.4)
        self.M["g"] = g
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table(None, ["类型", "华为编号", "能匹配", "思科对应"], [["基本 ACL", "2000–2999", "源地址", "标准 ACL 1–99"], ["高级 ACL", "3000–3999", "源/目的地址 · 协议 · 端口", "扩展 ACL 100–199"],
                                                         ["二层 ACL", "4000–4999", "MAC · VLAN · 以太类型", "MAC ACL"]],
                   (0, 0.6), TEAL, 22, [2.0, 2.2, 4.2, 2.8], rt=1.4, rowh=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.say("192.168.1.0   0.0.0.255", (0, 2.3), WHITEC, 40, True)
        bits = VGroup()
        for gi in range(4):
            o = VGroup(*[VGroup(Square(0.34).set_fill(TEAL if gi < 3 else AMBER, 0.25).set_stroke(TEAL if gi < 3 else AMBER, 1.5),
                                T("0" if gi < 3 else "1", 20, WHITEC)) for _ in range(8)])
            for c in o:
                c[1].move_to(c[0])
            o.arrange(RIGHT, buff=0.02)
            bits.add(o)
        bits.arrange(RIGHT, buff=0.18).move_to(P(0, 1.0))
        self.run(LaggedStart(*[FadeIn(o) for o in bits], lag_ratio=0.2), rt=0.8)
        b1 = Brace(VGroup(*bits[:3]), DOWN, color=TEAL)
        b2 = Brace(bits[3], DOWN, color=AMBER)
        self.run(FadeIn(b1), FadeIn(T("0：必须匹配", 24, TEAL, True).next_to(b1, DOWN, buff=0.1)), FadeIn(b2), FadeIn(T("1：不关心", 24, AMBER, True).next_to(b2, DOWN, buff=0.1)), rt=0.7)
        self.say("= 192.168.1.0 ~ 192.168.1.255", (0, -1.4), GREENC, 28, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        g = self.rules()
        self.add(g)
        pk = tag("192.168.2.5 → 10.1.1.10 : 3389", PINKC, 20).move_to(P(-4.0, 2.6))
        self.add(pk)
        self.run(pk.animate.next_to(g[0], UP, buff=0.05).align_to(g[0], RIGHT), rt=0.6)
        self.run(Indicate(g[0], color=REDC, scale_factor=1.03), Transform(pk, tag("命中 rule 5 → 拒绝，不再往下看", REDC, 20).move_to(pk)), rt=0.6)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.table(None, ["", "思科", "华为（流量过滤）"], [["末尾默认", "隐含 deny any", "未命中 → 放行"], ["后果", "忘了 permit → 全部不通", "忘了 deny → 全部放行"]],
                   (0, 0.8), AMBER, 24, [2.2, 3.6, 3.6], rt=1.2, rowh=0.65)
        self.say("写 ACL 一定想清楚「最后那条兜底规则」", (0, -1.1), WHITEC, 26, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.build({"A": ("pc", "源", (-5, 0.2)), "R1": ("router", "R1", (-1.6, 0.2)), "R2": ("router", "R2", (1.8, 0.2)), "B": ("server", "目的", (5, 0.2))},
                   [("A", "R1"), ("R1", "R2"), ("R2", "B")], rt=0.8)
        self.add(tag("inbound", TEAL, 18).move_to(self.ppos("R1", "A", 0.25, 0.4)), tag("outbound", AMBER, 18).move_to(self.ppos("R1", "R2", 0.25, 0.4)))
        self.mark("R1", "高级 ACL：靠近源", AMBER, DOWN, 20, buff=0.5)
        self.mark("R2", "基本 ACL：靠近目的", TEAL, DOWN, 20, buff=0.5)
        self.hold()


class E11C2(Ep):
    CID, EP, TITLE = "e11c2", EPN, "第二节 · 防火墙"
    BEATS = ["ACL 是无状态的，只看单个报文。防火墙更进一步，它理解「会话」。",
             "防火墙把接口划进不同的安全区域：Trust 是内网，Untrust 是外网，DMZ 放对外的服务器，Local 是防火墙自己。",
             "区域之间的流量，默认全部禁止，必须由安全策略明确放行。",
             "防火墙会做状态检测：第一个报文匹配策略放行后，建立一条会话；回程报文只要命中会话表，就直接放行，不用再为回程单独写规则。",
             "下一代防火墙还能识别应用、做入侵防御和 URL 过滤，按应用、而不只是按端口来控制。"]

    def zones(self):
        self.build({"F": ("fw", "防火墙", (0, 0.4), None, 1.4)}, rt=0.4)
        specs = [("Trust 内网 · 85", (-4.4, 0.4), GREENC), ("Untrust 外网 · 5", (4.4, 0.4), REDC), ("DMZ 服务器 · 50", (0, -2.0), AMBER)]
        zs = VGroup()
        for name, (x, y), col in specs:
            r = RoundedRectangle(corner_radius=0.3, width=3.4, height=1.5).set_fill(col, 0.08).set_stroke(col, 2.5).move_to(P(x, y))
            zs.add(VGroup(r, T(name, 22, col, True).move_to(r)))
        lines = VGroup(*[Line(self.c("F"), z.get_center(), color=GREYC, stroke_width=3).set_z_index(-1) for z in zs])
        self.run(LaggedStart(*[FadeIn(z, scale=0.8) for z in zs], lag_ratio=0.2), Create(lines), rt=1.0)
        self.add(T("Local · 100", 20, PURPLEC, True).next_to(self.N["F"], UP, buff=0.1))
        self.Z = zs

    def b0(self):
        a = tag("ACL：一个个报文单独判断", TEAL, 28).move_to(P(0, 1.2))
        b = tag("防火墙：按会话（连接）判断", AMBER, 28).move_to(P(0, -0.2))
        self.run(FadeIn(a), rt=0.5)
        self.run(FadeIn(b, shift=UP * 0.2), rt=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.zones()
        self.M["lv"] = self.say("数字 = 安全级别（华为）", (0, 2.6), GREYC, 22)
        self.hold()

    def b2(self):
        pk = packet(REDC, 0.9).move_to(self.Z[1].get_center())
        self.add(pk)
        self.run(pk.animate.move_to(self.c("F") + RIGHT * 0.8), rt=0.6)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), FadeOut(self.M["lv"]), rt=0.3)
        self.say("默认禁止 · 需要安全策略放行", (0, 2.6), REDC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.zones()
        pol = tag("策略：Trust → Untrust 允许访问 Web", GREENC, 20).move_to(P(0, 2.6))
        self.run(FadeIn(pol), rt=0.4)
        pk = packet(GREENC, 0.9, "去程").move_to(self.Z[0].get_center())
        self.add(pk)
        self.run(pk.animate.move_to(self.Z[1].get_center()), rt=1.0)
        self.remove(pk)
        st = tag("会话表：192.168.1.10:3001 ⇄ 8.8.8.8:443", AMBER, 20).move_to(P(0, 1.65))
        self.run(FadeIn(st, scale=0.8), rt=0.4)
        pk = packet(AMBER, 0.9, "回程").move_to(self.Z[1].get_center())
        self.add(pk)
        self.run(pk.animate.move_to(self.Z[0].get_center()), Indicate(st, color=AMBER), rt=1.0)
        self.remove(pk)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("应用识别", ["微信、视频、P2P", "按应用控制"], TEAL), ("入侵防御 IPS", ["识别攻击特征", "实时阻断"], REDC), ("URL 过滤", ["按网站分类", "上网行为管理"], AMBER)],
                   y=0.4, rt=1.3)
        self.hold()


class E11C3(Ep):
    CID, EP, TITLE = "e11c3", EPN, "第三节 · 接入安全与地址绑定"
    BEATS = ["很多攻击来自内网。最常见的是 ARP 欺骗：攻击者冒充网关的 MAC 地址，让别人的流量都经过自己。",
             "还有 DHCP 仿冒：有人私自接入一台 DHCP 服务器，给用户分配错误的网关。",
             "第一招，DHCP Snooping：把连接合法 DHCP 服务器的端口设为信任端口，其他端口发来的 DHCP 应答一律丢弃。",
             "同时，它会记录一张绑定表：IP、MAC、VLAN 和端口，一一对应。",
             "基于这张表，IPSG 检查报文的源 IP 和 MAC，冒用地址的报文直接丢弃；DAI 检查 ARP 报文，伪造的 ARP 也会被拦下。",
             "固定 IP 的设备，可以手工做静态绑定；端口安全还能限制一个端口学习的 MAC 数量，防止私接设备。",
             "另外，在接入端口配置风暴抑制，限制广播、组播和未知单播的速率，即使出现环路，也不至于拖垮全网。"]

    def lan(self):
        self.build({"G": ("router", "网关 .1", (0, 2.2), None, 0.9), "S": ("switch", "接入交换机", (0, 0.6), None, 1.1),
                    "V": ("pc", "用户 .10", (-4.0, -1.4)), "X": ("pc", "攻击者 .66", (0, -1.6), REDC), "D": ("server", "合法 DHCP", (4.2, -1.4), GREENC, 0.85)},
                   [("G", "S"), ("S", "V"), ("S", "X"), ("S", "D")], rt=1.0)

    def b0(self):
        self.lan()
        self.go(["X", "S", "V"], REDC, rt=0.9, text="网关 .1 的 MAC 是我的", s=0.8)
        self.go(["V", "S", "X"], AMBER, rt=0.9, text="上网流量", s=0.8)
        self.say("中间人：窃听 / 篡改", (-3.6, 0.6), REDC, 24, True)
        self.hold()

    def b1(self):
        self.go(["V", "S"], TEAL, rt=0.5, text="DHCP Discover", s=0.8)
        self.go(["X", "S", "V"], REDC, rt=0.9, text="Offer：网关 = .66", s=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.lan()
        self.add(tag("信任", GREENC, 20).move_to(self.ppos("S", "D", 0.35, 0.35)), tag("非信任", GREYC, 20).move_to(self.ppos("S", "X", 0.4, 0.45)),
                 tag("非信任", GREYC, 20).move_to(self.ppos("S", "V", 0.35, -0.35)))
        pk = packet(REDC, 0.85, "伪造 Offer").move_to(self.c("X"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("S") + DOWN * 0.4), rt=0.6)
        x = Cross(pk, stroke_color=REDC, stroke_width=6)
        self.run(Create(x), rt=0.3)
        self.run(FadeOut(pk), FadeOut(x), rt=0.3)
        self.go(["D", "S", "V"], GREENC, rt=1.0, text="合法 ACK", s=0.85)
        self.hold()

    def b3(self):
        self.table("DHCP Snooping 绑定表", ["IP", "MAC", "VLAN", "端口"], [["192.168.1.10", "5489-98aa-0010", "10", "GE0/0/1"]], (3.75, 2.2), GREENC, 18, [1.8, 2.1, 0.8, 1.3], rt=0.9, rowh=0.36)
        self.hold()

    def b4(self):
        pk = packet(REDC, 0.85, "源 IP .10（冒用）").move_to(self.c("X"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("S") + DOWN * 0.4), rt=0.6)
        x = Cross(pk, stroke_color=REDC, stroke_width=6)
        self.run(Create(x), FadeIn(tag("IPSG：端口与表不符 → 丢弃", REDC, 18).move_to(P(4.4, -0.45))), rt=0.5)
        self.run(FadeOut(pk), FadeOut(x), rt=0.25)
        pk = packet(REDC, 0.85, "ARP：.1 是我").move_to(self.c("X"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("S") + DOWN * 0.4), rt=0.6)
        x = Cross(pk, stroke_color=REDC, stroke_width=6)
        self.run(Create(x), FadeIn(tag("DAI：ARP 与表不符 → 丢弃", REDC, 18).move_to(P(-4.4, -0.45))), rt=0.5)
        self.run(FadeOut(pk), FadeOut(x), rt=0.25)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.cards([("静态绑定", ["固定 IP 设备", "手工写入 IP + MAC"], TEAL), ("端口安全", ["限制 MAC 数量", "Sticky MAC", "违规：限制 / 关端口"], AMBER)], y=0.4, w=5.4, rt=1.2)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        bar_bg = RoundedRectangle(corner_radius=0.1, width=8, height=0.5).set_stroke(GREYC, 2).move_to(P(0, 0.6))
        lim = DashedLine(P(-1.0, 1.1), P(-1.0, 0.1), color=AMBER, stroke_width=4)
        fill = Rectangle(width=0.1, height=0.4).set_fill(REDC, 1).set_stroke(width=0).move_to(bar_bg).align_to(bar_bg, LEFT).shift(RIGHT * 0.05)
        self.add(bar_bg, fill)
        self.run(Create(lim), FadeIn(T("抑制阈值", 20, AMBER).next_to(lim, UP, buff=0.05)), rt=0.4)
        self.run(fill.animate.stretch_to_fit_width(2.9, about_edge=LEFT).set_fill(AMBER), rt=1.0)
        self.say("广播 / 组播 / 未知单播 超过阈值的部分直接丢弃", (0, -0.6), WHITEC, 24, True)
        self.hold()


class E11C4(Ep):
    CID, EP, TITLE = "e11c4", EPN, "第四节 · 纵深防御"
    BEATS = ["安全不是一台设备能解决的，要分层设防。",
             "接入层：端口安全、DHCP Snooping、IPSG、DAI 和风暴抑制，守住第一道门。",
             "汇聚和核心：用 ACL 控制部门之间、VLAN 之间的访问。",
             "出口和数据中心：防火墙划分安全区域，做状态检测，再配合入侵防御。",
             "小结：ACL 按规则过滤，防火墙按会话放行，地址绑定让每个地址都对得上号。",
             "下一集是最后一集：把前面所有的知识串起来，搭一张完整的企业网。"]

    def b0(self):
        rings = VGroup(*[Circle(radius=r, color=c, stroke_width=4).set_fill(c, 0.05) for r, c in [(2.6, REDC), (1.8, AMBER), (1.0, GREENC)]]).move_to(P(-2.8, 0.3))
        self.run(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3), rt=1.0)
        self.add(T("核心资产", 22, WHITEC, True).move_to(rings.get_center()))
        self.M["r"] = rings
        self.hold()

    def b1(self):
        self.say("接入层：端口安全 · DHCP Snooping · IPSG · DAI · 风暴抑制", (1.9, 1.8), GREENC, 22, True)
        self.run(Indicate(self.M["r"][2], color=GREENC), rt=0.5)
        self.hold()

    def b2(self):
        self.say("汇聚 / 核心：ACL 控制部门、VLAN 互访", (2.4, 0.3), AMBER, 22, True)
        self.run(Indicate(self.M["r"][1], color=AMBER), rt=0.5)
        self.hold()

    def b3(self):
        self.say("出口 / 数据中心：防火墙 · 状态检测 · IPS", (2.4, -1.2), REDC, 22, True)
        self.run(Indicate(self.M["r"][0], color=REDC), rt=0.5)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("ACL", ["按规则 · 顺序匹配", "注意默认动作"], TEAL), ("防火墙", ["安全区域 · 默认禁止", "状态检测 · 会话表"], AMBER),
                    ("地址绑定", ["DHCP Snooping 绑定表", "IPSG · DAI · 端口安全"], GREENC)], y=0.3, rt=1.4)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("最后一集", (0, 1.8), GREYC, 30)
        self.big("综合实战：一张完整的企业网", WHITEC, 56, (0, 0.5))
        self.hold()


CHAPTERS = [E11C0, E11C1, E11C2, E11C3, E11C4]
