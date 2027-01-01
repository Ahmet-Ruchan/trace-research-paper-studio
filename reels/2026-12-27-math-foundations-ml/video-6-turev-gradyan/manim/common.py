"""Math Foundations for ML · 6 · Türev ve gradyan — Manim sahneleri.

Zamanlar assets/audio/voice.m4a kelime zamanlarına göre (mutlak saniye).
Render:  /opt/manim-venv/bin/manim -qh --fps 30 scenes.py <Sahne>
"""
from manim import *
import numpy as np

config.pixel_width, config.pixel_height = 1080, 1920
config.frame_width, config.frame_height = 9, 16
BG, SURF, INK, MUT, ACC, ACC2 = "#FBF8F1", "#EFEAE0", "#141414", "#6B6760", "#2A3FBF", "#A86A0E"
GRID = "#DDD6C8"
config.background_color = BG
F = "Newsreader"


def px_y(py):
    return (960 - py) / 120


def px_x(px):
    return (px - 540) / 120


def T(s, size=40, color=INK, weight=NORMAL, slant=NORMAL):
    return Text(str(s), font=F, font_size=size, color=color, weight=weight, slant=slant)


def num(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)
    return s.replace("-", "−").replace(".", ",")


class Mat(VGroup):
    """Sayı matrisi (LaTeX'siz). self.E[i][j] hücreler, self.cell(i,j) hücre merkezi."""

    def __init__(self, rows, color=INK, size=54, cw=0.8, rh=0.8, colors=None, **kw):
        super().__init__(**kw)
        self.nr, self.nc, self.cw, self.rh = len(rows), len(rows[0]), cw, rh
        self.E = []
        ents = VGroup()
        for i, r in enumerate(rows):
            line = []
            for j, v in enumerate(r):
                c = colors[i][j] if colors else color
                t = T(num(v) if not isinstance(v, str) else v, size, c)
                t.move_to(self._pos(i, j))
                line.append(t)
                ents.add(t)
            self.E.append(line)
        h = self.nr * rh
        w = self.nc * cw

        def br(side):
            x = side * (w / 2 + 0.02)
            t = -side * 0.14
            return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
                [[x + t, h / 2, 0], [x, h / 2, 0], [x, -h / 2, 0], [x + t, -h / 2, 0]])

        self.ents, self.lb, self.rb = ents, br(-1), br(1)
        self.add(ents, self.lb, self.rb)

    def _pos(self, i, j):
        return np.array([(j - (self.nc - 1) / 2) * self.cw, -(i - (self.nr - 1) / 2) * self.rh, 0])

    def cell(self, i, j):
        return self.get_center() + self._pos(i, j)

    def row_box(self, i, color, pad=0.08):
        c = self.cell(i, 0) + RIGHT * (self.nc - 1) * self.cw / 2
        return RoundedRectangle(corner_radius=0.1, width=self.nc * self.cw + pad, height=self.rh * 0.92,
                                stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.08).move_to(c)

    def col_box(self, j, color, pad=0.08):
        c = self.cell(0, j) + DOWN * (self.nr - 1) * self.rh / 2
        return RoundedRectangle(corner_radius=0.1, width=self.cw * 0.92, height=self.nr * self.rh + pad,
                                stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.08).move_to(c)

    def cell_box(self, i, j, color):
        return RoundedRectangle(corner_radius=0.1, width=self.cw * 0.92, height=self.rh * 0.92,
                                stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.08
                                ).move_to(self.cell(i, j))


class Timed:
    S0 = 0.0
    D = 1.0

    def at(self, t):
        dt = (t - self.S0) - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def finish(self):
        self.at(self.S0 + self.D - 0.35)
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.3)
        self.at(self.S0 + self.D)


def make_plane(xr, yr, unit, center, opacity=1.0):
    p = NumberPlane(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
                    x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
                    background_line_style={"stroke_color": GRID, "stroke_width": 2, "stroke_opacity": opacity},
                    axis_config={"stroke_color": INK, "stroke_width": 3, "stroke_opacity": opacity})
    p.shift(np.array(center) - p.c2p(0, 0))
    return p


def vec_arrow(o, d, color, w=8):
    return Arrow(o, o + d, buff=0, color=color, stroke_width=w, tip_length=0.26,
                 max_tip_length_to_length_ratio=0.4, max_stroke_width_to_length_ratio=40)



# ---- Newsreader'da olmayan işaretler: çizgiyle
def bars(m, color=INK, double=True, pad=0.12, w=4):
    """m'yi ‖ ‖ (double) ya da | | ile sarar."""
    h = m.height + 0.25
    g = VGroup()
    for side in (-1, 1):
        x = m.get_left()[0] - pad if side < 0 else m.get_right()[0] + pad
        offs = [0, side * 0.1] if double else [0]
        for o in offs:
            g.add(Line([x + o, m.get_y() - h / 2, 0], [x + o, m.get_y() + h / 2, 0], color=color, stroke_width=w))
    return VGroup(g, m)


