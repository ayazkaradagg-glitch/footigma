# FOOTIGMA Automation Kit v1.4 (Claude Code)

İngilizce global futbol belgesel kısaları: günde 1 video, 45-65 sn, 1080x1920, bağlı platformlar (şu an Instagram, TikTok, YouTube) 21:00 Europe/Istanbul'da tek paylaşım. Tam otomatik; görsel kalite kontrolünden geçmeyen video planlanmaz. Değişiklik özeti: `CHANGELOG.md`.

## v1.4 (Benfica denemesinden sonra)
Rivayet kanca cümlesi dahil kesin bilgi gibi sunulmaz (kalite kontrolü başarısız); aynı fotoğraf tekrar edilmez, aynı kişinin farklı arşiv fotoğrafları kullanılır (indiriciler kopyayı atlar); görsel-dönem kontrolü; başlık ile altyazı aynı cümleyi yazmaz; mobilde okunur, sıralı animasyonlu tablolar; hikâyeye uygun semboller (kırılan kupa, kum saati, çarpı...); final kartı, kaybedilen/kazanılan kupa animasyonları; anahtar anlar için özel kompozisyon (`spotlight`); kapanış 3-4 sn. Ayrıntı: `CHANGELOG.md`.

## v1.3 (Leicester denemesinden sonra)
Bulanık arka plan varsayılan değil (yatay görsel → `pan` taraması); `full` sahnelerde 2.5D derinlik; görselli tipografi; aynı fotoğraf en fazla 3,6-5,2 sn (ek görsel/kadraj); art arda aynı kompozisyon yok; climax sahnesi (renk patlaması, sarsıntı, şok dalgası, ışık, sinema bantları, montaj); ekrandaki sayılar seslendirmeyle tutarlı (değilse kalite kontrolü başarısız); görsel-cümle ilişkisi kontrolü (`IMGINFO`); yeni grafikler (`table`, `streak`); altyazı çakışma önleme; kapanış 4-5 sn (slogan + soru + logo tek kartta). Ayrıntı: `CHANGELOG.md`.

## v1.2: sinematik motor ve AI Director
- **8 prodüksiyon profili** (`brand/production-profiles/`) artık videoyu gerçekten değiştirir: renk derecelendirmesi, geçiş türü, kamera hareketi, kompozisyon havuzu, altyazı stili, başlık animasyonu, atmosfer efektleri, müzik karakteri ve anlatıcı. Seri seçimi: `python3 tools/director.py <klasör> <seri>` (`.claude/skills/director/SKILL.md`).
- **4 anlatıcı** (`brand/voices.json`): profil otomatik seçer; ortam değişkeni yoksa `ELEVENLABS_VOICE_ID`. Telaffuz düzeltmeleri `brand/pronunciations.json`. Uzun sessizlikler otomatik kısaltılır (`tools/trim_pauses.py`).
- **Çekim katmanı** (`sinematik/motor/shots.js`): tam ekran (`full`), bulanık arka plan (`blur`), `parallax`, `split`, tipografi (`type`) kompozisyonları; Ken Burns; akıllı kırpma (yüz/odak, `tools/imgmeta.py`); `cut/fade/push/zoom/flash/dip/glitch` geçişleri; dinamik tipografi (`K`), sayaç (`N`), isim bandı (`LT`); yayın tarzı futbol grafikleri (`G`: score, clock, versus, stats, career/timeline, trophy, player, tactic, transfer). Pano + raptiye yalnızca gizem/araştırma sahnelerinde.
- **Altyazı**: büyük, kontrastlı, en fazla 2 satır, anlamlı parçalar, isim ve sayılar vurgulu, kelime senkronu, platform güvenli alanında.
- **Marka**: küçük FOOTIGMA yazısı + 2-3 sn kapanış kartı (logo + slogan); koyu zümrüt artık zorunlu arka plan değil.
- **Ses**: profil müziği, zirvelerde yükselen müzik ve kalabalık, güçlü otomatik kısma, geçiş/darbe efektleri; trajedide efekt yok. Tamamı kodla sentez (ücretli servis yok).
- **Kalite**: `tools/img_check.py` (render öncesi görsel kontrolü) ve `tools/visual_qc.py` (render sonrası ölçümler + Claude değerlendirmesi için temas sayfası; çıkış kodu 1 → planlama yok).
- **Geriye uyum**: eski storyboard'lar çalışır; `SC('board'|'dark')` sahneleri profile göre otomatik çekime dönüşür. v1.1 görünümü: `FOOTIGMA_LEGACY=1`.
- Kapak: `kapak.json` → `"bg": "full"` (tam ekran fotoğraf + kanca).

