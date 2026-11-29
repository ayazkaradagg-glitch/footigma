# Liverpool were 3-0 down at half-time (Istanbul 2005) — v1.2 yeniden üretim

Eski video (`../2026-11-30-istanbul-2005/`) değiştirilmedi. Bu klasör aynı metin (`tts.txt`, `script.txt`) ve aynı kelime zamanlarıyla (`kelimeler.json` → `build/aligned.json`) v1.2 çekim katmanında yeniden üretim içindir.

## Render için eksik olanlar (depoda yok)
- `img/` — eski videonun görselleri (`.gitignore` nedeniyle GitHub'a gönderilmemişti). Kaynak listesi: `../2026-11-30-istanbul-2005/README.md`. Dönem uyumu için Carragher ve Crespo görsellerinin değiştirilmesi önerilir.
- `build/voice.mp3` — eski videonun seslendirmesi. Aynı ses için eski oturumdaki dosya kullanılmalı; yeniden seslendirilirse `kelimeler.json` geçersiz olur ve `python3 tools/viral.py voice` yeniden çalıştırılmalı.

## Komutlar
```
python3 tools/img_check.py videolar/2026-11-30-istanbul-2005-v12
bash sinematik/motor/uret.sh videolar/2026-11-30-istanbul-2005-v12 stills
bash sinematik/motor/uret.sh videolar/2026-11-30-istanbul-2005-v12 final
python3 tools/visual_qc.py videolar/2026-11-30-istanbul-2005-v12
python3 tools/visual_qc.py videolar/2026-11-30-istanbul-2005   # eski video ile karşılaştırma
```
Otomatik paylaşım YOK: bu video yalnızca inceleme ve onay için üretilir.

## Kaynaklar
Bilgi kaynakları ve görsel kaynakları eski klasörün README'siyle aynıdır: `../2026-11-30-istanbul-2005/README.md`.
