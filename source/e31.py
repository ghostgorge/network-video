from kit import *

EPN = 31
TERM = dict(pos=(2.9, 0.45), w=7.8, rows=8)
STEPS = [("收集信息", TEAL), ("确定范围", AMBER), ("假设验证", PURPLEC), ("修复确认", GREENC), ("记录归档", BLUEC)]
LAYERS = [("应用层", "端口 · 服务 · DNS", GREENC), ("网络层", "地址 · 网关 · 路由 · ACL", AMBER), ("数据链路层", "VLAN · Trunk · MAC · STP", PURPLEC), ("物理层", "接口 · 线缆 · 光模块 · 双工", TEAL)]


def flow(self, y=1.6, hi=None, rt=1.2):
    g = VGroup(*[tag(f"{k + 1}  {t}", c, 24) for k, (t, c) in enumerate(STEPS)]).arrange(RIGHT, buff=0.55).move_to(P(0, y))
    arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.06, color=GREYC, stroke_width=3, max_tip_length_to_length_ratio=0.3) for k in range(4)])
    self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.15), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.15), rt=rt)
    if hi is not None:
        for i in hi:
            self.hl(g[i], STEPS[i][1], 0.3, 0.08)
    return g


def stack(self, x=-3.4, y=0.5, rt=1.0):
    g = VGroup()
    for name, desc, c in LAYERS:
        r = RoundedRectangle(corner_radius=0.1, width=4.6, height=0.8).set_fill(c, 0.12).set_stroke(c, 2.5)
        g.add(VGroup(r, VGroup(T(name, 24, c, True), T(desc, 18, GREYC)).arrange(DOWN, buff=0.06).move_to(r)))
    g.arrange(DOWN, buff=0.12).move_to(P(x, y))
    self.run(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in reversed(list(g))], lag_ratio=0.2), rt=rt)
    return g


def lab(self, rt=0.7):
    nodes = {"P1": ("pc", None, (-5.8, 1.6), TEAL, 0.6), "SW": ("switch", None, (-5.8, -0.1), BLUEC, 0.7), "C": ("l3", None, (-3.4, -0.1), PURPLEC, 0.75),
             "S": ("server", None, (-3.4, 1.6), AMBER, 0.6)}
    self.build(nodes, [("P1", "SW"), ("SW", "C"), ("C", "S")], rt=rt)
    self.add(T("PC1 .10", 17, GREYC).next_to(self.N["P1"], UP, buff=0.1), T("Web 10.1.1.80", 17, GREYC).next_to(self.N["S"], UP, buff=0.1),
             T("接入", 17, GREYC).next_to(self.N["SW"], DOWN, buff=0.1), T("核心网关", 17, GREYC).next_to(self.N["C"], DOWN, buff=0.1))


class E31C0(Ep):
    CID, EP, HOOK = "e31c0", EPN, True
    TITLE, SHORT = "排错篇 · 排错方法论", "排错 · 方法论"
    BEATS = ["用户打来电话：网断了。你打开命令行，却不知道该先敲哪条命令。",
             "排错靠的不是运气，而是方法：先弄清现象，再分层定位，最后验证修复。",
             "这一集：排错流程、分层排查、常用工具，再用一个案例完整走一遍。"]

    def b0(self):
        self.build({"U": ("pc", "用户：网断了！", (-4.0, 0.6), REDC), "E": ("pc", "你", (4.0, 0.6), TEAL)}, rt=0.5)
        self.cli(["<R1>", "<R1>？？？"], pos=(0, -0.3), w=5.0, rows=3, title="R1", rt=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("现象", ["问清楚"], TEAL), ("定位", ["分层 · 分治"], AMBER), ("修复", ["验证 · 记录"], GREENC)], y=0.5, rt=1.1, head_size=36, body_size=24)
        self.say("方法 > 运气", (0, -1.4), WHITEC, 30, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("流程", "五步法", TEAL), ("分层", "自下而上", AMBER), ("工具", "ping · tracert · 抓包", PURPLEC), ("案例", "完整演练", GREENC)], y=0.5, rt=1.3, head_size=32)
        self.hold()


