from kit import *

EPN = 42


def pair(self, x0=-3.4, gap=3.0, y=1.5, rt=0.7, top="l3", label=("核心 A", "核心 B"), c=PURPLEC, s=0.8, bottom=("switch", "接入", BLUEC)):
    nodes = {"A": (top, None, (x0 - gap / 2, y), c, s), "B": (top, None, (x0 + gap / 2, y), c, s), "D": (bottom[0], bottom[1], (x0, y - 2.4), bottom[2], 0.75)}
    self.build(nodes, [("A", "D"), ("B", "D")], rt=rt)
    self.add(T(label[0], 18, GREYC).next_to(self.N["A"], LEFT, buff=0.12), T(label[1], 18, GREYC).next_to(self.N["B"], RIGHT, buff=0.12))


def ab(self, color=GREYC, w=4):
    ln = Line(self.c("A"), self.c("B"), color=color, stroke_width=w).set_z_index(-2)
    self.run(Create(ln), rt=0.3)
    return ln


def bundle(self, a="A", b="B", d="D", color=GREENC):
    e = Ellipse(width=1.3, height=0.42, color=color, stroke_width=3).move_to(self.c(d) + UP * 0.75)
    self.run(Create(e), FadeIn(T("链路聚合", 17, color, True).next_to(e, RIGHT, buff=0.1)), rt=0.4)
    return e


class E42C0(Ep):
    CID, EP, HOOK = "e42c0", EPN, True
    TITLE, SHORT = "对比篇 · VRRP、堆叠与 M-LAG", "对比 · 冗余方案"
    BEATS = ["核心交换机要做冗余，常见方案有三种：VRRP、堆叠，还有 M-LAG。它们到底差在哪？",
             "一句话概括：VRRP 是网关冗余；堆叠是把两台变成一台；M-LAG 是两台独立的设备，对外却表现成一台。",
             "这一集：三种方案的原理、优缺点，以及选型建议。"]

    def b0(self):
        self.cards([("VRRP + MSTP", "网关冗余", TEAL), ("堆叠", "两台变一台", AMBER), ("M-LAG", "独立又协同", PURPLEC)], y=0.5, rt=1.2, head_size=32)
        self.big("？", WHITEC, 60, (0, -1.3))
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.table(None, ["方案", "一句话"], [["VRRP + MSTP", "两台独立 · 虚拟网关"], ["堆叠", "两台合成一台 · 一个控制平面"], ["M-LAG", "两台独立 · 对外像一台"]], (0, 0.6), AMBER, 24, [3.4, 6.0], rt=1.3, rowh=0.65)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("原理", "怎么工作", TEAL), ("优点", "强在哪", GREENC), ("缺点", "代价是什么", REDC), ("选型", "怎么选", AMBER)], y=0.5, rt=1.3, head_size=32)
        self.hold()


