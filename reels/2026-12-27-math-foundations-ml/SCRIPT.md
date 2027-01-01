# Math Foundations for Machine Learning — Reels serisi

Seri planı (ilk 7 konu, onaylandı):

| Video | Konular |
|---|---|
| 1 · Vektörler | 1 Vector Operations · 5 Vector Element-wise Sum · 6 Dot Product Calculator |
| 2 · Matrisler | 2 Matrix Basics · 3 Matrix Multiplication |
| 3 · Normlar | 4 Vector Norms and Linear Independence · 7 Vector Norms (L1/L2/L-inf) and the Frobenius Norm |

Kalan 18 konu listesi bekleniyor.

## Video 1 · Vektörler · Vectors (183 kelime, ≈ 76 sn)

Yalnızca ana konu başlıklarının İngilizcesi söylenir ve ekranda “Türkçe · English” olarak yazar: vectors, element-wise sum, scalar multiplication, dot product.

| # | Okunacak metin | Ekranda |
|---|---|---|
| 1 | Makine öğrenmesinin dili matematik. Bu seride temelden başlıyoruz. İlk durak: vektörler, vectors. | Seri başlığı “Math Foundations for Machine Learning”, altında “1 · Vektörler · Vectors”. |
| 2 | Vektör, sıralı bir sayı listesi. Bir evi metrekaresi, oda sayısı ve yaşıyla anlatırsan, o ev artık bir vektör: 120, 3, 10. | Ev ikonu; üç özellik sayıya dönüşüp [120, 3, 10] olur. **Manim 3D:** x-y-z eksenleri (metrekare · oda · yaş), ev bu uzayda bir ok/nokta olarak belirir, kamera yavaşça döner. |
| 3 | Geometride ise vektör bir ok: bir yönü ve bir uzunluğu var. | **Manim 2D:** koordinat düzlemi çizilir, [1, 2] oku büyür; açı yayı “yön”, ok boyunca ölçü çizgisi “uzunluk”. |
| 4 | İki vektörü toplamak için aynı sıradaki sayıları toplarsın. Buna eleman bazında toplam, element-wise sum deniyor. 1, 2 artı 3, 1: sonuç 4, 3. Okları uç uca eklemek gibi. | Başlık: “eleman bazında toplam · element-wise sum”. Sütun vektörler [1, 2] + [3, 1] = [4, 3], eşleşen sayılar aynı renkte. **Manim:** b oku a'nın ucuna taşınır, toplam ok çizilir (uç uca). |
| 5 | Bir sayıyla çarpmak, yani scalar multiplication, vektörü uzatır ya da kısaltır. 2 kere 1, 2: sonuç 2, 4. | Başlık: “sayıyla çarpma · scalar multiplication”. **Manim:** ok iki katına uzar, sonra 0,5 ile kısalır, −1 ile ters döner; 2 · [1, 2] = [2, 4]. |
| 6 | Kodda bu tek satır: a artı b. Tek şart, iki vektörün uzunluğu aynı olmalı. | Kod kartı: `a + b  # [4 3]`. Uzunlukları farklı iki vektörde ✗. |
| 7 | Şimdi en önemlisi: nokta çarpım, dot product. Aynı sıradaki sayıları çarpar, sonra hepsini toplarsın. 1 kere 3, artı 2 kere 1: sonuç 5. Sonuç bir vektör değil, tek bir sayı. | Başlık: “nokta çarpım · dot product”. Eşleşen çiftler çarpılır 1·3 + 2·1 → büyük “5”. **Manim:** düzlemde a ve b, b'nin a üzerindeki izdüşümü (projection) gölge gibi düşer. |
| 8 | Bu sayı, iki vektörün ne kadar aynı yöne baktığını söyler. Aynı yöndeyse pozitif, dikse sıfır, zıt yöndeyse negatif. | **Manim:** b oku a'nın etrafında döner, köşede nokta çarpımın değeri canlı değişir: aynı yönde büyük “+”, dikte “0”, zıt yönde “−”. |
| 9 | Bir uygulama sana film önerirken ya da bir dil modeli iki cümlenin ne kadar benzediğine bakarken, arka planda bu hesap çalışıyor. | **Manim 3D:** filmler uzayda noktalar; benzer filmler yakın kümelenir. Bir kullanıcı vektörü ile filmler arasında nokta çarpım → en yüksek puanlı film yanar. |
| 10 | Kodda: n p nokta dot, a, b. Sırada matrisler var. | Kod kartı: `np.dot(a, b)  # 5`. “Sırada · 2 · Matrisler · Matrices”. |

Not: Türkçe kaynaklarda “skaler çarpım” bazen nokta çarpım anlamında kullanılır; karışmasın diye “sayıyla çarpma = scalar multiplication”, “nokta çarpım = dot product” diyoruz.

