# Math Foundations for ML · 2 · Matrisler — storyboard

77,6 sn · Kâğıt & ultramarin · görseller `manim/scenes.py`, yazı katmanı `build.py`. Görsel: `storyboard-video-2.png`.

| # | Sahne | Zaman | İçerik |
|---|---|---|---|
| 1 | Giriş | 0:00–0:04 | “2 · Matrisler · Matrices”; Manim: ızgara ve iki temel ok, ızgara hafifçe yamulur. |
| 2 | Evler = matris | 0:04–0:14 | Önce genel 3×3 tablo (satır, sütun vurgusu); sonra üç ev satır satır kayar: ev 1–3 · metrekare · oda · yaş. |
| 3 | shape | 0:14–0:20 | Sağda 3 satır, altta 3 sütun işareti; “shape = (3, 3)”. |
| 4 | Satır × sütun | 0:20–0:33 | A · B = ?; A'nın satırı, B'nin sütunu, sonuç hücresi çerçevelenir; “satır · sütun = nokta çarpım / dot product”. |
| 5 | Örnek | 0:33–0:40 | 1×3 + 2×1 = 5, sayılar matrislerden kopyalanır. |
| 6 | Sonuç matrisi | 0:40–0:42 | 5 ilk hücreye uçar, çerçeveler gezer: [[5, 4], [1, 2]]. |
| 7 | Boyut kuralı | 0:42–0:50 | Kare ızgaralar: 2×3 · 3×4 = 2×4; içteki 3'ler “eşit” yayıyla bağlanır, dıştaki 2 ve 4 sonuca iner. |
| 8 | Sıra önemli | 0:50–0:56 | AB = [[5, 4], [1, 2]], BA = [[3, 6], [1, 4]]; A · B ≠ B · A. |
| 9 | Dönüşüm | 0:56–1:00 | 3Blue1Brown tarzı: ızgara döner (25°), uzar (1,5×), yamulur; üstte o anki matris. |
| 10 | Birlikte hareket | 1:00–1:03 | Dört siyah ok eklenir, ızgara ters yöne yamulurken hepsi birlikte döner. |
| 11 | Sinir ağı katmanı | 1:03–1:10 | 3 girdi → 2 çıktı; kalınlık = ağırlık; W · x = y: [[1, 0, 2], [0, 3, 1]] · [1, 2, 1] = [3, 7]; bağlardan ışık geçer. |
| 12 | Kod + sırada | 1:10–1:18 | A.shape # (2, 2), A @ B # [[5 4] [1 2]]; “sırada · 3 · Normlar · Norms”. |
