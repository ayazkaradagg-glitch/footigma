# CHANGELOG

## v1.4.4 — 4 Aralık 2026: Suárez denemesi için disiplin kararı grafiği (geriye uyumlu)
- `shots.js`: yeni `G('ruling', at, head=, date=, items=[...], stamp=, badge='ILLUSTRATION', cues=[[kelime], ...])` — temsilî karar kartı: başlık + tarih, okunacak madde metni olmayan gri satırlar, maddeler `rowT[i]`'de (söylendiği an) sırayla, damga `rowT[len(items)]`'te iner; sarsıntı/flaş yok. `GKIND`/`GBOX`'a eklendi.
- `derle.py`: `GKINDS` ve ipucu zamanlaması listesine 'ruling'. `ses.py`: `stamp` bir sözlük değilse eski yol atlanır; 'ruling' damgası ve madde vuruşları sentezlenir. Mevcut storyboard'ların çıktısı değişmez.

## v1.4.3 — 4 Aralık 2026: Eriksen düzeltme turu için motor ekleri (geriye uyumlu)
- `derle.py`: `SH(..., cuts=[kelime...])` — `imgs` görselleri söylenen kelimede kesilir (kelimeye bağlı montaj); `foci={anahtar: [x, y]}` görsel başına odak; `card=1.13` parallax kartını büyütür. Verilmezse eski bölme mantığı aynen çalışır.
- `shots.js`: yeni `G('cpr')` (göğüs silueti, ritmik bası, defibrilatör pedleri ve simgesi, söylendikçe CPR / DEFIBRILLATOR); `badge=True` ile "MEDICAL ILLUSTRATION" rozeti (32 px, sol alt); `G('ekg')` için `thick`, `titleSize`, `panel`, `mode='shock'` (düz → tek şok → ritim); `G('icd')` için `scale`, `dev`, `titleSize`, `sizes`; `K(..., sub='a\nb', subSize=)` çok satırlı alt satır. Parametre verilmezse çizim önceki sürümle aynıdır.

## v1.4.2 — 4 Aralık 2026: Eriksen denemesi için küçük motor ekleri (geriye uyumlu)
- `shots.js`: `G('ekg', mode='stop'|'restart'|'beat'|'flat', cues=[[kelime]])` temsilî kalp ritmi (değer/ekran bilgisi yok, "ILLUSTRATION"); `G('icd', title, lines, cues)` göğüs silueti + cihaz şeması ("ILLUSTRATION"); `ICON` 'heart', 'pulse'; anahtar an efekti `sc.calm` ise ışık flaşı çizmez.
- `derle.py`: `GKINDS` 'ekg', 'icd' (ipucu zamanlaması `cues` ile); `SH(..., calm=True)` (sağlık krizi gibi sahnelerde flaşsız anahtar an).
- `ses.py`: `production.json` → `overrides.music_phases = [[sn, "suspense"], [sn, "memorial"], [sn, "epic"]]` ile tek videoda aşamalı müzik (~2,5 sn geçiş). Verilmezse eski tek karakterli müzik aynen kullanılır.
- Bu eklerin hiçbiri mevcut storyboard'ların çıktısını değiştirmez (yeni parametre verilmedikçe devreye girmez).

## v1.4 — 29 Kasım 2026: Benfica / Guttmann laneti değerlendirmesi
Kaynak: kullanıcının Benfica videosu değerlendirmesi. Yönetmen, motor, profiller ve kalite kontrolüne kalıcı.

### Tespit (videodan)
- Guttmann'ın aynı fotoğrafları birkaç sahnede tekrar ediyor; büyük başlık ve altyazı aynı cümleyi yazıyor; final tablosu mobilde küçük ve sütunlar birleşiyor ("1963AC MILAN"); seri/kupa görselleri basit kutular; kanca cümlesi lanetin gerçek olduğunu kesin dille söylüyor; kapanış 5,5 sn.

