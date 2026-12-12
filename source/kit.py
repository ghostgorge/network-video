"""Shared engine for the 《网络从入门到精通》 series: style, icons, timing, helpers."""
import json, os, re
from manim import *

config.background_color = "#0B1220"
FONT = "Noto Sans CJK SC"
SERIES = "网络从入门到精通"

BG = "#0B1220"
TEAL = "#38D6E6"
AMBER = "#FFB84D"
BLUEC = "#4C8DFF"
GREENC = "#4ADE80"
REDC = "#FF6B6B"
PURPLEC = "#A78BFA"
PINKC = "#F472B6"
GREYC = "#8C9BB4"
WHITEC = "#EEF3FA"
PANEL = "#15213A"
VCOL = {10: TEAL, 20: AMBER, 30: PURPLEC, 40: GREENC}

GAP, TAIL, INTRO, HOOK_INTRO = 0.45, 0.8, 2.0, 2.8
DURS = json.load(open("durs.json")) if os.path.exists("durs.json") else {}
TTS_FIX = {}


def T(s, size=28, color=WHITEC, bold=False):
    return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL)


def wrap_sub(s):
    s = s.rstrip("，。")
    if len(s) <= 26:
        return [s]
    n = 2 if len(s) <= 64 else 3
    cuts_all = [m.end() for m in re.finditer(r"[，。：？！、；]", s) if 5 < m.end() < len(s) - 4]
    out, start = [], 0
    for k in range(1, n):
        target = len(s) * k / n
        cands = [c for c in cuts_all if c > start + 4]
        cut = min(cands, key=lambda c: abs(c - target)) if cands else int(target)
        out.append(s[start:cut].rstrip("，；"))
        start = cut
    out.append(s[start:])
    return out


# ------------------------------------------------------------------ icons
def _lab(g, core, label, size=20):
    if label:
        g.add(T(label, size, GREYC).next_to(core, DOWN, buff=0.1))
    g.core = core
    return g


def i_pc(label=None, color=TEAL, s=1.0):
    mon = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.74).set_fill(PANEL, 1).set_stroke(color, 3)
    scr = RoundedRectangle(corner_radius=0.04, width=0.9, height=0.54).set_fill(color, 0.18).set_stroke(width=0)
    st = Line(mon.get_bottom(), mon.get_bottom() + DOWN * 0.16, stroke_width=4, color=color)
    base = Line(LEFT * 0.25, RIGHT * 0.25, stroke_width=4, color=color).next_to(st, DOWN, buff=0)
    g = VGroup(mon, scr, st, base).scale(s)
    body = g.copy()
    out = _lab(g, mon, label)
    if label:
        out[-1].next_to(body, DOWN, buff=0.08)
    return out


def i_server(label=None, color=PURPLEC, s=1.0):
    u = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.9, height=0.26).set_fill(PANEL, 1).set_stroke(color, 3) for _ in range(3)]).arrange(DOWN, buff=0.05)
    leds = VGroup(*[Dot(x.get_right() + LEFT * 0.13, radius=0.035, color=GREENC) for x in u])
    g = VGroup(u, leds).scale(s)
    return _lab(g, u, label)


def i_router(label=None, color=AMBER, s=1.0):
    c = Circle(radius=0.4).set_fill(PANEL, 1).set_stroke(color, 3)
    ar = VGroup()
    for d in (UR, DL):
        ar.add(Arrow(ORIGIN, d / np.sqrt(2) * 0.28, buff=0, stroke_width=4, color=color, max_tip_length_to_length_ratio=0.45).shift(d / np.sqrt(2) * 0.04))
    for d in (UL, DR):
        ar.add(Arrow(d / np.sqrt(2) * 0.28, ORIGIN, buff=0, stroke_width=4, color=color, max_tip_length_to_length_ratio=0.45).shift(d / np.sqrt(2) * 0.04))
    g = VGroup(c, ar).scale(s)
    return _lab(g, c, label)


