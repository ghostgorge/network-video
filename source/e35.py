from kit import *

EPN = 35
TERM = dict(pos=(0, 0.35), w=11.6, rows=8)


def campus(self, rt=0.9):
    nodes = {"C": ("l3", None, (0, 2.1), PURPLEC, 0.85), "D1": ("l3", None, (-4.2, 0.8), BLUEC, 0.7), "D2": ("l3", None, (0, 0.8), BLUEC, 0.7),
             "D3": ("l3", None, (4.2, 0.8), BLUEC, 0.7), "A1": ("switch", "1F", (-4.2, -0.7), TEAL, 0.65), "A2": ("switch", "2F", (0, -0.7), TEAL, 0.65),
             "A3": ("switch", "3F-A", (3.2, -0.7), TEAL, 0.65), "A4": ("switch", "3F-B", (5.2, -0.7), TEAL, 0.65)}
    self.build(nodes, [("C", "D1"), ("C", "D2"), ("C", "D3"), ("D1", "A1"), ("D2", "A2"), ("D3", "A3"), ("D3", "A4"), ("A3", "A4")], rt=rt)
    self.add(T("核心", 18, GREYC).next_to(self.N["C"], RIGHT, buff=0.12), *[T(f"汇聚 {k}", 17, GREYC).next_to(self.N[f"D{k}"], RIGHT, buff=0.1) for k in (1, 2, 3)])


def storm(self, rt=0.9):
    self.go_many([["A3", "D3", "C"], ["A4", "D3", "C"], ["C", "D1", "A1"], ["C", "D2", "A2"]], REDC, rt=rt, s=0.6)


class E35C0(Ep):
    CID, EP, HOOK = "e35c0", EPN, True
    TITLE, SHORT = "排错篇 · 案例复盘：一次全网中断", "排错 · 案例复盘"
    BEATS = ["周一早上九点，全公司同时断网，电话被打爆。这一集，完整复盘一次全网中断。",
             "我们会看到：故障怎么被发现，范围怎么一步步缩小，根因是什么，事后又怎样避免再次发生。",
             "这也是排错篇的收官：把前面三集的方法和场景，串成一次完整的实战。"]

    def b0(self):
        campus(self)
        for _ in range(2):
            storm(self, 0.6)
        self.say("周一 09:00 · 全公司断网", (0, -1.8), REDC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        g = VGroup(*[tag(n, c, 28) for n, c in [("发现", REDC), ("止血", AMBER), ("定位", PURPLEC), ("修复", GREENC), ("复盘", BLUEC)]]).arrange(RIGHT, buff=0.6).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.08, color=GREYC) for k in range(4)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.2), rt=1.4)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("第 31 集", "方法论", TEAL), ("第 32 集", "二层故障", AMBER), ("第 33 集", "三层故障", PURPLEC), ("第 34 集", "出口与安全", REDC)], y=0.6, rt=1.2, head_size=28)
        self.say("→ 一次完整实战", (0, -1.2), GREENC, 30, True)
        self.hold()


