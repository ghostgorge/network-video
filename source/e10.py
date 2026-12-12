from kit import *

EPN = 10


def nat_topo(self):
    self.build({"A": ("pc", "192.168.1.10", (-5.4, 1.2), None, 0.8), "B": ("pc", "192.168.1.11", (-5.4, -1.0), None, 0.8),
                "R": ("router", "出口 · 公网 202.1.1.1", (-1.2, 0.1), None, 1.2), "I": ("cloud", "Internet", (2.8, 0.1), None, 1.0),
                "W": ("server", "网站 8.8.8.8", (5.6, 0.1), None, 0.8)},
               [("A", "R"), ("B", "R"), ("R", "I"), ("I", "W")], rt=1.0)


class E10C0(Ep):
    CID, EP, HOOK = "e10c0", EPN, True
    TITLE, SHORT = "NAT 与 ISP 出口", "NAT 与 ISP 出口"
    BEATS = ["家里的手机、公司的几百台电脑，用的都是 192.168 或者 10 开头的地址，却都能上网。",
             "这背后靠的是 NAT。而企业的出口，往往还要同时接入电信和联通。",
             "这一集：NAT 的几种类型、端口映射，以及多运营商出口怎么设计。"]

    def b0(self):
        g = VGroup(*[tag(a, TEAL, 24) for a in ["192.168.1.10", "192.168.1.11", "10.0.8.15", "10.0.8.16", "192.168.31.2"]]).arrange(DOWN, buff=0.12).move_to(P(-3.6, 0.4))
        self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.12), rt=0.9)
        self.build({"I": ("cloud", "Internet", (3.6, 0.4), None, 1.2)}, rt=0.4)
        self.run(*[Create(Arrow(x.get_right(), P(2.2, 0.4), buff=0.1, stroke_width=2, color=GREYC)) for x in g], rt=0.8)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.big("NAT", AMBER, 110, (-3.0, 0.8))
        self.build({"T": ("cloud", "电信", (2.6, 1.4), TEAL, 0.75), "U": ("cloud", "联通", (2.6, -0.4), AMBER, 0.75), "R": ("router", None, (0.0, 0.5), None, 0.8)},
                   [("R", "T"), ("R", "U")], rt=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("私网地址", "RFC 1918", TEAL), ("NAT 类型", "静态 · 动态 · NAPT", AMBER), ("NAT Server", "端口映射", PURPLEC), ("多 ISP 出口", "选路 · 备份", GREENC)],
                   y=0.5, rt=1.4, head_size=30, body_size=22)
        self.hold()


