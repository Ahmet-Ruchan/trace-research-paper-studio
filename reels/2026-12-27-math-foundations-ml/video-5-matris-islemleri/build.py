"""index.html üretici · Math Foundations for ML · 5 · Matris işlemleri.

python3 build.py   (proje klasöründe)
Manim videoları: manim/media/videos/scenes/1920p30/*.mp4 -> assets/manim/
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 84.5, 83.99


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# Manim sahneleri: (id, dosya, başlangıç, bitiş)
VIDS = [
    ("m1", "S1Giris", 0.00, 5.37),
    ("m2", "S2Devrik", 5.37, 17.40),
    ("m3", "S3Skaler", 17.40, 30.80),
    ("m4", "S4MatVek", 30.80, 62.41),
    ("m5", "S5MatMat", 62.41, 70.01),
]
HEADS = [
    ("h2", 5.37, 17.40, '<em>transpose</em>', "devrik matris"),
    ("h3", 17.40, 30.80, '<em>scalar multiplication</em>', "skalerle çarpma"),
    ("h4", 30.80, 62.41, '<em>matrix-vector product</em>', "matris çarpı vektör"),
    ("h5", 62.41, 70.01, "aslında", "matris çarpı matris: sütun sütun"),
    ("h6", 70.01, TOTAL, "kod · NumPy", "üç işlem, üç satır"),
]

CUES = [
    (0.18, "Matrisleri ve matris çarpımını gördük."),
    (2.47, "Bugün matrislerle yapılan 3 temel işlem var."),
    (5.37, "Birincisi devrik matris, transpose."),
    (8.21, "Satırlar sütun olur, sütunlar satır."),
    (10.81, "2'ye 3'lük bir matris 3'e 2 olur."),
    (13.25, "Köşegeni bir ayna gibi düşün: her sayı aynanın karşı tarafına geçer."),
    (17.40, "İkincisi skaler ile çarpma, scalar multiplication."),
    (21.31, "Matrisin her elemanı aynı sayıyla çarpılır."),
    (24.00, "2 ile çarparsan bütün sayılar 2 katına çıkar."),
    (26.95, "Geometride bu, düzlemi her yöne aynı oranda büyütmek demek."),
    (30.80, "Üçüncüsü matris çarpı vektör, matrix-vector product."),
    (34.81, "Matrisin her satırı vektör ile nokta çarpımı yapar."),
    (38.41, "Sonuç yeni bir vektör."),
    (39.81, "Örnek: satırları 2, 1 ve 0, 1 olan bir matris ve 1, 2 vektörü."),
    (46.62, "İlk satır: 2 artı 2, yani 4."),
    (49.82, "İkinci satır: 0 artı 2, yani 2."),
    (53.41, "Sonuç 4, 2. Yani matris vektörü alıp başka bir yere taşır."),
    (58.61, "Matrisler videosundaki dönüşüm tam olarak buydu."),
    (62.41, "Matris çarpı matris de aslında bunun tekrarı:"),
    (65.60, "ikinci matrisin her sütunu ayrı bir vektör gibi çarpılır."),
    (70.01, "Kodda A.T ile transpose,"),
    (74.60, "2 çarpı A ile skaler çarpım,"),
    (77.20, "A @ x ile de matris çarpı vektörü yazabiliriz."),
    (81.80, "Sırada türev ve gradyan var."),
]

CSS = FONT + """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #FBF8F1; }
#root { position: relative; width: 100%; height: 100%; overflow: hidden;
  --bg: #FBF8F1; --surface: #EFEAE0; --text: #141414; --muted: #6B6760; --accent: #2A3FBF; --accent2: #A86A0E;
  background: var(--bg); color: var(--text); font-family: 'Newsreader', serif; font-optical-sizing: auto; }
