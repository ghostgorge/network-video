from kit import *

EPN = 40
CW = [2.4, 4.9, 4.9]


def cmp(self, title, rows, y=0.6, rt=1.3, rowh=0.55, size=20):
    return self.table(title, ["功能", "华为", "思科"], rows, (0, y), AMBER, size, CW, rt=rt, rowh=rowh)


class E40C0(Ep):
    CID, EP, HOOK = "e40c0", EPN, True
    TITLE, SHORT = "对比篇 · 华为与思科命令对照", "对比 · 华为 vs 思科"
    BEATS = ["同一个功能，华为和思科的命令往往长得不一样。会了一家，另一家怎么快速上手？",
             "好消息是：两家的思路几乎完全一致，差别主要在关键词，以及几处默认行为。",
             "这一集把最常用的命令并排对照：基础操作、交换、路由、安全与查看。"]

    def b0(self):
        self.vs("华为 VRP", ["system-view", "display", "undo"], "思科 IOS", ["configure terminal", "show", "no"], rt=1.2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("思路", ["几乎一致"], GREENC), ("关键词", ["不同"], AMBER), ("默认行为", ["几处差异"], REDC)], y=0.5, rt=1.1, head_size=34, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("基础", "视图 · 保存", TEAL), ("交换", "VLAN · Trunk · STP", AMBER), ("路由", "静态 · OSPF · BGP", PURPLEC), ("安全 / 查看", "ACL · NAT · show", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E40C1(Ep):
    CID, EP, TITLE = "e40c1", EPN, "第一节 · 基础操作"
    BEATS = ["进入配置模式：华为是 system-view，思科是 configure terminal；退出一级，华为用 quit，思科用 exit。",
             "保存配置：华为 save；思科 write，或者 copy running-config startup-config。",
             "查看配置：华为 display current-configuration，思科 show running-config。华为的 display，基本都对应思科的 show。",
             "删除一条配置：华为在命令前加 undo，思科加 no。记住这四对：system-view 对 configure terminal，display 对 show，undo 对 no，save 对 write。"]

    def b0(self):
        cmp(self, "进入 / 退出", [["进入配置", "system-view", "configure terminal"], ["提示符", "<R1> → [R1]", "R1# → R1(config)#"], ["退出一级", "quit", "exit"], ["回到顶层", "return", "end"]])
        self.hold()

    def b1(self):
        self.wipe(0.3)
        cmp(self, "保存", [["保存配置", "save", "write  /  copy run start"], ["启动配置", "display saved-configuration", "show startup-config"]])
        self.hold()

    def b2(self):
        self.wipe(0.3)
        cmp(self, "查看", [["当前配置", "display current-configuration", "show running-config"], ["版本", "display version", "show version"], ["日志", "display logbuffer", "show logging"]])
        self.hold()

    def b3(self):
        self.wipe(0.3)
        pairs = [("system-view", "configure terminal", TEAL), ("display", "show", AMBER), ("undo", "no", REDC), ("save", "write", GREENC)]
        g = VGroup(*[VGroup(tag(a, c, 26), T("⇄", 28, GREYC), tag(b, c, 26)).arrange(RIGHT, buff=0.4) for a, b, c in pairs]).arrange(DOWN, buff=0.35).move_to(P(0, 0.5))
        self.run(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in g], lag_ratio=0.25), rt=1.4)
        self.hold()


class E40C2(Ep):
    CID, EP, TITLE = "e40c2", EPN, "第二节 · 交换"
    BEATS = ["创建 VLAN：华为 vlan batch 10 20，思科 vlan 10。接入口：华为 port link-type access 加 port default vlan；思科 switchport mode access 加 switchport access vlan。",
             "Trunk：华为 port link-type trunk 加 allow-pass；思科 switchport mode trunk 加 allowed vlan。注意默认行为：华为 Trunk 默认只放行 VLAN 1，思科默认放行所有 VLAN。",
             "三层网关：华为叫 VLANIF，interface Vlanif 10；思科叫 SVI，interface vlan 10。",
             "生成树：华为默认 MSTP，思科默认 PVST+，每个 VLAN 一棵树。两家设备互联时，要特别注意生成树模式的兼容。"]

    def b0(self):
        cmp(self, "VLAN 与接入口", [["创建 VLAN", "vlan batch 10 20", "vlan 10"], ["接入口", "port link-type access", "switchport mode access"], ["划入 VLAN", "port default vlan 10", "switchport access vlan 10"]])
        self.hold()

    def b1(self):
        self.wipe(0.3)
        cmp(self, "Trunk", [["Trunk 模式", "port link-type trunk", "switchport mode trunk"], ["放行 VLAN", "port trunk allow-pass vlan 10 20", "switchport trunk allowed vlan 10,20"],
                            ["默认放行", "只放行 VLAN 1 ⚠", "所有 VLAN"]], y=0.9)
        self.say("华为忘了 allow-pass = 最常见的不通原因", (0, -1.4), REDC, 24, True)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.vs("华为 · VLANIF", ["interface Vlanif 10", "ip address 192.168.10.254 24"], "思科 · SVI", ["interface vlan 10", "ip address 192.168.10.254 255.255.255.0", "no shutdown"])
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.vs("华为默认 MSTP", ["多个 VLAN 映射到实例", "实例数少 · 资源省"], "思科默认 PVST+", ["每个 VLAN 一棵树", "灵活 · 但实例多"], y=0.8)
        self.say("互联时：统一用 MSTP 最省心", (0, -1.4), AMBER, 26, True)
        self.hold()


