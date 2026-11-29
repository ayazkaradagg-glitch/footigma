---
name: director
description: FOOTIGMA AI Director. Her video için prodüksiyon serisini (8 profil) seçer, production.json'u oluşturur ve storyboard'da sahne sahne kompozisyon, kamera hareketi, geçiş, animasyon, renk ve görsel yoğunluk kararlarını verir. /viral ve /sinematik bu skill'i seslendirmeden ÖNCE kullanır.
---

# FOOTIGMA Director (v1.4)

Director ayrı bir model değildir: kararları **Claude** verir, profiller (`brand/production-profiles/*.json`) ve derleyici (`sinematik/motor/derle.py`) bu kararları **render'a gerçekten uygular**. Claude bir sahne için karar vermezse derleyicideki otomatik yönetmen profile göre seçer.

## 1. Seri seçimi (seslendirmeden önce, zorunlu)
Konuyu araştırdıktan sonra hikâyenin baskın duygusuna göre tek seri seç ve çalıştır:
```
python3 tools/director.py videolar/<klasör> <seri>
```
| Seri | Ne zaman | Anlatıcı | Müzik | Görsel karakter |
|---|---|---|---|---|
| `mysteries` | çözülmemiş olay, gizem, söylenti | mystery | suspense | soğuk, düşük doygunluk, yumuşak geçiş, pano izinli (en fazla %40) |
| `comebacks` | imkânsız geri dönüş | commentator | epic | hızlı kurgu, push geçiş, büyük skor animasyonu, konfeti, kalabalık sesi |
| `legendary-moments` | ikonik an/gol/final | commentator | epic | tam ekran görseller, zoom geçiş, dramatik yakınlaşma, parıltı |
| `untold-stories` | insan hikâyesi, bilinmeyen kariyer | storyteller | hopeful | sıcak ton, yumuşak kamera, zaman çizelgesi |
| `dark-side` | skandal, şike, yolsuzluk (kanıtlı) | mystery | suspense | araştırma belgeseli, pano + split + glitch geçiş, kanıt grafikleri |
| `tragedies` | felaket, ölüm, kayıp | chronicler | memorial | saygılı, neredeyse siyah-beyaz, karartma geçiş, efekt ve flaş YOK, yapay zekâ görseli YOK |
| `rivalries` | iki kulüp/oyuncu rekabeti | commentator | epic | split-screen, takım renkleri, istatistik karşılaştırma, stamp başlıklar |
| `forgotten-legends` | unutulmuş efsane, eski dönem | chronicler | nostalgic | sepya, nostaljik ton, parallax, kariyer animasyonu |

Profili ince ayar gerekiyorsa `production.json`'a `overrides` yaz (derin birleştirilir), ör.:
```json
{"series": "comebacks", "overrides": {"look": {"captions": {"words": 2}}, "voice": "storyteller"}}
```
Anlatıcı sesi: profildeki anlatıcının ortam değişkeni (`ELEVENLABS_VOICE_COMMENTATOR` vb.), yoksa `ELEVENLABS_VOICE_ID`. Kontrol: `python3 tools/voice_selector.py videolar/<klasör>`.

## 2. direction.md (kısa, zorunlu)
`videolar/<klasör>/direction.md`: seçilen seri ve nedeni, kanca, duygusal eğri (giriş → gerilim → zirve → kapanış), zirve anları (gol, kurtarış, kupa), her sahnenin kompozisyonu ve neden, takım renkleri (`colors`), kullanılacak grafikler.

## 3. Sahne bazında kararlar (storyboard)
Her sahne için şunları belirle (ayrıntılı API: `.claude/skills/sinematik/SKILL.md` → "v1.2 çekim katmanı"):
- **Kompozisyon** (`SH(layout, ...)`): `full` (tam ekran, net yüz/ikonik an), `blur` (yatay/küçük görsel: bulanık arka plan üstünde net görsel), `parallax` (derinlik: iki katman farklı hızda), `split` (iki oyuncu/takım/olay), `type` (büyük tipografi, sayı, grafik), `auto` (yönetmene bırak). Pano (`SC('board', ...)`) yalnızca gizem/araştırma sahnelerinde ve profil izin veriyorsa.
- **Kamera** (`move`): `in`, `out`, `left`, `right`, `up`, `down`, `still`. Zirvede `in` + güçlü zoom (`kb`).
- **Geçiş** (`tr`): `cut`, `fade`, `push`, `zoom`, `flash`, `dip`, `glitch` (verilmezse profil). Gol/kupa zirvesinde `peak=True` → flaş + parçacık + kalabalık sesi (profil izin veriyorsa).
- **Animasyon**: başlık stili (`slam`, `rise`, `stamp`, `type`, `fade`; varsayılan profilden), sayaç (`N`), isim bandı (`LT`), grafik (`G`).
- **Renk/atmosfer**: profilden; sahneye özel `grade`, `bg`, `colors`, `fx` (`dust`, `confetti`, `sparks`, `none`).
- **Görsel yoğunluk**: bir sahnede tek kahraman; bir görsel + en fazla bir başlık + bir isim bandı ya da bir grafik.

