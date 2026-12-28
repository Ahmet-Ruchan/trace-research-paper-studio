# Math Foundations for ML · 3 · Normlar — storyboard

99,9 sn · Kâğıt & ultramarin · görseller `manim/scenes.py`, yazı katmanı `build.py`. Görsel: `storyboard-video-3.png`.

| # | Sahne | Zaman | İçerik |
|---|---|---|---|
| 1 | Giriş | 0:00–0:06 | “3 · Normlar · Norms”; Manim: düzlemde x = [3, 4] oku, yanında “‖x‖ = ?”. |
| 2 | Norm nedir | 0:06–0:12 | ‖x‖ = tek bir sayı; ok ve ızgara sayıları. |
| 3 | L2 · Pisagor | 0:12–0:20 | Kenarlar 3 ve 4 çizilir, dik açı işareti; ‖x‖₂ = √(3² + 4²) = 5, ok boyunca “5”. |
| 4 | L1 · Manhattan | 0:20–0:31 | ‖x‖₁ = |3| + |4| = 7; “Manhattan uzaklığı”; merdiven yol çizilir, çapraz ok soluklaşır, “×”. |
| 5 | L∞ | 0:31–0:35 | L∞: en büyük |3|, |4| = 4; y kenarı (4) vurgulanır. |
| 6 | Birim şekiller | 0:35–0:45 | Normu 1 olan noktalar serpilir; L2 daire, L1 elmas, L∞ kare aynı düzlemde. |
| 7 | L1 cezası | 0:45–0:54 | Regularization: iki ağırlık grubu; L1 tarafında bazıları tam 0 olur. |
| 8 | L2 cezası | 0:54–0:57 | L2 tarafında bütün çubuklar biraz kısalır. |
| 9 | Frobenius | 0:57–1:05 | A = [[1, 2], [2, 4]]; hücreler kareye döner: 1 + 4 + 4 + 16 = 25, ‖A‖F = √25 = 5. |
| 10 | Bağımlı | 1:05–1:24 | u = [1, 2] ve w = [2, 4] aynı doğruda: w = 2 · u, “bağımlı”. |
| 11 | Bağımsız | 1:24–1:34 | u ve v = [3, 1]; bileşimleri bütün düzlemi doldurur: “2 bağımsız yön = 2 yeni bilgi”. |
| 12 | Kod | 1:34–1:40 | np.linalg.norm(x) # 5.0, (x, 1) # 7.0, (x, np.inf) # 4.0; seri başlığı. |
