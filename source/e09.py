from kit import *

EPN = 9


def vrrp_topo(self, labels=True):
    self.build({"I": ("cloud", "Internet", (0, 2.4), None, 0.8),
                "R1": ("router", "R1 · 192.168.1.1", (-2.6, 0.8)), "R2": ("router", "R2 · 192.168.1.2", (2.6, 0.8)),
                "S": ("switch", None, (0, -0.8), None, 0.9),
                "A": ("pc", None, (-3.0, -2.1), None, 0.6), "B": ("pc", None, (0, -2.1), None, 0.6), "C": ("pc", None, (3.0, -2.1), None, 0.6)},
               [("I", "R1"), ("I", "R2"), ("R1", "S"), ("R2", "S"), ("S", "A"), ("S", "B"), ("S", "C")], rt=1.1)


class E09C0(Ep):
    CID, EP, HOOK = "e09c0", EPN, True
    TITLE, SHORT = "VRRP 与负载均衡", "VRRP 与负载均衡"
    BEATS = ["所有电脑的网关，都指向同一台路由器。这台路由器一旦宕机，整个部门就断网了。",
             "加一台备用网关？可电脑上只能填一个网关地址，怎么办？",
             "这一集：VRRP 网关冗余，以及链路聚合、等价路由和服务器负载均衡。"]

    def b0(self):
        self.build({"I": ("cloud", "Internet", (0, 2.3), None, 0.8), "R": ("router", "网关 192.168.1.1", (0, 0.7)), "S": ("switch", None, (0, -0.7), None, 0.9),
                    "A": ("pc", None, (-3, -2.0), None, 0.6), "B": ("pc", None, (0, -2.0), None, 0.6), "C": ("pc", None, (3, -2.0), None, 0.6)},
                   [("I", "R"), ("R", "S"), ("S", "A"), ("S", "B"), ("S", "C")], rt=1.0)
        self.go_many([["A", "S", "R", "I"], ["C", "S", "R", "I"]], TEAL, rt=1.2)
        self.run(Create(Cross(self.N["R"], stroke_color=REDC, stroke_width=8)), self.N["R"].animate.set_opacity(0.4), rt=0.5)
        self.say("全部断网", (3.6, 0.7), REDC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        t = tag("默认网关：192.168.1.1", TEAL, 30).move_to(P(0, 1.2))
        self.run(FadeIn(t), rt=0.5)
        self.say("只能填一个", (0, 0.2), AMBER, 30, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("VRRP", "网关冗余", TEAL), ("Eth-Trunk", "链路聚合", AMBER), ("ECMP", "等价多路径", PURPLEC), ("SLB", "服务器负载均衡", GREENC)],
                   y=0.5, rt=1.4, head_size=32, body_size=22)
        self.hold()


class E09C1(Ep):
    CID, EP, TITLE = "e09c1", EPN, "第一节 · VRRP 基本原理"
    BEATS = ["VRRP，虚拟路由冗余协议，把两台路由器组成一个虚拟路由器，用 VRID 来标识。",
             "虚拟路由器有一个虚拟 IP，电脑的网关就指向它；还有一个虚拟 MAC，格式是 0000-5E00-01，后面跟上 VRID。",
             "两台设备里，一台是 Master，真正转发流量，并响应网关的 ARP 请求；另一台是 Backup，随时待命。",
             "Master 每秒向组播地址 224.0.0.18 发送通告。Backup 三秒多收不到，就认为 Master 故障，自己接替。",
             "切换之后，虚拟 IP 和虚拟 MAC 都不变，电脑完全感觉不到网关换了设备。"]

    def b0(self):
        vrrp_topo(self)
        box = DashedVMobject(RoundedRectangle(corner_radius=0.3, width=8.0, height=1.5).move_to(P(0, 0.75)).set_stroke(TEAL, 3), num_dashes=60)
        self.run(Create(box), FadeIn(tag("虚拟路由器 · VRID 1", TEAL, 22).move_to(P(0, 0.85))), rt=0.8)
        self.hold()

    def b1(self):
        info = VGroup(tag("虚拟 IP  192.168.1.254", AMBER, 22).move_to(P(-4.2, 2.4)), tag("虚拟 MAC  0000-5E00-0101", PURPLEC, 22).move_to(P(4.2, 2.4)))
        self.run(FadeIn(info, shift=UP * 0.2), rt=0.6)
        self.mark("B", "网关 → 192.168.1.254", AMBER, RIGHT, 18, buff=0.2)
        self.hold()

    def b2(self):
        self.mark("R1", "Master", GREENC, UP, 22, buff=0.05)
        self.mark("R2", "Backup", GREYC, UP, 22, buff=0.05)
        self.go(["A", "S", "R1"], TEAL, rt=0.7, text="ARP 谁是 .254?", s=0.8)
        self.go(["R1", "S", "A"], GREENC, rt=0.7, text="虚拟 MAC", s=0.8)
        self.go(["C", "S", "R1", "I"], TEAL, rt=1.0)
        self.hold()

    def b3(self):
        for _ in range(2):
            self.go(["R1", "S", "R2"], GREENC, rt=0.6, text="通告 · 1s", s=0.75)
        self.run(Create(Cross(self.N["R1"], stroke_color=REDC, stroke_width=8)), self.N["R1"].animate.set_opacity(0.35), rt=0.4)
        self.say("≈3 秒多无通告 → 接管", (3.0, -0.2), AMBER, 22, True)
        self.run(Transform(self.M["R2Backup"], tag("Master", GREENC, 22).move_to(self.M["R2Backup"])), self.N["R2"][0].animate.set_stroke(GREENC, 5), rt=0.5)
        self.hold()

    def b4(self):
        self.go(["A", "S", "R2", "I"], GREENC, rt=1.1)
        self.go(["C", "S", "R2", "I"], GREENC, rt=1.0)
        self.say("虚拟 IP / MAC 不变 · 终端无感", (0, 3.0), GREENC, 24, True)
        self.hold()


