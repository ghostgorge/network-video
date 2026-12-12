from common import *
import random


def poly(*pts):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in pts])


def mesh(seed=3, n=34, w=12.5, h=5.6, k=3):
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < n:
        p = np.array([rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2) + 0.2, 0])
        if all(np.linalg.norm(p - q) > 0.95 for q in pts):
            pts.append(p)
    edges = set()
    for i, p in enumerate(pts):
        d = sorted(range(n), key=lambda j: np.linalg.norm(p - pts[j]))[1:k + 1]
        for j in d:
            edges.add(tuple(sorted((i, j))))
    dots = VGroup(*[Dot(p, radius=0.06, color=TEAL) for p in pts])
    lines = VGroup(*[Line(pts[a], pts[b], stroke_width=1.5, color=BLUEC, stroke_opacity=0.5) for a, b in edges])
    return pts, sorted(edges), dots, lines


def walk(pts, edges, start, steps, rng):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    path, cur = [start], start
    for _ in range(steps):
        nxt = [x for x in adj[cur] if x not in path] or adj[cur]
        cur = rng.choice(nxt)
        path.append(cur)
    return poly(*[pts[i] for i in path])


# ------------------------------------------------------------------ 片头
class C0(ChapterMixin, Scene):
    CID = "c0"

    def construct(self):
        self.setup_chapter()
        pts, edges, dots, lines = mesh()
        net = VGroup(lines, dots).set_opacity(0)
        self.add(net)
        p1 = phone().move_to(LEFT * 5.2)
        p2 = phone(AMBER).move_to(RIGHT * 5.2)
        self.wait(0.3)
        self.play(FadeIn(p1, shift=RIGHT * 0.5), FadeIn(p2, shift=LEFT * 0.5), run_time=0.5)
        # beat 0: message flies
        self.beat(0)
        msg = bubble("晚上一起吃饭？", size=22).next_to(p1, UP, buff=0.2)
        self.run(FadeIn(msg, scale=0.6), rt=0.6)
        arc = ArcBetweenPoints(msg.get_center(), p2.get_top() + UP * 0.55, angle=-PI / 3)
        trail = TracedPath(msg.get_center, stroke_color=AMBER, stroke_width=3, dissipating_time=0.6)
        self.add(trail)
        self.run(MoveAlongPath(msg, arc), Flash(p1, color=TEAL), rt=1.6, rate_func=rate_functions.ease_in_out_sine)
        self.run(Indicate(p2, color=AMBER, scale_factor=1.15), rt=0.6)
        self.wait_until(self._end - 0.05)
        # beat 1: reveal network with traffic
        self.beat(1)
        self.remove(trail)
        rng = random.Random(7)
        self.run(lines.animate.set_stroke(opacity=0.55), dots.animate.set_opacity(1), FadeOut(msg),
                 p1.animate.scale(0.7).move_to(LEFT * 6.4), p2.animate.scale(0.7).move_to(RIGHT * 6.4), rt=1.0)
        pk = []
        anims = []
        for c in [AMBER, TEAL, GREENC, PURPLEC, AMBER, TEAL]:
            path = walk(pts, edges, rng.randrange(len(pts)), 6, rng)
            p = packet(c, 0.6).move_to(path.get_start())
            pk.append(p)
            anims.append(MoveAlongPath(p, path, rate_func=linear))
        self.add(*pk)
        self.run(*anims, rt=self.rest())
        # beat 2: title
        self.beat(2)
        title = T("什么是计算机网络", 88, WHITEC, bold=True)
        sub = T("从零开始 · 由浅入深", 34, AMBER).next_to(title, DOWN, buff=0.4)
        bar = Line(LEFT * 2, RIGHT * 2, stroke_width=6, color=TEAL).next_to(sub, DOWN, buff=0.35)
        self.run(VGroup(net, p1, p2, *pk).animate.set_opacity(0.18), FadeIn(title, scale=1.2), rt=1.0)
        self.run(FadeIn(sub, shift=UP * 0.2), GrowFromCenter(bar), rt=0.8)
        self.run(Rotate(net, PI / 30), rt=self.rest())
        self.finish()


# ------------------------------------------------------------------ 第一章
def lan(center, scale=1.0, n=5, color=TEAL):
    sw = switch(s=0.7).move_to(center)
    devs, links = VGroup(), VGroup()
    for k in range(n):
        a = PI / 2 + k * TAU / n
        pos = center + np.array([np.cos(a) * 1.9, np.sin(a) * 1.35, 0])
        d = (server(s=0.55) if k == 2 else computer(s=0.55, color=color)).move_to(pos)
        devs.add(d)
        links.add(Line(sw.get_center(), d.get_center(), stroke_width=2.5, color=color, stroke_opacity=0.7))
    ring = Ellipse(width=5.2, height=3.9, color=color, stroke_width=2).move_to(center)
    ring.set_stroke(opacity=0.6)
    dash = DashedVMobject(ring, num_dashes=50)
    g = VGroup(links, sw, devs, dash)
    return g.scale(scale, about_point=center)


class C1(ChapterMixin, Scene):
    CID = "c1"

    def construct(self):
        self.setup_chapter()
        self.chapter_intro()
        # beat 0
        self.beat(0)
        a = computer("电脑 A").move_to(LEFT * 3.2 + UP * 0.2)
        b = computer("电脑 B").move_to(RIGHT * 3.2 + UP * 0.2)
        self.run(FadeIn(a, shift=RIGHT), FadeIn(b, shift=LEFT), rt=1.0)
        cable = Line(a[0].get_right(), b[0].get_left(), stroke_width=5, color=AMBER)
        self.run(Create(cable), rt=self.rest())
        # beat 1
        self.beat(1)
        for k in range(2):
            p = packet(TEAL).move_to(cable.get_start())
            q = packet(AMBER).move_to(cable.get_end())
            self.add(p, q)
            self.run(p.animate.move_to(cable.get_end()), q.animate.move_to(cable.get_start()), rt=1.2)
            self.remove(p, q)
        self.run(Indicate(VGroup(a, b, cable), color=TEAL, scale_factor=1.05), rt=self.rest())
        # beat 2
        self.beat(2)
        na = tag("节点", TEAL).next_to(a, DOWN, buff=0.3)
        nb = tag("节点", TEAL).next_to(b, DOWN, buff=0.3)
        ll = tag("链路", AMBER).next_to(cable, UP, buff=0.3)
        self.run(FadeIn(na, shift=UP * 0.3), FadeIn(nb, shift=UP * 0.3), rt=0.8)
        self.run(FadeIn(ll, shift=DOWN * 0.3), cable.animate.set_stroke(width=9), rt=0.8)
        self.run(cable.animate.set_stroke(width=5), Circumscribe(a[0], color=TEAL), Circumscribe(b[0], color=TEAL), rt=self.rest())
        # beat 3: LAN
        self.beat(3)
        self.run(FadeOut(VGroup(a, b, cable, na, nb, ll), scale=0.6), rt=0.7)
        L = lan(ORIGIN + DOWN * 0.1)
        label = tag("局域网 LAN", TEAL, 26).next_to(L, UP, buff=0.05)
        links, sw, devs, dash = L
        self.run(GrowFromCenter(sw), rt=0.5)
        self.run(LaggedStart(*[AnimationGroup(Create(l), FadeIn(d, scale=0.5)) for l, d in zip(links, devs)], lag_ratio=0.25), rt=2.0)
        self.run(Create(dash), FadeIn(label, shift=DOWN * 0.2), rt=self.rest())
        # beat 4: internet
        self.beat(4)
        centers = [np.array(c) for c in [(-4.6, 1.3, 0), (0, 1.5, 0), (4.6, 1.3, 0), (-2.4, -1.5, 0), (2.4, -1.5, 0)]]
        target = VGroup(L, label)
        self.run(target.animate.scale(0.42).move_to(centers[3]), rt=0.9)
        others = [lan(c, 0.42, color=col) for c, col in zip([centers[0], centers[1], centers[2], centers[4]], [AMBER, GREENC, PURPLEC, BLUEC])]
        self.run(LaggedStart(*[FadeIn(o, scale=0.5) for o in others], lag_ratio=0.2), rt=1.2)
        order = [0, 1, 2, 4, 3, 0]
        allc = centers
        wan = VGroup(*[Line(allc[i], allc[j], stroke_width=4, color=AMBER).set_z_index(-1)
                       for i, j in [(0, 1), (1, 2), (0, 3), (3, 4), (4, 2), (1, 3), (1, 4)]])
        head = T("互联网 = 网络的网络", 44, WHITEC, bold=True).move_to(UP * 2.9)
        self.run(LaggedStart(*[Create(w) for w in wan], lag_ratio=0.15), FadeIn(head, shift=DOWN * 0.3), rt=1.6)
        path = poly(*[allc[i] for i in order])
        pk = packet(TEAL, 0.9).move_to(path.get_start())
        self.add(pk)
        self.run(MoveAlongPath(pk, path, rate_func=linear), rt=self.rest())
        self.finish()


