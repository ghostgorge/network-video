from kit import *

EPN = 37


class E37C0(Ep):
    CID, EP, HOOK = "e37c0", EPN, True
    TITLE, SHORT = "备考篇 · 高频考点：交换与路由", "考点 · 交换与路由"
    BEATS = ["考前最需要的，是把散落在几十集里的知识点，压缩成能快速复习的考点。",
             "这一集是交换与路由的高频考点：每个考点一句话结论，再配一道典型题。",
             "内容分四块：交换与生成树、IP 与静态路由、OSPF 与 IS-IS、BGP 与路由策略。"]

    def b0(self):
        dots = VGroup(*[Dot(P(np.cos(k * 0.7) * (1.5 + k * 0.12), np.sin(k * 0.7) * (0.8 + k * 0.05) + 0.6), radius=0.07, color=[TEAL, AMBER, PURPLEC, GREENC][k % 4]) for k in range(24)])
        self.run(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.04), rt=0.9)
        self.run(dots.animate.arrange_in_grid(rows=3, cols=8, buff=0.35).move_to(P(0, 0.6)), rt=0.8)
        self.say("散落的知识点 → 考点卡", (0, -1.3), AMBER, 30, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("考点", ["一句话结论"], TEAL), ("典型题", ["当场检验"], AMBER)], y=0.5, w=4.6, rt=0.9, head_size=34, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("交换", "MAC · VLAN · STP", TEAL), ("IP 路由", "子网 · 优先级", AMBER), ("OSPF / IS-IS", "状态 · LSA", PURPLEC), ("BGP / 策略", "属性 · 选路", GREENC)], y=0.5, rt=1.3, head_size=28)
        self.hold()


class E37C1(Ep):
    CID, EP, TITLE = "e37c1", EPN, "第一节 · 交换与生成树"
    BEATS = ["考点一：交换机根据源 MAC 学习，根据目的 MAC 转发；未知单播、广播和组播，在 VLAN 内泛洪。",
             "考点二：Access 口发出的帧不带标签；Trunk 口发送时，如果帧属于 PVID 所在的 VLAN，就剥掉标签，其他 VLAN 带着标签发送。",
             "考点三：STP 选举三步：先选根桥，比桥 ID，优先级默认 32768，越小越优；再选根端口，比到根桥的路径开销；最后在每条链路上选指定端口。",
             "考点四：RSTP 新增了替代端口和备份端口，边缘端口不参与计算，收敛从几十秒缩短到秒级。"]

    def b0(self):
        self.kp("交换转发", ["学习：看源 MAC → 记录 MAC ↔ 端口", "转发：看目的 MAC → 查表转发", "未知单播 / 广播 / 组播 → VLAN 内泛洪"], TEAL)
        self.quiz("交换机收到目的 MAC 不在表中的帧，会怎么处理？", "在所属 VLAN 内，除入端口外全部泛洪")
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("Access 与 Trunk", ["Access：收 untag 打 PVID · 发出时剥离标签", "Trunk：发出帧 VLAN = PVID → 剥离标签", "Trunk：其他允许的 VLAN → 带标签发送"], AMBER)
        self.quiz("Trunk 口 PVID 为 1，发送 VLAN 10 的帧，带不带标签？", "带 VLAN 10 标签")
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("STP 选举三步", ["① 根桥：桥 ID 最小（优先级默认 32768 + MAC）", "② 根端口：非根桥上，到根桥路径开销最小的端口", "③ 指定端口：每条链路上，离根最近的一端"], PURPLEC)
        self.quiz("端口从侦听到转发，默认需要多久？", "两个转发延迟，15 + 15 = 30 秒")
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.kp("RSTP / MSTP", ["新增角色：替代端口 Alternate · 备份端口 Backup", "边缘端口：直接转发，不参与计算", "P/A 机制：秒级收敛 · MSTP：多实例负载分担"], GREENC)
        self.quiz("MSTP 中，哪些参数必须一致才属于同一个域？", "域名、修订级别、VLAN 与实例的映射")
        self.hold()