### Değişenler
- `derle.py`: tekrar eden fotoğrafı aynı kişinin aynı döneme uyan kullanılmamış başka fotoğrafıyla değiştirme (IMGINFO adları + yıl; kulüp gibi genel adlar kişi sayılmaz), yoksa `KONTROL`; `SH(key=, reuse=)`; anahtar an kompozisyonu (profil `key_layout`); rivayet kontrolü (her cümle + `K` başlıkları, kanca cümlesi ayrıca işaretlenir; `RUMOURS` + lanet/kehanet kelimeleri, hedge ifadeleri); dönem kontrolü (IMGINFO yılı ↔ anlatılan yıl); tablo/sembol satırlarının söylendiği ana zamanlanması (sığmıyorsa `KONTROL`); başlıkla aynı sözleri yazan altyazı parçalarının gizlenmesi; kapanış 3-4 sn, çağrı (`COMMENT BELOW`) yalnızca ekranda; events.json `key`, `spot`.
- `shots.js`: `spotlight` kompozisyonu; anahtar an efekti (bantlar, altın süpürme, ışık); sembol kütüphanesi `ICON` (16 sembol, kırılan kupa animasyonu); mobil `G('table')` (büyük yazı, ayrı sütunlar, ≤5 görünür satır + kaydırma, sıralı giriş, o anki satır vurgusu, sonuç sembolü); `G('streak', icon=, miss=)`; yeni `G('final')` ve `G('icons')`; `G('trophy', lost=True)` + kazanılan kupada konfeti; altyazı gizleme ve en az çakışan yuva; daha hızlı kapanış kartı; uzun başlık alt satırı sığdırma.
- `cdl.py`, `ydl.py`: klasörde zaten olan fotoğrafın aynısı/çok benzeri (dHash ≤ 6) kaydedilmez.
- Profiller: `closing` 3,0-4,2 sn + `cta`; `key_layout` (mysteries, dark-side: `spotlight`; diğerleri: `hero`); `symbols` (seriye uygun semboller). Football Mysteries kimliği diğer serilere zorlanmaz.
- `visual_qc.py`: rivayet ve dönem uyumsuzluğu → BAŞARISIZ; aynı görsel 2 kez → uyarı, 3+ → BAŞARISIZ; kapanış hedefi 2,8-4,4 sn (5,5+ BAŞARISIZ); anahtar an yoksa uyarı.
- Skill'ler: director "3c. v1.4 kuralları", sinematik "v1.4 değişiklikleri", viral (rivayet, fotoğraf çeşitliliği, kapanış).

### Doğrulananlar (sentetik görsellerle Benfica storyboard'u, video render edilmedi)
- Derleyici: kanca cümlesindeki 2 rivayet cümlesi ve 2 kesin dilli başlık yakalandı; 2 tekrar fotoğraf aynı kişinin başka fotoğrafıyla değiştirildi (kulüp adı üzerinden alakasız eşleşme yok), değiştirilemeyen tekrar `KONTROL` verdi; 11 tekrar altyazı parçası gizlendi; kapanış 4,1 sn; 2 anahtar an `spotlight` oldu.
- Chromium kontrol kareleri: mobil tablo (8 satır, kaydırma, sonuç sembolleri), final kartı (kırılan kupa + LOST damgası), kupa sembollü seri, spotlight, anahtar an bantları, yeni kapanış kartı hatasız çiziliyor. İstanbul ve Leicester storyboard'ları yeni derleyicide hatasız derleniyor.

### Test edilmedi
- Gerçek fotoğraflarla tam video render'ı (istenmedi); spotlight'ın gerçek fotoğraflarda parlaklık ölçümünü (karanlık kare eşiği) nasıl etkilediği görülmedi. `cdl.py`/`ydl.py` kopya ayıklaması ağ üzerinden denenmedi (yalnızca dHash fonksiyonu yerel görsellerle).

## v1.3 — 29 Kasım 2026: Leicester City 5000-to-1 değerlendirmesi
Kaynak: kullanıcının Leicester videosu değerlendirmesi. Değişiklikler yalnızca o videoya değil; yönetmen, motor, profiller ve kalite kontrolüne kalıcı.

