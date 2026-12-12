from kit import *
from e32 import steps_bar

EPN = 34
TERM = dict(pos=(2.9, 0.45), w=7.8, rows=8)


def egress(self, rt=0.7, kind="router", label="出口 R1", far="网站", fk="server"):
    nodes = {"P": ("pc", "内网 PC", (-5.6, -0.9), TEAL, 0.6), "G": (kind, None, (-5.6, 1.0), AMBER if kind == "router" else REDC, 0.75),
             "I": ("cloud", "ISP", (-3.1, 1.0), GREYC, 0.7), "W": (fk, far, (-3.1, -0.9), PURPLEC, 0.6)}
    self.build(nodes, [("P", "G"), ("G", "I", AMBER, 4), ("I", "W")], rt=rt)
    self.add(T(label, 18, GREYC).next_to(self.N["G"], UP, buff=0.1))


class E34C0(Ep):
    CID, EP, HOOK = "e34c0", EPN, True
    TITLE, SHORT = "排错篇 · 出口与安全故障", "排错 · 出口与安全"
    BEATS = ["内网一切正常，可用户还是抱怨：上不了网、网页打不开、新系统访问不了。问题往往出在出口和安全设备上。",
             "这一集四个场景：NAT 不生效、能 ping 通却打不开网页、域名解析失败、安全策略误拦截。",
             "依旧四步走：现象、排查、根因、修复。"]

    def b0(self):
        egress(self)
        self.go(["P", "G"], GREENC, rt=0.5, text="内网 ✓", s=0.75)
        self.go(["G", "I"], REDC, rt=0.5, text="?", s=0.6)
        self.bul(["上不了网", "网页打不开", "新系统访问不了"], (2.6, 0.5), 28, REDC, rt=1.0, buff=0.45)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("NAT 不生效", "ACL 漏网段", AMBER), ("网页打不开", "MTU / MSS", PURPLEC), ("解析失败", "DNS", TEAL), ("策略误拦", "安全策略", REDC)], y=0.5, rt=1.3, head_size=30)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        g = VGroup(*[tag(n, c, 30) for n, c in [("现象", REDC), ("排查", AMBER), ("根因", PURPLEC), ("修复", GREENC)]]).arrange(RIGHT, buff=0.8).move_to(P(0, 0.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.1, color=GREYC) for k in range(3)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.2), rt=1.2)
        self.hold()


