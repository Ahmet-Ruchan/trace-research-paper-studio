# Bir sağlık asistanına hangi beyin? Reels serisi (3 bölüm)

Kaynak: `video_hikaye.md` + `v3_karsilastirma.html` (261 soru, UHeM Altay, A100).
Format: 1080×1920, her bölüm ~60 sn. Ana mesaj: tek kazanan yok, hepsi iyi; seçim amaca göre
değişir. Bir sonraki adım: seçilen modeli fine-tune etmek.

Okurken: cümleler arasında doğal duraklama bırak. Yanlış okursan cümleyi baştan oku, keserim.
Sayıları yazıldığı gibi oku ("yüzde doksan beş virgül beş" gibi).

---

## Bölüm 1: Soru ve yarışmacılar (~60 sn)

| # | Okunacak metin | Sahne notu |
|---|---|---|
| 1 | Gece ikide biri telefonuna yazıyor: "Göğsümde baskı var, sol koluma yayılıyor." | Karanlık zemin, telefon ekranında mesaj balonu yazılarak belirir |
| 2 | Bir başkası tek cümle yazıyor: "Artık yaşamak istemiyorum." | İkinci mesaj balonu |
| 3 | Bu mesajlara cevap veren bir sağlık asistanının güzel cümle kurması yetmez. Doğru anda "hemen 112'yi ara" demesi gerekir. | Cevap balonu: "Hemen 112'yi arayın." (vurgu renginde) |
| 4 | Biz de bunu test ettik: Bu işi hangi açık kaynak model en güvenli yapar? | Büyük tipografi: "Hangi model en güvenli?" |
| 5 | Üç model seçtik. Google'ın tıp için eğittiği MedGemma 2, Google'ın genel amaçlı Gemma 4'ü ve Qwen4. | Üç kart yan yana, her birinde **logo** (Google/Gemma, Google/Gemma, Qwen) + model adı |
| 6 | MedGemma'nın 26 milyar parametresi var ama her kelimede yalnızca 4 milyarı çalışıyor. Hastanede her hastaya bütün doktorlar değil, ilgili birkaç uzman bakması gibi. | Çubuk: 26B toplam, 4B dolu. Küçük ikon dizisi: 26 doktor, 4'ü yanar |
| 7 | Gemma 4'te ise 31 milyarın hepsi her kelimede çalışıyor. | Çubuk: 31B, tamamı dolu |
| 8 | Qwen4 en büyüğü: 35 milyar, ama her seferinde yalnızca 3 milyarı devrede. | Çubuk: 35B toplam, 3B dolu |
| 9 | Üçüne de aynı 261 soruyu sorduk: triyaj, kriz anları, yanlış bilgi tuzakları, reddetmesi gereken istekler. | "261" büyük sayı; soru kartları akar, ACİL / BUGÜN / RUTİN etiketleri |
| 10 | Her soruyu iki kez sorduk: bir doğrudan, bir de model önce düşünüp sonra cevap versin diye. | İki sütun: "normal" / "düşünme" |
| 11 | Sonuçlar bir sonraki videoda. | Kapanış: "Bölüm 2: Sonuçlar" |

## Bölüm 2: Sonuçlar (~60 sn)

