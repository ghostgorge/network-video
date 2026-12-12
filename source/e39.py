from kit import *

EPN = 39
GROUPS = [("基础篇", "第 1–12 集", TEAL), ("进阶篇", "第 13–18 集", AMBER), ("知识补全篇", "第 19–24 集", PURPLEC),
          ("实验篇", "第 25–30 集", GREENC), ("排错篇", "第 31–35 集", REDC), ("备考篇", "第 36–39 集", BLUEC)]


def groups(self, hi=None, y=0.5, rt=1.2):
    g = VGroup()
    for k, (a, b, c) in enumerate(GROUPS):
        on = hi is None or k in hi
        box = RoundedRectangle(corner_radius=0.18, width=3.6, height=1.3).set_fill(c, 0.12 if on else 0.02).set_stroke(c, 2.5 if on else 1, opacity=1 if on else 0.35)
        txt = VGroup(T(a, 28, c, True), T(b, 19, GREYC)).arrange(DOWN, buff=0.1).move_to(box)
        txt.set_opacity(1 if on else 0.35)
        g.add(VGroup(box, txt))
    g.arrange_in_grid(rows=2, cols=3, buff=(0.4, 0.35)).move_to(P(0, y))
    self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.12), rt=rt)
    return g


class E39C0(Ep):
    CID, EP, HOOK = "e39c0", EPN, True
    TITLE, SHORT = "备考篇 · 实验考试与面试（系列终章）", "终章 · 实验考与面试"
    BEATS = ["备考篇最后一集，也是整个系列的最后一集。聊两件事：实验考试怎么过，技术面试怎么答。",
             "这两件事有一个共同点：考的不是你背了多少，而是你能不能在压力之下，有条理地把问题解决。",
             "最后，我们一起回顾这三十九集走过的路。"]

    def b0(self):
        self.cards([("实验考试", ["8 小时 · 部署 + 排错"], AMBER), ("技术面试", ["原理 · 排错 · 项目"], TEAL)], y=0.5, w=4.8, rt=1.0, head_size=34, body_size=24)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("压力之下 · 有条理地解决问题", AMBER, 52, (0, 0.6))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        groups(self, rt=1.4)
        self.hold()


