"""Math Foundations for ML · 3 · Normlar — Manim sahneleri.

Zamanlar assets/audio/voice.m4a kelime zamanlarına göre (mutlak saniye).
Render (bu klasörde):  /opt/manim-venv/bin/manim -qh --fps 30 scenes.py <Sahne>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa


def plane(xr, yr, unit, center, labels=True, opacity=1.0):
    p = NumberPlane(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
                    x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
                    background_line_style={"stroke_color": GRID, "stroke_width": 2, "stroke_opacity": opacity},
                    axis_config={"stroke_color": INK, "stroke_width": 3, "stroke_opacity": opacity})
    p.shift(np.array(center) - p.c2p((xr[0] + xr[1]) / 2, (yr[0] + yr[1]) / 2))
    nums = VGroup()
    if labels:
        for x in range(int(np.ceil(xr[0])), int(np.floor(xr[1])) + 1):
            if x:
                nums.add(T(num(x), 26, MUT).next_to(p.c2p(x, 0), DOWN, buff=0.1))
        for y in range(int(np.ceil(yr[0])), int(np.floor(yr[1])) + 1):
            if y:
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


def eqline(*parts, buff=0.18):
    return VGroup(*parts).arrange(RIGHT, buff=buff).move_to([0, EQ, 0])


# ---------------------------------------------------------------- 1 · giriş
class S1Giris(Timed, Scene):
    S0, D = 0.0, 5.75

    def construct(self):
        p, nums = plane([-0.5, 4.5], [-0.5, 4.5], 0.6, [0, px_y(855), 0], labels=False)
        self.play(Create(p), run_time=0.9)
        x = arrow(p, (0, 0), (3, 4), ACC, 8)
        self.play(GrowArrow(x), run_time=0.6)
        self.at(3.3)
        q = VGroup(norm_of("x", 56, ACC), T("= ?", 56, INK)).arrange(RIGHT, buff=0.2)
        q.next_to(p.c2p(3, 4), RIGHT, buff=0.25).shift(DOWN * 0.2)
        self.play(FadeIn(q, shift=0.1 * UP), run_time=0.4)
        self.finish()


# ---------------------------------------------------------------- 2 · L2, L1, L∞
class S2Normlar(Timed, Scene):
    S0, D = 5.75, 29.26

    def construct(self):
        p, nums = plane([-0.5, 4.5], [-0.4, 4.4], 0.72, [0, px_y(803), 0])
        self.play(Create(p), FadeIn(nums), run_time=0.8)
        x = arrow(p, (0, 0), (3, 4), ACC)
        lx = TB("x = [3, 4]", 36, ACC).next_to(p.c2p(3, 4), RIGHT, buff=0.15)
        self.play(GrowArrow(x), FadeIn(lx), run_time=0.6)
        self.at(7.0)
        q = eqline(norm_of("x", 60, ACC), T("= tek bir sayı", 50, INK))
        self.play(FadeIn(q), run_time=0.4)

        # L2 · Pisagor
        self.at(11.3)
        self.play(FadeOut(q), run_time=0.3)
        self.at(13.27)
        h = Line(p.c2p(0, 0), p.c2p(3, 0), color=ACC2, stroke_width=6)
        v = Line(p.c2p(3, 0), p.c2p(3, 4), color=ACC2, stroke_width=6)
        ra = VMobject(stroke_color=INK, stroke_width=3).set_points_as_corners(
            [p.c2p(2.7, 0), p.c2p(2.7, 0.3), p.c2p(3, 0.3)])
        l3 = TB("3", 40, ACC2, weight=SEMIBOLD).move_to(p.c2p(1.5, 0) + UP * 0.3)
        l4 = TB("4", 40, ACC2, weight=SEMIBOLD).next_to(v, RIGHT, buff=0.15)
        self.play(Create(h), FadeIn(l3), run_time=0.5)
        self.at(14.99)
        self.play(Create(v), Create(ra), FadeIn(l4), run_time=0.5)
        self.at(17.42)
        inner = VGroup(T("3² + 4²", 56, INK))
        r = sqrt_of(inner)
        e2 = eqline(norm_of("x", 56, ACC, "2"), T("=", 56, INK), r, buff=0.25)
        self.play(FadeIn(e2), run_time=0.5)
        self.at(19.4)
        five = T("= 5", 56, INK, weight=SEMIBOLD).next_to(e2, RIGHT, buff=0.25)
        VGroup(e2, five).move_to([0, EQ, 0])
        mid = (p.c2p(0, 0) + p.c2p(3, 4)) / 2
        l5 = TB("5", 44, ACC, weight=SEMIBOLD).move_to(mid + np.array([-0.35, 0.25, 0]))
        self.play(FadeIn(five, scale=1.2), FadeIn(l5), run_time=0.45)

        # L1 · Manhattan
        self.at(20.05)
        self.play(FadeOut(VGroup(e2, five, l5, ra)), run_time=0.35)
        self.at(22.4)
        e1 = eqline(norm_of("x", 56, ACC, "1"), T("=", 56, INK), bars(T("3", 56, INK), double=False),
                    T("+", 56, INK), bars(T("4", 56, INK), double=False), buff=0.22)
        self.play(FadeIn(e1[:3]), run_time=0.35)
        self.at(23.1)
        self.play(FadeIn(e1[3:]), run_time=0.3)
        self.at(23.75)
        seven = T("= 7", 56, INK, weight=SEMIBOLD).next_to(e1, RIGHT, buff=0.22)
        VGroup(e1, seven).move_to([0, EQ, 0])
        self.play(FadeIn(seven, scale=1.2), run_time=0.4)
        self.at(24.9)
        mh = TB("Manhattan uzaklığı", 30, MUT).next_to(VGroup(e1, seven), DOWN, buff=0.08)
        self.play(FadeOut(lx), FadeIn(mh), run_time=0.35)
        self.at(26.6)
        pts = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 4)]
        stairs = VMobject(stroke_color=ACC2, stroke_width=7).set_points_as_corners([p.c2p(*q) for q in pts])
        self.play(FadeOut(h), FadeOut(v), Create(stairs), run_time=1.4)
        self.at(29.13)
        cross = VGroup(Line(LEFT, RIGHT), Line(DOWN, UP)).rotate(PI / 4).scale(0.22).set_stroke(ACC2, 6)
        cross.move_to((p.c2p(0, 0) + p.c2p(3, 4)) / 2 + np.array([-0.3, 0.2, 0]))
        self.play(x.animate.set_opacity(0.3), FadeIn(cross, scale=1.4), run_time=0.45)

        # L∞ · en büyük
        self.at(30.6)
        self.play(FadeOut(VGroup(e1, seven, mh, stairs, cross, l3, l4)), x.animate.set_opacity(1), FadeIn(lx), run_time=0.4)
        self.at(31.7)
        einf = eqline(L_label("inf", 46, INK), T(":  en büyük", 44, INK), bars(T("3", 46, INK), double=False),
                      T(",", 46, INK), bars(T("4", 46, INK), double=False), buff=0.18)
        einf[3].align_to(einf[2][1], DOWN).shift(DOWN * 0.07)
        self.play(FadeIn(einf), run_time=0.4)
        hx = Line(p.c2p(0, 0), p.c2p(3, 0), color=MUT, stroke_width=5)
        hy = Line(p.c2p(0, 0), p.c2p(0, 4), color=ACC2, stroke_width=9)
        dx = DashedLine(p.c2p(3, 0), p.c2p(3, 4), color=MUT, stroke_width=2)
        dy = DashedLine(p.c2p(0, 4), p.c2p(3, 4), color=MUT, stroke_width=2)
        self.play(Create(dx), Create(dy), Create(hx), run_time=0.4)
        self.at(33.88)
        four = T("= 4", 50, INK, weight=SEMIBOLD).next_to(einf, RIGHT, buff=0.2)
        VGroup(einf, four).move_to([0, EQ, 0])
        l4b = TB("4", 44, ACC2, weight=SEMIBOLD).next_to(hy, LEFT, buff=0.4)
        self.play(Create(hy), FadeIn(four, scale=1.2), FadeIn(l4b), run_time=0.45)
        self.finish()


# ---------------------------------------------------------------- 3 · birim çemberler
class S3Birim(Timed, Scene):
    S0, D = 35.01, 10.41

    def construct(self):
        U = 1.35
        p, nums = plane([-1.4, 1.4], [-1.4, 1.4], U, [0, px_y(800), 0])
        self.play(Create(p), FadeIn(nums), run_time=0.7)
        self.at(36.36)
        t1 = eqline(T("normu", 40, INK), T("1", 40, INK, weight=SEMIBOLD), T("olan bütün noktalar", 40, INK), buff=0.15)
        self.play(FadeIn(t1), run_time=0.35)
        rng = np.random.default_rng(3)
        angs = np.sort(rng.uniform(0, TAU, 26))
        dots = VGroup(*[Dot(p.c2p(np.cos(a), np.sin(a)), radius=0.06, color=ACC) for a in angs])
        self.at(37.5)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.05), run_time=1.6)

        self.at(39.5)
        circ = Circle(radius=U, color=ACC, stroke_width=6).move_to(p.c2p(0, 0))
        leg = VGroup()
        g2 = VGroup(L_label("2", 40, ACC), T("daire", 36, ACC))
        g1 = VGroup(L_label("1", 40, ACC2), T("elmas", 36, ACC2))
        gi = VGroup(L_label("inf", 40, INK), T("kare", 36, INK))
        for g in (g2, g1, gi):
            g.arrange(RIGHT, buff=0.15)
        leg = VGroup(g2, g1, gi).arrange(RIGHT, buff=0.45).move_to([0, EQ, 0])
        self.play(FadeOut(t1), Create(circ), FadeOut(dots), FadeIn(g2), run_time=0.7)
        self.at(41.5)
        dia = Polygon(*[p.c2p(*q) for q in [(1, 0), (0, 1), (-1, 0), (0, -1)]], color=ACC2, stroke_width=6)
        self.play(Create(dia), FadeIn(g1), run_time=0.7)
        self.at(42.95)
        sq = Polygon(*[p.c2p(*q) for q in [(1, 1), (-1, 1), (-1, -1), (1, -1)]], color=INK, stroke_width=6)
        self.play(Create(sq), FadeIn(gi), run_time=0.7)
        self.finish()


# ---------------------------------------------------------------- 4 · düzenlileştirme
class S4Regul(Timed, Scene):
    S0, D = 45.42, 11.25

    def construct(self):
        W0 = [0.9, -0.5, 0.3, 0.7, -0.2, 0.15]
        W1 = [0.6, -0.2, 0.0, 0.4, 0.0, 0.0]
        W2 = [w * 0.6 for w in W0]
        BY = px_y(800); H = 2.3; BW = 0.42; GAP = 0.18

        def bars_at(cx, ws, color):
            g = VGroup()
            for k, w in enumerate(ws):
                x = cx + (k - 2.5) * (BW + GAP)
                hh = max(abs(w) * H, 0.02)
                r = Rectangle(width=BW, height=hh, stroke_width=0, fill_color=color, fill_opacity=1)
                r.move_to([x, BY + np.sign(w if w else 1) * hh / 2, 0])
                g.add(r)
            return g

        cxs = (-2.05, 2.05)
        base = VGroup(*[Line([c - 1.9, BY, 0], [c + 1.9, BY, 0], color=INK, stroke_width=3) for c in cxs])
        b1 = bars_at(cxs[0], W0, MUT); b2 = bars_at(cxs[1], W0, MUT)
        cap = T("ağırlıklar", 34, MUT).move_to([0, px_y(1020), 0])
        self.play(Create(base), FadeIn(b1), FadeIn(b2), FadeIn(cap), run_time=0.7)
        self.at(47.4)
        h1 = VGroup(L_label("1", 48, ACC2), T("ceza", 40, ACC2)).arrange(RIGHT, buff=0.15).move_to([cxs[0], px_y(520), 0])
        h2 = VGroup(L_label("2", 48, ACC), T("ceza", 40, ACC)).arrange(RIGHT, buff=0.15).move_to([cxs[1], px_y(520), 0])
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.4)

        self.at(50.9)
        self.play(Transform(b1, bars_at(cxs[0], W1, ACC2)), FadeOut(cap), run_time=0.9)
        zeros = VGroup(*[T("0", 30, ACC2, weight=SEMIBOLD).move_to([cxs[0] + (k - 2.5) * (BW + GAP), BY + 0.25, 0])
                         for k, w in enumerate(W1) if w == 0])
        d1 = T("bazıları\ntam 0", 34, ACC2).move_to([cxs[0], px_y(1000), 0])
        self.play(FadeIn(zeros), FadeIn(d1), run_time=0.4)
        self.at(53.8)
        d2 = T("hepsi\nbiraz küçük", 34, ACC).move_to([cxs[1], px_y(1000), 0])
        self.play(Transform(b2, bars_at(cxs[1], W2, ACC)), FadeIn(d2), run_time=0.9)
        self.finish()


# ---------------------------------------------------------------- 5 · Frobenius
class S5Frob(Timed, Scene):
    S0, D = 45.42 + 11.25, 64.98 - 56.67

    def construct(self):
        M = Mat([[1, 2], [2, 4]], ACC, 64, cw=1.1, rh=0.95).move_to([0, px_y(600), 0])
        lm = T("A", 44, ACC, slant=ITALIC).next_to(M, LEFT, buff=0.4)
        self.play(FadeIn(M), FadeIn(lm), run_time=0.5)
        self.at(59.6)
        sq = [[1, 4], [4, 16]]
        news = VGroup()
        for i in range(2):
            for j in range(2):
                t = T(f"{M.E[i][j].text}²", 52, ACC2).move_to(M.cell(i, j))
                news.add(t)
        self.play(*[Transform(M.E[i][j], news[2 * i + j]) for i in range(2) for j in range(2)], run_time=0.6)
        self.at(61.35)
        s = VGroup(T("1 + 4 + 4 + 16", 56, INK), T("= 25", 56, INK, weight=SEMIBOLD)).arrange(RIGHT, buff=0.25)
        s.move_to([0, px_y(800), 0])
        self.play(FadeIn(s, shift=0.1 * UP), run_time=0.45)
        self.at(61.95)
        r = VGroup(norm_of("A", 58, ACC, "F"), T("=", 58, INK), sqrt_of(T("25", 58, INK)),
                   T("= 5", 58, INK, weight=SEMIBOLD)).arrange(RIGHT, buff=0.25).move_to([0, px_y(930), 0])
        self.play(FadeIn(r), run_time=0.5)
        self.at(63.2)
        n = T("[1, 2, 2, 4] vektörünün L2 normu gibi", 32, MUT).move_to([0, px_y(1030), 0])
        self.play(FadeIn(n), run_time=0.35)
        self.finish()


# ---------------------------------------------------------------- 6 · doğrusal bağımsızlık
class S6Bagimsiz(Timed, Scene):
    S0, D = 64.98, 93.51 - 64.98

    def construct(self):
        p, nums = plane([-1, 4], [-0.6, 4.4], 0.8, [0, px_y(800), 0])
        self.play(Create(p), FadeIn(nums), run_time=0.8)
        u = arrow(p, (0, 0), (1, 2), ACC)
        lu = TB("u = [1, 2]", 36, ACC).next_to(p.c2p(1, 2), RIGHT, buff=0.15)
        self.at(69.6)
        self.play(GrowArrow(u), FadeIn(lu), run_time=0.5)

        def say(txt, color=INK, t=None):
            m = T(txt, 44, color).move_to([0, EQ, 0])
            return m

        cur = {"m": None}

        def swap(txt, color=INK):
            m = say(txt, color)
            if cur["m"] is None:
                self.play(FadeIn(m), run_time=0.35)
            else:
                self.play(FadeOut(cur["m"]), FadeIn(m), run_time=0.35)
            cur["m"] = m

        self.at(70.9)
        span = Line(p.c2p(-0.3, -0.6), p.c2p(2.2, 4.4), color=ACC, stroke_width=3).set_opacity(0.5)
        swap("u'nun katları: bir doğru", MUT)
        self.play(Create(span), run_time=0.6)

        self.at(76.1)
        w = arrow(p, (0, 0), (2, 4), ACC2, 6)
        self.bring_to_front(u)
        lw = TB("w = [2, 4]", 36, ACC2).next_to(p.c2p(2, 4), RIGHT, buff=0.15)
        self.play(GrowArrow(w), FadeIn(lw), run_time=0.5)
        self.bring_to_front(u)
        self.at(78.35)
        swap("w = 2 · u")
        self.at(81.4)
        self.play(span.animate.set_stroke(ACC2, 6, 0.9), run_time=0.4)
        self.at(82.9)
        swap("aynı doğru: bağımlı", ACC2)

        self.at(84.27)
        self.play(FadeOut(w), FadeOut(lw), span.animate.set_stroke(ACC, 3, 0.35), run_time=0.4)
        v = arrow(p, (0, 0), (3, 1), ACC2)
        lv = TB("v = [3, 1]", 36, ACC2).next_to(p.c2p(3, 1), RIGHT, buff=0.15)
        self.play(GrowArrow(v), FadeIn(lv), run_time=0.5)
        self.at(86.3)
        fill = Rectangle(width=p.width, height=p.height, stroke_width=0, fill_color=ACC, fill_opacity=0.10).move_to(p)
        combos = VGroup()
        for a, b in [(1, 1), (-0.5, 1), (1.5, -0.3), (0.3, 0.5), (-0.3, 1.2), (2, 0.2)]:
            q = np.array([1, 2]) * a + np.array([3, 1]) * b
            if -1 < q[0] < 4 and -0.6 < q[1] < 4.4:
                combos.add(Dot(p.c2p(*q), radius=0.07, color=INK))
        self.bring_to_back(fill); self.bring_to_back(p)
        self.play(FadeIn(fill), LaggedStart(*[FadeIn(d, scale=0.5) for d in combos], lag_ratio=0.12), run_time=0.9)
        swap("bütün düzlem: bağımsız", ACC)
        self.at(88.6)
        swap("2 bağımsız yön = 2 yeni bilgi", INK)
        self.finish()
