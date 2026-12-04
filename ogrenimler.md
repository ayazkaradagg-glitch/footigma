# FOOTIGMA öğrenimleri (/analiz çıktısı)

`/viral` yeni metin yazmadan önce bu dosyayı okur. `/analiz` her çalıştığında yeni dersleri numaralı madde olarak buraya ekler (tarih, platform, örneklem büyüklüğü ile).

## Durum (29 Kasım 2026)
FOOTIGMA'nın henüz kendi verisi yok. Aşağıdaki kurallar, kitin geldiği Türk tarihi kanalının (günde 2 video, 4 platform, Ekim-Kasım 2026, Metricool) verisinden **genel geçer olanlardır**. İngilizce futbol kitlesinde doğrulanana kadar başlangıç kuralı sayılır; ilk 2 haftanın verisi bunları doğrular ya da düzeltir. Kanalın tarih nişine özel orijinal 64 madde: `_yedek-orijinal/ogrenimler.md`.

## Taşınan kurallar (tarih kanalından, futbolda doğrulanacak)
1. **Tarihle ya da "yer + tarih" ile açılış izleyiciyi kaybettiriyor.** Tarih/yerle açılan videolar ilk 3 sn'de %22-31 tuttu; iddia, soru, şok eylemle açılanlar %51-66. (Kaynak öğrenimler 1, 6, 9, 12)
2. **İlk iki kelimeden biri tanınmış bir isim olmalı.** İsimsiz açılışlar %33-35'te kaldı, isimle/soruyla açılanlar %48-53. (60)
3. **İsim + lakap tek başına kanca değil.** "X. Çöl Kaplanı." gibi açılış %33'te kaldı; ilk cümle olay olmalı. (33)
4. **"X mi, Y mi?" karşılaştırması en güçlü kanca:** iki tanınmış ismi yarıştıran açılış kanalın en yüksek ilk-3-sn oranını verdi (%71). Futbolda: "Messi or Maradona?" tipi. (16, 64)
5. **İlk karede net bir yüz + kalın kanca yazısı yoksa ilk 3 sn çöküyor.** Karanlıktan yavaş açılış, harita ya da ince serif başlıkla açılış %21-37. (30, 32, 47, 50)
6. **Kancadaki vaadin ilk parçası 15. saniyeden önce gelmeli;** 20. saniye civarında ikinci bir merak boşluğu açılmalı. Ortalama izleyici en çok 15-25. saniyede, kancadan sonraki ilk kronoloji/biyografi cümlesinde gidiyor. (2, 7, 34, 44, 53)
7. **"Hikâye ... yılında başladı" gibi geriye dönüş cümlesi kaybettiriyor;** arka planı olayın içine yedir. (7, 29)
8. **3'ten fazla öğeli isim/sayı listeleri ve uzun alıntılar izleyiciyi kaybettiriyor;** tek çarpıcı örneğe indir. Yazılı kartlar en fazla 3 sn, 3-4 kelime. (3, 8, 23)
9. **"Ya olsaydı" sorusu tek başına kanca değil;** ilk cümleye somut bir şok sonuç ekle; gerçek sonucu erken söyleme. (35, 48)
10. **Kısa ve tek soru:** 12 kelimelik soru kanca oranını düşürdü; ilk cümle 2 saniyede bitsin. (36)
11. **Dört platform aynı saatte TEK paylaşım, ayrı saatlere bölünmüş paylaşımı açık farkla geçti.** (49)
12. **Paylaşım boşluğu büyümeyi öldürüyor;** günlük paylaşım aksamamalı. Bir gece toplu yükleme ise çalışmıyor. (18, 37)
13. **Aynı gün 3 paylaşım birbirini yiyor.** FOOTIGMA günde 1 video. (45)
14. **Paylaşımı ve yorumu "iki tarafın tartıştığı" ve yaygın inanışı kanıtla ters yüz eden konular getiriyor.** Futbolda: GOAT tartışmaları, şike/skandal iddiaları (kanıtıyla), "aslında öyle olmadı" konuları. (10, 14, 15, 39, 42, 58, 61)
15. **Platformlar farklı videoları seçiyor;** bir platformda sönen video kötü demek değil. (13, 17)
16. **YouTube Shorts'ta başlık kancadır;** başlık da merak sorusu olsun. (20)
17. **Ortada "sen olsan?" anı, sonda iki seçenekli soru, ilk yorumda "1 ya da 2 yaz + arkadaşına gönder"** yorum ve paylaşımı artırıyor. (25, 27, 28)
18. **Kancada fısıltı yok;** ilk kelime en yüksek enerji. (5)
19. Uzun video (yatay) YouTube/Facebook'ta tanınmış isim + ikilik ("X mi, Y mi?") başlıklarıyla çalıştı; başlıkta şiddet kelimesi yok. (54, 62, 63)