### Tespit (videodan)
- Görselli yazı sahnelerinde görsel hep karartılıp bulanıklaştırılıyordu (9-11, 18-20, 29-32, 42-45, 49-55 sn); 3 sahne `blur`.
- Sayaç 0'dan saydığı için ekranda "5 OF 9", "5 IN A ROW" gibi yanlış ara değerler; skor tabelası seslendirmede geçmeyen 1-2'den başlıyor; "20TH OF 20" söylenmiyor.
- Hazard fotoğrafı ~9 sn ekranda; slogan hem ayrı sahnede hem logo kartında; kapanış ~7 sn.

### Değişenler
- `shots.js`: `pan` kompozisyonu; `full`'da 2.5D derinlik (yumuşak arka katman + maskeli net özne katmanı, ters yönlü hareket); görselli `type` (görsel üstte net, yazı altta); görselsiz `type` için hareketli grafik zemin; sahne içi kadraj/görsel değişimi (`segs`); climax efektleri (soluk renk → renk patlaması, sarsıntı, şok dalgası, ışık huzmeleri, sinema bantları, iki katmanlı parçacık, altın parıltılı başlık); küçük sayılarda saymayan sayaç; `G('table')`, `G('streak')`; ekran doluluk kaydı ve çakışmayan altyazı konumu; yeni kapanış kartı (slogan kelime kelime + soru + çağrı).
- `derle.py`: kapanış slogan anında başlar (4-5 sn, slogan/soru tekrarları kaldırılır); `SH(imgs=, climax=, lock=, about=)`; `blur` → `pan`/`full` dönüşümü; otomatik climax seçimi; art arda aynı kompozisyonu değiştirme; uzun tutuşu bölme; yazı sahnesi sınırı; sayı-seslendirme ve görsel-cümle (`IMGINFO`) kontrolleri (`KONTROL` satırları, events.json `checks`).
- Profiller: `layouts` (blur 0, pan eklendi), `max_hold`, `depth`, `climax`, `text_max`, `closing`; tragedies'de flaş yok, climax otomatik değil.
- `visual_qc.py`: art arda aynı kompozisyon ve seslendirmede geçmeyen sayı → BAŞARISIZ; blur oranı, yazı sahnesi sayısı, climax yokluğu, kapanış süresi, görsel ilişkisi → uyarı.
- Skill'ler: director "3b. v1.3 kuralları", sinematik "v1.3 değişiklikleri", viral (görsel = cümle, kapanış).

### Doğrulananlar
- Leicester storyboard'u (görseller sentetik) yeni derleyicide: 3 blur → pan, climax = kupa sahnesi, 3 uzun tutuş bölündü, slogan tekrarı kaldırıldı, kapanış ~4,4 sn; sayı tutarsızlıkları (20, 1-2) ve eksik IMGINFO yakalandı.
- Chromium'da kontrol kareleri (video değil): pan, derinlik, görselli tipografi, climax, altyazı kayması, kapanış kartı hatasız çiziliyor.

### Test edilmedi
- Gerçek fotoğraflarla tam video render'ı (render istenmedi). 2.5D derinliğin gerçek fotoğraflarda kenar hayaleti yapıp yapmadığı görülmedi; gerekirse profilde `look.depth` düşürülür (0 = kapalı).

## v1.2 — 29 Kasım 2026: Cinematic Engine + AI Director
Kaynak: "FOOTIGMA – Cinematic Engine ve AI Director Geliştirmesi" talebi. Ücretli yeni API yok; Canvas/JS/Python/FFmpeg/ElevenLabs ile.

