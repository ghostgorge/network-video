from kit import *

EPN = 8


class E08C0(Ep):
    CID, EP, HOOK = "e08c0", EPN, True
    TITLE, SHORT = "路由策略、路由引入与策略路由", "路由策略与策略路由"
    BEATS = ["路由协议会自动学习路由，但很多时候，我们不想全盘接收：有的路由要过滤，有的要改属性，有的流量要指定出口。",
             "这就要用到路由策略和策略路由。",
             "这一集：匹配工具、Route-Policy、路由引入的坑，以及策略路由。"]

    def b0(self):
        routes = VGroup(*[tag(r, BLUEC, 22) for r in ["10.1.0.0/16", "10.2.0.0/16", "172.16.0.0/12", "192.168.9.0/24", "0.0.0.0/0"]]).arrange(DOWN, buff=0.15).move_to(P(-3.6, 0.5))
        self.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in routes], lag_ratio=0.15), rt=1.0)
        self.build({"R": ("router", "路由器", (2.6, 0.5), None, 1.3)}, rt=0.4)
        self.run(routes[2].animate.set_opacity(0.2), FadeIn(T("过滤", 22, REDC, True).next_to(routes[2], RIGHT)), rt=0.5)
        self.run(Transform(routes[0], tag("10.1.0.0/16 · cost 50", AMBER, 22).move_to(routes[0])), FadeIn(T("改属性", 22, AMBER, True).move_to(P(-0.6, routes[0].get_center()[1]))), rt=0.6)
        self.say("指定出口", (2.6, -1.0), GREENC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("路由策略", ["Route-Policy", "改的是「路由」"], TEAL), ("策略路由", ["PBR", "管的是「流量」"], AMBER)], y=0.5, w=4.8, rt=1.0, head_size=40, body_size=26)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("匹配工具", "ACL · 前缀列表", TEAL), ("Route-Policy", "节点 · permit/deny", AMBER), ("路由引入", "双点双向的坑", REDC), ("策略路由", "按源选出口", GREENC)],
                   y=0.5, rt=1.4, head_size=28, body_size=22)
        self.hold()


class E08C1(Ep):
    CID, EP, TITLE = "e08c1", EPN, "第一节 · 匹配工具"
    BEATS = ["做策略之前，先得把想要的路由挑出来。常用的匹配工具有四种。",
             "ACL 可以匹配路由的网络地址，用法简单，但没法精确匹配掩码长度。",
             "IP 前缀列表更精确：同时匹配网络前缀和掩码长度，还能指定掩码长度的范围。",
             "比如 10.0.0.0，掩码 8 位，再限定掩码长度大于等于 16、小于等于 24，就能挑出 10 网段里掩码 16 到 24 位的路由。",
             "AS 路径过滤器用正则表达式匹配 AS_PATH，团体属性过滤器匹配 Community，这两种是 BGP 专用的。"]

    def b0(self):
        self.cards([("ACL", "匹配网络地址", TEAL), ("IP 前缀列表", "前缀 + 掩码长度", AMBER), ("AS 路径过滤器", "正则匹配 AS_PATH", PURPLEC), ("团体属性过滤器", "匹配 Community", GREENC)],
                   y=0.5, rt=1.4, head_size=26, body_size=21)
        self.hold()

    def routes(self):
        rs = ["10.1.0.0/16", "10.1.1.0/24", "10.1.1.0/26", "10.2.0.0/16", "10.0.0.0/8", "172.16.0.0/16"]
        g = VGroup(*[tag(r, BLUEC, 24) for r in rs]).arrange(DOWN, buff=0.12).move_to(P(-4.4, 0.3))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.1), rt=0.8)
        return g

    def b1(self):
        self.wipe(0.3)
        g = self.routes()
        self.say("acl 2000 · rule permit source 10.1.1.0 0.0.0.255", (2.0, 2.3), TEAL, 24, True)
        for k in (1, 2):
            self.run(Indicate(g[k], color=TEAL), rt=0.3)
        self.say("/24 和 /26 都被匹配 → 分不清掩码", (2.0, 0.3), REDC, 26, True)
        self.M["g"] = g
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.M["g"] = self.routes()
        self.say("ip ip-prefix P1 permit 10.0.0.0 8 greater-equal 16 less-equal 24", (1.8, 2.4), AMBER, 22, True)
        self.say("思科：ip prefix-list P1 permit 10.0.0.0/8 ge 16 le 24", (1.8, 1.8), GREYC, 20)
        self.hold()

    def b3(self):
        g = self.M["g"]
        ok, no = [0, 1, 3], [2, 4, 5]
        self.run(*[g[k].animate.set_color(GREENC) for k in ok], *[g[k].animate.set_opacity(0.25) for k in no], rt=0.8)
        why = VGroup(T("10.1.1.0/26：掩码 26 > 24 ✗", 22, GREYC), T("10.0.0.0/8：掩码 8 < 16 ✗", 22, GREYC), T("172.16.0.0：前缀不在 10.0.0.0/8 内 ✗", 22, GREYC)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(P(2.0, -0.6))
        self.run(FadeIn(why, shift=LEFT * 0.2), rt=0.7)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("AS 路径过滤器", ["^100_   来自 AS 100", "_200$   起源于 AS 200", "^$      本 AS 始发"], PURPLEC),
                    ("团体属性过滤器", ["100:1   客户路由", "no-export 不出本 AS"], GREENC)], y=0.4, w=5.6, rt=1.3, body_size=24)
        self.hold()


