from kit import *

EPN = 38


class E38C0(Ep):
    CID, EP, HOOK = "e38c0", EPN, True
    TITLE, SHORT = "备考篇 · 高频考点：安全、VPN、QoS 与 IPv6", "考点 · 安全/VPN/QoS/IPv6"
    BEATS = ["上一集是交换与路由。这一集补齐另一半：安全、VPN、QoS、组播和 IPv6。",
             "这些内容在 HCIP、CCNP 的考试里占比越来越高，也是面试常问的地方。",
             "形式不变：考点一句话，典型题当场检验。"]

    def b0(self):
        self.cards([("上一集", ["交换 · 路由"], GREYC), ("这一集", ["安全 · VPN · QoS", "组播 · IPv6"], AMBER)], y=0.5, w=4.8, rt=1.0, head_size=32, body_size=24)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.cards([("HCIP / CCNP", ["占比上升"], TEAL), ("面试", ["高频追问"], PURPLEC)], y=0.5, w=4.6, rt=0.9, head_size=32, body_size=24)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("安全", "ACL · NAT · 防火墙", REDC), ("VPN", "MPLS · IPsec", PURPLEC), ("QoS / 组播", "DSCP · PIM", AMBER), ("IPv6", "NDP · 过渡", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E38C1(Ep):
    CID, EP, TITLE = "e38c1", EPN, "第一节 · 安全：ACL、NAT、防火墙、AAA"
    BEATS = ["ACL 考点：基本 ACL 编号 2000 到 2999，只匹配源地址；高级 ACL 3000 到 3999，能匹配源、目的、协议和端口。通配符掩码里，0 表示必须匹配，1 表示不关心。",
             "NAT 考点：静态 NAT 一对一；NAPT 多对一，靠端口区分；Easy IP 借用出接口地址；NAT Server 做目的地址转换，用来发布内网服务器。",
             "防火墙考点：基于安全区域，默认优先级 Local 100、Trust 85、DMZ 50、Untrust 5；区域之间的流量靠安全策略放行；状态检测只需放行首包方向，回程报文按会话表自动放行。",
             "AAA 考点：RADIUS 基于 UDP，认证 1812、计费 1813，只加密密码；HWTACACS 和 TACACS+ 基于 TCP 49，加密整个报文，还能对命令单独授权。"]

    def b0(self):
        self.kp("ACL", ["基本 ACL 2000–2999：只看源地址", "高级 ACL 3000–3999：源 · 目的 · 协议 · 端口", "通配符：0 = 必须匹配 · 1 = 不关心"], REDC)
        self.quiz("rule permit source 10.1.1.0 0.0.0.255 匹配哪些地址？", "10.1.1.0 – 10.1.1.255")
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table("NAT 四种方式", ["方式", "对应关系", "典型用途"], [["静态 NAT", "一对一", "固定映射"], ["NAPT", "多对一 · 靠端口区分", "地址池上网"], ["Easy IP", "借出接口地址", "拨号 / 单公网 IP"],
                                                           ["NAT Server", "目的地址转换", "发布内网服务器"]], (0, 0.8), AMBER, 22, [2.6, 4.0, 3.6], rt=1.2, rowh=0.52)
        self.quiz("公司只有一个拨号获得的公网地址，用哪种 NAT？", "Easy IP", pos=(0, -1.5))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        zs = [("Local", "100", GREENC), ("Trust", "85", TEAL), ("DMZ", "50", AMBER), ("Untrust", "5", REDC)]
        g = VGroup(*[VGroup(T(n, 24, c, True), T(p, 20, GREYC)).arrange(DOWN, buff=0.08) for n, p, c in zs]).arrange(RIGHT, buff=1.1).move_to(P(0, 1.8))
        self.run(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), rt=0.8)
        self.say("区域间靠安全策略放行 · 状态检测：首包放行，回程查会话表", (0, 0.7), WHITEC, 22, True)
        self.quiz("从 Trust 访问 Untrust，需要为回程报文单独配策略吗？", "不需要，回程按会话表自动放行", pos=(0, -0.7))
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["", "RADIUS", "HWTACACS / TACACS+"], [["传输", "UDP 1812 / 1813", "TCP 49"], ["加密", "只加密密码", "整个报文"], ["命令授权", "不支持", "支持"],
                                                           ["常用于", "用户接入认证", "设备管理员登录"]], (0, 0.6), PURPLEC, 22, [2.4, 3.6, 4.0], rt=1.2, rowh=0.55)
        self.hold()


