---
name: viral
description: FOOTIGMA için uçtan uca dikey İngilizce futbol belgesel kısası (45-65 sn) üretir ve Metricool'da bağlı platformlara (Instagram, TikTok, YouTube) tek paylaşım olarak planlar. Takvimdeki bugünün konusunu (veya verilen konuyu) araştırır, ElevenLabs ile İngilizce seslendirir, önce Wikimedia Commons sonra Yandex'ten gerçek görsel bulur, 1080x1920 videoyu render eder, depoya push eder ve planlar. "/viral", "/viral <konu>", "/viral 2026-12-01" veya "sıradaki videoyu hazırla" dendiğinde kullan.
---

# /viral — FOOTIGMA video hattı

Kanal: **FOOTIGMA**, İngilizce global futbol belgeseli. Slogan: **Every legend hides a story.** Renkler: koyu zümrüt, antik altın, siyah.
Depo: `ayazkaradagg-glitch/footigma` (herkese açık, `main` dalı). Çalışma kökü: `/home/user/footigma`.
Argüman yoksa `takvim.md`'de tarihi **bugün** (Europe/Istanbul) olan `bekliyor` satırı üret; yoksa tarihi bugünden sonraki ilk `bekliyor` satırı. Hiç `bekliyor` satır kalmadıysa önceki konularla çakışmayan yeni bir konu seç ve takvime ekle (adım 11).

**Kalıcı kararlar (kullanıcı, 29 Kasım 2026):**
- **Günde 1 kısa video, 45-65 saniye.** Bağlı platformlar (şu an Instagram REEL, TikTok, YouTube Short; Facebook bağlanınca o da) tek paylaşımda, aynı saatte: **21:00 Europe/Istanbul** (18:00 UK). Saat bir başlangıç denemesidir; `/analiz` verisi ve `getBestTimeToPostByNetwork` değiştirebilir, değişikliği `ogrenimler.md`'ye yaz.
- **Tam otomatik:** kullanıcıya hiçbir şey sorma, onay bekleme; her kararı kendin ver, sonunda kısa Türkçe rapor yaz. Metricool için bütün onaylar verili.
- Videonun içeriği, seslendirme, başlık, açıklama, etiketler ve ilk yorum **İngilizce**. Rapor ve iç notlar Türkçe.
- Videodaki ana oyuncu/teknik direktör/kulübün adı her paylaşımda hem başlıkta (`baslik.txt`) hem açıklamada (`aciklama.txt`) geçer.
- Uydurma skor, tarih, söz, transfer ücreti ya da istatistik yok. Söylentiyi söylenti olarak ver ("reportedly", "the story goes", "it was claimed").
- Bir gün video hazırlanamazsa: depoda daha önce yayınlanmış güçlü bir FOOTIGMA videosu varsa onu aynı saatte yeniden paylaş; yoksa slotu boş bırak ve raporda nedenini yaz. Asla başka kanalın videosunu paylaşma.

## 0. Hazırlık (her yeni oturumda)
1. `/home/user/footigma` yoksa: `add_repo` (owner `ayazkaradagg-glitch`, repo `footigma`, access `push`), sonra `git clone https://github.com/ayazkaradagg-glitch/footigma /home/user/footigma`.
2. `cd /home/user/footigma && git pull origin main`.
3. `python3 -c "import faster_whisper, scipy"` başarısızsa `./setup.sh` (OpenCV de kurar; yüz odaklı kırpma için, yoksa yedek yöntem çalışır).
4. `ELEVENLABS_API_KEY` ve en az `ELEVENLABS_VOICE_ID` ortam değişkeninde ya da `/home/user/footigma/.env` dosyasında olmalı. Dört anlatıcı için ayrıca `ELEVENLABS_VOICE_MYSTERY`, `_COMMENTATOR`, `_STORYTELLER`, `_CHRONICLER` tanımlanabilir; tanımlı değilse `ELEVENLABS_VOICE_ID` kullanılır. Anahtar yoksa ses adımını yapma, raporda "ElevenLabs anahtarı/ses kimliği bulunamadı" yaz. Anahtarı asla depoya, ekrana ya da rapora yazma.
5. Metricool: brand id `8426446`, saat dilimi `Europe/Istanbul`. `getScheduledPosts` ile bugünün 21:00 slotunda zaten paylaşım var mı bak; varsa yeniden üretme ve planlama.

