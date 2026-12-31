"""Math Foundations for ML · 5 · Matris işlemleri — Manim sahneleri.

Zamanlar assets/audio/voice.m4a kelime zamanlarına göre (mutlak saniye).
Render (bu klasörde):  /opt/manim-venv/bin/manim -qh --fps 30 scenes.py <Sahne>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa


def sup(base, s, size, color=INK, scolor=None):
    b = T(base, size, color, slant=ITALIC)
    t = T(s, int(size * 0.6), scolor or color).next_to(b, UR, buff=0.02).shift(DOWN * size / 120 * 0.18)
    return VGroup(b, t)


def shape_lbl(r, c, size=44, color=MUT):
    return T(f"{r} × {c}", size, color)


# ---------------------------------------------------------------- 1 · giriş
class S1Giris(Timed, Scene):
    S0, D = 0.0, 5.37

    def construct(self):
        y = px_y(860)
        toks = VGroup(sup("A", "T", 96, ACC, ACC2), VGroup(T("2", 96, ACC2), T("A", 96, ACC, slant=ITALIC)).arrange(RIGHT, buff=0.08),
                      VGroup(T("A", 96, ACC, slant=ITALIC), T("x", 96, ACC2, slant=ITALIC)).arrange(RIGHT, buff=0.08))
        toks.arrange(RIGHT, buff=1.1).move_to([0, y, 0])
        nums = VGroup(*[T(str(i), 34, MUT).next_to(t, DOWN, buff=0.35) for i, t in zip((1, 2, 3), toks)])
        self.at(3.6)
        self.play(LaggedStart(*[FadeIn(t, shift=0.15 * UP) for t in toks], lag_ratio=0.3), FadeIn(nums), run_time=1.0)
        self.finish()


# ---------------------------------------------------------------- 2 · transpose
class S2Devrik(Timed, Scene):
    S0, D = 5.37, 17.40 - 5.37

    def construct(self):
        cw, rh, sz = 1.0, 0.95, 60
        A = Mat([[1, 2, 3], [4, 5, 6]], INK, sz, cw=cw, rh=rh).move_to([0, px_y(690), 0])
        TL = A.cell(0, 0)
        la = T("A", 56, ACC, slant=ITALIC).next_to(A, LEFT, buff=0.4)
        sa = shape_lbl(2, 3).next_to(A, RIGHT, buff=0.45)
        self.play(FadeIn(A), FadeIn(la), run_time=0.5)
        self.play(FadeIn(sa), run_time=0.3)

        self.at(8.21)
        for j in range(3):
            A.E[0][j].set_color(ACC)
            A.E[1][j].set_color(ACC2)
        rb0, rb1 = A.row_box(0, ACC), A.row_box(1, ACC2)
        self.play(FadeIn(rb0), FadeIn(rb1), *[Indicate(A.E[0][j], color=ACC, scale_factor=1.1) for j in range(3)], run_time=0.5)

        self.at(8.9)
        AT = Mat([[1, 4], [2, 5], [3, 6]], INK, sz, cw=cw, rh=rh)
        AT.shift(TL - AT.cell(0, 0))
        moves = [A.E[i][j].animate.move_to(TL + np.array([i * cw, -j * rh, 0])) for i in range(2) for j in range(3)]
        lt = sup("A", "T", 56, ACC, ACC2).next_to(AT, LEFT, buff=0.4)
        self.play(FadeOut(rb0), FadeOut(rb1), *moves, Transform(A.lb, AT.lb), Transform(A.rb, AT.rb),
                  Transform(la, lt), FadeOut(sa), run_time=1.4, path_arc=-0.6)
        cb0 = RoundedRectangle(corner_radius=0.1, width=cw * 0.92, height=3 * rh + 0.08, stroke_color=ACC,
                               stroke_width=4, fill_color=ACC, fill_opacity=0.08).move_to(TL + DOWN * rh)
        cb1 = cb0.copy().set_stroke(ACC2).set_fill(ACC2, 0.08).shift(RIGHT * cw)
        self.play(FadeIn(cb0), FadeIn(cb1), run_time=0.35)

        self.at(10.81)
        st = VGroup(shape_lbl(2, 3, 46, MUT), Arrow(LEFT * 0.35, RIGHT * 0.35, buff=0, color=MUT, stroke_width=4,
                                                     tip_length=0.18), shape_lbl(3, 2, 48, INK))
        st.arrange(RIGHT, buff=0.2).next_to(AT, DOWN, buff=0.4)
        self.play(FadeIn(st), run_time=0.4)

        self.at(13.25)
        self.play(FadeOut(cb0), FadeOut(cb1), FadeOut(st), run_time=0.3)
        d = DashedLine(TL + np.array([-0.55, 0.52, 0]), TL + np.array([cw * 1 + 0.75, -rh * 1 - 0.72, 0]),
                       color=MUT, stroke_width=3, dash_length=0.12)
        ay = T("ayna", 34, MUT).next_to(d.get_end(), DR, buff=0.05)
        self.play(Create(d), FadeIn(ay), run_time=0.6)
        self.play(Indicate(A.E[0][0], color=ACC, scale_factor=1.15), Indicate(A.E[1][1], color=ACC2, scale_factor=1.15), run_time=0.6)

        self.at(15.2)
        # aynada geri ve tekrar ileri: her sayı (i, j) <-> (j, i)
        A0 = Mat([[1, 2, 3], [4, 5, 6]], INK, sz, cw=cw, rh=rh)
        A0.shift(TL - A0.cell(0, 0))
        back = [A.E[i][j].animate.move_to(TL + np.array([j * cw, -i * rh, 0])) for i in range(2) for j in range(3)]
        lbT, rbT = A.lb.copy(), A.rb.copy()
        self.play(*back, Transform(A.lb, A0.lb), Transform(A.rb, A0.rb), run_time=0.8, path_arc=0.6)
        fwd = [A.E[i][j].animate.move_to(TL + np.array([i * cw, -j * rh, 0])) for i in range(2) for j in range(3)]
        self.play(*fwd, Transform(A.lb, lbT), Transform(A.rb, rbT), run_time=0.8, path_arc=-0.6)
        self.finish()


# ---------------------------------------------------------------- 3 · skalerle çarpma
class S3Skaler(Timed, Scene):
    S0, D = 17.40, 30.80 - 17.40

    def construct(self):
        Y = px_y(520)
        k = T("2", 64, ACC2, weight=SEMIBOLD)
        dot = T("·", 64, INK)
        M = Mat([[2, 1], [0, 1]], INK, 60, cw=0.95, rh=0.9)
        eq = T("=", 60, INK)
        R = Mat([[4, 2], [0, 2]], INK, 60, cw=0.95, rh=0.9)
        g = VGroup(k, dot, M, eq, R).arrange(RIGHT, buff=0.3).move_to([0, Y, 0])
        self.play(FadeIn(k), FadeIn(dot), FadeIn(M), run_time=0.5)

        self.at(21.31)
        flashes = [Indicate(M.E[i][j], color=ACC2, scale_factor=1.2) for i in range(2) for j in range(2)]
        self.play(LaggedStart(*flashes, lag_ratio=0.2), run_time=1.2)
        self.at(24.0)
        self.play(FadeIn(eq), FadeIn(R.lb), FadeIn(R.rb), run_time=0.3)
        for i in range(2):
            for j in range(2):
                self.play(TransformFromCopy(M.E[i][j], R.E[i][j]), Indicate(k, scale_factor=1.15, color=ACC2), run_time=0.4)
        R.ents.set_color(ACC2)

        self.at(26.95)
        p, nums = plane([-0.4, 2.5], [-0.4, 2.4], 0.95, [0, px_y(810), 0])
        o = p.c2p(0, 0)
        sq = Polygon(p.c2p(0, 0), p.c2p(1, 0), p.c2p(1, 1), p.c2p(0, 1), stroke_width=0, fill_color=ACC, fill_opacity=0.18)
        i_ = arrow(p, (0, 0), (1, 0), ACC); j_ = arrow(p, (0, 0), (0, 1), ACC2)
        self.play(Create(p), FadeIn(nums), FadeIn(sq), GrowArrow(i_), GrowArrow(j_), run_time=0.8)
        self.at(28.6)
        sq2 = Polygon(p.c2p(0, 0), p.c2p(2, 0), p.c2p(2, 2), p.c2p(0, 2), stroke_width=0, fill_color=ACC, fill_opacity=0.18)
        i2 = arrow(p, (0, 0), (2, 0), ACC); j2 = arrow(p, (0, 0), (0, 2), ACC2)
        x2 = TB("her yöne × 2", 34, INK).next_to(p.c2p(2, 1), RIGHT, buff=0.35)
        self.play(Transform(sq, sq2), Transform(i_, i2), Transform(j_, j2), run_time=1.0)
        self.play(FadeIn(x2), run_time=0.3)
        self.finish()


# ---------------------------------------------------------------- 4 · matris · vektör
class S4MatVek(Timed, Scene):
    S0, D = 30.80, 62.41 - 30.80

    def construct(self):
        Y = px_y(575)
        M = Mat([[2, 1], [0, 1]], INK, 60, cw=0.9, rh=0.9)
        dot = T("·", 60, INK)
        x = Mat([[1], [2]], ACC, 60, cw=0.9, rh=0.9)
        eq = T("=", 60, INK)
        R = Mat([["?"], ["?"]], MUT, 60, cw=0.9, rh=0.9)
        g = VGroup(M, dot, x, eq, R).arrange(RIGHT, buff=0.3).move_to([0, Y, 0])
        lx = T("x", 40, ACC, slant=ITALIC).next_to(x, DOWN, buff=0.15)
        lm = T("A", 40, INK, slant=ITALIC).next_to(M, DOWN, buff=0.15)
        self.at(31.5)
        self.play(FadeIn(M), FadeIn(lm), FadeIn(dot), FadeIn(x), FadeIn(lx), run_time=0.5)

        self.at(34.81)
        rb = M.row_box(0, ACC2); cb = x.col_box(0, ACC)
        self.play(FadeIn(rb), FadeIn(cb), run_time=0.4)
        rem = T("satır · vektör = nokta çarpım", 38, MUT).move_to([0, px_y(800), 0])
        self.play(FadeIn(rem), run_time=0.35)
        self.at(38.41)
        self.play(FadeIn(eq), FadeIn(R), run_time=0.4)

        self.at(46.62)
        c1 = VGroup(T("2×1", 54, INK), T("+", 54, INK), T("1×2", 54, INK), T("=", 54, INK),
                    T("4", 58, ACC2, weight=SEMIBOLD)).arrange(RIGHT, buff=0.2).move_to([0, px_y(800), 0])
        cell0 = R.cell_box(0, 0, ACC2)
        self.play(FadeOut(rem), FadeIn(c1[:3]), FadeIn(cell0), run_time=0.45)
        self.at(49.1)
        n4 = T("4", 60, ACC2, weight=SEMIBOLD).move_to(R.cell(0, 0))
        self.play(FadeIn(c1[3:]), run_time=0.3)
        self.play(FadeOut(R.E[0][0]), TransformFromCopy(c1[4], n4), run_time=0.4)

        self.at(49.82)
        c2 = VGroup(T("0×1", 54, INK), T("+", 54, INK), T("1×2", 54, INK), T("=", 54, INK),
                    T("2", 58, ACC2, weight=SEMIBOLD)).arrange(RIGHT, buff=0.2).move_to([0, px_y(800), 0])
        rb2 = M.row_box(1, ACC2); cell1 = R.cell_box(1, 0, ACC2)
        self.play(FadeOut(c1), Transform(rb, rb2), Transform(cell0, cell1), FadeIn(c2[:3]), run_time=0.45)
        self.at(52.3)
        n2 = T("2", 60, ACC2, weight=SEMIBOLD).move_to(R.cell(1, 0))
        self.play(FadeIn(c2[3:]), run_time=0.3)
        self.play(FadeOut(R.E[1][0]), TransformFromCopy(c2[4], n2), run_time=0.4)

        self.at(53.41)
        self.play(FadeOut(c2), FadeOut(rb), FadeOut(cb), FadeOut(cell0), R.lb.animate.set_color(ACC2),
                  R.rb.animate.set_color(ACC2), run_time=0.4)

        # düzlemde taşıma
        self.at(54.41)
        p, nums = plane([-0.5, 4.5], [-0.5, 2.6], 0.8, [0, px_y(920), 0])
        ref = p.copy().set_opacity(0.25)
        v = arrow(p, (0, 0), (1, 2), ACC)
        lv = TB("[1, 2]", 34, ACC).next_to(p.c2p(1, 2), LEFT, buff=0.12)
        self.play(Create(p), FadeIn(nums), GrowArrow(v), FadeIn(lv), run_time=0.7)
        self.add(ref)
        self.bring_to_back(ref)
        self.at(55.9)
        o = p.c2p(0, 0)
        w = arrow(p, (0, 0), (4, 2), ACC2)
        lw = TB("[4, 2]", 34, ACC2).next_to(p.c2p(4, 2), UP, buff=0.12)
        rel = np.array([[2, 1], [0, 1]])
        self.play(p.animate.apply_matrix(rel, about_point=o), Transform(v, w), FadeOut(lv), run_time=1.6)
        self.play(FadeIn(lw), run_time=0.3)
        self.at(58.61)
        self.play(Indicate(M, color=ACC2, scale_factor=1.06), run_time=0.8)
        self.finish()


# ---------------------------------------------------------------- 5 · matris · matris = sütun sütun
class S5MatMat(Timed, Scene):
    S0, D = 62.41, 70.01 - 62.41

    def construct(self):
        Y = px_y(580); sz = 54; cw, rh = 0.8, 0.85
        A = Mat([[2, 1], [0, 1]], INK, sz, cw=cw, rh=rh)
        B = Mat([[1, 3], [2, 1]], INK, sz, cw=cw, rh=rh, colors=[[ACC, ACC2], [ACC, ACC2]])
        eq = T("=", sz, INK)
        C = Mat([[4, 7], [2, 1]], INK, sz, cw=cw, rh=rh, colors=[[ACC, ACC2], [ACC, ACC2]])
        g = VGroup(A, T("·", sz, INK), B, eq, C).arrange(RIGHT, buff=0.3).move_to([0, Y, 0])
        lA = T("A", 38, INK, slant=ITALIC).next_to(A, DOWN, buff=0.15)
        lB = T("B", 38, INK, slant=ITALIC).next_to(B, DOWN, buff=0.15)
        self.play(FadeIn(g[:3]), FadeIn(lA), FadeIn(lB), run_time=0.5)

        self.at(65.6)
        # B'nin sütunları ayrı vektörler: A · b1, A · b2
        Y2 = px_y(905)
        b1 = Mat([[1], [2]], ACC, sz, cw=cw, rh=rh); b2 = Mat([[3], [1]], ACC2, sz, cw=cw, rh=rh)
        r1 = Mat([[4], [2]], ACC, sz, cw=cw, rh=rh); r2 = Mat([[7], [1]], ACC2, sz, cw=cw, rh=rh)
        row1 = VGroup(T("A", 44, INK, slant=ITALIC), T("·", sz, INK), b1, T("=", sz, INK), r1).arrange(RIGHT, buff=0.22)
        row2 = VGroup(T("A", 44, INK, slant=ITALIC), T("·", sz, INK), b2, T("=", sz, INK), r2).arrange(RIGHT, buff=0.22)
        rows = VGroup(row1, row2).arrange(RIGHT, buff=0.55).move_to([0, Y2, 0])
        self.play(TransformFromCopy(VGroup(B.E[0][0], B.E[1][0]), b1.ents), FadeIn(b1.lb), FadeIn(b1.rb),
                  TransformFromCopy(VGroup(B.E[0][1], B.E[1][1]), b2.ents), FadeIn(b2.lb), FadeIn(b2.rb),
                  FadeIn(row1[:2]), FadeIn(row2[:2]), run_time=0.8)
        self.play(FadeIn(row1[3:]), FadeIn(row2[3:]), run_time=0.5)
        self.at(68.3)
        self.play(FadeIn(eq), FadeIn(C.lb), FadeIn(C.rb),
                  TransformFromCopy(r1.ents, VGroup(C.E[0][0], C.E[1][0])),
                  TransformFromCopy(r2.ents, VGroup(C.E[0][1], C.E[1][1])), run_time=0.8)
        self.finish()
