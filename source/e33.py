from kit import *
from e32 import steps_bar

EPN = 33
TERM = dict(pos=(2.9, 0.45), w=7.8, rows=8)


def two(self, rt=0.7, pc="PC 192.168.1.10", sv="Server 10.2.2.2", c=GREYC):
    nodes = {"R1": ("router", None, (-5.6, 1.0), AMBER, 0.75), "R2": ("router", None, (-3.1, 1.0), AMBER, 0.75),
             "P": ("pc", pc, (-5.6, -0.9), TEAL, 0.6), "S": ("server", sv, (-3.1, -0.9), PURPLEC, 0.6)}
    self.build(nodes, [("R1", "R2", c, 4), ("R1", "P"), ("R2", "S")], rt=rt)
    self.add(T("R1", 18, GREYC).next_to(self.N["R1"], UP, buff=0.1), T("R2", 18, GREYC).next_to(self.N["R2"], UP, buff=0.1))


class E33C0(Ep):
    CID, EP, HOOK = "e33c0", EPN, True
    TITLE, SHORT = "排错篇 · 三层故障", "排错 · 三层"
    BEATS = ["二层通了，三层还会出问题：能 ping 通网关，却到不了目的地；路由协议邻居起不来；报文在两台路由器之间来回打转。",
             "这一集同样四个场景：回程路由缺失、OSPF 邻居起不来、路由环路、IP 地址冲突。",
             "还是四步走：现象、排查、根因、修复。"]

    def b0(self):
        two(self)
        self.go(["P", "R1", "R2", "R1", "R2"], REDC, rt=1.6, text="?", s=0.7)
        self.bul(["网关通 · 目的地不通", "邻居起不来", "报文来回打转"], (2.6, 0.5), 28, REDC, rt=1.0, buff=0.45)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("回程路由", "单向不通", AMBER), ("OSPF 邻居", "参数不一致", PURPLEC), ("路由环路", "TTL 耗尽", REDC), ("地址冲突", "时断时续", TEAL)], y=0.5, rt=1.3, head_size=30)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        g = VGroup(*[tag(n, c, 30) for n, c in [("现象", REDC), ("排查", AMBER), ("根因", PURPLEC), ("修复", GREENC)]]).arrange(RIGHT, buff=0.8).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.1, color=GREYC) for k in range(3)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.2), rt=1.2)
        self.hold()


class E33C1(Ep):
    CID, EP, TITLE = "e33c1", EPN, "第一节 · 场景一：回程路由缺失"
    BEATS = ["现象：PC 能 ping 通自己的网关，却 ping 不通对面的服务器；tracert 到第二跳就没有回应了。",
             "排查：在 R1 上直接 ping 服务器，能通；可带上源地址 192.168.1.254 再 ping，就不通了。说明去得了，回不来。",
             "根因：R2 上有去服务器的直连路由，却没有回到 192.168.1.0 网段的路由，回程报文被丢弃。",
             "修复：在 R2 上补一条回程路由，或者把这个网段宣告进路由协议。记住：路由是双向的，去程回程都要有。"]

    def b0(self):
        steps_bar(self, 0)
        two(self)
        self.cli(["PC>ping 192.168.1.254", "  Reply ✓", "PC>ping 10.2.2.2", "  Request timeout!", "PC>tracert 10.2.2.2", " 1  192.168.1.254", " 2  *  *  *"], title="PC", rt=1.6, **TERM)
        self.hold()

    def b1(self):
        steps_bar(self, 1)
        self.cli_add(["<R1>ping 10.2.2.2", "  Reply from 10.2.2.2 ✓", "<R1>ping -a 192.168.1.254 10.2.2.2", "  Request time out"], rt=1.2)
        self.cli_hl(1, color=REDC)
        self.go(["R1", "R2", "S"], GREENC, rt=0.6, text="去 ✓", s=0.7)
        self.go(["S", "R2"], REDC, rt=0.5, text="回 ✗", s=0.7)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        two(self, 0.4)
        self.cli(["<R2>display ip routing-table", "  10.0.12.0/24   Direct   GE0/0/0", "  10.2.2.0/24    Direct   GE0/0/1", "! 没有 192.168.1.0/24"], title="R2", rt=1.2, **TERM)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b3(self):
        steps_bar(self, 3)
        self.cli_add(["[R2]ip route-static 192.168.1.0 24 10.0.12.1", "PC>ping 10.2.2.2", "  Reply from 10.2.2.2 ✓"], rt=1.0)
        self.cli_hl(1)
        self.go(["P", "R1", "R2", "S", "R2", "R1", "P"], GREENC, rt=1.4, s=0.7)
        self.hold()