### Eklenen / değişen dosyalar
- `sinematik/motor/shots.js` (yeni): çekim katmanı, kompozisyonlar, Ken Burns, geçişler, tipografi, futbol grafikleri, altyazı, logo, kapanış kartı, profil tonu, motor uyarıları.
- `sinematik/motor/dosya.js`: çekim sahnelerini çizer; profil geçişleri (cut, fade, push, zoom, flash, dip, glitch; eski çapraz geçiş `legacy`); profil tonu/vinyet; zaman şeridi isteğe bağlı; Cinzel + logo yükleme.
- `sinematik/motor/derle.py`: profil yükleme, `SH/K/N/LT/G` kurucuları, otomatik yönetmen (kompozisyon, kamera, zirve), pano/karanlık → çekim dönüştürme (pano en fazla %40, art arda yok, ilk sahne hiç), yuva yerleşimi, altyazı parçalama + vurgu, kapanış kartı, events.json'a kompozisyon/geçiş/zirve bilgisi.
- `sinematik/motor/ses.py`: profil müziği, zirve yükselişi, kalabalık, whoosh/darbe, güçlü ducking, `soundfile` bağımlılığı kaldırıldı.
- `sinematik/motor/kapak.py`: `bg: "full"` tam ekran kapak. `render.js`: motor uyarılarını `build/warn_*.json`'a yazar. `uret.sh`: shots.js + Cinzel; Chromium yolu düzeltmesi (klasörü tarayıcı sanmıyor).
- `brand/production-profiles/*.json` (8): `look` bloğu (grade, vinyet, arka plan, geçiş, Ken Burns, kompozisyon ağırlıkları, pano izni, altyazı, başlık stili, efektler, kapanış süresi). `brand/voices.json`, `brand/music.json` (crowd), `brand/pronunciations.json`.
- `tools/director.py`, `tools/voice_selector.py`, `tools/config.py`, `tools/trim_pauses.py`, `tools/imgmeta.py`, `tools/img_check.py`, `tools/visual_qc.py` (yeni); `tools/tts.py` (profil anlatıcısı, ses ayarları, telaffuz), `tools/viral.py` (sessizlik kırpma).
- Skill'ler: `director` (yeni), `sinematik` (v1.2 bölümü), `viral` (1b Director, görsel kontrolü, 6b kalite kapısı, kapak). `PROMPT-SABLONU.md`, `CLAUDE.md`, `README.md`, `ogrenimler.md`, `setup.sh` (OpenCV).
- `videolar/2026-11-30-istanbul-2005-v12/` (yeni): aynı metin ve zamanlarla v1.2 storyboard, direction.md, production.json (comebacks), kapak.json. Eski video değiştirilmedi.

### Doğrulananlar (bu oturumda)
- Python/JS/Bash sözdizimi; derleyici İstanbul storyboard'unu 8 profilin hepsinde ve v1.1 (legacy) kipinde hatasız derliyor; yönetmen kompozisyon dizileri profile göre farklı.
- `ses.py` 5 profilde mix üretiyor; `trim_pauses.py` sentetik seste beklenen kırpmayı yapıyor; `director.py`/`voice_selector.py` öncelik sırası doğru.
- Motor Chromium'da hatasız çalışıyor: sentetik görsellerle kontrol kareleri (video değil) çizildi; yerleşim çakışmaları bulunup düzeltildi (skor tabelası/başlık, split etiket/VS, altyazı kelime aralığı).
- `visual_qc.py` eski İstanbul videosunda çalıştı: BAŞARISIZ (karelerin %44'ü aşırı karanlık, ort. parlaklık 35/255, pano 9/15, 4 geçişte görüntü kaybı).

### Test edilmedi / tamamlanmadı
- **Gerçek görsellerle tam video render'ı yapılmadı** (kullanıcı isteği: şimdilik render yok; ayrıca İstanbul görselleri ve sesi depoda yok). Eski/yeni video karşılaştırması ve render süresi ölçümü bu yüzden yok.
- 8 profilin örnek sahne videoları render edilmedi (yalnız derleme farkı doğrulandı).
- Yüz algılama: bu ortamdaki OpenCV'de Haar dosyaları yok; yedek (detay yoğunluğu) yöntem test edildi. Gerçek yüzlerle doğruluk görülmedi.
- ElevenLabs çağrısı (ses ayarları, `eleven_v4` uyumu) canlı test edilmedi; ayarlar reddedilirse ayarsız bir kez yeniden dener.
- Gerçek parallax derinlik ayrımı yok (iki katman: bulanık arka plan + ön görsel). Telaffuz doğrulaması otomatik değil. Filigran/yanlış kişi/dönem uyumu otomatik ölçülmüyor (Claude temas sayfasına bakar).
