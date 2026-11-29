---
name: director
description: FOOTIGMA AI Director. Her video için prodüksiyon serisini (8 profil) seçer, production.json'u oluşturur ve storyboard'da sahne sahne kompozisyon, kamera hareketi, geçiş, animasyon, renk ve görsel yoğunluk kararlarını verir. /viral ve /sinematik bu skill'i seslendirmeden ÖNCE kullanır.
---

# FOOTIGMA Director (v1.2)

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

## 4. Kurallar
- Bütün efektleri her sahnede kullanma; hikâye ne istiyorsa onu seç. Art arda aynı kompozisyonu kullanma (derleyici `auto`'da zaten engeller).
- İlk sahne: tam ekran net yüz/ikonik görsel + büyük kanca başlığı (`SH('full', ..., items=[K(...)])`). Karanlık/boş ekranla, logo animasyonuyla açılmaz.
- Tragedies: sakin, `dip`/`fade`, flaş/parçacık/konfeti yok, saygılı tipografi (`fade`).
- Doğrulanmayan taktik pozisyonlar uydurulmaz: `G('tactic', ...)` `verified=True` verilmedikçe "SCHEMATIC" yazar.
- Gerçek olmayan bir olay görseli (yeniden canlandırma, temsilî çizim) gerçek arşiv gibi sunulmaz.
- Kararların render'a yansıdığını derleyici çıktısındaki `yönetmen:` satırından ve `build/events.json`'dan (layouts, tr, peaks) kontrol et.
