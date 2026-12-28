"""index.html üretici · Math Foundations for ML · 1 · Vektörler.

python3 build.py   (proje klasöründe)
Manim videoları: manim/media/videos/scenes/1920p30/*.mp4 -> assets/manim/
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 81.6, 80.85


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# Manim sahneleri: (id, dosya, başlangıç, bitiş)
VIDS = [
    ("m1", "S1Giris", 0.00, 4.95),
    ("m2", "S2Ev", 4.95, 13.97),
    ("m3", "S3Duzlem", 13.97, 38.75),
    ("m4", "S4Nokta", 45.55, 58.80),
    ("m5", "S5Yon", 58.80, 66.45),
    ("m6", "S6Uzay", 66.45, 73.99),
]

# Başlıklar: (id, başlangıç, bitiş, kicker html, başlık html)
HEADS = [
    ("h2", 4.95, 13.97, None, "vektör: sıralı bir sayı listesi"),
    ("h3", 13.97, 18.26, "geometride", "vektör bir ok"),
    ("h4", 18.26, 30.93, '<em>element-wise sum</em>', "element bazında toplam"),
    ("h5", 30.93, 38.75, '<em>scalar multiplication</em>', "sayıyla çarpma"),
    ("h6", 38.75, 45.55, "kod · NumPy", "toplama tek satır"),
    ("h7", 45.55, 58.80, '<em>dot product</em>', "nokta çarpım"),
    ("h8", 58.80, 66.45, "nokta çarpım ne söyler?", "aynı yöne mi bakıyorlar?"),
    ("h9", 66.45, 73.99, "nerede kullanılıyor?", None),
    ("h10", 73.99, TOTAL, "kod · NumPy", "nokta çarpım tek satır"),
]

# Altyazı (sesteki hâliyle)
CUES = [
    (0.13, "Makine öğrenmesinin dili matematik."),
    (1.94, "Bu seride temelden başlıyoruz."),
    (3.55, "İlk durak: vektörler."),
    (4.95, "Vektör, sıralı bir sayı listesi."),
    (7.21, "Bir evin metrekaresi, oda sayısı ve yaşıyla anlatırsan"),
    (10.19, "o ev artık bir vektör olur: 120, 3, 10 gibi."),
    (13.97, "Geometride ise vektör bir oktur."),
    (16.13, "Bir yönü ve bir uzunluğu vardır."),
    (18.26, "İki vektörü toplamak için aynı sıradaki sayıları toplarsın."),
    (21.55, "Buna element bazında toplam,"),
    (23.52, "element-wise sum deniyor."),
    (25.74, "1, 2 artı 3, 1: sonuç 4, 3 olur."),
    (29.21, "Okları uç uca eklemek gibi."),
    (30.93, "Bir sayıyla çarpmak, yani scalar multiplication,"),
    (34.07, "vektörü uzatır ya da kısaltır."),
    (35.81, "İki kere 1, 2: sonuç 2, 4."),
    (38.75, "Kodda bu tek satır:"),
    (40.53, "a artı b."),
    (42.69, "Tek şart, iki vektörün uzunluğu aynı olmalı."),
    (45.55, "Şimdi en önemlisi: nokta çarpım."),
    (47.63, "Dot product."),
    (48.90, "Aynı sıradaki sayıları çarpar, sonra hepsini toplarsın."),
    (52.19, "1 kere 3, artı 2 kere 1: sonuç 5."),
    (56.29, "Sonuç bir vektör değil, tek bir sayı."),
    (58.80, "Bu sayı, iki vektörün ne kadar aynı yöne baktığını söyler."),
    (62.11, "Aynı yönde ise pozitif,"),
    (63.69, "dikse sıfır, zıt yönde ise negatif olur."),
    (66.45, "Bir uygulama sana film önerirken"),
    (68.76, "ya da bir dil modeli iki cümlenin ne kadar benzediğine bakarken,"),
    (72.16, "arka planda bu hesap çalışıyor."),
    (73.99, "Kodda np.dot(a, b) şeklinde NumPy ile gösterebiliriz."),
    (79.24, "Sırada matrisler var."),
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


def clip(id_, start, end, cls, inner, track, tag="div"):
    return (f'<{tag} id="{id_}" class="clip {cls}" data-start="{start:.2f}" '
            f'data-duration="{end - start:.2f}" data-track-index="{track}">{inner}</{tag}>')


body, js = [], []
for vid, f, a, b in VIDS:
    body.append(f'<video id="{vid}" class="clip mv" src="assets/manim/{f}.mp4" muted playsinline '
                f'data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="0"></video>')

# giriş başlığı (t=0'da görünür)
body.append(clip("intro", 0.0, 4.95, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">1 · Vektörler</div><div class="e">Vectors</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 4.6);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

# kod kartı 1: a + b
c1 = ('<div class="code">'
      '<span class="ln c">import numpy as np</span>'
      '<span class="ln">a = np.array([1, 2])</span>'
      '<span class="ln">b = np.array([3, 1])</span>'
      '<span class="ln" id="c1l"><b>a + b</b><span class="c" id="c1o"># <span class="r">[4 3]</span></span></span>'
      '</div>')
body.append(clip("card1", 38.85, 45.55, "lay card", c1, 2).replace('class="clip lay card"', 'class="clip lay card" style="top:450px"'))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 38.85);',
       'tl.fromTo("#c1l", {opacity: 0}, {opacity: 1, duration: 0.3}, 40.5);',
       'tl.fromTo("#c1o", {opacity: 0}, {opacity: 1, duration: 0.3}, 41.25);',
       'tl.to("#card1", {opacity: 0, duration: 0.25}, 45.25);']
c2 = ('<div class="code">'
      '<span class="ln">c = np.array([3, 1, 5])</span>'
      '<span class="ln"><b>a + c</b><span class="c"># <span class="x">ValueError</span></span></span>'
      '</div><div class="note" id="c2n">uzunluklar farklı: 2 ≠ 3</div>')
body.append(clip("card2", 42.65, 45.55, "lay card", c2, 2).replace('class="clip lay card"', 'class="clip lay card" style="top:780px"'))
js += ['tl.fromTo("#card2", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}, 42.65);',
       'tl.to("#card2", {opacity: 0, duration: 0.25}, 45.25);']

# kullanım alanları
chips = (f'<div class="chip" id="ch1"><span class="i">{icon("clapperboard")}</span>film önerisi</div>'
         f'<div class="chip" id="ch2"><span class="i">{icon("messages-square")}</span>cümle benzerliği</div>')
body.append(clip("chips", 66.45, 73.99, "lay chips", chips, 2))
js += ['tl.fromTo("#ch1", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.4}, 66.6);',
       'tl.fromTo("#ch2", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.4}, 68.8);',
       'tl.to("#chips", {opacity: 0, duration: 0.25}, 73.7);']

# kod kartı 3: np.dot
c3 = ('<div class="code">'
      '<span class="ln">a = np.array([1, 2])</span>'
      '<span class="ln">b = np.array([3, 1])</span>'
      '<span class="ln" id="c3l"><b>np.dot(a, b)</b><span class="c" id="c3o"># <span class="r">5</span></span></span>'
      '</div>')
body.append(clip("card3", 74.05, TOTAL, "lay card", c3, 2).replace('class="clip lay card"', 'class="clip lay card" style="top:470px"'))
js += ['tl.fromTo("#card3", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 74.05);',
       'tl.fromTo("#c3l", {opacity: 0}, {opacity: 1, duration: 0.3}, 74.45);',
       'tl.fromTo("#c3o", {opacity: 0}, {opacity: 1, duration: 0.3}, 75.3);']
body.append(clip("next", 79.2, TOTAL, "lay",
                 '<div class="s">sırada · 2</div><div class="n">Matrisler <em>Matrices</em></div>', 2))
js.append('tl.fromTo("#next", {opacity: 0, y: 18}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 79.25);')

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