### Kayıt notları

- Sayıları metindeki gibi oku: “1, 2 artı 3, 1”; köşeli parantezler ekranda görünecek.
- “n p nokta dot” = `np.dot`; istersen “dot fonksiyonu” diyebilirsin.

## Video 2 · Matrisler · Matrices (172 kelime, ≈ 75 sn)

Ana terimlerin İngilizcesi: matrices, shape, matrix multiplication.

| # | Okunacak metin | Ekranda |
|---|---|---|
| 1 | Geçen videoda vektörleri gördük. Şimdi sırada matrisler, matrices. | Seri başlığı, “2 · Matrisler · Matrices”. |
| 2 | Matris, sayıların satırlar ve sütunlar hâlinde dizildiği bir tablo. | **Manim:** sayılar tek tek ızgaraya yerleşir; köşeli parantezler çizilir. |
| 3 | Geçen videodaki evi hatırla. Üç evi alt alta yazarsan, her satır bir ev, her sütun bir özellik olur. | Üç ev vektörü ([120, 3, 10] …) kayarak alt alta dizilir → 3×3 matris. Satır vurgusu “ev”, sütun vurgusu “metrekare · oda · yaş”. |
| 4 | Bir matrisin boyutu, yani shape, satır ve sütun sayısıdır. Bu matris 3'e 3. | “boyut · shape”; kenarlarda “3 satır”, “3 sütun” işaretleri; `(3, 3)`. |
| 5 | Peki iki matris nasıl çarpılır? Buna matris çarpımı, matrix multiplication deniyor. | Başlık: “matris çarpımı · matrix multiplication”. A ve B yan yana. |
| 6 | Birinci matrisin her satırını, ikincinin her sütunuyla nokta çarpım yaparsın. Yani geçen videodaki hesap burada da çalışıyor. | **Manim:** A'nın satırı ve B'nin sütunu aynı anda vurgulanır, ok sonuç matrisindeki hücreyi gösterir; köşede küçük “a · b” hatırlatması. |
| 7 | Örnek: 1, 2 satırı ile 3, 1 sütunu. 1 kere 3, artı 2 kere 1: sonuç 5. Bu, sonucun ilk hücresi. | A = [[1, 2], [0, 1]], B = [[3, 0], [1, 2]]. 1×3 + 2×1 = 5 → sonuç matrisinin sol üst hücresi dolar; kalan hücreler hızla dolar: [[5, 4], [1, 2]]. |
| 8 | Tek şart: birinci matrisin sütun sayısı, ikincinin satır sayısına eşit olmalı. 2'ye 3 ile 3'e 4 çarpılır, sonuç 2'ye 4 olur. | (2 × 3) · (3 × 4) = (2 × 4); içteki iki “3” aynı renkte birleşir, dıştaki 2 ve 4 sonuca iner. |
| 9 | Ve sıra önemli: A çarpı B, çoğu zaman B çarpı A'ya eşit değildir. | A·B = [[5, 4], [1, 2]] ve B·A = [[3, 6], [1, 4]] yan yana; arada “≠”. |
| 10 | Geometride ise bir matris düzlemi dönüştürür: döndürür, uzatır ya da yamultur. Bütün vektörler birlikte hareket eder. | **Manim (3Blue1Brown tarzı):** ızgara ve iki temel ok; ızgara önce döner, sonra uzar, sonra yamulur (shear). Üstte o anki 2×2 matris. |
| 11 | Bir sinir ağının her katmanı, girdiyi bir ağırlık matrisiyle çarpar. Yapay zekâdaki hesapların büyük kısmı bu çarpım. | **Manim:** soldan girdi vektörü x, ortada W matrisi, sağda çıktı; nöron katmanı çizimi (düğümler + bağlar), “W · x”. |
| 12 | Kodda: A, at işareti, B. Sırada normlar var. | Kod kartı: `A @ B  # [[5 4] [1 2]]`. “Sırada · 3 · Normlar · Norms”. |

### Kayıt notları