## Hızlı başlangıç
```
bash setup.sh                                              # bir kez (Python paketleri, whisper modeli, OpenCV)
python3 tools/director.py videolar/<klasör> <seri>         # seri + anlatıcı + görsel dil
python3 tools/viral.py voice videolar/<klasör>             # seslendirme + kelime zamanları
python3 tools/img_check.py videolar/<klasör>               # görsel kontrolü
bash sinematik/motor/uret.sh videolar/<klasör> stills      # kontrol kareleri
bash sinematik/motor/uret.sh videolar/<klasör> final       # video.mp4
python3 tools/visual_qc.py videolar/<klasör>               # kalite kapısı
```
Örnek v1.2 storyboard: `videolar/2026-11-30-istanbul-2005-v12/build/storyboard.py`.

---

> **Bu sürüm FOOTIGMA'ya uyarlandı (29 Kasım 2026).** İngilizce global futbol belgesel kısaları: günde 1 video, 45-65 sn, 1080x1920, bağlı platformlar (şu an Instagram, TikTok, YouTube) 21:00 Europe/Istanbul'da tek paylaşım. Tam otomatik (soru sormaz). Görseller önce Wikimedia Commons'tan (`tools/cdl.py`, lisans bilgisiyle), bulunamazsa Yandex'ten (`tools/ydl.py`). Motor zümrüt/altın/siyah FOOTIGMA renklerinde; skor tabelası (`SB`), taktik tahtası (`TB`), futbol grafikleri (`FX`) ve kelime kelime altyazı eklendi.
>
> **Arkadaşının orijinal kitinden değişen dosyaların ilk hâli `_yedek-orijinal/` klasöründe.** Değişenler: `PROMPT-SABLONU.md`, `CLAUDE.md` (yeni), `.claude/skills/viral|sinematik/SKILL.md`, `ogrenimler.md` (genel kurallar taşındı), `takvim.md`, `uzun-takvim.md`, `.env.example`, `tools/tts.py` (İngilizce, varsayılan Türkçe ses kaldırıldı), `tools/viral.py` (dil varsayılanı en), `tools/analiz.py` (İngilizce kanca kontrolü), `tools/cdl.py` + `tools/visual_search.py` (yeni, Commons), `sinematik/motor/{derle.py,dosya.js,render.js,uret.sh,kapak.py}`, `sinematik/motor/geo/world.js` (yeni), `brand/` (logo).
>
> **Kurulumda doldurulacaklar:** `ayazkaradagg-glitch`, `footigma`, `/home/user/footigma`, `8426446` (aşağıdaki tablo) ve ortam değişkenleri `ELEVENLABS_API_KEY` + `ELEVENLABS_VOICE_ID` (İngilizce anlatıcı sesi; varsayılan ses yok).

---

## Orijinal kit açıklaması

Her gün kendi kendine dikey kısa video (1080x1920) ve isteğe bağlı yatay uzun video (1920x1080) üreten, sosyal medyaya planlayan ve sonuçlarını analiz edip öğrenen bir otomasyon. Videolar yapay zekâ video üreticisi olmadan, kodla çizilen "sinematik" motorla ve gerçek görsellerle yapılır. Seslendirme ElevenLabs ile yapılır.

Bu kit bir Türk tarihi kanalından (günde 2 video, 4 platform) çıkarıldı. Kendi nişine uyarlaman için kişisel bilgiler, API anahtarları ve hesap kimlikleri `<...>` değişkenlerine çevrildi.

## İçindekiler

| Yol | Ne işe yarar |
|---|---|
| `PROMPT-SABLONU.md` | Günlük otomasyonun tam promptu. Değişkenleri doldurup zamanlanmış göreve yapıştır. |
| `.claude/skills/viral/SKILL.md` | Uçtan uca video hattı: konu → metin → ses → görsel → render → push → planlama. |
| `.claude/skills/sinematik/SKILL.md` | Sinematik motorun storyboard kuralları ve "dosya" görünümü. |
| `.claude/skills/analiz/SKILL.md` | Metricool verisiyle izleyicinin nerede ve neden bıraktığını bulma. |
| `.claude/skills/{graph,map-route,...}` | Ek animasyon yetenekleri (vendor klasöründen, MIT lisanslı). |
| `ogrenimler.md` | 64 maddelik gerçek veri öğrenimi (kanca, saat, başlık, platform farkları). Tarih nişinden geldiği için genel kuralları al, nişe özel olanları sil. |
| `sinematik/motor/` | Render motoru (dosya.js, derle.py, render.js, ses.py, kapak.py, uret.sh, fontlar, harita verisi). |
| `sinematik/referans/dosya/` | "Dosya" görünümünün referans görselleri. |
| `sinematik/ornekler/` | Örnek storyboard'lar (dikey, yatay, uzun). |
| `ornek-video/2026-11-28-hatay/` | Bitmiş bir kısa videonun bütün kaynak dosyaları (video.mp4 hariç). `ornek-analiz.md` örnek analiz raporu. |
| `tools/` | tts.py (ElevenLabs), viral.py (ses + hizalama), uzun_ses.py, ydl.py ve yandex.py (görsel arama), sheet.py (temas sayfası), analiz.py (kanca kontrolü). |
| `engine/` | Yedek eski motor (sinematik bozulursa). |
| `takvim.md`, `uzun-takvim.md` | Boş takvim şablonları. |
| `.env.example` | Gereken anahtarların listesi (değerler boş). |