class E09C2(Ep):
    CID, EP, TITLE = "e09c2", EPN, "第二节 · 优先级、抢占与联动"
    BEATS = ["谁当 Master，看优先级。默认是 100，可配置范围 1 到 254，越大越优先；相同的话，比接口 IP，大的优先。",
             "在抢占模式下，原 Master 恢复后，如果优先级更高，就会重新夺回 Master。华为默认开启抢占，通常还会配一个抢占延时，等链路稳定后再切回。",
             "还有一个常见问题：Master 的下行正常，但上行链路断了，流量到了 Master 也出不去。",
             "解决办法是联动上行接口：上行一断，Master 的优先级自动降低，比如降 30，Backup 就成为新的 Master。",
             "思科还有一个私有协议叫 HSRP，原理类似，但默认不抢占。"]

    def b0(self):
        self.table(None, ["设备", "优先级", "接口 IP", "角色"], [["R1", "120", "192.168.1.1", "Master"], ["R2", "100（默认）", "192.168.1.2", "Backup"]],
                   (0, 1.1), TEAL, 24, [1.6, 2.4, 2.8, 1.8], rt=1.0, rowh=0.6)
        self.say("范围 1–254 · 越大越优 · 相同比接口 IP", (0, -0.6), WHITEC, 26, True)
        self.say("255 保留给 IP 地址拥有者", (0, -1.4), GREYC, 22)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        vrrp_topo(self)
        m1 = tag("R1 · 120 · 故障中", REDC, 20).next_to(self.N["R1"], UP, buff=0.05)
        m2 = tag("R2 · Master", GREENC, 20).next_to(self.N["R2"], UP, buff=0.05)
        self.add(m1, m2)
        self.N["R1"].set_opacity(0.35)
        self.run(self.N["R1"].animate.set_opacity(1), Transform(m1, tag("R1 · 120 · 恢复", AMBER, 20).move_to(m1)), rt=0.6)
        self.say("抢占延时 · 等待稳定", (-4.9, -0.3), AMBER, 22, True)
        self.run(Transform(m1, tag("R1 · Master", GREENC, 20).move_to(m1)), Transform(m2, tag("R2 · Backup", GREYC, 20).move_to(m2)), rt=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        vrrp_topo(self)
        self.add(tag("Master", GREENC, 20).next_to(self.N["R1"], UP, buff=0.05))
        self.cross("I", "R1", rt=0.4)
        pk = packet(TEAL, 0.9).move_to(self.c("A"))
        self.add(pk)
        self.run(MoveAlongPath(pk, poly(self.c("A"), self.c("S"), self.c("R1"))), rt=0.9)
        self.run(Wiggle(pk), rt=0.5)
        self.say("黑洞：进得来，出不去", (-3.4, -0.2), REDC, 24, True)
        self.hold()

    def b3(self):
        self.say("track 上行接口 · reduced 30", (0, 3.0), AMBER, 24, True)
        self.mark("R1", "120 − 30 = 90", AMBER, LEFT, 20, buff=0.15)
        self.run(FadeIn(tag("100 → 新 Master", GREENC, 20).next_to(self.N["R2"], RIGHT, buff=0.15)), self.N["R2"][0].animate.set_stroke(GREENC, 5), rt=0.6)
        self.go(["A", "S", "R2", "I"], GREENC, rt=1.1)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.table(None, ["", "VRRP", "HSRP"], [["标准", "公有 RFC", "思科私有"], ["组播地址", "224.0.0.18", "224.0.0.2（v1）"], ["默认抢占", "开启", "关闭"], ["角色", "Master / Backup", "Active / Standby"]],
                   (0, 0.6), PURPLEC, 24, [2.4, 3.0, 3.2], rt=1.2, rowh=0.55)
        self.hold()


class E09C3(Ep):
    CID, EP, TITLE = "e09c3", EPN, "第三节 · VRRP 负载分担"
    BEATS = ["只有一个 VRRP 组时，Backup 一直闲着。",
             "可以建两个组：VLAN 10 的网关组，让 SW1 当 Master；VLAN 20 的网关组，让 SW2 当 Master。两台设备同时干活，又互为备份。",
             "关键一点：VRRP 的 Master，要和 MSTP 对应实例的根桥，放在同一台设备上。",
             "否则二层流量会先绕到根桥，再绕回网关，白白走了冤枉路。"]

    def topo(self):
        self.build({"I": ("cloud", "出口", (0, 2.5), None, 0.7), "S1": ("l3", "SW1", (-3.0, 1.0)), "S2": ("l3", "SW2", (3.0, 1.0)),
                    "S3": ("switch", "接入", (0, -0.7), None, 0.9),
                    "A": ("pc", "VLAN 10", (-2.0, -2.1), TEAL, 0.65), "B": ("pc", "VLAN 20", (2.0, -2.1), AMBER, 0.65)},
                   [("I", "S1"), ("I", "S2"), ("S1", "S2"), ("S1", "S3"), ("S2", "S3"), ("S3", "A", TEAL), ("S3", "B", AMBER)], rt=1.0)

    def b0(self):
        self.topo()
        self.add(tag("Master", GREENC, 18).next_to(self.N["S1"], LEFT, buff=0.15), tag("Backup · 闲置", GREYC, 18).next_to(self.N["S2"], RIGHT, buff=0.15))
        self.go_many([["A", "S3", "S1", "I"], ["B", "S3", "S1", "I"]], TEAL, rt=1.4, lag=0.2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.topo()
        self.add(tag("VRRP 1 Master · VLAN 10", TEAL, 18).move_to(P(-4.4, 0.05)), tag("VRRP 2 Master · VLAN 20", AMBER, 18).move_to(P(4.4, 0.05)))
        for _ in range(2):
            pa, pb = packet(TEAL, 0.85).move_to(self.c("A")), packet(AMBER, 0.85).move_to(self.c("B"))
            self.add(pa, pb)
            self.run(MoveAlongPath(pa, poly(self.c("A"), self.c("S3"), self.c("S1"), self.c("I"))),
                     MoveAlongPath(pb, poly(self.c("B"), self.c("S3"), self.c("S2"), self.c("I"))), rt=1.3)
            self.remove(pa, pb)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["", "VLAN 10", "VLAN 20"], [["VRRP Master", "SW1", "SW2"], ["MSTP 实例根桥", "SW1", "SW2"]], (0, 1.0), GREENC, 26, [3.0, 2.0, 2.0], rt=0.9, rowh=0.6)
        self.say("两者必须对齐", (0, -0.8), GREENC, 32, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.topo()
        self.add(tag("VLAN 10 根桥 = SW2 ✗", REDC, 18).next_to(self.N["S2"], RIGHT, buff=0.1), tag("VLAN 10 Master = SW1", TEAL, 18).next_to(self.N["S1"], LEFT, buff=0.1))
        self.run(self.e("S1", "S3").animate.set_stroke(GREYC, 2, opacity=0.3), rt=0.3)
        self.go(["A", "S3", "S2", "S1", "I"], REDC, rt=1.8)
        self.say("绕路：接入 → SW2 → SW1", (0, -0.0), REDC, 24, True)
        self.hold()


class E09C4(Ep):
    CID, EP, TITLE = "e09c4", EPN, "第四节 · 负载均衡"
    BEATS = ["负载均衡不只在网关。链路层面，可以把多条物理链路捆绑成一条逻辑链路，华为叫 Eth-Trunk，思科叫 EtherChannel。",
             "推荐用 LACP 协议自动协商。成员链路要速率、双工一致；流量按源、目的地址做哈希，同一条流固定走一条链路，避免乱序。",
             "路由层面，到同一目的地如果有多条开销相等的路径，路由器会同时使用它们，这叫等价多路径 ECMP。",
             "到了服务器层面，负载均衡设备对外提供一个虚拟服务地址，再把请求分给后端多台服务器。",
             "常见算法有轮询、加权轮询、最少连接和源地址哈希，再配合健康检查，自动剔除故障的服务器。",
             "小结：VRRP 保网关不断，Eth-Trunk 加带宽，ECMP 分路径，SLB 分服务器。",
             "下一集：私网怎么上互联网？NAT 与 ISP 出口。"]

    def b0(self):
        self.build({"A": ("switch", "SW1", (-3.6, 0.6), None, 1.2), "B": ("switch", "SW2", (3.6, 0.6), None, 1.2)}, rt=0.5)
        ls = VGroup(*[Line(self.c("A") + UP * d, self.c("B") + UP * d, color=AMBER, stroke_width=4).set_z_index(-1) for d in (-0.22, 0, 0.22)])
        self.run(LaggedStart(*[Create(l) for l in ls], lag_ratio=0.2), rt=0.7)
        el = Ellipse(width=1.0, height=1.0, color=WHITEC).move_to(P(0, 0.6))
        self.run(Create(el), FadeIn(tag("Eth-Trunk / EtherChannel · 3 × 1G = 3G", AMBER, 22).move_to(P(0, 1.8))), rt=0.6)
        self.M["ls"] = ls
        self.hold()

    def b1(self):
        ls = self.M["ls"]
        for k, col in enumerate([TEAL, PURPLEC, GREENC, TEAL]):
            l = ls[[0, 1, 2, 0][k]]
            pk = packet(col, 0.75, f"流 {['A', 'B', 'C', 'A'][k]}").move_to(l.get_start())
            self.add(pk)
            self.run(pk.animate.move_to(l.get_end()), rt=0.55)
            self.remove(pk)
        self.say("按流哈希 · 同一流同一链路 · 不乱序", (0, -0.8), WHITEC, 24, True)
        self.say("LACP（802.3ad）· 成员速率 / 双工一致", (0, -1.5), GREYC, 22)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.build({"A": ("router", "R1", (-5, 0.4)), "B": ("router", "R2", (0, 1.8)), "C": ("router", "R3", (0, -1.0)), "D": ("router", "R4", (5, 0.4))},
                   [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D")], rt=0.8)
        for a, b in [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D")]:
            self.add(T("10", 22, GREYC).move_to(self.ppos(a, b, 0.5, 0.3)))
        self.go_many([["A", "B", "D"], ["A", "C", "D"]], GREENC, rt=1.4, lag=0.2)
        self.say("开销都是 20 → 两条都用", (0, -2.2), GREENC, 24, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        nodes = {"U": ("pc", "用户", (-5.4, 0.4)), "L": ("server", "负载均衡 VIP 1.1.1.10", (-1.6, 0.4), AMBER)}
        for k in range(3):
            nodes[f"s{k}"] = ("server", f"服务器 {k + 1}", (3.6, 2.0 - k * 1.6), None, 0.8)
        self.build(nodes, [("U", "L")] + [("L", f"s{k}") for k in range(3)], rt=1.0)
        for k in range(3):
            self.go(["U", "L", f"s{k}"], [TEAL, PURPLEC, GREENC][k], rt=0.7, s=0.8)
        self.hold()

    def b4(self):
        self.table(None, ["算法", "思路"], [["轮询", "依次分配"], ["加权轮询", "性能强的多分"], ["最少连接", "谁最闲给谁"], ["源地址哈希", "同一用户固定一台"]],
                   (-2.4, -1.6), AMBER, 18, [1.8, 2.6], rt=0.9, rowh=0.33)
        self.run(Create(Cross(self.N["s1"], stroke_color=REDC, stroke_width=6)), FadeIn(tag("健康检查失败 → 剔除", REDC, 18).next_to(self.N["s1"], RIGHT, buff=0.1)), rt=0.6)
        self.hold()

    def b5(self):
        self.wipe(0.3)
        self.cards([("VRRP", ["网关不断"], TEAL), ("Eth-Trunk", ["加带宽 · 链路冗余"], AMBER), ("ECMP", ["多路径分担"], PURPLEC), ("SLB", ["分服务器 · 健康检查"], GREENC)],
                   y=0.3, rt=1.4, head_size=30, body_size=22)
        self.hold()

    def b6(self):
        self.wipe(0.3)
        self.say("下一集", (0, 1.8), GREYC, 30)
        self.big("NAT 与 ISP 出口", WHITEC, 66, (0, 0.5))
        self.hold()


CHAPTERS = [E09C0, E09C1, E09C2, E09C3, E09C4]