def i_switch(label=None, color=BLUEC, s=1.0, l3=False):
    b = RoundedRectangle(corner_radius=0.1, width=1.6, height=0.5).set_fill(PANEL, 1).set_stroke(PURPLEC if l3 else color, 3)
    pts = VGroup(*[Square(0.1).set_fill(PURPLEC if l3 else color, 0.85).set_stroke(width=0) for _ in range(4)]).arrange(RIGHT, buff=0.13).move_to(b).shift(LEFT * 0.25)
    g = VGroup(b, pts)
    if l3:
        g.add(T("L3", 18, PURPLEC, bold=True).move_to(b.get_right() + LEFT * 0.3))
    else:
        g.add(VGroup(Arrow(LEFT * 0.15, RIGHT * 0.15, buff=0, stroke_width=3, color=color), Arrow(RIGHT * 0.15, LEFT * 0.15, buff=0, stroke_width=3, color=color))
              .arrange(DOWN, buff=0.04).scale(0.7).move_to(b.get_right() + LEFT * 0.28))
    g.scale(s)
    return _lab(g, b, label)


def i_fw(label=None, color=REDC, s=1.0):
    b = RoundedRectangle(corner_radius=0.08, width=1.0, height=0.8).set_fill(PANEL, 1).set_stroke(color, 3)
    bricks = VGroup()
    for r in range(3):
        y = 0.22 - r * 0.22
        bricks.add(Line([-0.42, y - 0.11, 0], [0.42, y - 0.11, 0], stroke_width=2, color=color))
        for x in ([-0.14, 0.14] if r % 2 == 0 else [-0.28, 0, 0.28]):
            bricks.add(Line([x, y + 0.11, 0], [x, y - 0.11, 0], stroke_width=2, color=color))
    g = VGroup(b, bricks.move_to(b)).scale(s)
    return _lab(g, b, label)


def i_cloud(label=None, color=GREYC, s=1.0):
    parts = VGroup(Circle(0.42).shift(LEFT * 0.42), Circle(0.55).shift(UP * 0.15), Circle(0.4).shift(RIGHT * 0.48),
                   RoundedRectangle(corner_radius=0.2, width=1.8, height=0.55).shift(DOWN * 0.18))
    u = Union(*parts).set_fill(PANEL, 1).set_stroke(color, 3)
    g = VGroup(u).scale(s)
    if label:
        lt = T(label, 22, color, bold=True)
        if lt.width > u.width * 0.78:
            lt.scale(u.width * 0.78 / lt.width)
        g.add(lt.move_to(u).shift(DOWN * 0.05 * s))
    g.core = u
    return g


ICON = {"pc": i_pc, "server": i_server, "router": i_router, "switch": i_switch, "fw": i_fw, "cloud": i_cloud,
        "l3": lambda label=None, color=PURPLEC, s=1.0: i_switch(label, color, s, l3=True)}


def i_ap(label=None, color=GREENC, s=1.0):
    disc = Circle(radius=0.34).set_fill(PANEL, 1).set_stroke(color, 3)
    dot = Dot(radius=0.07, color=color).move_to(disc).shift(DOWN * 0.1)
    arcs = VGroup(*[Arc(radius=r, start_angle=PI / 4, angle=PI / 2, color=color, stroke_width=3).move_arc_center_to(dot.get_center()) for r in (0.14, 0.24)])
    g = VGroup(disc, dot, arcs).scale(s)
    return _lab(g, disc, label)


def coverage(center, r, color=GREENC, op=0.1):
    return VGroup(Circle(radius=r).set_fill(color, op).set_stroke(color, 1.5, opacity=0.5),
                  Circle(radius=r * 0.66).set_fill(color, op * 0.8).set_stroke(width=0)).move_to(center).set_z_index(-3)


ICON["ap"] = i_ap


