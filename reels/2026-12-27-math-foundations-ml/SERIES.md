# Math Foundations for Machine Learning — seri kararları

- Palet: **Kâğıt & ultramarin** (bg #FBF8F1 · surface #EFEAE0 · text #141414 · muted #6B6760 · accent #2A3FBF · accent2 #A86A0E). Bütün seri aynı palet.
- Kapak: **Büyük notasyon** — konunun simgesi kapağın yarısını kaplar (1: a · b, 2: AB, 3: ‖x‖₂, 4: cos θ, 5: Aᵀ, 6: ∇f, 7: w − η∇L), altında konu adı ve "Math Foundations for ML · n".
- Kod kartları: evet, 1 satırlık NumPy (Newsreader ile, kod kartı içinde).
- Terimler: yalnızca ana konu başlıklarının İngilizcesi (ör. “nokta çarpım · dot product”, “scalar multiplication”, “normalization”), hem seste hem ekranda. Her kelime çevrilmez.
- Altyazı: sade cümle, her videoda (Reels kuralı).
- Görseller: Manim (2D düzlem, 3D x-y-z eksenleri, oklar, matrisler); yazı yalnızca destek.
- 3D (video 6'dan itibaren, kullanıcı isteği): yüzeyler ve kamera hareketi three.js ile (`video-6-turev-gradyan/three/scene.html` + `render.cjs`; `THREE_DIR=<node_modules/three/build> node three/render.cjs çıktı.mp4 t0 t1`). 2D grafik ve denklemler Manim.
- Yerleşim (video 8'den itibaren, kullanıcı isteği): bütün ekrana yayıl, içerik dikeyde ortalı, alt taraf boş kalmaz. Ölçüler: reels-edit skill §4. Video 1–7'nin `build.py` / `scene.html` yerleşimi (grafik y 400–1090, altyazı `bottom: 680px`) şablon alınırken buna göre büyütülür.
- Gruplama (kurs konuları 1–14):
  | Video | Konular |
  |---|---|
  | 1 · Vektörler | Vector Operations, Element-wise Sum, Dot Product |
  | 2 · Matrisler | Matrix Basics, Matrix Multiplication (12 · Matrix times Matrix) |
  | 3 · Normlar | Norms, Linear Independence |
  | 4 · Kosinüs benzerliği | 8 · Cosine Similarity |
  | 5 · Matris işlemleri | 9 · Transpose, 10 · Scalar Multiplication of a Matrix, 11 · Matrix-Vector Product |
  | 6 · Türev ve gradyan | 13 · Derivatives and Gradients |
  | 7 · Gradient descent | 14 · Gradient Descent Updates |
- Durum: Video 1, 2, 3 tamam (video 3 final 99,9 sn, -20,4 LUFS, tepe -1,9). Video 4 tamam (73,7 sn, -21,3 LUFS, tepe -2,0). Video 5 tamam (84,5 sn, -19,6 LUFS, tepe -1,6). Video 6 tamam (84,5 sn, -15,8 LUFS, tepe -1,9). Video 7 tamam (94,3 sn, -15,7 LUFS, tepe -2,7). Yedi video bitti; kullanıcı kapanışta "Ve devam edeceğiz" dedi, yeni konular bekleniyor.
