"""FOOTIGMA görsel kalite kontrolü (render sonrası): python3 tools/visual_qc.py <klasör>

İki ayrı bölüm üretir:
  1) ÖLÇÜLEN (otomatik): kareler, ses ve sahne verisinden sayısal kontroller. Eşikler aşağıda, sonuçlar kesin.
  2) CLAUDE GÖRSEL DEĞERLENDİRMESİ: ölçülemeyen estetik konular (atmosfer, kurgu, duygu, doğru kişi/dönem).
     Bu bölüm boş şablon olarak yazılır; Claude build/qc_sheet.jpg temas sayfasına bakıp doldurur. Ölçüm değildir.
Çıktılar: build/qc_visual.json, build/qc_visual.md, build/qc_sheet.jpg
Çıkış kodu: 0 = geçti, 2 = yalnızca uyarı, 1 = BAŞARISIZ (video planlanmaz / yayınlanmaz).
"""
import glob, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imgmeta

d = os.path.abspath(sys.argv[1]); B = os.path.join(d, 'build'); V = os.path.join(d, 'video.mp4')
if not os.path.exists(V): sys.exit('video.mp4 yok')
E = json.load(open(os.path.join(B, 'events.json'))) if os.path.exists(os.path.join(B, 'events.json')) else {}
A = json.load(open(os.path.join(B, 'aligned.json'))) if os.path.exists(os.path.join(B, 'aligned.json')) else []
fmt = json.load(open(os.path.join(d, 'format.json'))) if os.path.exists(os.path.join(d, 'format.json')) else dict(w=1080, h=1920)
FAIL, WARN, INFO = [], [], []

# ---------- kareler (her 0,5 sn, 270 px genişlik) ----------
def probe(k):
    return subprocess.run(['ffprobe', '-v', 'error', '-show_entries', k, '-of', 'json', V], capture_output=True, text=True).stdout
info = json.loads(probe('format=duration:stream=width,height,codec_type'))
dur = float(info['format']['duration']); vs = next(s for s in info['streams'] if s['codec_type'] == 'video')
w, h = 270, int(270 * vs['height'] / vs['width'])
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'fps=2,scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32); TT = np.arange(len(F)) / 2.0
luma = (F[..., 0] * .299 + F[..., 1] * .587 + F[..., 2] * .114)
mean = luma.mean(axis=(1, 2))
endc = E.get('endcard') or {}
body = TT < (endc.get('t0') or dur)                       # kapanış kartı karanlık olabilir; ana bölümde ölçülür
black = (mean < 6) & body; dark = (mean < 34) & body
def empty_ratio(L):  # 18x32 blok; blok içi std < 3.5 ve koyu ise "boş"
    bh, bw = L.shape[0] // 32, L.shape[1] // 18; Lb = L[:bh * 32, :bw * 18].reshape(32, bh, 18, bw)
    s = Lb.std(axis=(1, 3)); m = Lb.mean(axis=(1, 3)); return float(((s < 3.5) & (m < 60)).mean())
emp = np.array([empty_ratio(L) for L in luma]); emp_bad = (emp > .55) & body
r_black, r_dark, r_empty = black.sum() / max(1, body.sum()), dark.sum() / max(1, body.sum()), emp_bad.sum() / max(1, body.sum())
INFO.append(f'ortalama parlaklık (0-255): {mean[body].mean():.1f}  (v1.1 İstanbul videosu: 35; hedef >= 55)')
if r_black > .02: FAIL.append(f'siyah kareler: ana bölümün %{r_black*100:.1f}\'i (eşik %2) — saniyeler: {", ".join(f"{x:.1f}" for x in TT[black][:12])}')
if r_dark > .25: FAIL.append(f'aşırı karanlık kareler (ort. parlaklık < 34): %{r_dark*100:.0f} (eşik %25)')
elif r_dark > .10: WARN.append(f'karanlık kareler: %{r_dark*100:.0f} (uyarı eşiği %10)')
if r_empty > .2: WARN.append(f'büyük boş alanlı kareler: %{r_empty*100:.0f} — saniyeler: {", ".join(f"{x:.1f}" for x in TT[emp_bad][:12])}')
# ilk 3 saniye: ilk kare boş/karanlık olmamalı
first = mean[TT < 1.0]
if len(first) and first.min() < 25: FAIL.append(f'ilk saniyede karanlık/boş kare (min parlaklık {first.min():.0f})')

