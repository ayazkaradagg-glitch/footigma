# FOOTIGMA — proje talimatları
İngilizce global futbol belgesel kısaları (9:16, 45-65 sn, günde 1, 21:00 Europe/Istanbul, bağlı platformlara tek paylaşım). Slogan: **Every legend hides a story.** Renkler: koyu zümrüt #142D23, antik altın #C9A66B, siyah #0B0F0D. İç raporlar Türkçe.

Sürüm: **FOOTIGMA Automation Kit v1.3** (bkz. `CHANGELOG.md`).

Üretimden önce oku: `ogrenimler.md`, `.claude/skills/director/SKILL.md`, `.claude/skills/viral/SKILL.md`, `.claude/skills/sinematik/SKILL.md` (önce "v1.2 çekim katmanı"), `takvim.md`. Günlük görev promptu: `PROMPT-SABLONU.md`.

- Tam otomatik çalışır: kullanıcıya soru sorma, onay bekleme; sonunda kısa Türkçe rapor.
- Uydurma skor, tarih, söz, istatistik yok; her iddia en az iki bağımsız kaynakla. Söylenti söylenti olarak verilir.
- Görseller: önce Wikimedia Commons (`tools/cdl.py`), bulunamazsa Yandex (`tools/ydl.py`). Filigranlı/ajans künyeli/TV yayını karesi ve yapay zekâ görseli yok. Her görselin kaynağı videonun README.md'sinde.
- Anahtarlar (.env) asla depoya, ekrana, rapora girmez.
- Aynı saate ya da aynı konuya ikinci paylaşım yapma (`getScheduledPosts` ile kontrol).
- Her video bir prodüksiyon serisiyle üretilir (`tools/director.py`); videolar aynı şablondan çıkmış gibi görünmemeli: kompozisyon, kamera ve geçiş hikâyeye göre seçilir.
- Görsel kalite kontrolünden (`tools/visual_qc.py`) geçmeyen video planlanmaz ve yayınlanmaz. Ölçülen sonuçlar ile Claude'un estetik değerlendirmesi ayrı raporlanır; test edilmemiş bir şey çalışıyor diye raporlanmaz.
- Ücretli yeni API (FLUX, Kling vb.), ücretli müzik/ses servisi eklenmez. Müzik ve efektler kodla sentezlenir.