class E40C3(Ep):
    CID, EP, TITLE = "e40c3", EPN, "第三节 · 路由"
    BEATS = ["静态路由：华为 ip route-static，思科 ip route，后面都是目的网段、掩码和下一跳。",
             "OSPF：华为在区域视图里用 network 宣告；思科在 router ospf 下用 network 加 area 参数，也常在接口下直接写 ip ospf 1 area 0。",
             "BGP：两家都是 bgp 加 AS 号。华为的 peer 对应思科的 neighbor，as-number 对应 remote-as。",
             "数值也不同：华为静态 60、OSPF 10；思科静态 1、OSPF 110。概念一样，叫法不同：华为叫优先级，思科叫管理距离。"]

    def b0(self):
        self.vs("华为", ["ip route-static 0.0.0.0 0 202.100.1.2"], "思科", ["ip route 0.0.0.0 0.0.0.0 202.100.1.2"], y=0.8)
        self.say("目的网段 · 掩码 · 下一跳 —— 顺序完全一样", (0, -1.2), GREENC, 24, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.vs("华为", ["ospf 1 router-id 1.1.1.1", " area 0", "  network 10.0.12.0 0.0.0.255"], "思科", ["router ospf 1", " router-id 1.1.1.1", " network 10.0.12.0 0.0.0.255 area 0", "或接口下：ip ospf 1 area 0"], y=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.vs("华为", ["bgp 100", " peer 10.0.23.3 as-number 200", " network 3.3.3.3 32"], "思科", ["router bgp 100", " neighbor 10.0.23.3 remote-as 200", " network 3.3.3.3 mask 255.255.255.255"], y=0.6)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        cmp(self, "华为优先级 vs 思科管理距离", [["直连", "0", "0"], ["静态", "60", "1"], ["OSPF", "10", "110"], ["RIP", "100", "120"], ["BGP", "255", "eBGP 20 / iBGP 200"]], y=0.5, rowh=0.48)
        self.hold()


class E40C4(Ep):
    CID, EP, TITLE = "e40c4", EPN, "第四节 · 安全、查看与小结"
    BEATS = ["ACL：华为 acl 3000 下写 rule，接口下用 traffic-filter 调用；思科用编号或命名 ACL，接口下用 ip access-group 调用。",
             "NAT 出口：华为在出接口执行 nat outbound；思科要先给接口标记 inside 和 outside，再用 ip nat inside source list，加上 overload。",
             "常用查看：路由表、接口摘要、OSPF 邻居，华为的 display 和思科的 show 一一对应。",
             "小结：思路一致，关键词不同。抓住 display 对 show、undo 对 no，再记住几处默认行为的差异，两家就能自由切换。",
             "下一集对比篇：OSPF 和 IS-IS。"]

    def b0(self):
        cmp(self, "ACL", [["定义", "acl 3000 · rule 5 deny ip source …", "access-list 100 deny ip …"], ["调用", "traffic-filter inbound acl 3000", "ip access-group 100 in"]])
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.vs("华为", ["acl 2000 · rule permit source …", "interface GE0/0/1", " nat outbound 2000"], "思科", ["ip nat inside / outside（接口）", "access-list 1 permit 192.168.1.0 0.0.0.255", "ip nat inside source list 1", "  interface Gi0/1 overload"], y=0.6)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        cmp(self, "常用查看", [["路由表", "display ip routing-table", "show ip route"], ["接口摘要", "display ip interface brief", "show ip interface brief"],
                           ["OSPF 邻居", "display ospf peer brief", "show ip ospf neighbor"], ["BGP 邻居", "display bgp peer", "show ip bgp summary"], ["MAC 表", "display mac-address", "show mac address-table"]], rowh=0.48)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("display", ["⇄ show"], AMBER), ("undo", ["⇄ no"], REDC), ("默认差异", ["Trunk 放行 · STP 模式", "优先级数值"], PURPLEC)], y=0.5, rt=1.2, head_size=32, body_size=22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 对比篇", (0, 1.8), GREYC, 30)
        self.big("OSPF vs IS-IS", WHITEC, 72, (0, 0.5))
        self.hold()


CHAPTERS = [E40C0, E40C1, E40C2, E40C3, E40C4]
