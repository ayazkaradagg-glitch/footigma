---
name: sinematik
description: Verilen futbol konusundan (FOOTIGMA, İngilizce), tamamen kodla çizilmiş sinematik "tek kesintisiz kamera" videosu üretir (yapay zekâ video üreticisi ve stok görüntü yok). Tek büyük dünya (eski harita, masa, pano) üzerinde kamera süzülür, detaylara dalar, geri çekilip yol alır; gerçek fotoğraf/belgeler dünyaya fiziksel baskı olarak düşer; her cümlenin tek bir kahramanı vardır; görsel vuruşlar söylenen kelimeye oturur. Seslendirme, satır zamanları, görseller, beat tablosu ve format konuya göre otomatik doldurulur. "/sinematik <konu>", "sinematik video", "tek plan kamera", "harita üstünde sinematik anlatım", "cinematic motion video" dendiğinde kullan.
---

# /sinematik — kodla çizilen tek plan sinematik video

Motor: `sinematik/motor/` (`core.js` kamera + dünya + efektler, `render.js` Playwright ile kare kare MP4, `geo/avrupa.js` Natural Earth kara/göl/nehir verisi, `fonts/` Cinzel, Playfair Display Italic, Caveat).
Örnek: `sinematik/ornekler/kanuni-viyana-demo/` (15 sn, 21:9, 3840x1646, 30 fps; kullanıcının beğendiği ilk video) — yeni videoya bu klasörü kopyalayarak başla, formatı dikeye çevir.

## v1.2 çekim katmanı (29 Kasım 2026) — ÖNCELİKLİ
FOOTIGMA Automation Kit v1.2 ile video artık "pano üstünde fotoğraf" sunumu değil: her sahne profile ve hikâyeye göre seçilen **tam ekran bir çekimdir**. Aşağıdaki "dosya" stili kuralları yalnızca pano (gizem/araştırma) sahneleri için geçerlidir; çakışırsa bu bölüm kazanır. Önce `.claude/skills/director/SKILL.md` ile seriyi seç (`production.json`).