def packet(color=AMBER, s=1.0, text=None, w=0.36):
    core = RoundedRectangle(corner_radius=0.06, width=w, height=0.26).set_fill(color, 1).set_stroke(WHITE, 1, opacity=0.6)
    glow = RoundedRectangle(corner_radius=0.12, width=w + 0.24, height=0.48).set_fill(color, 0.22).set_stroke(width=0)
    g = VGroup(glow, core)
    if text:
        t = T(text, 15, BG, bold=True)
        if t.width > w - 0.06:
            core.stretch_to_fit_width(t.width + 0.14)
            glow.stretch_to_fit_width(t.width + 0.38)
        g.add(t.move_to(core))
    return g.scale(s)


def tag(s, color=TEAL, size=22, fill_op=0.15):
    t = T(s, size, WHITEC)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.4, height=t.height + 0.26).set_fill(color, fill_op).set_stroke(color, 2)
    return VGroup(box, t.move_to(box))


def bubble(s, size=20, stroke=TEAL):
    t = T(s, size, WHITEC)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.44, height=t.height + 0.3).set_fill(PANEL, 0.96).set_stroke(stroke, 2)
    return VGroup(box, t.move_to(box))


def bg_grid():
    g = VGroup()
    for x in np.arange(-7.5, 7.6, 0.5):
        g.add(Line([x, -4.2, 0], [x, 4.2, 0], stroke_width=1, color="#16223A"))
    for y in np.arange(-4, 4.1, 0.5):
        g.add(Line([-7.5, y, 0], [7.5, y, 0], stroke_width=1, color="#16223A"))
    return g


def poly(*pts):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in pts])


def P(x, y):
    return np.array([x, y, 0.0])


def timeline_for(cls):
    t = HOOK_INTRO if cls.HOOK else INTRO
    out = []
    for d in DURS.get(cls.CID, [3.0] * len(cls.BEATS)):
        out.append((t, d + GAP))
        t += d + GAP
    return out, t + TAIL