# ------------------------------------------------------------------ 第二章
def nic():
    board = RoundedRectangle(corner_radius=0.1, width=3.4, height=1.8).set_fill("#123828", 1).set_stroke(GREENC, 3)
    chip = Square(0.7).set_fill("#0A1A12", 1).set_stroke(GREENC, 2).move_to(board.get_center() + LEFT * 0.6 + UP * 0.1)
    pins = VGroup(*[Line(UP * 0, DOWN * 0.12, stroke_width=3, color="#E8C15A") for _ in range(14)]).arrange(RIGHT, buff=0.12)
    pins.next_to(board, DOWN, buff=0)
    port = Rectangle(width=0.7, height=0.55).set_fill("#9AA7B8", 1).set_stroke(WHITE, 1).move_to(board.get_right() + LEFT * 0.5)
    traces = VGroup(*[Line(chip.get_right(), port.get_left() + UP * dy, stroke_width=2, color=GREENC) for dy in (-0.15, 0, 0.15)])
    return VGroup(board, traces, chip, port, pins)


def idcard():
    c = RoundedRectangle(corner_radius=0.12, width=2.6, height=1.6).set_fill(PANEL, 1).set_stroke(AMBER, 3)
    face = Circle(0.32).set_fill(AMBER, 0.6).set_stroke(width=0).move_to(c.get_left() + RIGHT * 0.6 + UP * 0.1)
    ls = VGroup(*[Line(LEFT * 0.5, RIGHT * 0.5, stroke_width=5, color=GREYC) for _ in range(3)]).arrange(DOWN, buff=0.22)
    ls.move_to(c.get_center() + RIGHT * 0.45)
    return VGroup(c, face, ls)