class E31C1(Ep):
    CID, EP, TITLE = "e31c1", EPN, "第一节 · 排错流程"
    BEATS = ["第一步，收集信息：谁不通？访问什么不通？从什么时候开始？最近改过什么？很多故障，问清楚就解决了一半。",
             "第二步，确定范围：是一个人、一个部门，还是全公司？是所有业务，还是某一个系统？范围决定了故障大概在哪一层设备上。",
             "第三步，提出假设、逐一验证；第四步，修复之后再次验证，确认业务恢复，而且没有引入新问题。",
             "最后一步常被忽略：记录。现象、原因、处理过程都写下来，下次遇到能直接照着办。"]

    def b0(self):
        flow(self, hi=[0])
        self.bul(["谁不通？", "访问什么不通？", "从什么时候开始？", "最近改过什么？"], (0, -0.4), 26, TEAL, rt=1.2, buff=0.3)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        flow(self, hi=[1], rt=0.6)
        rows = [("一个人", "终端 · 接入端口", TEAL), ("一个部门 / 楼层", "接入 / 汇聚交换机", AMBER), ("全公司", "核心 · 出口", REDC), ("单一系统", "服务器 · 应用 · ACL", PURPLEC)]
        self.table(None, ["影响范围", "先怀疑"], [[a, b] for a, b, _ in rows], (0, -0.3), AMBER, 22, [3.6, 4.4], rt=1.1, rowh=0.5)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        flow(self, hi=[2, 3], rt=0.6)
        self.cards([("假设", ["可能是 Trunk 没放行"], PURPLEC), ("验证", ["display port vlan"], AMBER), ("修复确认", ["业务恢复 · 无副作用"], GREENC)], y=-0.3, rt=1.1, head_size=28, body_size=21)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        flow(self, hi=[4], rt=0.6)
        self.table("故障记录", ["项目", "内容"], [["现象", "3 楼财务无法访问 ERP"], ["原因", "汇聚 Trunk 未放行 VLAN 30"], ["处理", "port trunk allow-pass vlan 30"], ["耗时", "25 分钟"]],
                   (0, -0.75), BLUEC, 20, [2.0, 5.6], rt=1.1, rowh=0.44)
        self.hold()


class E31C2(Ep):
    CID, EP, TITLE = "e31c2", EPN, "第二节 · 分层排查"
    BEATS = ["最常用的思路是按 OSI 分层，自下而上：先物理层，再数据链路层，再网络层，最后应用层。",
             "物理层：接口是不是 up？指示灯亮不亮？有没有大量 CRC 错包？线缆、光模块、双工协商，都在这一层。",
             "数据链路层：VLAN 对不对？Trunk 放行了吗？MAC 学到了吗？生成树有没有把端口阻塞？",
             "网络层：地址和网关对不对？路由表里有没有目的网段？回程路由有没有？ACL 有没有拦截？",
             "有经验之后，也可以从中间开始：先 ping 网关。通了，说明下面两层没问题，往上查；不通，就往下查。这叫分治法。"]

    def b0(self):
        st = stack(self, 0, 0.5)
        self.M["st"] = st
        ar = Arrow(P(-3.6, -1.1), P(-3.6, 2.0), color=AMBER, stroke_width=5)
        self.run(GrowArrow(ar), FadeIn(T("自下而上", 22, AMBER, True).next_to(ar, LEFT, buff=0.15)), rt=0.6)
        self.hold()

    def layer(self, idx, lines, title):
        self.wipe(0.3)
        st = stack(self, -4.3, 0.5, rt=0.5)
        self.hl(st[idx], LAYERS[idx][2], 0.3, 0.08)
        self.cli(lines, title=title, rt=1.4, **TERM)

    def b1(self):
        self.layer(3, ["<R1>display interface brief", "Interface   PHY    Protocol   inErrors", "GE0/0/1     up     up         0", "GE0/0/2     down   down       0",
                       "GE0/0/3     up     up         1832", "! GE0/0/3 大量 CRC → 查线缆 / 光模块"], "物理层")
        self.cli_hl(3, color=REDC)
        self.hold()

    def b2(self):
        self.layer(2, ["[SW1]display port vlan GigabitEthernet 0/0/24", "GE0/0/24   trunk   1   1 10", "! 缺少 VLAN 20", "[SW1]display stp brief",
                       "  0   GE0/0/24   ALTE   DISCARDING"], "数据链路层")
        self.cli_hl(4, color=REDC)
        self.hold()

    def b3(self):
        self.layer(1, ["[R1]display ip routing-table 10.2.2.0", "  Info: No route found", "[R1]display acl 3000", "  rule 5 deny ip source 192.168.1.0 0.0.0.255 (36 matches)"], "网络层")
        self.cli_hl(3, color=REDC)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        st = stack(self, -4.3, 0.5, rt=0.5)
        self.hl(st[1], AMBER, 0.3, 0.08)
        self.say("ping 网关", (2.6, 1.6), AMBER, 30, True)
        g = VGroup(tag("通 ✓ → 下两层没问题，往上查", GREENC, 24), tag("不通 ✗ → 往下查", REDC, 24)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(P(2.9, 0.2))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.4), rt=0.9)
        self.hold()


