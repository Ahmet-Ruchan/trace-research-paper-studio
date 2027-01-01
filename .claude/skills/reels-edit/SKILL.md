---
name: reels-edit
description: Kanalın Instagram Reels video kuralları ve iş akışı (HyperFrames ile). Kullanıcı bir video editlemek, Reels hazırlamak, altyazı eklemek, kapak yapmak, storyboard çıkarmak veya HyperFrames ile herhangi bir video işi istediğinde ÖNCE bunu oku; /hyperframes skill'iyle birlikte kullanılır ve onunla çeliştiğinde bu kurallar kazanır. Use for any Instagram Reels / video editing request in this repo.
---

# Reels Edit — kanal kuralları

Kullanıcı içeriklerini **Instagram Reels** olarak paylaşıyor. Konular: araştırma ve bilim anlatımı,
makaleler, makine öğrenmesi, yapay zekâ, derin öğrenme, akademik konular, bilgisayar bilimi,
araçlar, kodlama, ürünler, teknoloji haberleri, öğretici/eğitici teknoloji içerikleri.

Teknik mekanik (kompozisyon, zaman çizelgesi, render, transkript) için `/hyperframes`,
`/hyperframes-cli`, `/hyperframes-registry` ve `/media-use` skill'lerini kullan. **Bu dosyadaki
kurallar o skill'lerdeki her varsayılanın önüne geçer.**

## 1. Değişmez kurallar

