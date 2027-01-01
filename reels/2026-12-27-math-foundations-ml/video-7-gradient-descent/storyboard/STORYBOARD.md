# Math Foundations for ML · 7 · Gradient descent — storyboard

94,3 sn · Kâğıt & ultramarin · 3D `three/scene.html`, yazı katmanı `build.py`. Görsel: `storyboard-video-7.png`.

| # | Sahne | Zaman | İçerik |
|---|---|---|---|
| 1 | Giriş | 0:00–0:07 | “7 · Gradient descent · Bir model nasıl öğrenir?”; yokuş yukarı ok tersine döner. |
| 2 | Sisli dağ | 0:07–0:10 | 3D dağ ve vadi; dipte bayrak. “Önünü göremiyorsun” denince sis iner. |
| 3 | Ayağının altındaki eğim | 0:10–0:13 | Kamera yaklaşır; figürün altında eğim diski ve yokuş aşağı ok. |
| 4 | Küçük adımlar | 0:13–0:18 | Adım at, tekrar bak; sisin içinde iz bırakarak iner (adımlar gerçek gradyandan hesaplandı). |
| 5 | Yükseklik = loss | 0:18–0:21 | Sis kalkar; yükseklik ekseni “hata · loss”, figürün seviyesi işaretli. |
| 6 | Formül ve learning rate | 0:21–0:34 | yeni w = w − η · ∇L parça parça; η okun boyunu değiştirir. |
| 7 | Örnek: gradyan | 0:34–0:45 | L = w², w = 3, η = 0,1; ∇L = 2w = 6. |
| 8 | Örnek: bir adım | 0:45–0:54 | 3 − 0,1 × 6 = 2,4; hata 9 → 5,76. |
| 9 | Tekrarla | 0:54–1:04 | 2,4 → 1,92 → 1,54; oklar kendiliğinden kısalır. |
| 10 | Çok küçük / çok büyük η | 1:04–1:12 | η = 0,01 neredeyse yerinde sayar; η = 1,1 dibi atlayıp uzaklaşır. |
| 11 | Milyonlarca ağırlık | 1:12–1:20 | Tek ağırlıktan nokta bulutuna; her adımda hepsi birlikte güncellenir. |
| 12 | Kod + kapanış | 1:20–1:34 | w -= eta * grad; yedi sembol vadiye inen yolda. “Ve devam edeceğiz.” |