class C2(ChapterMixin, Scene):
    CID = "c2"

    def construct(self):
        self.setup_chapter()
        self.chapter_intro()
        # beat 0
        self.beat(0)
        devs = VGroup(*[(computer if k % 3 else server)(s=0.6).move_to([np.cos(a) * 4.6, np.sin(a) * 2.0 - 0.3, 0])
                        for k, a in enumerate(np.linspace(PI * 0.05, PI * 0.95, 6))])
        self.run(LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in devs], lag_ratio=0.12), rt=1.2)
        pk = packet(AMBER, 1.3).move_to(DOWN * 0.6)
        q = T("?", 60, AMBER, bold=True).next_to(pk, UP, buff=0.15)
        self.run(FadeIn(pk, scale=0.4), FadeIn(q), rt=0.5)
        for d in [devs[1], devs[4], devs[2]]:
            self.run(pk.animate.move_to(d.get_center() + DOWN * 0.9).scale(0.95), q.animate.next_to(d, DOWN, buff=1.2), rt=0.45)
        word = T("地址", 110, AMBER, bold=True).move_to(DOWN * 0.6)
        self.run(FadeOut(q), pk.animate.move_to(DOWN * 0.6), rt=0.4)
        self.run(ReplacementTransform(pk, word), Flash(word, color=AMBER, line_length=0.5, flash_radius=1.3), rt=0.8)
        self.wait_until(self._end - 0.05)
        # beat 1: MAC
        self.beat(1)
        self.run(FadeOut(devs), FadeOut(word), rt=0.5)
        card = nic().move_to(LEFT * 3.2 + UP * 0.6)
        ctag = T("网卡", 26, GREYC).next_to(card, UP, buff=0.2)
        self.run(DrawBorderThenFill(card), FadeIn(ctag), rt=1.2)
        mac = T("MAC  3C:22:FB:7A:91:0E", 36, GREENC, bold=True).next_to(card, DOWN, buff=0.5)
        self.run(AddTextLetterByLetter(mac), rt=1.6)
        idc = idcard().move_to(RIGHT * 3.4 + UP * 0.6)
        eq = T("≈", 70, WHITEC).move_to((card.get_right() + idc.get_left()) / 2)
        it = T("身份证号 · 全球唯一", 30, AMBER).next_to(idc, DOWN, buff=0.5)
        self.run(FadeIn(eq), FadeIn(idc, shift=LEFT * 0.5), rt=0.8)
        self.run(Write(it), rt=1.0)
        # beat 2: IP changes when moving
        self.beat(2)
        self.run(FadeOut(VGroup(card, ctag, eq, idc, it, mac)), rt=0.5)
        home = RoundedRectangle(corner_radius=0.3, width=5.2, height=3.6).set_stroke(TEAL, 2).move_to(LEFT * 3.4 + DOWN * 0.1)
        office = RoundedRectangle(corner_radius=0.3, width=5.2, height=3.6).set_stroke(PURPLEC, 2).move_to(RIGHT * 3.4 + DOWN * 0.1)
        ht = T("家里的网络", 28, TEAL).next_to(home, UP, buff=0.15)
        ot = T("公司的网络", 28, PURPLEC).next_to(office, UP, buff=0.15)
        lap = computer(s=0.9).move_to(home.get_center() + UP * 0.5)
        ip = T("IP   192.168.1.23", 28, AMBER, bold=True).next_to(lap, DOWN, buff=0.25)
        mc = T("MAC  3C:22:FB:7A:91:0E", 24, GREENC).next_to(ip, DOWN, buff=0.15)
        dev = VGroup(lap, ip, mc)
        self.run(Create(home), Create(office), FadeIn(ht), FadeIn(ot), FadeIn(dev), rt=1.0)
        self.run(dev.animate.move_to(office.get_center() + DOWN * 0.1), rt=1.4, rate_func=rate_functions.ease_in_out_cubic)
        ip2 = T("IP   10.0.8.15", 28, AMBER, bold=True).move_to(ip)
        self.run(Transform(ip, ip2), Flash(ip, color=AMBER), rt=0.7)
        ok = T("MAC 不变", 24, GREENC).next_to(mc, DOWN, buff=0.2)
        self.run(FadeIn(ok, shift=UP * 0.2), Indicate(mc, color=GREENC), rt=self.rest())
        # beat 3: comparison
        self.beat(3)
        self.run(FadeOut(VGroup(home, office, ht, ot, dev, ok)), rt=0.5)
        def col(head, colr, desc, icon):
            box = RoundedRectangle(corner_radius=0.25, width=5.0, height=4.0).set_fill(colr, 0.08).set_stroke(colr, 3)
            h = T(head, 44, colr, bold=True).move_to(box.get_top() + DOWN * 0.6)
            icon.move_to(box.get_center() + UP * 0.05)
            dsc = T(desc, 32, WHITEC).move_to(box.get_bottom() + UP * 0.6)
            return VGroup(box, h, icon, dsc)
        nets = VGroup(*[Ellipse(width=1.3, height=0.8, color=AMBER, stroke_width=3) for _ in range(3)]).arrange(RIGHT, buff=0.2)
        nets[1].set_fill(AMBER, 0.5)
        left = col("IP 地址", AMBER, "送到哪个网络", nets).move_to(LEFT * 3.1 + DOWN * 0.1)
        dv = VGroup(*[computer(s=0.42) for _ in range(3)]).arrange(RIGHT, buff=0.25)
        dv[1][0].set_fill(GREENC, 0.4)
        right = col("MAC 地址", GREENC, "交给哪台设备", dv).move_to(RIGHT * 3.1 + DOWN * 0.1)
        self.run(FadeIn(left, shift=RIGHT * 0.5), rt=0.9)
        self.run(FadeIn(right, shift=LEFT * 0.5), rt=0.9)
        self.run(Indicate(nets[1], color=AMBER), Indicate(dv[1], color=GREENC), rt=self.rest())
        # beat 4: ARP
        self.beat(4)
        self.run(FadeOut(left), FadeOut(right), rt=0.5)
        sw = switch(s=0.8).move_to(DOWN * 0.2)
        spots = [LEFT * 5 + DOWN * 0.2, LEFT * 2.6 + UP * 2.0, RIGHT * 2.6 + UP * 2.0, RIGHT * 5 + DOWN * 0.2, LEFT * 2.6 + DOWN * 1.85, RIGHT * 2.6 + DOWN * 1.85]
        ips = ["192.168.1.2", "192.168.1.5", "192.168.1.8", "192.168.1.9", "192.168.1.12", "192.168.1.30"]
        pcs = VGroup(*[computer(s=0.55, color=TEAL if k else AMBER).move_to(p) for k, p in enumerate(spots)])
        lbl = VGroup(*[T(ip, 18, GREYC).next_to(pc, DOWN, buff=0.08) for ip, pc in zip(ips, pcs)])
        wires = VGroup(*[Line(sw.get_center(), pc.get_center(), stroke_width=2, color=BLUEC, stroke_opacity=0.6).set_z_index(-1) for pc in pcs])
        self.run(FadeIn(sw), LaggedStart(*[Create(w) for w in wires]), FadeIn(pcs), FadeIn(lbl), rt=1.2)
        ask = bubble("谁是 192.168.1.8？", size=22, stroke=AMBER).next_to(pcs[0], UP, buff=0.25)
        self.run(FadeIn(ask, scale=0.6), rt=0.6)
        rings = [Circle(radius=0.3, color=AMBER, stroke_width=4).move_to(pcs[0]) for _ in range(3)]
        self.run(LaggedStart(*[r.animate.scale(30).set_stroke(opacity=0) for r in rings], lag_ratio=0.25),
                 LaggedStart(*[Indicate(pc, color=AMBER, scale_factor=1.1) for pc in pcs[1:]], lag_ratio=0.15), rt=2.2)
        for r in rings:
            self.remove(r)
        rep = bubble("是我！MAC 9A:4F:01:C2:77:10", size=20, stroke=GREENC).next_to(pcs[2], UP, buff=0.2)
        self.run(FadeIn(rep, scale=0.6), pcs[2][0].animate.set_stroke(GREENC, 5), rt=0.7)
        back = poly(pcs[2].get_center(), sw.get_center(), pcs[0].get_center())
        pk = packet(GREENC).move_to(back.get_start())
        self.add(pk)
        self.run(MoveAlongPath(pk, back), rt=min(1.4, self.rest()))
        self.finish()


# ------------------------------------------------------------------ 第三章 (3D)
LAYERS = [("链路层", "以太网 · Wi-Fi", BLUEC), ("网络层", "IP", GREENC), ("传输层", "TCP · UDP", TEAL), ("应用层", "HTTP · 邮件", AMBER)]


