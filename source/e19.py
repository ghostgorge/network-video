from kit import *

EPN = 19


class E19C0(Ep):
    CID, EP, HOOK = "e19c0", EPN, True
    TITLE, SHORT = "WLAN：无线局域网", "WLAN 无线局域网"
    BEATS = ["家里一台无线路由器就够了；可一栋办公楼有几百个 AP，为什么还要一台 AC 统一管着？",
             "无线比有线难得多：空气是共享的，信号会衰减、会互相干扰，用户还会到处走动。",
             "这一集：Wi-Fi 的代际演进、信道规划、AC 加 AP 架构与 CAPWAP，以及漫游。"]

    def b0(self):
        nodes = {"H": ("ap", "家用路由器", (-4.6, 0.6), GREENC, 1.3)}
        self.build(nodes, rt=0.5)
        self.run(FadeIn(coverage(self.c("H"), 1.5)), rt=0.4)
        aps = {f"a{k}": ("ap", None, (0.9 + (k % 4) * 1.55, 1.5 - (k // 4) * 1.4), GREENC, 0.75) for k in range(8)}
        self.build(aps | {"C": ("server", "AC", (3.2, -1.6), AMBER, 0.9)}, rt=0.8)
        self.run(*[Create(DashedLine(self.c("C"), self.c(f"a{k}"), color=AMBER, stroke_width=2).set_z_index(-2)) for k in range(8)], rt=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("共享介质", ["同一时刻只能一个人说话"], TEAL), ("衰减", ["距离、墙体都会削弱信号"], AMBER), ("干扰", ["同频 AP 互相抢信道"], REDC), ("移动", ["用户走动要不断线"], PURPLEC)],
                   y=0.4, rt=1.4, head_size=30, body_size=20)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("802.11", "Wi-Fi 代际", TEAL), ("信道规划", "2.4G / 5G", AMBER), ("AC + AP", "CAPWAP", PURPLEC), ("漫游", "走动不断网", GREENC)], y=0.5, rt=1.3, head_size=32)
        self.hold()


class E19C1(Ep):
    CID, EP, TITLE = "e19c1", EPN, "第一节 · 802.11 与 Wi-Fi 代际"
    BEATS = ["无线局域网遵循 IEEE 802.11 标准。我们常说的 Wi-Fi 4、5、6、7，就是它的不同代。",
             "Wi-Fi 4 是 802.11n，支持 2.4G 和 5G；Wi-Fi 5 是 802.11ac，只工作在 5G，速率大幅提升。",
             "Wi-Fi 6 是 802.11ax，引入 OFDMA，一次能同时给多个终端传数据，人多的场景效率大增；Wi-Fi 7 是 802.11be，支持 320M 信道和多链路同时工作。",
             "空气没法像网线那样检测冲突，所以无线用 CSMA/CA：发送前先听，信道空闲再发，发完等对方确认。",
             "终端怎么连上网络？AP 周期性发送 Beacon，广播自己的 SSID；终端也可以主动发探测请求。随后完成认证和关联，才能开始通信。"]

    def b0(self):
        self.build({"A": ("ap", "AP", (0, 0.6), GREENC, 1.4)}, rt=0.5)
        self.run(FadeIn(coverage(self.c("A"), 2.2)), rt=0.5)
        self.say("IEEE 802.11 = WLAN 的规则", (0, -1.9), TEAL, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table(None, ["代际", "标准", "频段", "关键词"],
                   [["Wi-Fi 4", "802.11n", "2.4G / 5G", "MIMO"], ["Wi-Fi 5", "802.11ac", "5G", "更宽信道 · 更高速率"]],
                   (0, 0.9), TEAL, 24, [2.2, 2.6, 2.6, 4.2], rt=1.2, rowh=0.62)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["代际", "标准", "频段", "关键词"],
                   [["Wi-Fi 6", "802.11ax", "2.4G / 5G", "OFDMA · 高密"], ["Wi-Fi 7", "802.11be", "2.4G / 5G / 6G", "320MHz · 多链路 MLO"]],
                   (0, 1.5), AMBER, 24, [2.2, 2.6, 2.8, 4.2], rt=1.0, rowh=0.62)
        # OFDMA: one frame split into resource units for several users
        cols = [TEAL, AMBER, PURPLEC, GREENC]
        bar_old = VGroup(*[Rectangle(width=1.4, height=0.5).set_fill(c, 0.85).set_stroke(BG, 2) for c in cols]).arrange(RIGHT, buff=0.05).move_to(P(-3.4, -0.9))
        bar_new = VGroup(*[Rectangle(width=1.4, height=0.12).set_fill(c, 0.85).set_stroke(BG, 1) for c in cols]).arrange(DOWN, buff=0.02).move_to(P(3.4, -0.9))
        self.run(FadeIn(T("以前：一个接一个", 20, GREYC).next_to(bar_old, UP, buff=0.12)), LaggedStart(*[FadeIn(b) for b in bar_old], lag_ratio=0.3), rt=0.8)
        self.run(FadeIn(T("OFDMA：同一时刻分给多人", 20, AMBER).next_to(bar_new, UP, buff=0.12)), FadeIn(bar_new), rt=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"P": ("pc", "终端", (-4.0, 0.6)), "A": ("ap", "AP", (4.0, 0.6), GREENC, 1.2)}, rt=0.5)
        ear = self.say("① 先听：信道空闲吗？", (-4.0, 2.2), TEAL, 22, True)
        self.go(["P", "A"], TEAL, rt=0.9, text="数据", s=0.85)
        self.say("② 发送", (0, 1.4), TEAL, 22, True)
        self.go(["A", "P"], GREENC, rt=0.8, text="ACK", s=0.8)
        self.say("③ 对方确认 ACK", (0, -0.3), GREENC, 22, True)
        self.say("CSMA/CA · 冲突避免", (0, -1.6), AMBER, 28, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"P": ("pc", "终端", (-4.6, 0.4)), "A": ("ap", "AP", (4.4, 0.4), GREENC, 1.2)}, rt=0.5)
        self.say("SSID: Office", (4.6, -0.9), GREENC, 20, True)
        steps = [("Beacon / 探测", AMBER, -1), ("认证", TEAL, 1), ("关联", PURPLEC, 1), ("通信", GREENC, 1)]
        for k, (t, c, d) in enumerate(steps):
            y = 1.6 - k * 0.62
            a, b = (P(3.5, y), P(-3.7, y)) if d < 0 else (P(-3.7, y), P(3.5, y))
            ar = Arrow(a, b, color=c, buff=0, stroke_width=4)
            self.run(GrowArrow(ar), FadeIn(T(f"{k + 1}  {t}", 20, c, True).next_to(ar, UP, buff=0.02)), rt=0.5)
        self.hold()