class E39C1(Ep):
    CID, EP, TITLE = "e39c1", EPN, "第一节 · 实验考试"
    BEATS = ["HCIE 和 CCIE 的实验考试长达八小时，通常包含部署和排错两类任务。题量大、拓扑复杂，时间永远不够用。",
             "拿到题目先别急着敲命令：花十几分钟通读全部要求，在纸上画出拓扑，标好地址、区域和 AS 号，把题目之间的依赖关系理清楚。",
             "配置按层推进：先接口和地址，再二层，再 IGP，再 BGP 和 VPN，最后是策略和优化。每完成一层就验证一层，别把问题攒到最后。",
             "排错题按第三十一集的方法：先看现象，再分层定位。一个故障点卡住超过十分钟，就先跳过，最后再回来。",
             "考前把模板化的配置整理好，考试时用记事本批量粘贴，能省下大量时间；但每贴完一段，都要立刻验证。"]

    def b0(self):
        bar = VGroup(Rectangle(width=6.0, height=0.6).set_fill(AMBER, 0.5).set_stroke(AMBER, 2), Rectangle(width=4.0, height=0.6).set_fill(REDC, 0.5).set_stroke(REDC, 2)).arrange(RIGHT, buff=0).move_to(P(0, 1.2))
        self.run(FadeIn(bar[0]), FadeIn(T("部署", 22, WHITEC, True).move_to(bar[0])), FadeIn(bar[1]), FadeIn(T("排错", 22, WHITEC, True).move_to(bar[1])), rt=0.7)
        self.add(BraceBetweenPoints(bar.get_corner(DL), bar.get_corner(DR), DOWN, color=GREYC), T("8 小时", 24, GREYC, True).next_to(bar, DOWN, buff=0.55))
        self.say("题量大 · 拓扑复杂 · 时间永远不够", (0, -1.3), REDC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        paper = RoundedRectangle(corner_radius=0.1, width=6.4, height=3.6).set_fill("#F3EFE6", 0.1).set_stroke(GREYC, 2).move_to(P(-2.6, 0.5))
        self.run(FadeIn(paper), rt=0.3)
        self.build({"a": ("router", "R1 · AS100", (-4.4, 1.4), AMBER, 0.6), "b": ("router", "R2 · Area 0", (-2.6, 1.4), AMBER, 0.6), "c": ("router", "R3 · AS200", (-0.8, 1.4), AMBER, 0.6),
                    "d": ("switch", "SW · VLAN 10/20", (-2.6, -0.4), BLUEC, 0.6)}, [("a", "b"), ("b", "c"), ("b", "d")], rt=0.8)
        self.bul(["通读全部要求", "画拓扑 · 标地址 / 区域 / AS", "理清题目依赖"], (3.6, 0.5), 24, TEAL, rt=0.9, buff=0.4)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        layers = [("接口 · 地址", TEAL), ("二层 · VLAN / STP", PURPLEC), ("IGP · OSPF / IS-IS", AMBER), ("BGP · VPN", BLUEC), ("策略 · 优化", GREENC)]
        g = VGroup(*[tag(t, c, 24) for t, c in layers]).arrange(UP, buff=0.22).move_to(P(-2.4, 0.5))
        for x in g:
            self.run(FadeIn(x, shift=UP * 0.2), rt=0.25)
            self.add(T("✓ 验证", 18, GREENC, True).next_to(x, RIGHT, buff=0.3))
        self.say("一层一验证", (3.6, 0.5), GREENC, 32, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("先看现象", ["对比需求"], TEAL), ("分层定位", ["物理 → 二层 → 三层"], AMBER), ("十分钟原则", ["卡住就跳过", "最后再回来"], REDC)], y=0.5, rt=1.2, body_size=22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cli(["! 模板：OSPF 基础", "ospf 1 router-id 1.1.1.1", " area 0.0.0.0", "  network 10.0.12.0 0.0.0.255", "! 粘贴后立刻验证", "display ospf peer brief"],
                 pos=(-2.2, 0.5), w=7.0, rows=7, title="记事本 → 粘贴", rt=1.4)
        self.say("省时间 · 但必须验证", (4.0, 0.5), AMBER, 28, True)
        self.hold()


class E39C2(Ep):
    CID, EP, TITLE = "e39c2", EPN, "第二节 · 技术面试"
    BEATS = ["面试官最爱问原理题：OSPF 为什么要分区域？BGP 为什么用 TCP？VRRP 和堆叠有什么区别？",
             "回答用三段式：先一句话给结论，再讲背后的原理，最后补一个自己遇到过的场景。比如 OSPF 分区域，是为了缩小数据库、减少 SPF 计算，把拓扑变化限制在区域之内。",
             "第二类是排错题：用户说上不了网，你怎么查？这正是第三十一集的五步法加分层排查。说清思路，比说出答案更重要。",
             "第三类是项目经历：用 STAR 法则来讲，情境、任务、行动、结果。重点讲你做了什么决策、为什么这么做、带来了什么改善。"]

    def b0(self):
        qs = ["OSPF 为什么要分区域？", "BGP 为什么用 TCP？", "VRRP 和堆叠有什么区别？"]
        g = VGroup(*[bubble(q, 26, TEAL) for q in qs]).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(P(0.6, 0.5))
        self.build({"I": ("pc", "面试官", (-4.8, 0.5), PURPLEC)}, rt=0.3)
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in g], lag_ratio=0.35), rt=1.2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps = [("① 结论", "分区域 = 缩小 LSDB、减少 SPF、隔离变化", TEAL), ("② 原理", "区域内泛洪 1/2 类 · ABR 汇总成 3 类", AMBER), ("③ 场景", "我们园区曾因单区域震荡导致全网 SPF 重算……", GREENC)]
        g = VGroup(*[VGroup(tag(a, c, 24), T(b, 22, WHITEC)).arrange(RIGHT, buff=0.35) for a, b, c in steps]).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(P(0, 0.5))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in g], lag_ratio=0.4), rt=1.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        flow = VGroup(*[tag(f"{k + 1} {t}", c, 22) for k, (t, c) in enumerate([("收集信息", TEAL), ("确定范围", AMBER), ("分层定位", PURPLEC), ("修复验证", GREENC), ("记录", BLUEC)])]).arrange(RIGHT, buff=0.4).move_to(P(0, 1.2))
        self.run(LaggedStart(*[FadeIn(x) for x in flow], lag_ratio=0.15), rt=1.0)
        self.say("思路 > 答案", (0, -0.2), AMBER, 40, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("S", ["情境", "园区频繁断网"], TEAL), ("T", ["任务", "三个月内稳定"], AMBER), ("A", ["行动", "MSTP + VRRP 改造"], PURPLEC), ("R", ["结果", "故障下降 90%"], GREENC)],
                   y=0.5, rt=1.4, head_size=40, body_size=21)
        self.hold()


