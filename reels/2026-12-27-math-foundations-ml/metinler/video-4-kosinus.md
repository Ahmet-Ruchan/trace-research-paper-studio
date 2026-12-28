# Video 4 · Kosinüs benzerliği · Cosine Similarity (139 kelime, ≈ 60 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: cosine similarity, embedding.

## Okunacak metin (kayıt için)

1. Nokta çarpımı ve normu gördük. Şimdi ikisini birleştiriyoruz: kosinüs benzerliği, cosine similarity.
2. Soru şu: iki vektör aynı yöne mi bakıyor? Uzunluklarını değil, sadece yönlerini karşılaştırmak istiyoruz.
3. Formül basit: nokta çarpımı, iki normun çarpımına bölersin.
4. Örnek: 3, 4 ile 4, 3. Nokta çarpım 24. İki normun her biri 5, çarpımları 25. Sonuç 24 bölü 25, yani 0,96. Neredeyse aynı yön.
5. Aslında bu sayı, iki vektör arasındaki açının kosinüsü.
6. Aynı yöne bakıyorlarsa 1. Birbirine dik duruyorlarsa 0. Tam ters yöndeyse eksi 1.
7. Uzunluk önemli değil: 3, 4 ile 6, 8 arasındaki benzerlik yine 1. İkisi de aynı yöne bakıyor.
8. Yapay zekâda kelimeler ve cümleler, embedding denen vektörlere dönüşür.
9. Anlamca yakın iki cümlenin vektörleri de birbirine yakın yönlere bakar. Arama sistemleri ve sohbet botları benzer metni bu sayıyla bulur.
10. Kodda: a ile b'nin nokta çarpımını, normlarının çarpımına bölersin. Sırada matris işlemleri var.

## Ekranda

| # | Ekranda |
|---|---|
| 1 | Seri başlığı, “4 · Kosinüs benzerliği · Cosine Similarity”. **Manim:** iki ok aynı noktadan çıkar; aralarındaki açı yayla işaretlenir. |
| 2 | **Manim:** biri kısa biri uzun iki ok; uzunluk soluklaşır, yalnızca yönler (açı) vurgulanır. |
| 3 | Başlık “cosine similarity”. Formül: cos θ = (a · b) / (‖a‖ ‖b‖); pay ve payda ayrı renkte. |
| 4 | **Manim:** düzlemde a = [3, 4], b = [4, 3]; 3×4 + 4×3 = 24; ‖a‖ = ‖b‖ = 5; 24 / 25 = 0,96. |
| 5 | Oklar arasındaki θ açısı yayla gösterilir; “cos θ = 0,96”. |
| 6 | **Manim:** b oku a'nın etrafında döner; altta değer göstergesi canlı akar: aynı yön 1 → dik 0 → ters −1. Birim çember üstünde cos eğrisi izi. |
| 7 | [6, 8] oku [3, 4]'ün üstüne uzanır; uzunluk 10, benzerlik yine 1. |
| 8 | Başlık “yapay zekâda · embedding”. Kelimeler noktalara dönüşür (kedi, köpek, araba, vergi…). |
| 9 | **Manim:** “kedi” ile “köpek” okları dar açı, “kedi” ile “vergi” geniş açı; yanlarında benzerlik değerleri (örnek sayılar). |
| 10 | Kod kartı: `a @ b / (np.linalg.norm(a) * np.linalg.norm(b))  # 0.96`. “sırada · 5 · Matris işlemleri”. |

## Kayıt notları

- “0,96” = “sıfır virgül doksan altı”; “eksi 1” = −1.
- “3, 4 ile 4, 3” gibi sayıları metindeki gibi oku.
- Kod satırını tek tek okumana gerek yok; metindeki cümle yeterli.
