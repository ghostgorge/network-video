from kit import *

EPN = 14


def pipe(self, y=0.4, w=4.0, label="出口 100M"):
    r = RoundedRectangle(corner_radius=0.3, width=w, height=1.0).set_stroke(GREYC, 3).move_to(P(1.6, y))
    self.add(r, T(label, 20, GREYC).next_to(r, DOWN, buff=0.1))
    return r


class E14C0(Ep):
    CID, EP, HOOK = "e14c0", EPN, True
    TITLE, SHORT = "QoS：服务质量", "QoS 服务质量"
    BEATS = ["出口带宽只有 100 兆，这时有人在下载大文件，老板正在开视频会议。",
             "带宽一挤，视频卡顿、语音断续，下载却一点不受影响。网络应该先保证谁？",
             "这一集讲 QoS：分类标记、队列调度、拥塞避免，以及限速和整形。"]

    def b0(self):
        r = pipe(self)
        self.build({"D": ("pc", "下载", (-5.0, 1.4), GREYC), "V": ("pc", "视频会议", (-5.0, -0.6), GREENC)}, rt=0.6)
        pks = []
        for k in range(10):
            pks.append(packet(GREYC if k % 4 else GREENC, 0.8).move_to(P(-3.2, 0.4)))
        self.add(*pks)
        self.run(LaggedStart(*[p.animate.move_to(P(3.8, 0.4)) for p in pks], lag_ratio=0.12), rt=self.rest() - 0.1)
        self.remove(*pks)

    def b1(self):
        self.run(Indicate(self.N["V"], color=REDC), FadeIn(tag("卡顿！", REDC, 26).next_to(self.N["V"], RIGHT, buff=0.3)), rt=0.6)
        self.say("先保证谁？", (1.6, 2.3), AMBER, 34, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("分类标记", "802.1p · DSCP", TEAL), ("队列调度", "PQ · WFQ · CBQ", AMBER), ("拥塞避免", "WRED", PURPLEC), ("限速 / 整形", "令牌桶", GREENC)],
                   y=0.5, rt=1.4, head_size=30, body_size=22)
        self.hold()


class E14C1(Ep):
    CID, EP, TITLE = "e14c1", EPN, "第一节 · 为什么需要 QoS"
    BEATS = ["网络质量主要看四个指标：带宽、时延、抖动和丢包。",
             "不同业务的要求完全不同：语音对时延和抖动最敏感，文件下载要的是带宽，丢几个包重传就好。",
             "QoS 有三种服务模型。尽力而为：大家一视同仁，先到先走，这是默认状态。",
             "综合服务 IntServ：每个流先用 RSVP 预约资源，效果好，但每台设备都要维护每个流的状态，难以扩展。",
             "区分服务 DiffServ：给报文分类打上标记，每台设备按标记区别对待，这是今天最常用的模型。"]

    def b0(self):
        self.cards([("带宽", "管道多粗", TEAL), ("时延", "走多久", AMBER), ("抖动", "时延忽快忽慢", PURPLEC), ("丢包", "丢了多少", REDC)], y=0.5, rt=1.2, head_size=34, body_size=22)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table(None, ["业务", "带宽", "时延", "抖动", "丢包"], [["语音", "小", "极敏感", "极敏感", "敏感"], ["视频会议", "大", "敏感", "敏感", "敏感"], ["文件下载", "大", "不敏感", "不敏感", "可重传"]],
                   (0, 0.6), TEAL, 22, [2.2, 1.4, 1.6, 1.6, 1.6], rt=1.2, rowh=0.55)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("尽力而为", ["Best-Effort", "先到先走 · 默认"], GREYC), ("IntServ", ["RSVP 预约", "难扩展"], AMBER), ("DiffServ", ["分类标记 · 逐跳处理", "最常用"], GREENC)], y=0.4, rt=1.2)
        self.M["c"] = self.mobjects[-1]
        self.hold()

    def b3(self):
        self.say("每台设备都要记住每个流 → 规模一大就撑不住", (0, -1.8), AMBER, 24, True)
        self.hold()

    def b4(self):
        self.say("DiffServ：标记一次，沿途按标记处理", (0, -2.4), GREENC, 26, True)
        self.hold()