## 3b. v1.3 kuralları (Leicester denemesinden, 29 Kasım 2026) — bağlayıcı
- **Bulanık arka plan (`blur`) varsayılan değildir.** Yalnızca kısa kenarı 700 px altındaki görsellerde. Yatay görselde `pan` (tam yükseklik, görselin bir ucundan öbürüne belgesel taraması), dikey/kare görselde `full` (2.5D derinlik: arka katman yumuşak, özne net), duygusal anlarda `parallax`. Derleyici iyi görseldeki `blur`'u kendisi `pan`/`full`'a çevirir.
- **Yalnızca yazıdan oluşan sahne en fazla 2** (genelde soru ve kapanış repliği). `type` sahnelerine hikâyeye uygun görsel ver (`img=`): görsel üst %62'de net ve hareketli, yazı görselin alt kenarında.
- **Aynı fotoğraf en fazla `max_hold` sn (profil: 3,6-5,2 sn).** Cümle uzunsa `imgs=['a','b']` ile cümleye uygun ek görseller ver; vermezsen derleyici aynı fotoğrafa yeni kadrajlar (yakın/geniş) verir ama kalite kontrolü uyarır.
- **Art arda aynı kompozisyon yok** (açık seçimlerde de; zorunluysa `lock=True`). Kalite kontrolünde BAŞARISIZ.
- **Görsel = cümle.** Her görsel o an söylenen cümlenin kişisini/olayını göstermeli (Chelsea–Tottenham anlatılırken o maçın görseli; yoksa o maçın oyuncusu, stadı ya da skor grafiği — alakasız Leicester görseli değil). Storyboard'da her görsel için `IMGINFO = {'hazard': 'Eden Hazard, Chelsea v Tottenham, Stamford Bridge, 2 May 2016', ...}` zorunlu; derleyici görselin bilgisini sahnedeki cümleyle karşılaştırır, ilişki yoksa uyarır.
- **Ekrandaki her sayı seslendirmede söylenmeli** (aynı sahnede). "20TH OF 20" yazıp "bottom" demek, "1-2" skorunu söylemeden göstermek yasak: kalite kontrolünde BAŞARISIZ. Sayaçlar küçük sayılarda saymaz (ara değer "5 OF 9" gibi yanlış bilgi göstermesin); seriler için `G('streak', n=11)`.
- **Climax (hikâyenin zirvesi) — her videoda 1 (en fazla 2):** `SH(..., climax=True)`; vermezsen derleyici kupa/şampiyonluk anını ya da son zirveyi seçer. Climax: zirveye kadar soluk renk → anında renk patlaması, darbe sarsıntısı, şok dalgası, ışık huzmeleri, sinema bantları, yoğun parçacık, güçlü yakınlaşma, daha uzun tutuş, altın parıltılı başlık. Kupa/şampiyonluk/tarihî başarı sahnesine 2-4 görsellik montaj ver: `imgs=['trophy','parade','celebration']` (climax'ta ~0,8-1,4 sn arayla kesilir). Tragedies'de climax otomatik değildir.
- **Kapanış 3-4 sn (v1.4):** slogan söylendiği an logo kartı açılır; slogan kelime kelime, ardından soru; "COMMENT BELOW" yalnızca ekranda (seslendirilmez). Slogan ya da soruyu ayrı bir sahneye yazma (derleyici kaldırır). Metin: `... Every legend hides a story. <İki seçenekli kısa soru>?`
- **İlk 3 sn tasarımı korunur:** tam ekran net yüz + büyük kanca başlığı (+ gerekirse skor/oran), ardından vaadin cevabı.
- Yeni yayın grafikleri: `G('table', rows=[[18,'Burnley',31],[19,'QPR',30],[20,'Leicester',19]], hl=2, title='Premier League · April 2015')`, `G('streak', n=11, label='11 in a row', sub='JAMIE VARDY · RECORD')`.

## 3c. v1.4 kuralları (Benfica denemesinden, 29 Kasım 2026) — bağlayıcı
- **Rivayet kesin bilgi gibi sunulmaz — kanca cümlesi dahil.** Lanet, büyü, kehanet, "uğursuzluk", doğrulanmamış söz ve olaylar: `Legend says`, `reportedly`, `so the story goes`, `according to the legend`, `fans believe` gibi bir ifadeyle ya da soru olarak verilir. Kanca örneği: ~~"One man cursed an entire football club."~~ → "Legend says one man cursed an entire football club." ya da "Did one man really curse a football club?". Ekran başlığı da aynı: `LEGEND SAYS…`, tırnak ya da soru. Storyboard'a hikâyeye özgü rivayet kelimelerini ekle: `RUMOURS = ['curse', 'warning', 'prayed']`. Derleyici her cümleyi ve her `K` başlığını tarar (`KONTROL rivayet ...`); kalite kontrolünde **BAŞARISIZ**.
- **Aynı fotoğraf gereksiz yere tekrar kullanılmaz.** Bir kişi videoda birden çok kez görünecekse **farklı arşiv fotoğrafları** bul (farklı yıl, maç, yer: "Béla Guttmann 1959", "Guttmann Benfica bench 1961", "Guttmann portrait") ve hepsini `IMGINFO`'ya yaz. Derleyici tekrar eden fotoğrafı aynı kişinin aynı döneme uyan kullanılmamış başka fotoğrafıyla değiştirir; yoksa `KONTROL` verir. Bilinçli tekrar (ör. açılıştaki yüze kapanışta dönüş): `SH(..., reuse=True)`. 2'den fazla kullanım kalite kontrolünde BAŞARISIZ.
- **`IMGINFO` = kişi + olay + tarih + yer** ("Béla Guttmann on the Benfica bench, Estádio da Luz, 1961"). Derleyici görselin yılı ile sahnede söylenen yılı karşılaştırır (2 yıldan fazla fark → `dönem uyumsuz`, BAŞARISIZ): 1990 Viyana finali anlatılırken 1963 Wembley fotoğrafı olmaz. Görselde gerçekte ne olduğunu kontrol etmeden yazma (forma, stadyum, dönem).
- **Büyük başlık ve altyazı aynı bilgiyi tekrarlamaz.** Başlık söylenen cümleyi aynen yazıyorsa o anda altyazı gizlenir (derleyici yapar). Daha iyisi: başlık cümlenin özünü/sayısını verir ("8 FINALS · 8 DEFEATS"), altyazı cümlenin kendisini.
- **İstatistik tabloları mobilde okunur:** `G('table', rows=[[yıl, rakip, turnuva, 'L'], ...], title=...)` — en fazla ~18 karakterlik adlar, 4. sütun sonuç sembolü (`W` kupa, `L` çarpı, `D` eşitlik ya da sembol adı). En çok 5 satır görünür; uzun listeler kayarak ilerler, her satır yılı/adı söylendiği an gelir, o anki satır vurgulanır. Satırların süresi yetmiyorsa derleyici uyarır: listeyi kısalt ya da anlatımı uzat.
- **Basit geometrik şekil yerine hikâyeye uygun sembol:** `G('streak', n=8, icon='cup_broken', label='8 finals lost')`, `G('icons', items=[['cup','1961'],['cup','1962'],['cup_broken','1963']])`. Semboller: `cup, cup_broken, ball, x, check, star, hourglass, calendar, flame, crown, eye, lock, whistle, boot, clock, medal`. Profilin `look.symbols` listesi seriye uygun olanları önerir.
- **Final / kupa / yenilgi / başarı animasyonları:** `G('final', at, year=1963, comp='European Cup final', opp='AC Milan', venue='Wembley, London', score='1-2', won=False)` — kazanılan finalde kupa parlar ve ışık huzmeleri, kaybedilende kupa çatlar + `LOST` damgası. `G('trophy', ..., lost=True)` kaybedilen kupa (gri, çatlayan); kazanılan kupada ışık + konfeti.
- **Anahtar anlar (2-3 sahne, climax hariç):** hikâyenin dönüm noktaları `SH(..., key=True)`. Gizem ve karanlık taraf profillerinde `spotlight` kompozisyonu (tam ekran görsel, odak noktasına düşen ışık, çevre karanlık, tepeden ışık huzmesi ve toz, alt köşe çerçeveleri); diğer profillerde güçlü yakınlaşma. Hepsinde ince sinema bantları + altın çizgi süpürmesi. Anahtar an yoksa derleyici uyarır.
- **Seri kimliği:** Football Mysteries görünümü (spotlight, pano, sepya, gizem sembolleri) yalnızca `mysteries`/`dark-side` profillerinde; diğer serilere zorlanmaz.
- **Korunanlar:** mevcut altyazı tasarımı, tam ekran görseller, dinamik tipografi, ilk 3 sn tasarımı.

## 4. Kurallar
- Bütün efektleri her sahnede kullanma; hikâye ne istiyorsa onu seç. Art arda aynı kompozisyonu kullanma (derleyici `auto`'da zaten engeller).
- İlk sahne: tam ekran net yüz/ikonik görsel + büyük kanca başlığı (`SH('full', ..., items=[K(...)])`). Karanlık/boş ekranla, logo animasyonuyla açılmaz.
- Tragedies: sakin, `dip`/`fade`, flaş/parçacık/konfeti yok, saygılı tipografi (`fade`).
- Doğrulanmayan taktik pozisyonlar uydurulmaz: `G('tactic', ...)` `verified=True` verilmedikçe "SCHEMATIC" yazar.
- Gerçek olmayan bir olay görseli (yeniden canlandırma, temsilî çizim) gerçek arşiv gibi sunulmaz.
- Kararların render'a yansıdığını derleyici çıktısındaki `yönetmen:` satırından ve `build/events.json`'dan (layouts, tr, peaks) kontrol et.
