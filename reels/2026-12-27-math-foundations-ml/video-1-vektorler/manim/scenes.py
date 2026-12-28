"""Math Foundations for ML · 1 · Vektörler — Manim sahneleri.

Her sahne ses kaydındaki (assets/audio/voice.m4a) kelime zamanlarına göre kurulur.
`at(t)` mutlak ses zamanına (saniye) kadar bekler; sahne başlangıcı S0'dır.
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


def px_y(py):  # piksel y -> manim y
    return (960 - py) / 120


def T(s, size=40, color=INK, weight=NORMAL, slant=NORMAL):
    return Text(s, font=F, font_size=size, color=color, weight=weight, slant=slant)


def TB(*a, **k):  # düzlem üstündeki etiketler: arkası zemin rengi
    t = T(*a, **k)
    t.add_background_rectangle(color=BG, opacity=0.92, buff=0.06)
    return t


def colvec(nums, color=INK, size=60):
    items = VGroup(*[T(str(n), size, color) for n in nums]).arrange(DOWN, buff=0.22)
    items.move_to(ORIGIN)
    for it in items:
        it.set_x(0)
    w = max(it.width for it in items) + 0.3
    h = items.height + 0.3

    def br(side):
        x = side * w / 2
        t = -side * 0.14
        return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
            [[x + t, h / 2, 0], [x, h / 2, 0], [x, -h / 2, 0], [x + t, -h / 2, 0]])

    return VGroup(items, br(-1), br(1))


def plane(x_range, y_range, unit, center, labels=True):
    p = NumberPlane(
        x_range=[x_range[0], x_range[1], 1], y_range=[y_range[0], y_range[1], 1],
        x_length=(x_range[1] - x_range[0]) * unit, y_length=(y_range[1] - y_range[0]) * unit,
        background_line_style={"stroke_color": GRID, "stroke_width": 2},
        axis_config={"stroke_color": INK, "stroke_width": 3},
    ).move_to(center)
    g = VGroup(p)
    if labels:
        nums = VGroup()
        for x in range(int(np.ceil(x_range[0])), int(x_range[1]) + 1):
            if x != 0:
                nums.add(T(str(x).replace("-", "−"), 26, MUT).next_to(p.c2p(x, 0), DOWN, buff=0.1))
        for y in range(int(np.ceil(y_range[0])), int(y_range[1]) + 1):
            if y != 0:
                nums.add(T(str(y).replace("-", "−"), 26, MUT).next_to(p.c2p(0, y), LEFT, buff=0.1))
        g.add(nums)
    return p, g


def arrow(p, a, b, color, w=8):
    return Arrow(p.c2p(*a), p.c2p(*b), buff=0, color=color, stroke_width=w,
                 max_tip_length_to_length_ratio=0.35, max_stroke_width_to_length_ratio=40,
                 tip_length=0.3)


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


# ---------------------------------------------------------------- 1 · giriş
class S1Giris(Timed, Scene):
    S0, D = 0.0, 4.95

    def construct(self):
        p, g = plane([-1, 6], [-1, 3], 0.8, [0, px_y(905), 0], labels=False)
        p.set_opacity(0.9)
        self.play(Create(p), run_time=1.3)
        a = arrow(p, (0, 0), (4, 2), ACC, 9)
        self.play(GrowArrow(a), run_time=0.9)
        lab = T("[4, 2]", 44, ACC).next_to(a.get_end(), UR, buff=0.12)
        self.play(FadeIn(lab, shift=0.1 * UP), run_time=0.4)
        self.finish()


# ---------------------------------------------------------------- 2 · ev = vektör (3D)
class S2Ev(Timed, ThreeDScene):
    S0, D = 4.95, 9.02

    def construct(self):
        # sıralı liste: üç kutu (ekranda sabit)
        slots = VGroup(*[RoundedRectangle(corner_radius=0.12, width=2.05, height=1.0,
                                          fill_color=SURF, fill_opacity=1, stroke_color=INK, stroke_width=3)
                         for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to([0, px_y(480), 0])
        idx = VGroup(*[T(str(i + 1), 28, MUT).next_to(s, DOWN, buff=0.1) for i, s in enumerate(slots)])
        self.add_fixed_in_frame_mobjects(slots, idx)
        self.remove(slots, idx)
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        self.play(LaggedStart(*[FadeIn(s, shift=0.15 * UP) for s in slots], lag_ratio=0.2),
                  FadeIn(idx), run_time=0.9)

        names = ["metrekare", "oda", "yaş"]
        heads = VGroup(*[T(n, 32, MUT).next_to(s, UP, buff=0.12) for n, s in zip(names, slots)])
        self.add_fixed_in_frame_mobjects(*heads)
        self.remove(*heads)
        for h, t in zip(heads, [7.52, 8.39, 9.03]):
            self.at(t)
            self.play(FadeIn(h, shift=0.1 * DOWN), run_time=0.35)

        # 3D uzay
        self.at(10.19)
        ax = ThreeDAxes(x_range=[0, 150, 50], y_range=[0, 5, 1], z_range=[0, 15, 5],
                        x_length=3.9, y_length=3.2, z_length=2.1,
                        axis_config={"color": INK, "stroke_width": 3, "include_tip": True, "tip_length": 0.2},
                        ).shift(OUT * 0.75)
        lx = T("metrekare", 30, MUT); ly = T("oda", 30, MUT); lz = T("yaş", 30, MUT)
        lx.move_to(ax.c2p(185, 0, 0)); ly.move_to(ax.c2p(0, 6.8, 0)); lz.move_to(ax.c2p(0, 0, 12.5)).shift(LEFT * 0.5)
        self.add_fixed_orientation_mobjects(lx, ly, lz)
        self.remove(lx, ly, lz)
        self.play(Create(ax), FadeIn(lx), FadeIn(ly), FadeIn(lz), run_time=1.0)
        self.begin_ambient_camera_rotation(rate=0.10)

        # sayılar kutulara + nokta uzaya
        self.at(11.71)
        vals = ["120", "3", "10"]
        nums = VGroup(*[T(v, 50, ACC, weight=SEMIBOLD).move_to(s) for v, s in zip(vals, slots)])
        self.add_fixed_in_frame_mobjects(*nums)
        self.remove(*nums)
        P = ax.c2p(120, 3, 10)
        vec = Arrow3D(ax.c2p(0, 0, 0), P, color=ACC, thickness=0.03, height=0.25, base_radius=0.08)
        d1 = DashedLine(ax.c2p(120, 3, 0), P, color=MUT, stroke_width=2)
        d2 = DashedLine(ax.c2p(120, 0, 0), ax.c2p(120, 3, 0), color=MUT, stroke_width=2)
        d3 = DashedLine(ax.c2p(0, 3, 0), ax.c2p(120, 3, 0), color=MUT, stroke_width=2)
        self.play(LaggedStart(*[FadeIn(n, scale=1.2) for n in nums], lag_ratio=0.35), run_time=0.6)
        self.play(Create(d2), Create(d3), run_time=0.3)
        self.play(Create(d1), Create(vec), run_time=0.5)
        pl = T("[120, 3, 10]", 38, ACC, weight=SEMIBOLD)
        pl.move_to(P + OUT * 0.45)
        self.add_fixed_orientation_mobjects(pl)
        self.remove(pl)
        self.play(FadeIn(pl), run_time=0.25)
        self.finish()


# ---------------------------------------------------------------- 3 · ok, toplama, sayıyla çarpma
class S3Duzlem(Timed, Scene):
    S0, D = 13.97, 24.78

    def construct(self):
        p, g = plane([-0.5, 5.5], [-0.5, 4.5], 0.8, [0, px_y(850), 0])
        o = (0, 0)
        self.play(Create(p), FadeIn(g[1]), run_time=1.0)
        a = arrow(p, o, (1, 2), ACC)
        la = TB("a = [1, 2]", 36, ACC).next_to(a.get_end(), UR, buff=0.1)
        self.play(GrowArrow(a), FadeIn(la), run_time=0.8)

        # yön ve uzunluk
        self.at(16.22)
        ang = np.arctan2(2, 1)
        arc = Arc(radius=0.6, start_angle=0, angle=ang, arc_center=p.c2p(0, 0), color=ACC2, stroke_width=5)
        ly = TB("yön", 32, ACC2).move_to(p.c2p(0, 0) + 1.0 * np.array([np.cos(ang / 3), np.sin(ang / 3), 0]) + 0.25 * RIGHT)
        self.play(Create(arc), FadeIn(ly), run_time=0.5)
        self.at(16.88)
        u = np.array([1, 2, 0]) / np.sqrt(5); n = np.array([2, -1, 0]) / np.sqrt(5)
        s0 = p.c2p(0, 0) + n * 0.32; s1 = p.c2p(1, 2) + n * 0.32
        meas = VGroup(Line(s0, s1, color=INK, stroke_width=3),
                      Line(s0 - n * 0.1, s0 + n * 0.1, color=INK, stroke_width=3),
                      Line(s1 - n * 0.1, s1 + n * 0.1, color=INK, stroke_width=3))
        lu = TB("uzunluk", 32, INK).next_to(s1, RIGHT, buff=0.15)
        self.play(Create(meas), FadeIn(lu), run_time=0.6)

        # toplama
        self.at(18.26)
        self.play(FadeOut(arc), FadeOut(ly), FadeOut(meas), FadeOut(lu), run_time=0.4)
        b = arrow(p, o, (3, 1), ACC2)
        lb = TB("b = [3, 1]", 36, ACC2).next_to(b.get_end(), RIGHT, buff=0.15).shift(0.25 * DOWN)
        la2 = TB("a", 36, ACC).next_to(a.get_end(), LEFT, buff=0.12)
        self.play(GrowArrow(b), FadeIn(lb), Transform(la, la2), run_time=0.7)

        EQY = px_y(515)
        ca = colvec([1, 2], ACC); cb = colvec([3, 1], ACC2)
        plus = T("+", 60, INK); eq = T("=", 60, INK); cs = colvec([4, 3], INK)
        row = VGroup(ca, plus, cb, eq, cs).arrange(RIGHT, buff=0.35).move_to([0, EQY, 0])
        self.at(19.35)
        self.play(FadeIn(ca), FadeIn(plus), FadeIn(cb), run_time=0.5)

        def band(i):
            y = ca[0][i].get_y()
            return RoundedRectangle(corner_radius=0.1, width=row.get_width() + 0.4, height=0.72,
                                    fill_color=SURF, fill_opacity=1, stroke_width=0).move_to([0, y, 0])

        hl = band(0)
        self.at(19.7)
        self.bring_to_back(hl); self.play(FadeIn(hl), run_time=0.3)
        self.at(20.25)
        self.play(hl.animate.move_to([0, ca[0][1].get_y(), 0]), run_time=0.4)
        self.at(21.2)
        self.play(FadeOut(hl), run_time=0.3)

        # sonuç
        self.at(27.6)
        hl = band(0); self.bring_to_back(hl)
        self.play(FadeIn(eq), FadeIn(cs[1]), FadeIn(cs[2]), FadeIn(hl), FadeIn(cs[0][0], scale=1.3), run_time=0.45)
        self.at(28.3)
        self.play(hl.animate.move_to([0, ca[0][1].get_y(), 0]), FadeIn(cs[0][1], scale=1.3), run_time=0.4)
        self.play(FadeOut(hl), run_time=0.3)

        # uç uca
        self.at(29.21)
        b2 = arrow(p, (1, 2), (4, 3), ACC2).set_opacity(0.55)
        self.play(TransformFromCopy(b, b2), run_time=0.7)
        sm = arrow(p, o, (4, 3), INK, 9)
        ls = TB("a + b = [4, 3]", 36, INK, weight=SEMIBOLD).next_to(sm.get_end(), RIGHT, buff=0.12).shift(0.3 * DOWN)
        self.play(GrowArrow(sm), FadeIn(ls), run_time=0.6)

        # sayıyla çarpma
        self.at(30.93)
        self.play(*[FadeOut(m) for m in [b, lb, b2, sm, ls, row]], la.animate.set_opacity(0), run_time=0.5)
        ghost = arrow(p, o, (1, 2), ACC).set_opacity(0.25)
        self.add(ghost); self.bring_to_back(ghost); self.bring_to_back(p)
        tag = TB("a", 36, ACC).next_to(a.get_end(), RIGHT, buff=0.15)
        self.play(FadeIn(tag), run_time=0.3)

        def scaled(k):
            return arrow(p, o, (k, 2 * k), ACC)

        self.at(34.4)
        t2 = TB("2 · a", 36, ACC).next_to(p.c2p(2, 4), RIGHT, buff=0.15)
        self.play(Transform(a, scaled(2)), Transform(tag, t2), run_time=0.55)
        self.at(34.95)
        t05 = TB("0,5 · a", 36, ACC).next_to(p.c2p(0.5, 1), RIGHT, buff=0.15)
        self.play(Transform(a, scaled(0.5)), Transform(tag, t05), run_time=0.55)

        self.at(35.8)
        k = T("2", 60, INK); dot = T("·", 60, INK); c1 = colvec([1, 2], ACC); e2 = T("=", 60, INK)
        c2 = colvec([2, 4], INK)
        row2 = VGroup(k, dot, c1, e2, c2).arrange(RIGHT, buff=0.3).move_to([0.9, EQY, 0])
        t2b = TB("2 · a", 36, ACC).next_to(p.c2p(2, 4), RIGHT, buff=0.15)
        self.play(Transform(a, scaled(2)), Transform(tag, t2b), FadeIn(k), FadeIn(dot), FadeIn(c1), run_time=0.6)
        self.at(37.55)
        self.play(FadeIn(e2), FadeIn(c2), run_time=0.45)
        self.finish()


# ---------------------------------------------------------------- 4 · nokta çarpım
class S4Nokta(Timed, Scene):
    S0, D = 45.55, 13.25

    def construct(self):
        Y1 = px_y(600)
        ca = colvec([1, 2], ACC, 72); cb = colvec([3, 1], ACC2, 72); d = T("·", 90, INK, weight=BOLD)
        top = VGroup(ca, d, cb).arrange(RIGHT, buff=0.45).move_to([0, Y1, 0])
        self.at(46.5)
        self.play(FadeIn(ca, shift=0.2 * RIGHT), FadeIn(d), FadeIn(cb, shift=0.2 * LEFT), run_time=0.6)

        def band(i):
            return RoundedRectangle(corner_radius=0.1, width=top.get_width() + 0.5, height=0.85,
                                    fill_color=SURF, fill_opacity=1, stroke_width=0).move_to([0, ca[0][i].get_y(), 0])

        self.at(49.15)
        hl = band(0); self.bring_to_back(hl); self.play(FadeIn(hl), run_time=0.3)
        self.at(49.8)
        self.play(hl.animate.move_to([0, ca[0][1].get_y(), 0]), run_time=0.35)
        self.at(50.7)
        self.play(FadeOut(hl), run_time=0.3)

        Y2 = px_y(860)
        p1 = VGroup(T("1", 64, ACC), T("×", 56, INK), T("3", 64, ACC2)).arrange(RIGHT, buff=0.18)
        pl = T("+", 64, INK)
        p2 = VGroup(T("2", 64, ACC), T("×", 56, INK), T("1", 64, ACC2)).arrange(RIGHT, buff=0.18)
        eq = T("=", 64, INK)
        five = T("5", 96, INK, weight=SEMIBOLD)
        line = VGroup(p1, pl, p2, eq, five).arrange(RIGHT, buff=0.32).move_to([0, Y2, 0])

        self.at(52.19)
        hl = band(0); self.bring_to_back(hl)
        self.play(FadeIn(hl), TransformFromCopy(VGroup(ca[0][0], cb[0][0]), p1), run_time=0.6)
        self.at(53.85)
        self.play(hl.animate.move_to([0, ca[0][1].get_y(), 0]), FadeIn(pl),
                  TransformFromCopy(VGroup(ca[0][1], cb[0][1]), p2), run_time=0.6)
        self.at(55.2)
        self.play(FadeOut(hl), FadeIn(eq), FadeIn(five, scale=1.4), run_time=0.5)

        self.at(56.29)
        big = T("5", 220, INK, weight=SEMIBOLD).move_to([0, px_y(880), 0])
        self.play(top.animate.set_opacity(0.12), FadeOut(VGroup(p1, pl, p2, eq)), Transform(five, big), run_time=0.7)
        self.at(57.7)
        note = T("vektör değil · tek bir sayı", 38, MUT).next_to(big, DOWN, buff=0.15)
        self.play(FadeIn(note, shift=0.1 * UP), run_time=0.4)
        self.finish()


# ---------------------------------------------------------------- 5 · yön ve işaret
class S5Yon(Timed, Scene):
    S0, D = 58.80, 7.65

    def construct(self):
        p, g = plane([-3, 3], [-2, 2], 0.8, [0, px_y(895), 0], labels=False)
        A = 2.4; B = 2.0
        th = ValueTracker(55 * DEGREES)
        a = arrow(p, (0, 0), (A, 0), ACC, 9)
        la = TB("a", 38, ACC).next_to(a.get_end(), DOWN, buff=0.15)

        def bvec():
            t = th.get_value()
            return arrow(p, (0, 0), (B * np.cos(t), B * np.sin(t)), ACC2, 9)

        b = always_redraw(bvec)
        lb = always_redraw(lambda: T("b", 38, ACC2).move_to(
            p.c2p(*(B + 0.35) * np.array([np.cos(th.get_value()), np.sin(th.get_value())]))))
        arc = always_redraw(lambda: Arc(radius=0.6, start_angle=0, angle=max(th.get_value(), 0.001),
                                        arc_center=p.c2p(0, 0), color=MUT, stroke_width=4))

        def readout():
            v = A * B * np.cos(th.get_value())
            v = 0.0 if abs(v) < 0.05 else v
            s = f"{abs(v):.1f}".replace(".", ",")
            s = ("−" if v < 0 else "") + s
            return T(f"a · b = {s}", 64, INK, weight=SEMIBOLD).move_to([0, px_y(535), 0])

        ro = always_redraw(readout)
        self.play(Create(p), run_time=0.6)
        self.play(GrowArrow(a), FadeIn(la), run_time=0.4)
        self.add(arc, b, lb)
        self.play(FadeIn(ro), run_time=0.4)

        def tag(txt, col):
            return T(txt, 40, col).move_to([0, px_y(625), 0])

        self.at(62.0)
        self.play(th.animate.set_value(12 * DEGREES), run_time=0.7)
        t1 = tag("aynı yön: pozitif", ACC)
        self.play(FadeIn(t1), run_time=0.3)
        self.at(63.6)
        sq = always_redraw(lambda: VMobject(stroke_color=INK, stroke_width=3).set_points_as_corners(
            [p.c2p(0.35, 0), p.c2p(0.35, 0.35), p.c2p(0, 0.35)]).set_opacity(
            1 if abs(th.get_value() - PI / 2) < 0.02 else 0))
        self.add(sq)
        self.play(th.animate.set_value(90 * DEGREES), FadeOut(t1), run_time=0.6)
        t2 = tag("dik: sıfır", INK)
        self.play(FadeIn(t2), run_time=0.25)
        self.at(64.4)
        self.play(th.animate.set_value(180 * DEGREES), FadeOut(t2), run_time=0.7)
        t3 = tag("zıt yön: negatif", ACC2)
        self.play(FadeIn(t3), run_time=0.3)
        self.finish()


# ---------------------------------------------------------------- 6 · öneri / benzerlik (3D)
class S6Uzay(Timed, ThreeDScene):
    S0, D = 66.45, 7.54

    def construct(self):
        rng = np.random.default_rng(7)
        self.set_camera_orientation(phi=66 * DEGREES, theta=-40 * DEGREES)
        ax = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-2, 2, 1],
                        x_length=6.2, y_length=6.2, z_length=4.0,
                        axis_config={"color": MUT, "stroke_width": 2, "include_tip": False, "include_ticks": False}
                        ).shift(OUT * 0.95)
        centers = [np.array([2.0, 1.4, 1.2]), np.array([-1.8, 1.6, -0.6]), np.array([0.8, -2.0, -1.0])]
        pts = []
        for c in centers:
            for _ in range(6):
                pts.append(c + rng.normal(0, 0.35, 3))
        dots = VGroup(*[Dot3D(ax.c2p(*q), radius=0.1, color=MUT) for q in pts])
        self.play(Create(ax), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.04), run_time=1.0)
        self.begin_ambient_camera_rotation(rate=0.16)

        u = np.array([2.2, 1.5, 1.3])
        q = Arrow3D(ax.c2p(0, 0, 0), ax.c2p(*u), color=ACC, thickness=0.03, height=0.25, base_radius=0.08)
        lab = T("sen", 34, ACC, weight=SEMIBOLD).move_to(ax.c2p(*(u * 1.5)))
        self.add_fixed_orientation_mobjects(lab); self.remove(lab)
        self.play(Create(q), FadeIn(lab), run_time=0.7)

        un = u / np.linalg.norm(u)
        scores = [float(np.dot(un, x / np.linalg.norm(x))) for x in pts]
        best = sorted(range(len(pts)), key=lambda i: -scores[i])[:6]
        self.at(68.2)
        self.play(*[dots[i].animate.set_color(ACC2).scale(1.6) for i in best], run_time=0.6)

        self.at(72.1)
        ro = T("a · b", 64, INK, weight=SEMIBOLD).move_to([0, px_y(560), 0])
        self.add_fixed_in_frame_mobjects(ro); self.remove(ro)
        self.play(FadeIn(ro, scale=1.2), run_time=0.4)
        self.finish()