class E34C1(Ep):
    CID, EP, TITLE = "e34c1", EPN, "第一节 · 场景一：NAT 不生效"
    BEATS = ["现象：新扩容了一个网段 192.168.2.0，这个网段的电脑能 ping 通网关，却上不了互联网；老网段一切正常。",
             "排查：在出口上 display nat session all，只看到老网段的转换记录；再看 NAT 引用的 ACL 2000，只有一条规则，放行 192.168.1.0。",
             "根因：扩容时忘了更新 NAT 的 ACL，新网段的流量没被转换，私网地址直接发往运营商，回不来。",
             "修复：在 ACL 2000 里加上新网段。顺带检查一下出口的回程：内网新网段，出口路由器上有没有路由。"]

    def b0(self):
        steps_bar(self, 0)
        egress(self)
        self.go(["P", "G"], GREENC, rt=0.5, text=".2.x", s=0.7)
        self.go(["G", "I"], REDC, rt=0.5, text="?", s=0.6)
        self.say("新网段 192.168.2.0 上不了网", (2.8, 0.9), REDC, 26, True)
        self.say("老网段 192.168.1.0 正常", (2.8, 0.0), GREENC, 26, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        egress(self, 0.4)
        self.cli(["[R1]display nat session all", "  SrcAddr : 192.168.1.23 → 202.100.1.1", "  SrcAddr : 192.168.1.40 → 202.100.1.1", "[R1]display acl 2000",
                  "  rule 5 permit source 192.168.1.0 0.0.0.255"], title="R1", rt=1.4, **TERM)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        steps_bar(self, 2)
        pk = packet(TEAL, 1.0, "192.168.2.5").move_to(self.c("G"))
        self.add(pk)
        self.run(pk.animate.move_to(self.c("I")), rt=0.7)
        x = Cross(scale_factor=0.2, stroke_color=REDC).move_to(self.c("I"))
        self.run(FadeIn(x), rt=0.3)
        self.cli_add(["! 未匹配 ACL → 不转换 → 私网地址出公网"], rt=0.5)
        self.M["x"] = VGroup(x, pk)
        self.hold()

    def b3(self):
        steps_bar(self, 3)
        self.run(FadeOut(self.M["x"]), rt=0.2)
        self.cli_add(["[R1-acl-basic-2000]rule 10 permit", "    source 192.168.2.0 0.0.0.255", "  SrcAddr : 192.168.2.5 → 202.100.1.1 ✓"], rt=0.9)
        self.cli_hl(1)
        self.go(["P", "G", "I", "W"], GREENC, rt=1.0, s=0.7)
        self.hold()


class E34C2(Ep):
    CID, EP, TITLE = "e34c2", EPN, "第二节 · 场景二：能 ping 通，网页却打不开"
    BEATS = ["现象：出口换成了 PPPoE 拨号。之后 ping 网站一切正常，可很多网页一直转圈打不开，有的能打开一半。",
             "排查：带不分片标志、加大包长去 ping：1464 能通，1465 就提示需要分片。说明这条路径的 MTU 只有 1492，比以太网的 1500 小。",
             "根因：PPPoE 多了 8 字节头部，大报文超过 MTU 又不许分片，被直接丢弃；而 ping 用的小包不受影响。",
             "修复：在拨号接口上设置 MTU 1492，并把 TCP MSS 调整到 1452，让两端握手时就协商出更小的报文。"]

    def b0(self):
        steps_bar(self, 0)
        egress(self, label="出口 · PPPoE")
        self.go(["P", "G", "I", "W"], GREENC, rt=0.9, text="ping ✓", s=0.75)
        self.go(["P", "G", "I"], REDC, rt=0.8, text="网页 ✗", s=0.75)
        self.say("小包通 · 大包不通", (2.8, 0.5), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        egress(self, 0.4, label="出口 · PPPoE")
        self.cli(["PC>ping -f -l 1464 www.example.com", "  Reply ✓", "PC>ping -f -l 1465 www.example.com", "  需要拆分数据包，但是设置 DF", "! 1464 + 28 = 1492 → 路径 MTU"],
                 title="PC", rt=1.4, **TERM)
        self.cli_hl(2, color=REDC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        self.fields([("以太网 14", 2, GREYC), ("PPPoE 8", 1.2, REDC), ("IP 20", 2, TEAL), ("TCP 20", 2, BLUEC), ("数据 1460", 9, AMBER)], pos=(0, 1.2), size=18, unit=0.6)
        self.say("IP 包 1500 > 1492 · DF 不许分片 → 丢弃", (0, 0.1), REDC, 26, True)
        self.say("ping 是小包 → 不受影响", (0, -0.8), GREYC, 24)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps_bar(self, 3)
        egress(self, 0.4, label="出口 · PPPoE")
        self.cli(["[R1]interface Dialer 1", "[R1-Dialer1]mtu 1492", "[R1-Dialer1]tcp adjust-mss 1452"], title="R1", rt=1.0, **TERM)
        self.cli_hl(1)
        self.go(["P", "G", "I", "W"], GREENC, rt=1.0, text="网页 ✓", s=0.75)
        self.hold()


class E34C3(Ep):
    CID, EP, TITLE = "e34c3", EPN, "第三节 · 场景三：域名解析失败"
    BEATS = ["现象：用户说上不了网，可 ping 8.8.8.8 这类 IP 地址是通的，只是输入网址打不开。",
             "排查：nslookup 查询域名，提示 DNS 请求超时；ipconfig 一看，DHCP 下发的 DNS 服务器是一个早已下线的旧地址。",
             "根因：服务器迁移后，DHCP 地址池里的 DNS 没有同步修改。",
             "修复：更新地址池的 DNS 列表，让用户重新获取地址。记住口诀：IP 通、域名不通，先查 DNS。"]

    def b0(self):
        steps_bar(self, 0)
        egress(self)
        self.cli(["PC>ping 8.8.8.8", "  Reply ✓", "PC>ping www.example.com", "  Ping request could not find host"], title="PC", rt=1.1, **TERM)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b1(self):
        steps_bar(self, 1)
        self.cli_add(["PC>nslookup www.example.com", "  DNS request timed out", "PC>ipconfig /all", "  DNS Servers : 10.1.1.53   ← 已下线"], rt=1.2)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        steps_bar(self, 2)
        self.build({"D": ("server", "DHCP 地址池", (-4.0, 0.6), BLUEC), "O": ("server", "旧 DNS 10.1.1.53 · 已下线", (0.6, 1.6), REDC, 0.8),
                    "N": ("server", "新 DNS 10.1.2.53", (0.6, -0.6), GREENC, 0.8)}, [("D", "O", REDC), ("D", "N", GREYC)], rt=0.7)
        self.say("迁移后没同步", (4.4, 0.6), AMBER, 28, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        steps_bar(self, 3)
        egress(self, 0.4)
        self.cli(["[R1]ip pool vlan10", "[R1-ip-pool-vlan10]dns-list 10.1.2.53 223.5.5.5", "PC>ipconfig /renew", "PC>ping www.example.com", "  Reply ✓"], title="R1 / PC", rt=1.4, **TERM)
        self.cli_hl(4)
        self.say("IP 通 · 域名不通 → 先查 DNS", (2.9, -1.95), GREENC, 22, True)
        self.hold()


class E34C4(Ep):
    CID, EP, TITLE = "e34c4", EPN, "第四节 · 场景四：安全策略误拦截与小结"
    BEATS = ["现象：DMZ 里新上线一个系统，端口 8443，外部访问一直超时；同一台服务器上的 443 业务却正常。",
             "排查：防火墙上 display firewall session table 查不到 8443 的会话；再看安全策略的命中次数，放行 443 的规则在增长，新业务的流量全落在了最后的默认拒绝上。",
             "根因：上线时只开了服务器上的端口，忘了在防火墙上加安全策略。修复：增加一条规则，从 untrust 到 dmz，目的地址是这台服务器，服务 TCP 8443，动作 permit。",
             "小结：出口与安全排查四问：NAT 转换对吗？MTU 合适吗？DNS 能解析吗？安全策略放行了吗？",
             "下一集，排错篇最后一集：一次全网中断的案例复盘。"]

    def b0(self):
        steps_bar(self, 0)
        egress(self, kind="fw", label="防火墙", far="DMZ 10.3.3.10")
        self.go(["I", "G"], GREENC, rt=0.5, text="443 ✓", s=0.7)
        self.go(["I", "G"], REDC, rt=0.5, text="8443 ✗", s=0.8)
        self.say("新系统 8443 超时", (2.8, 0.5), REDC, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        steps_bar(self, 1)
        egress(self, 0.4, kind="fw", label="防火墙", far="DMZ 10.3.3.10")
        self.cli(["[FW]display firewall session table", "  https  VPN: public  ... --> 10.3.3.10:443", "  (没有 8443)", "[FW]display security-policy rule all",
                  "  allow_https     permit   hit 12086", "  default         deny     hit 527  ↑"], title="FW", rt=1.6, **TERM)
        self.cli_hl(1, color=REDC)
        self.hold()

    def b2(self):
        steps_bar(self, 3)
        self.cli_add(["[FW-policy-security]rule name allow_app8443", "  source-zone untrust · destination-zone dmz", "  destination-address 10.3.3.10 32",
                      "  service protocol tcp destination-port 8443", "  action permit"], rt=1.6)
        self.go(["I", "G", "W"], GREENC, rt=0.9, text="8443 ✓", s=0.8)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("NAT", ["ACL 含全部网段？"], AMBER), ("MTU", ["隧道 / 拨号 · MSS"], PURPLEC), ("DNS", ["IP 通域名不通"], TEAL), ("安全策略", ["命中计数 · 会话表"], REDC)],
                   y=0.4, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 排错篇最终回", (0, 1.8), GREYC, 30)
        self.big("案例复盘：一次全网中断", WHITEC, 60, (0, 0.5))
        self.hold()


CHAPTERS = [E34C0, E34C1, E34C2, E34C3, E34C4]
