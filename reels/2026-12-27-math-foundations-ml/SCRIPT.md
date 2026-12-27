# Math Foundations for Machine Learning — Reels serisi

Seri planı (ilk 7 konu, onaylandı):

| Video | Konular |
|---|---|
| 1 · Vektörler | 1 Vector Operations · 5 Vector Element-wise Sum · 6 Dot Product Calculator |
| 2 · Matrisler | 2 Matrix Basics · 3 Matrix Multiplication |
| 3 · Normlar | 4 Vector Norms and Linear Independence · 7 Vector Norms (L1/L2/L-inf) and the Frobenius Norm |

Kalan 18 konu listesi bekleniyor.

## Video 1 · Vektörler · Vectors (201 kelime, ≈ 84 sn)

Terimler hem Türkçe hem İngilizce söylenir ve ekranda “Türkçe · English” olarak birlikte yazar.

| # | Okunacak metin | Ekranda |
|---|---|---|
| 1 | Makine öğrenmesinin, yani machine learning'in dili matematik. Bu seride temelden başlıyoruz. İlk durak: vektörler, vectors. | Seri başlığı “Math Foundations for Machine Learning”, altında “1 · Vektörler · Vectors”. |
| 2 | Vektör, sıralı bir sayı listesi. Bir evi metrekaresi, oda sayısı ve yaşıyla anlatırsan, o ev artık bir vektör: 120, 3, 10. | Ev ikonu; üç özellik etiketi tek tek sayıya dönüşüp [120, 3, 10] olur. Etiket: “özellik · feature”. |
| 3 | Geometride ise vektör bir ok: bir yönü, direction, ve bir uzunluğu, magnitude, var. | Düzlemde ok çizilir; “yön · direction”, “uzunluk · magnitude” etiketleri. |
| 4 | İki vektörü toplamak için aynı sıradaki sayıları toplarsın. Buna eleman bazında toplam, element-wise sum deniyor. 1, 2 artı 3, 1: sonuç 4, 3. Okları uç uca eklemek gibi. | Başlık: “eleman bazında toplam · element-wise sum”. [1, 2] + [3, 1] = [4, 3]; eşleşen sayılar aynı renkte; oklar uç uca. |
| 5 | Bir sayıyla çarpmak, yani scalar multiplication, vektörü uzatır ya da kısaltır. 2 kere 1, 2: sonuç 2, 4. | Başlık: “sayıyla çarpma · scalar multiplication”. Ok iki katına uzar; 2 · [1, 2] = [2, 4]. |
| 6 | Kodda bu tek satır: a artı b. Tek şart, iki vektörün boyutu, dimension, aynı olmalı. | Kod kartı: `a + b  # [4 3]`. “boyut · dimension”; boyutları farklı iki vektörde ✗. |
| 7 | Şimdi en önemlisi: nokta çarpım, dot product. Aynı sıradaki sayıları çarpar, sonra hepsini toplarsın. 1 kere 3, artı 2 kere 1: sonuç 5. Sonuç bir vektör değil, tek bir sayı, yani bir skaler. | Başlık: “nokta çarpım · dot product”. 1·3 + 2·1 → büyük “5”; “tek bir sayı · scalar”. |
| 8 | Bu sayı, iki vektörün ne kadar aynı yöne baktığını söyler. Aynı yöndeyse pozitif, dikse, yani orthogonal ise sıfır, zıt yöndeyse negatif. | Üç ok çifti: aynı yön “+”, dik “0 · orthogonal”, zıt “−”. |
| 9 | Bir öneri sistemi, recommendation system, sana film önerirken ya da bir dil modeli, language model, iki cümlenin ne kadar benzediğine bakarken, arka planda bu hesap çalışıyor. | Film ve sohbet ikonları; “öneri sistemi · recommendation system”, “dil modeli · language model”; vektörler → “benzerlik · similarity” puanı. |
| 10 | Kodda: n p nokta dot, a, b. Sırada matrisler, matrices var. | Kod kartı: `np.dot(a, b)  # 5`. “Sırada · 2 · Matrisler · Matrices”. |

### Terimler

| Türkçe | English |
|---|---|
| vektör | vector |
| özellik | feature |
| yön | direction |
| uzunluk | magnitude |
| eleman bazında toplam | element-wise sum |
| sayıyla çarpma | scalar multiplication |
| boyut | dimension |
| nokta çarpım | dot product |
| skaler (tek sayı) | scalar |
| dik | orthogonal |
| öneri sistemi | recommendation system |
| dil modeli | language model |
| benzerlik | similarity |
| matris | matrix / matrices |

Not: Türkçe kaynaklarda “skaler çarpım” bazen nokta çarpım (dot product) anlamında kullanılır. Karışmasın diye metinde “sayıyla çarpma = scalar multiplication” ve “nokta çarpım = dot product” diyoruz.

### Kayıt notları

- Sayıları metindeki gibi oku: “1, 2 artı 3, 1”; köşeli parantezler ekranda görünecek.
- İngilizce terimleri kendi doğal telaffuzunla söyle.
- “n p nokta dot” = `np.dot`; istersen “dot fonksiyonu” diyebilirsin.