## 1. Klasör
`videolar/<YYYY-MM-DD>-<kısa-slug>/` (ör. `videolar/2026-12-01-istanbul-2005/`). İçinde `build/`, `img/`, `lang.txt` = `en`. Takvimde Klasör sütununu doldur.

## 1b. Director: seri ve yön (zorunlu, seslendirmeden önce)
Konuyu araştırdıktan sonra `.claude/skills/director/SKILL.md`'yi uygula: `python3 tools/director.py videolar/<klasör> <seri>` (mysteries, comebacks, legendary-moments, untold-stories, dark-side, tragedies, rivalries, forgotten-legends) ve kısa `direction.md`. Seri; anlatıcıyı, müziği, renkleri, geçişleri, kamera hareketini, altyazı stilini ve kompozisyon havuzunu belirler.

## 2. Araştırma + metin (`tts.txt`)
- **Önce `ogrenimler.md`'yi oku**; oradaki derslere uy. Bu bölümle çelişirse `ogrenimler.md` kazanır.
- Konuyu WebSearch ile araştır; skor, tarih, isim, rakam ve sözleri **en az iki bağımsız kaynaktan** doğrula. Tercih: UEFA/FIFA/kulüp resmî sitesi, lig arşivleri, BBC Sport, The Guardian, The Athletic, ESPN, Reuters, AP, transfermarkt (yalnız transfer/istatistik için), Wikipedia (yalnız yön bulmak için, tek başına kaynak sayılmaz). Kaynak listesini `README.md`'ye yaz.
- **Uzunluk: 120-160 kelime (etiketsiz), ≈45-65 sn.** Taşarsa kes: önce kronoloji, kariyer listesi, 3'ten fazla öğeli sayımlar gider.
- Dil: doğal İngiliz spor belgeseli anlatımı, kısa cümleler, aktif fiiller. Argo ve küfür yok.
- **KANCA KURALI (kesin):**
  - Video ASLA tarih/yer ile açılmaz ("On 25 May 2005, in Istanbul..." YOK). Tarih ve yer en erken ikinci-üçüncü cümlede.
  - **İlk iki kelimeden biri tanınmış bir isim** (oyuncu, kulüp, teknik direktör). İsim + lakap tek başına kanca değildir ("Ronaldo. The Phenomenon." YOK); ilk cümle bir olay ya da soru olmalı.
  - İlk cümlede soru, sayı ya da ünlem; ilk 2 saniyede biter (en fazla ~8 kelime).
  - Kalıplar: "X or Y?" karşılaştırması ("Messi or Maradona: who really won it alone?"), suçlama/gizem sorusu ("Was Ronaldo poisoned before the 1998 final?"), şok gerçek ("Liverpool were 3-0 down at half-time."), "what if" + somut şok sonuç.
  - Kancadaki vaadin ilk cevabı/parçası **15. saniyeden önce** gelir; ikinci bir merak boşluğu ~20. saniyede açılır.
  - Ekrandaki ilk `title` overlay'i bu kanca cümlesidir; kapak başlığı aynı vaadi verir.
- **İzlet / yorumlat / paylaştır:**
  - ~20-25. saniyede izleyiciyi içine çeken tek cümle: "Would you have taken that penalty?"
  - Son anlatım cümlesi alıntılanabilir kısa bir replik; ardından kapanış: "Every legend hides a story." ve iki seçenekli kısa soru. "COMMENT BELOW" seslendirilmez, kartta yazı olarak çıkar. Slogan, soru ve logo motorun kapanış kartında birlikte gösterilir (toplam 3-4 sn); storyboard'a ayrıca yazılmaz. Slogandan sonra en fazla ~5 kelime.
  - Kapanış sorusu tek kelimeyle cevaplanabilir iki seçenekli: "Luck or genius?"
