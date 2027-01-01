"""index.html üretici · Math Foundations for ML · 6 · Türev ve gradyan.

python3 build.py   (proje klasöründe)
Sahne videoları: assets/manim/ (S*: manim/scenes.py, T*: three/render.cjs)
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 84.5, 84.05


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# sahneler: (id, dosya, başlangıç, bitiş) · T* three.js (three/), S* Manim (manim/)
VIDS = [
    ("m1", "T1Giris", 0.00, 4.55),
    ("m2", "S2Turev", 4.55, 17.16),
    ("m3", "S3Kare", 17.16, 28.06),
    ("m4", "S4Isaret", 28.06, 36.16),
    ("m5", "T5Gradyan", 36.16, 73.16),
]
HEADS = [
    ("h2", 4.55, 17.16, '<em>derivative</em>', "türev"),
    ("h3", 17.16, 28.06, '<em>derivative</em>', "örnek: x kare"),
    ("h4", 28.06, 36.16, '<em>derivative</em>', "eğimin işareti"),
    ("h5", 36.16, 44.16, "iki değişken", "her değişken için ayrı türev"),
    ("h6", 44.16, 66.10, '<em>gradient</em>', "gradyan"),
    ("h7", 66.10, 73.10, "makine öğrenmesi", "gradyanın tersine: yokuş aşağı"),
    ("h8", 73.10, TOTAL, "kod · Python", "türevi yaklaşık bul"),
]

CUES = [
    (0.06, "Vektörleri ve matrisleri bitirdik."),
    (2.18, "Şimdi öğrenmenin matematiğine geçiyoruz:"),
    (4.55, "türev, derivative."),
    (6.56, "Türev, bir şeyin ne kadar hızlı değiştiğini söyler."),
    (9.16, "Grafikte bu, eğrinin o noktadaki eğimi."),
    (12.11, "Eğriye o noktada değen çizgiye teğet denir."),
    (15.44, "Türev, teğetin eğimidir."),
    (17.16, "Örnek: f(x) eşittir x kare."),
    (20.79, "Türevi 2x."),
    (22.12, "x 3'teyken türev 6."),
    (24.17, "Yani x biraz artarsa, f yaklaşık 6 katı kadar artar."),
    (28.06, "Eğim pozitifse eğri yükseliyor,"),
    (30.20, "negatifse alçalıyor."),
    (32.08, "Sıfırsa düz: orası bir dip ya da tepe noktası."),
    (36.16, "Peki birden fazla değişken varsa?"),
    (38.20, "Mesela f hem x'e hem y'ye bağlıysa."),
    (41.02, "O zaman her değişken için ayrı türev alırız."),
    (44.16, "Bunları bir vektörde toplarsak gradyan, gradient elde ederiz."),
    (49.10, "Örnek: f eşittir x kare artı y kare."),
    (54.23, "Gradyan 2x, 2y."),
    (56.10, "1, 2 noktasında gradyan 2, 4."),
    (59.16, "Gradyan, yüzeyde en dik yokuş yukarı yönü gösterir."),
    (62.15, "Uzunluğu da yokuşun ne kadar dik olduğunu söyler."),
    (66.12, "Makine öğrenmesinde hatayı küçültmek istiyoruz."),
    (69.02, "O yüzden gradyanın tersine gideriz: yokuş aşağı."),
    (73.10, "Kodda küçük bir h kadar ilerle, farkı h'ye böl."),
    (77.08, "Türevi yaklaşık bulursun."),
    (79.06, "Sırada bunu adım adım yapan yöntem var: gradient descent."),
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

body.append(clip("intro", 0.0, 4.55, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">6 · Türev ve gradyan</div><div class="e">Derivatives and Gradients</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 4.25);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

c1 = ('<div class="code">'
      '<span class="ln">def f(x): return x**2</span>'
      '<span class="ln" id="c1a">x, h = 3, 0.00001</span>'
      '<span class="ln" id="c1b">(f(x + h) - f(x)) / h</span>'
      '<span class="ln" id="c1c"><span class="c"># <span class="r">6.00001</span></span></span>'
      '</div>')
body.append(clip("card1", 73.15, TOTAL, "lay card", c1, 2, style="top:470px"))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 73.15);',
       'tl.fromTo("#c1a", {opacity: 0}, {opacity: 1, duration: 0.3}, 73.9);',
       'tl.fromTo("#c1b", {opacity: 0}, {opacity: 1, duration: 0.3}, 75.1);',
       'tl.fromTo("#c1c", {opacity: 0}, {opacity: 1, duration: 0.3}, 77.2);',
       'tl.fromTo("#c1c", {backgroundColor: "rgba(42,63,191,0)"}, {backgroundColor: "rgba(42,63,191,0.12)", duration: 0.5}, 78.0);']
body.append(clip("next", 81.25, TOTAL, "lay",
                 '<div class="s">sırada · 7</div><div class="n">Gradient descent</div>', 2, style="top:870px"))
js.append('tl.fromTo("#next", {opacity: 0, y: 18}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 81.3);')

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