# ---------- sahne çeşitliliği ve tekrar ----------
S = E.get('s') or []; lays = E.get('layouts') or E.get('kinds') or []
mids = [((S[i] + (S[i + 1] if i + 1 < len(S) else dur)) / 2) for i in range(len(S))]
def dh(t):
    k = int(round(t * 2)); k = min(len(luma) - 1, max(0, k)); return imgmeta.dhash(luma[k])
hs = [dh(t) for t in mids]; sim = []
for i in range(len(hs)):
    for j in range(i + 1, min(len(hs), i + 3)):
        if imgmeta.hamming(hs[i], hs[j]) <= 8: sim.append((i, j))
if sim: WARN.append('birbirine çok benzeyen sahneler: ' + ', '.join(f'{S[i]:.1f}s~{S[j]:.1f}s' for i, j in sim[:8]))
runs = 1; worst = 1
for i in range(1, len(lays)):
    runs = runs + 1 if lays[i] == lays[i - 1] else 1; worst = max(worst, runs)
if worst >= 2 and E.get('look'): FAIL.append(f'aynı kompozisyon art arda {worst} kez ({", ".join(lays)})')
elif worst >= 3: WARN.append(f'aynı kompozisyon art arda {worst} kez ({", ".join(lays)})')
if E.get('look') and lays:
    nbl = lays.count('blur')
    if nbl / len(lays) > .15: WARN.append(f'bulanık arka planlı sahne oranı yüksek: {nbl}/{len(lays)} (yalnızca kullanılamayacak kadar küçük görseller için)')
    if (E.get('text_only') or 0) > 2: WARN.append(f'yalnızca yazıdan oluşan sahne sayısı {E["text_only"]} (en fazla 2; tipografiyi görselle birleştir)')
    if (E.get('peaks') or []) and not (E.get('climax') or []) and E.get('series') != 'tragedies': WARN.append('zirve anı var ama climax sahnesi yok')
    for c in E.get('checks') or []:
        hard = ('seslendirmede hiç geçmiyor' in c or 'art arda aynı kompozisyon' in c or c.startswith('rivayet') or 'dönem uyumsuz' in c)   # v1.4: rivayeti kesin bilgi gibi sunmak ve yanlış döneme ait görsel = BAŞARISIZ
        (FAIL if hard else WARN).append('yönetmen: ' + c)
    if E.get('series') and not (E.get('key') or []): WARN.append('anahtar an (key=True) yok: hikâyenin en önemli 2-3 anı özel kompozisyon almalı')
    INFO.append(f"anahtar anlar: {', '.join(f'{x:.1f}s' for x in E.get('key') or []) or 'yok'}; spotlight sahnesi: {E.get('spot', 0)}")
    ec = E.get('endcard') or {}
    if ec.get('t0') is not None:
        cl = dur - ec['t0']; INFO.append(f'kapanış (slogan + soru + logo): {cl:.1f} sn')
        if not 2.8 <= cl <= 4.4: WARN.append(f'kapanış süresi {cl:.1f} sn (hedef 3-4 sn; slogandan sonra en çok ~6 kelimelik soru)')
        if cl > 5.5: FAIL.append(f'kapanış çok uzun: {cl:.1f} sn (hedef 3-4 sn)')