class C3(ChapterMixin, ThreeDScene):
    CID = "c3"

    def slab(self, color, x, z):
        return Prism(dimensions=[3.0, 2.2, 0.2]).set_fill(color, 0.35).set_stroke(color, 1.5, opacity=0.9).move_to([x, 0, z])

    def construct(self):
        self.setup_chapter()
        self.set_camera_orientation(phi=64 * DEGREES, theta=-72 * DEGREES, zoom=0.92)
        self.chapter_intro()
        zs = [-1.35 + k * 0.9 for k in range(4)]
        L = VGroup(*[self.slab(c, -2.3, z) for (_, _, c), z in zip(LAYERS, zs)])
        R = VGroup(*[self.slab(c, 2.3, z) for (_, _, c), z in zip(LAYERS, zs)])
        # beat 0
        self.beat(0)
        self.run(LaggedStart(*[FadeIn(s, shift=IN * 1.5) for s in L], lag_ratio=0.3), rt=2.0)
        self.run(LaggedStart(*[FadeIn(s, shift=IN * 1.5) for s in R], lag_ratio=0.3), rt=1.6)
        cap_l = T("发送方", 30, WHITEC, bold=True)
        cap_r = T("接收方", 30, WHITEC, bold=True)
        for c, x in ((cap_l, -2.3), (cap_r, 2.3)):
            c.rotate(PI / 2, RIGHT).rotate(-18 * DEGREES, OUT).move_to([x, 0, zs[-1] + 0.85])
        wire = Line([-2.3, 0, zs[0]], [2.3, 0, zs[0]], stroke_width=5, color=BLUEC)
        self.run(FadeIn(cap_l), FadeIn(cap_r), Create(wire), rt=self.rest())
        # beat 1: names
        self.beat(1)
        names = VGroup()
        for (n, _, c), z in zip(LAYERS, zs):
            t = T(n, 28, c, bold=True).rotate(PI / 2, RIGHT).rotate(-18 * DEGREES, OUT)
            t.move_to([-4.55, 0, z])
            names.add(t)
        self.run(LaggedStart(*[AnimationGroup(FadeIn(t, shift=RIGHT * 0.3), s.animate.set_fill(opacity=0.6)) for t, s in zip(names, L)], lag_ratio=0.35), rt=2.4)
        self.move_camera(theta=-60 * DEGREES, phi=68 * DEGREES, run_time=max(1 / 30, self.rest()))
        # beat 2: application
        self.beat(2)
        app_t = T(LAYERS[3][1], 26, WHITEC).rotate(PI / 2, RIGHT).rotate(-18 * DEGREES, OUT).move_to([-2.3, 0, zs[3] + 0.38])
        self.run(L[3].animate.set_fill(opacity=0.95), *[s.animate.set_fill(opacity=0.2) for s in L[:3]], FadeIn(app_t, shift=OUT * 0.3), rt=1.0)
        self.run(Indicate(names[3], color=AMBER), rt=self.rest())
        # beat 3: the rest
        self.beat(3)
        protos = []
        each = self.rest() / 3
        for k in (2, 1, 0):
            pt = T(LAYERS[k][1], 26, WHITEC).rotate(PI / 2, RIGHT).rotate(-18 * DEGREES, OUT).move_to([-2.3, 0, zs[k] + 0.38])
            protos.append(pt)
            self.run(L[k].animate.set_fill(opacity=0.95), L[k + 1].animate.set_fill(opacity=0.35), FadeIn(pt, shift=OUT * 0.3), rt=each)
        # beat 4: encapsulation going down (packet drops through the gap between stacks)
        self.beat(4)
        self.run(FadeOut(app_t), *[FadeOut(p) for p in protos], L[0].animate.set_fill(opacity=0.35), rt=0.5)
        X, Y = 0.0, 0.0
        data = Prism(dimensions=[0.6, 0.6, 0.6]).set_fill(AMBER, 1).set_stroke(WHITE, 1).move_to([X, Y, zs[3] + 0.7])
        items = [("数据", AMBER), ("+ TCP 头", TEAL), ("+ IP 头", GREENC), ("+ 帧头", BLUEC)]
        legend = VGroup(*[VGroup(Square(0.26).set_fill(c, 1).set_stroke(width=0), T(t, 28, c, bold=True)).arrange(RIGHT, buff=0.18)
                          for t, c in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_corner(UR, buff=0.6).shift(DOWN * 0.4)
        lbox = SurroundingRectangle(legend, buff=0.25, corner_radius=0.15).set_fill(PANEL, 0.85).set_stroke(GREYC, 1)
        for m in legend[1:]:
            m.set_opacity(0)
        self.add_fixed_in_frame_mobjects(lbox, legend)
        self.run(FadeIn(data, shift=IN), rt=0.6)
        shells = []
        step = (self.rest() - 0.1) / 3
        for k, li in enumerate((2, 1, 0)):
            size = 0.9 + 0.28 * k
            col = LAYERS[li][2]
            sh = Prism(dimensions=[size, size, size]).set_fill(col, 0.25).set_stroke(col, 2.5).move_to([X, Y, zs[li]])
            self.run(VGroup(data, *shells).animate.move_to([X, Y, zs[li]]), rt=step * 0.45)
            self.run(FadeIn(sh, scale=1.6), legend[k + 1].animate.set_opacity(1), L[li].animate.set_fill(opacity=0.8), rt=step * 0.55)
            shells.append(sh)
        # beat 5: across and unwrap, bottom-up on the receiver
        self.beat(5)
        d5 = self.rest()
        RX, RY = 2.3, -1.45
        self.move_camera(theta=-92 * DEGREES, run_time=d5 * 0.28,
                         added_anims=[VGroup(data, *shells).animate.move_to([RX, RY, zs[0]]), R[0].animate.set_fill(opacity=0.85)])
        step = (self.rest() - 0.6) / 3
        remaining = list(shells)
        for k in range(3):
            outer = remaining.pop()
            self.play(FadeOut(outer, scale=1.5), legend[3 - k].animate.set_opacity(0.2), run_time=step * 0.45)
            self.play(VGroup(data, *remaining).animate.move_to([RX, RY, zs[k + 1]]), R[k + 1].animate.set_fill(opacity=0.85), run_time=step * 0.55)
        self.run(Indicate(data, color=AMBER, scale_factor=1.3), Indicate(legend[0], color=AMBER), rt=self.rest())
        self.finish()


# ------------------------------------------------------------------ 第四章
class C4(ChapterMixin, Scene):
    CID = "c4"

    def construct(self):
        self.setup_chapter()
        self.chapter_intro()
        # beat 0
        self.beat(0)
        sw = switch("交换机", s=1.1).move_to(LEFT * 3.0 + DOWN * 0.1)
        names = ["A", "B", "C", "D"]
        spots = [LEFT * 5.6 + UP * 1.8, LEFT * 0.4 + UP * 1.8, LEFT * 5.6 + DOWN * 2.0, LEFT * 0.4 + DOWN * 2.0]
        pcs = VGroup(*[computer(f"电脑 {n}", s=0.6).move_to(p) for n, p in zip(names, spots)])
        ports = sw[1]
        wires = VGroup(*[Line(ports[k].get_center(), pcs[k][0].get_center(), stroke_width=2.5, color=BLUEC).set_z_index(-1) for k in range(4)])
        self.run(GrowFromCenter(sw), rt=0.6)
        self.run(LaggedStart(*[AnimationGroup(Create(w), FadeIn(p, scale=0.6)) for w, p in zip(wires, pcs)], lag_ratio=0.2), rt=self.rest())
        # beat 1: MAC table + targeted delivery
        self.beat(1)
        rows = [("端口", "MAC 地址")] + [(str(k + 1), f"{n}{n}:{k}1:5E:{k}C:2{k}:0{n}") for k, n in enumerate(names)]
        tbl = VGroup()
        for r, (p, m) in enumerate(rows):
            c1 = T(p, 26, TEAL if r else GREYC, bold=r == 0)
            c2 = T(m, 26, WHITEC if r else GREYC, bold=r == 0)
            row = VGroup(c1, c2)
            c1.move_to([3.0, 1.9 - r * 0.62, 0])
            c2.move_to([5.2, 1.9 - r * 0.62, 0])
            tbl.add(row)
        frame = RoundedRectangle(corner_radius=0.15, width=4.8, height=3.5).set_fill(PANEL, 0.9).set_stroke(BLUEC, 2).move_to([4.3, 0.65, 0])
        ttl = T("MAC 地址表", 26, BLUEC, bold=True).next_to(frame, UP, buff=0.15)
        self.run(FadeIn(frame), FadeIn(ttl), FadeIn(tbl[0]), rt=0.6)
        self.run(LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in tbl[1:]], lag_ratio=0.3), rt=1.8)
        pk = packet(AMBER).move_to(pcs[0][0])
        self.add(pk)
        self.run(pk.animate.move_to(ports[0]), rt=0.7)
        hl = SurroundingRectangle(tbl[3], color=AMBER, buff=0.08)
        self.run(Create(hl), rt=0.5)
        self.run(pk.animate.move_to(pcs[2][0]), wires[2].animate.set_stroke(AMBER, 5), rt=0.8)
        self.run(Indicate(pcs[2], color=AMBER), rt=self.rest())
        # beat 2: routers
        self.beat(2)
        self.run(FadeOut(VGroup(sw, pcs, wires, frame, ttl, tbl, hl, pk), shift=LEFT * 3), rt=0.8)
        rp = {"R1": (-3.4, 0.2), "R2": (-1.2, 2.0), "R3": (-0.8, -1.4), "R4": (1.6, 1.6), "R5": (2.2, -1.0), "R6": (4.2, 0.6)}
        R = {k: router(k, s=0.85).move_to([x, y, 0]) for k, (x, y) in rp.items()}
        links = [("R1", "R2"), ("R1", "R3"), ("R2", "R4"), ("R3", "R4"), ("R3", "R5"), ("R4", "R6"), ("R5", "R6"), ("R2", "R3")]
        E = {(a, b): Line(R[a][0].get_center(), R[b][0].get_center(), stroke_width=3, color=GREYC, stroke_opacity=0.6).set_z_index(-1) for a, b in links}
        src = computer("你的电脑", s=0.7).move_to([-6.0, 0.2, 0])
        dst = server("目标服务器", s=0.8).move_to([6.2, 0.6, 0])
        e1 = Line(src[0].get_center(), R["R1"][0].get_center(), stroke_width=3, color=GREYC).set_z_index(-1)
        e2 = Line(R["R6"][0].get_center(), dst[0].get_center(), stroke_width=3, color=GREYC).set_z_index(-1)
        self.run(LaggedStart(*[FadeIn(r, scale=0.5) for r in R.values()], lag_ratio=0.1), FadeIn(src), FadeIn(dst), rt=1.0)
        self.run(*[Create(e) for e in E.values()], Create(e1), Create(e2), rt=self.rest())
        # beat 3: routing table
        self.beat(3)
        rt_rows = [("目的网络", "下一跳"), ("10.0.0.0/8", "R2"), ("203.0.113.0/24", "R3"), ("0.0.0.0/0", "R2")]
        box = RoundedRectangle(corner_radius=0.15, width=4.0, height=2.0).set_fill(PANEL, 0.95).set_stroke(AMBER, 2).move_to([4.9, -1.75, 0])
        tb = VGroup()
        for r, (a, b) in enumerate(rt_rows):
            ca = T(a, 20, GREYC if r == 0 else WHITEC, bold=r == 0).move_to(box.get_top() + DOWN * (0.33 + r * 0.44) + LEFT * 0.65)
            cb = T(b, 20, GREYC if r == 0 else AMBER, bold=r == 0).move_to(box.get_top() + DOWN * (0.33 + r * 0.44) + RIGHT * 1.35)
            tb.add(VGroup(ca, cb))
        cap = T("R1 的路由表", 22, AMBER).next_to(box, UP, buff=0.1).align_to(box, LEFT)
        dest_ip = tag("目的 IP：203.0.113.7", AMBER, 24).move_to([0.5, 3.0, 0])
        self.run(FadeIn(dest_ip, shift=DOWN * 0.2), Indicate(R["R1"], color=AMBER), rt=0.9)
        self.run(FadeIn(box), FadeIn(cap), LaggedStart(*[FadeIn(r) for r in tb], lag_ratio=0.2), rt=1.4)
        hl = SurroundingRectangle(tb[2], color=GREENC, buff=0.06)
        self.run(Create(hl), rt=0.6)
        self.run(E[("R1", "R3")].animate.set_stroke(GREENC, 6, opacity=1), Indicate(R["R3"], color=GREENC), rt=self.rest())
        # beat 4: hop by hop
        self.beat(4)
        self.run(FadeOut(VGroup(box, cap, tb, hl)), rt=0.4)
        route = [src[0].get_center(), R["R1"][0].get_center(), R["R3"][0].get_center(), R["R5"][0].get_center(), R["R6"][0].get_center(), dst[0].get_center()]
        hop = T("跳数：0", 30, GREENC, bold=True).move_to([0, -3.0 + 0.45, 0]).to_edge(RIGHT, buff=0.6)
        self.run(FadeIn(hop), rt=0.3)
        pk = packet(GREENC, 1.1).move_to(route[0])
        self.add(pk)
        step = self.rest() / (len(route) - 1) * 0.92
        segs = [e1, E[("R1", "R3")], E[("R3", "R5")], E[("R5", "R6")], e2]
        for k in range(1, len(route)):
            new = T(f"跳数：{min(k, 4)}", 30, GREENC, bold=True).move_to(hop)
            self.run(pk.animate.move_to(route[k]), segs[k - 1].animate.set_stroke(GREENC, 6, opacity=1),
                     Transform(hop, new) if k <= 4 else Indicate(dst, color=GREENC), rt=step)
        self.finish()


