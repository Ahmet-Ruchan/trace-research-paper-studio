# Video 3 · Normlar · Norms (192 kelime, ≈ 83 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: norms, L2 / L1 / L∞ norm, regularization, Frobenius norm, linear independence.

## Okunacak metin (kayıt için)

1. Vektörleri ve matrisleri gördük. Şimdi soru şu: bir vektör ne kadar büyük? Cevap: norm.
2. Norm, bir vektörün büyüklüğünü tek bir sayıyla ölçer. Ama ölçmenin birden fazla yolu var.
3. En bilineni L2 norm. Pisagor'u hatırla: 3, 4 vektörünün uzunluğu, karelerin toplamının karekökü. Yani 5.
4. L1 norm ise mutlak değerleri toplar: 3 artı 4, yani 7. Şehirde bloklar arasında yürümek gibi; çapraz gidemezsin.
5. L sonsuz norm ise en büyük mutlak değeri alır. Burada 4.
6. Üçünü yan yana görmek için, normu 1 olan bütün noktaları çiz: L2 bir daire, L1 bir elmas, L sonsuz bir kare.
7. Makine öğrenmesinde bu fark önemli. Buna düzenlileştirme, regularization deniyor: L1 bazı ağırlıkları tam sıfıra iter, L2 ise hepsini biraz küçültür.
8. Matrisler için de bir norm var: Frobenius norm. Bütün elemanların karelerini toplar, karekökünü alırsın.
9. Son kavram: doğrusal bağımsızlık, linear independence. Bir vektör, diğerlerinin katı ya da toplamı olarak yazılamıyorsa, bu vektörler bağımsızdır.
10. 1, 2 ile 2, 4'e bak: ikincisi birincinin tam iki katı. Aynı doğru üzerindeler, yani bağımlılar. 1, 2 ile 3, 1 ise bütün düzleme ulaşabilir.
11. Bağımsız vektörler, verinin kaç farklı yönde gerçekten yeni bilgi taşıdığını söyler.
12. Kodda: n p nokta linalg nokta norm. Sıradaki konuda görüşmek üzere.

## Ekranda

| # | Ekranda |
|---|---|
| 1 | Seri başlığı, “3 · Normlar · Norms”; ‖x‖ sembolü büyük. |
| 2 | **Manim:** düzlemde x = [3, 4] oku; yanında “‖x‖ = ?”. |
| 3 | Başlık “L2 norm”. **Manim:** 3 ve 4 kenarlı dik üçgen çizilir; √(3² + 4²) = 5; ok boyunca “5”. |
| 4 | Başlık “L1 norm”. **Manim:** ızgara üstünde merdiven yol (sağa 3, yukarı 4) yanar; |3| + |4| = 7. |
| 5 | Başlık “L∞ norm”. [3, 4] içinde 4 vurgulanır; max(|3|, |4|) = 4. |
| 6 | **Manim:** aynı düzlemde birim daire, elmas ve kare sırayla çizilir, her biri kendi renginde ve etiketiyle. |
| 7 | Başlık “düzenlileştirme · regularization”. Ağırlık çubukları: L1 tarafında bazıları sıfıra iner, L2 tarafında hepsi biraz kısalır. |
| 8 | Başlık “Frobenius norm”. Matris [[1, 2], [2, 4]]; hücreler tek tek kareye döner: 1 + 4 + 4 + 16 = 25 → √25 = 5. |
| 9 | Başlık “doğrusal bağımsızlık · linear independence”. |
| 10 | **Manim:** [1, 2] ve [2, 4] aynı doğruda, doğru boyunca ince şerit → “bağımlı”. Sonra [1, 2] ve [3, 1]; bileşimleri bütün ızgarayı renklendirir → “bağımsız”. |
| 11 | İki bağımsız ok, “2 yön = 2 yeni bilgi”. |
| 12 | Kod kartı: `np.linalg.norm(x)  # 5.0`, `np.linalg.norm(x, 1)  # 7.0`, `np.linalg.norm(x, np.inf)  # 4.0`. Seri başlığı. |

## Kayıt notları

- “L sonsuz” = L∞ (max norm); “L2”yi “el iki” diye oku.
- “n p nokta linalg nokta norm” = `np.linalg.norm`; “linalg”ı “lin alg” diye okuyabilirsin.
- Sayıları metindeki gibi oku: “3, 4 vektörü”, “1, 2 ile 2, 4”.