nb = sum(1 for x in lays if x == 'board')
if lays and nb / len(lays) > .45: WARN.append(f'pano sahnelerinin oranı yüksek: {nb}/{len(lays)}')
if E.get('look') and E.get('series') not in ('mysteries', 'dark-side') and nb: WARN.append(f'{E.get("series")} profilinde pano kullanılmış ({nb} sahne)')
INFO.append(f'kompozisyon dağılımı: ' + ', '.join(f'{k}={lays.count(k)}' for k in sorted(set(lays))))
used = [x for pair in (E.get('imgs') or []) for x in pair if x]
rep = {k: used.count(k) for k in set(used) if used.count(k) > 1}   # v1.4: aynı fotoğraf ikinci kez gereksiz yere kullanılmaz (reuse=True bilinçli tekrar)
if rep: (FAIL if any(n > 2 for n in rep.values()) else WARN).append('aynı görsel birden fazla sahnede: ' + ', '.join(f'{k}×{n}' for k, n in rep.items()))
ir = os.path.join(B, 'img_report.json')
if os.path.exists(ir):
    R = json.load(open(ir))
    for e in R.get('errors', []): FAIL.append('görsel: ' + e)
    if R.get('duplicates'): WARN.append('aynı/çok benzer fotoğraf çiftleri: ' + ', '.join(f'{a}={b}' for a, b in R['duplicates'][:6]))
else: WARN.append('build/img_report.json yok: önce python3 tools/img_check.py <klasör>')

# ---------- geçişler: geçiş anında görüntü kaybolmamalı ----------
trs = E.get('tr') or [None] * len(S); lost = []
for i in range(1, len(S)):
    if trs[i] == 'dip': continue
    k = int(round(S[i] * 2))
    if 0 < k < len(mean) - 1:
        nb_ = (mean[k - 1] + mean[k + 1]) / 2
        if nb_ > 30 and mean[k] < nb_ * .45: lost.append(S[i])
if lost: WARN.append('geçişte görüntü kayboluyor: ' + ', '.join(f'{x:.1f}s' for x in lost))

# ---------- motor uyarıları (sığmayan yazı, küçük görsel, uzun altyazı) ----------
mw = set()
for f in glob.glob(os.path.join(B, 'warn_*.json')): mw.update(json.load(open(f)))
for x in sorted(mw):
    (FAIL if x.startswith('altyazı çok uzun') else WARN).append('motor: ' + x)

# ---------- altyazı güvenli alanı (motor sabitleri: shots.js SAFE) ----------
if E.get('look'):
    if E.get('caps', 0) == 0: FAIL.append('altyazı yok')
    INFO.append('altyazı bölgesi: yükseklik %68-%79, genişlik %8-%86 (Instagram/TikTok/Shorts arayüz güvenli alanı içinde)')
else: WARN.append('v1.1 (eski) görünüm: altyazı güvenli alanı ve kapanış kartı v1.2 kurallarına göre değil')

# ---------- ses ve senkron ----------
lo = subprocess.run(['ffmpeg', '-nostats', '-i', V, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = re.findall(r'I:\s+(-?[\d.]+) LUFS', lo); TP = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', lo)
if I:
    Iv = float(I[-1]); INFO.append(f'ses yüksekliği: {Iv:.1f} LUFS' + (f', gerçek tepe {float(TP[-1]):.1f} dBFS' if TP else ''))
    if not -16.5 <= Iv <= -11.5: FAIL.append(f'ses yüksekliği hedef dışında ({Iv:.1f} LUFS; hedef -14 ±2.5)')
    if TP and float(TP[-1]) > -0.5: WARN.append(f'ses tepesi çok yüksek ({TP[-1]} dBFS)')
if A:
    z = sum(1 for x in A if x['e'] - x['s'] <= .01); last = A[-1]['e']
    if z / len(A) > .08: FAIL.append(f'altyazı senkronu: {z}/{len(A)} kelimenin zamanı tahmin (hizalama zayıf)')
    elif z: INFO.append(f'altyazı senkronu: {z}/{len(A)} kelime ara değerle zamanlandı')
    vd = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(B, 'voice.mp3')], capture_output=True, text=True).stdout.strip() if os.path.exists(os.path.join(B, 'voice.mp3')) else ''
    if vd and abs(float(vd) - last) > 1.5: WARN.append(f'seslendirme ({float(vd):.1f} sn) ile son kelime ({last:.1f} sn) arasında fark var')
    if A[0]['s'] > .5: WARN.append(f'anlatıcı geç başlıyor ({A[0]["s"]:.2f} sn)')