class E08C2(Ep):
    CID, EP, TITLE = "e08c2", EPN, "第二节 · Route-Policy"
    BEATS = ["Route-Policy 是路由策略的核心，思科叫 Route-map。它由多个节点组成，按节点号从小到大依次匹配。",
             "每个节点有 permit 或 deny 两种模式。节点里用 if-match 写匹配条件，用 apply 修改属性。",
             "路由匹配上某个节点就停止：permit 表示放行，并执行 apply；deny 表示拒绝。",
             "如果所有节点都没匹配上，默认拒绝。所以只想过滤少数路由时，最后常加一个空的 permit 节点，放行其余路由。",
             "Route-Policy 可以用在路由引入、发布和接收时，实现过滤，或者修改开销、Tag、本地优先级、MED 等属性。"]

    def nodes(self):
        spec = [("node 10  deny", "if-match ip-prefix BAD", REDC), ("node 20  permit", "if-match ip-prefix VIP\napply cost 50", GREENC), ("node 30  permit", "（空：匹配所有）", TEAL)]
        g = VGroup()
        for h, b, c in spec:
            r = RoundedRectangle(corner_radius=0.12, width=4.6, height=1.15).set_fill(c, 0.08).set_stroke(c, 2.5)
            inner = VGroup(T(h, 24, c, True), *[T(x, 19, WHITEC) for x in b.split("\n")]).arrange(DOWN, buff=0.08)
            g.add(VGroup(r, inner.move_to(r)))
        g.arrange(DOWN, buff=0.18).move_to(P(1.4, 0.3))
        title = T("route-policy RP", 24, AMBER, True).next_to(g, UP, buff=0.15)
        return g, title

    def b0(self):
        g, t = self.nodes()
        self.run(FadeIn(t), LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in g], lag_ratio=0.25), rt=1.4)
        self.M["g"] = g
        ar = Arrow(P(4.3, 1.8), P(4.3, -1.3), color=GREYC)
        self.run(GrowArrow(ar), FadeIn(T("从小到大", 20, GREYC).next_to(ar, RIGHT, buff=0.1)), rt=0.5)
        self.hold()

    def b1(self):
        g = self.M["g"]
        self.run(Indicate(g[1][1][0], color=GREENC), rt=0.5)
        self.run(Indicate(g[1][1][1], color=AMBER), rt=0.5)
        self.run(Indicate(g[1][1][2], color=AMBER), rt=0.5)
        self.hold()

    def flow(self, label, stop, col, result):
        g = self.M["g"]
        pk = tag(label, col, 20).move_to(P(-4.6, 2.0))
        self.add(pk)
        for k in range(stop + 1):
            self.run(pk.animate.next_to(g[k], LEFT, buff=0.3), rt=0.35)
        self.run(Transform(pk, tag(result, col, 20).move_to(pk)), rt=0.3)

    def b2(self):
        self.flow("路由 A ∈ BAD", 0, REDC, "A：拒绝")
        self.flow("路由 B ∈ VIP", 1, GREENC, "B：放行 · cost 50")
        self.hold()

    def b3(self):
        self.flow("路由 C 其他", 2, TEAL, "C：被 node 30 放行")
        self.say("没有 node 30 → C 被默认拒绝", (1.4, -2.35), REDC, 22, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("在哪用", ["import-route 路由引入", "BGP peer 入 / 出方向", "filter-policy 过滤"], TEAL),
                    ("能改什么", ["cost · tag · preference", "local-preference · MED", "community · AS_PATH"], AMBER)], y=0.4, w=5.4, rt=1.4, body_size=24)
        self.hold()


