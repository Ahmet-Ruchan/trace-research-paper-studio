# Video 2 · Matrisler · Matrices (172 kelime, ≈ 75 sn)

Math Foundations for Machine Learning · okunacak metin

## Okunacak metin (kayıt için)

1. Geçen videoda vektörleri gördük. Şimdi sırada matrisler, matrices.
2. Matris, sayıların satırlar ve sütunlar hâlinde dizildiği bir tablo.
3. Geçen videodaki evi hatırla. Üç evi alt alta yazarsan, her satır bir ev, her sütun bir özellik olur.
4. Bir matrisin boyutu, yani shape, satır ve sütun sayısıdır. Bu matris 3'e 3.
5. Peki iki matris nasıl çarpılır? Buna matris çarpımı, matrix multiplication deniyor.
6. Birinci matrisin her satırını, ikincinin her sütunuyla nokta çarpım yaparsın. Yani geçen videodaki hesap burada da çalışıyor.
7. Örnek: 1, 2 satırı ile 3, 1 sütunu. 1 kere 3, artı 2 kere 1: sonuç 5. Bu, sonucun ilk hücresi.
8. Tek şart: birinci matrisin sütun sayısı, ikincinin satır sayısına eşit olmalı. 2'ye 3 ile 3'e 4 çarpılır, sonuç 2'ye 4 olur.
9. Ve sıra önemli: A çarpı B, çoğu zaman B çarpı A'ya eşit değildir.
10. Geometride ise bir matris düzlemi dönüştürür: döndürür, uzatır ya da yamultur. Bütün vektörler birlikte hareket eder.
11. Bir sinir ağının her katmanı, girdiyi bir ağırlık matrisiyle çarpar. Yapay zekâdaki hesapların büyük kısmı bu çarpım.
12. Kodda: A, at işareti, B. Sırada normlar var.

## Ekranda

| # | Ekranda |
|---|---|
| 1 | Seri başlığı, “2 · Matrisler · Matrices”. |
| 2 | **Manim:** sayılar tek tek ızgaraya yerleşir; köşeli parantezler çizilir. |
| 3 | Üç ev vektörü ([120, 3, 10] …) kayarak alt alta dizilir → 3×3 matris. Satır vurgusu “ev”, sütun vurgusu “metrekare · oda · yaş”. |
| 4 | “boyut · shape”; kenarlarda “3 satır”, “3 sütun” işaretleri; `(3, 3)`. |
| 5 | Başlık: “matris çarpımı · matrix multiplication”. A ve B yan yana. |
| 6 | **Manim:** A'nın satırı ve B'nin sütunu aynı anda vurgulanır, ok sonuç matrisindeki hücreyi gösterir; köşede küçük “a · b” hatırlatması. |
| 7 | A = [[1, 2], [0, 1]], B = [[3, 0], [1, 2]]. 1×3 + 2×1 = 5 → sonuç matrisinin sol üst hücresi dolar; kalan hücreler hızla dolar: [[5, 4], [1, 2]]. |
| 8 | (2 × 3) · (3 × 4) = (2 × 4); içteki iki “3” aynı renkte birleşir, dıştaki 2 ve 4 sonuca iner. |
| 9 | A·B = [[5, 4], [1, 2]] ve B·A = [[3, 6], [1, 4]] yan yana; arada “≠”. |
| 10 | **Manim (3Blue1Brown tarzı):** ızgara ve iki temel ok; ızgara önce döner, sonra uzar, sonra yamulur (shear). Üstte o anki 2×2 matris. |
| 11 | **Manim:** soldan girdi vektörü x, ortada W matrisi, sağda çıktı; nöron katmanı çizimi (düğümler + bağlar), “W · x”. |
| 12 | Kod kartı: `A @ B  # [[5 4] [1 2]]`. “Sırada · 3 · Normlar · Norms”. |

## Kayıt notları

- Sayıları metindeki gibi oku: “1, 2 satırı ile 3, 1 sütunu”; “2'ye 3”, “3'e 4”.
- “A, at işareti, B” = `A @ B` (NumPy'da matris çarpımı). İstersen “A et B” de diyebilirsin.
- “yamultur” = shear; ekranda ızgaranın eğildiği an.