# ------------------------------------------------------------------ 第五章
def browser(w=5.4, h=3.4):
    win = RoundedRectangle(corner_radius=0.15, width=w, height=h).set_fill(PANEL, 1).set_stroke(TEAL, 2)
    bar = Rectangle(width=w, height=0.5).set_fill("#1E2C4A", 1).set_stroke(width=0).align_to(win, UP)
    dots = VGroup(*[Dot(radius=0.06, color=c) for c in (REDC, AMBER, GREENC)]).arrange(RIGHT, buff=0.1).move_to(bar.get_left() + RIGHT * 0.4)
    addr = RoundedRectangle(corner_radius=0.12, width=w - 1.3, height=0.32).set_fill(BG, 1).set_stroke(GREYC, 1).move_to(bar.get_center() + RIGHT * 0.35)
    return VGroup(win, bar, dots, addr)


def book():
    l = Polygon([-1.2, -0.8, 0], [0, -0.6, 0], [0, 0.9, 0], [-1.2, 0.7, 0]).set_fill(PANEL, 1).set_stroke(AMBER, 3)
    r = Polygon([1.2, -0.8, 0], [0, -0.6, 0], [0, 0.9, 0], [1.2, 0.7, 0]).set_fill(PANEL, 1).set_stroke(AMBER, 3)
    lines = VGroup(*[Line([0.2, 0.45 - k * 0.3, 0], [1.0, 0.5 - k * 0.3, 0], stroke_width=3, color=GREYC) for k in range(4)],
                   *[Line([-1.0, 0.5 - k * 0.3, 0], [-0.2, 0.45 - k * 0.3, 0], stroke_width=3, color=GREYC) for k in range(4)])
    return VGroup(l, r, lines)