class E19C2(Ep):
    CID, EP, TITLE = "e19c2", EPN, "第二节 · 频段与信道规划"
    BEATS = ["2.4G 频段穿墙好、覆盖远，但在国内只有 1、6、11 三个互不重叠的信道，周围设备又多，干扰严重。",
             "5G 频段信道多、速度快，但穿墙能力差，距离一远衰减就很厉害。",
             "相邻的 AP 如果用同一个信道，就会互相干扰，只能排队发送。所以规划信道要像蜂窝一样，让相邻 AP 错开。",
             "AP 的功率也不是越大越好：覆盖重叠太多，同频干扰更严重，终端还会粘着远处的 AP 不放。高密场景应该多布 AP、降低功率。",
             "企业 WLAN 一般由 AC 自动做射频调优：自动选择信道、调整功率，避开干扰。"]

    def chans(self, y, hi=(1, 6, 11)):
        g = VGroup()
        for ch in range(1, 14):
            x = -5.2 + (ch - 1) * 0.8
            col = AMBER if ch in hi else GREYC
            arc = Arc(radius=1.0, start_angle=PI * 0.15, angle=PI * 0.7, color=col, stroke_width=4 if ch in hi else 1.5,
                      stroke_opacity=1 if ch in hi else 0.45).stretch(1.0, 0).move_to(P(x, y))
            g.add(VGroup(arc, T(str(ch), 18, col, ch in hi).move_to(P(x, y - 0.7))))
        return g

    def b0(self):
        g = self.chans(0.8)
        self.say("2.4GHz · 13 个信道，但彼此重叠", (0, 2.3), TEAL, 26, True)
        self.run(LaggedStart(*[Create(x) for x in g], lag_ratio=0.08), rt=1.4)
        self.say("互不重叠：1 · 6 · 11", (0, -0.9), AMBER, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("2.4GHz", ["穿墙好 · 覆盖远", "3 个不重叠信道", "干扰多"], TEAL), ("5GHz", ["信道多 · 速度快", "穿墙差", "衰减快"], AMBER)], y=0.4, w=5.0, rt=1.1, body_size=24)
        self.hold()

    def cells(self, chs, r=1.15):
        pos = [(-2.0, 1.0), (0.0, 1.0), (2.0, 1.0), (-1.0, -0.7), (1.0, -0.7), (3.0, -0.7), (-3.0, -0.7)]
        cmap = {1: TEAL, 6: AMBER, 11: PURPLEC}
        out = VGroup()
        for (x, y), ch in zip(pos, chs):
            col = cmap[ch]
            out.add(VGroup(coverage(P(x, y), r, col, 0.13), i_ap(None, col, 0.6).move_to(P(x, y)), T(f"CH {ch}", 18, col, True).move_to(P(x, y - 0.55))))
        return out

    def b2(self):
        self.wipe(0.3)
        bad = self.cells([1, 1, 1, 1, 1, 1, 1])
        self.run(FadeIn(bad), rt=0.6)
        x = self.say("全用信道 1 → 互相干扰", (0, 2.3), REDC, 26, True)
        self.run(Wiggle(bad), rt=0.6)
        good = self.cells([1, 6, 11, 11, 1, 6, 6])
        self.run(FadeOut(x), Transform(bad, good), rt=0.8)
        self.say("相邻错开 1 / 6 / 11 · 蜂窝式规划", (0, 2.3), GREENC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.say("大功率 · 少 AP", (-3.4, 2.2), REDC, 24, True)
        a = VGroup(coverage(P(-4.3, 0.3), 1.9, REDC, 0.12), i_ap(None, REDC, 0.7).move_to(P(-4.3, 0.3)),
                   coverage(P(-2.5, 0.3), 1.9, REDC, 0.12), i_ap(None, REDC, 0.7).move_to(P(-2.5, 0.3)))
        self.run(FadeIn(a), rt=0.5)
        self.say("小功率 · 多 AP", (3.4, 2.2), GREENC, 24, True)
        b = VGroup(*[VGroup(coverage(P(1.9 + (k % 3) * 1.5, 1.0 - (k // 3) * 1.4), 0.75, [TEAL, AMBER, PURPLEC][(k + k // 3) % 3], 0.14),
                            i_ap(None, GREENC, 0.5).move_to(P(1.9 + (k % 3) * 1.5, 1.0 - (k // 3) * 1.4))) for k in range(6)])
        self.run(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.15), rt=0.8)
        self.say("重叠大 · 粘滞", (-3.4, -1.9), REDC, 22)
        self.say("高密场景 ✓", (3.4, -1.9), GREENC, 22, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"C": ("server", None, (0, 1.8), AMBER)}, rt=0.4)
        self.say("AC · 自动射频调优", (1.9, 1.85), AMBER, 22, True)
        self.build({f"a{k}": ("ap", None, (-4.5 + k * 3.0, -0.6), GREENC, 0.9) for k in range(4)}, [("C", f"a{k}", AMBER) for k in range(4)], rt=0.7)
        self.go_many([["C", f"a{k}"] for k in range(4)], AMBER, rt=0.9, text="信道 / 功率", s=0.7)
        for k, t in enumerate(["CH 1", "CH 6", "CH 11", "CH 1"]):
            self.add(T(t, 18, TEAL, True).next_to(self.N[f"a{k}"], DOWN, buff=0.12))
        self.hold()


class E19C3(Ep):
    CID, EP, TITLE = "e19c3", EPN, "第三节 · AC + AP 与 CAPWAP"
    BEATS = ["家用无线路由器是胖 AP，自己就是一台完整的设备。可企业里成百上千个 AP，一台台单独配置，根本管不过来。",
             "所以企业用 AC 加瘦 AP：AP 只负责收发无线信号，配置、认证、射频调优全部由 AC 统一管理。",
             "AP 和 AC 之间用 CAPWAP 协议：AP 上电先通过 DHCP 拿到地址，再去发现 AC，建立隧道。控制隧道用 UDP 5246，数据隧道用 UDP 5247。",
             "业务数据有两种转发方式。直接转发：数据从 AP 直接进入有线网络，不经过 AC。隧道转发：数据全部封装进 CAPWAP，送到 AC 集中处理。",
             "一个 AP 可以同时发多个 SSID，比如员工网和访客网，分别映射到不同的 VLAN，实现隔离。"]

    def b0(self):
        self.say("胖 AP", (-3.6, 2.3), TEAL, 28, True)
        self.build({"F": ("ap", "自带配置 · 认证 · 路由", (-3.6, 0.8), TEAL, 1.3)}, rt=0.5)
        self.say("× 几百台 = 运维噩梦", (3.4, 2.3), REDC, 28, True)
        g = VGroup(*[i_ap(None, GREYC, 0.5).move_to(P(1.6 + (k % 6) * 0.7, 1.2 - (k // 6) * 0.7)) for k in range(24)])
        self.run(LaggedStart(*[FadeIn(x, scale=0.5) for x in g], lag_ratio=0.03), rt=1.0)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"C": ("server", None, (0, 1.7), AMBER, 1.1)}, rt=0.4)
        self.say("AC 无线控制器", (-2.1, 1.75), AMBER, 24, True)
        self.build({f"a{k}": ("ap", "瘦 AP" if k == 0 else None, (-5.0 + k * 2.5, -0.8), GREENC, 0.9) for k in range(5)},
                   [("C", f"a{k}", AMBER) for k in range(5)], rt=0.8)
        self.bul(["配置下发", "用户认证", "射频调优"], (4.8, 1.8), 22, AMBER, rt=0.8, buff=0.2)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("ap", "AP", (-4.6, 0.2), GREENC, 1.2), "D": ("server", "DHCP", (0, 2.0), BLUEC, 0.8), "C": ("server", "AC", (4.6, 0.2), AMBER, 1.1)}, rt=0.6)
        self.go(["A", "D"], BLUEC, rt=0.6, text="① 拿 IP", s=0.75)
        self.go(["A", "C"], TEAL, rt=0.7, text="② 发现 AC", s=0.8)
        t1 = RoundedRectangle(corner_radius=0.15, width=7.4, height=0.42).set_stroke(AMBER, 3).set_fill(AMBER, 0.1).move_to(P(0, -0.35))
        t2 = RoundedRectangle(corner_radius=0.15, width=7.4, height=0.42).set_stroke(GREENC, 3).set_fill(GREENC, 0.1).move_to(P(0, -1.0))
        self.run(Create(t1), FadeIn(T("控制隧道 · UDP 5246", 20, AMBER, True).move_to(t1)), rt=0.5)
        self.run(Create(t2), FadeIn(T("数据隧道 · UDP 5247", 20, GREENC, True).move_to(t2)), rt=0.5)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        nodes = {"P": ("pc", "手机", (-5.6, 0.0)), "A": ("ap", "AP", (-3.0, 0.0), GREENC), "S": ("switch", "接入交换机", (0, 0.0)),
                 "R": ("l3", "核心", (3.0, 0.0)), "C": ("server", "AC", (0.0, 2.0), AMBER, 0.85)}
        self.build(nodes, [("P", "A", GREENC), ("A", "S"), ("S", "R"), ("S", "C")], rt=0.7)
        self.say("直接转发", (-4.6, -1.3), TEAL, 22, True)
        self.go(["P", "A", "S", "R"], TEAL, rt=1.0, text="数据", s=0.8)
        self.say("隧道转发", (4.6, -1.3), AMBER, 22, True)
        self.go(["P", "A", "S", "C", "S", "R"], AMBER, rt=1.4, text="CAPWAP", s=0.8)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"A": ("ap", "AP", (-3.6, 0.4), GREENC, 1.3)}, rt=0.4)
        s1 = tag("SSID: Staff → VLAN 10", TEAL, 22)
        s2 = tag("SSID: Guest → VLAN 20", AMBER, 22)
        VGroup(s1, s2).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(P(2.2, 0.4))
        self.run(Create(Line(self.c("A") + RIGHT * 0.5, s1.get_left(), color=TEAL)), FadeIn(s1), rt=0.5)
        self.run(Create(Line(self.c("A") + RIGHT * 0.5, s2.get_left(), color=AMBER)), FadeIn(s2), rt=0.5)
        self.say("访客只能上网 · 访问不到内网", (0, -1.7), WHITEC, 24, True)
        self.hold()


class E19C4(Ep):
    CID, EP, TITLE = "e19c4", EPN, "第四节 · 漫游与小结"
    BEATS = ["拿着手机从一个 AP 走到另一个 AP，连接不断，这叫漫游。注意，漫游是终端自己决定的：信号变弱，它就去找更好的 AP。",
             "同一个 AC 下的二层漫游，终端 IP 不变；跨 AC、跨网段的三层漫游，数据会绕回原来的归属 AC，同样保持 IP 不变。",
             "为了漫游更快：802.11k 告诉终端附近有哪些 AP，802.11v 引导终端切换，802.11r 预先完成认证，切换只需要几十毫秒。",
             "小结：802.11 定义规则，信道规划减少干扰，AC 加 AP 统一管理，CAPWAP 连接两者，漫游保证移动中不断网。",
             "下一集：802.1X 与 AAA，网络怎么知道接进来的是谁。"]

    def b0(self):
        self.build({"A": ("ap", "AP1", (-3.0, 0.6), GREENC, 1.1), "B": ("ap", "AP2", (3.0, 0.6), GREENC, 1.1)}, rt=0.5)
        self.run(FadeIn(coverage(self.c("A"), 2.2, TEAL, 0.1)), FadeIn(coverage(self.c("B"), 2.2, AMBER, 0.1)), rt=0.4)
        ph = i_pc(None, WHITEC, 0.5).move_to(P(-4.2, -0.6))
        ln = always_redraw(lambda: DashedLine(ph.get_center(), self.c("A") if ph.get_center()[0] < 0 else self.c("B"),
                                              color=TEAL if ph.get_center()[0] < 0 else AMBER, stroke_width=3))
        self.add(ph, ln)
        self.run(ph.animate.move_to(P(4.2, -0.6)), rt=2.0, rate_func=linear)
        self.say("终端主动决定：信号弱了就换", (0, -1.9), WHITEC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        nodes = {"C1": ("server", None, (-3.2, 1.8), AMBER, 0.85), "C2": ("server", None, (3.2, 1.8), AMBER, 0.85),
                 "A1": ("ap", "AP1", (-3.2, -0.4), GREENC), "A2": ("ap", "AP2", (3.2, -0.4), GREENC), "P": ("pc", "手机 10.1.1.8", (5.3, -0.4), WHITEC, 0.6)}
        self.build(nodes, [("C1", "A1"), ("C2", "A2"), ("C1", "C2", PURPLEC)], rt=0.8)
        self.add(T("AC1 · 归属", 20, AMBER, True).next_to(self.N["C1"], LEFT, buff=0.2), T("AC2", 20, AMBER, True).next_to(self.N["C2"], RIGHT, buff=0.2))
        self.go(["P", "A2", "C2", "C1"], PURPLEC, rt=1.4, text="绕回归属 AC", s=0.85)
        self.say("三层漫游 · IP 不变", (0, 0.6), PURPLEC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("802.11k", ["邻居报告", "附近有哪些 AP"], TEAL), ("802.11v", ["网络引导", "建议换到哪个 AP"], AMBER), ("802.11r", ["快速切换", "提前完成认证"], GREENC)],
                   y=0.6, rt=1.3, body_size=22)
        self.say("切换时间 → 几十毫秒", (0, -1.6), GREENC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("802.11", ["Wi-Fi 4/5/6/7", "CSMA/CA"], TEAL), ("信道规划", ["1 / 6 / 11", "降功率多布点"], AMBER), ("AC + AP", ["CAPWAP", "5246 / 5247"], PURPLEC), ("漫游", ["k / v / r"], GREENC)],
                   y=0.3, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("802.1X 与 AAA", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E19C0, E19C1, E19C2, E19C3, E19C4]