class E33C2(Ep):
    CID, EP, TITLE = "e33c2", EPN, "第二节 · 场景二：OSPF 邻居起不来"
    BEATS = ["现象：R1 和 R2 都配了 OSPF，接口也能互相 ping 通，可 display ospf peer 什么也看不到，学不到对方的路由。",
             "排查：display ospf error 查看错误统计，Hello timer mismatch 这一项在不断增加；再看两端接口，一边的 Hello 是 10 秒，另一边被改成了 15 秒。",
             "根因：Hello 和 Dead 时间不一致，邻居根本建立不起来。同类问题还有：区域号不同、认证不一致、网络类型不同、Router ID 冲突。",
             "修复：把两端改成一致，邻居几秒钟就进入 Full。排查 OSPF，display ospf error 是最快的入口。"]

    def b0(self):
        steps_bar(self, 0)
        two(self, c=REDC)
        self.cli(["<R1>ping 10.0.12.2", "  Reply ✓", "<R1>display ospf peer brief", "  (空)"], title="R1", rt=1.0, **TERM)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b1(self):
        steps_bar(self, 1)
        self.cli_add(["<R1>display ospf error", "  Hello timer mismatch : 37   ↑", "<R1>display ospf interface GE0/0/0  →  Hello 10", "<R2>display ospf interface GE0/0/0  →  Hello 15"], rt=1.4)
        self.cli_hl(3, color=REDC)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        items = [("Hello / Dead", REDC), ("区域号", AMBER), ("认证", PURPLEC), ("网络类型", BLUEC), ("Router ID 冲突", TEAL), ("MTU", GREENC)]
        g = VGroup(*[tag(t, c, 26) for t, c in items]).arrange_in_grid(rows=2, cols=3, buff=(0.5, 0.45)).move_to(P(0, 0.6))
        self.run(LaggedStart(*[FadeIn(x, scale=0.8) for x in g], lag_ratio=0.15), rt=1.4)
        self.hl(g[0], REDC)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps_bar(self, 3)
        two(self, 0.4, c=REDC)
        self.cli(["[R2-GigabitEthernet0/0/0]undo ospf timer hello", "OSPF 1: Neighbor 1.1.1.1 state changed from Loading to Full"], title="R2", rt=1.0, **TERM)
        self.cli_hl(1)
        self.paint("R1", "R2", GREENC)
        self.hold()