class C5(ChapterMixin, Scene):
    CID = "c5"

    def construct(self):
        self.setup_chapter()
        self.chapter_intro()
        # beat 0
        self.beat(0)
        br = browser().move_to(LEFT * 2.6 + UP * 0.4)
        self.run(FadeIn(br, shift=UP * 0.3), rt=0.7)
        url = T("www.example.com", 24, WHITEC).move_to(br[3]).align_to(br[3], LEFT).shift(RIGHT * 0.15)
        self.run(AddTextLetterByLetter(url), rt=1.4)
        num = T("93.184.215.14", 40, GREYC, bold=True).move_to(RIGHT * 3.6 + UP * 0.4)
        qm = T("？", 60, AMBER, bold=True).next_to(num, RIGHT, buff=0.1)
        arr = Arrow(br.get_right(), num.get_left(), color=GREYC, buff=0.25)
        self.run(GrowArrow(arr), FadeIn(num), FadeIn(qm, scale=1.5), rt=1.0)
        self.run(Wiggle(qm), rt=self.rest())
        # beat 1: phonebook
        self.beat(1)
        brg = VGroup(br, url)
        self.run(FadeOut(VGroup(arr, num, qm)), brg.animate.scale(0.6).to_edge(LEFT, buff=0.4).shift(UP * 0.4), rt=0.6)
        bk = book().scale(1.3).move_to(RIGHT * 1.6 + UP * 0.6)
        dns = T("DNS", 60, AMBER, bold=True).next_to(bk, UP, buff=0.3)
        entry = T("example.com  →  93.184.215.14", 28, WHITEC).next_to(bk, DOWN, buff=0.4)
        self.run(DrawBorderThenFill(bk), Write(dns), rt=1.0)
        self.run(FadeIn(entry, shift=UP * 0.2), rt=self.rest())
        # beat 2: recursive lookup
        self.beat(2)
        self.run(FadeOut(VGroup(bk, dns, entry)), rt=0.4)
        loc = server("本地 DNS", TEAL, 0.8).move_to(LEFT * 1.6 + DOWN * 0.2)
        root = server("根服务器", PURPLEC, 0.8).move_to(RIGHT * 3.0 + UP * 2.0)
        tld = server(".com 顶级域", BLUEC, 0.8).move_to(RIGHT * 4.6 + DOWN * 0.2)
        auth = server("权威服务器", GREENC, 0.8).move_to(RIGHT * 3.0 + DOWN * 1.85)
        self.run(LaggedStart(*[FadeIn(s, scale=0.6) for s in (loc, root, tld, auth)], lag_ratio=0.15), rt=0.9)
        def hop(a, b, txt, col, rt):
            ar = Arrow(a, b, buff=0.6, color=col, stroke_width=5)
            p = packet(col, 0.8).move_to(ar.get_start())
            self.add(p)
            self.run(GrowArrow(ar), p.animate.move_to(ar.get_end()), rt=rt)
            self.remove(p)
            note = None
            if txt:
                note = bubble(txt, size=20, stroke=col).next_to(ar.get_center(), UP if a[1] <= b[1] else DOWN, buff=0.1)
                self.run(FadeIn(note, scale=0.7), rt=0.35)
            return VGroup(ar, *( [note] if note else []))
        d = self.rest()
        k = (d - 1.2) / 3
        h1 = hop(br.get_center(), loc[0].get_center(), "", TEAL, k * 0.8)
        h2 = hop(loc[0].get_center(), root[0].get_center(), "去问 .com", PURPLEC, k)
        h3 = hop(loc[0].get_center(), tld[0].get_center(), "去问权威服务器", BLUEC, k)
        self.hops = VGroup(h1, h2, h3)
        # beat 3: authoritative answer
        self.beat(3)
        h4 = hop(loc[0].get_center(), auth[0].get_center(), "", GREENC, 1.0)
        ans = tag("93.184.215.14", GREENC, 26).next_to(auth, LEFT, buff=0.4)
        self.run(FadeIn(ans, shift=LEFT * 0.3), rt=0.6)
        self.run(ans.animate.next_to(loc, UP, buff=0.3), rt=1.0)
        ip_in_bar = T("93.184.215.14", 22, GREENC, bold=True).move_to(br[3])
        self.run(ans.animate.move_to(br[3]).set_opacity(0), FadeOut(url), FadeIn(ip_in_bar), rt=1.0)
        self.run(Indicate(ip_in_bar, color=GREENC), rt=self.rest())
        # beat 4: cache
        self.beat(4)
        cache = tag("缓存：example.com → 93.184.215.14", AMBER, 22).next_to(loc, DOWN, buff=0.55)
        self.run(FadeOut(VGroup(self.hops, h4)), root.animate.set_opacity(0.3), tld.animate.set_opacity(0.3), auth.animate.set_opacity(0.3),
                 FadeIn(cache, shift=UP * 0.2), rt=1.0)
        p = packet(AMBER, 0.8).move_to(br.get_center())
        self.add(p)
        self.run(p.animate.move_to(loc[0].get_center()), rt=0.6)
        self.run(Indicate(cache, color=AMBER), rt=0.5)
        self.run(p.animate.move_to(br.get_center()), rt=0.5)
        fast = T("第二次：直接命中缓存", 30, AMBER, bold=True).move_to(RIGHT * 1.2 + UP * 2.6)
        self.run(FadeIn(fast, shift=LEFT * 0.3), FadeOut(p), rt=self.rest())
        self.finish()


