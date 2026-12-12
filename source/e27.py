from kit import *

EPN = 27
AREA = {("R1", "R2"): ("Area 1", TEAL), ("R2", "R3"): ("Area 0 · 骨干", AMBER), ("R3", "R4"): ("Area 2", PURPLEC)}
TERM = dict(pos=(0, -0.55), w=12.6, rows=5)


def chain(self, rt=0.8, y=1.9):
    xs = [-5.4, -1.8, 1.8, 5.4]
    nodes = {f"R{k + 1}": ("router", f"R{k + 1} · {k + 1}.{k + 1}.{k + 1}.{k + 1}", (x, y), AMBER, 0.85) for k, x in enumerate(xs)}
    self.build(nodes, [(a, b, c, 5) for (a, b), (_, c) in AREA.items()], rt=rt)
    tags = VGroup(*[tag(t, c, 18).move_to((self.c(a) + self.c(b)) / 2 + UP * 0.5) for (a, b), (t, c) in AREA.items()])
    self.add(tags)
    return tags


class E27C0(Ep):
    CID, EP, HOOK = "e27c0", EPN, True
    TITLE, SHORT = "实验 · OSPF 多区域", "实验 · OSPF"
    BEATS = ["第五集讲了 OSPF 的原理：链路状态、邻居、DR，还有区域。",
             "这一集，把一张四台路由器、三个区域的网络配起来，看邻居怎么建立，路由怎么在区域之间传递。",
             "实验内容：基础配置、多区域 OSPF、验证，再加上路由汇总和默认路由。"]

    def b0(self):
        self.cards([("链路状态", "LSA · SPF", TEAL), ("邻居", "Hello → Full", AMBER), ("区域", "Area 0 是骨干", PURPLEC)], y=0.5, rt=1.1, head_size=34)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        chain(self, y=0.6)
        self.go(["R1", "R2", "R3", "R4"], GREENC, rt=1.4, text="LSA", s=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        self.cards([("基础配置", "地址 · Loopback", TEAL), ("多区域 OSPF", "network 宣告", AMBER), ("验证", "peer · lsdb", PURPLEC), ("优化", "汇总 · 默认路由", GREENC)], y=0.5, rt=1.3, head_size=30)
        self.hold()


class E27C1(Ep):
    CID, EP, TITLE = "e27c1", EPN, "第一节 · 拓扑与基础配置"
    BEATS = ["拓扑：R1 到 R4 串成一条线。R1 和 R2 之间是区域 1，R2 和 R3 之间是骨干区域 0，R3 和 R4 之间是区域 2。R2 和 R3 就是 ABR，区域边界路由器。",
             "每台路由器先配接口地址，再配一个 Loopback 地址，比如 R1 用 1.1.1.1，后面就拿它当 Router ID。",
             "上协议之前，先确认直连可达：每段链路两端互相 ping 一下，通了再往下做。这一步省不得。"]

    def b0(self):
        chain(self, y=0.8)
        self.mark("R2", "ABR", GREENC, DOWN, 20, buff=0.55)
        self.mark("R3", "ABR", GREENC, DOWN, 20, buff=0.55)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        chain(self, 0.5)
        self.cli(["[R1]interface GigabitEthernet 0/0/0", "[R1-GigabitEthernet0/0/0]ip address 10.0.12.1 24", "[R1]interface LoopBack 0",
                  "[R1-LoopBack0]ip address 1.1.1.1 32"], title="R1", rt=1.3, **TERM)
        self.hold()

    def b2(self):
        self.cli_add(["[R1]ping 10.0.12.2", "  Reply from 10.0.12.2: bytes=56 Sequence=1 ttl=255 time=30 ms"], rt=0.8)
        self.cli_hl(1)
        self.go(["R1", "R2"], GREENC, rt=0.6, text="ping", s=0.7)
        self.hold()


class E27C2(Ep):
    CID, EP, TITLE = "e27c2", EPN, "第二节 · 配置多区域 OSPF"
    BEATS = ["在 R1 上启动 OSPF 进程 1，指定 Router ID 为 1.1.1.1；进入区域 1，用 network 宣告接口所在的网段，通配符掩码写 0.0.0.255。",
             "R2 是 ABR，要同时进入两个区域：区域 1 宣告连 R1 的网段，区域 0 宣告连 R3 的网段，再把自己的 Loopback 也宣告进区域 0。",
             "R3 同理，区域 0 和区域 2 各宣告一段；R4 只属于区域 2。",
             "配置完几秒钟，命令行就会提示：邻居状态从 Loading 变成 Full，说明邻接关系建立成功。"]

    def b0(self):
        chain(self, 0.5)
        self.cli(["[R1]ospf 1 router-id 1.1.1.1", "[R1-ospf-1]area 1", "[R1-ospf-1-area-0.0.0.1]network 10.0.12.0 0.0.0.255",
                  "[R1-ospf-1-area-0.0.0.1]network 1.1.1.1 0.0.0.0"], title="R1", rt=1.4, **TERM)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        chain(self, 0.4)
        self.cli(["[R2]ospf 1 router-id 2.2.2.2", "[R2-ospf-1]area 1", "[R2-ospf-1-area-0.0.0.1]network 10.0.12.0 0.0.0.255", "[R2-ospf-1]area 0",
                  "[R2-ospf-1-area-0.0.0.0]network 10.0.23.0 0.0.0.255", "[R2-ospf-1-area-0.0.0.0]network 2.2.2.2 0.0.0.0"], title="R2 · ABR", rt=2.0, **TERM)
        self.hl(self.N["R2"], GREENC)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        chain(self, 0.4)
        self.cli(["[R3-ospf-1]area 0  →  network 10.0.23.0 0.0.0.255", "[R3-ospf-1]area 2  →  network 10.0.34.0 0.0.0.255", "[R4-ospf-1]area 2  →  network 10.0.34.0 0.0.0.255"],
                 title="R3 / R4", rt=1.2, **TERM)
        self.hold()

    def b3(self):
        self.cli_add(["OSPF 1: Neighbor 2.2.2.2 state changed from Loading to Full"], rt=0.6)
        self.cli_hl(1)
        for a, b in AREA:
            self.paint(a, b, GREENC, 6, rt=0.25)
        self.hold()


class E27C3(Ep):
    CID, EP, TITLE = "e27c3", EPN, "第三节 · 验证"
    BEATS = ["display ospf peer brief：每个邻居的 Router ID、所在区域，状态都是 Full。",
             "display ip routing-table protocol ospf：R1 学到了 R3、R4 那边的网段，协议显示 OSPF。",
             "display ospf lsdb 查看链路状态数据库：Router LSA 描述本区域的拓扑；Sum-Net，也就是 3 类 LSA，由 ABR 产生，把别的区域的网段告诉进来。",
             "最后从 R1 ping R4 的 Loopback，再用 tracert 看路径：R1、R2、R3、R4，跨了三个区域。"]

    def b0(self):
        chain(self, 0.4)
        self.cli(["[R2]display ospf peer brief", "Area Id     Interface   Neighbor id   State", "0.0.0.1     GE0/0/0     1.1.1.1       Full", "0.0.0.0     GE0/0/1     3.3.3.3       Full"],
                 title="R2", rt=1.2, **TERM)
        self.cli_hl(1)
        self.cli_hl(2)
        self.hold()

    def b1(self):
        self.wipe(0.3)
        chain(self, 0.4)
        self.cli(["[R1]display ip routing-table protocol ospf", "10.0.23.0/24   OSPF   10   2   D   10.0.12.2   GE0/0/0", "10.0.34.0/24   OSPF   10   3   D   10.0.12.2   GE0/0/0",
                  "4.4.4.4/32     OSPF   10   3   D   10.0.12.2   GE0/0/0"], title="R1", rt=1.2, **TERM)
        self.go(["R4", "R3", "R2", "R1"], PURPLEC, rt=1.0, text="路由", s=0.8)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        chain(self, 0.4)
        self.cli(["[R1]display ospf lsdb", "Type      LinkState ID   AdvRouter", "Router    1.1.1.1        1.1.1.1", "Router    2.2.2.2        2.2.2.2",
                  "Sum-Net   10.0.34.0      2.2.2.2"], title="R1 · Area 1 LSDB", rt=1.4, **TERM)
        self.cli_hl(1, color=AMBER)
        self.go(["R2", "R1"], AMBER, rt=0.7, text="3 类 LSA", s=0.9)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        chain(self, 0.4)
        self.cli(["<R1>tracert -a 1.1.1.1 4.4.4.4", " 1  10.0.12.2   20 ms", " 2  10.0.23.3   30 ms", " 3  10.0.34.4   40 ms"], title="R1", rt=1.2, **TERM)
        self.go(["R1", "R2", "R3", "R4"], GREENC, rt=1.4, text="跨 3 个区域", s=1.1)
        self.hold()


class E27C4(Ep):
    CID, EP, TITLE = "e27c4", EPN, "第四节 · 汇总、默认路由与小结"
    BEATS = ["假设区域 2 里有四个连续网段，172.16.0 到 172.16.3。可以在 ABR R3 上做区域间汇总：在区域 2 视图下用 abr-summary，对外只通告一条汇总路由，路由表更小，也更稳定。",
             "让 R4 作为出口，在它的 OSPF 进程下执行 default-route-advertise always，其他路由器就会学到一条外部默认路由。",
             "邻居起不来，先查这几项：区域号、Hello 和 Dead 时间、认证、网络类型、MTU，还有 Router ID 不能重复。",
             "小结：规划区域，配 Router ID，用 network 宣告，ABR 连接骨干，用 peer、routing-table、lsdb 三条命令验证。",
             "下一集实验：NAT 与 ACL 出口。"]

    def b0(self):
        chain(self, 0.4)
        self.cli(["[R3-ospf-1-area-0.0.0.2]abr-summary 172.16.0.0 255.255.252.0", "[R1]display ip routing-table protocol ospf | include 172.16",
                  "172.16.0.0/22   OSPF   10   4   D   10.0.12.2   GE0/0/0"], title="R3 → R1", rt=1.3, **TERM)
        self.cli_hl(1)
        self.add(tag("R4 · 172.16.0~3.0/24", PURPLEC, 18).move_to(P(3.6, 2.85)))
        self.hold()

    def b1(self):
        self.cli_add(["[R4-ospf-1]default-route-advertise always", "0.0.0.0/0   O_ASE   150   1   D   10.0.12.2   GE0/0/0"], rt=0.9)
        self.cli_hl(1, color=AMBER)
        self.go(["R4", "R3", "R2", "R1"], AMBER, rt=1.0, text="0.0.0.0/0", s=1.0)
        self.hold()

    def b2(self):
        self.wipe(0.3)
        items = [("区域号", TEAL), ("Hello / Dead", AMBER), ("认证", PURPLEC), ("网络类型", BLUEC), ("MTU", GREENC), ("Router ID 重复", REDC)]
        g = VGroup(*[tag(t, c, 26) for t, c in items]).arrange_in_grid(rows=2, cols=3, buff=(0.5, 0.45)).move_to(P(0, 0.6))
        self.say("邻居起不来？逐项核对", (0, 2.2), WHITEC, 28, True)
        self.run(LaggedStart(*[FadeIn(x, scale=0.8) for x in g], lag_ratio=0.15), rt=1.4)
        self.hold()

    def b3(self):
        self.wipe(0.3)
        self.table(None, ["步骤", "命令"], [["启进程", "ospf 1 router-id 1.1.1.1"], ["宣告", "area 0 · network 10.0.23.0 0.0.0.255"], ["验证邻居", "display ospf peer brief"],
                                         ["验证路由", "display ip routing-table protocol ospf"], ["看 LSDB", "display ospf lsdb"]],
                   (0, 0.5), AMBER, 21, [2.4, 7.4], rt=1.3, rowh=0.52)
        self.hold()

    def b4(self):
        self.wipe(0.3)
        self.say("下一集实验", (0, 1.8), GREYC, 30)
        self.big("NAT 与 ACL 出口", WHITEC, 70, (0, 0.5))
        self.hold()


CHAPTERS = [E27C0, E27C1, E27C2, E27C3, E27C4]