# ------------------------------------------------------------------ scene base
class Ep(Scene):
    CID = ""
    EP = 1
    TITLE = ""      # "第一节 · 广播域" or, for the hook chapter, the episode title
    SHORT = ""      # hook chapter: short name for the header
    HOOK = False
    BEATS = []

    # ---------- timing
    def timeline(self):
        return timeline_for(type(self))

    def construct(self):
        self.slots, self.total = self.timeline()
        self.N, self.E, self.M = {}, {}, {}
        self._sub = None
        self._end = 0
        self.grid = bg_grid()
        self.add(self.grid)
        self.subs = []
        for text in self.BEATS:
            lines = VGroup(*[T(l, 30, WHITEC) for l in wrap_sub(text)]).arrange(DOWN, buff=0.12)
            if lines.width > 13.0:
                lines.scale(13.0 / lines.width)
            box = RoundedRectangle(corner_radius=0.12, width=lines.width + 0.6, height=lines.height + 0.3).set_fill(BLACK, 0.6).set_stroke(width=0)
            g = VGroup(box, lines.move_to(box)).move_to(DOWN * {1: 3.45, 2: 3.3, 3: 3.12}[len(lines)]).set_z_index(50)
            self.subs.append(g)
        self.epmark = T(f"{SERIES} · 第{self.EP}集", 18, GREYC).to_corner(UR, buff=0.4).set_z_index(50)
        self.add(self.epmark)
        self.intro()
        for i in range(len(self.BEATS)):
            self.beat(i)
            getattr(self, f"b{i}")()
        self.wait_until(self.total)

    def intro(self):
        if self.HOOK:
            s = T(SERIES, 30, AMBER, bold=True)
            n = T(f"第 {self.EP} 集", 40, TEAL, bold=True)
            t = T(self.TITLE, 64, WHITEC, bold=True)
            card = VGroup(s, n, t).arrange(DOWN, buff=0.35)
            bar = Line(LEFT, RIGHT, stroke_width=6, color=AMBER).scale(1.8).next_to(card, DOWN, buff=0.4)
            self.add(card, bar)
            self.wait(HOOK_INTRO - 0.65)
            hn = T(f"第{self.EP}集", 22, TEAL, bold=True)
            ht = T(self.SHORT, 30, WHITEC, bold=True)
            head = VGroup(hn, ht).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)
            sbar = Line(LEFT, RIGHT, stroke_width=4, color=AMBER).set_width(0.9).next_to(head, DOWN, buff=0.12, aligned_edge=LEFT)
            self.play(FadeOut(s), Transform(n, hn), Transform(t, ht), Transform(bar, sbar), run_time=0.6)
            self.remove(s)
            self.header = VGroup(n, t, bar)
            self.headparts = [card, bar, n, t]
        else:
            num, name = self.TITLE.split(" · ")
            bn, bt = T(num, 40, TEAL, bold=True), T(name, 72, WHITEC, bold=True)
            card = VGroup(bn, bt).arrange(DOWN, buff=0.35)
            bar = Line(LEFT, RIGHT, stroke_width=6, color=AMBER).scale(1.6).next_to(card, DOWN, buff=0.4)
            self.add(card, bar)
            self.wait(INTRO - 0.65)
            sn, st = T(num, 22, TEAL, bold=True), T(name, 30, WHITEC, bold=True)
            head = VGroup(sn, st).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)
            sbar = Line(LEFT, RIGHT, stroke_width=4, color=AMBER).set_width(0.9).next_to(head, DOWN, buff=0.12, aligned_edge=LEFT)
            self.play(Transform(bn, sn), Transform(bt, st), Transform(bar, sbar), run_time=0.6)
            self.header = VGroup(bn, bt, bar)
            self.headparts = [card, bar, bn, bt]

    def beat(self, i):
        st, d = self.slots[i]
        self.wait_until(st)
        self._end = st + d
        if self._sub is not None:
            self.remove(self._sub)
        self._sub = self.subs[i]
        self.add(self._sub)

    def now(self):
        return self.renderer.time

    def wait_until(self, t):
        dt = t - self.now()
        if dt > 1 / 60:
            self.wait(dt)

    def rest(self):
        return max(0.0, self._end - self.now() - 1 / 30)

    def run(self, *anims, rt=1.0, **kw):
        rt = max(1 / 30, min(rt, self.rest()))
        self.play(*anims, run_time=rt, **kw)

    def hold(self):
        """let the current beat play out"""
        self.wait_until(self._end - 1 / 30)

    # ---------- stage
    def keep(self):
        return {self.grid, self._sub, self.epmark, *self.headparts}

    def wipe(self, rt=0.5):
        ms = [m for m in self.mobjects if m not in self.keep()]
        if ms:
            self.run(*[FadeOut(m) for m in ms], rt=rt)
        self.remove(*ms)
        self.N, self.E, self.M = {}, {}, {}

    def c(self, name):
        return self.N[name].core.get_center()

    def node(self, name, kind, label, pos, color=None, s=1.0):
        kw = {"label": label, "s": s}
        if color:
            kw["color"] = color
        m = ICON[kind](**kw).move_to(pos)
        # keep the icon core on the requested point, label below
        m.shift(np.array(pos, dtype=float) - m.core.get_center()) if not isinstance(pos, Mobject) else None
        self.N[name] = m
        return m

    def link(self, a, b, color=GREYC, w=3, dashed=False):
        L = (DashedLine if dashed else Line)(self.c(a), self.c(b), stroke_width=w, color=color).set_z_index(-1)
        self.E[frozenset((a, b))] = L
        return L

    def e(self, a, b):
        return self.E[frozenset((a, b))]

    def build(self, nodes, links=(), rt=1.2):
        """nodes: name -> (kind, label, (x, y)[, color[, scale]]); links: (a, b[, color])"""
        ns = []
        for k, v in nodes.items():
            kind, label, pos = v[0], v[1], P(*v[2])
            color = v[3] if len(v) > 3 else None
            s = v[4] if len(v) > 4 else 1.0
            ns.append(self.node(k, kind, label, pos, color, s))
        ls = [self.link(l[0], l[1], *(l[2:])) for l in links]
        anims = [LaggedStart(*[FadeIn(n, scale=0.6) for n in ns], lag_ratio=0.12)]
        if ls:
            anims.append(LaggedStart(*[Create(l) for l in ls], lag_ratio=0.1))
        self.run(*anims, rt=rt)
        return ns, ls

    def go(self, path, color=AMBER, rt=1.2, text=None, s=0.9, keep=False, rf=rate_functions.ease_in_out_sine, extra=()):
        pts = [self.c(p) if isinstance(p, str) else np.array(p, dtype=float) for p in path]
        pk = packet(color, s, text).move_to(pts[0])
        self.add(pk)
        self.run(MoveAlongPath(pk, poly(*pts), rate_func=rf), *extra, rt=rt)
        if not keep:
            self.remove(pk)
        return pk

    def go_many(self, paths, color=AMBER, rt=1.2, text=None, s=0.8, lag=0.0, keep=False):
        pks, anims = [], []
        for path in paths:
            pts = [self.c(p) if isinstance(p, str) else np.array(p, dtype=float) for p in path]
            col = color
            pk = packet(col, s, text).move_to(pts[0])
            pks.append(pk)
            anims.append(MoveAlongPath(pk, poly(*pts), rate_func=rate_functions.ease_in_out_sine))
        self.add(*pks)
        self.run(LaggedStart(*anims, lag_ratio=lag) if lag else AnimationGroup(*anims), rt=rt)
        if not keep:
            self.remove(*pks)
        return pks

    def flood(self, src, color=AMBER, rt=2.0, allowed=None, text=None):
        """broadcast along a tree: BFS waves from src over links (optionally only `allowed` nodes)"""
        adj = {}
        for key in self.E:
            a, b = tuple(key)
            adj.setdefault(a, []).append(b)
            adj.setdefault(b, []).append(a)
        seen, front, waves = {src}, [src], []
        while front:
            wave, nxt = [], []
            for u in front:
                for v in adj.get(u, []):
                    if v in seen or (allowed is not None and v not in allowed):
                        continue
                    seen.add(v)
                    wave.append((u, v))
                    nxt.append(v)
            if wave:
                waves.append(wave)
            front = nxt
        if not waves:
            return seen
        each = rt / len(waves)
        for wave in waves:
            self.go_many([[u, v] for u, v in wave], color, each, text)
        return seen

    def mark(self, name, text, color=TEAL, d=UP, size=20, buff=0.15, rt=0.5, key=None):
        m = tag(text, color, size).next_to(self.N[name] if d is not DOWN else self.N[name], d, buff=buff)
        self.M[key or (name + text)] = m
        self.run(FadeIn(m, shift=-d * 0.2), rt=rt)
        return m

    def table(self, title, header, rows, pos, color=BLUEC, size=21, colw=None, rt=1.2, rowh=0.44):
        ncol = len(header)
        colw = colw or [2.2] * ncol
        width = sum(colw) + 0.4
        height = rowh * (len(rows) + 1) + 0.3
        frame = RoundedRectangle(corner_radius=0.14, width=width, height=height).set_fill(PANEL, 0.95).set_stroke(color, 2).move_to(P(*pos))
        cap = T(title, 22, color, bold=True).next_to(frame, UP, buff=0.1) if title else VGroup()
        x0 = frame.get_left()[0] + 0.2
        y0 = frame.get_top()[1] - 0.15 - rowh / 2
        allrows = VGroup()
        for r, row in enumerate([header] + list(rows)):
            g = VGroup()
            x = x0
            for cidx, cell in enumerate(row):
                t = T(str(cell), size, GREYC if r == 0 else WHITEC, bold=r == 0)
                t.move_to(P(x + colw[cidx] / 2, y0 - r * rowh))
                g.add(t)
                x += colw[cidx]
            allrows.add(g)
        tb = VGroup(frame, cap, allrows)
        tb.rows = allrows
        self.run(FadeIn(frame), FadeIn(cap), LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in allrows], lag_ratio=0.15), rt=rt)
        return tb

    def hl(self, m, color=GREENC, rt=0.4, buff=0.06):
        r = SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.05)
        self.run(Create(r), rt=rt)
        return r

    def cards(self, items, y=0.0, w=None, h=None, rt=1.4, head_size=34, body_size=22, gap=0.35):
        """items: (head, body or [lines], color)"""
        n = len(items)
        w = w or min(4.2, (12.6 - gap * (n - 1)) / n)
        boxes = VGroup()
        for head, body, col in items:
            lines = body if isinstance(body, (list, tuple)) else [body]
            hd = T(head, head_size, col, bold=True)
            bd = VGroup(*[T(l, body_size, WHITEC) for l in lines]).arrange(DOWN, buff=0.16)
            inner = VGroup(hd, bd).arrange(DOWN, buff=0.3)
            if inner.width > w - 0.35:
                inner.scale((w - 0.35) / inner.width)
            hh = h or inner.height + 0.7
            box = RoundedRectangle(corner_radius=0.22, width=w, height=hh).set_fill(col, 0.08).set_stroke(col, 2.5)
            boxes.add(VGroup(box, inner.move_to(box)))
        boxes.arrange(RIGHT, buff=gap).move_to(P(0, y))
        self.run(LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in boxes], lag_ratio=0.25), rt=rt)
        return boxes

    def bul(self, items, pos=(0, 0), size=26, color=TEAL, rt=1.4, buff=0.32, aligned=True):
        rows = VGroup()
        for it in items:
            dot = Dot(radius=0.07, color=color)
            rows.add(VGroup(dot, T(it, size, WHITEC)).arrange(RIGHT, buff=0.22))
        rows.arrange(DOWN, buff=buff, aligned_edge=LEFT).move_to(P(*pos))
        self.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.25), rt=rt)
        return rows

    def fields(self, spec, pos=(0, 0), h=0.62, unit=0.55, size=18, rt=1.0, show=True):
        """packet header bar: [(label, width_units, color)]"""
        g = VGroup()
        for lab, wdt, col in spec:
            r = Rectangle(width=wdt * unit, height=h).set_fill(col, 0.85).set_stroke(BG, 2)
            t = T(lab, size, BG if col not in (PANEL,) else WHITEC, bold=True)
            if t.width > r.width - 0.08:
                t.scale((r.width - 0.08) / t.width)
            g.add(VGroup(r, t.move_to(r)))
        g.arrange(RIGHT, buff=0).move_to(P(*pos))
        if show:
            self.run(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in g], lag_ratio=0.12), rt=rt)
        return g

    def big(self, text, color=AMBER, size=88, pos=(0, 0.2), rt=0.8):
        t = T(text, size, color, bold=True).move_to(P(*pos))
        self.run(FadeIn(t, scale=1.25), rt=rt)
        return t

    def say(self, text, pos, color=WHITEC, size=26, bold=False, rt=0.6):
        t = T(text, size, color, bold).move_to(P(*pos))
        self.run(FadeIn(t, shift=UP * 0.15), rt=rt)
        return t

    def cross(self, a, b, rt=0.4):
        L = self.e(a, b)
        x = Cross(scale_factor=0.18, stroke_color=REDC, stroke_width=6).move_to(L.get_center())
        self.run(Create(x), L.animate.set_stroke(REDC, opacity=0.5), rt=rt)
        return x

    def paint(self, a, b, color, w=6, rt=0.5):
        self.run(self.e(a, b).animate.set_stroke(color, w, opacity=1), rt=rt)