class E08C3(Ep):
    CID, EP, TITLE = "e08c3", EPN, "第三节 · 路由引入"
    BEATS = ["一个网络里常常运行多种协议，比如分公司用 RIP，总部用 OSPF。要互通，就得在边界路由器上做路由引入，也叫重分发。",
             "OSPF 引入的外部路由，会以 5 类 LSA 的形式在整个 OSPF 域里传播。",
             "最容易出问题的是双点双向引入：两台边界路由器，都在两个方向上互相引入。",
             "路由可能从一个点引出去，又从另一个点引回来，造成次优路径，甚至路由环路。",
             "常用的解决办法：引入时给路由打上 Tag，反向引入时过滤掉带这个 Tag 的路由；或者调整路由优先级。"]

    def domains(self, two=False):
        rip = Ellipse(width=5.2, height=4.4, color=TEAL).set_fill(TEAL, 0.05).move_to(P(-3.8, 0.2))
        osp = Ellipse(width=5.2, height=4.4, color=AMBER).set_fill(AMBER, 0.05).move_to(P(3.8, 0.2))
        self.run(Create(rip), Create(osp), FadeIn(T("RIP 域 · 分公司", 22, TEAL, True).next_to(rip, UP, buff=0.05)),
                 FadeIn(T("OSPF 域 · 总部", 22, AMBER, True).next_to(osp, UP, buff=0.05)), rt=0.7)
        nodes = {"N": ("cloud", "10.1.1.0/24", (-4.6, 0.2), TEAL, 0.7), "O": ("router", None, (4.6, 0.2), None, 0.8),
                 "B1": ("router", "R1", (0, 1.4), GREENC)}
        links = [("N", "B1"), ("B1", "O")]
        if two:
            nodes["B2"] = ("router", "R2", (0, -1.2), GREENC)
            links += [("N", "B2"), ("B2", "O")]
        self.build(nodes, links, rt=0.8)

    def b0(self):
        self.domains()
        self.say("import-route rip", (0, 2.5), GREENC, 22, True)
        self.go(["N", "B1", "O"], TEAL, rt=1.2, text="RIP 路由", s=0.85)
        self.hold()

    def b1(self):
        self.go(["B1", "O"], PINKC, rt=1.0, text="5 类 LSA", s=0.85)
        self.say("外部路由 · 华为默认优先级 150", (3.8, -1.7), PINKC, 20)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.domains(two=True)
        for n, y in (("B1", 2.5), ("B2", -2.35)):
            self.say("RIP ⇄ OSPF 双向引入", (0, y), GREENC, 20, True)
        self.hold()

    def b3(self):
        self.go(["N", "B1"], TEAL, rt=0.6, text="RIP", s=0.8)
        self.go(["B1", "O", "B2"], PINKC, rt=1.0, text="进 OSPF", s=0.8)
        self.go(["B2", "N"], REDC, rt=0.7, text="又引回 RIP", s=0.8)
        loop = Circle(radius=1.2, color=REDC, stroke_width=4).move_to(P(0, 0.1))
        self.run(Create(loop), FadeIn(T("次优路径 / 环路", 24, REDC, True).move_to(P(0, 0.1))), rt=0.6)
        self.hold()

    def b4(self):
        self.mark("B1", "引入时打 Tag 100", AMBER, RIGHT, 20, buff=0.2)
        self.mark("B2", "反向引入：deny Tag 100", GREENC, RIGHT, 20, buff=0.2)
        pk = packet(PINKC, 0.8, "Tag 100").move_to(self.c("O"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("B2")), rt=0.7)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), rt=0.3)
        self.hold()