class E39C3(Ep):
    CID, EP, TITLE = "e39c3", EPN, "第三节 · 常见面试题速答"
    BEATS = ["OSPF 邻居卡在 ExStart 状态？多半是两端的 MTU 不一致。",
             "生成树根桥和 VRRP Master 为什么要对齐？不对齐的话，流量会绕行核心互联链路，多走一跳，还可能造成拥塞。",
             "BGP 为什么需要 next-hop-local？因为 iBGP 默认不改下一跳，内部路由器可能根本到不了外部的下一跳地址。",
             "TCP 握手为什么是三次而不是两次？为了防止已经失效的旧连接请求突然到达，让服务器白白建立连接。",
             "怎么防止有人私接路由器？DHCP Snooping 加信任端口，配合 IPSG 和 DAI，再加上接入认证。"]

    def qa(self, q, a, color):
        self.wipe(0.3)
        qb = bubble("Q：" + q, 28, color).move_to(P(0, 1.3))
        ab = bubble("A：" + a, 24, GREENC).move_to(P(0, -0.2))
        if ab.width > 12.6:
            ab.scale(12.6 / ab.width)
        self.run(FadeIn(qb, shift=DOWN * 0.2), rt=0.5)
        pause = min(1.2, max(0.0, self.rest() - 0.8))
        if pause > 0.1:
            self.wait(pause)
        self.run(FadeIn(ab, shift=UP * 0.2), rt=0.5)
        self.hold()

    def b0(self):
        self.qa("OSPF 邻居卡在 ExStart？", "多半是两端 MTU 不一致", TEAL)

    def b1(self):
        self.qa("根桥和 VRRP Master 为什么要对齐？", "否则流量绕行核心互联链路，多一跳，易拥塞", AMBER)

    def b2(self):
        self.qa("BGP 为什么要 next-hop-local？", "iBGP 默认不改下一跳，内部路由器可能到不了外部下一跳", PURPLEC)

    def b3(self):
        self.qa("TCP 为什么三次握手？", "防止失效的旧连接请求突然到达，服务器白建连接", BLUEC)

    def b4(self):
        self.qa("怎么防私接路由器？", "DHCP Snooping + 信任端口 · IPSG · DAI · 接入认证", REDC)


class E39C4(Ep):
    CID, EP, TITLE = "e39c4", EPN, "第四节 · 全系列总结"
    BEATS = ["三十九集，到这里全部结束。回顾一下：第 1 到 12 集基础篇，13 到 18 集进阶篇，19 到 24 集知识补全篇。",
             "25 到 30 集实验篇，把原理敲成配置；31 到 35 集排错篇，学会在故障面前不慌；36 到 39 集备考篇，把知识整理成考点和答题思路。",
             "网络这门手艺，原理是根，实验是手，排错是眼。希望这套系列，能陪你从入门，一步步走到精通。",
             "感谢一路陪伴。网络从入门到精通，全系列完结。"]

    def b0(self):
        groups(self, hi=[0, 1, 2], rt=1.4)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        groups(self, hi=[3, 4, 5], rt=1.0)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("原理", ["是根"], TEAL), ("实验", ["是手"], AMBER), ("排错", ["是眼"], REDC)], y=0.8, rt=1.1, head_size=40, body_size=28)
        self.say("从入门 · 一步步走到精通", (0, -1.2), WHITEC, 30, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("网络从入门到精通", WHITEC, 76, (0, 1.0))
        self.say("全 39 集 · 完结", (0, -0.3), AMBER, 34, True)
        self.say("感谢一路陪伴", (0, -1.2), GREYC, 26)
        self.hold()


CHAPTERS = [E39C0, E39C1, E39C2, E39C3, E39C4]