class E14C2(Ep):
    CID, EP, TITLE = "e14c2", EPN, "第二节 · 分类与标记"
    BEATS = ["第一步，把流量分类：可以按接口、IP 地址、端口、协议，甚至应用来识别。",
             "然后打上标记。二层用 VLAN 标签里的 3 位优先级，叫 802.1p，取值 0 到 7。",
             "三层用 IP 头里的 DSCP，一共 6 位，可以表示 64 个等级。",
             "最常用的几个值：语音用 EF，加速转发，值是 46；关键业务用 AF 系列，确保转发；普通流量是默认的 0。",
             "标记通常在网络边缘打好，核心设备只需要信任并按标记处理。这条分界线叫信任边界。"]

    def b0(self):
        g = VGroup(*[tag(t, TEAL, 24) for t in ["入接口", "源 / 目的 IP", "端口号", "协议", "应用识别"]]).arrange(RIGHT, buff=0.25).move_to(P(0, 1.2))
        self.run(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in g], lag_ratio=0.15), rt=1.0)
        self.say("→ 语音 / 视频 / 关键业务 / 普通", (0, 0.0), WHITEC, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        f = self.fields([("TPID", 4, AMBER), ("PRI 3 位 · 802.1p", 5, PINKC), ("DEI", 1.4, GREYC), ("VLAN ID", 4, TEAL)], pos=(0, 1.2), size=20, unit=0.6)
        self.run(Indicate(f[1], color=PINKC), rt=0.5)
        self.say("还记得第 1 集的 802.1Q 标签吗？0 – 7 共 8 级", (0, 0.0), WHITEC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        f = self.fields([("版本", 2, GREYC), ("头长", 2, GREYC), ("DS 字段：DSCP 6 位 + ECN 2 位", 9, AMBER), ("总长度", 3, GREYC), ("…", 2, GREYC)], pos=(0, 1.2), size=20, unit=0.6)
        self.say("IP 头 · 2⁶ = 64 个等级", (0, 0.0), AMBER, 30, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["标记", "DSCP 值", "典型业务"], [["EF 加速转发", "46", "语音"], ["AF41", "34", "视频会议"], ["AF31 / AF21", "26 / 18", "关键业务"], ["CS6", "48", "路由协议"], ["BE 默认", "0", "普通上网"]],
                   (0, 0.5), AMBER, 22, [3.0, 2.0, 2.6], rt=1.4, rowh=0.5)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"P": ("pc", "电话", (-5.4, 0.2), GREENC), "A": ("switch", "接入：分类标记", (-1.8, 0.2)), "C": ("l3", "核心：信任标记", (2.6, 0.2))},
                   [("P", "A"), ("A", "C")], rt=0.8)
        line = DashedLine(P(-0.0, 2.0), P(-0.0, -1.6), color=AMBER, stroke_width=4)
        self.run(Create(line), FadeIn(T("信任边界", 24, AMBER, True).move_to(P(0, 2.3))), rt=0.5)
        self.go(["P", "A"], GREENC, rt=0.6, s=0.8)
        self.go(["A", "C"], GREENC, rt=0.7, text="EF 46", s=0.85)
        self.hold()


