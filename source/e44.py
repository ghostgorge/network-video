from kit import *

EPN = 44


def sites(self, rt=0.7, mid="cloud", mid_label="Internet", mc=GREYC, link_c=GREYC):
    nodes = {"H": ("router", "总部", (-5.2, 0.6), AMBER, 0.8), "M": (mid, mid_label, (-2.0, 0.6), mc, 0.85), "B": ("router", "分支", (1.2, 0.6), TEAL, 0.8)}
    self.build(nodes, [("H", "M", link_c), ("M", "B", link_c)], rt=rt)


class E44C0(Ep):
    CID, EP, HOOK = "e44c0", EPN, True
    TITLE, SHORT = "对比篇 · GRE、IPsec、MPLS VPN 与 SD-WAN", "对比 · VPN 方案"
    BEATS = ["总部和分支要互联，员工要远程办公，各种 VPN 方案让人眼花缭乱：GRE、IPsec、MPLS VPN、SD-WAN……",
             "这一集从四个维度对比：加不加密、走什么网络、谁来运维、成本多少，最后按场景给出选型建议。",
             "这也是对比篇的最后一集，我们把第十三、十六和二十四集的内容串起来。"]

    def b0(self):
        g = VGroup(*[tag(t, c, 28) for t, c in [("GRE", GREYC), ("IPsec", AMBER), ("MPLS VPN", PURPLEC), ("SD-WAN", GREENC), ("SSL VPN", TEAL)]]).arrange(RIGHT, buff=0.4).move_to(P(0, 1.0))
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.2), rt=1.2)
        self.big("？", WHITEC, 60, (0, -0.5))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("加密", ["安不安全"], REDC), ("底层网络", ["专线 / 互联网"], TEAL), ("运维", ["谁来管"], PURPLEC), ("成本", ["多少钱"], AMBER)], y=0.5, rt=1.3, head_size=32, body_size=22)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("第 13 集", ["MPLS VPN"], PURPLEC), ("第 16 集", ["GRE · IPsec"], AMBER), ("第 24 集", ["SD-WAN"], GREENC)], y=0.5, rt=1.1, head_size=30, body_size=24)
        self.hold()


class E44C1(Ep):
    CID, EP, TITLE = "e44c1", EPN, "第一节 · GRE 与 IPsec"
    BEATS = ["GRE 是最简单的隧道：把任意报文再套一层 IP 头。它能承载组播和路由协议，但完全不加密。",
             "IPsec 提供加密和认证，安全性高，可以直接跑在互联网上；但原生的 IPsec 不支持组播，路由协议跑不起来。",
             "所以常见做法是 GRE over IPsec：GRE 负责承载路由协议和组播，IPsec 负责加密，两者互补。分支多了，还可以用 DSVPN 或 DMVPN，让分支之间自动建立隧道。"]

    def b0(self):
        sites(self)
        self.fields([("新 IP 头", 2.4, GREYC), ("GRE", 1.4, GREYC), ("原始报文 · 明文", 5, TEAL)], pos=(0, -1.0), size=18, unit=0.6)
        self.bul(["✓ 组播 · 路由协议", "✗ 不加密"], (4.8, 0.6), 24, GREYC, rt=0.8, buff=0.4)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        sites(self, 0.5, link_c=AMBER)
        self.fields([("新 IP 头", 2.4, GREYC), ("ESP", 1.4, AMBER), ("原始报文 · 加密", 5, AMBER)], pos=(0, -1.0), size=18, unit=0.6)
        self.bul(["✓ 加密 + 认证", "✗ 原生不支持组播"], (4.8, 0.6), 24, AMBER, rt=0.8, buff=0.4)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.fields([("新 IP", 2, GREYC), ("ESP", 1.2, AMBER), ("GRE", 1.2, GREYC), ("OSPF / 组播 / 业务", 5.4, TEAL)], pos=(0, 1.6), size=18, unit=0.6)
        self.say("GRE over IPsec：GRE 承载路由 · IPsec 负责加密", (0, 0.5), AMBER, 26, True)
        hub = {"H": ("router", "Hub", (0, -0.3), AMBER, 0.7)}
        sp = {f"s{k}": ("router", None, (-3.0 + k * 2.0, -1.5), TEAL, 0.55) for k in range(4)}
        self.build(hub | sp, [("H", f"s{k}", AMBER) for k in range(4)], rt=0.7)
        ln = DashedLine(self.c("s0"), self.c("s3"), color=GREENC, stroke_width=3)
        self.run(Create(ln), FadeIn(T("DSVPN / DMVPN：分支间自动建隧道", 18, GREENC, True).move_to(P(4.6, -0.9))), rt=0.6)
        self.hold()


