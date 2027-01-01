"""index.html üretici · Math Foundations for ML · 7 · Gradient descent.

python3 build.py   (proje klasöründe)
Sahne videoları: assets/manim/ (three/render.cjs)
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
FONT = (ROOT / "../../../.claude/skills/reels-edit/assets/newsreader-fontface.css").resolve().read_text()
ICONS = pathlib.Path("/tmp/claude-0/s/899352596076/scratchpad/lucide/package/icons")
TOTAL, AUDIO = 94.3, 93.78


def icon(name):
    p = ROOT / "assets/icons" / f"{name}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    return s.replace('class="lucide', 'class="ic lucide', 1)


# sahneler: (id, dosya, başlangıç, bitiş) · hepsi three.js (three/scene.html, three/render.cjs)
VIDS = [
    ("m1", "T1Dag", 0.00, 34.25),
    ("m2", "T2Ornek", 34.25, 71.70),
    ("m3", "T3Agirliklar", 71.70, 80.45),
    ("m4", "T4Kapanis", 86.35, TOTAL),
]
HEADS = [
    ("h2", 6.72, 17.85, '<em>gradient descent</em>', "yokuş aşağı, küçük adımlar"),
    ("h3", 17.85, 21.30, '<em>loss</em>', "yükseklik = modelin hatası"),
    ("h4", 21.30, 29.90, '<em>gradient descent</em>', "güncelleme formülü"),
    ("h5", 29.90, 34.25, '<em>learning rate</em>', "öğrenme oranı"),
    ("h6", 34.25, 54.05, "örnek", "bir adım hesaplayalım"),
    ("h7", 54.05, 63.60, "aynı adımı tekrarla", "dibe yaklaştıkça küçülür"),
    ("h8", 63.60, 71.70, '<em>learning rate</em>', "adım boyu önemli"),
    ("h9", 71.70, 80.45, "gerçek modeller", "milyonlarca ağırlık, aynı kural"),
    ("h10", 80.45, 86.35, "kod · Python", "tek satır"),
    ("h11", 86.35, TOTAL, "Math Foundations for Machine Learning", "vektörden öğrenen modele"),
]

CUES = [
    (0.12, "Geçen videoda gradyanın"),
    (1.36, "en dik yokuş yukarı yönü gösterdiğini gördük."),
    (3.95, "Bugün tersine gidiyoruz: gradient descent."),
    (6.85, "Sisli bir dağdasın ve vadiye inmek istiyorsun."),
    (9.28, "Önünü göremiyorsun"),
    (10.25, "ama ayağının altındaki eğimi hissediyorsun."),
    (12.90, "Yokuş aşağı küçük bir adım at, sonra tekrar bak."),
    (15.80, "Gradient descent tam olarak bunu yapar."),
    (17.88, "Buradaki yükseklik modelin hatası, yani loss."),
    (21.34, "Formül kısa:"),
    (22.66, "yeni w, eşittir w eksi eta çarpı gradyan."),
    (27.94, "w modelin ağırlığı."),
    (29.90, "Eta ise adımın boyu: öğrenme oranı, learning rate."),
    (34.28, "Örnek: hata w kare olsun."),
    (37.50, "w 3'ten başlasın, eta 0,1 olsun."),
    (41.55, "Gradyan 2w, yani 6."),
    (44.68, "Yeni w: 3 eksi 0,6, yani 2,4."),
    (50.40, "Hata 9'dan 5,76'ya indi."),
    (54.10, "Aynı adımı tekrarla:"),
    (55.70, "1,92, sonra 1,54."),
    (59.02, "Dibe yaklaştıkça eğim azalır,"),
    (61.58, "adımlar da kendiliğinden küçülür."),
    (63.65, "Learning rate çok küçükse öğrenme çok yavaş ilerler."),
    (67.40, "Çok büyükse dibi atlar, her adımda daha da uzaklaşırsın."),
    (71.72, "Gerçek modellerde bir değil, milyonlarca ağırlık var."),
    (75.32, "Ama kural aynı:"),
    (77.30, "hepsi her adımda gradyanın tersine güncellenir."),
    (80.45, "Kodda tek satır:"),
    (82.40, "w eksi eşittir eta çarpı gradyan."),
    (86.36, "Vektörlerle başladık, bir modelin nasıl öğrendiğine geldik."),
    (89.95, "Serinin tamamı profilde."),
    (91.95, "Ve devam edeceğiz."),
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
.code { font-size: 50px; line-height: 1.45; white-space: nowrap; }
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

body.append(clip("intro", 0.0, 6.72, "lay",
                 '<div class="s">Math Foundations for Machine Learning</div>'
                 '<div class="n">7 · Gradient descent</div><div class="e">Bir model nasıl öğrenir?</div>', 1))
js.append('tl.to("#intro", {opacity: 0, duration: 0.3}, 6.42);')

for hid, a, b, k, t in HEADS:
    inner = (f'<div class="k">{k}</div>' if k else "") + (f'<div class="t">{t}</div>' if t else "")
    body.append(clip(hid, a, b, "lay hd", inner, 1))
    js.append(f'tl.fromTo("#{hid}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.05:.2f});')
    if b < TOTAL:
        js.append(f'tl.to("#{hid}", {{opacity: 0, duration: 0.25}}, {b - 0.3:.2f});')

c1 = ('<div class="code">'
      '<span class="ln">w, eta = 3.0, 0.1</span>'
      '<span class="ln" id="c1a">grad = 2 * w</span>'
      '<span class="ln" id="c1b">w -= eta * grad</span>'
      '<span class="ln" id="c1c">print(w)&nbsp; <span class="c"># <span class="r">2.4</span></span></span>'
      '</div>')
body.append(clip("card1", 80.5, 86.35, "lay card", c1, 2, style="top:500px"))
js += ['tl.fromTo("#card1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}, 80.5);',
       'tl.fromTo("#c1a", {opacity: 0}, {opacity: 1, duration: 0.3}, 81.3);',
       'tl.fromTo("#c1b", {opacity: 0}, {opacity: 1, duration: 0.3}, 82.4);',
       'tl.fromTo("#c1b", {backgroundColor: "rgba(42,63,191,0)"}, {backgroundColor: "rgba(42,63,191,0.12)", duration: 0.5}, 83.1);',
       'tl.fromTo("#c1c", {opacity: 0}, {opacity: 1, duration: 0.3}, 84.8);',
       'tl.to("#card1", {opacity: 0, duration: 0.25}, 86.05);']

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
