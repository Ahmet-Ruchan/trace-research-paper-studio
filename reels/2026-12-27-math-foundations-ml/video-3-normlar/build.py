"""index.html üretici · Math Foundations for ML · 3 · Normlar.

python3 build.py   (proje klasöründe)
Manim videoları: manim/media/videos/scenes/1920p30/*.mp4 -> assets/manim/
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 99.9, 99.37


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# Manim sahneleri: (id, dosya, başlangıç, bitiş)
VIDS = [
    ("m1", "S1Giris", 0.00, 5.75),
    ("m2", "S2Normlar", 5.75, 35.01),
    ("m3", "S3Birim", 35.01, 45.42),
    ("m4", "S4Regul", 45.42, 56.67),
    ("m5", "S5Frob", 56.67, 64.98),
    ("m6", "S6Bagimsiz", 64.98, 93.51),
]
INF = '<svg class="inf" viewBox="0 0 26 12"><path d="M13 6C10 1.5 3 1.5 3 6s7 4.5 10 0 10-4.5 10 0-7 4.5-10 0Z" fill="none" stroke="currentColor" stroke-width="1.9"/></svg>'
HEADS = [
    ("h2", 5.75, 12.09, '<em>norm</em>', "bir vektör ne kadar büyük?"),
    ("h3", 12.09, 19.99, '<em>L<sub>2</sub> norm</em>', "Pisagor uzunluğu"),
    ("h4", 19.99, 30.64, '<em>L<sub>1</sub> norm</em>', "mutlak değerlerin toplamı"),
    ("h5", 30.64, 35.01, '<em>L' + INF + ' norm</em>', "en büyük mutlak değer"),
    ("h6", 35.01, 45.42, "normu 1 olan noktalar", "üç norm, üç şekil"),
    ("h7", 45.42, 56.67, '<em>regularization</em>', "düzenlileştirme"),
    ("h8", 56.67, 64.98, '<em>Frobenius norm</em>', "matrisin normu"),
    ("h9", 64.98, 93.51, '<em>linear independence</em>', "doğrusal bağımsızlık"),
    ("h10", 93.51, TOTAL, "kod · NumPy", "norm tek satır"),
]

CUES = [
    (0.07, "Vektörleri ve matrisleri gördük."),
    (2.27, "Şimdi soru şu: bir vektör ne kadar büyük?"),
    (4.55, "Cevap: norm."),
    (5.75, "Norm, bir vektörün büyüklüğünü"),
    (7.87, "tek bir sayıyla ölçer."),
    (9.50, "Ama ölçmenin birden fazla yolu var."),
    (11.23, "En bilineni L2 norm."),
    (13.27, "Pisagor'u hatırla: 3, 4 vektörünün uzunluğu,"),
    (17.42, "karelerinin toplamının karekökü, yani 5."),
    (19.99, "L1 norm ise mutlak değerleri toplar."),
    (22.45, "3 artı 4, yani 7."),
    (24.24, "Bunun diğer adı Manhattan."),
    (26.42, "Yani şehirlerde bloklar arasında yürümek gibi."),
    (29.13, "Çapraz gidemezsin."),
    (30.64, "L sonsuz norm ise en büyük mutlak değeri alır."),
    (33.88, "Burada 4."),
    (35.01, "Üçünü yan yana görmek için"),
    (36.90, "normu 1 olan bütün noktaları çiz."),
    (39.54, "L2 bir daire, L1 elmas, L sonsuz bir kare."),
    (45.42, "Makine öğrenmesinde bu fark önemli."),
    (47.36, "Buna düzenlileştirme, regularization deniyor."),
    (50.88, "L1 bazı ağırlıkları tam sıfıra iter."),
    (53.81, "L2 ise hepsini biraz küçültüyor."),
    (56.67, "Matrisler için de bir norm var: Frobenius norm."),
    (59.58, "Bütün elemanların karelerini toplar,"),
    (61.95, "karekökünü alırsın."),
    (63.20, "Yani L2'ye benziyor."),
    (64.98, "Son kavram: doğrusal bağımsızlık."),
    (67.60, "Linear independence."),
    (69.58, "Bir vektör, diğerlerinin katı ya da toplamı olarak"),
    (72.72, "yazılamıyorsa bu vektörler bağımsızdır."),
    (76.10, "1, 2 ile 2, 4'e bak."),
    (78.35, "İkincisi, birincinin tam iki katı."),
    (81.40, "Aynı doğru üzerindeler, yani bağımlılar."),
    (84.27, "1, 2 ile 3, 1 ise bütün düzleme ulaşabilir."),
    (88.64, "Bağımsız vektörler, verinin kaç farklı yönde"),
    (90.87, "gerçekten yeni bilgi taşıdığını söyler."),
    (93.51, "Kodda np.linalg.norm."),
    (97.57, "Sıradaki konuda görüşmek üzere."),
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

body.append(clip("intro", 0.0, 5.75, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">3 · Normlar</div><div class="e">Norms</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 5.40);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

c1 = ('<div class="code">'
      '<span class="ln c">import numpy as np</span>'
      '<span class="ln">x = np.array([3, 4])</span>'
      '<span class="ln" id="c1a"><b>np.linalg.norm(x)</b><span class="c"># <span class="r">5.0</span></span></span>'
      '<span class="ln" id="c1b"><b>np.linalg.norm(x, 1)</b><span class="c"># <span class="r">7.0</span></span></span>'
      '<span class="ln" id="c1c"><b>np.linalg.norm(x, np.inf)</b><span class="c"># <span class="r">4.0</span></span></span>'
      '</div>')
body.append(clip("card1", 93.55, TOTAL, "lay card", c1, 2, style="top:450px"))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 95.40);',
       'tl.fromTo("#c1a", {opacity: 0}, {opacity: 1, duration: 0.3}, 94.3);',
       'tl.fromTo("#c1b", {opacity: 0}, {opacity: 1, duration: 0.3}, 95.1);',
       'tl.fromTo("#c1c", {opacity: 0}, {opacity: 1, duration: 0.3}, 95.9);']
body.append(clip("next", 97.55, TOTAL, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div><div class="n">3 · Normlar <em>Norms</em></div>', 2, style="top:900px"))
js.append('tl.fromTo("#next", {opacity: 0, y: 18}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 97.6);')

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