# ------------------------------------------------------------------ 第六章
class C6(ChapterMixin, Scene):
    CID = "c6"

    def lane(self, x0, x1, y, col, name):
        s = computer(s=0.5, color=col).move_to([x0, y, 0])
        r = computer(s=0.5, color=col).move_to([x1, y, 0])
        ln = DashedLine(s.get_right(), r.get_left(), color=GREYC, stroke_width=2)
        return VGroup(s, r, ln)

    def construct(self):
        self.setup_chapter()
        self.chapter_intro()
        # beat 0
        self.beat(0)
        div = DashedLine(UP * 2.9, DOWN * 2.8, color=GREYC)
        tl = T("TCP", 64, TEAL, bold=True).move_to(LEFT * 3.5 + UP * 2.4)
        tr = T("UDP", 64, AMBER, bold=True).move_to(RIGHT * 3.5 + UP * 2.4)
        self.run(Create(div), rt=0.6)
        self.run(FadeIn(tl, shift=RIGHT * 0.4), FadeIn(tr, shift=LEFT * 0.4), rt=self.rest())
        # beat 1: TCP reliability
        self.beat(1)
        ln = self.lane(-6.2, -0.8, 0.6, TEAL, "")
        self.run(FadeIn(ln), rt=0.5)
        y = 0.6
        rec = []
        pk = [packet(TEAL, 0.9, str(k)).move_to([-5.6, y, 0]) for k in (1, 2, 3, 4)]
        slots = [[-2.9 + (k - 1) * 0.55, -0.6, 0] for k in (1, 2, 3, 4)]
        d = self.rest()
        st = (d - 0.6) / 6
        for k in (0, 1, 2, 3):
            self.add(pk[k])
            if k == 1:
                self.run(pk[k].animate.move_to([-3.6, y, 0]), rt=st * 0.6)
                x = Cross(pk[k], stroke_color=REDC, stroke_width=5)
                self.run(FadeIn(x), pk[k].animate.set_opacity(0.2), rt=st * 0.4)
                self.remove(x, pk[k])
            else:
                self.run(pk[k].animate.move_to([-1.3, y, 0]), rt=st * 0.6)
                self.run(pk[k].animate.move_to(slots[k]), rt=st * 0.3)
        re = packet(REDC, 0.9, "2").move_to([-5.6, y, 0])
        rl = T("重传", 22, REDC).next_to(re, UP, buff=0.1)
        self.add(re)
        self.run(re.animate.move_to([-1.3, y, 0]), rl.animate.next_to([-1.3, y, 0], UP, buff=0.35), rt=st)
        self.run(re.animate.move_to(slots[1]), FadeOut(rl), rt=st * 0.5)
        tags = VGroup(*[tag(s, TEAL, 20) for s in ("有连接", "按顺序", "会重传", "可靠")]).arrange(RIGHT, buff=0.15).move_to([-3.5, -1.8, 0])
        self.run(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags], lag_ratio=0.2), rt=self.rest())
        self.tcp_group = VGroup(ln, *[pk[k] for k in (0, 2, 3)], re, tags)
        # beat 2: switch to sequence diagram
        self.beat(2)
        self.run(FadeOut(VGroup(self.tcp_group, div, tl, tr)), rt=0.6)
        cl = computer("客户端", s=0.7).move_to([-3.6, 2.2, 0])
        sv = server("服务器", s=0.75).move_to([3.6, 2.2, 0])
        lc = Line([-3.6, 1.25, 0], [-3.6, -2.6, 0], color=TEAL, stroke_width=3)
        ls = Line([3.6, 1.25, 0], [3.6, -2.6, 0], color=PURPLEC, stroke_width=3)
        title = T("三次握手", 40, WHITEC, bold=True).move_to(UP * 2.6)
        self.run(FadeIn(cl), FadeIn(sv), Create(lc), Create(ls), FadeIn(title), rt=self.rest())
        # beat 3: SYN / SYN-ACK / ACK
        self.beat(3)
        each = self.rest() / 3
        msgs = [("SYN", "我想连接", TEAL, -3.6, 3.6, 0.9, 0.0),
                ("SYN + ACK", "收到，我也准备好了", PURPLEC, 3.6, -3.6, -0.2, -1.1),
                ("ACK", "好，开始吧", GREENC, -3.6, 3.6, -1.3, -2.2)]
        for name, say, col, xa, xb, ya, yb in msgs:
            ar = Arrow([xa, ya, 0], [xb, yb, 0], buff=0.05, color=col, stroke_width=5)
            lb = T(name, 26, col, bold=True).move_to(ar.get_center()).shift(UP * 0.32)
            bub = bubble(say, size=20, stroke=col).next_to([xa, ya, 0], LEFT if xa < 0 else RIGHT, buff=0.15)
            self.run(GrowArrow(ar), FadeIn(lb), FadeIn(bub, scale=0.7), rt=each * 0.55)
            self.wait(max(1 / 30, each * 0.42))
        done = tag("连接建立 ✓", GREENC, 26).move_to([0, 1.85, 0])
        self.add(done)
        self.hs = VGroup(cl, sv, lc, ls, title)
        # beat 4: UDP
        self.beat(4)
        self.clear()
        self.add(bg_grid())
        self.pin(self.header, self._sub)
        tr2 = T("UDP", 64, AMBER, bold=True).move_to(UP * 2.3)
        snd = computer(s=0.6, color=AMBER).move_to([-5.2, 0.2, 0])
        rcvs = VGroup(*[computer(s=0.5, color=AMBER).move_to([4.8, y, 0]) for y in (1.4, 0.2, -1.0)])
        self.run(FadeIn(tr2), FadeIn(snd), FadeIn(rcvs), rt=0.7)
        rng = random.Random(3)
        d = self.rest() - 1.0
        anims = []
        self.udp_pk = VGroup()
        for k in range(9):
            tgt = rcvs[k % 3].get_center()
            p = packet(AMBER, 0.7).move_to(snd.get_center())
            self.udp_pk.add(p)
            lost = k in (3, 7)
            end = tgt if not lost else (snd.get_center() + tgt) / 2 + DOWN * 0.4
            a = p.animate(rate_func=linear).move_to(end)
            if lost:
                a = Succession(p.animate(rate_func=linear).move_to(end), FadeOut(p, scale=0.2))
            anims.append(a)
        self.run(LaggedStart(*anims, lag_ratio=0.18), rt=d)
        tags = VGroup(*[tag(s, AMBER, 20) for s in ("无连接", "直接发", "快", "不保证送达")]).arrange(RIGHT, buff=0.15).move_to([0, -1.9, 0])
        self.run(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags], lag_ratio=0.2), rt=self.rest())
        # beat 5: use cases
        self.beat(5)
        self.run(FadeOut(VGroup(tr2, snd, rcvs, tags, self.udp_pk)), rt=0.5)
        lt = VGroup(T("TCP", 50, TEAL, bold=True), *[tag(s, TEAL, 26) for s in ("网页", "文件下载", "邮件")]).arrange(DOWN, buff=0.3).move_to(LEFT * 3.2)
        rt_ = VGroup(T("UDP", 50, AMBER, bold=True), *[tag(s, AMBER, 26) for s in ("直播", "在线游戏", "语音通话")]).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.2)
        vs = T("VS", 44, GREYC, bold=True)
        self.run(FadeIn(lt[0], shift=RIGHT), FadeIn(rt_[0], shift=LEFT), FadeIn(vs, scale=2), rt=0.7)
        self.run(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in list(lt[1:]) + list(rt_[1:])], lag_ratio=0.15), rt=self.rest())
        self.finish()