class E14C3(Ep):
    CID, EP, TITLE = "e14c3", EPN, "第三节 · 拥塞管理：队列调度"
    BEATS = ["出口一拥塞，报文就要排队。用什么规则出队，就是拥塞管理。",
             "最简单的是先进先出 FIFO：一个队列，谁先来谁先走，没有任何区分。",
             "优先级队列 PQ：高优先级队列只要有报文，就先发它。语音延迟最低，但低优先级可能被饿死。",
             "加权公平队列 WFQ 按权重轮流发送，大家都有机会；基于类的 CBQ 则按自定义的类别，分配带宽比例。",
             "实际最常用的是 LLQ：语音放进严格优先的队列，并限制它的上限，其余业务按 CBQ 分配带宽，兼顾低时延和公平。"]

    def queues(self, names, cols):
        g = VGroup()
        for k, (n, c) in enumerate(zip(names, cols)):
            r = Rectangle(width=4.2, height=0.62).set_stroke(c, 2).move_to(P(-1.6, 1.6 - k * 0.85))
            g.add(VGroup(r, T(n, 20, c, True).next_to(r, LEFT, buff=0.2)))
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.15), rt=0.6)
        out = Arrow(P(0.7, 0.6), P(3.6, 0.6), color=WHITEC)
        self.add(out, T("出接口", 20, GREYC).next_to(out, UP, buff=0.05))
        return g

    def fill(self, q, cols):
        pks = VGroup(*[packet(c, 0.7).move_to(q[0].get_right() + LEFT * (0.4 + k * 0.55)) for k, c in enumerate(cols)])
        self.run(FadeIn(pks, shift=RIGHT * 0.3), rt=0.4)
        return pks

    def b0(self):
        self.build({"A": ("router", None, (-4.0, 0.4)), "B": ("router", None, (4.0, 0.4))}, rt=0.4)
        self.add(self.link("A", "B", REDC, 6))
        pks = [packet([GREENC, GREYC, AMBER][k % 3], 0.8).move_to(P(-3.2 + (k % 6) * 0.4, 0.4 + (k // 6) * 0.35 - 0.2)) for k in range(12)]
        self.run(LaggedStart(*[FadeIn(p) for p in pks], lag_ratio=0.05), rt=0.8)
        self.say("拥塞 → 排队 → 谁先出？", (0, 2.0), REDC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        q = self.queues(["FIFO"], [GREYC])
        pks = self.fill(q[0], [GREYC, GREENC, GREYC, AMBER, GREYC])
        self.run(pks[0].animate.move_to(P(3.4, 0.6)), rt=0.5)
        self.say("一视同仁 · 不区分业务", (0, -1.6), GREYC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        q = self.queues(["高", "中", "低"], [GREENC, AMBER, GREYC])
        hi = self.fill(q[0], [GREENC, GREENC])
        lo = self.fill(q[2], [GREYC, GREYC, GREYC, GREYC])
        for p in hi:
            self.run(p.animate.move_to(P(3.4, 0.6)), rt=0.35)
        self.say("PQ：高优先级永远先走 · 低优先级可能「饿死」", (0, -1.6), REDC, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        q = self.queues(["类 1 · 40%", "类 2 · 40%", "类 3 · 20%"], [TEAL, AMBER, PURPLEC])
        ps = [self.fill(q[k], [c] * 3) for k, c in enumerate([TEAL, AMBER, PURPLEC])]
        for k in (0, 1, 0, 1, 2):
            p = ps[k][0] if len(ps[k]) else None
            if p is not None:
                self.run(p.animate.move_to(P(3.4, 0.6)), rt=0.3)
                ps[k].remove(p)
        self.say("WFQ / CBQ：按权重或比例轮流发送", (0, -1.6), TEAL, 24, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        q = self.queues(["语音 · 严格优先（限上限）", "视频 · 30%", "业务 · 30%", "其他"], [GREENC, AMBER, TEAL, GREYC])
        self.fill(q[0], [GREENC, GREENC])
        self.fill(q[1], [AMBER] * 3)
        self.say("LLQ = PQ + CBQ · 低时延 + 公平", (1.2, -2.3), GREENC, 26, True)
        self.hold()


class E14C4(Ep):
    CID, EP, TITLE = "e14c4", EPN, "第四节 · 拥塞避免、限速与整形"
    BEATS = ["队列满了，新来的报文全部丢弃，叫尾丢弃。大量 TCP 连接会同时降速、又同时提速，带宽忽高忽低，这叫 TCP 全局同步。",
             "WRED，加权随机早期检测：队列快满之前，就按权重随机丢一部分低优先级报文，让 TCP 错峰降速。",
             "限速靠令牌桶：系统按承诺速率 CIR 往桶里放令牌，报文拿到令牌才能发送，桶的容量决定允许多大的突发。",
             "流量监管 CAR：超出的报文直接丢弃或重新标记；流量整形：超出的报文先缓存起来，平滑地发出去，但会增加时延。",
             "配置上，华为用 MQC 三步走：流分类、流行为、流策略，再应用到接口；思科对应的是 class-map、policy-map 和 service-policy。",
             "小结：分类标记认清谁是谁，队列调度决定谁先走，WRED 防同步，令牌桶管速率。",
             "下一集：一份视频，怎么同时高效地送给成千上万人？组播。"]

    def b0(self):
        g = VGroup(*[Line(P(-6 + k * 0.1, 0), P(-6 + k * 0.1, 0), color=TEAL) for k in range(1)])
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 5], x_length=8, y_length=3.0, tips=False, axis_config={"color": GREYC}).move_to(P(0, 0.6))
        curve = ax.plot(lambda x: 5 + 4 * np.sin(x * 1.6), color=REDC, stroke_width=4)
        self.run(Create(ax), rt=0.4)
        self.run(Create(curve), rt=1.4)
        self.add(T("链路利用率：忽高忽低", 22, REDC).next_to(ax, UP, buff=0.1))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        r = Rectangle(width=6, height=0.8).set_stroke(GREYC, 2).move_to(P(0, 1.0))
        fill = Rectangle(width=4.2, height=0.7).set_fill(AMBER, 0.6).set_stroke(width=0).move_to(r).align_to(r, LEFT).shift(RIGHT * 0.05)
        th1 = DashedLine(P(-0.6, 1.6), P(-0.6, 0.4), color=AMBER)
        th2 = DashedLine(P(2.4, 1.6), P(2.4, 0.4), color=REDC)
        self.add(r, fill)
        self.run(Create(th1), Create(th2), FadeIn(T("开始随机丢", 18, AMBER).next_to(th1, UP, buff=0.05)), FadeIn(T("全部丢弃", 18, REDC).next_to(th2, UP, buff=0.05)), rt=0.6)
        self.say("低优先级先丢、丢得多 · 高优先级少丢", (0, -0.4), WHITEC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        bucket = VGroup(Line(P(-1, 1.6), P(-1, -0.4)), Line(P(-1, -0.4), P(1, -0.4)), Line(P(1, -0.4), P(1, 1.6))).set_stroke(TEAL, 5)
        self.add(bucket, T("令牌桶 · 容量 CBS", 22, TEAL).next_to(bucket, DOWN, buff=0.1))
        toks = VGroup(*[Dot(P(-0.6 + (k % 4) * 0.4, -0.15 + (k // 4) * 0.35), radius=0.12, color=AMBER) for k in range(8)])
        self.run(LaggedStart(*[FadeIn(t, shift=DOWN * 1.2) for t in toks], lag_ratio=0.1), FadeIn(T("按 CIR 放令牌", 22, AMBER).move_to(P(0, 2.3))), rt=1.2)
        for k in range(3):
            p = packet(GREENC, 0.8).move_to(P(-4.4, 0.6))
            self.add(p)
            self.run(p.animate.move_to(P(4.2, 0.6)), FadeOut(toks[7 - k]), rt=0.5)
            self.remove(p)
        self.say("拿到令牌才能发", (4.2, 1.4), GREENC, 22, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        ax1 = Axes(x_range=[0, 10, 1], y_range=[0, 10, 5], x_length=5, y_length=2.2, tips=False, axis_config={"color": GREYC}).move_to(P(-3.3, 0.6))
        ax2 = ax1.copy().move_to(P(3.3, 0.6))
        f = lambda x: 5 + 3.5 * np.sin(x * 1.3)
        self.run(Create(ax1), Create(ax2), rt=0.4)
        lim1 = DashedLine(ax1.c2p(0, 6), ax1.c2p(10, 6), color=AMBER)
        lim2 = DashedLine(ax2.c2p(0, 6), ax2.c2p(10, 6), color=AMBER)
        c1 = ax1.plot(lambda x: min(f(x), 6), color=REDC, stroke_width=4)
        c2 = ax2.plot(lambda x: 5.3 + 0.5 * np.sin(x * 2), color=GREENC, stroke_width=4)
        self.run(Create(lim1), Create(lim2), Create(c1), Create(c2), rt=1.2)
        self.add(T("监管 CAR：超出 → 丢弃 / 重标记", 22, REDC, True).next_to(ax1, UP, buff=0.1), T("整形：超出 → 缓存后平滑发送", 22, GREENC, True).next_to(ax2, UP, buff=0.1))
        self.hold()

    def b4(self):
        self.wipe(0.3)
        steps = [("traffic classifier", "流分类：匹配谁", TEAL), ("traffic behavior", "流行为：怎么处理", AMBER), ("traffic policy", "流策略：绑定二者", PURPLEC), ("应用到接口", "入 / 出方向", GREENC)]
        g = VGroup(*[VGroup(tag(a, c, 22), T(b, 20, GREYC)).arrange(DOWN, buff=0.12) for a, b, c in steps]).arrange(RIGHT, buff=0.4).move_to(P(0, 0.9))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.25), rt=1.2)
        self.say("思科：class-map → policy-map → service-policy", (0, -0.8), GREYC, 24, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.cards([("分类标记", ["802.1p · DSCP", "信任边界"], TEAL), ("队列调度", ["PQ · WFQ · CBQ · LLQ"], AMBER), ("拥塞避免", ["WRED 防全局同步"], PURPLEC), ("限速整形", ["令牌桶 · CAR · GTS"], GREENC)],
                   y=0.3, rt=1.4, head_size=28, body_size=21)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("组播", WHITEC, 100, (0, 0.5))
        self.hold()


CHAPTERS = [E14C0, E14C1, E14C2, E14C3, E14C4]
