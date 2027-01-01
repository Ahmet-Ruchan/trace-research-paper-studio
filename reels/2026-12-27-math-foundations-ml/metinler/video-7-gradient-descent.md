# Video 7 · Gradient descent · Gradient Descent Updates (163 kelime, ≈ 90 sn)

Math Foundations for Machine Learning · okunacak metin · serinin son videosu

Ana terimlerin İngilizcesi: gradient descent, learning rate, loss.

## Okunacak metin (kayıt için)

1. Geçen videoda gradyanın en dik yokuş yukarı yönü gösterdiğini gördük. Bugün tersine gidiyoruz: gradient descent.
2. Sisli bir dağdasın ve vadiye inmek istiyorsun. Önünü göremiyorsun ama ayağının altındaki eğimi hissediyorsun. Yokuş aşağı küçük bir adım at, sonra tekrar bak.
3. Gradient descent tam olarak bunu yapar. Buradaki yükseklik modelin hatası, yani loss.
4. Formül kısa: yeni w, eşittir w eksi eta çarpı gradyan. w modelin ağırlığı. Eta ise adımın boyu: öğrenme oranı, learning rate.
5. Örnek: hata w kare olsun. w 3'ten başlasın, eta 0,1 olsun.
6. Gradyan 2w, yani 6. Yeni w: 3 eksi 0,6, yani 2,4. Hata 9'dan 5,76'ya indi.
7. Aynı adımı tekrarla: 1,92, sonra 1,54. Dibe yaklaştıkça eğim azalır, adımlar da kendiliğinden küçülür.
8. Learning rate çok küçükse öğrenme çok yavaş ilerler. Çok büyükse dibi atlar, her adımda daha da uzaklaşırsın.
9. Gerçek modellerde bir değil, milyonlarca ağırlık var. Ama kural aynı: hepsi her adımda gradyanın tersine güncellenir.
10. Kodda tek satır: w eksi eşittir eta çarpı gradyan.
11. Vektörlerle başladık, bir modelin nasıl öğrendiğine geldik. Serinin tamamı profilde.

## Ekranda

| # | Ekranda |
|---|---|
| 1 | Seri başlığı, “7 · Gradient descent”; büyük “w − η∇L”. |
| 2 | **Manim (3D):** tepeli, vadili bir yüzey; top yamaçta durur, altındaki eğim oku görünür, küçük bir adım atar. |
| 3 | Yükseklik ekseni “hata · loss” olur; top vadiye doğru iner. |
| 4 | Formül parça parça: w ← w − η · ∇L; altında “ağırlık”, “öğrenme oranı · learning rate”, “gradyan”. |
| 5 | L(w) = w² eğrisi; w = 3'te nokta, η = 0,1. |
| 6 | ∇L = 2w = 6; 3 − 0,1 × 6 = 2,4; nokta eğride kayar; L: 9 → 5,76. |
| 7 | Adımlar sürer: 2,4 → 1,92 → 1,54; adım okları gittikçe kısalır. |
| 8 | İki eğri yan yana: η = 0,01 yavaş iner; η = 1,1 iki yana sıçrayıp uzaklaşır. |
| 9 | **Manim (3D):** iki ağırlıklı hata yüzeyi; kamera döner, inen yol çizilir; altında eş yükselti halkaları. |
| 10 | Kod kartı: `w -= eta * grad  # 3.0 → 2.4`. |
| 11 | Serinin yedi simgesi sırayla: a · b, AB, ‖x‖₂, cos θ, Aᵀ, ∇f, w − η∇L. |

## Kayıt notları

- “eta” = η, “eta” diye okunur. “0,1” = “sıfır virgül bir”, “5,76” = “beş virgül yetmiş altı”.
- “1,92” = “bir virgül doksan iki”, “1,54” = “bir virgül elli dört” (tam değer 1,536).
- 11. maddede duraklayarak oku; serinin kapanışı.
- Mikrofona biraz daha uzak dur: 6. videonun kaydında ses tavana değmişti.
