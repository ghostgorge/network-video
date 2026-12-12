import json, re
from manim import *
from script import CHAPTERS

config.background_color = "#0B1220"
FONT = "Noto Sans CJK SC"

BG = "#0B1220"
TEAL = "#38D6E6"
AMBER = "#FFB84D"
BLUEC = "#4C8DFF"
GREENC = "#4ADE80"
REDC = "#FF6B6B"
PURPLEC = "#A78BFA"
GREYC = "#8C9BB4"
WHITEC = "#EEF3FA"
PANEL = "#15213A"

GAP = 0.45
TAIL = 0.8
INTRO = 2.0  # chapter title card before the first line

DURS = json.load(open("durs.json"))
CH = {c["id"]: c for c in CHAPTERS}


def lead_for(cid):
    return 0.5 if cid in ("c0", "c8") else INTRO


def timeline(cid):
    """start time and slot length of every beat, plus total length"""
    t = lead_for(cid)
    out = []
    for d in DURS[cid]:
        out.append((t, d + GAP))
        t += d + GAP
    return out, t + TAIL


def T(s, size=28, color=WHITEC, bold=False):
    return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL)


def wrap_sub(s):
    s = s.rstrip("，。")
    if len(s) <= 24:
        return [s]
    mid = len(s) / 2
    cuts = [m.end() for m in re.finditer(r"[，。：？！、]", s) if 4 < m.end() < len(s) - 3]
    cut = min(cuts, key=lambda c: abs(c - mid)) if cuts else int(mid)
    return [s[:cut].rstrip("，"), s[cut:]]


# ---------- icons ----------
def computer(label=None, color=TEAL, s=1.0):
    mon = RoundedRectangle(corner_radius=0.08, width=1.3, height=0.86).set_fill(PANEL, 1).set_stroke(color, 3)
    scr = RoundedRectangle(corner_radius=0.04, width=1.08, height=0.64).set_fill(color, 0.18).set_stroke(width=0)
    stand = Line(mon.get_bottom(), mon.get_bottom() + DOWN * 0.2, stroke_width=4, color=color)
    base = Line(LEFT * 0.3, RIGHT * 0.3, stroke_width=4, color=color).next_to(stand, DOWN, buff=0)
    g = VGroup(mon, scr, stand, base)
    if label:
        g.add(T(label, 22, GREYC).next_to(g, DOWN, buff=0.12))
    return g.scale(s)


def server(label=None, color=PURPLEC, s=1.0):
    units = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.0, height=0.3).set_fill(PANEL, 1).set_stroke(color, 3)
                     for _ in range(3)]).arrange(DOWN, buff=0.06)
    leds = VGroup(*[Dot(u.get_right() + LEFT * 0.15, radius=0.04, color=GREENC) for u in units])
    lines = VGroup(*[Line(u.get_left() + RIGHT * 0.15, u.get_left() + RIGHT * 0.55, stroke_width=3, color=color) for u in units])
    g = VGroup(units, leds, lines)
    if label:
        g.add(T(label, 22, GREYC).next_to(g, DOWN, buff=0.12))
    return g.scale(s)


def router(label=None, color=AMBER, s=1.0):
    c = Circle(radius=0.42).set_fill(PANEL, 1).set_stroke(color, 3)
    arr = VGroup(*[Arrow(ORIGIN, d * 0.3, buff=0, stroke_width=4, color=color, max_tip_length_to_length_ratio=0.45)
                   .shift(d * 0.04) for d in (UR / np.sqrt(2), DL / np.sqrt(2))],
                 *[Arrow(d * 0.3, ORIGIN, buff=0, stroke_width=4, color=color, max_tip_length_to_length_ratio=0.45)
                   .shift(d * 0.04) for d in (UL / np.sqrt(2), DR / np.sqrt(2))])
    g = VGroup(c, arr)
    if label:
        g.add(T(label, 22, GREYC).next_to(c, DOWN, buff=0.12))
    return g.scale(s)


def switch(label=None, color=BLUEC, s=1.0, ports=4):
    body = RoundedRectangle(corner_radius=0.1, width=2.0, height=0.56).set_fill(PANEL, 1).set_stroke(color, 3)
    pts = VGroup(*[Square(0.12).set_fill(color, 0.8).set_stroke(width=0) for _ in range(ports)]).arrange(RIGHT, buff=0.18)
    pts.move_to(body).shift(LEFT * 0.25)
    ar = VGroup(Arrow(LEFT * 0.2, RIGHT * 0.2, buff=0, stroke_width=3, color=color),
                Arrow(RIGHT * 0.2, LEFT * 0.2, buff=0, stroke_width=3, color=color)).arrange(DOWN, buff=0.05)
    ar.scale(0.7).move_to(body.get_right() + LEFT * 0.3)
    g = VGroup(body, pts, ar)
    if label:
        g.add(T(label, 22, GREYC).next_to(body, DOWN, buff=0.12))
    return g.scale(s)