## FOOTIGMA ilk denemeler (hipotez)
- Süre 45-65 sn; tarih kanalında 75-95 sn hedefti. Kısa sürenin ortalama izleme yüzdesini artırıp artırmadığını ölç.
- Yayın 21:00 Istanbul (18:00 UK) tek slot. İlk 2 hafta sonra `getBestTimeToPostByNetwork` ile karşılaştır.
- Commons görselli videolar ile Yandex görselli videolar arasında fark (izlenme, kısıtlama, telif bildirimi) kaydedilsin.

## v1.2 ölçümleri (29 Kasım 2026, tools/visual_qc.py)
- Eski İstanbul videosu (v1.1, ilk deneme, yayınlanmadı): ana bölümün %44'ü aşırı karanlık (ort. parlaklık < 34), ortalama parlaklık 35/255, kompozisyon: pano 9 / karanlık 6, 4 geçişte görüntü kaybı. v1.2 hedefi: karanlık kare < %10, ort. parlaklık >= 55, art arda en fazla 2 aynı kompozisyon, geçişte kayıp yok.
- Hipotez (veriyle doğrulanacak): tam ekran net yüz + büyük kanca başlığıyla açılan v1.2 videoları, pano açılışlı v1.1'e göre ilk 3 sn'de daha çok izleyici tutar. İlk 5 v1.2 videosunun IG ilk-3-sn oranı buraya yazılsın.

## Leicester denemesi (29 Kasım 2026, v1.2, yayınlanmadı) — kullanıcı değerlendirmesi
20. **v1.2 İstanbul'a göre görsel kalite belirgin iyi** (ort. parlaklık 58 vs 35; ilk 3 sn güçlü: net yüz + büyük oran yazısı). Bu giriş tasarımı korunur.
21. **Bulanık arka plan şablon hissi veriyor**; yazı sahnelerinde görsel net ve hareketli olmalı. Yalnızca yazıdan oluşan sahneler en fazla 2.
22. **Aynı fotoğraf ~9 sn ekranda kalınca sıkıcı**; görsel en fazla 3,6-5,2 sn, sonra ek görsel ya da yeni kadraj.
23. **Görsel anlatılan cümleyle doğrudan ilgili olmalı** (Chelsea–Tottenham anlatılırken Leicester görseli olmaz).
24. **Ekrandaki sayılar seslendirmeyle birebir**; sayaç ara değerleri ("5 OF 9") yanlış bilgi gibi görünüyor.
25. **Zirve (şampiyonluk/kupa) sıradan sahneden farklı olmalı** → climax sahnesi. Kapanış (slogan + soru + logo) 4-5 sn, slogan tek kez.