class E31C3(Ep):
    CID, EP, TITLE = "e31c3", EPN, "第三节 · 常用工具"
    BEATS = ["ping 测试连通性。带上源地址、报文大小和不分片标志，能测出更多问题。",
             "tracert 逐跳追踪路径：看报文停在了哪一跳，故障点就在那一跳附近。",
             "display 系列命令看设备状态：接口、路由表、ARP 表、MAC 表、邻居状态；日志用 display logbuffer。",
             "抓包是最终手段：在 eNSP 里右键接口就能启动 Wireshark；现网可以用端口镜像，把流量复制到抓包电脑上。"]

    def b0(self):
        self.cli(["<R1>ping -a 192.168.1.254 -s 1472 -f 10.1.1.80", "  -a  指定源地址：测回程路由", "  -s  指定大小：测 MTU", "  -f  不分片", "  Reply from 10.1.1.80: bytes=1500 ttl=254"],
                 pos=(0, 0.5), w=11.0, rows=6, title="ping", rt=1.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cli(["<R1>tracert 10.1.1.80", " 1  192.168.1.254   2 ms", " 2  10.0.0.2         5 ms", " 3  *  *  *", " 4  *  *  *"], pos=(2.6, 0.5), w=8.4, rows=6, title="tracert", rt=1.3)
        self.cli_hl(3, color=REDC)
        self.build({"a": ("router", "1", (-5.8, 0.5), GREENC, 0.6), "b": ("router", "2", (-4.2, 0.5), GREENC, 0.6), "c": ("router", "3 ?", (-2.6, 0.5), REDC, 0.6)},
                   [("a", "b", GREENC), ("b", "c", REDC)], rt=0.5)
        self.say("停在第 2 跳之后", (-4.2, -0.9), REDC, 22, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["命令", "看什么"], [["display interface brief", "接口状态 · 错包"], ["display ip routing-table", "路由"], ["display arp", "IP ↔ MAC"],
                                            ["display mac-address", "MAC ↔ 端口"], ["display ospf peer / bgp peer", "邻居状态"], ["display logbuffer", "设备日志"]],
                   (0, 0.6), TEAL, 21, [5.2, 3.6], rt=1.4, rowh=0.48)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"A": ("pc", "PC", (-5.0, 0.8)), "S": ("switch", "交换机", (0, 0.8), BLUEC), "B": ("server", "服务器", (5.0, 0.8), PURPLEC),
                    "W": ("pc", "抓包电脑 · Wireshark", (0, -1.0), GREENC, 0.8)}, [("A", "S"), ("S", "B"), ("S", "W", GREENC)], rt=0.7)
        self.go(["A", "S", "B"], AMBER, rt=0.8, s=0.8)
        self.go(["S", "W"], GREENC, rt=0.6, text="镜像副本", s=0.9)
        self.say("observe-port · port-mirroring", (3.4, -1.0), GREYC, 20)
        self.hold()


class E31C4(Ep):
    CID, EP, TITLE = "e31c4", EPN, "第四节 · 案例演练与小结"
    BEATS = ["演练一下：PC1 打不开服务器上的网页。先问范围：只有 PC1 有问题，其他人都正常。",
             "PC1 ping 网关，通；ping 服务器，不通；tracert 在网关之后就停下了。说明问题在网关往后。",
             "到核心上查路由表，去服务器网段的路由存在；再看接口上的 ACL，发现一条规则拒绝了 PC1 的地址。原来是上周做策略时写错了源地址。",
             "改正规则，PC1 恢复访问，再确认其他用户不受影响，最后把这次故障记录下来。",
             "小结：收集信息、确定范围、分层定位、验证修复、记录归档。",
             "下一集排错篇：二层故障。"]

    def b0(self):
        lab(self)
        self.hl(self.N["P1"], REDC)
        self.say("范围：单个用户", (2.8, 0.5), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.cli(["PC>ping 192.168.1.254", "  Reply ✓", "PC>ping 10.1.1.80", "  Request timeout!", "PC>tracert 10.1.1.80", " 1  192.168.1.254", " 2  *  *  *"], title="PC1", rt=1.6, **TERM)
        self.go(["P1", "SW", "C"], GREENC, rt=0.6, s=0.7)
        self.go(["C", self.c("C") + (self.c("S") - self.c("C")) * 0.5], REDC, rt=0.4, s=0.7)
        self.hold()

    def b2(self):
        self.cli_add(["[Core]display ip routing-table 10.1.1.0", "  10.1.1.0/24   Direct   Vlanif100   ✓", "[Core]display acl 3001", "  rule 5 deny ip source 192.168.1.10 0 (58 matches)"], rt=1.4)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b3(self):
        self.cli_add(["[Core-acl-adv-3001]undo rule 5", "PC>ping 10.1.1.80", "  Reply from 10.1.1.80 ✓"], rt=1.0)
        self.cli_hl(1)
        self.go(["P1", "SW", "C", "S"], GREENC, rt=0.9, text="恢复", s=0.8)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        flow(self, y=0.6, rt=1.3)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集 · 排错篇", (0, 1.8), GREYC, 30)
        self.big("二层故障", WHITEC, 72, (0, 0.5))
        self.hold()


CHAPTERS = [E31C0, E31C1, E31C2, E31C3, E31C4]
