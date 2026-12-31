# Video 5 · Matris işlemleri · Matrix Operations (169 kelime, ≈ 87 sn)

Math Foundations for Machine Learning · okunacak metin

Ana terimlerin İngilizcesi: transpose, scalar multiplication, matrix-vector product.

## Okunacak metin (kayıt için)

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

## Ekranda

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

## Kayıt notları

- “A nokta T” = `A.T`; “A @ x”i “A at x” ya da “A çarpı x” diye okuyabilirsin.
- Sayıları metindeki gibi oku: “2, 1 ve 0, 1”, “1, 2 vektörü”, “sonuç 4, 2”.
- “2'ye 3'lük” = 2 × 3.