class E37C2(Ep):
    CID, EP, TITLE = "e37c2", EPN, "第二节 · IP 与静态路由"
    BEATS = ["考点一：子网划分口诀，掩码每借一位，子网数翻倍、主机数减半；可用主机数等于 2 的 n 次方减 2。",
             "考点二：选路三原则。最长掩码匹配优先；掩码一样，比优先级；优先级也一样，再比开销。华为的优先级：直连 0，OSPF 10，IS-IS 15，静态 60，RIP 100，OSPF 外部 150，BGP 255。",
             "考点三：思科叫管理距离，数值不同：直连 0，静态 1，eBGP 20，EIGRP 90，OSPF 110，IS-IS 115，RIP 120，iBGP 200。两家的数值别记混。",
             "考点四：浮动静态路由。给备份路由配一个更大的优先级数值，主路由失效时，它才会进入路由表。"]

    def b0(self):
        self.kp("子网划分", ["借 1 位：子网 ×2，主机 ÷2", "可用主机 = 2ⁿ − 2（n = 主机位）", "/24 → 254 · /25 → 126 · /26 → 62 · /30 → 2"], TEAL)
        self.quiz("192.168.1.0/26 有多少个可用地址？", "2⁶ − 2 = 62")
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table("华为路由优先级（越小越优）", ["来源", "直连", "OSPF", "IS-IS", "静态", "RIP", "OSPF 外部", "BGP"], [["优先级", "0", "10", "15", "60", "100", "150", "255"]],
                   (0, 1.2), AMBER, 22, [1.6, 1.1, 1.1, 1.1, 1.1, 1.1, 1.6, 1.1], rt=1.0, rowh=0.6)
        self.say("选路：① 最长掩码 → ② 优先级 → ③ 开销", (0, -0.3), WHITEC, 26, True)
        self.quiz("10.1.0.0/16 和 10.1.1.0/24 都能匹配 10.1.1.5，选哪条？", "/24，最长匹配优先", pos=(0, -1.5))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table("思科管理距离", ["来源", "直连", "静态", "eBGP", "EIGRP", "OSPF", "IS-IS", "RIP", "iBGP"], [["AD", "0", "1", "20", "90", "110", "115", "120", "200"]],
                   (0, 1.2), BLUEC, 22, [1.2, 1.0, 1.0, 1.1, 1.2, 1.1, 1.1, 1.0, 1.1], rt=1.0, rowh=0.6)
        self.say("华为 OSPF 10 · 思科 OSPF 110 —— 别记混", (0, -0.3), REDC, 26, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.kp("浮动静态路由", ["ip route-static 0.0.0.0 0 202.100.1.2            （主，优先级 60）", "ip route-static 0.0.0.0 0 203.0.113.2 preference 100   （备）",
                              "主路由失效 → 备份路由才进入路由表"], PURPLEC)
        self.quiz("两条默认路由，优先级 60 和 100，平时哪条生效？", "60 那条；它失效后 100 才生效")
        self.hold()


class E37C3(Ep):
    CID, EP, TITLE = "e37c3", EPN, "第三节 · OSPF 与 IS-IS"
    BEATS = ["OSPF 考点一：邻居状态从 Down、Init、2-Way，到 ExStart、Exchange、Loading，最后 Full。DR 和 BDR 只在广播和 NBMA 网络上选举，DROther 之间停在 2-Way。",
             "考点二：LSA 类型。1 类路由器，2 类网络，3 类网络汇总，4 类 ASBR 汇总，5 类外部，7 类 NSSA 外部。Stub 区域不收 5 类，Totally Stub 连 3 类也不收，只留一条默认路由。",
             "考点三：开销等于参考带宽除以接口带宽。华为默认参考带宽 100M，所以千兆和百兆接口的开销都是 1，现网通常要把参考带宽调大。",
             "IS-IS 考点：Level-1 只在区域内，Level-2 是骨干，Level-1-2 路由器给区域内下发默认路由；默认开销类型是 narrow，现网改成 wide；IS-IS 直接跑在数据链路层上，不依赖 IP。"]

    def b0(self):
        sts = ["Down", "Init", "2-Way", "ExStart", "Exchange", "Loading", "Full"]
        g = VGroup(*[tag(s, GREENC if s == "Full" else (AMBER if s == "2-Way" else TEAL), 22) for s in sts]).arrange(RIGHT, buff=0.32).move_to(P(0, 1.6))
        arr = VGroup(*[Arrow(g[k].get_right(), g[k + 1].get_left(), buff=0.04, color=GREYC, stroke_width=2, max_tip_length_to_length_ratio=0.35) for k in range(6)])
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.12), LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.12), rt=1.2)
        self.say("DR / BDR：只在广播、NBMA 网络选举 · DROther 之间停在 2-Way", (0, 0.5), WHITEC, 22, True)
        self.quiz("两台 DROther 之间，邻居最终是什么状态？", "2-Way（不建立完全邻接）", pos=(0, -0.9))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table("LSA 类型", ["类型", "1", "2", "3", "4", "5", "7"], [["名称", "Router", "Network", "Summary", "ASBR-Sum", "External", "NSSA"]],
                   (0, 1.4), PURPLEC, 21, [1.4, 1.3, 1.5, 1.6, 1.7, 1.6, 1.3], rt=1.0, rowh=0.55)
        self.cards([("Stub", ["拒绝 5 类"], TEAL), ("Totally Stub", ["拒绝 3 · 5 类", "只留默认路由"], AMBER), ("NSSA", ["引入外部 → 7 类"], GREENC)], y=-0.6, rt=1.0, head_size=24, body_size=19)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("OSPF 开销", ["cost = 参考带宽 / 接口带宽", "华为默认参考带宽 100 Mbps → 百兆、千兆都是 1", "bandwidth-reference 10000   （全网统一调大）"], AMBER)
        self.quiz("默认参考带宽下，千兆接口的 OSPF 开销是多少？", "1（100 / 1000 取 1）")
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.kp("IS-IS", ["Level-1：区域内 · Level-2：骨干 · Level-1-2：下发默认路由（ATT 位）", "默认 narrow 开销（最大 63）→ 现网改 wide", "直接封装在数据链路层，不依赖 IP，天然支持 IPv6"], GREENC)
        self.quiz("IS-IS 的 Level-1 路由器怎样去往其他区域？", "走 L1/2 路由器通过 ATT 位下发的默认路由")
        self.hold()