def _ptag_pos(self, a, b, f=0.3, off=0.32):
    pa, pb = self.c(a), self.c(b)
    d = pb - pa
    n = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) + 1e-9)
    return pa + d * f + n * off


def _ptag(self, a, b, text, color=TEAL, f=0.3, off=0.32, size=18, rt=0.4):
    t = tag(text, color, size, 0.25).move_to(_ptag_pos(self, a, b, f, off))
    self.run(FadeIn(t, scale=0.6), rt=rt)
    return t


Ep.ptag = _ptag
Ep.ppos = _ptag_pos


# ---------------------------------------------------------------- CLI terminal panel (lab episodes)
CLI_LH = 0.4


def _cli_line(l, size):
    pad = len(l) - len(l.lstrip(" "))
    s = l.lstrip(" ")
    if s.startswith("!"):
        m = T(s[1:].strip(), size, GREENC)
    elif s.startswith("PC>") or (s[:1] in "<[" and (">" in s or "]" in s)):
        k = 3 if s.startswith("PC>") else min([i for i in (s.find(">"), s.find("]")) if i >= 0]) + 1
        p, c = s[:k], s[k:]
        m = VGroup(T(p, size, AMBER, True), T(c if c.strip() else ".", size, WHITEC if c.strip() else PANEL)).arrange(RIGHT, buff=0.06)
    else:
        m = T(s if s else ".", size, GREYC if s else PANEL)
    m.pad = pad
    return m


