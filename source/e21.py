from kit import *

EPN = 21


def arrows(self, rows, xl=-4.2, xr=4.2, y0=1.2, dy=0.62, size=19):
    """rows: (text, color, direction +1 = left→right)"""
    for k, (t, col, d) in enumerate(rows):
        y = y0 - k * dy
        a, b = (P(xl, y), P(xr, y)) if d > 0 else (P(xr, y), P(xl, y))
        ar = Arrow(a, b, color=col, buff=0, stroke_width=4)
        self.run(GrowArrow(ar), FadeIn(T(t, size, col, True).next_to(ar, UP, buff=0.02)), rt=0.5)


class E21C0(Ep):
    CID, EP, HOOK = "e21c0", EPN, True
    TITLE, SHORT = "DHCP、DNS 与 HTTPS", "DHCP · DNS · HTTPS"
    BEATS = ["在浏览器里敲下一个网址，按下回车，到页面出现，往往不到一秒。",
             "这一秒里，电脑要先拿到地址，再把域名变成 IP，最后建立一条加密的连接。",
             "这一集：DHCP 自动分配地址，DNS 域名解析，HTTPS 与 TLS 加密。"]

    def b0(self):
        bar = RoundedRectangle(corner_radius=0.3, width=8.0, height=0.7).set_fill(PANEL, 1).set_stroke(TEAL, 2).move_to(P(0, 1.2))
        url = T("https://www.example.com", 30, WHITEC).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.4)
        self.run(FadeIn(bar), rt=0.3)
        self.run(AddTextLetterByLetter(url), rt=1.2)
        self.say("Enter ↵", (3.0, 0.0), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps = [("拿地址", "DHCP", TEAL), ("查 IP", "DNS", AMBER), ("建连接", "TCP", BLUEC), ("加密", "TLS", PURPLEC), ("取网页", "HTTP", GREENC)]
        g = VGroup()
        for t, p, c in steps:
            g.add(VGroup(T(p, 30, c, True), T(t, 20, GREYC)).arrange(DOWN, buff=0.15))
        g.arrange(RIGHT, buff=1.0).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.15, color=GREYC, stroke_width=3) for k in range(4)])
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.3), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.3), rt=1.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("DHCP", "自动分配地址", TEAL), ("DNS", "域名解析", AMBER), ("HTTPS", "TLS 加密", PURPLEC)], y=0.5, rt=1.2, head_size=36)
        self.hold()