class E38C2(Ep):
    CID, EP, TITLE = "e38c2", EPN, "第二节 · VPN：MPLS VPN 与 IPsec"
    BEATS = ["MPLS 考点：标签值 20 位，整个标签头 4 字节；三个动作 Push、Swap、Pop；倒数第二跳弹出，由出口设备通告隐式空标签 3 来触发。",
             "MPLS VPN 考点：RD 让重叠的私网地址在 MP-BGP 里变得唯一；RT 决定路由导入哪个 VRF，出方向和入方向要对应匹配。私网标签由 MP-BGP 分配，公网标签由 LDP 分配，形成两层标签。",
             "IPsec 考点：AH 协议号 51，只认证不加密，过不了 NAT；ESP 协议号 50，加密加认证。IKE 使用 UDP 500，有 NAT 时切换到 UDP 4500。传输模式保护载荷，隧道模式保护整个原始报文。"]

    def b0(self):
        self.fields([("Label 20 bit", 8, PURPLEC), ("EXP 3", 1.6, AMBER), ("S 1", 1, TEAL), ("TTL 8", 3.2, GREYC)], pos=(0, 1.8), size=18, unit=0.6)
        self.say("Push · Swap · Pop · PHP：出口通告隐式空标签 3", (0, 0.8), WHITEC, 24, True)
        self.quiz("PHP 时，谁弹出最外层标签？", "倒数第二跳 LSR", pos=(0, -0.6))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("MPLS VPN", ["RD：区分重叠地址（VPNv4 = RD + IPv4）", "RT：export / import 决定进哪个 VRF", "内层私网标签：MP-BGP 分配 · 外层公网标签：LDP 分配"], PURPLEC)
        self.quiz("两个 VPN 用了相同的 10.1.1.0/24，靠什么区分？", "RD；而路由进哪个 VRF 由 RT 决定")
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.table(None, ["", "AH", "ESP"], [["协议号", "51", "50"], ["加密", "✗", "✓"], ["认证", "✓（含外层 IP 头）", "✓"], ["穿越 NAT", "✗", "✓（NAT-T · UDP 4500）"]],
                   (0, 1.0), AMBER, 22, [2.4, 3.6, 4.2], rt=1.1, rowh=0.52)
        self.say("IKE：UDP 500 · 传输模式保护载荷 · 隧道模式保护整个原始报文", (0, -1.3), WHITEC, 22, True)
        self.hold()


