from kit import *

EPN = 20


def trio(self, sw_label="接入交换机", y=0.6):
    self.build({"U": ("pc", "终端 · 客户端", (-4.8, y)), "S": ("switch", sw_label, (0, y)), "R": ("server", "RADIUS 服务器", (4.8, y), PURPLEC)},
               [("U", "S"), ("S", "R")], rt=0.7)


class E20C0(Ep):
    CID, EP, HOOK = "e20c0", EPN, True
    TITLE, SHORT = "802.1X 与 AAA", "802.1X 与 AAA"
    BEATS = ["公司墙上的网口，随便插上一台电脑就能上网，这安全吗？",
             "有线网口、无线 SSID，谁都能接进来。我们需要知道：接进来的是谁，能访问什么，做了什么。",
             "这一集：AAA 框架与 RADIUS，802.1X，MAC 认证与 Portal 认证，以及 NAC 准入控制。"]

    def b0(self):
        self.build({"X": ("pc", "陌生电脑", (-4.2, 0.4), REDC), "S": ("switch", "接入交换机", (0, 0.4)), "N": ("cloud", "内网", (4.2, 0.4), TEAL, 0.9)},
                   [("X", "S", REDC), ("S", "N")], rt=0.7)
        self.go(["X", "S", "N"], REDC, rt=1.2, text="直接访问", s=0.85)
        self.say("？", (0, 1.8), REDC, 60, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("你是谁", "认证", TEAL), ("能做什么", "授权", AMBER), ("做了什么", "计费 / 审计", PURPLEC)], y=0.5, rt=1.2, head_size=34, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("AAA", "RADIUS", TEAL), ("802.1X", "端口认证", AMBER), ("MAC / Portal", "哑终端 · 访客", PURPLEC), ("NAC", "准入控制", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E20C1(Ep):
    CID, EP, TITLE = "e20c1", EPN, "第一节 · AAA 与 RADIUS"
    BEATS = ["AAA 是三件事：认证 Authentication，你是谁；授权 Authorization，你能做什么；计费 Accounting，你做了什么。",
             "账号存在设备本地，叫本地认证，适合少量管理员。用户一多，就交给专门的 AAA 服务器统一管理。",
             "最常用的协议是 RADIUS：网络设备作为客户端，把用户名和密码转给 RADIUS 服务器。认证用 UDP 1812，计费用 1813。",
             "服务器回复接受或拒绝。接受时还能顺便下发授权，比如把用户放进哪个 VLAN，套用哪条 ACL。",
             "管理员登录网络设备，常用另一个协议 HWTACACS，或者思科的 TACACS+，它能对每一条命令单独授权和审计。"]

    def b0(self):
        self.cards([("Authentication", ["认证", "你是谁？"], TEAL), ("Authorization", ["授权", "你能做什么？"], AMBER), ("Accounting", ["计费", "你做了什么？"], PURPLEC)],
                   y=0.5, rt=1.3, head_size=28, body_size=24)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.say("本地认证", (-3.6, 2.2), TEAL, 26, True)
        self.build({"D": ("router", "设备内置账号表", (-3.6, 0.6), AMBER, 1.1)}, rt=0.4)
        self.say("集中认证", (3.6, 2.2), PURPLEC, 26, True)
        self.build({f"d{k}": ("switch", None, (1.8 + k * 1.8, 1.0), BLUEC, 0.6) for k in range(3)} | {"A": ("server", "AAA 服务器", (3.6, -0.8), PURPLEC)},
                   [(f"d{k}", "A", PURPLEC) for k in range(3)], rt=0.7)
        self.say("少量管理员", (-3.6, -1.0), GREYC, 22)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        trio(self, "RADIUS 客户端")
        self.go(["U", "S"], TEAL, rt=0.6, text="账号 / 密码", s=0.85)
        self.go(["S", "R"], PURPLEC, rt=0.7, text="Access-Request", s=0.95)
        self.say("认证 UDP 1812 · 计费 UDP 1813", (2.4, -1.0), PURPLEC, 24, True)
        self.hold()

    def b3(self):
        self.go(["R", "S"], GREENC, rt=0.7, text="Access-Accept", s=0.95)
        self.mark("S", "VLAN 10 · ACL 3001", GREENC, UP, 20)
        self.say("Access-Reject → 拒绝接入", (2.4, -1.7), REDC, 22, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.build({"M": ("pc", "管理员", (-4.8, 0.6), AMBER), "S": ("router", "核心设备", (0, 0.6)), "T": ("server", "HWTACACS / TACACS+", (4.8, 0.6), PURPLEC)},
                   [("M", "S"), ("S", "T")], rt=0.6)
        cmds = [("display ...", GREENC, "允许"), ("undo interface ...", REDC, "拒绝")]
        for k, (c, col, r) in enumerate(cmds):
            self.go(["S", "T"], col, rt=0.5, text="命令授权", s=0.85)
            self.say(f"{c}  →  {r}", (0, -0.9 - k * 0.6), col, 22, True)
        self.hold()


class E20C2(Ep):
    CID, EP, TITLE = "e20c2", EPN, "第二节 · 802.1X"
    BEATS = ["802.1X 是基于端口的接入控制，有三个角色：终端上的客户端，作为认证者的接入交换机或 AP，以及后端的认证服务器。",
             "认证通过之前，端口处于未授权状态：除了认证用的 EAPoL 报文，什么流量都不放行。",
             "流程是这样：终端发起认证，交换机索要身份；终端回复用户名，交换机把 EAP 报文装进 RADIUS，转给服务器。",
             "双方完成挑战与校验，服务器回复成功，交换机把端口切换成授权状态，用户这才能上网，还可以按身份下发 VLAN。",
             "EAP 有多种方式：PEAP 用账号密码，外面套一层 TLS 保护；EAP-TLS 双方都用证书，安全性最高。无线的 WPA2、WPA3 企业版，用的就是 802.1X。"]

    def b0(self):
        trio(self, "认证者 · 交换机 / AP")
        self.mark("U", "Supplicant", TEAL, UP, 20)
        self.mark("S", "Authenticator", AMBER, UP, 20)
        self.mark("R", "Authentication Server", PURPLEC, UP, 20)
        self.hold()

    def b1(self):
        lock = VGroup(RoundedRectangle(corner_radius=0.05, width=0.42, height=0.34).set_fill(REDC, 1).set_stroke(width=0),
                      Arc(radius=0.15, start_angle=0, angle=PI, color=REDC, stroke_width=6).shift(UP * 0.24)).move_to(self.ppos("U", "S", 0.75, 0))
        self.run(FadeIn(lock, scale=1.5), rt=0.4)
        self.go(["U", lock.get_center() + LEFT * 0.4], GREYC, rt=0.6, text="业务", s=0.8)
        self.run(FadeIn(Cross(scale_factor=0.2, stroke_color=REDC).move_to(lock.get_center() + LEFT * 0.7)), rt=0.3)
        self.go(["U", "S"], AMBER, rt=0.8, text="EAPoL", s=0.85)
        self.say("未授权端口：只放行 EAPoL", (0, -1.3), REDC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        trio(self, "交换机", y=1.9)
        rows = [("U", "S", "① EAPoL-Start", TEAL), ("S", "U", "② 请问你是谁？", AMBER), ("U", "S", "③ 我是 zhang3", TEAL), ("S", "R", "④ RADIUS [ EAP ]", PURPLEC)]
        for k, (a, b, t, col) in enumerate(rows):
            y = 0.9 - k * 0.55
            xa, xb = self.c(a)[0], self.c(b)[0]
            ar = Arrow(P(xa + (0.6 if xb > xa else -0.6), y), P(xb - (0.6 if xb > xa else -0.6), y), color=col, buff=0, stroke_width=4)
            self.run(GrowArrow(ar), FadeIn(T(t, 18, col, True).next_to(ar, UP, buff=0.02)), rt=0.5)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        trio(self)
        self.go(["R", "S"], GREENC, rt=0.7, text="Success · VLAN 10", s=1.0)
        lock = VGroup(RoundedRectangle(corner_radius=0.05, width=0.42, height=0.34).set_fill(GREENC, 1).set_stroke(width=0),
                      Arc(radius=0.15, start_angle=PI * 0.15, angle=PI * 0.85, color=GREENC, stroke_width=6).shift(UP * 0.24 + LEFT * 0.04)).move_to(self.ppos("U", "S", 0.75, 0))
        self.run(FadeIn(lock, scale=1.5), self.e("U", "S").animate.set_stroke(GREENC, 5), rt=0.5)
        self.go(["U", "S", "R"], GREENC, rt=1.0, text="上网", s=0.8)
        self.say("端口 → 授权状态", (0, -1.3), GREENC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.cards([("PEAP", ["账号 + 密码", "外层 TLS 保护", "部署简单"], TEAL), ("EAP-TLS", ["双向证书", "安全性最高", "需要证书体系"], GREENC),
                    ("WPA2/3 企业版", ["无线 + 802.1X", "每人独立账号"], AMBER)], y=0.5, rt=1.4, body_size=22, head_size=30)
        self.hold()


class E20C3(Ep):
    CID, EP, TITLE = "e20c3", EPN, "第三节 · MAC 认证与 Portal 认证"
    BEATS = ["打印机、摄像头这类哑终端，装不了 802.1X 客户端，就用 MAC 认证：交换机把终端的 MAC 地址当作用户名，送去服务器核对。",
             "MAC 地址很容易伪造，所以 MAC 认证安全性较低，通常要配合专门的 VLAN 和 ACL，限制它能访问的范围。",
             "访客上网常用 Portal 认证：终端先拿到地址，第一次打开网页时，被重定向到认证页面，输入账号或手机验证码后才放行。",
             "Portal 不用装客户端，体验好；但它工作在三层，认证之前终端其实已经接入了网络。",
             "对比一下：802.1X 安全性最高，适合员工；MAC 认证用于哑终端；Portal 适合访客。"]

    def b0(self):
        self.build({"C": ("pc", "网络摄像头", (-4.8, 0.6), AMBER), "S": ("switch", "接入交换机", (0, 0.6)), "R": ("server", "RADIUS", (4.8, 0.6), PURPLEC)},
                   [("C", "S"), ("S", "R")], rt=0.6)
        self.go(["C", "S"], AMBER, rt=0.6, text="首个报文", s=0.85)
        self.go(["S", "R"], PURPLEC, rt=0.8, text="用户名 = 00e0-fc12-3456", s=1.4)
        self.go(["R", "S"], GREENC, rt=0.6, text="在白名单 ✓", s=1.0)
        self.hold()

    def b1(self):
        self.build({"X": ("pc", "伪造同一 MAC", (-4.8, -1.2), REDC, 0.8)}, [("X", "S", REDC)], rt=0.5)
        self.mark("S", "哑终端 VLAN · 只能访问录像服务器", AMBER, UP, 20)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"G": ("pc", "访客手机", (-4.8, 0.6), GREENC), "S": ("switch", "接入设备", (-1.2, 0.6)), "P": ("server", "Portal 服务器", (2.4, 1.6), AMBER, 0.85),
                    "I": ("cloud", "Internet", (4.8, 0.0), None, 0.8)}, [("G", "S"), ("S", "P"), ("S", "I")], rt=0.7)
        self.go(["G", "S"], TEAL, rt=0.5, text="打开网页", s=0.85)
        self.go(["S", "P"], AMBER, rt=0.6, text="重定向", s=0.8)
        page = VGroup(RoundedRectangle(corner_radius=0.1, width=2.4, height=1.4).set_fill(PANEL, 1).set_stroke(AMBER, 2),
                      T("访客认证", 20, AMBER, True).shift(UP * 0.4), RoundedRectangle(corner_radius=0.05, width=1.8, height=0.28).set_stroke(GREYC, 1).shift(UP * 0.0),
                      T("获取验证码", 16, GREYC).shift(UP * 0.0), RoundedRectangle(corner_radius=0.05, width=1.0, height=0.3).set_fill(GREENC, 1).set_stroke(width=0).shift(DOWN * 0.42),
                      T("登录", 16, BG, True).shift(DOWN * 0.42)).move_to(P(-4.8, -1.3))
        self.run(FadeIn(page, shift=UP * 0.2), rt=0.5)
        self.go(["G", "S", "I"], GREENC, rt=0.8, text="放行", s=0.8)
        self.hold()

    def b3(self):
        self.say("无需客户端 ✓", (1.8, -0.9), GREENC, 24, True)
        self.say("三层认证：认证前已获得 IP", (1.8, -1.6), AMBER, 22, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.table(None, ["方式", "安全性", "客户端", "典型对象"],
                   [["802.1X", "★★★", "需要", "员工电脑"], ["MAC 认证", "★", "不需要", "打印机 / 摄像头"], ["Portal", "★★", "浏览器", "访客"]],
                   (0, 0.6), TEAL, 24, [2.6, 2.0, 2.2, 3.4], rt=1.2, rowh=0.62)
        self.hold()


class E20C4(Ep):
    CID, EP, TITLE = "e20c4", EPN, "第四节 · NAC 准入与小结"
    BEATS = ["把这几种认证组合起来，再加上终端的安全检查，就构成了网络准入控制，NAC。",
             "比如先检查终端：杀毒软件开没开、补丁打没打。不合规的放进隔离区，只能访问补丁服务器，修复之后再放行。",
             "园区网里，常把认证点放在接入或汇聚层，由控制器统一下发策略，按用户身份而不是 IP 地址来授权，华为叫它业务随行。",
             "小结：AAA 管认证授权计费，RADIUS 连接设备和服务器，802.1X 管端口，MAC 认证管哑终端，Portal 服务访客。",
             "下一集：DHCP、DNS 与 HTTPS，一次上网背后到底发生了什么。"]

    def b0(self):
        self.cards([("身份", ["802.1X / MAC / Portal"], TEAL), ("终端安全", ["杀毒 · 补丁 · 系统"], AMBER), ("策略", ["VLAN · ACL · 隔离"], PURPLEC)], y=0.9, rt=1.2, body_size=22)
        self.big("= NAC 网络准入控制", GREENC, 48, (0, -1.0))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.build({"U": ("pc", "未打补丁", (-5.0, 0.4), AMBER), "S": ("switch", "接入", (-2.0, 0.4)),
                    "Q": ("server", "补丁服务器", (2.0, 1.6), GREENC, 0.85), "N": ("cloud", "业务网", (4.6, -0.4), TEAL, 0.8)}, [("U", "S"), ("S", "Q"), ("S", "N")], rt=0.7)
        zone = RoundedRectangle(corner_radius=0.2, width=3.2, height=2.0).set_stroke(AMBER, 2).set_fill(AMBER, 0.06).move_to(P(-3.5, 0.6))
        self.run(Create(zone), FadeIn(T("隔离区", 20, AMBER, True).next_to(zone, UP, buff=0.08)), rt=0.5)
        self.go(["U", "S", "Q"], GREENC, rt=0.8, text="下载补丁", s=0.85)
        self.cross("S", "N")
        self.run(FadeOut(zone), self.N["U"][0].animate.set_stroke(GREENC), rt=0.5)
        self.run(self.e("S", "N").animate.set_stroke(GREENC, 4, opacity=1), rt=0.4)
        self.go(["U", "S", "N"], GREENC, rt=0.7, text="合规放行", s=0.85)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"C": ("server", None, (0, 2.0), GREENC, 0.9), "S1": ("switch", "汇聚", (-4.8, 1.0)), "S2": ("switch", "汇聚", (4.8, 1.0))},
                   [("C", "S1"), ("C", "S2")], rt=0.6)
        self.say("控制器 · 统一策略", (2.1, 2.3), GREENC, 22, True)
        self.table(None, ["身份", "可访问"], [["研发组", "代码库 · 测试环境"], ["财务组", "财务系统"], ["访客", "仅 Internet"]], (0, -0.1), PURPLEC, 20, [2.2, 3.6], rt=0.9, rowh=0.42)
        self.say("按身份授权 · 不看 IP 地址", (0, -1.7), AMBER, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("AAA", ["认证 · 授权 · 计费"], TEAL), ("RADIUS", ["1812 / 1813"], PURPLEC), ("802.1X", ["端口 · EAP"], AMBER), ("MAC", ["哑终端"], BLUEC), ("Portal", ["访客"], GREENC)],
                   y=0.3, rt=1.4, head_size=28, body_size=20, gap=0.25)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("DHCP · DNS · HTTPS", WHITEC, 64, (0, 0.5))
        self.hold()


CHAPTERS = [E20C0, E20C1, E20C2, E20C3, E20C4]
