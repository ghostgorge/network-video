from kit import *

EPN = 36


def ladder(self, items, x, color, title, rt=1.0):
    g = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.14, width=4.2, height=0.95).set_fill(color, 0.08 + 0.07 * k).set_stroke(color, 2.5),
                        VGroup(T(a, 28, color, True), T(b, 17, GREYC)).arrange(DOWN, buff=0.06)) for k, (a, b) in enumerate(items)])
    for box in g:
        box[1].move_to(box[0])
    g.arrange(UP, buff=0.18).move_to(P(x, 0.4))
    cap = T(title, 24, WHITEC, True).next_to(g, UP, buff=0.18)
    self.run(FadeIn(cap), LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in g], lag_ratio=0.3), rt=rt)
    return g


HW = [("HCIA", "H12-811 · 一门笔试"), ("HCIP", "H12-821 核心 + 一门子方向"), ("HCIE", "H12-891 笔试 + 8 小时实验")]
CS = [("CCNA", "200-301 · 一门考试"), ("CCNP", "350-401 ENCOR + 一门专项"), ("CCIE", "ENCOR + 8 小时实验")]


class E36C0(Ep):
    CID, EP, HOOK = "e36c0", EPN, True
    TITLE, SHORT = "备考篇 · 认证体系与学习路线", "备考 · 认证路线"
    BEATS = ["学完原理、做过实验、练过排错，很多人下一步会问：要不要考个证？考哪个？",
             "认证不是目的，但它给出了一条清晰的学习路线，也是求职时最直观的能力证明。",
             "这一集：华为和思科的认证体系、两者的对照、学习路线和备考方法。"]

    def b0(self):
        self.cards([("原理", "第 1–24 集", TEAL), ("实验", "第 25–30 集", AMBER), ("排错", "第 31–35 集", PURPLEC)], y=0.8, rt=1.0, head_size=32)
        self.big("→ 考证？", WHITEC, 56, (0, -1.0))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("学习路线", ["有章可循"], TEAL), ("能力证明", ["求职 · 投标 · 晋升"], AMBER)], y=0.5, w=4.6, rt=0.9, head_size=34, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("华为", "HCIA → HCIE", REDC), ("思科", "CCNA → CCIE", BLUEC), ("路线", "三阶段", AMBER), ("方法", "笔试 · 实验", GREENC)], y=0.5, rt=1.3, head_size=32)
        self.hold()


