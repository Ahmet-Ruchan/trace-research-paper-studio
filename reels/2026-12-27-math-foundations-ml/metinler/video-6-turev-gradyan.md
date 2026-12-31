# Video 6 · Türev ve gradyan · Derivatives and Gradients (165 kelime, ≈ 85 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: derivative, gradient (ve sonda gradient descent).

## Okunacak metin (kayıt için)

1. Vektörleri ve matrisleri bitirdik. Şimdi öğrenmenin matematiğine geçiyoruz: türev, derivative.
2. Türev, bir şeyin ne kadar hızlı değiştiğini söyler. Grafikte bu, eğrinin o noktadaki eğimi.
3. Eğriye o noktada değen çizgiye teğet denir. Türev, teğetin eğimidir.
4. Örnek: f x eşittir x kare. Türevi 2x. x 3'teyken türev 6. Yani x biraz artarsa, f yaklaşık 6 katı kadar artar.
5. Eğim pozitifse eğri yükseliyor, negatifse alçalıyor. Sıfırsa düz: orası bir dip ya da tepe noktası.
6. Peki birden fazla değişken varsa? Mesela f hem x'e hem y'ye bağlıysa.
7. O zaman her değişken için ayrı türev alırız. Bunları bir vektörde toplarsak gradyan, gradient elde ederiz.
8. Örnek: f eşittir x kare artı y kare. Gradyan 2x, 2y. 1, 2 noktasında gradyan 2, 4.
9. Gradyan, yüzeyde en dik yokuş yukarı yönü gösterir. Uzunluğu da yokuşun ne kadar dik olduğunu söyler.
10. Makine öğrenmesinde hatayı küçültmek istiyoruz. O yüzden gradyanın tersine gideriz: yokuş aşağı.
11. Kodda: küçük bir h kadar ilerle, farkı h'ye böl; türevi yaklaşık bulursun. Sırada bunu adım adım yapan yöntem var: gradient descent.

## Ekranda

| # | Ekranda |
|---|---|
| 1 | Seri başlığı, “6 · Türev ve gradyan · Derivatives and Gradients”; büyük “∇f”. |
| 2 | Başlık “türev · derivative”. **Manim:** f(x) = x² eğrisi; üstünde bir nokta kayar. |
| 3 | Noktada teğet çizgisi; nokta kaydıkça teğet döner. “eğim = türev”. |
| 4 | x = 3'te nokta durur; f′(x) = 2x, f′(3) = 6; teğetin altında “1 sağa → 6 yukarı” basamağı. |
| 5 | Nokta eğri boyunca gezer: sağda eğim +, solda −, dipte 0 (teğet yatay). Eğim değeri canlı akar. |
| 6 | **Manim (3D):** f(x, y) yüzeyi belirir; x ve y eksenleri. |
| 7 | Başlık “gradyan · gradient”. ∂f/∂x ve ∂f/∂y yan yana, bir vektörde toplanır: ∇f = [∂f/∂x, ∂f/∂y]. |
| 8 | f = x² + y² kâsesi; ∇f = [2x, 2y]; (1, 2) noktasında ok: ∇f = [2, 4]. |
| 9 | Kâsenin tabanında eş yükselti halkaları; her noktada gradyan okları halkalara dik, dışarı doğru; dik yerde uzun. |
| 10 | Ok ters çevrilir (−∇f), yokuş aşağı, dibe doğru; “hatayı küçült”. |
| 11 | Kod kartı: `(f(x + h) - f(x)) / h  # ≈ 6.0`. “sırada · 7 · Gradient descent”. |

## Kayıt notları

- “f x eşittir x kare” = f(x) = x²; “2x” = “iki x”.
- “1, 2 noktasında gradyan 2, 4” gibi sayıları metindeki gibi oku.
- “gradyan” Türkçe söyleniş; İngilizcesini bir kez “gradient” diye söylemen yeterli.
