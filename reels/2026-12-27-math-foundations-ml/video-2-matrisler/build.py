"""index.html üretici · Math Foundations for ML · 2 · Matrisler.

python3 build.py   (proje klasöründe)
Manim videoları: manim/media/videos/scenes/1920p30/*.mp4 -> assets/manim/
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 77.6, 76.99


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# Manim sahneleri: (id, dosya, başlangıç, bitiş)
VIDS = [
    ("m1", "S1Giris", 0.00, 3.87),
    ("m2", "S2Tablo", 3.87, 19.91),
    ("m3", "S3Carpim", 19.91, 41.83),
    ("m4", "S4Kural", 41.83, 50.47),
    ("m5", "S5Sira", 50.47, 55.66),
    ("m6", "S6Donusum", 55.66, 63.27),
    ("m7", "S7Katman", 63.27, 70.35),
]

HEADS = [
    ("h2", 3.87, 14.39, None, "matris: sayılardan bir tablo"),
    ("h3", 14.39, 19.91, '<em>shape</em>', "boyut"),
    ("h4", 19.91, 41.83, '<em>matrix multiplication</em>', "matris çarpımı"),
    ("h5", 41.83, 50.47, "tek şart", "iç boyutlar aynı olmalı"),
    ("h6", 50.47, 55.66, None, "sıra önemli"),
    ("h7", 55.66, 63.27, "geometride", "matris = dönüşüm"),
    ("h8", 63.27, 70.35, "yapay zekâda", "her katman bir matris çarpımı"),
    ("h9", 70.35, TOTAL, "kod · NumPy", "matris çarpımı tek satır"),
]

CUES = [
    (0.12, "Geçen videoda vektörleri gördük,"),
    (1.95, "şimdi sırada matrisler var."),
    (3.87, "Matris, sayıların satırlar ve sütunlar hâlinde"),
    (6.65, "dizildiği bir tablo."),
    (8.15, "Geçen videodaki evi hatırla."),
    (10.09, "Üç evi alt alta yazarsan"),
    (11.94, "her satır bir ev, her sütun bir özellik olur."),
    (14.39, "Bir matrisin boyutu, yani shape, satır ve sütun sayısıdır."),
    (17.91, "Bu matris 3'e 3."),
    (19.91, "Peki iki matris nasıl çarpılır?"),
    (21.43, "Buna matris çarpımı, matrix multiplication deniyor."),
    (24.95, "Birinci matrisin her satırını,"),
    (26.73, "ikincinin her sütunuyla nokta çarpımı yaparsın."),
    (29.75, "Yani geçen videodaki hesap burada da çalışıyor. Dot product."),
    (33.03, "Örneğin 1, 2 satırı ile 3, 1 sütunu."),
    (35.91, "1 kere 3, artı 2 kere 1: sonuç 5."),
    (39.83, "Bu, sonucun ilk hücresi."),
    (41.83, "Tek şart: birinci matrisin sütun sayısı,"),
    (44.34, "ikincinin satır sayısına eşit olmalı."),
    (46.39, "2'ye 3 ile 3'e 4 çarpılır, sonuç 2'ye 4 olur."),
    (50.47, "Ve sıra önemli."),
    (51.90, "A çarpı B, çoğu zaman B çarpı A'ya eşit değildir."),
    (55.66, "Geometride ise bir matris düzlemi dönüştürür."),
    (58.56, "Döndürür, uzatır ya da yamultur."),
    (61.17, "Bütün vektörler birlikte hareket eder."),
    (63.27, "Bir sinir ağının her katmanı"),
    (65.05, "girdiyi bir ağırlık matrisi ile çarpar."),
    (67.59, "Yapay zekâdaki hesapların büyük kısmı bu çarpım."),
    (70.35, "Kodda A @ B şeklinde gösterebiliriz."),
    (75.00, "Sırada normlar var."),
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
#intro .n { font-size: 132px; font-weight: 600; line-height: 1.05; margin-top: 28px; }
#intro .e { font-size: 64px; font-style: italic; color: var(--accent); font-weight: 450; margin-top: 4px; }
.card { left: 110px; width: 860px; background: var(--surface); border-radius: 28px; padding: 30px 44px; }
.code { font-size: 42px; line-height: 1.45; white-space: nowrap; }
.code .c { color: var(--muted); }
.code .r { color: var(--accent); font-weight: 600; }
.code .x { color: var(--accent2); font-weight: 600; }
.code .ln { display: block; }
.code .ln b { font-weight: 400; display: inline-block; width: 400px; }
.note { font-size: 36px; color: var(--accent2); margin-top: 10px; }
.chips { left: 80px; top: 400px; width: 920px; display: flex; justify-content: center; gap: 28px; }
.chip { display: flex; align-items: center; gap: 16px; background: var(--surface); border-radius: 999px;
  padding: 16px 30px; font-size: 38px; font-weight: 500; white-space: nowrap; }
.chip .i { width: 44px; height: 44px; color: var(--accent); flex: none; }
#next { left: 80px; top: 840px; width: 920px; text-align: center; }
#next .s { font-size: 36px; color: var(--muted); }
#next .n { font-size: 96px; font-weight: 600; line-height: 1.1; }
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

body.append(clip("intro", 0.0, 3.87, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">2 · Matrisler</div><div class="e">Matrices</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 3.55);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

c1 = ('<div class="code">'
      '<span class="ln c">import numpy as np</span>'
      '<span class="ln">A = np.array([[1, 2], [0, 1]])</span>'
      '<span class="ln">B = np.array([[3, 0], [1, 2]])</span>'
      '<span class="ln" id="c1s"><b>A.shape</b><span class="c"># <span class="r">(2, 2)</span></span></span>'
      '<span class="ln" id="c1l"><b>A @ B</b><span class="c" id="c1o"># <span class="r">[[5 4] [1 2]]</span></span></span>'
      '</div>')
body.append(clip("card1", 70.40, TOTAL, "lay card", c1, 2, style="top:450px"))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 70.40);',
       'tl.fromTo("#c1s", {opacity: 0}, {opacity: 1, duration: 0.3}, 70.6);',
       'tl.fromTo("#c1l", {opacity: 0}, {opacity: 1, duration: 0.3}, 70.8);',
       'tl.fromTo("#c1o", {opacity: 0}, {opacity: 1, duration: 0.3}, 71.9);']
body.append(clip("next", 74.95, TOTAL, "lay",
                 '<div class="s">sırada · 3</div><div class="n">Normlar <em>Norms</em></div>', 2, style="top:880px"))
js.append('tl.fromTo("#next", {opacity: 0, y: 18}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 75.0);')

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