### v1.4 değişiklikleri (öncelikli, Benfica değerlendirmesi)
- `spotlight` kompozisyonu: tam ekran görsel, odak noktasına ışık, çevre karanlık, tepeden huzme + toz, alt köşe çerçeveleri. `key=True` sahnelerde profil `look.key_layout='spotlight'` ise otomatik (mysteries, dark-side); diğerlerinde `hero` (güçlü yakınlaşma). Anahtar anlara sinema bantları + altın çizgi süpürmesi + kısa ışık.
- `SH(..., key=True)` anahtar an, `reuse=True` bilinçli fotoğraf tekrarı. Aynı fotoğraf ikinci kez gelirse derleyici aynı kişinin aynı döneme uyan başka fotoğrafını koyar (IMGINFO'dan), yoksa `KONTROL`.
- Sembol kütüphanesi `ICON` (shots.js): `cup, cup_broken, ball, x, check, star, hourglass, calendar, flame, crown, eye, lock, whistle, boot, clock, medal`.
- Grafikler: `G('table', rows=[[yıl, ad, sonuç, 'W'|'L'|'D'|sembol]], title, hl, max=5)` mobil tablo (büyük yazı, ayrı sütunlar, ≤5 satır görünür + kaydırma, satır söylendiği an gelir, o anki satır vurgulu); `G('streak', n, icon='cup_broken', miss=[i,..])`; `G('final', year, comp, opp, venue, score, won)`; `G('icons', items=[[sembol, etiket, alt], ..], title)`; `G('trophy', lost=True)`.
- Altyazı: büyük başlık aynı sözleri yazıyorsa o parça gizlenir; boş yuva yoksa en az çakışan yuva.
- Kapanış 3-4 sn: slogan + kısa soru seslendirilir, "COMMENT BELOW" yalnızca kartta (`look.closing.cta`).
- Rivayet (`RUMOURS` + lanet/kehanet kelimeleri) hedge'siz cümle ya da başlıkta `KONTROL rivayet` → kalite kontrolü BAŞARISIZ. `IMGINFO` yılı ile anlatılan yıl > 2 yıl farklıysa `dönem uyumsuz` → BAŞARISIZ.

### v1.3 değişiklikleri
- Yeni `pan` kompozisyonu (yatay görseller); `full` artık 2.5D derinlikli (arka katman yumuşak ve ters yönde, özne net ve daha çok yaklaşır); `type` + `img` = görsel üstte net, yazı altta; görselsiz `type` hareketli grafik zemin kullanır. `blur` yalnızca küçük görseller için.
- `SH(..., imgs=['b','c'])`: aynı sahnede ek görseller (uzun cümle, montaj). `climax=True`: zirve sahnesi. `lock=True`: yönetmen kompozisyonu değiştirmez. `about='...'`: sahnenin konusu (görsel ilişki kontrolüne eklenir).
- `IMGINFO = {anahtar: 'kim, ne, nerede, ne zaman'}` storyboard'da zorunlu (görsel-cümle kontrolü).
- `N(...)`: fark < 20 ise saymaz, doğrudan doğru değerle gelir (`roll=True` ile zorlanır).
- Yeni grafikler: `G('table', rows, hl, frm, title)`, `G('streak', n, label, sub)`.
- Altyazı aynı tasarımda; ekrandaki başlık/grafik/isim bandıyla çakışırsa otomatik olarak boş yuvaya (%73,5 → %77 → %69 → %64,5) kayar.
- Kapanış kartı slogan söylendiği an açılır (logo + slogan + soru + çağrı, v1.4: ~3-4 sn); slogan/soru yazılarını storyboard'a koyma.
- Derleyici çıktısındaki `KONTROL` satırları (sayı tutarsızlığı, görsel ilişkisi, uzun tutuş, yazı sahnesi sayısı) render'dan önce düzeltilir.

### Kompozisyonlar: `SH(layout, 'ilk kelimeler', items=[...], img=..., ...)`
| layout | Ne | Ne zaman |
|---|---|---|
| `full` | Görsel bütün dikey ekranı kaplar; akıllı kırpma (yüz/odak), Ken Burns + 2.5D derinlik | ikonik an, net yüz, kanca karesi (görsel kısa kenarı >= 900 px) |
| `pan` | Yatay görsel tam yükseklikte, bir ucundan öbür ucuna yavaş belgesel taraması | stadyum, takım, kalabalık, maç anı (yatay görseller) |
| `blur` | Aynı görselin bulanık büyütmesi arka planda; görsel küçük ve ortada | YALNIZCA kısa kenarı < 700 px görseller |
| `parallax` | Bulanık arka plan ve öndeki görsel ters yönlerde, farklı hızlarda kayar; ışık katmanı | duygusal / nostaljik anlar (`img2` verilirse arka plan o olur) |
| `split` | Üst yarı `img`, alt yarı `img2`; takım renkleri (`colors`), etiketler (`labels`), VS rozeti | iki oyuncu, iki takım, önce/sonra |
| `type` | Büyük dinamik tipografi, sayaç ya da grafik; `img` verilirse görsel üstte net, yazı altta; verilmezse hareketli grafik zemin | skor, istatistik, soru (görselsiz en fazla 2 sahne) |
| `spotlight` | Tam ekran görsel, odak noktasına ışık, çevre karanlık, tepeden huzme (v1.4) | anahtar an (`key=True`), gizem / karanlık taraf |
| `auto` | Yönetmen seçer (profil ağırlıkları + görsel oranı/çözünürlüğü + art arda aynı olmama) | emin değilsen |

Parametreler: `img`, `img2`, `move` (`in/out/left/right/up/down/still`), `kb` (zoom miktarı), `focus=[x,y]` (0-1, otomatik odağı ezer), `focus2`, `color=False` (siyah-beyaz), `grade={'brightness':..}`, `bg=['#koyu','#açık']`, `colors=['#takım1','#takım2']`, `labels=['ÜST','ALT']`, `tr` (`cut/fade/push/zoom/flash/dip/glitch` ya da `{'type':..,'dur':..}`), `peak=True` (gol/kupa: flaş+parçacık+kalabalık), `fx` (`dust/confetti/sparks/none`), `reveal` (`wipe/iris/blinds`), `year`, `lead`, `glitch`, `boom`.

### Ekran öğeleri (items)
- `K(at, 'METİN\nİKİNCİ SATIR', size=150, style=None, color=None, slot=None, y=None, sub=None, until=None)` — dinamik tipografi. `style`: `slam`, `rise`, `stamp`, `type`, `fade` (varsayılan profilden). `*kelime*` vurgu renginde. Ekrana sığmazsa otomatik küçülür.
- `N(at, 0, 6, suffix=' MIN', sub='THREE GOALS', dur=1.2)` — sayaç (prefix, suffix, dec).
- `LT(at, 'STEVEN GERRARD', sub='LIVERPOOL · CAPTAIN')` — isim bandı (alt üçte bir).
- `G(kind, at, **p)` — yayın tarzı futbol grafikleri:
  - `G('score', at, home='MIL', away='LIV', score='3-1', prev='3-0', minute="54'", label='FINAL', colors=['#FB090B','#C8102E'], event='GOAL')` — değişen skor rakamı animasyonla döner, gol rozeti.
  - `G('clock', at, frm=0, to=54, dur=1.4, label='MINUTE', seconds=False)` — maç saati (frm/to dakika).
  - `G('versus', at, names=['Messi','Ronaldo'], subs=['BARCELONA','REAL MADRID'], imgs=['messi','ronaldo'], colors=[..])`
  - `G('stats', at, names=['Liverpool','Milan'], rows=[['Shots',14,15],['Possession',48,52]], colors=[..])` — gerçek, kaynaklı sayılar.
  - `G('career', at, nodes=[[1998,'LIVERPOOL'],[2015,'LA GALAXY']], focus=0)` / `G('timeline', ...)` aynı.
  - `G('trophy', at, title='Champions of Europe', sub='ISTANBUL · 2005')`
  - `G('player', at, img='gerrard', name='Steven Gerrard', sub='LIVERPOOL · CAPTAIN', lines=[['Apps',710],['Goals',186]])`
  - `G('tactic', at, players=[[x,y,takım,numara],..], arrows=[[x1,y1,x2,y2],..], ball=[[x,y],..], colors=[..], title='..', verified=False)` — dikey saha; doğrulanmamışsa "SCHEMATIC".
  - `G('transfer', at, frm='Santos', to='Barcelona', fee='€88M', year=2013)` (frm/to kulüp adları)
- Yuvalar (otomatik): logo %7 | skor %16,5 | üst başlık %25 | görsel odağı %41 | alt başlık %53,5 | isim bandı %65,5 | altyazı %73,5. Aynı yuvadaki sonraki öğe öncekinin yerini alır. Elle: `slot='top'|'mid'|'low'` ya da `y=0.3`.

### Otomatik olanlar (her videoda)
- Profil renk derecelendirmesi, vinyet, ton; Ken Burns kamera; profil geçişi; zirvede flaş/parçacık.
- Altyazı: anlamlı kısa parçalar (profil kelime sayısı, en fazla 2 satır, ~20 karakter/satır), kelime kelime senkron, isimler ve sayılar vurgu renginde, güvenli alanda (yükseklik %68-%79, genişlik %8-%86). Ek vurgu: storyboard'da `HIGHLIGHT = ['Dudek', ...]`.
- Sol üstte küçük FOOTIGMA yazısı (görselleri kapatmaz); sonda 2-3 sn kapanış kartı: logo + "EVERY LEGEND HIDES A STORY".
- Eski `SC('board'|'dark', ...)` sahneleri, profil pano izni vermiyorsa (ya da pano oranı %40'ı geçiyorsa / art arda ise) otomatik olarak çekime dönüştürülür; ilk sahne her zaman tam ekran kanca karesidir. Zorlamak için `SC(..., board=True)`.
- Alt zaman şeridi artık varsayılan olarak kapalı (`TL_SHOW = True` ile açılır).
- v1.1 görünümünü birebir üretmek için: `FOOTIGMA_LEGACY=1 bash sinematik/motor/uret.sh ...`

### Örnek (v1.2)
```python
SH('full', 'Liverpool were 3-0 down', img='gerrard', move='in', lead=0, items=[
    K('Liverpool were', 'LIVERPOOL\n*3-0* DOWN', 170),
    G('score', 'at half-time', home='MIL', away='LIV', score='3-0', minute='HALF-TIME', colors=['#FB090B', '#C8102E']),
])
SH('split', 'Paolo Maldini scored', img='maldini', img2='crespo', labels=['Maldini 1\'', 'Crespo 39\' 44\''], colors=['#FB090B', '#111111'])
SH('type', 'Three goals in six minutes', items=[N('Three goals', 0, 6, suffix=' MIN', sub='THREE GOALS')], peak=True)
```
Tam örnek: `videolar/2026-11-30-istanbul-2005-v12/build/storyboard.py`.

### Kontrol
`bash sinematik/motor/uret.sh <klasör> stills` → `stills/_sayfa.jpg` (Read ile bak). Final render sonrası `python3 tools/visual_qc.py <klasör>` (bkz. viral SKILL adım 6).

## Kullanıcının asıl isteği (aynen uygulanacak şablon)
Aşağıdaki şablondaki köşeli parantezli yerleri **kullanıcıya sormadan** konuya göre doldur (kullanıcı "bana hiçbir şey sorma" dedi):

- **Script / voiceover:** konuyu araştır (WebSearch, en az iki kaynak), İngilizce metni yaz, seslendir: `tools/tts.py` ELEVENLABS_VOICE_ID sesini kullanır (`lang.txt` = `en`). Süre hesabı: ~2,6 kelime/sn. Süre birkaç saniye taşarsa `ffmpeg -af atempo=` ile en fazla %6 hızlandır.
- **Line timings:** `python3 tools/viral.py voice <klasör>` → `build/aligned.json` (faster-whisper + hizalama). Hızlandırdıysan zamanları aynı oranla böl (`build/words.json`).
- **Photos of the real people/places/objects:** önce depodaki `videolar/*/img/`, sonra `tools/cdl.py` (Wikimedia Commons, lisanslı), bulunamazsa `tools/ydl.py` (Yandex). Filigransız, ajans künyesiz, doğru kişi; kaynakları README'ye yaz. Görsel yoksa `SB`/`TB`/`FX` grafikleri.
- **Style references:** FOOTIGMA varsayılanı: koyu zümrüt (#142D23) pano ve siyah (#0B0F0D) zemin, antik altın (#C9A66B) vurgu ve ip, Oswald kalın başlıklar, Plex Mono etiketler; yumuşak ışıma, vinyet, hafif film greni. Kırmızı yok; vurgu rengi altın. Kapanışta "Every legend hides a story."
- **Format:** kullanıcı ölçü belirtmediği sürece **her zaman 9:16, 1080x1920, 30 fps** (dikey). Yatay ancak açıkça istenirse (ör. 21:9, 3840x1646). Süre **seslendirme süresine tam eşit** (`dur` = ses süresi, kare = round(dur*fps)).
- **Dikey için:** örnek sahne 21:9'dur; dikeye geçerken `format.json` ve `FORMAT`'ı 1080x1920 yap, ekran dar olduğu için kamera `z` değerlerini yaklaşık 1/3'e indir (aynı alan görünsün), etiketleri büyüt (`size * z` ≥ 110 px) ve önemli şeyleri ekranın ortasında (y %30-%70) tut.

### THE STYLE
- Bütün video, tek büyük dünya üzerinde TEK kesintisiz kamera hareketi. Kesme yok, slayt değişimi yok. Kamera süzülür, detaya dalar, yol almak için geri çekilir, yeniden dalar.
- Hareket yumuşak ve çekilmiş gibi: her başlangıç/duruş yumuşak (motor zaman tabanlı Hermite eğrisi kullanır, C1 sürekli). Kamera asla ölü durmaz: beklemelerde bir sonraki yöne yavaşça kayar (iki anahtarı hafif kaydırarak koy). Hafif el kamerası, hızlı harekette hareket bulanıklığı, film greni, yumuşak ışıma, vinyet (motor otomatik yapar).
- Gerçek fotoğraf ve belgeler dünyaya fiziksel nesne olarak düşer (baskı, kâğıt, kupür), hikâyenin geçtiği yere.

### STORYTELLING AND READABILITY RULES (en önemli)
1. Her anlatım satırına tek fikir. Her satırın ekranda TEK kahramanı var (bir fotoğraf, bir kelime ya da bir belge); geri kalan her şey geri çekilir (`BEATS[].hero`, `mapDim`).
2. Her ifade ekranda bir kez görünür, asla tekrarlanmaz. Anlatıcı söylüyorsa ya gerçek belgede göster ya ekrana yaz, ikisini birden asla.
3. Dolgu yazı yok. Belgelerdeki gövde metni okunmaya çalışılacak kelimeler değil, kâğıt gibi okunan yumuşak gri çizgiler olsun.
4. Büyük, okunur tipografi: kahraman kelimeler çok büyük, etiketler asla küçük değil. Telefonda bir saniyede okunmuyorsa ya çok küçük ya çok fazla. (Pratik ölçü: kahraman kelime ekranda yüksekliğin en az %8'i; `size * z` ≥ 0,08 × H.)
5. Az, çoktur. Hikâyenin parçası olmayan süs (rastgele bant, damga, not, fazla etiket) yok.
6. Görsel anlar tam söylenen kelimeye oturur: kelime söylenirken daire çizilir, vuruşta damga iner (`t0` = kelimenin `s` zamanı).

### PROCESS
- İnşa etmeden önce **beat tablosu** yaz: zaman → anlatım → ekrandaki tek kahraman → ekrandaki yazı. Kullanıcıya göster. (Kullanıcı soru istemiyorsa tabloyu `README.md`'ye ve son rapora koy, beklemeden devam et.)
- Acele etme. Kalite hızdan önemli. Daha fazla şey eklemek yerine tasarım, akıcı hareket ve netlik.
- Son render'dan önce kendi işini kontrol et: her beat'ten still (`node sinematik/motor/render.js <klasör> stills 0.3,2.5,...`) ve kamera hareketlerinden ardışık kare dizileri çıkar; kalabalık, zor okunan, üst üste binen ya da sarsılan/aniden duran her şeyi düzelt.
- Son MP4'ü seslendirmeyle senkron, tam bu formatta teslim et.

## Görünüm: "dosya" stili (kullanıcının referansları, `sinematik/referans/dosya/01-16.png`)
Kullanıcı bu görünümü istedi; yeni videolarda varsayılan budur. Motor: `motor/dosya.js` (örnek: `ornekler/fahreddin-dosya/`, `index.html` bu motoru ve Plex Mono / Special Elite / Cormorant / Oswald fontlarını yükler). Eski parşömen görünümü `motor/core.js` ile yalnızca istenirse.
- Dünya: koyu camgöbeği belgesel haritası (taralı kara, ince ışıyan kıyı), üstünde zümrüt pano(lar) (`BOARDS`). Kamera koyu haritadan panoya, oradan tekrar haritaya süzülür.
- Nesneler: `halftone` (siyah üstünde nokta portre + kırmızı ışık), `polaroid` (gri tonlu baskı, siyah mono isim bandı, kırmızı raptiye, `brackets` odak köşeleri), `tag` (manila dosya etiketi: DOSYA + büyük yıl), `doc` (daktilo belge: başlık, gri satır, karartma, daktiloyla yazılan anahtar cümle + kırmızı daire, isteğe bağlı damga), `thread` (iki raptiye arası kırmızı ip), `glowdot` (turuncu ışıyan şehir + mono etiket + kesikli kare + nişangâh), `title` (ince büyük serif, yanlarda çizgi), `strike` (mono yazı, söylenince kırmızı çizgiyle üstü çizilir), `region`.
- Ekran katmanı: altta yıl çizgisi (`TIMELINE`), turuncu toz zerreleri, camgöbeği gölge / sıcak ışık renk, spot vinyet, gren.
- Kamera yavaş: ekran hızı ~400 px/sn'yi geçmesin (kullanıcı "kamera çok hızlı" dedi); nesneleri kameranın yolu üstünde sırala, uzak zıplama yok.

## Hızlı hat: storyboard derleyici (varsayılan, 15 Kasım)
Günlük videolar ve yeni sinematikler artık bununla üretilir (`/viral` adım 5-6'da tam örnek):
- `build/storyboard.py`: `SC(mekân, ifade, [nesneler])` sahneleri, nesneler kelimeye bağlı (`P` polaroid, `TI` başlık, `TG` etiket, `DC` belge, `BD` bant, `TH` ip, `HT` nokta portre, `CT` sayaç, `ST` üstü çizili, `RG` bölge yazısı, `GD`/`RT` harita noktası/rota).
- `python3 sinematik/motor/derle.py <klasör>` → yerleşim, kamera, BEATS, TIMELINE otomatik (`YATAY=1` ile 16:9 sürüm `<klasör>-yatay/`).
- `bash sinematik/motor/uret.sh <klasör> stills|final` → kontrol sayfası ya da kapaklı, sesli `video.mp4`; ses `motor/ses.py` (`SHOT=1` glitch anlarında silah sesi).

## Kapak (zorunlu, kullanıcı isteği)
TikTok kişisel hesapta `videoThumbnailUrl`'yi yok sayar ve kapağı videonun içinden seçer; Fahreddin videosunda ızgarada yalnızca "1918" etiketi göründü. Bu yüzden her sinematik videoda:
1. `kapak.json` yaz ve `python3 sinematik/motor/kapak.py <klasör>/kapak.json <klasör>/kapak.jpg` ile "dosya" stilinde kapak üret: zümrüt pano (`bg: cork`, adı eski kaldı) ya da karanlık (`dark`), raptiyeli gri polaroid + siyah mono isim bandı, kırmızı ip ile bağlı manila yıl etiketi, kırmızı lastik damga ve **üstte iki satır kalın başlık** (siyah bant + kırmızı kenar; `title_red` ile bir satır kırmızı kutu). Örnek: `sinematik/ornekler/fahreddin-dosya/kapak.json`.
2. Başlık videonun kanca vaadi olsun, kısa ve şok/soru (ör. "PADİŞAHA BİLE / TESLİM OLMADI"); konu adı (ör. ÇÖL KAPLANI) damgaya gider. Satır başına ~14 karakter. Diğer kanal kapaklarıyla aynı okunurlukta olmalı: 3:4 ızgara kırpmasında (y 240-1680) ve 150 px genişlikte okunur. Yazı yüzün üstüne binmez, ip yüzün üstünden geçmez.
3. Kapağı videonun **ilk 2 karesine** göm (TikTok ilk kareyi alır):
   `ffmpeg -i video.mp4 -loop 1 -i kapak.jpg -filter_complex "[1:v]scale=1080:1920,format=yuv420p[k];[0:v][k]overlay=enable='lt(n\,2)':shortest=1[v]" -map "[v]" -map 0:a -c:v libx264 -preset slow -b:v 4300k -maxrate 6500k -bufsize 9000k -pix_fmt yuv420p -c:a copy -movflags +faststart video_k.mp4`
4. Metricool'da `videoThumbnailUrl` olarak da `kapak.jpg` ver. Dosya GitHub raw için 100 MB'ın altında olmalı (yukarıdaki bit hızı 2:24 için ~78 MB).

## Klasör ve dosyalar
```
sinematik/ornekler/<slug>/
  tts.txt          seslendirme (etiketli)      format.json  {"w","h","fps"}
  index.html       motor + sahne yükleyici      sahne.js     FORMAT, WORLD, IMAGES, OBJECTS, CAMERA, BEATS
  img/             gerçek görseller             audio.py     ses + sessiz sinematik alt katman → build/mix.wav
  README.md        beat tablosu, kaynaklar, görsel kaynakları
```
`sahne.js` öğeleri:
- `WORLD`: projeksiyon (`lon0`, `lat0`, `k` birim/derece, `latc`), harita dikdörtgeni `map {x,y,w,h}`, ızgara sınırları. Başka bölge gerekirse `motor/geo/` için Natural Earth'ten yeni `.js` üret (bkz. örnekteki Python kırpma adımı, `ne_50m_land`, `ne_50m_lakes`, `ne_50m_rivers_lake_centerlines`).
- `OBJECTS` tipleri: `city` (mürekkep nokta), `route` (çizilerek uzayan kırmızı rota, `dash` deniz yolu), `label` (mürekkeple soldan sağa yazılan büyük etiket + italik alt satır), `circle` (elle çizilen daire), `print` (düşen fiziksel baskı; `caption`, `tone`, `fx(ctx,t,x,y,w,h)` ile yağmur/kar gibi efekt).
- `CAMERA`: `{t, x, y, z}` anahtarları (dünya koordinatı, z = piksel/birim). Hızlı yolculuklarda geri çekil (z küçük), varışta dal (z büyük). Son anahtar = video sonu.
- `BEATS`: `{t, hero:[id...], mapDim}`; kahraman olmayanlar yumuşakça geri çekilir.

## Komutlar
```
cd /home/user/footigma
python3 tools/viral.py voice sinematik/ornekler/<slug>          # ses + kelime zamanları
export NODE_PATH=/home/user/footigma/vendor/claude-animation-skills/kit/node_modules CHROME=/opt/pw-browsers/chromium
cd sinematik && node motor/render.js ornekler/<slug> stills 0.5,3,6     # kontrol kareleri
bash ornekler/<slug>/build/render.sh                                  # 4 işçiyle paralel render → build/silent.mp4
cd ornekler/<slug> && python3 audio.py && ffmpeg -i build/silent.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -shortest video.mp4
```
Makinede GPU yok; 4K kare ~1-2 sn, 1080x1920 kare daha hızlı. 15 sn ≈ 450 kare, 4 işçiyle ~5-10 dk.

## Rapor
Kullanıcıya: beat tablosu, süre/format, kullanılan görseller ve kaynaklar, temkinli verilen noktalar; video dosyasını SendUserFile ile gönder.


## FOOTIGMA futbol bileşenleri
`derle.py` ek kurucuları (ayrıntı ve örnek: `.claude/skills/viral/SKILL.md` adım 5):
- `SB(at, home, away, score, minute='')` skor tabelası (yalnız doğrulanmış skor; skor değişimi için ardışık SB).
- `TB(at, players, arrows)` taktik tahtası; `players` = `[[x,y,renk], ...]` (0-1), `arrows` = `[[x1,y1,x2,y2], ...]`. Gerçek dizilişe dayanmıyorsa `BD(..., 'SCHEMATIC')`.
- `FX(at, kind, title, lines)` kind: trophy, clock, player, versus, quote, jersey, ticket, career, news, evidence; en fazla 3-4 kısa satır. `news`/`ticket` özgün grafik, gerçek belge taklidi değil.
- Kelime kelime altyazı (3'lü gruplar, ekranın %79'u yüksekliğinde) ve sol üstte FOOTIGMA yazısı motor tarafından otomatik çizilir; klasördeki `profile.json` ile `caption_words`, `camera_drift`, `transition`, `accent` değiştirilebilir.
- Önemli yazıları ekranın ortadaki %76 genişliğinde ve %20-75 yüksekliğinde tut (platform arayüzü altta ve sağda yazıları örter).