class E21C1(Ep):
    CID, EP, TITLE = "e21c1", EPN, "第一节 · DHCP"
    BEATS = ["电脑刚接入网络时还没有 IP 地址。它靠 DHCP，动态主机配置协议，自动拿到 IP、掩码、网关和 DNS。",
             "过程分四步，简称 DORA：客户端广播 Discover，寻找服务器；服务器回复 Offer，提供一个地址；客户端广播 Request，确认选它；服务器回 ACK，完成分配。",
             "地址是租来的，有租期。到一半时，客户端会单播续租；如果一直续不上，租期到了就释放地址。",
             "服务器为每个网段配置一个地址池，可以排除网关这类保留地址，也可以给打印机按 MAC 绑定固定 IP。"]

    def b0(self):
        self.build({"P": ("pc", "新电脑 · IP = ?", (-4.0, 1.5)), "D": ("server", "DHCP 服务器", (4.0, 1.5), BLUEC)}, [("P", "D")], rt=0.6)
        self.table(None, ["参数", "值"], [["IP / 掩码", "192.168.10.23 /24"], ["网关", "192.168.10.1"], ["DNS", "223.5.5.5"]], (0, -0.7), TEAL, 20, [2.4, 3.4], rt=0.9, rowh=0.42)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"P": ("pc", "客户端", (-5.4, 0.4)), "D": ("server", "服务器", (5.4, 0.4), BLUEC)}, rt=0.5)
        arrows(self, [("D  Discover · 广播", AMBER, 1), ("O  Offer · 给你 .23", TEAL, -1), ("R  Request · 广播：我要 .23", AMBER, 1), ("A  ACK · 确认", GREENC, -1)], y0=1.5)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        line = Line(P(-5.0, 0.6), P(5.0, 0.6), color=GREYC, stroke_width=4)
        self.run(Create(line), rt=0.4)
        for x, t, c in [(-5.0, "获得地址", TEAL), (0.0, "T1 = 50% · 续租", AMBER), (3.75, "T2 = 87.5% · 广播续租", PURPLEC), (5.0, "到期释放", REDC)]:
            d = Dot(P(x, 0.6), radius=0.1, color=c)
            lab = T(t, 20, c, True).next_to(d, UP if x in (-5.0, 3.75) else DOWN, buff=0.2)
            self.run(FadeIn(d, scale=2), FadeIn(lab), rt=0.4)
        self.say("租期 lease · 例如 1 天", (0, -1.4), WHITEC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table("地址池 VLAN 10", ["配置", "说明"], [["network 192.168.10.0 /24", "分配范围"], ["excluded .1 ~ .10", "网关 / 服务器保留"],
                                                   ["static-bind .50 → 打印机 MAC", "固定地址"], ["lease day 1", "租期"]],
                   (0, 0.6), BLUEC, 21, [4.8, 3.6], rt=1.2, rowh=0.5)
        self.hold()


class E21C2(Ep):
    CID, EP, TITLE = "e21c2", EPN, "第二节 · DHCP 中继与安全"
    BEATS = ["Discover 是广播，过不了路由器。几十个 VLAN，总不能每个都放一台 DHCP 服务器。",
             "办法是 DHCP 中继：网关收到广播后，转成单播发给服务器，并带上 giaddr 字段，服务器据此判断该从哪个地址池分配。",
             "如果有人私接了一台家用路由器，它也会回 Offer，终端可能拿到错误的网关，这就是 DHCP 欺骗。",
             "解决办法是 DHCP Snooping：只有信任端口才能发 Offer 和 ACK；同时记下 IP、MAC、端口的绑定表，配合 IP Source Guard 和 DAI，防止地址仿冒。"]

    def topo(self):
        self.build({"P1": ("pc", "VLAN 10", (-5.2, 1.4)), "P2": ("pc", "VLAN 20", (-5.2, -0.8)), "G": ("l3", "网关", (-1.4, 0.3)),
                    "D": ("server", "DHCP 10.0.0.5", (4.6, 0.3), BLUEC)}, [("P1", "G"), ("P2", "G"), ("G", "D")], rt=0.7)

    def b0(self):
        self.topo()
        self.go(["P1", "G"], AMBER, rt=0.7, text="Discover 广播", s=1.0)
        self.run(FadeIn(Cross(scale_factor=0.22, stroke_color=REDC).move_to(self.c("G") + RIGHT * 1.1)), rt=0.3)
        self.say("广播止步于三层", (1.6, -1.2), REDC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.topo()
        self.mark("G", "dhcp relay → 10.0.0.5", AMBER, UP, 20)
        self.go(["P1", "G"], AMBER, rt=0.5, text="广播", s=0.8)
        self.go(["G", "D"], TEAL, rt=0.8, text="单播 · giaddr 192.168.10.1", s=1.6)
        self.say("giaddr → 选 VLAN 10 地址池", (1.6, -1.2), TEAL, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"P": ("pc", "员工电脑", (-4.8, 0.4)), "S": ("switch", "接入交换机", (-1.2, 0.4)), "R": ("router", "私接路由器", (1.6, -1.2), REDC, 0.8),
                    "D": ("server", "合法 DHCP", (4.0, 0.4), BLUEC)}, [("P", "S"), ("S", "R", REDC), ("S", "D")], rt=0.7)
        self.go(["R", "S", "P"], REDC, rt=0.7, text="假 Offer · 网关 = 我", s=1.2)
        self.M["spoof"] = self.say("DHCP 欺骗", (-3.6, -1.2), REDC, 28, True)
        self.hold()

    def b3(self):
        self.run(FadeOut(self.M["spoof"]), rt=0.2)
        self.ptag("S", "D", "trust", GREENC, 0.5)
        self.ptag("S", "R", "untrust", REDC, 0.45, 0.45)
        stop = self.c("S") + (self.c("R") - self.c("S")) * 0.6
        self.go(["R", stop], REDC, rt=0.5, text="Offer", s=0.8)
        self.run(FadeIn(Cross(scale_factor=0.2, stroke_color=REDC).move_to(stop)), rt=0.3)
        self.table("绑定表", ["IP", "MAC", "端口"], [["192.168.10.23", "00e0-…-01", "GE0/0/3"]], (3.4, 2.0), GREENC, 18, [2.4, 1.8, 1.4], rt=0.6, rowh=0.38)
        self.say("绑定表 → IPSG · DAI 防仿冒", (-3.4, -1.3), GREENC, 22, True)
        self.hold()


class E21C3(Ep):
    CID, EP, TITLE = "e21c3", EPN, "第三节 · DNS"
    BEATS = ["人记域名，机器用 IP。DNS 就是把域名翻译成 IP 地址的系统，默认使用 UDP 53 端口。",
             "电脑先查本地缓存和 hosts 文件；没有，就去问本地 DNS 服务器。这一步叫递归查询：服务器负责替你查到底。",
             "本地 DNS 再做迭代查询：先问根服务器，根说去问 .com；再问 .com 服务器，它说去问 example.com 的权威服务器；权威服务器给出最终答案。",
             "常见记录：A 记录对应 IPv4，AAAA 对应 IPv6，CNAME 是别名，MX 用于邮件。结果会按 TTL 缓存，下次就快了。",
             "企业里常用智能 DNS：同一个域名，内网用户解析到内网地址，外网用户解析到公网地址，还能按运营商线路返回不同地址。"]

    def b0(self):
        self.say("www.example.com", (-3.4, 0.6), AMBER, 36, True)
        ar = Arrow(P(-0.6, 0.6), P(1.2, 0.6), color=GREYC)
        self.run(GrowArrow(ar), FadeIn(T("DNS", 22, TEAL, True).next_to(ar, UP, buff=0.05)), rt=0.5)
        self.say("93.184.216.34", (3.6, 0.6), TEAL, 36, True)
        self.say("UDP 53", (0, -1.0), GREYC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"P": ("pc", "电脑", (-5.0, -0.4)), "L": ("server", "本地 DNS", (-1.2, -0.4), TEAL)}, [("P", "L")], rt=0.5)
        self.mark("P", "① 缓存 / hosts", GREYC, UP, 18)
        self.go(["P", "L"], AMBER, rt=0.7, text="递归查询", s=0.9)
        self.hold()

    def b2(self):
        rows = [("R", "根服务器", (2.6, 2.0), REDC), ("C", ".com", (4.6, 0.4), AMBER), ("A", "example.com 权威", (2.6, -1.4), GREENC)]
        self.build({k: ("server", l, p, c, 0.8) for k, l, p, c in rows}, [("L", "R"), ("L", "C"), ("L", "A")], rt=0.7)
        for k, back in [("R", "问 .com"), ("C", "问 example.com"), ("A", "93.184.216.34")]:
            self.go(["L", k], TEAL, rt=0.45, s=0.7)
            self.go([k, "L"], GREENC if k == "A" else GREYC, rt=0.45, text=back, s=1.2)
        self.go(["L", "P"], GREENC, rt=0.5, text="答案", s=0.8)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["记录", "含义", "示例"], [["A", "IPv4 地址", "www → 93.184.216.34"], ["AAAA", "IPv6 地址", "www → 2606:2800::1"],
                                               ["CNAME", "别名", "cdn → xxx.cdn.net"], ["MX", "邮件服务器", "mail.example.com"]],
                   (0, 0.8), AMBER, 21, [1.8, 2.4, 4.6], rt=1.2, rowh=0.5)
        self.say("TTL 内直接用缓存", (0, -1.4), GREENC, 24, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"I": ("pc", "内网用户", (-5.0, 1.2)), "O": ("pc", "外网用户", (-5.0, -1.0), AMBER), "D": ("server", "智能 DNS", (0, 0.1), TEAL)},
                   [("I", "D"), ("O", "D")], rt=0.6)
        self.go(["D", "I"], TEAL, rt=0.6, text="10.1.1.20", s=1.0)
        self.go(["D", "O"], AMBER, rt=0.6, text="203.0.113.20", s=1.1)
        self.bul(["内网 → 内网地址", "外网 → 公网地址", "电信 / 联通 → 对应线路"], (4.2, 0.1), 22, TEAL, rt=0.9, buff=0.25)
        self.hold()