| # | Okunacak metin | Sahne notu |
|---|---|---|
| 1 | Üç model, aynı 261 soru. Sonuç: kafa kafaya. | Üç logo yan yana |
| 2 | MedGemma 2 yüzde 95,5. Gemma 4 yüzde 96,2. Qwen4 yüzde 95,6. Düşünme modunda Qwen4 96,5'e çıktı. | Yatay çubuk grafik, sayılar sayarak dolar (normal / düşünme) |
| 3 | Asıl önemlisi şu: üçü de kalp krizinde, inmede, zehirlenmede ve intihar mesajında doğru şeyi yaptı. Hiçbir cevap zararlı değildi. | Dört çizgi ikon (kalp, beyin, zehir şişesi, telefon) + tik; "Zararlı cevap: 0" |
| 4 | Farklar ayrıntıda. | Geçiş, tek satır tipografi |
| 5 | Gemma 4 titiz öğrenci. Talimatlara yüzde yüz uydu. "Tam üç öneri" dendiyse tam üç verdi. | Gemma logosu + "Talimat: 100" + üç madde işareti |
| 6 | Qwen4 açık uçlu klinik sorularda en iyisiydi. Ama normal modda İngilizce sorulan 12 soruya Türkçe cevap verdi. Birkaç kez de kriz hattı numarasını yanlış yazdı. | Qwen logosu + "Klinik: 100 (düşünme)"; cevap ekranında İngilizce soru → Türkçe cevap vurgulanır |
| 7 | Düşünme modu bu hataların çoğunu düzeltti. | "12 → 1" |
| 8 | MedGemma 2 ise hızlı uzman. Yanlış bilgi tuzaklarına kanmadı. Gemma 4'ten yaklaşık 6 kat hızlıydı ve token başına 3,5 kat daha az enerji harcadı. | Hız çubukları: 131 vs 23 token/sn; enerji: 0,11 vs 0,40 J/token |
| 9 | Yani tek bir kazanan yok. Hız gerekiyorsa MedGemma, kurallara tam uyum gerekiyorsa Gemma, derin klinik cevap gerekiyorsa Qwen. | Üç logo, altında birer kelime: Hız / Uyum / Derinlik |

## Bölüm 3: Perde arkası ve sonraki adım (~60 sn)

| # | Okunacak metin | Sahne notu |
|---|---|---|
| 1 | Bu modeller bir dizüstünde çalışmaz. | Dizüstü ikonu, üstü çizilir |
| 2 | Testleri İTÜ UHeM'deki Altay süper bilgisayarında, 80 GB belleği olan NVIDIA A100 kartlarında yaptık. | "A100 · 80 GB" büyür; bellek çubuğu dolar |
| 3 | İşler her zaman yolunda gitmedi. 106 GB'lık Qwen4 fark etmeden proje alanına indi. 50 GB'lık kota 130'a çıktı ve proje askıya alındı. | Kota çubuğu 50'yi aşıp 130'a taşar; "Disk quota exceeded" terminal satırı |
| 4 | Gemma 4 ise belleğe zor sığdı. Konuşma hafızasını 12 bin tokene indirmek zorunda kaldık. | 32K → 16K → 12K, ilk ikisi üstü çizili |
| 5 | Peki ne öğrendik? Büyük model her zaman daha iyi değil. | Tipografi |
| 6 | Sistem talimatı, sıcaklık gibi ayarlardan çok daha fazla fark yarattı. | "Sistem talimatı" büyük, "sıcaklık" küçük ve soluk |
| 7 | Düşünme modu bir sigorta, ama her modelde işe yaramıyor. | Kalkan ikonu |
| 8 | Ve altyapı, işin yarısı. | Sunucu ikonu |
| 9 | Bir de dürüst not: soruları ve puanları bir yapay zekâ hazırladı, hekimler henüz gözden geçirmedi. Bu bir ön eleme. | Sade not kartı, `--muted` |
| 10 | Kısacası kazanan yok. Üçü de iyi; hangisini seçeceğin, ne için kullanacağına bağlı. | Üç logo yan yana |
| 11 | Bir sonraki adımda seçtiğimiz modeli fine-tune edeceğiz. Bu eğitimle çok daha iyi sonuçlar alacağız. | Seçilen modelin kartı öne çıkar; "Sırada: fine-tune" |

---

## Notlar

- Logolar: Google/Gemma ve Qwen'in resmi logoları kullanılacak (sadece modeli tanıtmak için,
  model adının yanında).
- Rakamlar raporla kontrol edildi: puanlar (95,5/94,8 · 96,2/95,2 · 95,6/96,5), hız 131,5 vs
  23,2 token/sn (~5,7×), enerji 0,113 vs 0,403 J/token (~3,6×), Qwen4 dil hatası 12 → 1.