class E08C4(Ep):
    CID, EP, TITLE = "e08c4", EPN, "第四节 · 策略路由 PBR"
    BEATS = ["前面说的路由策略，作用在控制平面，改变的是路由表里的路由。",
             "策略路由不一样，它作用在转发平面：不看路由表，而是根据源地址、协议、端口等条件，直接指定下一跳。",
             "比如：研发部的流量走联通专线，其他部门走电信；或者视频流量单独走大带宽链路。",
             "策略路由的优先级高于路由表；没有匹配到策略的报文，再按正常路由表转发。",
             "小结：匹配工具挑路由，Route-Policy 改路由，路由引入连协议，策略路由管流量。",
             "下一集：网关的高可用，VRRP 与负载均衡。"]

    def b0(self):
        cp = RoundedRectangle(corner_radius=0.2, width=10, height=1.4).set_fill(TEAL, 0.08).set_stroke(TEAL, 2).move_to(P(0, 1.5))
        fp = RoundedRectangle(corner_radius=0.2, width=10, height=1.4).set_fill(AMBER, 0.08).set_stroke(AMBER, 2).move_to(P(0, -0.6))
        self.run(FadeIn(cp), FadeIn(T("控制平面：路由协议 · 路由表 · Route-Policy", 26, TEAL, True).move_to(cp)), rt=0.6)
        self.run(FadeIn(fp), FadeIn(T("转发平面：报文查表转发 · 策略路由 PBR", 26, AMBER, True).move_to(fp)), rt=0.6)
        self.run(Indicate(cp, color=TEAL, scale_factor=1.03), rt=0.6)
        self.M["fp"] = fp
        self.hold()

    def b1(self):
        self.run(Indicate(self.M["fp"], color=AMBER, scale_factor=1.03), rt=0.6)
        self.say("匹配 源地址 · 协议 · 端口 → 指定下一跳", (0, -2.1), AMBER, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"D": ("pc", "研发部 10.1.0.0/16", (-5.2, 1.4), PURPLEC), "O": ("pc", "其他部门", (-5.2, -1.0)),
                    "R": ("router", "出口路由器", (-0.8, 0.2), None, 1.2), "U": ("cloud", "联通专线", (4.4, 1.5), AMBER, 0.8), "T": ("cloud", "电信", (4.4, -1.1), TEAL, 0.8)},
                   [("D", "R"), ("O", "R"), ("R", "U"), ("R", "T")], rt=1.0)
        self.go(["D", "R", "U"], PURPLEC, rt=1.2, text="源 10.1.x.x")
        self.go(["O", "R", "T"], TEAL, rt=1.2)
        self.hold()

    def b3(self):
        g = VGroup(tag("报文进入 → ① 匹配策略？", AMBER, 22), tag("是：按策略转发", GREENC, 22), tag("否：查路由表", GREYC, 22)).arrange(RIGHT, buff=0.3).move_to(P(0, -2.35))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.3), rt=1.0)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("匹配工具", ["ACL · 前缀列表", "AS-Path · 团体"], TEAL), ("Route-Policy", ["节点顺序匹配", "默认拒绝"], AMBER),
                    ("路由引入", ["打 Tag 防回灌"], REDC), ("策略路由", ["转发平面", "按源选出口"], GREENC)], y=0.3, rt=1.5, head_size=28, body_size=21)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("VRRP 与负载均衡", WHITEC, 66, (0, 0.5))
        self.hold()


CHAPTERS = [E08C0, E08C1, E08C2, E08C3, E08C4]