- **Rivayet = rivayet (v1.4, kanca dahil):** lanet, kehanet, doğrulanmamış söz/olay asla kesin gerçek gibi yazılmaz; ilk cümlede bile `Legend says` / `reportedly` / `so the story goes` ya da soru biçimi ("Did one man really curse Benfica?"). Derleyici yakalar, kalite kontrolü BAŞARISIZ verir.
- ElevenLabs etiketlerini sen ekle (Eleven v4): `[dramatic]`, `[serious]`, `[excited]`, `[curious]`, `[pause]`. Her 1-3 cümlede bir, abartmadan; ilk kelime `[dramatic]` ya da `[excited]`, asla `[whispers]`.
- Skorları "three-nil" değil "3-0" yaz; yıllar rakamla.

## 3. Seslendirme + zamanlama
```
python3 tools/viral.py voice videolar/<klasör>
```
`build/voice_raw.mp3` (profil anlatıcısı: `python3 tools/voice_selector.py videolar/<klasör>` ile kontrol, ses ayarları `brand/voices.json`) → uzun sessizlikler kısaltılmış `build/voice.mp3` (`tools/trim_pauses.py`: baş 0,06 sn, cümle arası en fazla 0,45 sn; kapatmak için `FOOTIGMA_NO_TRIM=1`), `script.txt` (etiketsiz) ve `build/aligned.json` üretir. voice.mp3 varsa TTS atlanır; metni değiştirdiysen önce `build/voice.mp3`, `build/voice_raw.mp3`, `build/words.json`, `build/aligned.json` dosyalarını sil. Süre 65 sn'yi geçerse metni kısalt (en fazla %6 `atempo` hızlandırma kabul). Yanlış okunan bir isim duyarsan `brand/pronunciations.json` → `map`'e ekle (yalnız seslendirmeye uygulanır). Kalan karakter: `GET https://api.elevenlabs.io/v1/user/subscription`.

## 4. Görseller (önce Commons, sonra Yandex)
Adı geçen her kişi, kulüp, stadyum ve olay için gerçek görsel. Sıra:
1. **Önce depoda var mı bak:** `videolar/*/img/` içinde aynı oyuncu/stadyum varsa yeniden kullan.
2. **Wikimedia Commons (lisanslı, öncelikli):** cdl.py'yi `timeout 150` ile çalıştır: `timeout 150 python3 tools/cdl.py videolar/<klasör>/build/cand jobs.json 6` — jobs: `[["anahtar", "arama sorgusu"], ...]` (ör. `["gerrard", "Steven Gerrard Liverpool"]`). Lisans ve kaynak `build/cand/_index.json`'a yazılır. İlk 429/bağlantı hatasında "COMMONS ERİŞİLEMİYOR → Yandex" yazıp çıkar (kod 3), 120 sn'de durur; o zaman ya da sonuç yoksa 3. adıma geç, bekleme.
3. **Yandex (yedek):** yalnız Commons'ta bulunamayan anahtarlar için `python3 tools/ydl.py videolar/<klasör>/build/cand jobs.json 8`.
- `python3 tools/sheet.py sheet.jpg <dosyalar...>` ile temas sayfası yap, Read ile bak. Seçim kuralları:
  - Doğru kişi/olay olduğunu doğrula (forma numarası, kulüp, yıl). Yanlış oyuncu kullanmaktansa grafik kullan.
  - **Filigranlı (Getty, AP, Reuters, PA, Alamy, Shutterstock), ajans künyeli ya da TV yayınından alınmış karelerden kaçın.** Yapay zekâ üretimi görsel kullanma.
  - Görsel bulunamayan anlar için boş ekran yerine kodla çizilen bileşenleri kullan: `G('score'|'clock'|'versus'|'stats'|'career'|'trophy'|'player'|'tactic'|'transfer', ...)`, `K` (büyük tipografi), `N` (sayaç), harita (`map`).
  - **Görsel = cümle:** storyboard'daki her sahne için o sahnede söylenen kişi/olay/maçın görselini ara (ör. "Chelsea Tottenham 2 May 2016 Hazard equaliser"); uzun cümle ya da zirve için 2-4 görsel. Görsel yoksa o maçın oyuncusu/stadı ya da grafik; başka bir maçın/kulübün görseli kullanılmaz. Seçtiğin her görseli `IMGINFO`'ya yaz.
  - **Aynı kişinin farklı fotoğrafları (v1.4):** bir kişi birden çok sahnede görünecekse her sahne için farklı arşiv fotoğrafı ara (yıl/maç/yer/"portrait"/"bench"/"training" ile çeşitlendir). `cdl.py`/`ydl.py` aynı ya da çok benzer fotoğrafı ikinci kez kaydetmez ("KOPYA"). `IMGINFO`'ya kişi + olay + tarih + yer yaz; dönem uyumu derleyicide kontrol edilir.
  - Her sahne için ayrı, bağlama uygun sorgu yaz (kişi + kulüp + yıl + olay, ör. `"Jerzy Dudek Liverpool 2005"`); dönem uyumu önemli (2005 hikâyesinde 2005 formaları).
