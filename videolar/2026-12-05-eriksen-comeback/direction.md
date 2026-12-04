# direction.md — Christian Eriksen: The Miracle Comeback (v1.4 deneme)

**Seri:** untold-stories — bir insan hikâyesi (ölüm değil, hayatta kalma ve dönüş): storyteller anlatıcı, yumuşak kamera, zaman çizelgesi, hero anahtar anlar. Spotlight ve pano dili YOK (`key_layout: hero`). Tragedies seçilmedi çünkü hikâye umutla biter; sağlık krizi bölümü yine de tragedies kurallarıyla (flaş, sarsıntı, glitch, parçacık yok) çekildi.
**Override (production.json):** vurgu ve altyazı FOOTIGMA altını `#C9A66B`; zemin siyah → koyu Danimarka kırmızısı; `music_phases` = suspense (0 sn) → memorial (35,6 sn) → epic (53,6 sn), ~2,5 sn yumuşak geçiş; `music_curve` sağlık krizi bölümünde müziği en aza indirir (dron 0,4), climax'ta doruk (62,5 sn); `music_mix` kalabalık 0.3 (yalnız climax zirvesinde), efekt 0.2.

**Kanca:** "Christian Eriksen's heart stopped in front of millions. Less than a year later, he was scoring for his country again." İlk kare: Euro 2020 Danimarka formalı net yakın portre + `THE DAY FOOTBALL / STOOD STILL` (ilk karede hazır). Vaadin cevabı 3,8 sn'de: Hollanda maçındaki şut + BACK FOR DENMARK.

## Üç duygu aşaması
| Aşama | Sahneler | Renk (grade) | Geçiş / kamera | Müzik |
|---|---|---|---|---|
| 1 · THE DAY FOOTBALL STOOD STILL (0-35,6) | kanca, kariyer, 12 Haziran, 43', Kjær, CPR + çember, "He was gone", soru | `G_DARK` (düşük doygunluk, koyu), 43' sahnesi parlaklık 0,5 | fade / dip, yavaş ve yavaşlayan kamera (`kb` 0,015-0,035), `fx='none'`, `calm=True` | suspense, kriz anında neredeyse sessiz |
| 2 · THE FIGHT TO RETURN (35,6-53,6) | ICD, İtalya + Inter, Brentford | `G_SOFT` (sıcak altın tint) | dip / fade | memorial (yavaş piyano) |
| 3 · THE MIRACLE COMEBACK (53,6-71) | Hollanda climax, Man United, final | `G_BRIGHT` (canlı kırmızı-beyaz) | zoom girişi, montaj, konfeti | epic (davul + kalabalık doruğu) |

| # | Sahne | Kompozisyon | Neden |
|---|---|---|---|
| 1 | Kanca | full (2 görsel) | net yüz + kanca; vaadin cevabı ikinci görselle |
| 2 | Kariyer | pan + `G('icons')` | tek fotoğraf (Ajax); Tottenham/Inter fotoğrafları yerine söylendikçe gelen semboller (art arda aynı kişinin fotoğrafları yok) |
| 3 | 12 Haziran 2021 | parallax (Parken → Eriksen v Finlandiya) | yer ve maç; EURO 2020 bandı |
| 4 | 43. dakika | pan, karartılmış boş Parken + `G('clock')` + `G('ekg', mode='stop')` | yığılma anı gösterilmez; maç saati ve temsilî EKG düzleşir; CARDIAC ARREST |
| 5 | Kjær | full portre + isim bandı | müdahale karesi yerine kişinin kendisi |
| 6 | CPR + koruma çemberi (anahtar an 1, `calm`) | type: `G('icons')` CPR/DEFIBRILLATOR → `G('tactic')` şematik çember | geniş plan gerçek kare bulunamadı; Eriksen çizilmedi |
| 7 | "He was gone" | parallax (Finlandiya taraftarı + Danimarka bayrağı, 12 Haziran) + `G('ekg', mode='restart')` | birebir atıflı alıntı, tek şokla EKG yeniden atar |
| 8 | Soru | pan (Belçika taraftarı pankartı) | izleyiciyi içine çeken soru |
| 9 | ICD | type: `G('icd')` | göğüs silueti + cihaz şeması, ILLUSTRATION |
| 10 | İtalya kuralı + Inter | pan (2 görsel) + `G('career')` zaman çizelgesi | JUNE ICD → DECEMBER INTER EXIT → JANUARY BRENTFORD |
| 11 | Brentford (anahtar an 2) | parallax (imza → Newcastle maçında oyuna giriş) + `G('transfer')` | Inter → Brentford rotası |
| 12 | CLIMAX: Hollanda | full, 4 gerçek fotoğraf montajı, `peak`, ışık huzmeleri + sinema bantları + konfeti | 26 MARCH 2022 → AMSTERDAM → 2 MIN → BACK |
| 13 | Man United | pan + `G('transfer')` | kısa |
| 14 | Final repliği | parallax (Parken, VELKOMMEN TILBAGE CHRISTIAN) | NOT A TROPHY → THE CHANCE TO PLAY |

**Takım renkleri:** Danimarka `#C8102E` / `#F5F5F5`, Brentford `#E30613`, Inter `#0068A8`, Man United `#DA291C`.
**Motor ekleri (geriye uyumlu, varsayılanı değiştirmez):** `shots.js` → `gEkg`, `gIcd`, `ICON` 'heart'/'pulse', `keyFx` içinde `sc.calm` ise ışık flaşı yok; `derle.py` → `GKINDS` 'ekg'/'icd' (ipucu zamanlaması `cues`), `SH(..., calm=True)`; `ses.py` → `overrides.music_phases` (verilmezse eski tek karakterli müzik).