- Sayıları metindeki gibi oku: “1, 2 satırı ile 3, 1 sütunu”; “2'ye 3”, “3'e 4”.
- “A, at işareti, B” = `A @ B` (NumPy'da matris çarpımı). İstersen “A et B” de diyebilirsin.
- “yamultur” = shear; ekranda ızgaranın eğildiği an.

## Video 3 · Normlar · Norms (192 kelime, ≈ 83 sn)

| # | Okunacak metin | Ekranda |
|---|---|---|
| 1 | Vektörleri ve matrisleri gördük. Şimdi soru şu: bir vektör ne kadar büyük? Cevap: norm. | Seri başlığı, “3 · Normlar · Norms”; ‖x‖ sembolü büyük. |
| 2 | Norm, bir vektörün büyüklüğünü tek bir sayıyla ölçer. Ama ölçmenin birden fazla yolu var. | **Manim:** düzlemde x = [3, 4] oku; yanında “‖x‖ = ?”. |
| 3 | En bilineni L2 norm. Pisagor'u hatırla: 3, 4 vektörünün uzunluğu, karelerin toplamının karekökü. Yani 5. | Başlık “L2 norm”. **Manim:** 3 ve 4 kenarlı dik üçgen çizilir; √(3² + 4²) = 5; ok boyunca “5”. |
| 4 | L1 norm ise mutlak değerleri toplar: 3 artı 4, yani 7. Şehirde bloklar arasında yürümek gibi; çapraz gidemezsin. | Başlık “L1 norm”. **Manim:** ızgara üstünde merdiven yol (sağa 3, yukarı 4) yanar; |3| + |4| = 7. |
| 5 | L sonsuz norm ise en büyük mutlak değeri alır. Burada 4. | Başlık “L∞ norm”. [3, 4] içinde 4 vurgulanır; max(|3|, |4|) = 4. |
| 6 | Üçünü yan yana görmek için, normu 1 olan bütün noktaları çiz: L2 bir daire, L1 bir elmas, L sonsuz bir kare. | **Manim:** aynı düzlemde birim daire, elmas ve kare sırayla çizilir, her biri kendi renginde ve etiketiyle. |
| 7 | Makine öğrenmesinde bu fark önemli. Buna düzenlileştirme, regularization deniyor: L1 bazı ağırlıkları tam sıfıra iter, L2 ise hepsini biraz küçültür. | Başlık “düzenlileştirme · regularization”. Ağırlık çubukları: L1 tarafında bazıları sıfıra iner, L2 tarafında hepsi biraz kısalır. |
| 8 | Matrisler için de bir norm var: Frobenius norm. Bütün elemanların karelerini toplar, karekökünü alırsın. | Başlık “Frobenius norm”. Matris [[1, 2], [2, 4]]; hücreler tek tek kareye döner: 1 + 4 + 4 + 16 = 25 → √25 = 5. |
| 9 | Son kavram: doğrusal bağımsızlık, linear independence. Bir vektör, diğerlerinin katı ya da toplamı olarak yazılamıyorsa, bu vektörler bağımsızdır. | Başlık “doğrusal bağımsızlık · linear independence”. |
| 10 | 1, 2 ile 2, 4'e bak: ikincisi birincinin tam iki katı. Aynı doğru üzerindeler, yani bağımlılar. 1, 2 ile 3, 1 ise bütün düzleme ulaşabilir. | **Manim:** [1, 2] ve [2, 4] aynı doğruda, doğru boyunca ince şerit → “bağımlı”. Sonra [1, 2] ve [3, 1]; bileşimleri bütün ızgarayı renklendirir → “bağımsız”. |
| 11 | Bağımsız vektörler, verinin kaç farklı yönde gerçekten yeni bilgi taşıdığını söyler. | İki bağımsız ok, “2 yön = 2 yeni bilgi”. |
| 12 | Kodda: n p nokta linalg nokta norm. Sıradaki konuda görüşmek üzere. | Kod kartı: `np.linalg.norm(x)  # 5.0`, `np.linalg.norm(x, 1)  # 7.0`, `np.linalg.norm(x, np.inf)  # 4.0`. Seri başlığı. |

### Kayıt notları

- “L sonsuz” = L∞ (max norm); “L2”yi “el iki” diye oku.
- “n p nokta linalg nokta norm” = `np.linalg.norm`; “linalg”ı “lin alg” diye okuyabilirsin.
- Sayıları metindeki gibi oku: “3, 4 vektörü”, “1, 2 ile 2, 4”.


## Video 4 · Kosinüs benzerliği · Cosine Similarity (139 kelime, ≈ 60 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: cosine similarity, embedding.

### Okunacak metin (kayıt için)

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

### Ekranda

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

### Kayıt notları

- “0,96” = “sıfır virgül doksan altı”; “eksi 1” = −1.
- “3, 4 ile 4, 3” gibi sayıları metindeki gibi oku.
- Kod satırını tek tek okumana gerek yok; metindeki cümle yeterli.


## Video 5 · Matris işlemleri · Matrix Operations (169 kelime, ≈ 87 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: transpose, scalar multiplication, matrix-vector product.

### Okunacak metin (kayıt için)

1. Matrisleri ve matris çarpımını gördük. Bugün matrislerle yapılan üç temel işlem var.
2. Birincisi devrik matris, transpose. Satırlar sütun olur, sütunlar satır. 2'ye 3'lük bir matris, 3'e 2 olur.
3. Köşegeni bir ayna gibi düşün: her sayı aynanın karşı tarafına geçer.
4. İkincisi skalerle çarpma, scalar multiplication. Matrisin her elemanı aynı sayıyla çarpılır. 2 ile çarparsan, bütün sayılar iki katına çıkar.
5. Geometride bu, düzlemi her yöne aynı oranda büyütmek demek.
6. Üçüncüsü matris çarpı vektör, matrix-vector product. Matrisin her satırı, vektörle nokta çarpım yapar. Sonuç yeni bir vektör.
7. Örnek: satırları 2, 1 ve 0, 1 olan bir matris ve 1, 2 vektörü. İlk satır: 2 artı 2, yani 4. İkinci satır: 0 artı 2, yani 2. Sonuç 4, 2.
8. Yani matris, vektörü alıp başka bir yere taşır. Matrisler videosundaki dönüşüm tam olarak buydu.
9. Matris çarpı matris de aslında bunun tekrarı: ikinci matrisin her sütunu, ayrı bir vektör gibi çarpılır.
10. Kodda: A nokta T ile devrik, 2 çarpı A ile skaler çarpım, A @ x ile matris çarpı vektör. Sırada türev ve gradyan var.

### Ekranda

| # | Ekranda |
|---|---|
| 1 | Seri başlığı, “5 · Matris işlemleri · Matrix Operations”; üç işlemin küçük simgesi (Aᵀ, 2A, Ax). |
| 2 | Başlık “devrik · transpose”. **Manim:** A = [[1, 2, 3], [4, 5, 6]]; satırlar dönerek sütun olur → Aᵀ = [[1, 4], [2, 5], [3, 6]]; “2 × 3 → 3 × 2”. |
| 3 | Köşegen kesikli çizgiyle çizilir; sayılar köşegen etrafında ayna gibi yer değiştirir. |
| 4 | Başlık “scalar multiplication”. **Manim:** 2 · [[2, 1], [0, 1]]; her hücre tek tek ikiye katlanır → [[4, 2], [0, 2]]. |
| 5 | **Manim:** ızgara ve iki temel ok her yöne 2 kat büyür. |
| 6 | Başlık “matrix-vector product”. **Manim:** matrisin satırı ile vektör yan yana çerçevelenir (Video 2'deki satır · sütun dili). |
| 7 | [[2, 1], [0, 1]] · [1, 2]: 2×1 + 1×2 = 4, 0×1 + 1×2 = 2 → [4, 2]; sayılar sonuç vektörüne uçar. |
| 8 | **Manim:** düzlemde [1, 2] oku, ızgarayla birlikte dönüşerek [4, 2]'ye gider. |
| 9 | B'nin sütunları tek tek vektör gibi ayrılır, her biri A ile çarpılır, sonuçlar yan yana dizilip AB olur. |
| 10 | Kod kartı: `A.T`, `2 * A`, `A @ x  # [4 2]`. “sırada · 6 · Türev ve gradyan”. |

### Kayıt notları

- “A nokta T” = `A.T`; “A @ x”i “A at x” ya da “A çarpı x” diye okuyabilirsin.
- Sayıları metindeki gibi oku: “2, 1 ve 0, 1”, “1, 2 vektörü”, “sonuç 4, 2”.
- “2'ye 3'lük” = 2 × 3.


## Video 6 · Türev ve gradyan · Derivatives and Gradients (165 kelime, ≈ 85 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: derivative, gradient (ve sonda gradient descent).

### Okunacak metin (kayıt için)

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

### Ekranda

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

### Kayıt notları

- “f x eşittir x kare” = f(x) = x²; “2x” = “iki x”.
- “1, 2 noktasında gradyan 2, 4” gibi sayıları metindeki gibi oku.
- “gradyan” Türkçe söyleniş; İngilizcesini bir kez “gradient” diye söylemen yeterli.


## Video 7 · Gradient descent · Gradient Descent Updates (163 kelime, ≈ 90 sn)

Math Foundations for Machine Learning · okunacak metin · serinin son videosu

Ana terimlerin İngilizcesi: gradient descent, learning rate, loss.

### Okunacak metin (kayıt için)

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

### Ekranda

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

### Kayıt notları

- “eta” = η, “eta” diye okunur. “0,1” = “sıfır virgül bir”, “5,76” = “beş virgül yetmiş altı”.
- “1,92” = “bir virgül doksan iki”, “1,54” = “bir virgül elli dört” (tam değer 1,536).
- 11. maddede duraklayarak oku; serinin kapanışı.
- Mikrofona biraz daha uzak dur: 6. videonun kaydında ses tavana değmişti.