class E37C4(Ep):
    CID, EP, TITLE = "e37c4", EPN, "第四节 · BGP 与路由策略"
    BEATS = ["BGP 考点一：基于 TCP 179。状态机依次是 Idle、Connect、Active、OpenSent、OpenConfirm、Established。iBGP 有水平分割：从 iBGP 学到的路由，不再传给其他 iBGP 邻居，所以需要全互联、路由反射器或者联盟。",
             "考点二：选路顺序前几条：优先值，本地优先级，本地起源，AS_PATH 短，Origin 类型，MED 小，eBGP 优于 iBGP，到下一跳的 IGP 开销小。",
             "路由策略考点：ACL 和前缀列表只负责匹配，route-policy 负责匹配加动作。同一个节点里多条 if-match 是“与”，节点之间是“或”；最后默认隐含拒绝。",
             "小结：交换看 MAC 和生成树，路由看最长匹配和优先级，OSPF 看状态和 LSA，BGP 看属性和选路顺序。",
             "下一集备考篇：安全、VPN、QoS 与 IPv6 的高频考点。"]

    def b0(self):
        sts = ["Idle", "Connect", "Active", "OpenSent", "OpenConfirm", "Established"]
        g = VGroup(*[tag(s, GREENC if s == "Established" else TEAL, 21) for s in sts]).arrange(RIGHT, buff=0.3).move_to(P(0, 1.7))
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.12), rt=1.0)
        self.say("TCP 179 · iBGP 水平分割 → 全互联 / 路由反射器 / 联盟", (0, 0.7), WHITEC, 23, True)
        self.quiz("RR 收到一个客户端的路由，会反射给谁？", "其他客户端和非客户端（以及 eBGP 邻居）", pos=(0, -0.7))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        rows = [["1", "Preferred-Value", "大优"], ["2", "Local Preference", "大优"], ["3", "本地起源", "优先"], ["4", "AS_PATH", "短优"],
                ["5", "Origin", "IGP > EGP > Incomplete"], ["6", "MED", "小优"], ["7", "eBGP vs iBGP", "eBGP 优"], ["8", "IGP 开销", "小优"]]
        self.table("BGP 选路（前 8 条）", ["顺序", "属性", "规则"], rows, (0, 0.35), PURPLEC, 20, [1.2, 3.6, 4.4], rt=1.6, rowh=0.43)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("路由策略", ["ACL / ip-prefix：只匹配", "route-policy：匹配 + 动作（apply）", "同一节点多条 if-match = 与 · 节点之间 = 或", "末尾隐含 deny"], AMBER, pos=(0, 0.8))
        self.quiz("route-policy 只配了 deny 节点，结果是？", "所有路由都被拒绝（别忘了加 permit 节点）", pos=(0, -1.4))
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("交换", ["MAC · 生成树"], TEAL), ("路由", ["最长匹配 · 优先级"], AMBER), ("OSPF", ["状态 · LSA"], PURPLEC), ("BGP", ["属性 · 选路"], GREENC)], y=0.4, rt=1.4, head_size=30, body_size=21)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 备考篇", (0, 1.8), GREYC, 30)
        self.big("高频考点：安全 · VPN · QoS · IPv6", WHITEC, 50, (0, 0.5))
        self.hold()


CHAPTERS = [E37C0, E37C1, E37C2, E37C3, E37C4]