class E44C2(Ep):
    CID, EP, TITLE = "e44c2", EPN, "第二节 · MPLS VPN 专线"
    BEATS = ["MPLS VPN 是运营商提供的专线服务：企业把路由交给运营商，各站点之间的转发，由运营商的 MPLS 网络完成。",
             "优点：质量有保障，时延稳定，有服务等级协议，企业侧配置也简单。缺点：贵，开通慢，访问云和互联网往往还要绕回总部。",
             "注意：MPLS VPN 本身并不加密，它的安全性来自运营商网络的隔离。对数据特别敏感的企业，有时还会在上面再叠一层 IPsec。"]

    def b0(self):
        sites(self, mid="cloud", mid_label="运营商 MPLS", mc=PURPLEC, link_c=PURPLEC)
        self.mark("H", "CE", GREYC, UP, 18, buff=0.3)
        self.mark("B", "CE", GREYC, UP, 18, buff=0.3)
        self.say("路由交给运营商 · PE 之间 MP-BGP", (4.6, 0.6), PURPLEC, 22, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.vs("优点", ["质量有保障 · 时延稳定", "有 SLA", "企业侧配置简单"], "缺点", ["贵", "开通慢（周级）", "上云 / 上网绕回总部"], lc=GREENC, rc=REDC, y=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("安全性", ["MPLS VPN 本身不加密", "安全来自运营商网络的逻辑隔离（VRF）", "敏感数据：再叠一层 IPsec"], AMBER)
        self.hold()


class E44C3(Ep):
    CID, EP, TITLE = "e44c3", EPN, "第三节 · SD-WAN 与远程接入"
    BEATS = ["SD-WAN 是近几年的主流：把专线、宽带、5G 统一管理，按应用智能选路，零接触开局，成本比纯专线低得多。",
             "它的底层通常还是 IPsec 隧道，只是由控制器集中编排，不用再逐台手工配置。",
             "员工在家或出差，用的是另一类方案：SSL VPN，或者零信任接入。用户装一个客户端，甚至直接用浏览器，验证身份之后访问内网应用。"]

    def b0(self):
        self.build({"H": ("router", "总部", (-5.2, 0.6), AMBER, 0.8), "B": ("router", "分支", (1.2, 0.6), TEAL, 0.8), "C": ("server", "控制器", (-2.0, 2.2), GREENC, 0.7)}, rt=0.5)
        for k, (t, c) in enumerate([("专线", PURPLEC), ("宽带", TEAL), ("5G", AMBER)]):
            y = 1.0 - k * 0.45
            self.run(Create(Line(P(-4.6, y), P(0.6, y), color=c, stroke_width=4)), FadeIn(T(t, 16, c, True).move_to(P(-2.0, y + 0.16))), rt=0.25)
        self.bul(["按应用选路", "零接触开局", "成本低于纯专线"], (4.6, 0.6), 24, GREENC, rt=0.9, buff=0.4)
        self.hold()

    def b1(self):
        self.go(["C", "H"], GREENC, rt=0.5, text="编排", s=0.75)
        self.go(["C", "B"], GREENC, rt=0.5, text="编排", s=0.75)
        self.say("底层：IPsec 隧道 · 控制器集中下发", (-2.0, -1.0), AMBER, 22, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"U": ("pc", "在家 / 出差", (-5.0, 0.6), TEAL, 0.75), "I": ("cloud", "Internet", (-2.2, 0.6), GREYC, 0.8), "G": ("fw", "SSL VPN / 零信任网关", (0.8, 0.6), REDC, 0.8),
                    "A": ("server", "内网应用", (3.6, 0.6), PURPLEC, 0.75)}, [("U", "I"), ("I", "G"), ("G", "A")], rt=0.8)
        self.go(["U", "I", "G"], AMBER, rt=0.8, text="身份验证", s=0.9)
        self.go(["G", "A"], GREENC, rt=0.5, text="按需访问", s=0.9)
        self.hold()


class E44C4(Ep):
    CID, EP, TITLE = "e44c4", EPN, "第四节 · 选型与对比篇总结"
    BEATS = ["选型表：分支少、预算紧，用 IPsec 或 GRE over IPsec 跑在宽带上；关键业务、要求稳定时延，用 MPLS VPN 专线；分支多、业务上云，用 SD-WAN；员工远程接入，用 SSL VPN 或零信任。",
             "很多企业是混合使用：核心业务走专线，普通业务走 SD-WAN 宽带，专线断了，自动切到宽带备份。",
             "对比篇到这里结束。我们比较了厂商命令、链路状态协议、冗余方案、路由协议和 VPN，核心只有一句话：没有最好的技术，只有最合适的场景。",
             "感谢收看。网络从入门到精通，四十四集，我们下次再见。"]

    def b0(self):
        self.table("选型表", ["场景", "推荐"], [["分支少 · 预算紧", "IPsec / GRE over IPsec + 宽带"], ["关键业务 · 稳定时延", "MPLS VPN 专线"], ["分支多 · 业务上云", "SD-WAN"],
                                          ["员工远程接入", "SSL VPN / 零信任"]], (0, 0.5), AMBER, 22, [4.4, 5.6], rt=1.4, rowh=0.58)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"H": ("router", "总部", (-4.6, 0.6), AMBER, 0.8), "B": ("router", "分支", (2.6, 0.6), TEAL, 0.8)}, rt=0.4)
        a = Line(P(-4.0, 1.0), P(2.0, 1.0), color=PURPLEC, stroke_width=5)
        b = Line(P(-4.0, 0.2), P(2.0, 0.2), color=TEAL, stroke_width=5)
        self.run(Create(a), Create(b), FadeIn(T("专线 · 核心业务", 18, PURPLEC, True).move_to(P(-1.0, 1.3))), FadeIn(T("SD-WAN 宽带 · 普通业务 + 备份", 18, TEAL, True).move_to(P(-1.0, -0.1))), rt=0.7)
        self.run(a.animate.set_stroke(REDC, opacity=0.4), rt=0.4)
        self.go([P(-4.0, 0.2), P(2.0, 0.2)], GREENC, rt=0.8, text="自动切换", s=1.0)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        g = VGroup(*[tag(t, c, 24) for t, c in [("40 华为 vs 思科", REDC), ("41 OSPF vs IS-IS", AMBER), ("42 冗余方案", PURPLEC), ("43 路由协议选型", TEAL), ("44 VPN 方案", GREENC)]]).arrange(RIGHT, buff=0.25).move_to(P(0, 1.6))
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.15), rt=1.0)
        self.big("没有最好的技术 · 只有最合适的场景", AMBER, 46, (0, 0.0))
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.big("网络从入门到精通", WHITEC, 76, (0, 1.0))
        self.say("全 44 集 · 感谢收看", (0, -0.3), AMBER, 34, True)
        self.hold()


CHAPTERS = [E44C0, E44C1, E44C2, E44C3, E44C4]