class E36C1(Ep):
    CID, EP, TITLE = "e36c1", EPN, "第一节 · 华为数通认证"
    BEATS = ["华为数通方向分三级：HCIA 入门，HCIP 进阶，HCIE 专家。",
             "HCIA 是一门笔试，覆盖本系列前十二集左右的内容：VLAN、生成树、路由基础、OSPF、ACL 和 NAT。",
             "HCIP 需要通过一门核心考试，再加一门子方向考试，比如高级路由交换。内容深入到 OSPF、IS-IS、BGP、路由策略、MPLS VPN、组播和 QoS。",
             "HCIE 分笔试和实验两部分：笔试通过后，参加长达八小时的实验考试，在真实环境里完成规划、部署和排错，难度最高。"]

    def b0(self):
        ladder(self, HW, 0, REDC, "华为 Datacom", rt=1.2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        g = ladder(self, HW, -3.6, REDC, "华为 Datacom", rt=0.5)
        self.hl(g[0], TEAL)
        self.bul(["VLAN · 生成树", "IP 编址 · 静态路由", "OSPF 单区域", "ACL · NAT · 基础安全"], (2.8, 0.4), 24, TEAL, rt=1.0, buff=0.3)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        g = ladder(self, HW, -3.6, REDC, "华为 Datacom", rt=0.5)
        self.hl(g[1], AMBER)
        self.bul(["OSPF / IS-IS 深入", "BGP · 路由策略", "MPLS · MPLS VPN", "组播 · QoS · 园区"], (2.8, 0.4), 24, AMBER, rt=1.0, buff=0.3)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        g = ladder(self, HW, -3.6, REDC, "华为 Datacom", rt=0.5)
        self.hl(g[2], REDC)
        self.bul(["笔试 H12-891", "实验 8 小时", "规划 · 部署 · 排错"], (2.8, 0.4), 26, REDC, rt=1.0, buff=0.35)
        self.hold()


class E36C2(Ep):
    CID, EP, TITLE = "e36c2", EPN, "第二节 · 思科认证与对照"
    BEATS = ["思科对应的是 CCNA、CCNP 和 CCIE。CCNA 是一门考试，覆盖网络基础、交换路由、安全和自动化入门。",
             "CCNP 企业方向，由一门核心考试 ENCOR，加一门专项考试组成，比如高级路由 ENARSI。",
             "CCIE 企业基础架构，先通过同一门 ENCOR，再参加八小时的实验考试。",
             "两边大致对应：HCIA 对 CCNA，HCIP 对 CCNP，HCIE 对 CCIE。国内企业和运营商华为设备多，外企和跨国项目思科多，按自己的工作环境选。"]

    def b0(self):
        g = ladder(self, CS, 0, BLUEC, "思科 Enterprise", rt=1.0)
        self.hl(g[0], TEAL)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        g = ladder(self, CS, 0, BLUEC, "思科 Enterprise", rt=0.5)
        self.hl(g[1], AMBER)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        g = ladder(self, CS, 0, BLUEC, "思科 Enterprise", rt=0.5)
        self.hl(g[2], REDC)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        a = ladder(self, HW, -3.2, REDC, "华为", rt=0.5)
        b = ladder(self, CS, 3.2, BLUEC, "思科", rt=0.5)
        self.run(*[GrowArrow(DoubleArrow(a[k].get_right(), b[k].get_left(), buff=0.1, color=GREYC, stroke_width=3)) for k in range(3)], rt=0.6)
        self.say("国内企业 / 运营商：华为多    外企 / 跨国项目：思科多", (0, -1.75), AMBER, 22, True)
        self.hold()


class E36C3(Ep):
    CID, EP, TITLE = "e36c3", EPN, "第三节 · 学习路线"
    BEATS = ["结合本系列，给一条建议路线。第一阶段：第 1 到 12 集，加上实验篇，对应 HCIA 和 CCNA，大约两到三个月。",
             "第二阶段：进阶篇、知识补全篇和排错篇，对应 HCIP 和 CCNP，再花三到六个月，重点是 OSPF、IS-IS、BGP 和 MPLS VPN 的深度。",
             "第三阶段冲刺 HCIE 或 CCIE：大量综合实验，练速度、练排错，通常需要半年到一年。",
             "最重要的一条：每学一个协议，都在模拟器里亲手配一遍、抓包看一遍。只看视频，是考不过实验考试的。"]

    def road(self, hi):
        stages = [("阶段一", "第 1–12 集 + 实验篇", "HCIA / CCNA", "2–3 个月", TEAL), ("阶段二", "进阶 + 补全 + 排错篇", "HCIP / CCNP", "3–6 个月", AMBER),
                  ("阶段三", "综合实验 · 限时 · 排错", "HCIE / CCIE", "6–12 个月", REDC)]
        g = VGroup()
        for k, (a, b, c, d, col) in enumerate(stages):
            box = RoundedRectangle(corner_radius=0.18, width=3.9, height=2.6).set_fill(col, 0.1 if k == hi else 0.03).set_stroke(col, 3 if k == hi else 1.5, opacity=1 if k == hi else 0.5)
            txt = VGroup(T(a, 26, col, True), T(b, 19, WHITEC), T(c, 22, col, True), T(d, 19, GREYC)).arrange(DOWN, buff=0.18).move_to(box)
            g.add(VGroup(box, txt))
        g.arrange(RIGHT, buff=0.35).move_to(P(0, 0.6))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in g], lag_ratio=0.25), rt=1.0)
        return g

    def b0(self):
        self.road(0)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.road(1)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.road(2)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("配一遍", ["eNSP / GNS3"], TEAL), ("抓一遍", ["Wireshark 看字段"], AMBER), ("坏一遍", ["故意制造故障再修好"], REDC)], y=0.6, rt=1.2, body_size=22)
        self.say("只看视频 ≠ 能过实验考", (0, -1.4), REDC, 28, True)
        self.hold()


class E36C4(Ep):
    CID, EP, TITLE = "e36c4", EPN, "第四节 · 备考方法与小结"
    BEATS = ["笔试备考：以官方教材为纲，把每个协议的报文、状态机、选路规则弄透，再用题目检验。死记题库，是最不可靠的方法。",
             "实验备考：先把常见拓扑练熟，再限时练习，最后专门练排错。考前把常用的 display 命令和配置顺序，整理成自己的速查表。",
             "考试科目和形式会更新，报名前务必看一眼华为和思科官网的最新说明。",
             "小结：HCIA、HCIP、HCIE 对应 CCNA、CCNP、CCIE；三阶段路线；原理、实验、排错，缺一不可。",
             "下一集备考篇：高频考点，交换与路由。"]

    def b0(self):
        self.cards([("官方教材", ["定框架"], TEAL), ("吃透原理", ["报文 · 状态机 · 选路"], AMBER), ("题目检验", ["查漏补缺"], PURPLEC)], y=0.7, rt=1.2, body_size=22)
        self.say("✗ 死记题库", (0, -1.3), REDC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        g = VGroup(*[tag(t, c, 26) for t, c in [("① 常见拓扑练熟", TEAL), ("② 限时练习", AMBER), ("③ 专项排错", REDC), ("④ 自己的速查表", GREENC)]]).arrange(RIGHT, buff=0.35).move_to(P(0, 0.6))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.25), rt=1.3)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.say("报名前：查看官网最新说明", (0, 1.0), AMBER, 34, True)
        self.say("e.huawei.com · cisco.com", (0, 0.0), GREYC, 26)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        a = ladder(self, HW, -3.2, REDC, "华为", rt=0.5)
        b = ladder(self, CS, 3.2, BLUEC, "思科", rt=0.5)
        self.say("原理 · 实验 · 排错 缺一不可", (0, -1.75), GREENC, 24, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 备考篇", (0, 1.8), GREYC, 30)
        self.big("高频考点：交换与路由", WHITEC, 62, (0, 0.5))
        self.hold()


CHAPTERS = [E36C0, E36C1, E36C2, E36C3, E36C4]