def _cli(self, lines, pos=(2.6, 0.2), w=7.6, rows=9, size=19, title="R1", rt=1.2, key="cli", lh=CLI_LH):
    h = rows * lh + 0.75
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h).set_fill("#0A0F1A", 0.97).set_stroke(GREYC, 2).move_to(P(*pos))
    bar = Rectangle(width=w - 0.04, height=0.42).set_fill("#1B2436", 1).set_stroke(width=0).move_to(box.get_top() + DOWN * 0.23)
    dots = VGroup(*[Dot(radius=0.06, color=c) for c in (REDC, AMBER, GREENC)]).arrange(RIGHT, buff=0.1).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    tt = T(title, 18, GREYC, True).move_to(bar)
    panel = VGroup(box, bar, dots, tt).set_z_index(4)
    panel.top = bar.get_bottom()[1] - 0.12
    panel.left = box.get_left()[0] + 0.25
    panel.rows, panel.size, panel.body, panel.lh = rows, size, VGroup(), lh
    self.run(FadeIn(panel, shift=UP * 0.2), rt=0.4)
    self.M[key] = panel
    if lines:
        self.cli_add(lines, key=key, rt=rt)
    return panel


def _cli_add(self, lines, key="cli", rt=1.0):
    pn = self.M[key]
    new = []
    for l in lines:
        m = _cli_line(l, pn.size).set_z_index(5)
        n = len(pn.body) + len(new)
        m.move_to(P(0, pn.top - pn.lh / 2 - n * pn.lh)).align_to(P(pn.left + 0.13 * m.pad, 0), LEFT)
        new.append(m)
    over = len(pn.body) + len(new) - pn.rows
    anims = []
    if over > len(pn.body):
        skip = over - len(pn.body)
        new = new[skip:]
        for x in new:
            x.shift(UP * pn.lh * skip)
        over = len(pn.body)
    if over > 0:
        drop = list(pn.body[:over])
        anims += [FadeOut(x) for x in drop]
        for x in drop:
            pn.body.remove(x)
        allm = list(pn.body) + new
        shift = UP * pn.lh * over
        for x in new:
            x.shift(shift)
        anims += [x.animate.shift(shift) for x in pn.body]
        if anims:
            self.run(*anims, rt=0.3)
    self.run(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.15) for x in new], lag_ratio=0.35), rt=rt)
    pn.body.add(*new)
    return new


