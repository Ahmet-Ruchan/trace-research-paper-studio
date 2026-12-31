# Math Foundations for ML · 4 · Kosinüs benzerliği — storyboard

73,7 sn · Kâğıt & ultramarin · görseller `manim/scenes.py`, yazı katmanı `build.py`. Görsel: `storyboard-video-4.png`.

| # | Sahne | Zaman | İçerik |
|---|---|---|---|
| 1 | Giriş | 0:00–0:08 | “4 · Kosinüs benzerliği · Cosine Similarity”; Manim: iki ok, aralarında θ yayı. |
| 2 | Yön mü, uzunluk mu | 0:08–0:15 | Kısa ve uzun iki ok aynı boya getirilir; geriye yalnızca aradaki açı θ kalır. |
| 3 | Formül | 0:15–0:20 | cos θ = (a · b) / (‖a‖ ‖b‖); üstte “nokta çarpım”, altta “normların çarpımı”. |
| 4 | Örnek: pay | 0:20–0:24 | a = [3, 4], b = [4, 3]; a · b = 3×4 + 4×3 = 24 (sonra ‖a‖ ‖b‖ = 5 × 5 = 25). |
| 5 | Örnek: sonuç | 0:28–0:37 | cos θ = 24/25 = 0,96; θ yayı ve “θ ≈ 16°”. |
| 6 | Aynı yön: 1 | 0:37–0:39 | Birim çemberde b oku a'nın üstüne döner; canlı değer cos θ = 1,00; gösterge “1 · aynı”. |
| 7 | Dik: 0 | 0:39–0:42 | b 90°'ye döner, dik açı işareti; cos θ = 0,00. |
| 8 | Ters: −1 | 0:42–0:44 | b tam ters yöne döner; cos θ = −1,00. |
| 9 | Uzunluk önemli değil | 0:44–0:51 | a = [3, 4] ve c = [6, 8] aynı doğruda; 50/50 = 1; “aynı yön”. |
| 10 | Embedding | 0:51–0:59 | kedi, köpek, araba, vergi okları (temsilî çizim): kedi–köpek 0,98, kedi–vergi 0,39 (çizimdeki açıların kosinüsü). |
| 11 | Arama | 0:59–1:04 | “sorgu” oku eklenir; en yakın yöndeki kedi ve köpek öne çıkar. |
| 12 | Kod + sırada | 1:04–1:14 | a @ b / (n(a) * n(b))  # 0.96; “sırada · 5 · Matris işlemleri · Matrix Operations”. |