.mv { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 1; }
.lay { position: absolute; z-index: 5; }
.ic { width: 100%; height: 100%; display: block; }
.hd { left: 80px; top: 290px; width: 920px; text-align: center; }
.hd .k { font-size: 36px; line-height: 1.15; color: var(--muted); font-weight: 450; margin-bottom: 6px; }
.hd .k em { color: var(--accent); font-style: italic; font-weight: 500; }
.hd .t { font-size: 60px; line-height: 1.15; font-weight: 560; white-space: nowrap; }
#intro { left: 80px; top: 330px; width: 920px; text-align: center; }
#intro .s { font-size: 36px; color: var(--muted); font-weight: 450; }
#intro .n { font-size: 104px; font-weight: 600; line-height: 1.05; margin-top: 28px; }
#intro .e { font-size: 64px; font-style: italic; color: var(--accent); font-weight: 450; margin-top: 4px; }
.card { left: 110px; width: 860px; background: var(--surface); border-radius: 28px; padding: 30px 44px; }
.code { font-size: 38px; line-height: 1.45; white-space: nowrap; }
.code .c { color: var(--muted); }
.code .r { color: var(--accent); font-weight: 600; }
.code .x { color: var(--accent2); font-weight: 600; }
.code .ln { display: block; border-radius: 10px; margin: 0 -10px; padding: 0 10px; }
.code .ln b { font-weight: 400; display: inline-block; width: 300px; }
.inf { width: 0.62em; height: 0.3em; display: inline-block; vertical-align: -0.02em; margin-left: 0.04em; }
.hd sub { font-size: 0.8em; }
.note { font-size: 36px; color: var(--accent2); margin-top: 10px; }
.chips { left: 80px; top: 400px; width: 920px; display: flex; justify-content: center; gap: 28px; }
.chip { display: flex; align-items: center; gap: 16px; background: var(--surface); border-radius: 999px;
  padding: 16px 30px; font-size: 38px; font-weight: 500; white-space: nowrap; }
.chip .i { width: 44px; height: 44px; color: var(--accent); flex: none; }
#next { left: 80px; top: 840px; width: 920px; text-align: center; }
#next .s { font-size: 36px; color: var(--muted); }
#next .e2 { font-size: 60px; font-style: italic; color: var(--accent); font-weight: 450; }
#next .n { font-size: 84px; font-weight: 600; line-height: 1.1; }
#next .n em { font-size: 60px; font-style: italic; color: var(--accent); font-weight: 450; }
.cap { position: absolute; left: 80px; width: 860px; bottom: 680px; text-align: center; z-index: 9; }
.cap span { display: inline-block; font-size: 58px; font-weight: 560; line-height: 1.2; color: var(--text); }
"""


def clip(id_, start, end, cls, inner, track, tag="div", style=""):
    st = f' style="{style}"' if style else ""
    return (f'<{tag} id="{id_}" class="clip {cls}"{st} data-start="{start:.2f}" '
            f'data-duration="{end - start:.2f}" data-track-index="{track}">{inner}</{tag}>')


body, js = [], []
for vid, f, a, b in VIDS:
    body.append(f'<video id="{vid}" class="clip mv" src="assets/manim/{f}.mp4" muted playsinline '
                f'data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="0"></video>')

body.append(clip("intro", 0.0, 5.37, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">5 · Matris işlemleri</div><div class="e">Matrix Operations</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 5.05);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

c1 = ('<div class="code">'
      '<span class="ln c">import numpy as np</span>'
      '<span class="ln">A = np.array([[2, 1], [0, 1]])</span>'
      '<span class="ln">x = np.array([1, 2])</span>'
      '<span class="ln" id="c1a"><b>A.T</b><span class="c"># <span class="r">[[2 0] [1 1]]</span></span></span>'
      '<span class="ln" id="c1b"><b>2 * A</b><span class="c"># <span class="r">[[4 2] [0 2]]</span></span></span>'
      '<span class="ln" id="c1c"><b>A @ x</b><span class="c"># <span class="r">[4 2]</span></span></span>'
      '</div>')
body.append(clip("card1", 70.05, TOTAL, "lay card", c1, 2, style="top:450px"))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 70.05);',
       'tl.fromTo("#c1a", {opacity: 0}, {opacity: 1, duration: 0.3}, 71.3);',
       'tl.fromTo("#c1b", {opacity: 0}, {opacity: 1, duration: 0.3}, 74.7);',
       'tl.fromTo("#c1c", {opacity: 0}, {opacity: 1, duration: 0.3}, 77.3);',
       'tl.fromTo("#c1c", {backgroundColor: "rgba(42,63,191,0)"}, {backgroundColor: "rgba(42,63,191,0.12)", duration: 0.5}, 79.4);']
body.append(clip("next", 81.85, TOTAL, "lay",
                 '<div class="s">sırada · 6</div><div class="n">Türev ve gradyan</div><div class="e2">Derivatives and Gradients</div>', 2, style="top:900px"))
js.append('tl.fromTo("#next", {opacity: 0, y: 18}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 81.9);')

# altyazı
for i, (s, txt) in enumerate(CUES):
    e = CUES[i + 1][0] if i + 1 < len(CUES) else TOTAL
    body.append(clip(f"cap-{i + 1:02d}", s, e, "cap", f"<span>{html.escape(txt)}</span>", 3))

body.append(f'<audio id="vo" src="assets/audio/voice.m4a" data-start="0" data-duration="{AUDIO:.2f}" data-track-index="8"></audio>')

doc = f"""<!doctype html>
<html lang="tr" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(body)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
(ROOT / "index.html").write_text(doc)
print("ok", len(body), "elements")
