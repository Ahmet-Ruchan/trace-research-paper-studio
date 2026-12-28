# Math Foundations for ML · 1 · Vektörler — storyboard

81,6 sn · 1080×1920 · Kâğıt & ultramarin · görseller Manim (`manim/scenes.py`), yazı katmanı `build.py` → `index.html`. Görsel: `storyboard-video-1.png`.

| # | Sahne | Zaman | İçerik |
|---|---|---|---|
| 1 | Giriş | 0:00–0:05 | Seri başlığı, “1 · Vektörler · Vectors”; Manim: ızgara çizilir, [4, 2] oku büyür. |
| 2 | Sıralı liste | 0:05–0:14 | Üç kutu: metrekare · oda · yaş → 120 · 3 · 10. Manim 3D: x-y-z eksenleri, ev uzayda [120, 3, 10] oku; kamera yavaş döner. |
| 3 | Vektör = ok | 0:14–0:18 | Koordinat düzlemi, a = [1, 2]; açı yayı “yön”, ölçü çizgisi “uzunluk”. |
| 4 | element-wise sum | 0:18–0:31 | [1, 2] + [3, 1] = [4, 3]; satırlar sırayla vurgulanır, b oku a'nın ucuna taşınır, toplam ok çizilir. |
| 5 | scalar multiplication | 0:31–0:39 | a önce 2 katına uzar, 0,5 ile kısalır, yine 2 kat: 2 · [1, 2] = [2, 4]; soluk iz eski oku gösterir. |
| 6 | Kod: a + b | 0:39–0:46 | NumPy kartı: a + b # [4 3]; ikinci kart: uzunluk 3 olan c ile ValueError, “2 ≠ 3”. |
| 7 | dot product | 0:46–0:52 | [1, 2] · [3, 1]; aynı sıradaki çiftler vurgulanır: 1×3 + 2×1 = 5. |
| 8 | Tek bir sayı | 0:52–0:59 | Diğerleri soluklaşır, büyük “5”: vektör değil · tek bir sayı. |
| 9 | Aynı yön | 0:59–1:04 | b oku a'nın etrafında döner, a · b değeri canlı değişir: aynı yön pozitif, dik sıfır… |
| 10 | Zıt yön | 1:04–1:06 | …zıt yön negatif (−4,8). |
| 11 | Nerede kullanılıyor? | 1:06–1:14 | “film önerisi” ve “cümle benzerliği” etiketleri; Manim 3D: noktalar uzayda, “sen” vektörüne en yakınlar yanar; a · b. |
| 12 | Kod: np.dot + sırada | 1:14–1:22 | np.dot(a, b) # 5; “sırada · 2 · Matrisler · Matrices”. |