def _cli_hl(self, idx_from_end=1, key="cli", color=GREENC):
    pn = self.M[key]
    m = pn.body[-idx_from_end]
    return self.hl(m, color, 0.3, 0.05)


Ep.cli = _cli
Ep.cli_add = _cli_add
Ep.cli_hl = _cli_hl


# ---------------------------------------------------------------- exam-prep cards
def _kp(self, head, lines, color=TEAL, pos=(0, 0.6), w=12.2, size=23, rt=1.0, key="kp"):
    hd = T(head, 28, color, True)
    body = VGroup(*[VGroup(Dot(radius=0.06, color=color), T(l, size, WHITEC)).arrange(RIGHT, buff=0.2) for l in lines]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    inner = VGroup(hd, body).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    if inner.width > w - 0.6:
        inner.scale((w - 0.6) / inner.width)
    box = RoundedRectangle(corner_radius=0.2, width=w, height=inner.height + 0.6).set_fill(color, 0.06).set_stroke(color, 2.5).move_to(P(*pos))
    inner.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.3)
    self.run(FadeIn(box), FadeIn(hd, shift=RIGHT * 0.2), LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in body], lag_ratio=0.25), rt=rt)
    g = VGroup(box, inner)
    self.M[key] = g
    return g


def _quiz(self, q, a, pos=(0, -1.3), w=12.2, rt=0.6):
    qt = VGroup(tag("典型题", AMBER, 18), T(q, 22, WHITEC)).arrange(RIGHT, buff=0.3)
    at = VGroup(tag("答案", GREENC, 18), T(a, 22, GREENC, True)).arrange(RIGHT, buff=0.3)
    g = VGroup(qt, at).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    if g.width > w:
        g.scale(w / g.width)
    g.move_to(P(*pos))
    self.run(FadeIn(qt, shift=UP * 0.2), rt=rt)
    pause = min(1.5, max(0.0, self.rest() - 1.0))
    if pause > 0.1:
        self.wait(pause)
    self.run(FadeIn(at, scale=1.1), rt=0.4)
    return g