class E38C3(Ep):
    CID, EP, TITLE = "e38c3", EPN, "第三节 · QoS 与组播"
    BEATS = ["QoS 考点：三种服务模型，尽力而为、综合服务和区分服务，现网用区分服务。DSCP 6 位，EF 是 46，用于语音；802.1p 优先级在 VLAN 标签里，占 3 位。",
             "队列考点：PQ 严格优先，可能把低优先级饿死；WFQ 按权重公平调度，现网常用 PQ 加 WFQ。限速靠令牌桶：CIR 是承诺速率，CBS 是承诺突发尺寸；整形会缓存，监管直接丢弃。",
             "组播考点：地址范围 224 到 239；IGMP 跑在主机和路由器之间，PIM 跑在路由器之间；PIM-SM 需要 RP，切换到 SPT 后流量不再经过 RP；RPF 检查用来防止组播环路。"]

    def b0(self):
        self.kp("标记", ["服务模型：尽力而为 · IntServ · DiffServ（现网）", "DSCP 6 bit：EF = 46（语音）· AF · BE = 0", "802.1p：VLAN 标签里 3 bit（0–7）"], AMBER)
        self.quiz("语音流量通常标记成哪个 DSCP 值？", "EF，十进制 46")
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("队列与限速", ["PQ：严格优先 · 可能饿死低优先级", "WFQ：按权重公平 · 现网 PQ + WFQ", "令牌桶：CIR 承诺速率 · CBS 承诺突发", "整形 Shaping：缓存平滑 · 监管 Policing：超出即丢"], TEAL, pos=(0, 0.8))
        self.quiz("想把超出速率的流量缓存起来慢慢发，用整形还是监管？", "整形（GTS）", pos=(0, -1.45))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("组播", ["地址：224.0.0.0 – 239.255.255.255", "IGMP：主机 ⇄ 路由器 · PIM：路由器之间", "PIM-SM：需要 RP · SPT 切换后不再经过 RP", "RPF 检查：入接口必须是回源最短路径 → 防环"], GREENC, pos=(0, 0.8))
        self.quiz("组播报文从非 RPF 接口进入，会怎样？", "被丢弃", pos=(0, -1.45))
        self.hold()


class E38C4(Ep):
    CID, EP, TITLE = "e38c4", EPN, "第四节 · IPv6 与小结"
    BEATS = ["IPv6 考点：地址 128 位，基本首部固定 40 字节，没有广播。FE80::/10 是链路本地，FF00::/8 是组播，2000::/3 是全球单播。NDP 替代 ARP，基于 ICMPv6。",
             "地址配置考点：SLAAC 无状态自动配置，靠 RA 报文；DHCPv6 是有状态的。RA 里的 M 位和 O 位，决定终端用哪种方式获取地址和其他参数。",
             "过渡技术考点：双栈、隧道、翻译三类；6to4 隧道协议号 41；NAT64 的知名前缀是 64:ff9b::/96。",
             "小结：安全看 ACL 和策略，VPN 看标签和 SA，QoS 看标记和队列，IPv6 看地址和 NDP。",
             "下一集，是备考篇、也是整个系列的最后一集：实验考试与面试。"]

    def b0(self):
        self.table("IPv6 地址类型", ["前缀", "类型"], [["FE80::/10", "链路本地"], ["FF00::/8", "组播"], ["2000::/3", "全球单播"], ["::1", "环回"]], (-3.0, 0.6), GREENC, 22, [2.6, 2.4], rt=1.0, rowh=0.5)
        self.bul(["128 位地址", "首部固定 40 字节", "没有广播", "NDP（ICMPv6）替代 ARP"], (3.4, 0.6), 24, GREENC, rt=1.0, buff=0.32)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table("RA 报文的 M / O 位", ["M", "O", "地址", "DNS 等参数"], [["0", "0", "SLAAC", "—"], ["0", "1", "SLAAC", "无状态 DHCPv6"], ["1", "1", "有状态 DHCPv6", "DHCPv6"]],
                   (0, 1.0), TEAL, 22, [1.0, 1.0, 3.2, 3.2], rt=1.1, rowh=0.55)
        self.quiz("RA 中 M=1，终端从哪里获取 IPv6 地址？", "有状态 DHCPv6 服务器", pos=(0, -1.3))
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("双栈", ["最主流"], TEAL), ("隧道", ["6to4 · 协议号 41", "6PE"], AMBER), ("翻译", ["NAT64 + DNS64", "64:ff9b::/96"], GREENC)], y=0.5, rt=1.2, body_size=22)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("安全", ["ACL · 策略"], REDC), ("VPN", ["标签 · SA"], PURPLEC), ("QoS", ["标记 · 队列"], AMBER), ("IPv6", ["地址 · NDP"], GREENC)], y=0.4, rt=1.4, head_size=30, body_size=22)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 系列最终回", (0, 1.8), GREYC, 30)
        self.big("实验考试与面试", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E38C0, E38C1, E38C2, E38C3, E38C4]
