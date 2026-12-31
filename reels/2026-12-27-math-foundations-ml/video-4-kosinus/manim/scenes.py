"""Math Foundations for ML · 4 · Kosinüs benzerliği — Manim sahneleri.

Zamanlar assets/audio/voice.m4a kelime zamanlarına göre (mutlak saniye).
Render (bu klasörde):  /opt/manim-venv/bin/manim -qh --fps 30 scenes.py <Sahne>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa


def arc_between(o, r, a0, a1, color=INK, w=4):
    lo, hi = min(a0, a1), max(a0, a1)
    return Arc(radius=r, start_angle=lo, angle=hi - lo, arc_center=o, color=color, stroke_width=w)


def tr(v):
    return f"{v:.2f}".replace("-", "−").replace(".", ",")


# ---------------------------------------------------------------- 1 · giriş
class S1Giris(Timed, Scene):
    S0, D = 0.0, 8.19

    def construct(self):
        p, _ = plane([-0.5, 4.5], [-0.5, 4.5], 0.6, [0, px_y(890), 0], labels=False)
        self.play(Create(p), run_time=0.9)
        a = arrow(p, (0, 0), (4, 1.6), ACC)
        b = arrow(p, (0, 0), (1.6, 4), ACC2)
        self.play(GrowArrow(a), GrowArrow(b), run_time=0.7)
        self.at(3.4)
        o = p.c2p(0, 0); u = p.c2p(1, 0)[0] - o[0]
        arc = arc_between(o, 1.3 * u, np.arctan2(1.6, 4), np.arctan2(4, 1.6))
        th = theta(44).move_to(o + 1.75 * u * np.array([np.cos(PI / 4), np.sin(PI / 4), 0]))
        self.play(Create(arc), FadeIn(th), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- 2 · yön mü uzunluk mu
class S2Yon(Timed, Scene):
    S0, D = 8.19, 15.19 - 8.19

    def construct(self):
        p, nums = plane([-0.5, 4.5], [-0.4, 3.6], 0.8, [0, px_y(800), 0])
        o = p.c2p(0, 0); u = p.c2p(1, 0)[0] - o[0]
        self.play(Create(p), FadeIn(nums), run_time=0.6)
        A, B = np.array([0.9, 1.2]), np.array([4.0, 2.2])
        a = arrow(p, (0, 0), A, ACC); b = arrow(p, (0, 0), B, ACC2)
        self.play(GrowArrow(a), GrowArrow(b), run_time=0.6)
        self.at(11.13)
        la = TB("kısa", 34, ACC).next_to(p.c2p(*A), UP, buff=0.1)
        lb = TB("uzun", 34, ACC2).next_to(p.c2p(*B), RIGHT, buff=0.12)
        self.play(FadeIn(la), FadeIn(lb), run_time=0.35)
        self.at(12.35)
        R = 2.6
        An, Bn = A / np.linalg.norm(A) * R, B / np.linalg.norm(B) * R
        a2 = arrow(p, (0, 0), An, ACC); b2 = arrow(p, (0, 0), Bn, ACC2)
        circ = Arc(radius=R * u, start_angle=-0.05, angle=PI / 2 + 0.1, arc_center=o, color=MUT, stroke_width=2)
        circ.set_stroke(opacity=0.6)
        self.play(FadeOut(la), FadeOut(lb), Transform(a, a2), Transform(b, b2), Create(circ), run_time=0.8)
        arc = arc_between(o, 1.1 * u, np.arctan2(*B[::-1]), np.arctan2(*A[::-1]), INK)
        mid = (np.arctan2(*B[::-1]) + np.arctan2(*A[::-1])) / 2
        th = theta(40).move_to(o + 1.5 * u * np.array([np.cos(mid), np.sin(mid), 0]))
        yl = eqline(T("sadece yön:", 46, INK), T("aradaki açı", 46, INK, weight=SEMIBOLD), th.copy(), buff=0.2)
        self.at(13.26)
        self.play(Create(arc), FadeIn(th), FadeIn(yl), run_time=0.5)
        self.finish()


# ---------------------------------------------------------------- 3 · formül
class S3Formul(Timed, Scene):
    S0, D = 15.19, 20.12 - 15.19

    def construct(self):
        num_ = VGroup(T("a", 70, ACC, slant=ITALIC), T("·", 70, INK), T("b", 70, ACC2, slant=ITALIC)).arrange(RIGHT, buff=0.18)
        den = VGroup(norm_of("a", 70, ACC), norm_of("b", 70, ACC2)).arrange(RIGHT, buff=0.3)
        fr = frac(num_, den, INK, 4)
        f = VGroup(cos_theta(70), T("=", 70, INK), fr).arrange(RIGHT, buff=0.3).move_to([0, px_y(720), 0])
        self.play(FadeIn(f[0]), FadeIn(f[1]), run_time=0.4)
        self.at(16.11)
        n1 = T("nokta çarpım", 36, MUT).next_to(num_, UP, buff=0.3)
        self.play(FadeIn(num_, shift=0.1 * DOWN), Create(fr[1]), FadeIn(n1), run_time=0.5)
        self.at(17.26)
        n2 = T("normların çarpımı", 36, MUT).next_to(den, DOWN, buff=0.35)
        self.play(FadeIn(den, shift=0.1 * UP), FadeIn(n2), run_time=0.5)
        self.at(18.9)
        box = SurroundingRectangle(f, color=ACC, buff=0.3, corner_radius=0.15, stroke_width=3)
        self.play(Create(box), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- 4 · örnek
class S4Ornek(Timed, Scene):
    S0, D = 20.12, 37.08 - 20.12

    def construct(self):
        p, nums = plane([-0.5, 4.5], [-0.4, 4.4], 0.72, [0, px_y(822), 0])
        o = p.c2p(0, 0); u = p.c2p(1, 0)[0] - o[0]
        self.play(Create(p), FadeIn(nums), run_time=0.6)
        Y = px_y(478)
        self.at(21.1)
        a = arrow(p, (0, 0), (3, 4), ACC); b = arrow(p, (0, 0), (4, 3), ACC2)
        la = TB("a = [3, 4]", 34, ACC).next_to(p.c2p(3, 4), UP, buff=0.08)
        lb = TB("b = [4, 3]", 34, ACC2).next_to(p.c2p(4, 3), RIGHT, buff=0.1).shift(DOWN * 0.1)
        self.play(GrowArrow(a), FadeIn(la), run_time=0.4)
        self.play(GrowArrow(b), FadeIn(lb), run_time=0.4)

        cur = {"m": None}

        def swap(m, rt=0.35):
            if cur["m"] is None:
                self.play(FadeIn(m), run_time=rt)
            else:
                self.play(FadeOut(cur["m"]), FadeIn(m), run_time=rt)
            cur["m"] = m

        self.at(22.28)
        swap(eqline(T("a · b", 50, INK), T("=", 50, INK), T("3×4 + 4×3", 50, INK), T("=", 50, INK),
                    T("24", 52, INK, weight=SEMIBOLD), y=Y))
        self.at(24.09)
        swap(eqline(norm_of("a", 50, ACC), T("= 5,", 50, INK), norm_of("b", 50, ACC2), T("= 5", 50, INK), buff=0.2, y=Y))
        self.at(26.09)
        swap(eqline(norm_of("a", 50, ACC), norm_of("b", 50, ACC2), T("= 5 × 5 =", 50, INK),
                    T("25", 52, INK, weight=SEMIBOLD), buff=0.2, y=Y))
        self.at(28.19)
        fr = frac(T("24", 44, INK), T("25", 44, INK))
        e = eqline(cos_theta(50), T("=", 50, INK), fr, buff=0.25, y=Y)
        swap(e)
        self.at(30.6)
        r = T("= 0,96", 54, INK, weight=SEMIBOLD).next_to(e, RIGHT, buff=0.25)
        VGroup(e.copy(), r)
        self.play(e.animate.shift(LEFT * (r.width + 0.25) / 2), FadeIn(r.shift(LEFT * (r.width + 0.25) / 2)), run_time=0.4)
        self.at(32.19)
        a0, a1 = np.arctan2(3, 4), np.arctan2(4, 3)
        arc = arc_between(o, 1.4 * u, a0, a1, INK)
        th = theta(38).move_to(o + 1.85 * u * np.array([np.cos(PI / 4), np.sin(PI / 4), 0]))
        self.play(Create(arc), FadeIn(th), run_time=0.5)
        self.at(34.4)
        deg = VGroup(theta(38), T("≈ 16°", 36, INK)).arrange(RIGHT, buff=0.12)
        deg.add_to_back(BackgroundRectangle(deg, color=BG, fill_opacity=0.92, buff=0.08))
        deg.move_to(p.c2p(3.3, 0.75))
        self.play(FadeIn(deg), Indicate(arc, color=ACC, scale_factor=1.0), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- 5 · 1, 0, −1
class S5Donme(Timed, Scene):
    S0, D = 37.08, 44.19 - 37.08

    def construct(self):
        C = np.array([0, px_y(790), 0]); R = 1.45
        circ = Circle(radius=R, color=GRID, stroke_width=3).move_to(C)
        axis = VGroup(Line(C + LEFT * (R + 0.35), C + RIGHT * (R + 0.35), color=GRID, stroke_width=2),
                      Line(C + DOWN * (R + 0.35), C + UP * (R + 0.35), color=GRID, stroke_width=2))
        ang = ValueTracker(40 * DEGREES)
        a = Arrow(C, C + RIGHT * R, buff=0, color=ACC, stroke_width=8, tip_length=0.28)
        b = always_redraw(lambda: Arrow(C, C + R * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
                                        buff=0, color=ACC2, stroke_width=8, tip_length=0.28))
        arc = always_redraw(lambda: Arc(radius=0.45, start_angle=0, angle=max(ang.get_value(), 0.001),
                                        arc_center=C, color=INK, stroke_width=4))
        # canlı değer
        lab = cos_theta(52)
        eq = T("=", 52, INK)
        head = VGroup(lab, eq).arrange(RIGHT, buff=0.22)

        def val():
            v = np.cos(ang.get_value())
            t = T(tr(v + 0.0), 52, INK, weight=SEMIBOLD)
            g = VGroup(head.copy(), t).arrange(RIGHT, buff=0.22).move_to([0, EQ, 0])
            return g
        value = always_redraw(val)
        # gösterge
        GY = px_y(1012); GW = 2.6
        gl = Line([-GW, GY, 0], [GW, GY, 0], color=INK, stroke_width=3)
        ticks = VGroup(*[Line([x, GY - 0.1, 0], [x, GY + 0.1, 0], color=INK, stroke_width=3) for x in (-GW, 0, GW)])
        tl = VGroup(T("−1 · ters", 30, MUT).next_to([-GW, GY, 0], DOWN, buff=0.16),
                    T("0 · dik", 30, MUT).next_to([0, GY, 0], DOWN, buff=0.16),
                    T("1 · aynı", 30, MUT).next_to([GW, GY, 0], DOWN, buff=0.16))
        dot = always_redraw(lambda: Dot([GW * np.cos(ang.get_value()), GY, 0], radius=0.13, color=ACC2))
        self.play(Create(circ), FadeIn(axis), GrowArrow(a), FadeIn(b), FadeIn(arc), FadeIn(value),
                  Create(gl), FadeIn(ticks), FadeIn(tl), FadeIn(dot), run_time=0.5)
        self.at(37.7)
        self.play(ang.animate.set_value(0), run_time=0.9, rate_func=smooth)
        self.play(tl[2].animate.set_color(ACC2), run_time=0.25)
        self.at(39.2)
        self.play(tl[2].animate.set_color(MUT), ang.animate.set_value(PI / 2), run_time=1.2, rate_func=smooth)
        sq = VGroup(Line(C + RIGHT * 0.28, C + RIGHT * 0.28 + UP * 0.28), Line(C + UP * 0.28, C + RIGHT * 0.28 + UP * 0.28)).set_stroke(INK, 3)
        self.play(tl[1].animate.set_color(ACC2), FadeIn(sq), run_time=0.25)
        self.at(42.0)
        self.play(tl[1].animate.set_color(MUT), FadeOut(sq), ang.animate.set_value(PI), run_time=1.3, rate_func=smooth)
        self.play(tl[0].animate.set_color(ACC2), run_time=0.25)
        self.finish()


# ---------------------------------------------------------------- 6 · uzunluk önemli değil
class S6Uzunluk(Timed, Scene):
    S0, D = 44.19, 51.18 - 44.19

    def construct(self):
        p, nums = plane([-0.5, 6.5], [-0.5, 8.5], 0.46, [0, px_y(805), 0], step=2)
        self.play(Create(p), FadeIn(nums), run_time=0.6)
        a = arrow(p, (0, 0), (3, 4), ACC, 9)
        la = TB("a = [3, 4]", 32, ACC).next_to(p.c2p(3, 4), RIGHT, buff=0.15)
        self.play(GrowArrow(a), FadeIn(la), run_time=0.4)
        self.at(46.1)
        c = arrow(p, (0, 0), (6, 8), ACC2, 5)
        lc = TB("c = [6, 8]", 32, ACC2).next_to(p.c2p(6, 8), RIGHT, buff=0.1)
        lc.shift(LEFT * max(0, lc.get_right()[0] - 3.9))
        self.play(GrowArrow(c), FadeIn(lc), run_time=0.6)
        self.add(a)

        cur = {"m": None}

        def swap(m):
            if cur["m"] is None:
                self.play(FadeIn(m), run_time=0.3)
            else:
                self.play(FadeOut(cur["m"]), FadeIn(m), run_time=0.3)
            cur["m"] = m

        self.at(46.7)
        swap(eqline(T("a · c = 3×6 + 4×8 =", 46, INK), T("50", 48, INK, weight=SEMIBOLD)))
        self.at(47.83)
        swap(eqline(norm_of("a", 46, ACC), norm_of("c", 46, ACC2), T("= 5 × 10 =", 46, INK),
                    T("50", 48, INK, weight=SEMIBOLD), buff=0.18))
        self.at(48.5)
        swap(eqline(cos_theta(48), T("=", 48, INK), frac(T("50", 40, INK), T("50", 40, INK)),
                    T("= 1", 50, INK, weight=SEMIBOLD), buff=0.22, y=px_y(478)))
        self.at(49.1)
        line = DashedLine(p.c2p(0, 0), p.c2p(6.3, 8.4), color=MUT, stroke_width=2, dash_length=0.12)
        same = TB("aynı yön", 32, MUT).move_to(p.c2p(3.0, 7.0))
        self.play(Create(line), FadeIn(same), run_time=0.5)
        self.finish()


# ---------------------------------------------------------------- 7 · embedding
class S7Embed(Timed, Scene):
    S0, D = 51.18, 64.08 - 51.18

    def construct(self):
        O = np.array([-2.3, px_y(938), 0]); R = 2.8
        words = [("vergi", -5, MUT), ("araba", 26, MUT), ("kedi", 62, ACC), ("köpek", 74, ACC)]
        dot0 = Dot(O, radius=0.07, color=INK)
        self.play(FadeIn(dot0), run_time=0.3)

        def tip(d, r=R):
            return O + r * np.array([np.cos(d * DEGREES), np.sin(d * DEGREES), 0])

        labels, arrows = VGroup(), VGroup()
        for w, d, col in words:
            l = T(w, 38, INK if col == ACC else MUT)
            l.next_to(tip(d), LEFT if w == "köpek" else RIGHT, buff=0.15)
            labels.add(l)
            arrows.add(Arrow(O, tip(d), buff=0, color=col, stroke_width=7, tip_length=0.26))
        self.at(51.7)
        self.play(LaggedStart(*[FadeIn(l, scale=0.9) for l in labels], lag_ratio=0.15), run_time=0.8)
        self.at(53.66)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.12), run_time=0.8)
        note = T("temsilî çizim", 28, MUT).move_to([2.6, px_y(650), 0])
        self.play(FadeIn(note), run_time=0.3)

        self.at(55.42)
        k1 = arc_between(O, 1.3, 62 * DEGREES, 74 * DEGREES, ACC, 5)
        v1 = TB("0,98", 34, ACC, weight=SEMIBOLD).move_to(O + 1.75 * np.array([np.cos(68 * DEGREES), np.sin(68 * DEGREES), 0]))
        t1 = eqline(T("yakın anlam = yakın yön", 40, INK))
        self.play(Create(k1), FadeIn(v1), FadeIn(t1), arrows[0].animate.set_opacity(0.35),
                  arrows[1].animate.set_opacity(0.35), run_time=0.5)
        self.at(57.6)
        k2 = arc_between(O, 0.85, -5 * DEGREES, 62 * DEGREES, MUT, 4)
        v2 = TB("0,39", 34, MUT, weight=SEMIBOLD).move_to(O + 1.25 * np.array([np.cos(29 * DEGREES), np.sin(29 * DEGREES), 0]))
        self.play(Create(k2), FadeIn(v2), arrows[0].animate.set_opacity(1), run_time=0.5)

        self.at(59.2)
        q = Arrow(O, tip(67, R * 0.8), buff=0, color=ACC2, stroke_width=7, tip_length=0.26)
        ql = TB("sorgu", 34, ACC2).move_to(O + np.array([1.6, 0.95, 0]))
        t2 = eqline(T("en yakın yön = en benzer metin", 38, INK))
        self.play(FadeOut(VGroup(k1, v1, k2, v2)), FadeOut(t1), FadeIn(t2),
                  arrows[0].animate.set_opacity(0.3), arrows[1].animate.set_opacity(0.3),
                  labels[0].animate.set_opacity(0.4), labels[1].animate.set_opacity(0.4), run_time=0.45)
        self.play(GrowArrow(q), FadeIn(ql), run_time=0.5)
        self.at(61.5)
        self.play(*[a.animate.set_stroke(width=11) for a in arrows[2:]], Indicate(labels[2], color=ACC), Indicate(labels[3], color=ACC), run_time=0.7)
        self.finish()