- Seçilenleri `videolar/<klasör>/img/<anahtar>.jpg` olarak kopyala. `README.md`'ye **her görsel için** kaynak sayfa URL'si ve (varsa) lisans/yazar yaz; Yandex'ten gelenleri "Yandex – <orijinal URL>" diye işaretle.
- **Görsel kontrolü (zorunlu):** `python3 tools/img_check.py videolar/<klasör>` → çözünürlük, netlik, en-boy oranı, aynı/benzer fotoğraf, gereksiz tekrar. Kısa kenarı 500 px altı görsel kullanılmaz; 900 px altı tam ekran (`full`) yapılmaz (yönetmen otomatik `blur`/`parallax` seçer). Hiçbir görsel esnetilmez; kırpma odak noktasına göre yapılır.

## 5. Sinematik sahne (`build/storyboard.py`) — varsayılan
Motor: `sinematik/motor/dosya.js`; derleyici `sinematik/motor/derle.py`; hat `sinematik/motor/uret.sh`. Örnekler: `sinematik/ornekler/salih-bozok/build/storyboard.py` (11 dk, harita dahil).
Klasör yine `videolar/<YYYY-MM-DD>-<slug>/` (Metricool raw URL'leri aynı kalır). Görseller `img/<anahtar>.jpg` (.jpg tercih, ≤1600 px).
`build/storyboard.py` sahneleri metindeki sırayla, kelimeye bağlı yazar. Zaman = `build/aligned.json`'da o kelime grubunun başlangıcı (birebir metinden kopyala; noktalama ve kesme işareti önemsiz):
```python
BASLIK = 'Konu: kısa açıklama'; TL_YEARS, TL_EVERY, TL_START = [1600, 1650], 10, 1622.4   # alttaki yıl şeridi
SC('board', 'Sahnenin ilk kelimeleri', [            # mekân: 'board' (zümrüt pano), 'dark' (karanlık), 'map' (harita)
    P('osman', 'kelime grubu', 'İSİM BANDI', w=820, crop=[0,0,1,.72], shift=-1.2),   # polaroid (shift<0: ilk karede hazır)
    TI('kelime', '“BÜYÜK\nBAŞLIK”', 120, x=0, j=1, lineAt=[0, 'ikinci satır kelimesi']),  # başlık; j=1 öncekiyle aynı kadraj
    TG('kelime', 'KÜÇÜK', '1622', 'ALT SATIR'),     # manila etiket
    DC('kelime', ['BAŞLIK', 'KAYNAK', 'TARİH'], 'DAKTİLO ANAHTAR', keyAt='kelime', stamp=dict(text='DAMGA', t='kelime', x=.1, y=.3, rot=-.1)),
    BD('kelime', 'SİYAH BANT', red=True, size=80),   # ebeveyninin altına iner
    TH('osman', 'tag1'),                             # altın ip (görsel anahtarı / tag1 / doc1)
    HT('osman', 'kelime', crop=[.1,.02,.8,.55], w=1100),  # nokta portre (dark)
    CT('kelime', 0, 17, 'v => Math.round(v) + " YAŞINDA"', 220, dur=1.0, sub='ALT'),  # sayaç
    ST('kelime', 'ÜSTÜ ÇİZİLEN', 'çizilecek kelime', 120),
], year=1622.4, glitch=[('kelime', .35, .8)], boom=True)
SC('map', 'kelime', [RT('kelime', ['istanbul', 'ankara'], 1.2), GD('kelime', 'ankara', 'ANKARA', square=True)],
   cam=[(-.4, 'istanbul', .2), ('kelime', 'ankara', .3)])    # şehirler: derle.py içindeki PL sözlüğü (yoksa [lon, lat])
```
**v1.4 (bağlayıcı):** director SKILL "3c. v1.4 kuralları": rivayet kanca dahil hedge'li; aynı fotoğraf tekrar yok (`reuse=True` bilinçli); `IMGINFO` kişi+olay+tarih+yer, dönem kontrolü; başlık = altyazı tekrarı yok; mobil tablo (`G('table')` 4. sütun sonuç sembolü); semboller (`icon=`, `G('icons')`); `G('final')`, `G('trophy', lost=True)`; 2-3 anahtar an `key=True`; kapanış 3-4 sn.

**v1.3 (bağlayıcı):** director SKILL "3b. v1.3 kuralları": blur varsayılan değil (yatay → pan), görselsiz yazı sahnesi en fazla 2, aynı fotoğraf en fazla `max_hold` sn (`imgs=[...]`), art arda aynı kompozisyon yok, her görsel için `IMGINFO`, ekrandaki her sayı seslendirmede söylenir, 1 climax sahnesi (kupa/zirve, montaj `imgs`), kapanış 3-4 sn (v1.4; slogan + soru tek kartta, storyboard'a yazılmaz). Derleyicinin `KONTROL` satırları render'dan önce sıfırlanır.

**v1.2:** storyboard `.claude/skills/sinematik/SKILL.md` → "v1.2 çekim katmanı" API'siyle yazılır (`SH`, `K`, `N`, `LT`, `G`). Yukarıdaki pano örneği yalnızca gizem/araştırma sahneleri içindir; profil izin vermiyorsa derleyici `SC('board'|'dark')` sahnelerini otomatik tam ekran çekime çevirir. Kurallar: **ilk sahne `SH('full', ...)` net yüz + büyük kanca başlığı `K(...)` (ilk karede, `lead=0`)**, karanlıktan/logodan açılış yok; her cümlenin tek kahramanı; art arda aynı kompozisyon yok; skor/gol/kupa anları `G('score'...)`/`G('trophy'...)` + `peak=True`; ortadaki "would you?" sorusu `type` sahnede büyük yazı; kapanış repliği `type` sahnede (slogan kartı motor tarafından otomatik eklenir, storyboard'a yazma).
Kontrol: `bash sinematik/motor/uret.sh videolar/<klasör> stills` → `videolar/<klasör>/stills/_sayfa.jpg`'yi Read ile incele (yazı taşması, boş pano, yüzü örten yazı); storyboard'u düzelt, yeniden `stills`.
- **Kapak (zorunlu):** varsayılan `kapak.json` = `{"bg": "full", "photo": "img/<net-yüz>.jpg", "name": "OYUNCU ADI", "title": ["KANCA", "İKİNCİ SATIR"], "title_red": 2}` (tam ekran fotoğraf, odak otomatik, altın vurgu satırı). Pano stili (`bg: cork|dark`, `stamp`, `tag_big`) yalnızca gizem/araştırma videolarında. Son 7 videonun kapaklarıyla aynı düzeni art arda kullanma. `uret.sh final` kapağı ilk 2 kareye gömer.


**Futbol bileşenleri (FOOTIGMA, `derle.py`):**
```python
SB('kelime', 'LIV', 'MIL', '3 : 3', '2005 FINAL')          # skor tabelası; skor değişimi = ardışık SB'ler. Yalnız doğrulanmış skor.
TB('kelime', [[.2,.5,'#C9A66B'],[.6,.4,'#F5F5F5']], [[.2,.5,.6,.4]])   # taktik tahtası; gerçek dizilişe dayanmıyorsa BD('...','SCHEMATIC') ekle
FX('kelime', 'versus', 'THE RIVALRY', ['MESSI','RONALDO'])  # kind: trophy, clock, player, versus, quote, jersey, ticket, career, news, evidence (en fazla 3-4 kısa satır)
```
`news`/`ticket` özgün editoryal grafiktir; gerçek gazete ya da bilet gibi sunulmaz. `quote` yalnız kaynağı olan bir söz için.
Altyazı (profil stilinde, en fazla 2 satır, isim/sayı vurgulu), sol üstte küçük FOOTIGMA yazısı ve 2-3 sn kapanış kartı motor tarafından otomatik çizilir. Ayar: `production.json` → `overrides.look.captions` (ör. `{"words": 2}`).

## 6. Render
`bash sinematik/motor/uret.sh videolar/<klasör> final` (60 sn ≈ 4-5 dk; yarıda kalırsa aynı komut kaldığı yerden sürer) → `video.mp4` (< 90 MB) + `kapak.jpg`. Arka planda çalıştır. Bitince 3-4 kare çıkarıp bak (ilk kare kapak, ikinci saniyede yüz + kanca).
Render'ı `run_in_background` ile başlat ve bitiş bildirimini bekle; `pgrep -f "uret.sh"` ile bekleme döngüsü kurma (kendi komut satırını eşleştirir, döngü hiç bitmez).

### 6b. Görsel kalite kontrolü (zorunlu, planlama kapısı)
```
python3 tools/visual_qc.py videolar/<klasör>
```
Ölçülenler (kesin): siyah/aşırı karanlık kare oranı, ortalama parlaklık, boş alan, benzer sahneler, art arda aynı kompozisyon, pano oranı, aynı görsel tekrarı, görsel çözünürlüğü (img_report), geçişte görüntü kaybı, motor uyarıları (sığmayan yazı, uzun altyazı, küçük görsel), altyazı varlığı ve senkronu, ses yüksekliği (-14 ±2,5 LUFS), kapanış kartı, çözünürlük. Çıktı `build/qc_visual.md` + `build/qc_sheet.jpg`.
- Çıkış kodu **1 (BAŞARISIZ)** → video **planlanmaz**; sorunu düzelt (storyboard/görsel/ses), yeniden render, yeniden kontrol. İki denemede geçmezse planlama yapma, raporda nedenini yaz.
- Çıkış kodu **2 (UYARI)** → uyarıları değerlendir; yayın kalitesini düşürüyorsa düzelt, değilse raporda yaz.
- Sonra `build/qc_sheet.jpg`'ye Read ile bak ve `qc_visual.md`'deki "Claude görsel değerlendirmesi" bölümünü doldur (ilk 3 sn, çeşitlilik, atmosfer, animasyon, altyazı, tempo, doğru kişi/dönem, marka). Bu bölüm ölçüm değildir; raporda "Claude değerlendirmesi" diye ayrı yaz.
Yedek (sinematik hat bozulursa): eski motor `scenes.py` + `python3 tools/viral.py render videolar/<klasör>` (örnekler `engine/ornekler/`, `videolar/2026-11-1*/scenes.py`).

## 7. Metinler (İngilizce)
- **`aciklama.txt`:** toplam en fazla 100 karakter, 4 hashtag dahil, emojisiz. Merak uyandıran tek cümle + 4 hashtag (ör. `#football #Liverpool #ChampionsLeague #Footigma`). Ana ismin adı geçer. Python `len()` ile kontrol et.
- **`baslik.txt`:** YouTube başlığı, en fazla 70 karakter, kanca gibi; ana isim geçer.
- **`ilk_yorum.txt`:** iki seçenekli soru + paylaşım çağrısı: "Luck or genius? Type 1 or 2. Send this to the friend who still argues about it."
- **`etiketler.txt`:** YouTube etiketleri, satır başına bir tane (oyuncu, kulüp, turnuva, yıl, "football documentary").

## 8. Depoya gönder
```
git add videolar/<klasör> takvim.md && git add -f videolar/<klasör>/build/storyboard.py && git commit -m "<konu> video" && git push origin main
```
`img/` ve `build/` .gitignore'da; video, kapak, metinler, sahne.js, storyboard.py (-f ile) ve README girer. Ağ hatasında 4 kez artan beklemeyle tekrar dene. Push sonrası:
`curl -sI https://raw.githubusercontent.com/ayazkaradagg-glitch/footigma/main/videolar/<klasör>/video.mp4` → 200 ve doğru content-length.

## 9. Metricool'da planla (tek paylaşım, üç platform, 21:00)
**Ön koşul:** `tools/visual_qc.py` çıkış kodu 0 ya da 2 olmalı (1 ise planlama yok).
Markaya bağlı ağlar (29 Kasım): Instagram, TikTok, YouTube. **Facebook bağlı değil**; bağlanırsa `providers`'a `{"network":"facebook"}` ve `"facebookData": {"type": "REEL"}` ekle. Her çalıştırmada `getBrandSettings` → `networksData` ile kontrol et, bağlı olmayan ağı ekleme.
`createScheduledPost` — blogId `8426446`, info:
```json
{"autoPublish": true, "draft": false, "text": "<aciklama.txt>",
 "media": ["https://raw.githubusercontent.com/ayazkaradagg-glitch/footigma/main/videolar/<klasör>/video.mp4"],
 "videoThumbnailUrl": "https://raw.githubusercontent.com/ayazkaradagg-glitch/footigma/main/videolar/<klasör>/kapak.jpg",
 "providers": [{"network":"instagram"},{"network":"tiktok"},{"network":"youtube"}],
 "publicationDate": {"dateTime": "<YYYY-MM-DD>T21:00:00", "timezone": "Europe/Istanbul"},
 "instagramData": {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": false},
 "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "title": "<aciklama.txt>", "isAigc": false},
 "youtubeData": {"title": "<baslik.txt>", "type": "short", "privacy": "public", "madeForKids": false, "category": "SPORTS", "tags": [<etiketler.txt>], "isAiGeneratedContent": false},
 "firstCommentText": "<ilk_yorum.txt>", "hasNotReadNotes": false, "shortener": false, "smartLinkData": {"ids": []}, "descendants": [], "mediaAltText": []}
```
- TikTok `title` ZORUNLU. YouTube `category` "SPORTS" reddedilirse "ENTERTAINMENT" ile bir kez dene ve raporda yaz.
- Yapay zekâ bayrakları `false` çünkü hat yapay zekâ görseli kullanmıyor. Bir videoda yapay zekâ üretimi bir görsel kullanılırsa üç bayrak da `true` olur.
- `VIDEO_THUMBNAIL_NOT_APPLICABLE` gelirse `videoThumbnailUrl` olmadan bir kez daha dene. Başka hata: bir kez tekrar, yine olmazsa mesajı raporda olduğu gibi yaz, takvimde `hazır` bırak.
- **Saat kaçtıysa** (rutin gecikti): en az 15 dk sonrasına, en geç 23:30'a planla; o da geçtiyse ertesi gün 21:00 değil, ertesi günün videosuyla çakışmaması için 12:00'ye koy. Raporda yaz.
- Başarılıysa takvim satırını `planlandı (21:00, tek paylaşım)` yap, commit + push.

## 9b. Uzun video (yalnız `uzun-takvim.md`'de satır varsa)
Orijinal kitteki 9b adımı geçerli (`_yedek-orijinal/.claude/skills/viral/SKILL.md`), şu farklarla: İngilizce, ≈ 1.400-1.600 kelime (~10 dk), `YATAY=1`, YouTube `"type": "video"`, `"category": "SPORTS"`; başlık kalıbı "<Player/Club>: <merak boşluğu>"; başlıkta ve kapakta ölüm/şiddet kelimesi yok. Kısa video her zaman önceliklidir.

## 10. Kontrol + rapor
- `python3 tools/analiz.py videolar/<klasör>` ile kanca kontrolü; "Tarihle başlıyor" ya da "İlk 0.6 sn'de ekranda yazı yok" uyarısı varsa planlamadan önce düzelt (metin → ses → storyboard → render).
- Render sonrası 3-4 kare çıkarıp bak: ilk kare kapak, 2. saniyede net yüz + kanca yazısı, altyazı okunuyor, yazı taşması yok.
- Kullanıcıya kısa Türkçe özet: konu, süre, yayın saati, açıklama, görsel kaynakları (Commons/Yandex sayısı), emin olunmayan noktalar.

## 11. Takvim
Takvimde bugünden sonraki 2 günün satırı yoksa yeni konu ekle. Önceki konularla çakışmasın. Haftalık karışım (her biri en az bir kez):
- "X or Y?" karşılaştırması (iki tanınmış isim),
- gizem / açıklanamayan olay (ör. Ronaldo 1998),
- büyük geri dönüş ya da imkânsız zafer,
- ihanet / skandal / kayıp efsane (kanıtlı, söylenti söylenti olarak).