Ep.kp = _kp
Ep.quiz = _quiz


# ---------------------------------------------------------------- comparison panels
def _vs(self, lt, ll, rt_, rl, lc=REDC, rc=BLUEC, y=0.6, w=5.9, size=22, rt=1.2):
    def panel(title, lines, c):
        hd = T(title, 30, c, True)
        body = VGroup(*[VGroup(Dot(radius=0.055, color=c), T(l, size, WHITEC)).arrange(RIGHT, buff=0.18) for l in lines]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        inner = VGroup(hd, body).arrange(DOWN, buff=0.3)
        body.align_to(inner, LEFT)
        hd.move_to(inner, UP)
        if inner.width > w - 0.5:
            inner.scale((w - 0.5) / inner.width)
        box = RoundedRectangle(corner_radius=0.2, width=w, height=inner.height + 0.6).set_fill(c, 0.07).set_stroke(c, 2.5)
        inner.move_to(box)
        return VGroup(box, inner)
    a, b = panel(lt, ll, lc), panel(rt_, rl, rc)
    hmax = max(a[0].height, b[0].height)
    for p in (a, b):
        p[0].stretch_to_fit_height(hmax)
    VGroup(a, b).arrange(RIGHT, buff=0.9).move_to(P(0, y))
    vs = T("VS", 30, AMBER, True).move_to((a.get_right() + b.get_left()) / 2)
    self.run(FadeIn(a, shift=RIGHT * 0.3), FadeIn(b, shift=LEFT * 0.3), FadeIn(vs, scale=1.5), rt=rt)
    g = VGroup(a, b, vs)
    self.M["vs"] = g
    return g


Ep.vs = _vs
