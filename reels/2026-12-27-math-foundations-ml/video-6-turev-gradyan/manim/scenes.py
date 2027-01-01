"""Math Foundations for ML · 6 · Türev ve gradyan — Manim sahneleri (2D, türev bölümü).

3D bölümler (giriş ve 36. saniyeden sonrası) ../three/ klasöründe, three.js ile.
Zamanlar assets/audio/voice.m4a kelime zamanlarına göre (mutlak saniye).
Render (bu klasörde):  /opt/manim-venv/bin/manim -qh --fps 30 scenes.py <Sahne>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

G_COL = "#2A3FBF"


class Plot:
    """Ölçekleri ayrı x/y eksenli sade grafik. c(x, y) -> sahne noktası."""

    def __init__(self, x0, y0, ux, uy):
        self.x0, self.y0, self.ux, self.uy = x0, y0, ux, uy

    def c(self, x, y):
        return np.array([self.x0 + x * self.ux, self.y0 + y * self.uy, 0.0])

    def axes(self, xa, xb, ya, yb):
        g = VGroup(Line(self.c(xa, 0), self.c(xb, 0), color=INK, stroke_width=3),
                   Line(self.c(0, ya), self.c(0, yb), color=INK, stroke_width=3))
        return g

    def curve(self, f, a, b, color=INK, w=7):
        return ParametricFunction(lambda t: self.c(t, f(t)), t_range=[a, b, 0.02], color=color, stroke_width=w)

    def tangent(self, f, df, x, half=1.15, color=ACC2, w=6):
        d = np.array([self.ux, df(x) * self.uy, 0.0])
        d = d / np.linalg.norm(d)
        p = self.c(x, f(x))
        return Line(p - half * d, p + half * d, color=color, stroke_width=w)


# tepe (x = -1,5) ve dip (x = 1,5) olan eğri
def g(x):
    return 0.28 * (x ** 3 / 3 - 2.25 * x) + 1.35


def dg(x):
    return 0.28 * (x ** 2 - 2.25)


def wave_plot():
    return Plot(0.0, px_y(1000), 1.12, 1.45)


# ---------------------------------------------------------------- 2 · türev = teğetin eğimi
class S2Turev(Timed, Scene):
    S0, D = 4.55, 17.16 - 4.55

    def construct(self):
        P = wave_plot()
        ax = Line(P.c(-3.2, 0), P.c(3.2, 0), color=INK, stroke_width=3)
        cv = P.curve(g, -2.95, 3.05)
        lx = T("x", 36, MUT, slant=ITALIC).next_to(ax, RIGHT, buff=0.1)
        lf = T("f(x)", 40, INK, slant=ITALIC).next_to(cv.get_end(), UP, buff=0.12)
        self.play(Create(ax), FadeIn(lx), run_time=0.5)
        self.play(Create(cv), run_time=1.2)
        self.play(FadeIn(lf), run_time=0.25)

        # ne kadar hızlı değişiyor: nokta eğri üstünde yol alır
        self.at(6.95)
        x = ValueTracker(-2.75)
        dot = always_redraw(lambda: Dot(P.c(x.get_value(), g(x.get_value())), radius=0.13, color=ACC).set_z_index(5))
        drop = always_redraw(lambda: DashedLine(P.c(x.get_value(), 0), P.c(x.get_value(), g(x.get_value())),
                                                color=MUT, stroke_width=2.5, dash_length=0.1))
        self.play(FadeIn(dot), FadeIn(drop), run_time=0.25)
        self.play(x.animate.set_value(0.4), run_time=2.0, rate_func=smooth)

        # o noktadaki eğim
        self.at(9.7)
        self.play(x.animate.set_value(-0.35), run_time=0.8)
        self.at(10.9)
        ring = Circle(radius=0.3, color=ACC, stroke_width=4).move_to(P.c(-0.35, g(-0.35)))
        self.play(Create(ring), run_time=0.5)
        self.at(12.1)
        self.play(FadeOut(ring), run_time=0.25)

        # teğet
        self.at(13.2)
        tl = P.tangent(g, dg, -0.35, 1.7)
        self.play(GrowFromCenter(tl), run_time=0.7)
        lt = T("teğet", 42, ACC2, weight=SEMIBOLD).move_to(P.c(0.75, 2.05))
        self.at(14.4)
        self.play(FadeIn(lt, shift=0.1 * UP), run_time=0.3)

        self.at(15.3)
        tan = always_redraw(lambda: P.tangent(g, dg, x.get_value(), 1.7))
        self.remove(tl)
        self.add(tan)
        self.bring_to_front(dot)
        self.play(FadeOut(lt), x.animate.set_value(2.45), run_time=1.35, rate_func=smooth)
        self.finish()


# ---------------------------------------------------------------- 3 · f(x) = x²
class S3Kare(Timed, Scene):
    S0, D = 17.16, 28.06 - 17.16

    def construct(self):
        f = lambda x: x * x
        df = lambda x: 2 * x
        P = Plot(0.15, px_y(1030), 1.0, 0.345)
        ax = P.axes(-1.5, 3.75, 0, 12.0)
        cv = P.curve(f, -1.5, 3.42)
        nums = VGroup(*[T(str(i), 28, MUT).next_to(P.c(i, 0), DOWN, buff=0.08) for i in (1, 2, 3)])
        y9 = T("9", 28, MUT).next_to(P.c(0, 9), LEFT, buff=0.1)
        self.play(Create(ax), FadeIn(nums), run_time=0.6)

        Y = px_y(458)
        e1 = T("f(x) = x²", 44, INK)
        e2 = T("f′(x) = 2x", 44, ACC)
        e3 = T("f′(3) = 6", 44, ACC2, weight=SEMIBOLD)
        VGroup(e1, e2, e3).arrange(RIGHT, buff=0.42).move_to([0, Y, 0])
        self.at(18.95)
        self.play(FadeIn(e1), Create(cv), run_time=1.6)
        self.at(20.8)
        self.play(FadeIn(e2), run_time=0.4)

        self.at(22.1)
        p = P.c(3, 9)
        h = DashedLine(P.c(0, 9), p, color=MUT, stroke_width=2.5, dash_length=0.1)
        v = DashedLine(P.c(3, 0), p, color=MUT, stroke_width=2.5, dash_length=0.1)
        dot = Dot(p, radius=0.12, color=ACC).set_z_index(5)
        self.play(Create(v), run_time=0.35)
        self.play(FadeIn(dot), Create(h), FadeIn(y9), run_time=0.35)
        tl = P.tangent(f, df, 3, 1.15)
        self.play(GrowFromCenter(tl), run_time=0.45)
        self.at(23.5)
        self.play(FadeIn(e3, shift=0.1 * UP), run_time=0.35)

        # x biraz artarsa: büyüteç (gerçek oranlar, 5x yakınlaştırma)
        self.at(24.2)
        C = np.array([-2.45, px_y(790), 0]); R = 1.42
        small = Circle(radius=0.22, color=INK, stroke_width=3).move_to(p)
        big = Circle(radius=R, color=INK, stroke_width=4, fill_color=SURF, fill_opacity=1).move_to(C)
        d1 = Line(small.point_at_angle(PI * 0.62), big.point_at_angle(PI * 0.32), color=MUT, stroke_width=2)
        d2 = Line(small.point_at_angle(PI * 1.3), big.point_at_angle(-PI * 0.28), color=MUT, stroke_width=2)
        K = 8.2
        o = C + np.array([-0.5, -0.78, 0])          # büyüteçte (3, 9)
        Z = lambda a, b: o + np.array([a * P.ux * K, b * P.uy * K, 0])
        zc = ParametricFunction(lambda t: Z(t, 6 * t + t * t), t_range=[-0.036, 0.1165, 0.005], color=INK, stroke_width=7)
        zt = Line(Z(-0.036, -0.216), Z(0.118, 0.708), color=ACC2, stroke_width=6)
        zd = Dot(o, radius=0.12, color=ACC)
        self.play(Create(small), run_time=0.25)
        self.play(FadeIn(big), FadeIn(d1), FadeIn(d2), FadeIn(zc), FadeIn(zt), FadeIn(zd), run_time=0.4)
        a, b, c = Z(0, 0), Z(0.1, 0), Z(0.1, 0.6)
        dx = Line(a, b, color=ACC, stroke_width=7); dy = Line(b, c, color=ACC2, stroke_width=7)
        ldx = T("0,1", 34, ACC, weight=SEMIBOLD).next_to(dx, DOWN, buff=0.1)
        ldy = T("0,6", 34, ACC2, weight=SEMIBOLD).next_to(dy, RIGHT, buff=0.08)
        self.at(25.0)
        self.play(Create(dx), FadeIn(ldx), run_time=0.45)
        self.at(25.75)
        self.play(Create(dy), run_time=0.7)
        self.play(FadeIn(ldy), run_time=0.25)
        self.finish()


# ---------------------------------------------------------------- 4 · işaret: + / − / 0
class S4Isaret(Timed, Scene):
    S0, D = 28.06, 36.16 - 28.06

    def construct(self):
        P = wave_plot()
        ax = Line(P.c(-3.2, 0), P.c(3.2, 0), color=INK, stroke_width=3)
        cv = P.curve(g, -2.95, 3.05)
        x = ValueTracker(-2.85)
        col = lambda s: ACC if s > 0.04 else (ACC2 if s < -0.04 else INK)
        tan = always_redraw(lambda: P.tangent(g, dg, x.get_value(), 1.15, color=col(dg(x.get_value())), w=7))
        dot = always_redraw(lambda: Dot(P.c(x.get_value(), g(x.get_value())), radius=0.13, color=INK).set_z_index(5))
        cap = T("eğim", 50, MUT).move_to([0, px_y(480), 0]).align_to(np.array([-0.15, 0, 0]), RIGHT)

        def val():
            s = dg(x.get_value())
            s = 0.0 if abs(s) < 0.04 else s
            t = f"{abs(s):.1f}".replace(".", ",")
            t = ("+" if s > 0 else "−" if s < 0 else "") + ("0" if s == 0 else t)
            m = T(t, 64, col(s), weight=SEMIBOLD)
            return m.move_to([0, px_y(477), 0]).align_to(np.array([0.15, 0, 0]), LEFT)
        v = always_redraw(val)
        self.add(ax)
        self.play(FadeIn(cv), FadeIn(tan), FadeIn(dot), FadeIn(cap), FadeIn(v), run_time=0.3)
        self.at(28.45)
        self.play(x.animate.set_value(-1.9), run_time=1.65, rate_func=linear)
        self.play(x.animate.set_value(-1.0), run_time=0.35, rate_func=linear)
        self.at(30.5)
        self.play(x.animate.set_value(0.75), run_time=1.5, rate_func=linear)
        self.at(32.05)
        self.play(x.animate.set_value(1.5), run_time=0.6, rate_func=smooth)
        self.at(33.9)
        ld = T("dip", 44, INK, weight=SEMIBOLD).next_to(P.c(1.5, g(1.5)), UP, buff=0.3)
        self.play(FadeIn(ld, shift=0.1 * DOWN), run_time=0.3)
        self.at(34.45)
        t2 = P.tangent(g, dg, -1.5, 1.15, color=INK, w=7)
        d2 = Dot(P.c(-1.5, g(-1.5)), radius=0.13, color=INK).set_z_index(5)
        lt = T("tepe", 44, INK, weight=SEMIBOLD).next_to(P.c(-1.5, g(-1.5)), UP, buff=0.2)
        self.play(GrowFromCenter(t2), FadeIn(d2), FadeIn(lt, shift=0.1 * UP), run_time=0.4)
        self.finish()