class E42C1(Ep):
    CID, EP, TITLE = "e42c1", EPN, "第一节 · VRRP + MSTP"
    BEATS = ["第二十九集做过的方案：两台核心各自独立，VRRP 提供虚拟网关，MSTP 防止二层环路。",
             "优点：两台设备完全独立，一台的软件故障不会影响另一台；而且是标准协议，不同厂商的设备也能互通。",
             "缺点：生成树会阻塞一半的上联链路，带宽利用率低；故障切换要几秒钟；配置也比较复杂，VRRP 和 MSTP 还得对齐。"]

    def b0(self):
        pair(self)
        ab(self, GREYC, 4)
        self.mark("A", "VRRP Master", TEAL, UP, 18, buff=0.35)
        self.mark("B", "Backup", GREYC, UP, 18, buff=0.35)
        self.bul(["虚拟网关 .254", "MSTP 防环", "两台各自独立"], (3.2, 0.5), 26, TEAL, rt=1.0, buff=0.4)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("优点", ["两台完全独立 · 一台软件故障不影响另一台", "标准协议 · 多厂商互通", "设备型号不要求一致"], GREENC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        pair(self, rt=0.5)
        p = self.c("B") + (self.c("D") - self.c("B")) * 0.65
        blk = VGroup(Circle(0.14, color=REDC, stroke_width=4).set_fill(BG, 1), Line(LEFT * 0.09, RIGHT * 0.09, color=REDC, stroke_width=4)).move_to(p)
        self.run(FadeIn(blk, scale=1.6), rt=0.3)
        self.bul(["阻塞一半链路 · 带宽浪费", "切换要几秒", "配置复杂 · 需要对齐"], (3.2, 0.5), 26, REDC, rt=1.0, buff=0.4)
        self.hold()


class E42C2(Ep):
    CID, EP, TITLE = "e42c2", EPN, "第二节 · 堆叠"
    BEATS = ["堆叠，华为叫 iStack 或 CSS，思科叫 StackWise 或 VSS：用专门的线缆把两台交换机连起来，逻辑上变成一台设备，只有一个管理地址、一份配置。",
             "下联设备用链路聚合同时连到两台成员交换机，所有链路都在转发，不需要生成树，也不需要 VRRP。",
             "缺点：两台共用一个控制平面，软件缺陷或者升级，可能同时影响两台；堆叠线断开还可能出现双主，需要配置多主检测 MAD。"]

    def b0(self):
        pair(self, label=("成员 1", "成员 2"), c=AMBER)
        box = DashedVMobject(RoundedRectangle(corner_radius=0.3, width=4.6, height=1.5), num_dashes=40).set_stroke(AMBER, 3).move_to((self.c("A") + self.c("B")) / 2 + DOWN * 0.1)
        ab(self, AMBER, 6)
        self.run(Create(box), FadeIn(T("逻辑上一台设备", 20, AMBER, True).next_to(box, UP, buff=0.08)), rt=0.6)
        self.bul(["一个管理地址", "一份配置", "iStack / CSS · StackWise / VSS"], (3.2, 0.5), 24, AMBER, rt=1.0, buff=0.4)
        self.hold()

    def b1(self):
        self.go_many([["D", "A"], ["D", "B"]], GREENC, rt=0.8, s=0.7)
        bundle(self)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("堆叠的代价", ["共用一个控制平面：软件缺陷 / 升级 → 两台同时受影响", "堆叠线断开 → 双主（脑裂）→ 需要 MAD 多主检测", "成员通常要求同系列型号"], REDC)
        self.hold()


class E42C3(Ep):
    CID, EP, TITLE = "e42c3", EPN, "第三节 · M-LAG"
    BEATS = ["M-LAG，跨设备链路聚合，思科叫 vPC：两台交换机各自独立运行，保留各自的控制平面，只通过一条 peer-link 同步 MAC 和 ARP 等表项。",
             "对下联设备来说，两台就像一台，可以跨设备做链路聚合，所有链路同时转发。",
             "升级时可以一台一台来，业务不中断；一台软件故障也不会拖垮另一台。代价是配置和运维比堆叠复杂，对设备型号也有要求。",
             "数据中心接入层，服务器双网卡上联，M-LAG 是现在的主流方案。"]

    def b0(self):
        pair(self, label=("M-LAG 主", "M-LAG 备"), c=PURPLEC, bottom=("server", "服务器", TEAL))
        ab(self, PURPLEC, 6)
        self.ptag("A", "B", "peer-link · 同步表项", PURPLEC, 0.5, 0.45)
        self.bul(["两个独立控制平面", "思科叫 vPC"], (3.2, 0.5), 26, PURPLEC, rt=0.9, buff=0.4)
        self.hold()

    def b1(self):
        bundle(self)
        self.go_many([["D", "A"], ["D", "B"]], GREENC, rt=0.9, s=0.7)
        self.hold()

    def b2(self):
        self.run(self.N["A"][0].animate.set_stroke(GREYC, opacity=0.4), FadeIn(T("升级中…", 18, AMBER, True).next_to(self.N["A"], DOWN, buff=0.12).shift(LEFT * 0.5)), rt=0.5)
        self.go(["D", "B"], GREENC, rt=0.8, text="不中断", s=0.8)
        self.say("代价：配置运维更复杂 · 型号有要求", (3.2, -1.6), REDC, 20, True)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.say("数据中心接入层 · 服务器双网卡", (0, 2.2), WHITEC, 26, True)
        self.build({"A": ("l3", None, (-1.6, 0.9), PURPLEC, 0.7), "B": ("l3", None, (1.6, 0.9), PURPLEC, 0.7)}, [("A", "B", PURPLEC, 5)], rt=0.4)
        self.add(T("Leaf A", 18, GREYC).next_to(self.N["A"], LEFT, buff=0.12), T("Leaf B", 18, GREYC).next_to(self.N["B"], RIGHT, buff=0.12))
        svs = {f"s{k}": ("server", None, (-3.0 + k * 2.0, -0.8), TEAL, 0.55) for k in range(4)}
        self.build(svs, [(f"s{k}", n) for k in range(4) for n in ("A", "B")], rt=0.8)
        self.say("M-LAG = 主流", (0, -1.9), GREENC, 26, True)
        self.hold()


class E42C4(Ep):
    CID, EP, TITLE = "e42c4", EPN, "第四节 · 选型建议与小结"
    BEATS = ["怎么选？中小园区、设备型号杂、预算有限：VRRP 加 MSTP，标准、通用。",
             "园区核心，两台同型号，追求配置简单：堆叠最省心，一份配置，链路全部用上。",
             "数据中心，要求升级不中断、可靠性最高：选 M-LAG。",
             "小结：VRRP 管网关，堆叠合二为一，M-LAG 独立又协同。按规模、可靠性要求和运维能力来选。",
             "下一集对比篇：RIP、OSPF 和 BGP，路由协议怎么选。"]

    def b0(self):
        self.table("选型对照", ["", "VRRP + MSTP", "堆叠", "M-LAG"], [["链路利用", "一半", "全部", "全部"], ["控制平面", "两个", "一个", "两个"], ["升级不中断", "✓", "✗ 通常需中断", "✓"],
                                                              ["配置复杂度", "高", "低", "中高"], ["多厂商", "✓", "✗", "✗"]], (0, 0.5), AMBER, 21, [2.6, 2.8, 2.8, 2.8], rt=1.3, rowh=0.5)
        self.say("中小园区 · 型号杂 → VRRP + MSTP", (0, -1.95), TEAL, 22, True)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        self.kp("园区核心 → 堆叠", ["两台同型号", "一份配置 · 一个管理地址", "链路全部用上 · 不要生成树"], AMBER)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.kp("数据中心 → M-LAG", ["升级不中断", "单台故障不扩散", "服务器双活上联"], PURPLEC)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.cards([("VRRP", ["管网关"], TEAL), ("堆叠", ["合二为一"], AMBER), ("M-LAG", ["独立又协同"], PURPLEC)], y=0.6, rt=1.1, head_size=34, body_size=24)
        self.say("规模 · 可靠性 · 运维能力", (0, -1.3), WHITEC, 26, True)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集 · 对比篇", (0, 1.8), GREYC, 30)
        self.big("RIP · OSPF · BGP 怎么选", WHITEC, 62, (0, 0.5))
        self.hold()


CHAPTERS = [E42C0, E42C1, E42C2, E42C3, E42C4]
