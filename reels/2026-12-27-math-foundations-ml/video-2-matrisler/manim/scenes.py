"""Math Foundations for ML · 2 · Matrisler — Manim sahneleri.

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


# ---------------------------------------------------------------- 1 · giriş
class S1Giris(Timed, Scene):
    S0, D = 0.0, 3.87

    def construct(self):
        U = 0.8
        O = np.array([0, px_y(900), 0])
        p = make_plane([-5, 5], [-1.6, 1.6], U, O)
        self.play(Create(p), run_time=1.0)
        i = vec_arrow(O, RIGHT * U, ACC); j = vec_arrow(O, UP * U, ACC2)
        self.play(GrowArrow(i), GrowArrow(j), run_time=0.5)
        M = np.array([[1, 0.6], [0, 1]])
        s = ValueTracker(0)
        i.add_updater(lambda m: m.become(vec_arrow(O, U * np.array([1, 0, 0]), ACC)))
        j.add_updater(lambda m: m.become(vec_arrow(O, U * np.array([0.6 * s.get_value(), 1, 0]), ACC2)))
        self.play(p.animate.apply_matrix(M, about_point=O), s.animate.set_value(1), run_time=1.2)
        i.clear_updaters(); j.clear_updaters()
        self.finish()


# ---------------------------------------------------------------- 2 · tablo, ev, boyut
class S2Tablo(Timed, Scene):
    S0, D = 3.87, 16.04

    def construct(self):
        C = np.array([0.35, px_y(650), 0])
        gen = Mat([[2, 7, 1], [8, 2, 8], [1, 8, 2]], INK, 56, cw=1.85, rh=0.8).move_to(C)
        self.play(LaggedStart(*[FadeIn(e, shift=0.25 * DOWN) for e in gen.ents], lag_ratio=0.08),
                  Create(gen.lb), Create(gen.rb), run_time=0.9)
        self.at(4.91)
        rb = gen.row_box(0, ACC); self.play(FadeIn(rb), run_time=0.25)
        self.play(rb.animate.move_to(gen.cell(1, 1)), run_time=0.2)
        self.play(rb.animate.move_to(gen.cell(2, 1)), run_time=0.2)
        self.at(5.66)
        cb = gen.col_box(0, ACC2)
        self.play(FadeOut(rb), FadeIn(cb), run_time=0.25)
        self.play(cb.animate.move_to(gen.cell(1, 1)), run_time=0.2)
        self.play(cb.animate.move_to(gen.cell(1, 2)), run_time=0.2)
        self.at(7.2)
        self.play(FadeOut(cb), run_time=0.3)

        # evler
        self.at(8.3)
        H = [[120, 3, 10], [85, 2, 25], [150, 4, 5]]
        hm = Mat(H, INK, 56, cw=1.85, rh=0.8).move_to(C)
        for row in hm.E:
            for e in row:
                e.set_color(ACC)
        self.play(FadeOut(gen.ents), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(e, shift=0.5 * RIGHT) for e in hm.E[0]], lag_ratio=0.1), run_time=0.5)
        self.at(10.45)
        self.play(LaggedStart(*[FadeIn(e, shift=0.4 * UP) for e in hm.E[1] + hm.E[2]], lag_ratio=0.06), run_time=0.7)

        self.at(12.0)
        rl = VGroup(*[T(f"ev {k + 1}", 34, MUT).next_to(hm.lb, LEFT, buff=0.25).set_y(hm.cell(k, 0)[1]) for k in range(3)])
        rb = hm.row_box(0, ACC)
        self.play(FadeIn(rl), FadeIn(rb), run_time=0.35)
        self.play(rb.animate.move_to(hm.cell(1, 1)), run_time=0.15)
        self.play(rb.animate.move_to(hm.cell(2, 1)), run_time=0.15)
        self.at(12.9)
        cl = VGroup(*[T(n, 32, MUT).move_to(hm.cell(0, k) + UP * 0.72) for k, n in enumerate(["metrekare", "oda", "yaş"])])
        cb = hm.col_box(0, ACC2)
        self.play(FadeOut(rb), FadeIn(cl), FadeIn(cb), run_time=0.35)
        self.play(cb.animate.move_to(hm.cell(1, 1)), run_time=0.15)
        self.play(cb.animate.move_to(hm.cell(1, 2)), run_time=0.15)
        self.at(14.2)
        self.play(FadeOut(cb), run_time=0.25)

        # boyut · shape
        top = hm.get_top()[1] - 0.05; bot = hm.get_bottom()[1] + 0.05
        xr = hm.get_right()[0] + 0.35
        self.at(16.15)
        vm = VGroup(Line([xr, top, 0], [xr, bot, 0], color=ACC, stroke_width=4),
                    Line([xr - 0.1, top, 0], [xr + 0.1, top, 0], color=ACC, stroke_width=4),
                    Line([xr - 0.1, bot, 0], [xr + 0.1, bot, 0], color=ACC, stroke_width=4))
        vl = T("3", 48, ACC, weight=SEMIBOLD).next_to(vm, RIGHT, buff=0.15)
        self.play(Create(vm), FadeIn(vl), run_time=0.4)
        self.at(16.55)
        yb = bot - 0.3; xl = hm.get_left()[0] + 0.05; xr2 = hm.get_right()[0] - 0.05
        hmk = VGroup(Line([xl, yb, 0], [xr2, yb, 0], color=ACC2, stroke_width=4),
                     Line([xl, yb - 0.1, 0], [xl, yb + 0.1, 0], color=ACC2, stroke_width=4),
                     Line([xr2, yb - 0.1, 0], [xr2, yb + 0.1, 0], color=ACC2, stroke_width=4))
        hl = T("3", 48, ACC2, weight=SEMIBOLD).next_to(hmk, DOWN, buff=0.12)
        self.play(Create(hmk), FadeIn(hl), run_time=0.4)
        self.at(18.85)
        sh = VGroup(T("shape = (", 58, INK), T("3", 58, ACC, weight=SEMIBOLD), T(",", 58, INK),
                    T("3", 58, ACC2, weight=SEMIBOLD), T(")", 58, INK)).arrange(RIGHT, buff=0.08)
        sh[2].shift(DOWN * 0.12)
        sh.move_to([0, px_y(975), 0])
        self.play(FadeIn(sh, shift=0.15 * UP), run_time=0.4)
        self.finish()


# ---------------------------------------------------------------- 3 · satır × sütun
class S3Carpim(Timed, Scene):
    S0, D = 19.91, 21.92

    def construct(self):
        Y = px_y(620)
        A = Mat([[1, 2], [0, 1]], ACC, 56); B = Mat([[3, 0], [1, 2]], ACC2, 56)
        Cq = Mat([["?", "?"], ["?", "?"]], MUT, 56)
        dot = T("·", 80, INK, weight=BOLD); eq = T("=", 64, INK)
        row = VGroup(A, dot, B, eq, Cq).arrange(RIGHT, buff=0.35).move_to([0, Y, 0])
        la = T("A", 38, ACC, slant=ITALIC).next_to(A, DOWN, buff=0.2)
        lb = T("B", 38, ACC2, slant=ITALIC).next_to(B, DOWN, buff=0.2)
        self.at(20.0)
        self.play(FadeIn(A, shift=0.2 * RIGHT), FadeIn(dot), FadeIn(B, shift=0.2 * LEFT), FadeIn(la), FadeIn(lb), run_time=0.6)
        self.play(FadeIn(eq), FadeIn(Cq), run_time=0.4)

        self.at(25.98)
        ra = A.row_box(0, ACC); self.play(Create(ra), run_time=0.4)
        self.at(27.47)
        cbx = B.col_box(0, ACC2); self.play(Create(cbx), run_time=0.4)
        self.at(28.3)
        cc = Cq.cell_box(0, 0, INK); self.play(Create(cc), run_time=0.4)

        self.at(29.8)
        rem = T("satır · sütun = nokta çarpım", 40, MUT).move_to([0, px_y(800), 0])
        self.play(FadeIn(rem, shift=0.1 * UP), run_time=0.4)
        self.at(32.15)
        rem2 = T("dot product", 40, ACC, slant=ITALIC).next_to(rem, DOWN, buff=0.15)
        self.play(FadeIn(rem2), run_time=0.3)

        self.at(33.1)
        self.play(FadeOut(rem), FadeOut(rem2), run_time=0.3)
        self.at(33.46)
        self.play(Indicate(VGroup(*A.E[0]), color=ACC, scale_factor=1.15), run_time=0.6)
        self.at(34.89)
        self.play(Indicate(VGroup(B.E[0][0], B.E[1][0]), color=ACC2, scale_factor=1.15), run_time=0.6)

        Y2 = px_y(890)
        p1 = VGroup(T("1", 60, ACC), T("×", 52, INK), T("3", 60, ACC2)).arrange(RIGHT, buff=0.14)
        pl = T("+", 60, INK)
        p2 = VGroup(T("2", 60, ACC), T("×", 52, INK), T("1", 60, ACC2)).arrange(RIGHT, buff=0.14)
        e2 = T("=", 60, INK); five = T("5", 72, INK, weight=SEMIBOLD)
        line = VGroup(p1, pl, p2, e2, five).arrange(RIGHT, buff=0.3).move_to([0, Y2, 0])
        self.at(36.0)
        self.play(TransformFromCopy(VGroup(A.E[0][0], B.E[0][0]), VGroup(p1[0], p1[2])), FadeIn(p1[1]), run_time=0.5)
        self.at(37.6)
        self.play(FadeIn(pl), TransformFromCopy(VGroup(A.E[0][1], B.E[1][0]), VGroup(p2[0], p2[2])), FadeIn(p2[1]), run_time=0.5)
        self.at(38.6)
        self.play(FadeIn(e2), FadeIn(five, scale=1.3), run_time=0.4)

        self.at(39.86)
        c00 = T("5", 56, INK, weight=SEMIBOLD).move_to(Cq.cell(0, 0))
        self.play(FadeOut(Cq.E[0][0]), Transform(five, c00), FadeOut(VGroup(p1, pl, p2, e2)), run_time=0.55)
        vals = {(0, 1): 4, (1, 0): 1, (1, 1): 2}
        self.at(40.55)
        for (i, j), v in vals.items():
            t = T(str(v), 56, INK, weight=SEMIBOLD).move_to(Cq.cell(i, j))
            self.play(ra.animate.move_to(A.row_box(i, ACC)), cbx.animate.move_to(B.col_box(j, ACC2)),
                      cc.animate.move_to(Cq.cell(i, j)), FadeOut(Cq.E[i][j]), FadeIn(t, scale=1.3), run_time=0.27)
        self.finish()


# ---------------------------------------------------------------- 4 · boyut kuralı
def grid_block(r, c, color, s=0.5):
    g = VGroup(*[Square(s, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.10)
                 for _ in range(r * c)])
    g.arrange_in_grid(rows=r, cols=c, buff=0)
    return g


class S4Kural(Timed, Scene):
    S0, D = 41.83, 8.64

    def construct(self):
        Y = px_y(640)
        A = grid_block(2, 3, ACC); B = grid_block(3, 4, ACC2); C = grid_block(2, 4, INK)
        dot = T("·", 80, INK, weight=BOLD); eq = T("=", 64, INK)
        row = VGroup(A, dot, B, eq, C).arrange(RIGHT, buff=0.32).move_to([0, Y, 0])
        LY = px_y(820)

        def lab(r, c, cr, cc):
            g = VGroup(T(r, 54, cr, weight=SEMIBOLD), T("×", 46, INK), T(c, 54, cc, weight=SEMIBOLD)).arrange(RIGHT, buff=0.12)
            return g

        lA = lab("2", "3", INK, INK).move_to([A.get_x(), LY, 0])
        lB = lab("3", "4", INK, INK).move_to([B.get_x(), LY, 0])
        lC = lab("2", "4", INK, INK).move_to([C.get_x(), LY, 0])
        self.play(FadeIn(A, shift=0.2 * RIGHT), FadeIn(dot), FadeIn(B, shift=0.2 * LEFT), FadeIn(lA), FadeIn(lB), run_time=0.6)

        self.at(43.3)
        colsA = VGroup(*[SurroundingRectangle(VGroup(A[k], A[k + 3]), color=ACC, buff=0.02, stroke_width=4) for k in range(3)])
        self.play(Create(colsA), lA[2].animate.set_color(ACC).scale(1.25), run_time=0.5)
        self.at(44.8)
        rowsB = VGroup(*[SurroundingRectangle(VGroup(*B[4 * k:4 * k + 4]), color=ACC2, buff=0.02, stroke_width=4) for k in range(3)])
        self.play(Create(rowsB), lB[0].animate.set_color(ACC2).scale(1.25), run_time=0.5)
        self.at(45.6)
        arc = ArcBetweenPoints(lA[2].get_bottom() + DOWN * 0.1, lB[0].get_bottom() + DOWN * 0.1, angle=PI * 0.6,
                               color=INK, stroke_width=3)
        el = T("eşit", 34, INK).next_to(arc, DOWN, buff=0.08)
        self.play(Create(arc), FadeIn(el), run_time=0.45)

        self.at(48.6)
        self.play(FadeOut(colsA), FadeOut(rowsB), FadeIn(eq), FadeIn(C, shift=0.2 * LEFT), run_time=0.5)
        self.play(TransformFromCopy(lA[0], lC[0]), FadeIn(lC[1]), TransformFromCopy(lB[2], lC[2]), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- 5 · sıra önemli
class S5Sira(Timed, Scene):
    S0, D = 50.47, 5.19

    def construct(self):
        def line(lhs, M, y, ca, cb):
            l = VGroup(T(lhs[0], 60, ca, slant=ITALIC), T("·", 70, INK, weight=BOLD), T(lhs[1], 60, cb, slant=ITALIC),
                       T("=", 60, INK)).arrange(RIGHT, buff=0.2)
            m = Mat(M, INK, 54, cw=0.85, rh=0.8)
            return VGroup(l, m).arrange(RIGHT, buff=0.35).move_to([0, px_y(y), 0])

        r1 = line("AB", [[5, 4], [1, 2]], 580, ACC, ACC2)
        r2 = line("BA", [[3, 6], [1, 4]], 800, ACC2, ACC)
        self.at(51.84)
        self.play(FadeIn(r1, shift=0.15 * UP), run_time=0.45)
        self.at(53.23)
        self.play(FadeIn(r2, shift=0.15 * UP), run_time=0.45)
        self.at(54.45)
        ne = VGroup(T("A", 64, ACC, slant=ITALIC), T("·", 70, INK, weight=BOLD), T("B", 64, ACC2, slant=ITALIC),
                    T("≠", 70, INK), T("B", 64, ACC2, slant=ITALIC), T("·", 70, INK, weight=BOLD),
                    T("A", 64, ACC, slant=ITALIC)).arrange(RIGHT, buff=0.18).move_to([0, px_y(990), 0])
        self.play(FadeIn(ne, scale=1.1), run_time=0.4)
        self.finish()


# ---------------------------------------------------------------- 6 · dönüşüm (3Blue1Brown tarzı)
class S6Donusum(Timed, Scene):
    S0, D = 55.66, 7.61

    def construct(self):
        U = 0.6
        O = np.array([0, px_y(865), 0])
        ref = make_plane([-4, 4], [-2.5, 2.5], U, O, opacity=0.35)
        p = make_plane([-4, 4], [-2.5, 2.5], U, O)
        self.play(FadeIn(ref), Create(p), run_time=0.8)
        cur = {"M": np.eye(2), "T": np.eye(2)}
        s = ValueTracker(0)

        def Mnow():
            return cur["M"] + s.get_value() * (cur["T"] - cur["M"])

        def arr(v, color, w=8):
            return always_redraw(lambda: vec_arrow(O, U * np.append(Mnow() @ np.array(v, float), 0), color, w))

        i = arr([1, 0], ACC); j = arr([0, 1], ACC2)
        self.play(FadeIn(i), FadeIn(j), run_time=0.3)

        lab = {"m": None}

        def label(name, M):
            m = Mat([[round(M[0][0], 2), round(M[0][1], 2)], [round(M[1][0], 2), round(M[1][1], 2)]],
                    INK, 40, cw=1.85, rh=0.6)
            colors = [[ACC, ACC2], [ACC, ACC2]]
            for a in range(2):
                for b in range(2):
                    m.E[a][b].set_color(colors[a][b])
            g = VGroup(T(name, 44, MUT), m).arrange(RIGHT, buff=0.35).move_to([0, px_y(535), 0])
            return g

        def step(name, Tm, t0, rt=0.6):
            self.at(t0)
            cur["T"] = np.array(Tm, float)
            s.set_value(0)
            rel = cur["T"] @ np.linalg.inv(cur["M"])
            newlab = label(name, cur["T"])
            anims = [p.animate.apply_matrix(rel, about_point=O), s.animate.set_value(1)]
            if lab["m"] is None:
                anims.append(FadeIn(newlab))
            else:
                anims.append(FadeTransform(lab["m"], newlab))
            self.play(*anims, run_time=rt)
            lab["m"] = newlab
            cur["M"] = cur["T"]
            s.set_value(0)

        a = np.deg2rad(25)
        step("döndür", [[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]], 58.5)
        step("uzat", [[1.5, 0], [0, 1]], 59.35)
        step("yamult", [[1, 1], [0, 1]], 60.2)
        self.at(61.1)
        extra = [arr(v, INK, 6) for v in ([2, 1], [-1, 2], [-2, -1], [1, -2])]
        self.play(*[FadeIn(e) for e in extra], run_time=0.3)
        step("yamult", [[1, -1], [0, 1]], 61.55, rt=1.0)
        self.finish()


# ---------------------------------------------------------------- 7 · sinir ağı katmanı
class S7Katman(Timed, Scene):
    S0, D = 63.27, 7.08

    def construct(self):
        xin, xout = px_x(300), px_x(780)
        yin = [px_y(y) for y in (560, 670, 780)]
        yout = [px_y(y) for y in (615, 725)]
        nin = [Circle(0.36, stroke_color=ACC, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([xin, y, 0]) for y in yin]
        nout = [Circle(0.36, stroke_color=INK, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([xout, y, 0]) for y in yout]
        W = [[1, 0, 2], [0, 3, 1]]
        edges = VGroup()
        for o in range(2):
            for k in range(3):
                w = W[o][k]
                edges.add(Line(nin[k].get_center(), nout[o].get_center(), buff=0.36,
                               color=ACC2 if w else GRID, stroke_width=2 + 2.2 * w))
        tin = T("girdi x", 32, MUT).move_to([xin, px_y(475), 0])
        tout = T("çıktı y", 32, MUT).move_to([xout, px_y(530), 0])
        self.play(LaggedStart(*[GrowFromCenter(n) for n in nin + nout], lag_ratio=0.1), FadeIn(tin), FadeIn(tout), run_time=0.7)
        self.at(64.3)
        self.bring_to_back(edges)
        self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.1), run_time=0.7)
        self.bring_to_back(edges)

        x = [1, 2, 1]
        self.at(65.05)
        vin = [T(v, 40, ACC, weight=SEMIBOLD).move_to(n) for v, n in zip(x, nin)]
        self.play(*[FadeIn(v) for v in vin], run_time=0.35)

        EY = px_y(965)
        Wm = Mat(W, ACC2, 46, cw=0.62, rh=0.62)
        xm = Mat([[v] for v in x], ACC, 46, cw=0.62, rh=0.62)
        ym = Mat([[3], [7]], INK, 46, cw=0.62, rh=0.62)
        d = T("·", 70, INK, weight=BOLD); e = T("=", 56, INK)
        eqn = VGroup(Wm, d, xm, e, ym).arrange(RIGHT, buff=0.28).move_to([0, EY, 0])
        lW = T("W", 34, ACC2, slant=ITALIC).next_to(Wm, UP, buff=0.12)
        self.at(65.5)
        self.play(FadeIn(Wm), FadeIn(lW), run_time=0.4)
        self.at(66.6)
        vout = [T(v, 40, INK, weight=SEMIBOLD).move_to(n) for v, n in zip([3, 7], nout)]
        self.play(FadeIn(d), FadeIn(xm), FadeIn(e), FadeIn(ym), *[FadeIn(v, scale=1.3) for v in vout], run_time=0.5)

        for t0 in (67.6, 68.9):
            self.at(t0)
            self.play(*[ShowPassingFlash(ed.copy().set_stroke(ACC, width=8), time_width=0.6) for ed in edges],
                      Indicate(Wm, color=ACC2, scale_factor=1.06), run_time=0.8)
        self.finish()