## Kurulum

1. **Depo:** Bu klasörü kendi GitHub deponda (herkese açık olmalı, çünkü Metricool videoyu raw GitHub adresinden çeker) ana dizine koy ve push et. Videolar 92 MB'ın altında tutuluyor.
2. **Değişkenleri doldur.** Bütün dosyalarda ara-değiştir yap:

   | Değişken | Ne yazılır |
   |---|---|
   | `ayazkaradagg-glitch` | GitHub kullanıcı adın |
   | `footigma` | Depo adı |
   | `/home/user/footigma` | Deponun bulut oturumundaki yolu (ör. `/home/user/footigma`) |
   | `8426446` | Metricool marka kimliği (Metricool MCP'de `getBrandSettings` ile bulunur) |
   | `FOOTIGMA` | Kanal adın |
   | `Footigma` | Kanal etiketin (YouTube etiketlerinde) |

   Saat dilimi `Europe/Istanbul` olarak geçiyor; farklıysa değiştir.
3. **Anahtarlar:** Anahtarları ASLA depoya koyma. Claude Code bulut ortamında ortam değişkeni ya da gizli değer olarak ekle:
   - `ELEVENLABS_API_KEY` (zorunlu)
   - `ELEVENLABS_VOICE_ID` (zorunlu; İngilizce bir anlatıcı sesi. FOOTIGMA'da varsayılan ses yok.)
   Yerelde çalışacaksan `.env.example` dosyasını `.env` olarak kopyala; `.env` `.gitignore`'da.
4. **Bağlantılar:** Claude Code'a Metricool MCP bağlayıcısını ekle ve hesaplarını (Facebook, Instagram, TikTok, YouTube) Metricool markana bağla. GitHub uygulamasını depona kur.
5. **Bağımlılıklar:** Yeni oturumda bir kez `bash setup.sh` ve `bash vendor/claude-animation-skills/kit/setup.sh` çalıştır (ffmpeg, Node 18+, Python 3.9+, faster-whisper, Pillow, Playwright Chromium). `sinematik/motor/uret.sh` içindeki `CHROME=` yolunu kendi Chromium yoluna göre düzelt.
6. **Nişe uyarla:**
   - `.claude/skills/viral/SKILL.md` ve `sinematik/SKILL.md` içindeki tarih nişine özel kısımları (konu türleri, kaynak önerileri, görsel aramaları, sesin tonu) kendi nişine göre değiştir.
   - `ogrenimler.md`'de genel geçer olanları bırak (kancada isim + soru, "X mi, Y mi?", saat karşılaştırmaları, açıklamada 100 karakter sınırı, başlık kuralı). İlk 2 haftanın kendi verisiyle yenilerini ekleyecek.
   - `takvim.md`'ye ilk 3-4 günün konularını yaz.
7. **Zamanlanmış görev:** `PROMPT-SABLONU.md` içindeki promptu doldurup Claude Code'da her gün sabah çalışan bir zamanlanmış görev oluştur (ör. 04:12, ilk yayından en az 4 saat önce). Görevi hep aynı oturuma bağlarsan önceki günleri hatırlar.

## Elle kullanım
- `/viral <konu>`: tek bir video üretip planlar.
- `/sinematik <konu>`: sadece sinematik video.
- `/analiz <klasör>`: tek videonun analizi.

## Bilmen gerekenler
- Arka plan render'ları Bash `run_in_background` ile başlatılmalı; sonuna `&` koyulan komut oturum bitince ölür.
- Storyboard'da ifadeler metindeki kelimelerle sırayla eşleşmeli; boş sahne kamerayı çökertir. Ayrıntılar `sinematik/SKILL.md` içinde.
- Metricool'da TikTok için `tiktokData.title` zorunlu.
- Metricool metrik kodları (IGRE, TKPO, FBRE, YTEV...) `PROMPT-SABLONU.md` içinde.