def phone(color=TEAL, s=1.0):
    b = RoundedRectangle(corner_radius=0.14, width=0.8, height=1.5).set_fill(PANEL, 1).set_stroke(color, 3)
    sc = RoundedRectangle(corner_radius=0.06, width=0.64, height=1.15).set_fill(color, 0.15).set_stroke(width=0)
    sp = Line(LEFT * 0.1, RIGHT * 0.1, stroke_width=3, color=color).move_to(b.get_top() + DOWN * 0.1)
    return VGroup(b, sc, sp).scale(s)


def packet(color=AMBER, s=1.0, text=None):
    core = RoundedRectangle(corner_radius=0.06, width=0.36, height=0.26).set_fill(color, 1).set_stroke(WHITE, 1, opacity=0.6)
    glow = RoundedRectangle(corner_radius=0.12, width=0.6, height=0.48).set_fill(color, 0.22).set_stroke(width=0)
    g = VGroup(glow, core)
    if text:
        g.add(T(text, 16, BG, bold=True).move_to(core))
    return g.scale(s)


def bubble(s, color=WHITEC, size=24, fill=PANEL, stroke=TEAL):
    t = T(s, size, color)
    box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=t.height + 0.35).set_fill(fill, 0.95).set_stroke(stroke, 2)
    return VGroup(box, t.move_to(box))


def tag(s, color=TEAL, size=24, fill_op=0.15):
    t = T(s, size, WHITEC)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.45, height=t.height + 0.3).set_fill(color, fill_op).set_stroke(color, 2)
    return VGroup(box, t.move_to(box))


def lock(color=GREENC, s=1.0):
    body = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.4).set_fill(color, 0.9).set_stroke(width=0)
    arc = Arc(radius=0.17, start_angle=0, angle=PI, stroke_width=6, color=color).next_to(body, UP, buff=-0.02)
    return VGroup(arc, body).scale(s)


def bg_grid():
    g = VGroup()
    for x in np.arange(-7.5, 7.6, 0.5):
        g.add(Line([x, -4.2, 0], [x, 4.2, 0], stroke_width=1, color="#16223A"))
    for y in np.arange(-4, 4.1, 0.5):
        g.add(Line([-7.5, y, 0], [7.5, y, 0], stroke_width=1, color="#16223A"))
    return g


class ChapterMixin:
    CID = "c0"

    def pin(self, *ms):
        if isinstance(self, ThreeDScene):
            self.add_fixed_in_frame_mobjects(*ms)
        else:
            self.add(*ms)

    def unpin(self, *ms):
        self.remove(*ms)

    def setup_chapter(self, grid=True):
        self.slots, self.total = timeline(self.CID)
        self.ch = CH[self.CID]
        self._end = 0
        self._sub = None
        if grid and not isinstance(self, ThreeDScene):
            self.add(bg_grid())
        self.subs = []
        for text, _ in self.ch["beats"]:
            lines = VGroup(*[T(l, 30, WHITEC) for l in wrap_sub(text)]).arrange(DOWN, buff=0.12)
            box = RoundedRectangle(corner_radius=0.12, width=lines.width + 0.6, height=lines.height + 0.3)
            box.set_fill(BLACK, 0.55).set_stroke(width=0)
            g = VGroup(box, lines.move_to(box))
            g.move_to(DOWN * (3.45 if len(lines) == 1 else 3.3))
            self.subs.append(g)

    def chapter_intro(self):
        """big title card that shrinks into the header during the lead-in"""
        if self.CID in ("c0", "c8"):
            return
        num, name = self.ch["title"].split(" · ")
        big_n = T(num, 40, TEAL, bold=True)
        big_t = T(name, 76, WHITEC, bold=True)
        card = VGroup(big_n, big_t).arrange(DOWN, buff=0.35)
        bar = Line(LEFT, RIGHT, stroke_width=6, color=AMBER).scale(1.6).next_to(card, DOWN, buff=0.4)
        small_n = T(num, 22, TEAL, bold=True)
        small_t = T(name, 30, WHITEC, bold=True)
        head = VGroup(small_n, small_t).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)
        sbar = Line(LEFT, RIGHT, stroke_width=4, color=AMBER).set_width(0.9).next_to(head, DOWN, buff=0.12, aligned_edge=LEFT)
        self.pin(card, bar)
        self.wait(1.25)
        self.play(Transform(big_n, small_n), Transform(big_t, small_t), Transform(bar, sbar), run_time=0.6)
        self.header = VGroup(big_n, big_t, bar)

    def beat(self, i):
        start, d = self.slots[i]
        self.wait_until(start)
        self._end = start + d
        if self._sub is not None:
            self.unpin(self._sub)
        self._sub = self.subs[i]
        self.pin(self._sub)
        return d

    def now(self):
        return self.renderer.time

    def wait_until(self, t):
        dt = t - self.now()
        if dt > 1 / 60:
            self.wait(dt)

    def run(self, *anims, rt=1.0, **kw):
        left = self._end - self.now() - 1 / 30
        rt = min(rt, left)
        if rt < 1 / 30:
            for a in anims:
                if isinstance(a, Animation):
                    pass
            self.play(*anims, run_time=1 / 30, **kw)
            return
        self.play(*anims, run_time=rt, **kw)

    def rest(self):
        """seconds left in the current beat"""
        return max(0.0, self._end - self.now() - 1 / 30)

    def finish(self):
        self.wait_until(self.total)