class E33C3(Ep):
    CID, EP, TITLE = "e33c3", EPN, "第三节 · 场景三：路由环路"
    BEATS = ["现象：访问 10.9.9.9 不通，tracert 显示报文在 R1 和 R2 之间来回跳，直到 TTL 耗尽。",
             "排查：R1 上去往 10.9.0.0/16 的路由指向 R2；R2 上只有 10.9.1.0 和 10.9.2.0 两个明细网段，找不到 10.9.9.9，就走了默认路由，而默认路由又指回 R1。",
             "根因：汇总路由覆盖了实际并不存在的地址，再加上默认路由，形成了环路。",
             "修复：在 R2 上为汇总网段配一条指向 NULL0 的黑洞路由。不存在的地址直接丢弃，环路就断了。"]

    def b0(self):
        steps_bar(self, 0)
        two(self, sv="10.9.1.0 · 10.9.2.0")
        self.cli(["PC>tracert 10.9.9.9", " 1  10.0.12.2", " 2  10.0.12.1", " 3  10.0.12.2", " 4  10.0.12.1", "  ……  TTL 耗尽"], title="PC", rt=1.4, **TERM)
        for _ in range(2):
            self.go(["R1", "R2", "R1"], REDC, rt=0.5, s=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        two(self, 0.4, sv="10.9.1.0 · 10.9.2.0")
        self.cli(["<R1>display ip routing-table 10.9.9.9", "  10.9.0.0/16   Static   →  10.0.12.2", "<R2>display ip routing-table 10.9.9.9", "  0.0.0.0/0     Static   →  10.0.12.1"], title="R1 / R2", rt=1.3, **TERM)
        self.cli_hl(3, color=REDC)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        self.build({"A": ("router", "R1", (-4.4, 0.5), AMBER, 0.9), "B": ("router", "R2", (-0.6, 0.5), AMBER, 0.9)}, rt=0.4)
        a = ArcBetweenPoints(self.c("A") + UP * 0.5, self.c("B") + UP * 0.5, angle=-PI / 2, color=REDC, stroke_width=5).add_tip()
        b = ArcBetweenPoints(self.c("B") + DOWN * 0.5, self.c("A") + DOWN * 0.5, angle=-PI / 2, color=REDC, stroke_width=5).add_tip()
        self.run(Create(a), Create(b), FadeIn(T("R1：10.9.0.0/16 → R2", 20, AMBER, True).next_to(a, UP, buff=0.08)),
                 FadeIn(T("R2：0.0.0.0/0 → R1", 20, AMBER, True).next_to(b, DOWN, buff=0.08)), rt=1.0)
        self.say("汇总 + 默认路由\n= 环路", (3.6, 0.5), REDC, 30, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps_bar(self, 3)
        two(self, 0.4, sv="10.9.1.0 · 10.9.2.0")
        self.cli(["[R2]ip route-static 10.9.0.0 16 NULL0", "PC>tracert 10.9.9.9", " 1  10.0.12.2", " 2  *  （在 R2 被丢弃，不再环路）"], title="R2", rt=1.2, **TERM)
        self.cli_hl(4, color=GREENC)
        self.go(["R1", "R2"], AMBER, rt=0.6, s=0.6)
        self.run(FadeIn(Cross(scale_factor=0.16, stroke_color=GREENC).move_to(self.c("R2") + UP * 0.5)), rt=0.3)
        self.hold()


class E33C4(Ep):
    CID, EP, TITLE = "e33c4", EPN, "第四节 · 场景四：IP 地址冲突与小结"
    BEATS = ["现象：整个网段的用户时断时续，有时能上网，有时连网关都 ping 不通。",
             "排查：在 PC 上反复查看 ARP 表，网关 192.168.1.254 对应的 MAC 地址一会儿变一个；交换机日志也报告了重复的 IP 地址，并给出了来源端口。",
             "根因：有人把自己电脑的地址手工配成了网关地址，抢走了 ARP 应答。修复：先关闭对应端口止血，再开启网关防冲突，配合 DHCP Snooping 和 DAI 杜绝私设地址。",
             "小结：三层排查四问：地址网关对不对？去程回程都有路由吗？协议邻居起来了吗？有没有环路或冲突？",
             "下一集排错篇：出口与安全故障。"]

    def b0(self):
        steps_bar(self, 0)
        self.build({"G": ("l3", None, (-4.3, 1.4), PURPLEC, 0.8), "A": ("pc", None, (-6.0, -0.6), TEAL, 0.6), "B": ("pc", None, (-4.3, -0.6), TEAL, 0.6),
                    "X": ("pc", "私设 .254", (-2.6, -0.6), REDC, 0.6)}, [("G", "A"), ("G", "B"), ("G", "X")], rt=0.6)
        self.add(T("网关 192.168.1.254", 17, GREYC).next_to(self.N["G"], UP, buff=0.08))
        for c in (GREENC, REDC, GREENC, REDC):
            self.go(["A", "G"], c, rt=0.35, s=0.6)
        self.say("时断时续", (2.6, 0.5), REDC, 32, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        self.cli(["PC>arp -a", "  192.168.1.254   00-e0-fc-11-22-33", "PC>arp -a", "  192.168.1.254   54-89-98-cc-00-07   ← 变了！",
                  "%ARP/4/ARP_DUPLICATE_IPADDR: duplicate IP 192.168.1.254", "  from GE0/0/7, MAC 5489-98cc-0007"], pos=(0, 0.4), w=11.0, rows=7, title="PC / Gateway", rt=1.8)
        self.cli_hl(3, color=REDC)
        self.hold()

    def b2(self):
        steps_bar(self, 3)
        self.cli_add(["[SW1-GigabitEthernet0/0/7]shutdown", "[GW]arp anti-attack gateway-duplicate enable", "! + DHCP Snooping · DAI"], rt=1.2)
        self.cli_hl(2)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("地址网关", ["对不对？"], TEAL), ("去程回程", ["都有路由？"], AMBER), ("协议邻居", ["起来了吗？"], PURPLEC), ("环路冲突", ["有没有？"], REDC)], y=0.4, rt=1.4, head_size=30, body_size=22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 排错篇", (0, 1.8), GREYC, 30)
        self.big("出口与安全故障", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E33C0, E33C1, E33C2, E33C3, E33C4]