## Benfica denemesi (29 Kasım 2026, v1.3, yayınlanmadı) — kullanıcı değerlendirmesi
26. **Rivayet, kanca cümlesinde bile rivayet olarak verilir** ("Legend says one man cursed..."); kesin dil güveni zedeler.
27. **Aynı kişinin aynı fotoğrafını tekrar tekrar göstermek tekrar hissi veriyor**; aynı kişi için farklı yıl/yer/maç fotoğrafları ara.
28. **Büyük başlık ve altyazı aynı cümleyi yazınca ekran kalabalıklaşıyor**; başlık özü/sayıyı, altyazı cümleyi verir.
29. **İstatistik tablosu telefonda okunmalı:** büyük yazı, ayrı sütunlar, en çok 5 satır, satırlar söylendikçe gelir.
30. **Basit kutular yerine hikâyenin sembolü** (kırılan kupa, kum saati); final, kupa ve yenilgi anları kendi animasyonunu ister.
31. **Kapanış 3-4 sn yeter;** "Comment below" sadece ekranda.

## Adriano / Figo düzeltme turları (4 Aralık 2026) — kullanıcı değerlendirmesi
32. **İsim bandı yalnızca görselde gerçekten o kişi varsa kullanılır.** Adriano videosunda Adriano'nun kendi fotoğrafına "babası" bandı konmuştu; görseldeki kişi başka biri gibi etiketlenmez.
33. **Görselin tarihi sahnede anlatılan andan sonra olamaz.** Figo videosunda seçim anlatılırken 8 gün sonraki tanıtım fotoğrafı kullanılmıştı; IMGINFO tarihi anlatılan anla karşılaştırılır.
34. **Aynı karenin farklı kırpımları "aynı fotoğraf" sayılır**; tekrar yasağı kırpımlar için de geçerli.
35. **Pinterest kaynak sayılmaz;** README'ye asıl yayın (kulüp, ajans, gazete, Commons) yazılır. Asıl yayını bulunamayan Pinterest görseli kullanılmaz.
36. **Görselsiz düz renkli "type" sahnesi yerine katmanlı kompozisyon:** gerçek görsel + tipografi ya da bilgi anlatan motion graphics.
37. **Art arda aynı kişinin 3+ fotoğrafı yerine bilgi anlatan motion graphics** (semboller, zaman çizelgesi, rota).
38. **Climax en az 3 farklı gerçek fotoğrafla montaj** olur.
39. **Kulüp/kariyer sayımı sembolle değil, söylenen anda o kulübün gerçek fotoğrafıyla** gösterilir (`SH(..., imgs=[...], cuts=['Tottenham', 'Inter'])`); forma sponsoru dönemle uyumlu olmalı (Eriksen: Ajax Aegon, Spurs AIA, Inter Pirelli).
40. **Hassas an (sağlık krizi) için gerçek kare ancak öznenin görünmediği geniş/arka plan karesiyle** kullanılır; yerdeki kişi, müdahale, sağlık çantası ya da sedye kadraja giriyorsa o kısım kırpılır, kırpılamıyorsa kare reddedilir. Reddedilenler README'ye yazılır.
41. **Tıbbi animasyonlar büyük ve okunur olmalı:** yazı ≥ 44 px, kalın çizgi, sahne boyunca "MEDICAL ILLUSTRATION" rozeti (≥ 30 px, `badge=True`); kısaltma yerine tam ad (ICD → IMPLANTABLE CARDIOVERTER-DEFIBRILLATOR).
42. **Alıntıya atıf ekranda:** kişi + görev + tarih (≥ 34 px), birincil kaynak tarihi iki bağımsız haberle doğrulanır; özet cümle tırnak içine alınmaz.
43. **Climax'ta ana kare açık bir gol sevinci, kesmeler söylenen kelimeye oturur** (tribün → giriş → şut → sevinç → takım arkadaşı); yüzü kesen yakın kırpma yerine `foci={...}` ile odak verilir. Kancada kullanılan fotoğraf climax'ta tekrar edilmez.

## Kanıt günlüğü
Tarih | Platform | Örneklem | Metrik | Gözlem | Yeni kural / test