1. **Font her zaman Newsreader.** Başlık, gövde, altyazı, etiket, grafik yazısı, kapak — hepsi.
   Başka font yok (kod parçası gösterilirken bile; kod için Newsreader'ın düz hâli + `font-variant-numeric: tabular-nums`).
   Newsreader HyperFrames'e gömülü değil: `assets/fonts/` klasörünü projeye kopyala ve
   `@font-face` kurallarını ekle (bkz. §4). Türkçe karakterler (ğ ş ı İ ç ö ü) `latin-ext` dosyasında.
2. **Yüze ve videoya hiçbir filtre yok.** Renk düzeltme/grade, LUT, "look", güzelleştirme, cilt
   yumuşatma, blur, vinyet, grain, keskinleştirme, glow, `filter:`/`backdrop-filter:` uygulanmış
   footage, `/media-use` media-treatment'ları, `hyperframes media-treatment apply` — **hiçbiri**.
   Ham görüntü olduğu gibi kalır. `/hyperframes` veya `/media-use` "footage karanlık/düz görünüyor,
   tedavi uygula" dese bile uygulama; gerekirse kullanıcıya söyle, o karar versin.
   Kırpma / punch-in zoom filtre değildir ama sadece storyboard'da gösterilip onaylanırsa yapılır.
3. **AI slop yok, AI yapımı olduğu anlaşılmayacak.** Ayrıntı §2.
4. **Altyazı her Reels videosunda var**, Newsreader, *sade cümle* stili (§5). İstisna: yatay YouTube videolarında altyazı yok (§10).
5. **İçeriğe göre tasarım:** anlatılan şeye göre görseller, ikonlar, diyagramlar ve animasyonlar
   tasarla (§6). Süs için değil, anlatılanı açıklamak için.
6. **Renk paleti her videoda değişir** ama her zaman `references/palettes.md` ruhunda: sade,
   uyumlu, editoryal. Önceki videonun paletini tekrar etme (§3).
7. **Kapak her videoda kullanıcıya sorulur** (§7).
8. **Final render'dan önce storyboard** çıkar, kullanıcı onaylamadan bitirme (§8).

## 2. AI slop yasakları — referans: Apple, Anthropic, OpenAI videoları

Hedef his: bol boşluk, ekranda tek fikir, büyük ve kendinden emin tipografi, yavaş ve net
easing, az ama anlamlı hareket, gerçek ürün/kod/makale görüntüleri, hassas diyagramlar.

Asla:
- Mor-mavi/neon gradyanlar, parlayan küreler, lens flare, bokeh/parçacık yağmuru, glassmorphism,
  "hologram", glitch + daktilo klişeleri, her şeyin zıpladığı aşırı animasyon.
- Emoji ve ✨ 🚀 🔥 🤖 gibi semboller ikon yerine; devre kartlı beyin, robot eli, mavi dijital
  kafa, "matrix" yağmuru gibi yapay zekâ klişe görselleri.
- AI ile üretilmiş görsel, video, avatar, seslendirme veya müzik — kullanıcı açıkça istemedikçe.
  (`/media-use` HeyGen üretimleri dahil.) Görsel gerekiyorsa: gerçek ekran görüntüsü, makale
  figürü (kaynağıyla), kendi çizdiğin vektör diyagram/ikon, ya da kullanıcıdan iste.
- Şablon metin: "Merak ettiniz mi?", "Hadi gelin…", "oyunun kurallarını değiştiren", "devrim
  niteliğinde", "bu her şeyi değiştirecek", "inanılmaz", "game-changer", "unlock", "delve",
  arka arkaya üçlü sıralamalar, gereksiz uzun tire. Ekrandaki metin kullanıcının **kendi
  söylediklerinden** gelir; ekleme yaparsan kısa, düz, kullanıcının ağzından çıkabilecek gibi olsun.
- Ekranı dolduran stok "teknoloji" arka planları, rastgele kod akışları, anlamsız grafikler.
- Ses efektlerini her geçişe koymak. Ses efekti az ve yerinde; whoosh spam yok.

## 3. Renk paleti

- `references/palettes.md` içindeki paletlerden seç veya aynı kurallarla yenisini üret
  (kurallar dosyada). Kontrast: yazı/zemin ≥ 7:1, vurgu/zemin ≥ 3:1.
- Son kullanılan paletler `reels/PALETTE_LOG.md`'de. Son 2 videonun paletini önerme.
- Her video için konuya uyan **3 palet adayı** göster (AskUserQuestion, preview'da renk kodları
  ve "his"), kullanıcı seçsin. Seçileni `reels/PALETTE_LOG.md`'ye ekle.
- Palet sadece **grafiklere** uygulanır (zemin kartları, ikonlar, başlıklar, diyagramlar,
  altyazı rengi). Kullanıcının görüntüsüne asla renk binmez.
- CSS değişkenleri olarak tanımla: `--bg --surface --text --muted --accent --accent2`.

## 4. Proje kurulumu (her video)

```bash
cd /home/user/trace-research-paper-studio/reels   # repo kökündeki reels/
npx hyperframes init <YYYY-MM-DD-konu> --resolution portrait --non-interactive --skip-skills
mkdir -p <YYYY-MM-DD-konu>/assets
cp -r ../.claude/skills/reels-edit/assets/fonts <YYYY-MM-DD-konu>/assets/fonts
```

- `../.claude/skills/reels-edit/assets/newsreader-fontface.css` içindeki `@font-face`
  kurallarını, fontu kullanan **her HTML dosyasının `<style>` bloğuna yapıştır** (lint,
  `<link>` ile bağlanan CSS'teki `@font-face`'i görmez ve `font_family_without_font_face`
  hatası verir). Yollar proje köküne göre `assets/fonts/...`. Sonra
  `font-family: 'Newsreader', serif;`. `npx hyperframes lint` 0 hata vermeli.
  Newsreader değişken font: `font-weight: 200–800`, `font-optical-sizing: auto` (büyük
  başlıklarda opsz otomatik display kesimine geçer).
- Format: **1080×1920, 9:16, 30 fps**, H.264 MP4. Kullanıcı videosu dikey değilse sor.
- **Yerleşim: bütün ekrana yayıl (kullanıcı kuralı, 2027-01-01).** Kullanıcı Math serisinin ilk
  7 videosunda alt tarafın boş kaldığını, her şeyin yukarı sıkıştığını söyledi. Bundan sonra:
  - Kompozisyon 1080×1920'nin tamamına göre kurulur ve **dikeyde ortalanır**; ekranın alt yarısı
    boş bırakılmaz. Ana görsel büyük olur ve ekranın ortasında durur.
  - Başlangıç ölçüleri: başlık y ≈ 200–340, ana görsel y ≈ 380–1280 (merkez ≈ 850), altyazı
    alt kenarı y ≈ 1500 (`bottom: 420px`). Yazı ve önemli öğeler y **200–1500**, x 65–1015.
  - 3D sahneler, yüzeyler ve arka plan grafikleri kenarlara kadar uzayabilir (tam ekran, y 0–1920);
    yalnızca okunması gereken şeyler bandın içinde kalır.
  - Instagram arayüzü: en altta (y > ~1540) kullanıcı adı/açıklama, sağ altta (y > ~1000, x > ~940)
    butonlar var. Oraya yazı koyma; görselin kendisi geçebilir.
  - Öğeler birbirine yapışmaz: başlık, görsel ve altyazı arasında en az 40 px boşluk. Boşluk
    kalıyorsa görseli büyüt, yeni yazı ekleme.
  - `npx hyperframes check` eski dar banda (y 269–1248) göre "Instagram Reels" `safe_zone` uyarısı
    verir; bu düzende beklenir, diğer hatalar 0 olmalı. Storyboard'daki kesikli çizgi de yeni
    bandı gösterir (y 200–1500).
- Kullanıcı footage'ını `--keep-original` olmadan init ile ya da `assets/`a koyarak ekle;
  footage'ı yeniden renklendiren hiçbir dönüştürme yapma.
- Ham footage, render'lar ve `.hyperframes/` git'e girmez (`reels/.gitignore`).

## 5. Altyazı — sade cümle

- Transkript: Türkçe için `npx hyperframes transcribe <video> --engine whisper --model medium --language tr --json`
  (medium, Türkçede small'dan belirgin şekilde daha doğru; 4 çekirdekte gerçek sürenin ~2-3 katı).
  Sadece hızlı taslak için `--model small`. **Asla varsayılan `small.en` kullanma** — Türkçeyi
  İngilizceye çevirir. whisper.cpp ilk çalıştırmada otomatik derlenir (`~/.cache/hyperframes/whisper`,
  cmake + derleyici gerekir); modeller ilk kullanımda iner. Kurulumu `hyperframes doctor` ile doğrula.
- Transkripti oku; teknik terimleri (transformer, gradient descent, LLM, PyTorch, makale ve
  kişi adları) düzelt. Emin olmadığın kelimeleri storyboard'da işaretle.
- Stil: 1–2 satır, satır başına en fazla ~32 karakter, cümle/duraklama sınırından böl, kelime
  vurgusu yok, zıplama yok; sadece kısa fade (0.12 s). Newsreader 560, 58 px, `line-height: 1.2`,
  renk `--text` (koyu), kutu/bant yok (`display: inline-block`). Kullanıcı sarı kutulu altyazıyı
  denedi ve bu sade hâli daha güzel buldu; renk değiştirme. Görüntü üstünde gerekirse metnin
  boyutunda %30–40 scrim. Blend modu kullanma.
- Konum: `bottom: 420px` (alt kenar y≈1500), `left: 80px; width: 860px`, güvenli alanın içinde (§4 yerleşim), yüzün üstüne asla gelmez.
- Ekranda o an büyük bir başlık/grafik metni varsa ve aynı şeyi söylüyorsa altyazıyla
  çakıştırma; altyazıyı kısa süre kaldırmak yerine grafiği konumlandır.

## 6. Görsel tasarım

- Anlatılan her ana fikir için bir görsel karar: diyagram (model mimarisi, veri akışı,
  grafik), gerçek ekran görüntüsü (makale başlığı, arayüz, kod), ya da tek bir büyük tipografik
  vurgu. Her sahnede tek fikir.
- İkonlar: tek bir çizgi ikon ailesi (Lucide tercih), sabit çizgi kalınlığı 1.5–2 px, palet
  renklerinde. Emoji yok. `/media-use` ve `/hyperframes-registry` ile bul; registry bloklarını
  kullanırsan fontu Newsreader'a, renkleri palete çevir ve slop öğelerini (glow, gradyan,
  parçacık) çıkar.
- Makale/figür gösteriyorsan kaynak satırı (yazar, yıl, venue) küçük `--muted` Newsreader ile.
- Hareket: `power2/power3` ease-out, 0.4–0.8 s girişler; sahne başına en fazla 1–2 hareketli
  öğe. Grafik giriş/çıkışları konuşmanın ritmine (transkript zamanlarına) oturur.
- Grafikler kullanıcıyı kapatmaz: konuşan kafa varsa grafikler üst/yan alanda, kart hâlinde
  ya da kısa tam ekran ara sahne olarak.

- **Her yeni metin dosya olarak verilir:** metni sohbete yazmanın yanında, seri klasöründe `metinler/<video>.md` (önce numaralı okunacak metin, sonra Ekranda tablosu ve kayıt notları) oluştur ve SendUserFile ile gönder.

## 6b. Matematik görselleri — Manim (3Blue1Brown tarzı)

Matematik/ML konularında ekran sadece yazı olmaz: koordinat düzlemleri, x-y-z eksenleri, oklar, matrisler, dönüşümler, grafikler gösterilir. Araç: **Manim Community** (3Blue1Brown'un kütüphanesinin topluluk sürümü), `/opt/manim-venv/bin/manim` (ortam kurulum betiği kurar; yoksa: `apt-get install -y libpango1.0-dev`, `python3 -m venv /opt/manim-venv && /opt/manim-venv/bin/pip install manim==0.22.1`, Newsreader TTF'leri `/usr/local/share/fonts/newsreader/` + `fc-cache -f`; TTF'ler `assets/fonts-ttf/` içinde de var).

- Sahne ayarı (dikey): `config.pixel_width, config.pixel_height = 1080, 1920`, `config.frame_width, config.frame_height = 9, 16` (1 birim = 120 px), `config.background_color` = paletin `--bg`'si. Renkler palet token'larından.
- Yazı: yalnızca `Text(..., font="Newsreader")` / `MarkupText`. **`MathTex`/`Tex` kullanma** (LaTeX fontu Newsreader değil). Matris için `Matrix(..., element_to_mobject=lambda x: Text(str(x), font="Newsreader"))`.
- Yerleşim (§4): ana içerik y +4,8 … −2,7 birim (piksel 380–1280), x ±3,9 birim; ekranın ortasında, büyük. Altyazı HyperFrames'te, Manim'de değil.
- Render: `manim -qh --fps 30 sahne.py Sinif` → mp4 (opak, zemin = palet bg). Hızlı bakış: `-ql -s` (son kare PNG).
- HyperFrames'e: `<video class="clip" src="assets/manim/X.mp4" muted playsinline data-start=… data-duration=…>` (süre = mp4 süresi). Video oynatma/seek kodu yazma; framework kare kare seek eder (test edildi).
- Animasyon zamanlaması sese göre: transkriptteki kelime zamanlarından `self.wait()` / `run_time` hesapla; her konuşma cümlesine bir Manim sahnesi.
- 3D: `ThreeDScene` + `ThreeDAxes`, `set_camera_orientation(phi=…, theta=…)`, yavaş `begin_ambient_camera_rotation`. 3D'yi kanıt için değil anlamak için kullan; abartılı dönüş yok.

## 7. Kapak (Reels cover)

Her videoda sor (AskUserQuestion), 2–3 seçenek sun, ör.:
- Videodan iyi bir kare + büyük Newsreader başlık,
- Sadece tipografi (palet zemini + başlık),
- Kare + alt bantta başlık.
Kapak 1080×1920 hazırlanır ama önemli içerik ortadaki **1080×1440 (3:4)** alanda kalır
(profil gridi bunu kırpar). Seçilen karede de filtre yok. Başlık 2–6 kelime, slop yok.
Onaydan sonra `hyperframes snapshot` veya ayrı bir kompozisyonla PNG olarak çıkar.

## 8. Storyboard ve onay (videoyu bitirmeden önce zorunlu)

1. Transkript + plan hazır olunca `STORYBOARD.md` yaz (`/hyperframes` →
   `references/storyboard-format.md` formatı; `format: 1080x1920`). Her sahne için:
   zaman aralığı, söylenen cümle, ekrandaki metin, görsel/ikon/animasyon, geçiş, palet rengi.
2. Kompozisyonu kur, `npx hyperframes check` temiz geçsin.
3. Her sahnenin poster karesini `npx hyperframes snapshot --at ...` ile al, tek bir contact
   sheet'te birleştir (sahne no + zaman + kısa açıklama). Instagram güvenli alanlarını ince
   çizgiyle göster.
4. Kullanıcıya gönder (`SendUserFile` ile PNG + storyboard; istenirse Artifact sayfası) ve
   değiştirmek istediği yerleri sor. Düzeltilen transkript kelimelerini de listele.
5. Revizyonları uygula, gerekiyorsa storyboard'u yenile. **Kullanıcı onaylamadan final render
   ve kapak çıkarma.**
6. Final: `npx hyperframes render` → MP4 + kapak PNG, ikisini de `SendUserFile` ile ilet.

## 8b. Belgeden Reels akışı (kullanıcının varsayılan akışı)

Kullanıcı belge atar (PDF, makale, not, ekran görüntüsü, kod, link) → Claude metin yazar →
kullanıcı o metni **kendi sesiyle** kaydedip atar → Claude videoyu kurar.

1. **Belgeyi oku**, ana fikri ve 2–4 destek noktasını çıkar. Rakamları, adları, yılları
   belgeden doğrula; belgede olmayan iddia ekleme.
2. **Hedef süreyi sor** (ör. 30 / 45 / 60 / 90 sn) ve metni ona göre yaz. Türkçe konuşma hızı
   ≈ 2.3 kelime/sn: 30 sn ≈ 65–75 kelime, 45 sn ≈ 100–110, 60 sn ≈ 130–145, 90 sn ≈ 195–210.
3. **Metni teslim et** (dosya olarak da: `reels/<proje>/SCRIPT.md`), iki ayrı katman:
   - *Okunacak metin*: sadece kullanıcının söyleyeceği cümleler, konuşma dilinde, kısa
     cümleler, ilk 2–3 saniyede net bir giriş cümlesi (soru kalıbı/clickbait değil), sonda
     kısa bir kapanış. §2'deki slop ifadeler yasak. Teknik terimlerin okunuşu belirsizse
     parantezde yaz.
   - *Sahne notları*: her cümlenin yanında hangi görsel/diyagram/ikon geleceği (taslak).
   Tahmini süreyi yaz. Kullanıcı metni onaylayana kadar düzelt.
4. **Kayıt ricası**: sessiz ortamda, telefon ağza ~20 cm, metne sadık, cümleler arası doğal
   duraklama; mp3/m4a/wav, tek dosya. Hata yaparsa cümleyi baştan okuyabilir, Claude keser.
5. **Ses gelince**: transkript al (§5), **onaylı metinle hizala** — altyazı metni whisper'dan
   değil onaylı metinden gelir, whisper sadece zamanlamayı verir; kullanıcının metinden farklı
   okuduğu yerlerde altyazı **söyleneni** yazar (storyboard'da listele). Tekrarlanan/hatalı
   denemeleri ve uzun sessizlikleri kes (ses efekti, filtre veya ses "iyileştirme" ekleme;
   sadece kesme ve gerekirse `normalize-audio` ile seviye eşitleme). Metinden sapma varsa
   storyboard'da göster.
6. Sonra normal akış: palet (§3) → kapak (§7) → storyboard (§8) → onay → render.
7. **Teslim**: bulutta çalışıldığı için MP4 ve kapak PNG `SendUserFile` ile indirme kartı
   olarak gönderilir. Kullanıcının bilgisayarından bir klasör bağlıysa
   (`list_computer_folders`), dosyalar doğrudan oraya da kaydedilir.

## 8c. Teknik notlar (deneyimden)

- Sahne sonundaki kararma için `tl.to(...)` kullan, **`tl.fromTo` değil**: `fromTo` oluşturulduğu
  anda başlangıç değerini (opacity 1) yazar ve önceki giriş animasyonlarının gizli hâlini ezer;
  elemanlar 0. saniyeden görünür.
- Sessiz kayıtlarda seviye: sadece `volume=+NdB` (kırpmadan, tepe ≤ −1.5 dBTP). Limiter/compressor/
  loudnorm dinamik modu kullanma. Ölçüm: `ffmpeg -af ebur128=peak=true`.
- Kesimden sonra transkripti kesilmiş ses üzerinden yeniden al; zamanlamaları elle kaydırma.
- Logolar: `@lobehub/icons-static-svg` (MIT). Kullanıcının istediği resmi logolar: Google
  modelleri (Gemma, MedGemma, Gemini) için **`gemini-color.svg`** (4 renkli yıldız); Qwen için
  `qwen.svg` path'i **`#615CED`** morla boyanmış (`qwen-purple.svg`). Lobe'un mavi `qwen-color` ve
  `gemma-color`'ı kullanma.
- Model adları ekranda **tam** yazılır (ör. `MedGemma 2 26B-A4B`, `Gemma 4 31B`, `Qwen4 35B-A3B`):
  ad kalın, boyut kısmı ince ve `--muted` (`<small>`). Altyazı ise söyleneni yazar.
  İkonlar: `lucide-static` (ISC). İkisi de `npm pack` ile iner; kaynak notunu `assets/*/SOURCE.txt`'e yaz.
- Kapak: bağımsız HTML (`kapak/kapak.html`) + Playwright ekran görüntüsü; fontlar `../assets/fonts/`.
- Storyboard görseli: sahne poster kareleri (`hyperframes snapshot --at`) + Instagram güvenli alanı
  kesikli çizgiyle, tek PNG (`storyboard/storyboard-bolum-N.png`). Onay öncesi `--quality draft`
  taslak render da gönder.

## 10. YouTube (yatay, uzun) istisnası

Kullanıcı yatay YouTube videosu istediğinde (ilk örnek: 8–9 dk, `youtube/<tarih>-<konu>/`):
- 1920×1080, `npx hyperframes init <dir> --resolution landscape ...`. Tek video; içeride her bölüm ayrı sahne kompozisyonu.
- **Altyazı yok.** Whisper yine kullanılır ama yalnızca animasyonları sese oturtmak için.
- Instagram güvenli bandı geçerli değil; yaklaşık %5 kenar boşluğu bırak.
- Metin ~2,2–2,4 kelime/sn: 8–9 dk ≈ 1.150–1.250 kelime. Kayıt bölüm bölüm gelebilir (`yt-01.m4a` …); birleştirip aynı ses kurallarını uygula.
- Kapak yerine 1280×720 thumbnail (her seferinde sor). Teslimde YouTube açıklaması için bölüm zaman damgalarını da ver.
- Diğer bütün kurallar aynen geçerli: Newsreader, filtre yok, AI slop yok, palet sorusu, storyboard + taslak onayı.

## 9. Bitirmeden önce kontrol listesi

- [ ] Tüm metinler Newsreader (lint temiz, fallback serif görünmüyor, Türkçe karakterler doğru)
- [ ] Footage'a hiçbir filtre/treatment/grade uygulanmadı
- [ ] §2 yasak listesinden hiçbir şey yok; metin kullanıcının sözlerinden
- [ ] Altyazı tüm konuşmayı kapsıyor, senkron, güvenli alanda, yüzün üstünde değil
- [ ] Ekranın tamamı kullanıldı: içerik dikeyde ortalı, alt yarı boş değil, hiçbir şey yukarı sıkışmamış
- [ ] Palet log'a yazıldı, önceki 2 videodan farklı
- [ ] Storyboard ve kapak kullanıcı tarafından onaylandı