# ---------- marka ----------
if E.get('look'):
    if not endc: FAIL.append('kapanış kartı yok')
    else:
        k = int(round((endc['t0'] + 1.2) * 2))
        if k < len(F):
            c = F[k]; gold = ((c[..., 0] > 150) & (c[..., 1] > 110) & (c[..., 2] < 140) & (c[..., 0] > c[..., 2] + 40)).mean()
            if gold < .002: WARN.append('kapanış kartında altın logo/slogan seçilemedi')
if not 1080 in (vs['width'], vs['height']): FAIL.append(f'çözünürlük {vs["width"]}x{vs["height"]}')
INFO.append(f'süre {dur:.1f} sn, {vs["width"]}x{vs["height"]}, sahne {len(S)}, zirve {len(E.get("peaks") or [])}')

# ---------- temas sayfası (Claude'un görsel değerlendirmesi için, her 2 sn) ----------
idx = [i for i in range(0, len(F), 4)]; cols = 8; rows = (len(idx) + cols - 1) // cols; tw_, th_ = 180, int(180 * h / w)
sheet = Image.new('RGB', (tw_ * cols, (th_ + 20) * rows), (25, 25, 25)); dr = ImageDraw.Draw(sheet)
for n, i in enumerate(idx):
    x, y = (n % cols) * tw_, (n // cols) * (th_ + 20); sheet.paste(Image.fromarray(F[i].astype(np.uint8)).resize((tw_, th_)), (x, y)); dr.text((x + 4, y + th_ + 3), f'{TT[i]:.0f}s', fill=(255, 220, 0))
sheet.save(os.path.join(B, 'qc_sheet.jpg'), quality=85)

status = 'BAŞARISIZ' if FAIL else ('UYARI' if WARN else 'GEÇTİ')
res = dict(status=status, fail=FAIL, warn=WARN, info=INFO, dark_ratio=round(float(r_dark), 3), black_ratio=round(float(r_black), 3), empty_ratio=round(float(r_empty), 3),
           mean_luma=round(float(mean[body].mean()), 1), layouts=lays, similar=sim)
json.dump(res, open(os.path.join(B, 'qc_visual.json'), 'w'), indent=1, ensure_ascii=False)
md = [f'# Görsel kalite kontrolü: {status}', '', '## 1. Ölçülen (otomatik, kesin)', *[f'- **BAŞARISIZ:** {x}' for x in FAIL], *[f'- Uyarı: {x}' for x in WARN], *[f'- {x}' for x in INFO],
      '', '## 2. Claude görsel değerlendirmesi (ölçüm DEĞİLDİR)', 'Claude `build/qc_sheet.jpg` ve birkaç tam kareye bakarak doldurur; bu bölüm teknik sonuç gibi raporlanmaz.',
      '- İlk 3 saniyenin etkisi:', '- Görsel çeşitlilik ve ekran kullanımı:', '- Sinematik atmosfer / profil farkı:', '- Animasyon kalitesi:', '- Altyazı okunabilirliği (telefon):',
      '- Kurgu temposu:', '- Doğru kişi / dönem / filigran:', '- Marka kullanımı:', '- Sonuç (yayınlanabilir mi):']
open(os.path.join(B, 'qc_visual.md'), 'w').write('\n'.join(md) + '\n')
print('\n'.join(md[:3 + len(FAIL) + len(WARN) + len(INFO)]))
sys.exit(1 if FAIL else (2 if WARN else 0))