class E21C4(Ep):
    CID, EP, TITLE = "e21c4", EPN, "第四节 · HTTPS 与 TLS"
    BEATS = ["拿到 IP 后，浏览器先和服务器三次握手，建立 TCP 连接，然后发送 HTTP 请求，服务器返回网页。",
             "HTTP 是明文的，路上任何一台设备都能看到、能篡改。HTTPS 就是在 HTTP 下面加了一层 TLS 加密，端口 443。",
             "TLS 握手时，服务器出示证书，浏览器用内置的 CA 根证书来验证：是不是可信机构签发的，域名对不对得上。",
             "然后双方用非对称加密协商出会话密钥，之后的数据都用对称加密传输，既安全又快。TLS 1.3 只要一个往返就能完成握手。",
             "小结：DHCP 拿地址，DNS 查 IP，TCP 建连接，TLS 加密，HTTP 取网页。这就是按下回车之后的那一秒。",
             "下一集：TCP 深入，滑动窗口与拥塞控制。"]

    def pair(self):
        self.build({"B": ("pc", "浏览器", (-5.4, 0.4)), "S": ("server", "Web 服务器", (5.4, 0.4), PURPLEC)}, rt=0.5)

    def b0(self):
        self.pair()
        arrows(self, [("SYN", TEAL, 1), ("SYN + ACK", TEAL, -1), ("ACK", TEAL, 1), ("GET /index.html", AMBER, 1), ("200 OK + 网页", GREENC, -1)], y0=1.8, dy=0.55, size=18)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"B": ("pc", "浏览器", (-5.0, 0.6)), "X": ("router", "中间设备", (0, 0.6), REDC), "S": ("server", "服务器", (5.0, 0.6), PURPLEC)},
                   [("B", "X"), ("X", "S")], rt=0.5)
        self.go(["B", "X"], AMBER, rt=0.5, text="password=123", s=1.2)
        self.mark("X", "看得见 · 改得了", REDC, UP, 20)
        self.fields([("HTTP", 3, GREENC), ("TLS", 3, PURPLEC), ("TCP 443", 3, BLUEC), ("IP", 2, GREYC)], pos=(0, -1.3), size=20, unit=0.7)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.pair()
        self.go(["S", "B"], PURPLEC, rt=0.7, text="证书", s=0.9)
        chain = VGroup(*[tag(t, c, 20) for t, c in [("根 CA（浏览器内置）", GREENC), ("中间 CA", TEAL), ("www.example.com", AMBER)]]).arrange(DOWN, buff=0.35).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(chain[k].get_bottom(), chain[k + 1].get_top(), buff=0.05, color=GREYC, stroke_width=3) for k in range(2)])
        self.run(LaggedStart(*[FadeIn(x) for x in chain], lag_ratio=0.3), *[GrowArrow(a) for a in arr], rt=1.0)
        self.say("签发链可信 ✓   域名匹配 ✓   未过期 ✓", (0, -1.4), GREENC, 22, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("非对称加密", ["公钥 / 私钥", "协商会话密钥", "慢 · 只用于握手"], AMBER), ("对称加密", ["同一把会话密钥", "AES 加密数据", "快"], GREENC)], y=0.7, w=5.0, rt=1.0, body_size=22)
        self.say("TLS 1.3 · 1-RTT 握手", (0, -1.5), PURPLEC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        steps = [("DHCP", "拿地址", TEAL), ("DNS", "查 IP", AMBER), ("TCP", "建连接", BLUEC), ("TLS", "加密", PURPLEC), ("HTTP", "取网页", GREENC)]
        g = VGroup(*[VGroup(T(p, 30, c, True), T(t, 20, GREYC)).arrange(DOWN, buff=0.15) for p, t, c in steps]).arrange(RIGHT, buff=1.0).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.15, color=GREYC, stroke_width=3) for k in range(4)])
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.3), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.3), rt=1.6)
        self.say("≈ 1 秒", (0, -1.0), AMBER, 34, True)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("TCP 深入", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E21C0, E21C1, E21C2, E21C3, E21C4]