# ------------------------------------------------------------------ 第七章
class C7(ChapterMixin, Scene):
    CID = "c7"

    def construct(self):
        self.setup_chapter()
        self.chapter_intro()
        # beat 0: timeline
        self.beat(0)
        steps = ["DNS 解析", "TCP 握手", "HTTP 请求", "返回 · 渲染"]
        xs = [-4.8, -1.6, 1.6, 4.8]
        y = 2.1
        axis = Line([-5.8, y, 0], [5.8, y, 0], color=GREYC, stroke_width=3)
        nodes = VGroup(*[Circle(0.22).set_fill(BG, 1).set_stroke(GREYC, 3).move_to([x, y, 0]) for x in xs])
        labels = VGroup(*[T(f"{k + 1}  {s}", 24, GREYC).next_to(n, UP, buff=0.2) for k, (s, n) in enumerate(zip(steps, nodes))])
        self.run(Create(axis), rt=0.8)
        self.run(LaggedStart(*[AnimationGroup(GrowFromCenter(n), FadeIn(l, shift=DOWN * 0.2)) for n, l in zip(nodes, labels)], lag_ratio=0.25), rt=self.rest())

        def light(k):
            return AnimationGroup(nodes[k].animate.set_fill(AMBER, 1).set_stroke(AMBER), labels[k].animate.set_color(WHITEC))
        prog = Line([-5.8, y, 0], [-5.8 + 0.001, y, 0], color=AMBER, stroke_width=5)
        self.add(prog)

        def progress(k):
            return prog.animate.put_start_and_end_on([-5.8, y, 0], [xs[k], y, 0])
        stage = VGroup()
        # beat 1
        self.beat(1)
        self.run(light(0), progress(0), rt=0.7)
        a = T("www.example.com", 40, WHITEC).move_to(DOWN * 0.3)
        b = T("93.184.215.14", 48, GREENC, bold=True).move_to(DOWN * 0.3)
        self.run(FadeIn(a, shift=UP * 0.3), rt=0.6)
        self.run(ReplacementTransform(a, b), rt=1.0)
        stage = VGroup(b)
        self.wait_until(self._end - 0.05)
        # beat 2
        self.beat(2)
        self.run(FadeOut(stage), light(1), progress(1), rt=0.7)
        c = computer("浏览器", s=0.7).move_to([-3.6, -0.3, 0])
        s = server("服务器", s=0.75).move_to([3.6, -0.3, 0])
        self.run(FadeIn(c), FadeIn(s), rt=0.5)
        arrows = VGroup()
        for k, (col, rev) in enumerate([(TEAL, False), (PURPLEC, True), (GREENC, False)]):
            yy = 0.6 - k * 0.6
            p0, p1 = [-2.7, yy, 0], [2.7, yy - 0.3, 0]
            ar = Arrow(p1, p0, color=col, buff=0, stroke_width=4) if rev else Arrow(p0, p1, color=col, buff=0, stroke_width=4)
            arrows.add(ar)
            self.run(GrowArrow(ar), rt=0.55)
        lk = lock(s=1.3).move_to([0, -1.9, 0])
        lt = T("HTTPS：协商加密", 26, GREENC).next_to(lk, RIGHT, buff=0.25)
        self.run(FadeIn(lk, scale=1.6), FadeIn(lt), rt=0.8)
        self.run(Indicate(lk, color=GREENC), rt=self.rest())
        stage = VGroup(c, s, arrows, lk, lt)
        # beat 3: request encapsulated into packets
        self.beat(3)
        self.run(FadeOut(stage), light(2), progress(2), rt=0.7)
        req = tag("GET /index.html", TEAL, 34).move_to(DOWN * 0.2)
        self.run(FadeIn(req, scale=0.8), rt=0.6)
        pkts = VGroup()
        for k in range(4):
            body = Rectangle(width=1.0, height=0.6).set_fill(AMBER, 0.9).set_stroke(width=0)
            h1 = Rectangle(width=0.22, height=0.6).set_fill(TEAL, 1).set_stroke(width=0).next_to(body, LEFT, buff=0)
            h2 = Rectangle(width=0.22, height=0.6).set_fill(GREENC, 1).set_stroke(width=0).next_to(h1, LEFT, buff=0)
            h3 = Rectangle(width=0.22, height=0.6).set_fill(BLUEC, 1).set_stroke(width=0).next_to(h2, LEFT, buff=0)
            pkts.add(VGroup(h3, h2, h1, body))
        pkts.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.2)
        self.run(ReplacementTransform(VGroup(req), pkts[0].copy().set_opacity(0)), LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in pkts], lag_ratio=0.2), rt=1.4)
        legend = VGroup(*[VGroup(Square(0.2).set_fill(c, 1).set_stroke(width=0), T(n, 20, GREYC)).arrange(RIGHT, buff=0.1)
                          for c, n in ((BLUEC, "帧头"), (GREENC, "IP 头"), (TEAL, "TCP 头"), (AMBER, "HTTP 数据"))]).arrange(RIGHT, buff=0.4).next_to(pkts, DOWN, buff=0.45)
        self.run(FadeIn(legend), rt=self.rest())
        # beat 4: journey
        self.beat(4)
        self.run(FadeOut(legend), pkts.animate.scale(0.45).move_to([-5.6, 0.2, 0]), rt=0.6)
        hosts = [computer("你的电脑", s=0.6).move_to([-5.6, -0.9, 0]), switch("交换机", s=0.6).move_to([-2.8, -0.9, 0]),
                 router("路由器", s=0.75).move_to([-0.2, -0.9, 0]), router("路由器", s=0.75).move_to([2.4, -0.9, 0]),
                 server("服务器", s=0.7).move_to([5.3, -0.9, 0])]
        ctr = [h[0].get_center() for h in hosts]
        wires = VGroup(*[Line(ctr[k], ctr[k + 1], color=GREYC, stroke_width=3).set_z_index(-1) for k in range(4)])
        self.run(LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in hosts], lag_ratio=0.12), Create(wires), rt=1.0)
        self.run(pkts.animate.move_to(ctr[0]), rt=0.4)
        path = poly(*ctr)
        movers = [p for p in pkts]
        self.run(LaggedStart(*[MoveAlongPath(p, path.copy(), rate_func=linear) for p in movers], lag_ratio=0.15),
                 wires.animate.set_stroke(AMBER, 5), rt=self.rest())
        stage = VGroup(*hosts, wires, pkts)
        # beat 5: render page
        self.beat(5)
        self.run(FadeOut(stage), light(3), progress(3), rt=0.6)
        br = browser(6.0, 3.6).move_to(DOWN * 0.5)
        self.run(FadeIn(br, scale=0.9), rt=0.5)
        top = br[0].get_top() + DOWN * 0.75
        blocks = [Rectangle(width=5.4, height=0.35).set_fill(TEAL, 0.7).set_stroke(width=0).move_to(top + DOWN * 0.15),
                  Rectangle(width=2.4, height=1.6).set_fill(PURPLEC, 0.6).set_stroke(width=0).move_to(top + DOWN * 1.35 + LEFT * 1.4)]
        for k in range(4):
            blocks.append(Rectangle(width=2.6 - (k % 2) * 0.6, height=0.18).set_fill(GREYC, 0.8).set_stroke(width=0)
                          .move_to(top + DOWN * (0.8 + k * 0.38) + RIGHT * 1.45).align_to(top + RIGHT * 0.25, LEFT))
        self.run(LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in blocks], lag_ratio=0.2), rt=1.6)
        tm = tag("全程 < 1 秒", GREENC, 30).next_to(br, RIGHT, buff=0.35).shift(UP * 0.8)
        self.run(FadeIn(tm, scale=1.3), Flash(tm, color=GREENC), rt=self.rest())
        self.finish()


# ------------------------------------------------------------------ 结尾
class C8(ChapterMixin, Scene):
    CID = "c8"

    def construct(self):
        self.setup_chapter()
        self.wait(0.3)
        # beat 0
        self.beat(0)
        words = [("节点与链路", TEAL), ("地址", AMBER), ("分层", GREENC), ("路由", BLUEC), ("DNS", PURPLEC), ("TCP", REDC)]
        cards = VGroup(*[tag(w, c, 30, 0.2).move_to([np.cos(PI / 2 + k * TAU / 6) * 3.6, np.sin(PI / 2 + k * TAU / 6) * 2.1 + 0.1, 0])
                         for k, (w, c) in enumerate(words)])
        hub = T("计算机网络", 46, WHITEC, bold=True).move_to(UP * 0.1)
        links = VGroup(*[Line(hub.get_center(), c.get_center(), stroke_width=2, color=GREYC, stroke_opacity=0.6).set_z_index(-1) for c in cards])
        ring = VGroup(*[Line(cards[k].get_center(), cards[(k + 1) % 6].get_center(), stroke_width=2, color=TEAL, stroke_opacity=0.5).set_z_index(-1) for k in range(6)])
        self.run(FadeIn(hub, scale=1.3), rt=0.6)
        self.run(LaggedStart(*[AnimationGroup(Create(l), FadeIn(c, scale=0.6)) for l, c in zip(links, cards)], lag_ratio=0.2), rt=2.4)
        self.run(Create(ring), rt=1.0)
        allg = VGroup(links, ring, cards, hub)
        self.run(allg.animate.scale(1.06), rt=self.rest(), rate_func=there_and_back)
        # beat 1
        self.beat(1)
        self.run(allg.animate.scale(0.05).set_opacity(0), rt=1.0)
        p1 = phone().move_to(LEFT * 4.5)
        p2 = phone(AMBER).move_to(RIGHT * 4.5)
        self.run(FadeIn(p1, shift=RIGHT * 0.4), FadeIn(p2, shift=LEFT * 0.4), rt=0.6)
        msg = bubble("收到！", size=22).next_to(p2, UP, buff=0.2)
        arc = ArcBetweenPoints(msg.get_center(), p1.get_top() + UP * 0.55, angle=PI / 3)
        self.run(FadeIn(msg, scale=0.6), rt=0.4)
        self.run(MoveAlongPath(msg, arc), rt=max(1 / 30, self.rest() - 0.1), rate_func=rate_functions.ease_in_out_sine)
        # beat 2
        self.beat(2)
        bye = T("我们下期见", 72, WHITEC, bold=True)
        self.run(FadeOut(VGroup(p1, p2, msg)), FadeIn(bye, scale=1.2), rt=0.9)
        self.wait_until(self.total - 0.8)
        self.play(FadeOut(bye), FadeOut(self._sub), run_time=0.6)
        self.finish()
