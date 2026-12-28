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