class E35C1(Ep):
    CID, EP, TITLE = "e35c1", EPN, "第一节 · 现象与止血"
    BEATS = ["九点零五分，告警平台同时报出几十台接入交换机离线，用户全部无法访问业务系统和互联网。",
             "范围是全公司，问题大概率在核心层。值班工程师登录核心交换机，命令行极其卡顿，CPU 长时间百分之百。",
             "第一优先级是止血，而不是找根因。查看接口流量，发现汇聚 3 的上联口广播流量异常，果断把这个端口关闭。",
             "两分钟后，核心 CPU 回落，其他楼层恢复正常，只剩汇聚 3 下面的三楼仍然断网。影响范围，从全公司缩小到了一层楼。"]

    def b0(self):
        campus(self)
        for k in ("A1", "A2", "A3", "A4"):
            self.run(self.N[k][0].animate.set_stroke(REDC, 4), rt=0.15)
        self.say("09:05 · 告警：几十台接入交换机离线", (0, -1.8), REDC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cli(["<Core>display cpu-usage", "  CPU Usage : 100%   Max : 100%", "<Core>display interface brief", "Interface    InUti     OutUti    inErrors",
                  "GE1/0/1      2.1%      3.5%      0", "GE1/0/2      1.8%      2.9%      0", "GE1/0/3      97.6%     12.4%     0    ← 汇聚 3"], title="Core · 卡顿", rt=2.0, **TERM)
        self.cli_hl(1, color=REDC)
        self.cli_hl(7, color=REDC)
        self.hold()

    def b2(self):
        self.cli_add(["[Core-GigabitEthernet1/0/3]shutdown   ! 先止血"], rt=0.6)
        self.cli_hl(1, color=AMBER)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        campus(self, 0.6)
        self.cross("C", "D3")
        for k in ("D1", "D2", "A1", "A2"):
            self.run(self.N[k][0].animate.set_stroke(GREENC, 4), rt=0.12)
        for k in ("A3", "A4"):
            self.run(self.N[k][0].animate.set_stroke(REDC, 4), rt=0.12)
        self.say("全公司 → 只剩三楼", (0, -1.8), AMBER, 30, True)
        self.hold()


class E35C2(Ep):
    CID, EP, TITLE = "e35c2", EPN, "第二节 · 定位根因"
    BEATS = ["接下来在汇聚 3 上排查：display stp brief 发现所有端口都在转发，没有任何端口被阻塞。",
             "翻看变更记录：周末有人对汇聚 3 做过割接，换上了一台新交换机。",
             "对比新旧配置，新交换机上没有开启生成树；三楼两台接入交换机互联，又都上联汇聚 3，恰好构成了一个环路。",
             "而核心和汇聚之间也没有配置广播风暴抑制，环路产生的广播洪流一路打到核心，把整个网络拖垮。"]

    def b0(self):
        self.cli(["<Dist3>display stp brief", "  Info: STP is not enabled.", "<Dist3>display interface brief | include up", "  GE0/0/1   up   up   (A3)", "  GE0/0/2   up   up   (A4)",
                  "  GE0/0/24  up   up   (Core)"], title="汇聚 3", rt=1.6, **TERM)
        self.cli_hl(5, color=REDC)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table("变更记录", ["时间", "设备", "操作", "执行人"], [["周六 22:00", "汇聚 3", "硬件更换 · 导入配置", "外包工程师"], ["周日 01:30", "汇聚 3", "割接完成 · 简单 ping 测试", "外包工程师"]],
                   (0, 0.6), AMBER, 21, [2.4, 1.8, 4.4, 2.4], rt=1.1, rowh=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        campus(self, 0.6)
        tri = Polygon(self.c("D3"), self.c("A3"), self.c("A4"), color=REDC, stroke_width=4).set_fill(REDC, 0.1)
        self.run(Create(tri), rt=0.6)
        self.say("汇聚 3：新设备 · 未开 STP", (4.2, 2.4), REDC, 22, True)
        for _ in range(2):
            self.go(["D3", "A3", "A4", "D3"], REDC, rt=0.6, s=0.6)
        self.hold()

    def b3(self):
        storm(self, 0.7)
        storm(self, 0.6)
        self.ptag("C", "D3", "无风暴抑制", REDC, 0.62, 0.42)
        self.say("一个环路 → 拖垮全网", (0, -1.8), REDC, 28, True)
        self.hold()


class E35C3(Ep):
    CID, EP, TITLE = "e35c3", EPN, "第三节 · 修复与验证"
    BEATS = ["修复：在新的汇聚交换机上开启 MSTP，配置与全网一致的域名和实例映射，再开启 BPDU 保护和环路保护。",
             "确认 display stp brief 里有端口进入阻塞状态之后，再恢复核心上被关闭的端口。",
             "随后验证：三楼用户访问业务正常，核心 CPU 平稳，全网生成树的根桥位置没有变化。",
             "从发现到止血用了十五分钟，从止血到彻底恢复，又用了一个小时。"]

    def b0(self):
        self.cli(["[Dist3]stp mode mstp", "[Dist3]stp region-configuration", "[Dist3-mst-region]region-name CAMPUS", "[Dist3-mst-region]instance 1 vlan 10 to 30",
                  "[Dist3-mst-region]active region-configuration", "[Dist3]stp bpdu-protection", "[Dist3-GigabitEthernet0/0/1]stp loop-protection"], title="汇聚 3", rt=2.0, **TERM)
        self.hold()

    def b1(self):
        self.cli_add(["<Dist3>display stp brief", "   1   GE0/0/2   ALTE   DISCARDING   ✓", "[Core-GigabitEthernet1/0/3]undo shutdown"], rt=1.1)
        self.cli_hl(2)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        campus(self, 0.6)
        for k in ("D1", "D2", "D3", "A1", "A2", "A3", "A4"):
            self.N[k][0].set_stroke(GREENC, 4)
        x = VGroup(Circle(0.13, color=AMBER, stroke_width=4).set_fill(BG, 1), Line(LEFT * 0.09, RIGHT * 0.09, color=AMBER, stroke_width=4)).move_to((self.c("A3") + self.c("A4")) / 2)
        self.run(FadeIn(x, scale=1.5), rt=0.3)
        self.go_many([["A3", "D3", "C"], ["A4", "D3", "C"], ["A1", "D1", "C"], ["A2", "D2", "C"]], GREENC, rt=1.0, s=0.6)
        self.say("业务正常 · CPU 平稳 · 根桥不变", (0, -1.8), GREENC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        line = Line(P(-5.2, 0.6), P(5.2, 0.6), color=GREYC, stroke_width=4)
        self.run(Create(line), rt=0.4)
        for x, t, d, c in [(-5.2, "09:05", "告警 · 全网中断", REDC), (-1.8, "09:20", "关闭上联 · 止血", AMBER), (5.2, "10:20", "开启 STP · 全部恢复", GREENC)]:
            dot = Dot(P(x, 0.6), radius=0.12, color=c)
            self.run(FadeIn(dot, scale=2), FadeIn(T(t, 26, c, True).next_to(dot, UP, buff=0.2)), FadeIn(T(d, 20, WHITEC).next_to(dot, DOWN, buff=0.2)), rt=0.5)
        self.add(BraceBetweenPoints(P(-5.2, -0.4), P(-1.8, -0.4), DOWN, color=AMBER), T("15 分钟", 20, AMBER).move_to(P(-3.5, -1.2)),
                 BraceBetweenPoints(P(-1.8, -0.4), P(5.2, -0.4), DOWN, color=GREENC), T("1 小时", 20, GREENC).move_to(P(1.7, -1.2)))
        self.hold()


class E35C4(Ep):
    CID, EP, TITLE = "e35c4", EPN, "第四节 · 复盘改进与小结"
    BEATS = ["事后复盘，写下五条改进。第一，割接必须有标准配置模板和检查清单，生成树是必检项。",
             "第二，核心和汇聚之间开启广播风暴抑制，把故障挡在汇聚层以内。第三，接入端口一律配置边缘端口和 BPDU 保护。",
             "第四，监控里增加 CPU 和广播流量的阈值告警，让问题在扩散之前就被发现。第五，割接安排在有人值守的时段，并准备好回退方案。",
             "这次故障的根因只是一个没开的生成树，却让全公司停摆了一个多小时。网络运维，细节决定成败。",
             "排错篇到这里结束。下一集开始备考篇：认证体系与学习路线。"]

    def items(self, upto):
        rows = [("1", "割接模板 + 检查清单（STP 必检）", TEAL), ("2", "核心 / 汇聚间广播风暴抑制", AMBER), ("3", "接入口：边缘端口 + BPDU 保护", PURPLEC),
                ("4", "CPU / 广播流量阈值告警", REDC), ("5", "有人值守的割接窗口 + 回退方案", GREENC)]
        g = VGroup(*[VGroup(T(n, 26, c, True), T(t, 24, WHITEC)).arrange(RIGHT, buff=0.35) for n, t, c in rows]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(P(0, 0.5))
        return g

    def b0(self):
        g = self.items(5)
        self.M["g"] = g
        self.say("复盘 · 五条改进", (0, 2.5), WHITEC, 28, True)
        self.run(FadeIn(g[0], shift=RIGHT * 0.3), rt=0.5)
        self.hold()

    def b1(self):
        self.run(FadeIn(self.M["g"][1], shift=RIGHT * 0.3), rt=0.5)
        self.run(FadeIn(self.M["g"][2], shift=RIGHT * 0.3), rt=0.5)
        self.hold()

    def b2(self):
        self.run(FadeIn(self.M["g"][3], shift=RIGHT * 0.3), rt=0.5)
        self.run(FadeIn(self.M["g"][4], shift=RIGHT * 0.3), rt=0.5)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("细节决定成败", AMBER, 80, (0, 0.6))
        self.say("一个没开的生成树 = 全公司停摆一小时", (0, -0.8), WHITEC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("排错篇完结 · 下一集", (0, 1.8), GREYC, 30)
        self.big("备考篇 · 认证体系与学习路线", WHITEC, 56, (0, 0.5))
        self.hold()


CHAPTERS = [E35C0, E35C1, E35C2, E35C3, E35C4]
