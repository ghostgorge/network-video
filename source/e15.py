from kit import *

EPN = 15
TREE = {"S": ("server", "组播源", (-5.8, 0.4), PURPLEC), "R1": ("router", "R1", (-3.4, 0.4)), "R2": ("router", "R2", (-0.6, 1.7)), "R3": ("router", "R3", (-0.6, -0.9)),
        "R4": ("router", "R4", (2.2, 1.7)), "h1": ("pc", "接收者", (5.0, 2.3), GREENC, 0.65), "h2": ("pc", "接收者", (5.0, 1.0), GREENC, 0.65),
        "h3": ("pc", "未加入", (2.4, -2.0), GREYC, 0.65), "h4": ("pc", "接收者", (5.0, -0.9), GREENC, 0.65)}
TREE_L = [("S", "R1"), ("R1", "R2"), ("R1", "R3"), ("R2", "R4"), ("R4", "h1"), ("R4", "h2"), ("R3", "h3"), ("R3", "h4"), ("R2", "R3")]


class E15C0(Ep):
    CID, EP, HOOK = "e15c0", EPN, True
    TITLE, SHORT = "组播：IGMP 与 PIM", "组播"
    BEATS = ["一场直播，一万人同时在看。如果服务器给每个人单独发一份，就要发一万份。",
             "用广播，没看直播的人也会被打扰。组播只把一份数据，送给真正需要的人，在分叉的地方才复制。",
             "这一集：组播地址、IGMP、PIM，以及组播的防环机制 RPF。"]

    def b0(self):
        nodes = {"S": ("server", "直播服务器", (-5.0, 0.4), PURPLEC)}
        for k in range(6):
            nodes[f"u{k}"] = ("pc", None, (3.6 + (k % 2) * 1.6, 2.0 - (k // 2) * 1.5), None, 0.6)
        self.build(nodes, [("S", f"u{k}") for k in range(6)], rt=0.8)
        self.go_many([["S", f"u{k}"] for k in range(6)], AMBER, rt=1.4, lag=0.1, s=0.7)
        self.say("1 万人 = 发 1 万份", (-1.0, -1.8), REDC, 28, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build(TREE, TREE_L, rt=1.0)
        self.go(["S", "R1"], PURPLEC, rt=0.6, text="1 份", s=0.8)
        self.go_many([["R1", "R2"], ["R1", "R3"]], PURPLEC, rt=0.6, s=0.8)
        self.go_many([["R2", "R4"], ["R3", "h4"]], PURPLEC, rt=0.6, s=0.8)
        self.go_many([["R4", "h1"], ["R4", "h2"]], PURPLEC, rt=0.6, s=0.8)
        self.say("分叉处才复制", (-1.6, -2.2), PURPLEC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("组播地址", "224 – 239", TEAL), ("IGMP", "主机加入", AMBER), ("PIM", "组播路由", PURPLEC), ("RPF", "防环", GREENC)], y=0.5, rt=1.3, head_size=32, body_size=22)
        self.hold()


class E15C1(Ep):
    CID, EP, TITLE = "e15c1", EPN, "第一节 · 单播、广播与组播"
    BEATS = ["单播是一对一：有多少接收者，源就要发多少份，服务器和链路的压力都很大。",
             "广播是一对所有：不管你要不要，都会收到，而且出不了本网段。",
             "组播是一对一组：源只发一份，网络在需要分叉的地方复制，只送给加入了这个组的接收者。",
             "IPv4 组播地址是 224 到 239 开头的 D 类地址。224.0.0 开头的保留给本地网络协议，比如 OSPF 用的 224.0.0.5；239 开头的类似私网，在组织内部使用。",
             "组播 IP 映射成 MAC 时，固定以 01-00-5E 开头，再接上 IP 地址的低 23 位。因为有 5 位被丢掉，所以 32 个组播 IP 会对应同一个 MAC。"]

    def three(self, mode):
        nodes = {"S": ("server", None, (-4.6, 0.4), PURPLEC, 0.9)}
        for k in range(4):
            col = GREENC if k in (0, 2) else GREYC
            nodes[f"u{k}"] = ("pc", "想看" if k in (0, 2) else "不想看", (3.4, 2.1 - k * 1.2), col, 0.6)
        self.build(nodes, [("S", f"u{k}") for k in range(4)], rt=0.6)

    def b0(self):
        self.three("u")
        self.go_many([["S", "u0"], ["S", "u2"]], AMBER, rt=1.0, lag=0.3, s=0.8, text="副本")
        self.say("单播：每人一份", (-1.0, -2.1), AMBER, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.three("b")
        self.go_many([["S", f"u{k}"] for k in range(4)], REDC, rt=1.0, s=0.8)
        self.say("广播：人人都收 · 不出本网段", (-1.0, -2.1), REDC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.three("m")
        mid = P(0, 0.4)
        pk = packet(PURPLEC, 0.9, "1 份").move_to(self.c("S"))
        self.add(pk)
        self.run(pk.animate.move_to(mid), rt=0.6)
        self.remove(pk)
        self.go_many([[mid, self.c("u0")], [mid, self.c("u2")]], PURPLEC, rt=0.8, s=0.8)
        self.say("组播：只发 1 份 · 只给组成员", (-1.0, -2.1), PURPLEC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["范围", "用途"], [["224.0.0.0 – 224.0.0.255", "本地协议：OSPF 224.0.0.5 等"], ["232.0.0.0/8", "SSM 指定源组播"], ["239.0.0.0/8", "组织内部使用（类似私网）"],
                                         ["其余", "全球组播"]], (0, 0.6), PURPLEC, 22, [4.2, 4.6], rt=1.4, rowh=0.55)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        ip = self.fields([("239", 3, GREYC), ("1 位丢弃 + 低 23 位 → MAC", 9, AMBER)], pos=(0, 1.6), size=20, unit=0.6)
        mac = self.fields([("01-00-5E", 5, PURPLEC), ("0", 1, GREYC), ("IP 低 23 位", 7, AMBER)], pos=(0, 0.3), size=20, unit=0.6)
        self.say("丢掉 5 位 → 2⁵ = 32 个组播 IP 对应同一个 MAC", (0, -1.0), REDC, 24, True)
        self.hold()


class E15C2(Ep):
    CID, EP, TITLE = "e15c2", EPN, "第二节 · IGMP 与 IGMP Snooping"
    BEATS = ["主机怎么告诉路由器：我想收这个组？靠的是 IGMP，互联网组管理协议，它运行在主机和直连路由器之间。",
             "路由器定期发出查询；想收的主机回复成员报告，就加入了组播组。",
             "IGMPv2 增加了离开消息，主机不想看了可以主动退出；IGMPv3 还能指定只接收某个源发来的数据。",
             "但在二层，交换机默认把组播当成广播，从所有端口发出去。",
             "开启 IGMP Snooping 后，交换机会监听 IGMP 报文，记下哪个端口有组成员，组播就只发给这些端口。"]

    def lan(self):
        self.build({"R": ("router", "路由器", (0, 2.1)), "S": ("switch", "交换机", (0, 0.6), None, 1.1),
                    "a": ("pc", "主机 A", (-4.2, -1.2)), "b": ("pc", "主机 B", (-1.4, -1.2)), "c": ("pc", "主机 C", (1.4, -1.2)), "d": ("pc", "主机 D", (4.2, -1.2))},
                   [("R", "S"), ("S", "a"), ("S", "b"), ("S", "c"), ("S", "d")], rt=0.9)

    def b0(self):
        self.lan()
        self.say("IGMP：主机 ⇄ 直连路由器", (4.0, 2.1), AMBER, 24, True)
        self.hold()

    def b1(self):
        self.go_many([["R", "S", n] for n in "abcd"], TEAL, rt=1.0, text="查询", s=0.75)
        self.go_many([["a", "S", "R"], ["c", "S", "R"]], GREENC, rt=1.0, text="报告：加入 239.1.1.1", s=0.75)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["版本", "新增能力"], [["IGMPv1", "查询 · 报告"], ["IGMPv2", "离开消息 · 特定组查询"], ["IGMPv3", "指定源过滤 → 支持 SSM"]], (0, 0.6), AMBER, 24, [2.4, 5.0], rt=1.2, rowh=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.lan()
        self.go(["R", "S"], PURPLEC, rt=0.5, s=0.8)
        self.go_many([["S", n] for n in "abcd"], PURPLEC, rt=0.9, s=0.8)
        self.M["ns"] = self.say("没开 Snooping：组播被当成广播", (4.0, 2.1), REDC, 22, True)
        self.hold()

    def b4(self):
        self.run(FadeOut(self.M["ns"]), rt=0.2)
        self.table("组播转发表", ["组", "端口"], [["239.1.1.1", "A 口 · C 口"]], (-4.4, 1.9), GREENC, 20, [1.8, 1.8], rt=0.6, rowh=0.38)
        self.go(["R", "S"], PURPLEC, rt=0.5, s=0.8)
        self.go_many([["S", "a"], ["S", "c"]], PURPLEC, rt=0.9, s=0.8)
        self.say("Snooping：只发给有成员的端口", (4.0, 1.4), GREENC, 22, True)
        self.hold()


class E15C3(Ep):
    CID, EP, TITLE = "e15c3", EPN, "第三节 · PIM 组播路由"
    BEATS = ["路由器之间转发组播，用 PIM，协议无关组播。它不自己算路由，而是借用现有的单播路由表。",
             "PIM-DM 密集模式：先把组播泛洪到全网，没有接收者的分支再发剪枝，像「推」，适合接收者密集的小网络。",
             "PIM-SM 稀疏模式更常用：先选定一个汇聚点 RP，接收者一侧向 RP 发加入，建立一棵以 RP 为根的共享树。",
             "源一侧的路由器把组播数据注册给 RP，数据先沿着共享树，流向接收者。",
             "之后，接收者一侧可以直接向源发加入，切换到以源为根的最短路径树，路径更优。这叫 SPT 切换。"]

    def b0(self):
        self.build(TREE, TREE_L, rt=1.0)
        self.say("PIM 借用单播路由表", (0, -2.35), PURPLEC, 24, True)
        self.hold()

    def b1(self):
        self.flood("S", PURPLEC, rt=1.4)
        self.go(["R3", "R1"], REDC, rt=0.6, text="Prune 剪枝", s=0.75)
        self.say("DM：先泛洪，再剪枝", (-3.4, 2.4), PURPLEC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build(TREE, TREE_L, rt=0.8)
        self.run(self.N["R2"][0].animate.set_stroke(AMBER, 6), FadeIn(tag("RP 汇聚点", AMBER, 20).next_to(self.N["R2"], UP, buff=0.1)), rt=0.5)
        self.go(["h1", "R4", "R2"], GREENC, rt=0.8, text="Join (*,G)", s=0.75)
        self.go(["h4", "R3", "R2"], GREENC, rt=0.8, text="Join (*,G)", s=0.75)
        for a, b in [("R2", "R4"), ("R2", "R3")]:
            self.paint(a, b, AMBER, 6, rt=0.2)
        self.M["rpt"] = self.say("共享树 RPT · 以 RP 为根", (0, -2.35), AMBER, 24, True)
        self.hold()

    def b3(self):
        self.go(["S", "R1", "R2"], PINKC, rt=0.9, text="注册 Register", s=0.75)
        self.go_many([["R2", "R4", "h1"], ["R2", "R3", "h4"]], PURPLEC, rt=1.1, s=0.75)
        self.hold()

    def b4(self):
        self.run(FadeOut(self.M["rpt"]), rt=0.2)
        self.go(["R3", "R1"], GREENC, rt=0.8, text="Join (S,G)", s=0.75)
        self.paint("R1", "R3", GREENC, 6, rt=0.3)
        self.go(["S", "R1", "R3", "h4"], GREENC, rt=1.0, s=0.8)
        self.say("切到最短路径树 SPT", (0, -2.35), GREENC, 24, True)
        self.hold()


class E15C4(Ep):
    CID, EP, TITLE = "e15c4", EPN, "第四节 · RPF 检查与 SSM"
    BEATS = ["组播是一对多复制，一旦出现环路，后果比单播严重得多。PIM 用 RPF，逆向路径转发检查来防环。",
             "路由器收到组播报文，先查单播路由表：从这个接口回到源，是不是自己认为最好的路？是，才转发；不是，就丢弃。",
             "SSM，指定源组播：接收者用 IGMPv3 直接指明源和组，不需要 RP，结构最简单，通常使用 232 开头的地址。",
             "典型应用有 IPTV 直播、视频会议、金融行情分发；数据中心里的 VXLAN，也可以用组播来承载广播类流量。",
             "小结：IGMP 管主机加入，Snooping 管二层精准转发，PIM 管路由器之间的组播树，RPF 负责防环。",
             "下一集：分支怎么通过互联网安全地连回总部？GRE 与 IPsec VPN。"]

    def b0(self):
        self.build({"S": ("server", "源", (-5.4, 0.4), PURPLEC), "A": ("router", "R1", (-2.4, 0.4)), "B": ("router", "R2", (1.0, 1.8)), "C": ("router", "R3", (1.0, -1.0))},
                   [("S", "A"), ("A", "B"), ("A", "C"), ("B", "C")], rt=0.8)
        tri = poly(self.c("A"), self.c("B"), self.c("C"), self.c("A"))
        pks = [packet(REDC, 0.75).move_to(self.c("A")) for _ in range(5)]
        self.add(*pks)
        self.run(LaggedStart(*[MoveAlongPath(p, tri, rate_func=linear) for p in pks], lag_ratio=0.15), rt=1.6)
        self.remove(*pks)
        self.hold()

    def b1(self):
        self.table("R3 单播路由表", ["目的", "出接口"], [["源 · 10.0.0.1", "→ R1 方向"]], (4.6, 1.9), TEAL, 20, [2.2, 1.8], rt=0.6, rowh=0.38)
        self.go(["A", "C"], GREENC, rt=0.7, text="从 R1 来 ✓", s=0.8)
        pk = packet(REDC, 0.8, "从 R2 来").move_to(self.c("B"))
        self.add(pk)
        self.run(pk.animate.move_to((self.c("B") + self.c("C")) / 2), rt=0.5)
        x = Cross(pk, stroke_color=REDC, stroke_width=6)
        self.run(Create(x), rt=0.3)
        self.say("RPF 失败 → 丢弃", (4.4, 0.2), REDC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"S": ("server", "源 10.0.0.1", (-5.0, 0.4), PURPLEC), "R": ("router", None, (-1.2, 0.4)), "H": ("pc", "接收者", (3.6, 0.4), GREENC)},
                   [("S", "R"), ("R", "H")], rt=0.6)
        self.go(["H", "R", "S"], GREENC, rt=1.0, text="IGMPv3：只要 (10.0.0.1, 232.1.1.1)", s=0.8)
        self.go(["S", "R", "H"], PURPLEC, rt=0.9, s=0.8)
        self.say("SSM：不需要 RP · 232.0.0.0/8", (0, -1.6), PURPLEC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("IPTV", ["直播频道"], TEAL), ("视频会议", ["多方会议"], AMBER), ("金融行情", ["同时下发"], PURPLEC), ("VXLAN", ["承载 BUM 流量"], GREENC)], y=0.4, rt=1.3, head_size=30)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("IGMP", ["主机加入 / 离开"], AMBER), ("Snooping", ["二层精准转发"], TEAL), ("PIM", ["DM 推 · SM 拉", "RP · RPT → SPT"], PURPLEC), ("RPF", ["逆向路径防环"], GREENC)],
                   y=0.3, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("GRE 与 IPsec VPN", WHITEC, 66, (0, 0.5))
        self.hold()


CHAPTERS = [E15C0, E15C1, E15C2, E15C3, E15C4]