class E10C1(Ep):
    CID, EP, TITLE = "e10c1", EPN, "第一节 · 私网地址与 NAT"
    BEATS = ["为了节省公网地址，RFC 1918 规定了三段私网地址：10 开头的，172.16 到 172.31，以及 192.168 开头的。",
             "私网地址可以在不同企业里重复使用，但不能出现在互联网上。",
             "NAT，网络地址转换：报文从内网出去时，出口设备把源地址换成公网地址；回来时，再换回去。",
             "设备会维护一张 NAT 会话表，记录内外地址的对应关系，回程流量就靠它找到内网主机。"]

    def b0(self):
        self.table(None, ["私网地址段", "范围"], [["10.0.0.0/8", "10.0.0.0 – 10.255.255.255"], ["172.16.0.0/12", "172.16.0.0 – 172.31.255.255"], ["192.168.0.0/16", "192.168.0.0 – 192.168.255.255"]],
                   (0, 0.6), TEAL, 24, [3.2, 5.2], rt=1.2, rowh=0.6)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        a = Ellipse(width=4.0, height=2.6, color=TEAL).move_to(P(-4.0, 0.6))
        b = Ellipse(width=4.0, height=2.6, color=PURPLEC).move_to(P(0.2, 0.6))
        self.run(Create(a), Create(b), FadeIn(T("企业 A", 22, TEAL, True).next_to(a, UP, buff=0.05)), FadeIn(T("企业 B", 22, PURPLEC, True).next_to(b, UP, buff=0.05)),
                 FadeIn(tag("192.168.1.10", TEAL, 22).move_to(a)), FadeIn(tag("192.168.1.10", PURPLEC, 22).move_to(b)), rt=0.8)
        self.build({"I": ("cloud", "Internet", (4.6, 0.6), None, 1.0)}, rt=0.3)
        pk = packet(REDC, 0.8, "源 192.168.x").move_to(P(2.3, 0.6))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("I") + LEFT * 0.6), rt=0.6)
        self.run(Create(Cross(pk, stroke_color=REDC, stroke_width=6)), rt=0.3)
        self.say("可以重复用 · 不能上公网", (0, -1.6), WHITEC, 26, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        nat_topo(self)
        pk = tag("源 192.168.1.10", TEAL, 20).move_to(self.c("A"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("R") + UP * 0.9), rt=0.8)
        self.run(Transform(pk, tag("源 202.1.1.1", AMBER, 20).move_to(pk)), Flash(self.c("R"), color=AMBER), rt=0.5)
        self.run(pk.animate.move_to(self.c("W") + UP * 0.9), rt=0.9)
        back = tag("目的 202.1.1.1", AMBER, 20).move_to(self.c("W") + DOWN * 0.9)
        self.add(back)
        self.run(back.animate.move_to(self.c("R") + DOWN * 1.1), rt=0.8)
        self.run(Transform(back, tag("目的 192.168.1.10", TEAL, 20).move_to(back)), rt=0.4)
        self.run(back.animate.move_to(self.c("A") + DOWN * 0.8), rt=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table("NAT 会话表", ["内网地址:端口", "公网地址:端口", "目的"], [["192.168.1.10:3001", "202.1.1.1:6001", "8.8.8.8:443"], ["192.168.1.11:3001", "202.1.1.1:6002", "8.8.8.8:443"]],
                   (0, 0.6), AMBER, 22, [3.2, 3.0, 2.4], rt=1.2, rowh=0.55)
        self.say("回程流量：按表查回内网主机", (0, -1.2), WHITEC, 26, True)
        self.hold()


class E10C2(Ep):
    CID, EP, TITLE = "e10c2", EPN, "第二节 · NAT 的类型"
    BEATS = ["静态 NAT：一个私网地址固定对应一个公网地址，一对一，常用于需要固定公网地址的服务器。",
             "动态 NAT：准备一个公网地址池，内网主机出去时临时借一个，用完归还，但仍然是一对一。",
             "NAPT：同时转换地址和端口，几百台主机可以共用一个公网地址，靠不同的端口号区分。这是最常用的方式。",
             "Easy IP 是华为的叫法，直接用出接口的地址做 NAPT，适合拨号这类公网地址会变的场景；思科对应的是把 overload 绑定到出接口。"]

    def row(self, left, right, y, col):
        a = tag(left, TEAL, 22).move_to(P(-3.4, y))
        b = tag(right, col, 22).move_to(P(3.4, y))
        ar = Arrow(a.get_right(), b.get_left(), buff=0.15, color=GREYC, stroke_width=3)
        return VGroup(a, ar, b)

    def b0(self):
        self.say("静态 NAT · 一对一 · 固定", (0, 2.5), TEAL, 30, True)
        r = self.row("192.168.1.10", "202.1.1.10", 1.0, AMBER)
        self.run(FadeIn(r), rt=0.8)
        self.say("nat static global 202.1.1.10 inside 192.168.1.10", (0, -0.2), GREYC, 22)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.say("动态 NAT · 地址池 · 仍是一对一", (0, 2.5), PURPLEC, 30, True)
        pool = VGroup(*[tag(f"202.1.1.{k}", PURPLEC, 20) for k in (11, 12, 13)]).arrange(DOWN, buff=0.12).move_to(P(3.4, 0.6))
        self.run(FadeIn(pool), FadeIn(T("地址池", 20, PURPLEC).next_to(pool, UP, buff=0.1)), rt=0.5)
        hosts = VGroup(*[tag(f"192.168.1.{k}", TEAL, 20) for k in (10, 11, 12, 13)]).arrange(DOWN, buff=0.12).move_to(P(-3.4, 0.4))
        self.run(FadeIn(hosts), rt=0.4)
        for k in range(3):
            self.run(Create(Arrow(hosts[k].get_right(), pool[k].get_left(), buff=0.1, color=GREYC, stroke_width=2)), rt=0.3)
        self.run(Indicate(hosts[3], color=REDC), FadeIn(T("池用完 → 第 4 台出不去", 20, REDC).next_to(hosts[3], DOWN, buff=0.1)), rt=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.say("NAPT · 地址 + 端口 · 多对一", (0, 2.5), AMBER, 30, True)
        for k, y in enumerate([1.3, 0.5, -0.3, -1.1]):
            self.add(self.row(f"192.168.1.{10 + k}:3001", f"202.1.1.1:{6001 + k}", y, AMBER))
        self.run(*[FadeIn(m) for m in self.mobjects[-4:]], rt=0.6)
        self.say("最常用", (0, -2.1), AMBER, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.build({"L": ("cloud", "内网", (-4.8, 0.5), TEAL, 0.8), "R": ("router", "出接口 Dialer0 · 地址会变", (0, 0.5), None, 1.2), "I": ("cloud", "Internet", (4.8, 0.5), None, 0.9)},
                   [("L", "R"), ("R", "I")], rt=0.8)
        self.say("华为 Easy IP：nat outbound 2000（不指定地址池）", (0, 2.3), TEAL, 22, True)
        self.say("思科：ip nat inside source list 1 interface Dialer0 overload", (0, -1.5), GREYC, 22)
        self.go(["L", "R", "I"], AMBER, rt=1.0, text="源 = 出接口当前地址", s=0.85)
        self.hold()


class E10C3(Ep):
    CID, EP, TITLE = "e10c3", EPN, "第三节 · NAT Server 与 NAT 的代价"
    BEATS = ["NAT 默认只允许内网主动访问外网。要让外网访问内网的服务器，就得做端口映射，华为叫 NAT Server。",
             "比如把公网地址的 80 端口，映射到内网 Web 服务器 192.168.1.10 的 80 端口。",
             "NAT 也有代价：它破坏了端到端通信；FTP、SIP 这类在报文内容里携带地址的协议，需要 ALG 应用层网关来修正。",
             "这也是 IPv6 的重要动机之一：地址足够多，就不再需要 NAT。"]

    def topo(self):
        self.build({"U": ("pc", "外网用户", (5.4, 0.4)), "R": ("router", "出口 202.1.1.1", (1.0, 0.4), None, 1.2), "W": ("server", "Web 192.168.1.10", (-4.4, 0.4))},
                   [("U", "R"), ("R", "W")], rt=0.8)

    def b0(self):
        self.topo()
        pk = packet(PINKC, 0.9, "访问 202.1.1.1").move_to(self.c("U"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("R") + RIGHT * 0.6), rt=0.8)
        self.run(Wiggle(pk), rt=0.4)
        self.say("没有映射 → 不知道交给谁", (1.0, -1.3), REDC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.topo()
        self.say("nat server protocol tcp global 202.1.1.1 www inside 192.168.1.10 www", (0, 2.4), PURPLEC, 20, True)
        self.go(["U", "R"], PINKC, rt=0.7, text="202.1.1.1:80", s=0.85)
        self.go(["R", "W"], GREENC, rt=0.7, text="192.168.1.10:80", s=0.85)
        self.go(["W", "R", "U"], GREENC, rt=1.0, text="网页", s=0.85)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        f = self.fields([("IP 头 · 源已转换 ✓", 6, GREENC), ("TCP 头", 3, TEAL), ("FTP 数据：PORT 192.168.1.10 ✗", 9, REDC)], pos=(0, 1.2), size=20, unit=0.6)
        self.say("载荷里的地址 NAT 看不到 → 需要 ALG 修正", (0, 0.0), WHITEC, 26, True)
        self.say("端到端被打破 · 溯源也更困难", (0, -0.8), GREYC, 24)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("IPv6：地址够多，不再需要 NAT", AMBER, 50, (0, 0.6))
        self.hold()


class E10C4(Ep):
    CID, EP, TITLE = "e10c4", EPN, "第四节 · 多 ISP 出口"
    BEATS = ["企业出口通常同时接入两家运营商，比如电信和联通，既提高可靠性，也让用户访问更快。",
             "最基础的做法：配两条默认路由，做主备或负载分担；再用 NQA 探测链路质量，思科叫 IP SLA，链路一断，路由自动切换。",
             "更进一步：导入运营商地址库，访问电信的地址走电信出口，访问联通的地址走联通出口，避免跨运营商绕路。",
             "每个出口要用各自运营商分配的地址做 NAT，回程流量才能原路返回。",
             "入方向，对外发布的服务可以借助智能 DNS，让不同运营商的用户，解析到各自线路的地址。",
             "大型企业如果有自己的 AS 号和地址段，就可以和多家运营商运行 BGP，实现真正的多归属。",
             "小结：私网地址省地址，NAPT 让大家共享出口，NAT Server 发布服务，多出口靠路由和 NAT 配合。",
             "下一集：网络安全，ACL、防火墙与地址绑定。"]

    def topo(self):
        self.build({"L": ("cloud", "内网", (-5.2, 0.3), PURPLEC, 0.8), "R": ("router", "出口路由器", (-1.6, 0.3), None, 1.2),
                    "T": ("cloud", "电信", (3.2, 1.6), TEAL, 0.85), "U": ("cloud", "联通", (3.2, -1.0), AMBER, 0.85)},
                   [("L", "R"), ("R", "T", TEAL, 4), ("R", "U", AMBER, 4)], rt=1.0)

    def b0(self):
        self.topo()
        self.hold()

    def b1(self):
        self.say("ip route-static 0.0.0.0 0 电信网关 · 联通网关 preference 70", (0, 2.75), WHITEC, 20, True)
        self.go(["R", "T"], TEAL, rt=0.6, text="NQA 探测", s=0.8)
        self.cross("R", "T", rt=0.4)
        self.go(["L", "R", "U"], AMBER, rt=1.0, text="自动切换", s=0.85)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.topo()
        self.mark("T", "电信地址段 → 走电信", TEAL, RIGHT, 18, buff=0.15)
        self.mark("U", "联通地址段 → 走联通", AMBER, RIGHT, 18, buff=0.15)
        self.go(["L", "R", "T"], TEAL, rt=1.0, text="访问 电信站点", s=0.85)
        self.go(["L", "R", "U"], AMBER, rt=1.0, text="访问 联通站点", s=0.85)
        self.hold()

    def b3(self):
        self.mark("R", "电信口 NAT 成电信地址 · 联通口 NAT 成联通地址", GREENC, DOWN, 18, buff=0.55)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"D": ("server", "智能 DNS", (0, 1.6), GREENC), "u1": ("pc", "电信用户", (-4.4, -0.8)), "u2": ("pc", "联通用户", (4.4, -0.8))}, rt=0.8)
        self.go(["u1", "D"], TEAL, rt=0.6, text="www?", s=0.8)
        self.go(["D", "u1"], TEAL, rt=0.6, text="电信线路地址", s=0.8)
        self.go(["u2", "D"], AMBER, rt=0.6, text="www?", s=0.8)
        self.go(["D", "u2"], AMBER, rt=0.6, text="联通线路地址", s=0.8)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        e = Ellipse(width=4.2, height=3.0, color=PURPLEC).move_to(P(-3.6, 0.3))
        self.run(Create(e), FadeIn(T("企业 AS 65xxx · 自有地址段", 20, PURPLEC, True).next_to(e, UP, buff=0.05)), rt=0.5)
        self.build({"R": ("router", "边界", (-2.6, 0.3)), "T": ("cloud", "AS 4134", (3.0, 1.5), TEAL, 0.8), "U": ("cloud", "AS 4837", (3.0, -0.9), AMBER, 0.8)},
                   [("R", "T", PINKC, 4), ("R", "U", PINKC, 4)], rt=0.8)
        self.say("eBGP × 2 · 多归属", (0.4, 0.3), PINKC, 24, True)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.cards([("私网地址", ["10 · 172.16–31 · 192.168"], TEAL), ("NAPT / Easy IP", ["多对一 · 端口区分"], AMBER), ("NAT Server", ["端口映射发布服务"], PURPLEC),
                    ("多出口", ["地址库选路 · NQA 切换", "分出口 NAT"], GREENC)], y=0.3, rt=1.5, head_size=26, body_size=20)
        self.hold()

    def b7(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("ACL · 防火墙 · 地址绑定", WHITEC, 58, (0, 0.5))
        self.hold()


CHAPTERS = [E10C0, E10C1, E10C2, E10C3, E10C4]