def norm_of(txt, size=60, color=INK, sub=None):
    t = T(txt, size, color, slant=ITALIC)
    g = bars(t, color)
    if sub is not None:
        s = T(sub, int(size * 0.5), color).next_to(g, RIGHT, buff=0.04).align_to(g, DOWN).shift(DOWN * 0.08)
        g = VGroup(g, s)
    return g


def sqrt_of(m, color=INK, w=4):
    h = m.height + 0.2
    l, r = m.get_left()[0] - 0.08, m.get_right()[0] + 0.06
    top = m.get_y() + h / 2; bot = m.get_y() - h / 2
    rad = VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(
        [[l - 0.42, m.get_y() - 0.02, 0], [l - 0.3, m.get_y() + 0.06, 0], [l - 0.17, bot, 0], [l, top, 0], [r, top, 0]])
    return VGroup(rad, m)


def inf_sym(size=60, color=INK, w=4):
    a = size / 120
    c = ParametricFunction(lambda t: np.array([a * np.cos(t) / (1 + np.sin(t) ** 2),
                                               a * np.sin(t) * np.cos(t) / (1 + np.sin(t) ** 2), 0]),
                           t_range=[0, TAU], color=color, stroke_width=w)
    return c


def L_label(kind, size=48, color=INK):
    L = T("L", size, color, weight=SEMIBOLD)
    if kind == "inf":
        s = inf_sym(size * 0.55, color, 3.5)
        s.next_to(L, RIGHT, buff=0.05).align_to(L, DOWN).shift(DOWN * 0.05)
    else:
        s = T(kind, int(size * 0.62), color, weight=SEMIBOLD).next_to(L, RIGHT, buff=0.03).align_to(L, DOWN).shift(DOWN * 0.08)
    return VGroup(L, s)


def theta(size=60, color=INK, w=None):
    """Newsreader'da θ yok: elips + yatay çizgi, hafif italik."""
    h = size / 120 * 1.24
    w = w or max(3, size / 14)
    e = Ellipse(width=h * 0.58, height=h, color=color, stroke_width=w)
    bar = Line(e.get_left(), e.get_right(), color=color, stroke_width=w * 0.9)
    g = VGroup(e, bar)
    g.apply_matrix([[1, 0.18], [0, 1]])
    return g


def cos_theta(size=60, color=INK):
    c = T("cos", size, color)
    t = theta(size, color).next_to(c, RIGHT, buff=size / 120 * 0.16)
    t.align_to(c, DOWN).shift(DOWN * size / 120 * 0.02)
    return VGroup(c, t)


def frac(top, bot, color=INK, w=3, pad=0.12):
    L = max(top.width, bot.width) + 2 * pad
    line = Line(LEFT * L / 2, RIGHT * L / 2, color=color, stroke_width=w)
    top.next_to(line, UP, buff=0.12)
    bot.next_to(line, DOWN, buff=0.12)
    return VGroup(top, line, bot)


def plane(xr, yr, unit, center, labels=True, step=1, opacity=1.0):
    p = NumberPlane(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
                    x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
                    background_line_style={"stroke_color": GRID, "stroke_width": 2, "stroke_opacity": opacity},
                    axis_config={"stroke_color": INK, "stroke_width": 3, "stroke_opacity": opacity})
    p.shift(np.array(center) - p.c2p((xr[0] + xr[1]) / 2, (yr[0] + yr[1]) / 2))
    nums = VGroup()
    if labels:
        for x in range(int(np.ceil(xr[0])), int(np.floor(xr[1])) + 1):
            if x and x % step == 0:
                nums.add(T(num(x), 26, MUT).next_to(p.c2p(x, 0), DOWN, buff=0.1))
        for y in range(int(np.ceil(yr[0])), int(np.floor(yr[1])) + 1):
            if y and y % step == 0:
                nums.add(T(num(y), 26, MUT).next_to(p.c2p(0, y), LEFT, buff=0.1))
    return p, nums


def arrow(p, a, b, color, w=8):
    return Arrow(p.c2p(*a), p.c2p(*b), buff=0, color=color, stroke_width=w, tip_length=0.28,
                 max_tip_length_to_length_ratio=0.35, max_stroke_width_to_length_ratio=40)


def TB(*a, **k):
    t = T(*a, **k)
    t.add_background_rectangle(color=BG, opacity=0.92, buff=0.06)
    return t


EQ = px_y(515)


def eqline(*parts, buff=0.18, y=None):
    return VGroup(*parts).arrange(RIGHT, buff=buff).move_to([0, EQ if y is None else y, 0])
