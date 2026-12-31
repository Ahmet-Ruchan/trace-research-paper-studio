"""index.html üretici · Math Foundations for ML · 4 · Kosinüs benzerliği.

python3 build.py   (proje klasöründe)
Manim videoları: manim/media/videos/scenes/1920p30/*.mp4 -> assets/manim/
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 73.7, 73.14


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# Manim sahneleri: (id, dosya, başlangıç, bitiş)
VIDS = [
    ("m1", "S1Giris", 0.00, 8.19),
    ("m2", "S2Yon", 8.19, 15.19),
    ("m3", "S3Formul", 15.19, 20.12),
    ("m4", "S4Ornek", 20.12, 37.08),
    ("m5", "S5Donme", 37.08, 44.19),
    ("m6", "S6Uzunluk", 44.19, 51.18),
    ("m7", "S7Embed", 51.18, 64.08),
]
HEADS = [
    ("h2", 8.19, 15.19, None, "aynı yöne mi bakıyorlar?"),
    ("h3", 15.19, 20.12, '<em>cosine similarity</em>', "formül"),
    ("h4", 20.12, 37.08, "örnek", "[3, 4] ve [4, 3]"),
    ("h5", 37.08, 44.19, "açıya göre", "1, 0, −1"),
    ("h6", 44.19, 51.18, "sadece yön", "uzunluk önemli değil"),
    ("h7", 51.18, 64.08, '<em>embedding</em>', "anlam da bir yön"),
    ("h8", 64.08, TOTAL, "kod · NumPy", "kosinüs benzerliği tek satır"),
]

CUES = [
    (0.19, "Nokta çarpımı ve normu gördük."),
    (3.43, "Şimdi ikisini birleştiriyoruz."),
    (5.19, "Kosinüs benzerliği. Cosine similarity."),
    (8.19, "Soru şu: iki vektör aynı yöne mi bakıyor?"),
    (11.13, "Uzunluklarını değil, sadece yönlerini karşılaştırmak istiyoruz."),
    (15.19, "Formül basit: nokta çarpımı, iki normun çarpımına bölersin."),
    (20.12, "Örnek: 3, 4 ile 4, 3."),
    (22.28, "Nokta çarpımı 24."),
    (24.09, "İki normun her biri 5, çarpımları 25."),
    (28.19, "Sonuç 24 bölü 25, yani 0,96."),
    (32.19, "Neredeyse aynı yön."),
    (34.13, "Aslında bu sayı, iki vektör arasındaki açının kosinüsü."),
    (37.08, "Aynı yöne bakıyorlarsa 1,"),
    (39.13, "birbirine dik duruyorlarsa 0,"),
    (42.06, "tam tersi yönde eksi 1."),
    (44.19, "Uzunluk önemli değil."),
    (46.10, "3, 4 ile 6, 8 arasındaki benzerlik yine 1."),
    (49.08, "İkisi de aynı yöne bakıyor."),
    (51.18, "Yapay zekâda kelimeler ve cümleler, embedding denen vektörlere dönüşür."),
    (55.12, "Anlamca yakın iki cümlenin vektörleri de birbirine yakın yönlere bakar."),
    (59.17, "Arama sistemleri ve sohbet botları benzer metni bu sayıyla bulur."),
    (64.08, "Kodda a ile b'nin nokta çarpımını, normlarının çarpımına bölersin."),
    (69.11, "Sırada matris işlemleri var."),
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
.code .ln { display: block; }
.code .ln b { font-weight: 400; display: inline-block; width: 520px; }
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

body.append(clip("intro", 0.0, 8.19, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">4 · Kosinüs benzerliği</div><div class="e">Cosine Similarity</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 7.85);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

c1 = ('<div class="code">'
      '<span class="ln c">import numpy as np</span>'
      '<span class="ln">a, b = np.array([3, 4]), np.array([4, 3])</span>'
      '<span class="ln">n = np.linalg.norm</span>'
      '<span class="ln" id="c1a"><b>a @ b / (n(a) * n(b))</b><span class="c" id="c1o"># <span class="r">0.96</span></span></span>'
      '</div>')
body.append(clip("card1", 64.12, TOTAL, "lay card", c1, 2, style="top:450px"))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 64.12);',
       'tl.fromTo("#c1a", {opacity: 0}, {opacity: 1, duration: 0.3}, 65.2);',
       'tl.fromTo("#c1o", {opacity: 0}, {opacity: 1, duration: 0.3}, 67.3);']
body.append(clip("next", 69.15, TOTAL, "lay",
                 '<div class="s">sırada · 5</div><div class="n">Matris işlemleri</div><div class="e2">Matrix Operations</div>', 2, style="top:860px"))
js.append('tl.fromTo("#next", {opacity: 0, y: 18}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 69.2);')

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
