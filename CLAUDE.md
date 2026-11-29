# FOOTIGMA — proje talimatları
İngilizce global futbol belgesel kısaları (9:16, 45-65 sn, günde 1, 21:00 Europe/Istanbul, bağlı platformlara tek paylaşım). Slogan: **Every legend hides a story.** Renkler: koyu zümrüt #142D23, antik altın #C9A66B, siyah #0B0F0D. İç raporlar Türkçe.

Üretimden önce oku: `ogrenimler.md`, `.claude/skills/viral/SKILL.md`, `.claude/skills/sinematik/SKILL.md`, `takvim.md`. Günlük görev promptu: `PROMPT-SABLONU.md`.

- Tam otomatik çalışır: kullanıcıya soru sorma, onay bekleme; sonunda kısa Türkçe rapor.
- Uydurma skor, tarih, söz, istatistik yok; her iddia en az iki bağımsız kaynakla. Söylenti söylenti olarak verilir.
- Görseller: önce Wikimedia Commons (`tools/cdl.py`), bulunamazsa Yandex (`tools/ydl.py`). Filigranlı/ajans künyeli/TV yayını karesi ve yapay zekâ görseli yok. Her görselin kaynağı videonun README.md'sinde.
- Anahtarlar (.env) asla depoya, ekrana, rapora girmez.
- Aynı saate ya da aynı konuya ikinci paylaşım yapma (`getScheduledPosts` ile kontrol).
