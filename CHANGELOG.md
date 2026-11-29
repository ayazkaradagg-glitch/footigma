# CHANGELOG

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
