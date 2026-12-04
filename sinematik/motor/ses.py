import numpy as np, subprocess, json, os, sys
from scipy import signal
from scipy.io import wavfile
# FOOTIGMA sesi: python3 sinematik/motor/ses.py <klasör> → <klasör>/build/mix.wav
# Müzik: kodla sentezlenen dron + piyano (telif sorunu yok); karakteri prodüksiyon profilinin "music" ayarından (brand/music.json).
# Efektler: sahnedeki nesnelerden (build/events.json): pano kâğıt/raptiye/ip/daktilo, v1.2 geçiş "whoosh"ları, başlık darbeleri,
# skor değişiminde kalabalık kükremesi (yalnızca profil izin veriyorsa), kupa parıltısı. Zirve anlarında müzik yükselir,
# anlatıcı konuşurken müzik otomatik kısılır (ducking). Trajedi profilinde efekt yok (sfx = 0).
os.chdir(os.path.abspath(sys.argv[1]))
E = json.load(open('build/events.json'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
try:
    from director import ROOT, profile
    P = profile('.'); MUS = json.load(open(os.path.join(ROOT, 'brand', 'music.json'))).get(P.get('music'), {})
except Exception as e:
    print('UYARI: profil/müzik ayarı okunamadı, varsayılan:', e); P, MUS = {}, {}
LEGACY = not E.get('look')
M = dict(step=3.2, drone=.16, piano=.09, sfx=.4, transpose=0, crowd=0); M.update(MUS)
M.update({k: v for k, v in (P.get('music_mix') or {}).items() if k in M})   # v1.4.1: production.json overrides.music_mix (ör. suspense + temsili kalabalık)
if LEGACY: M.update(drone=.16, piano=.09, sfx=.4)   # v1.1 ile aynı karışım
SR = 44100; DUR = round(E['end'] * 30) / 30; N = int(DUR * SR); t = np.arange(N) / SR; rng = np.random.default_rng(7)
ratio = 2 ** (M['transpose'] / 12)
def lp(x, f): b, a = signal.butter(2, f / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f): b, a = signal.butter(2, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)
def bp(x, lo, hi): b, a = signal.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return signal.lfilter(b, a, x)
def place(buf, x, at, g=1.):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf): buf[i:j] += x[:j - i] * g
def env(n, a, d): u = np.arange(n) / SR; return np.minimum(1, u / a) * np.exp(-u / d)
def boom(): n = int(3.5 * SR); u = np.arange(n) / SR; return np.sin(2 * np.pi * 38 * u * (1 + .5 * np.exp(-u * 3))) * np.exp(-u * 1.1) + lp(rng.standard_normal(n), 200) * env(n, .003, .25) * .6
def shot():
    n = int(2.5 * SR); u = np.arange(n) / SR; x = hp(rng.standard_normal(n), 900) * env(n, .0003, .018) * 3
    x += lp(rng.standard_normal(n), 1800) * env(n, .001, .09) * 1.6
    for d, g in [(.045, .5), (.11, .35), (.19, .22), (.3, .14)]: x[int(d * SR):] += x[:n - int(d * SR)] * g * .6
    return x + boom()[:n] * .7
def paper(): n = int(.5 * SR); return bp(rng.standard_normal(n), 1200, 7000) * env(n, .005, .08) * 1.2 + lp(rng.standard_normal(n), 300) * env(n, .002, .05) * 2
def pin(): n = int(.15 * SR); return hp(rng.standard_normal(n), 2500) * env(n, .0005, .012) * 1.5
def key(): n = int(.08 * SR); return bp(rng.standard_normal(n), 1500, 6000) * env(n, .0004, .01) * 1.6 + lp(rng.standard_normal(n), 400) * env(n, .0005, .015)
def pen(d=.5): n = int(d * SR); u = np.arange(n) / SR; return bp(rng.standard_normal(n), 2500, 8000) * (.5 + .5 * np.sin(2 * np.pi * 18 * u)) * np.sin(np.pi * u / d) * .5
def string(d=.7): n = int(d * SR); u = np.arange(n) / SR; return bp(rng.standard_normal(n), 3000, 9000) * np.sin(np.pi * u / d) ** 2 * .35
def stamp(): n = int(.6 * SR); return lp(rng.standard_normal(n), 500) * env(n, .001, .06) * 2.5 + boom()[:n] * .4
def air(d=1.0): n = int(d * SR); k = np.linspace(0, 1, n); return bp(rng.standard_normal(n), 250, 2500) * np.sin(np.pi * k) ** 2 * .6
def whoosh(d=.45):  # hızlı geçiş: yükselen bant geçiren gürültü
    n = int(d * SR); k = np.linspace(0, 1, n); x = rng.standard_normal(n); y = np.zeros(n); seg = n // 8
    for s in range(8): f0 = 400 + 3000 * (s / 8) ** 1.5; y[s * seg:(s + 1) * seg] = bp(x[s * seg:(s + 1) * seg], f0, f0 * 2.2)
    return y * np.sin(np.pi * k) ** 1.5 * .8
def hit():  # başlık/skor darbesi: kısa alçak vuruş + parlak tık
    n = int(.9 * SR); u = np.arange(n) / SR; return np.sin(2 * np.pi * 55 * u * (1 + 1.2 * np.exp(-u * 18))) * np.exp(-u * 6) * 1.2 + hp(rng.standard_normal(n), 3000) * env(n, .0005, .02) * .6
def crowd(d=3.5):  # kalabalık kükremesi: geniş bantlı, yavaşça kabaran ve sönen gürültü katmanları
    n = int(d * SR); k = np.linspace(0, 1, n); x = bp(rng.standard_normal(n), 300, 3500) * .7 + bp(rng.standard_normal(n), 900, 5000) * .35
    am = 1 + .25 * np.sin(2 * np.pi * 3.1 * k * d + 1) * np.sin(2 * np.pi * .7 * k * d); return x * am * np.minimum(1, k / .12) * np.exp(-np.maximum(0, k - .25) * 2.2)
def shimmer(d=1.6): n = int(d * SR); u = np.arange(n) / SR; return sum(np.sin(2 * np.pi * f * u) * np.exp(-u * (2 + i)) for i, f in enumerate([1568, 2093, 2637, 3136])) * .25
def tick_roll(d):
    n = int(d * SR); out = np.zeros(n)
    for k in range(30): place(out, key(), d * (1 - (1 - k / 30) ** 2), .5)
    return out

# ---------------- efektler ----------------
sfx = np.zeros(N)
for st, kd, tr in zip(E['s'][1:], E['kinds'][1:], (E.get('tr') or [None] * len(E['s']))[1:]):
    if tr in ('push', 'zoom', 'glitch'): place(sfx, whoosh(.45), st - .22, .45)
    elif tr == 'flash': place(sfx, hit(), st, .5)
    elif tr != 'dip': place(sfx, air(1.0), st - .2, .3)
for o in E['o']:
    T, ty = o.get('t0'), o['type']
    if T is None or T < 0: continue
    if ty in ('polaroid', 'doc', 'tag'): place(sfx, paper(), T, .6); place(sfx, pin(), T + .32, .5)
    if ty == 'band': place(sfx, paper(), T, .3)
    if ty == 'thread': place(sfx, string(), T, .6)
    if ty == 'counter' and (o.get('dur') or 2) > .5: place(sfx, tick_roll(o.get('dur') or 2), T, .45)
    if ty == 'counter': place(sfx, boom()[:int(1.2 * SR)], T + (o.get('dur') or 2), .3)
    if ty == 'route': place(sfx, air(1.4), T, .35)
    if ty == 'k' and o.get('style') in ('slam', 'stamp'): place(sfx, hit(), T + .05, .35)
    if ty == 'num': place(sfx, tick_roll(o.get('dur') or 1.2), T, .4); place(sfx, hit(), T + (o.get('dur') or 1.2), .35)
    if ty == 'lt': place(sfx, whoosh(.3), T, .18)
    if ty == 'g':
        place(sfx, whoosh(.35), T - .1, .25)
        if o.get('kind') == 'score' and o.get('prev') and o.get('prev') != o.get('score'): place(sfx, hit(), T + .45, .55)
        if o.get('kind') == 'trophy': place(sfx, shimmer(), T + .5, .5)
    if o.get('key'):
        for k in range(len(o['key'])): place(sfx, key(), o['keyT'] + k * o.get('keyDur', .8) / len(o['key']) + rng.random() * .01, .6)
    for f in ('circleT', 'tStrike', 'crossT'):
        if o.get(f) is not None: place(sfx, pen(.45), o[f], .5)
    if isinstance(o.get('stamp'), dict): place(sfx, stamp(), o['stamp']['t'], .6)
    elif o.get('stamp') and o.get('kind') == 'ruling' and len(o.get('rowT') or []) > len(o.get('items') or []): place(sfx, stamp(), o['rowT'][len(o['items'])], .6)   # v1.4.4 G('ruling') damgası
    if o.get('kind') == 'ruling':   # v1.4.4: ceza maddelerinde kontrollü vuruş (ilk madde hariç)
        for rt_ in (o.get('rowT') or [])[1:len(o.get('items') or [])]: place(sfx, hit(), rt_, .45)
for b in E['b']: place(sfx, boom(), b, .45)
for g0, g1, pw in E['g']: place(sfx, shot() if os.environ.get('SHOT') else boom()[:int(1.5 * SR)], g0, .9 if os.environ.get('SHOT') else .4)
crowd_bus = np.zeros(N)
if M.get('crowd', 0) > 0:
    for pk in E.get('peaks') or []: place(crowd_bus, crowd(), pk - .15, 1.)

# ---------------- müzik ----------------
chords = [[73.4, 146.8, 174.6, 220.0], [58.3, 116.5, 174.6, 233.1], [65.4, 130.8, 164.8, 196.0], [55.0, 110.0, 164.8, 220.0]]
mus = np.zeros(N); L = 8.0
for i, c0 in enumerate(np.arange(0, DUR, L)):
    ch = chords[i % 4]; n = int((L + 3) * SR); u = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * ratio * u + np.sin(2 * np.pi * .07 * u) * 1.5) for f, a in zip(ch, [.5, .35, .2, .14]))
    x *= np.minimum(1, u / 2.5) * np.minimum(1, np.maximum(0, (L + 3 - u) / 3))
    place(mus, x, c0, 1)
mus = lp(mus, 900)
pia = np.zeros(N); notes = [293.7, 349.2, 440.0, 392.0, 349.2, 329.6, 293.7, 261.6, 293.7, 220.0]
for i, tt in enumerate(np.arange(2.5 if not LEGACY else 6, DUR - 3, M['step'])):
    f = notes[i % len(notes)] * ratio; n = int(3.0 * SR); u = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * f * u) + .3 * np.sin(2 * np.pi * 2 * f * u) + .1 * np.sin(2 * np.pi * 3 * f * u)) * np.exp(-u * 1.3) * np.minimum(1, u / .008)
    place(pia, tone, tt, .5)
pia = lp(pia, 2600)
# vuruş katmanı (epik profiller): zirvelere doğru yoğunlaşan alçak davul
perc = np.zeros(N)
if M['step'] <= 2.0 and not LEGACY:
    for tt in np.arange(1.0, DUR - 2, M['step'] / 2): place(perc, hit()[:int(.5 * SR)], tt, .35)
# yoğunluk eğrisi: kanca güçlü, ortada nefes, zirvelerde kabarma, kapanışta yükseliş
inten = np.interp(t, [0, 2, 5, DUR * .35, DUR * .45, DUR * .7, DUR - 8, DUR - 2, DUR], [1.1, 1.1, .75, .85, .7, .9, .75, .95, .4])
# isteğe bağlı hikâye eğrisi (production.json overrides.music_curve = [[sn, yoğunluk, dron_çarpanı], ...]);
# ör. yükselişte dolu, kırılmada yalnız piyano (dron çarpanı ~0), finalde sakin. Verilmezse yukarıdaki genel eğri.
drn = np.ones(N)
if P.get('music_curve'):
    MC = sorted(P['music_curve']); xs = [c[0] for c in MC]
    inten = np.interp(t, xs, [c[1] for c in MC]); drn = np.interp(t, xs, [c[2] if len(c) > 2 else 1 for c in MC])
for pk in E.get('peaks') or []: inten = inten + .45 * np.exp(-((t - pk - .6) / 1.4) ** 2)
mus = mus / max(1e-9, np.max(np.abs(mus))) * inten * drn * np.interp(t, [0, .5, DUR - 2, DUR], [0, 1, 1, 0])
pia = pia / max(1e-9, np.max(np.abs(pia))) * inten
if np.max(np.abs(perc)) > 0: perc = perc / np.max(np.abs(perc)) * inten
# v1.4.2 ek: aşamalı müzik (production.json overrides.music_phases = [[sn, "suspense"], [36, "memorial"], [54, "epic"]]).
# Her aşama brand/music.json'daki karakteriyle (step, drone, piano, transpose) ayrı sentezlenir; aşamalar arası ~2,5 sn yumuşak geçiş.
# Verilmezse yukarıdaki tek karakterli müzik aynen kullanılır (varsayılan davranış değişmez).
if P.get('music_phases') and not LEGACY:
    ALLM = json.load(open(os.path.join(ROOT, 'brand', 'music.json'))); PH = sorted(P['music_phases'], key=lambda x: x[0]); XF = 2.5
    def layers(Mp):
        r_ = 2 ** (Mp.get('transpose', 0) / 12); m_ = np.zeros(N)
        for i, c0 in enumerate(np.arange(0, DUR, L)):
            ch = chords[i % 4]; n = int((L + 3) * SR); u = np.arange(n) / SR
            x = sum(a * np.sin(2 * np.pi * f * r_ * u + np.sin(2 * np.pi * .07 * u) * 1.5) for f, a in zip(ch, [.5, .35, .2, .14]))
            x *= np.minimum(1, u / 2.5) * np.minimum(1, np.maximum(0, (L + 3 - u) / 3)); place(m_, x, c0, 1)
        m_ = lp(m_, 900); p_ = np.zeros(N)
        for i, tt in enumerate(np.arange(2.5, DUR - 3, Mp.get('step', 3.2))):
            f = notes[i % len(notes)] * r_; n = int(3.0 * SR); u = np.arange(n) / SR
            place(p_, (np.sin(2 * np.pi * f * u) + .3 * np.sin(2 * np.pi * 2 * f * u) + .1 * np.sin(2 * np.pi * 3 * f * u)) * np.exp(-u * 1.3) * np.minimum(1, u / .008), tt, .5)
        p_ = lp(p_, 2600); q_ = np.zeros(N)
        if Mp.get('step', 3.2) <= 2.0:
            for tt in np.arange(1.0, DUR - 2, Mp['step'] / 2): place(q_, hit()[:int(.5 * SR)], tt, .35)
        nz = lambda x: x / max(1e-9, np.max(np.abs(x)))
        return nz(m_), nz(p_), (nz(q_) if np.max(np.abs(q_)) > 0 else q_)
    mus2, pia2, perc2 = np.zeros(N), np.zeros(N), np.zeros(N)
    for k_, (t0_, name_) in enumerate(PH):
        Mp = dict(M); Mp.update(ALLM.get(name_, {}))
        t1_ = PH[k_ + 1][0] if k_ + 1 < len(PH) else DUR + 10
        w_ = np.clip((t - (t0_ - XF / 2)) / XF, 0, 1) if k_ else np.ones(N)
        w_ = w_ * (1 - np.clip((t - (t1_ - XF / 2)) / XF, 0, 1))
        m_, p_, q_ = layers(Mp)
        mus2 += w_ * m_ * Mp['drone'] / max(1e-9, M['drone']); pia2 += w_ * p_ * Mp['piano'] / max(1e-9, M['piano']); perc2 += w_ * q_
        print('müzik aşaması', round(t0_, 1), name_)
    mus = mus2 * inten * drn * np.interp(t, [0, .5, DUR - 2, DUR], [0, 1, 1, 0]); pia = pia2 * inten; perc = perc2 * inten

# ---------------- anlatıcı + karışım ----------------
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'build/voice.mp3', '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True, check=True).stdout
vo = np.frombuffer(pcm, np.int16).astype(np.float64) / 32768; vo = vo / max(1e-9, np.max(np.abs(vo))) * .9
VO = np.zeros(N); VO[:min(N, len(vo))] = vo[:N]
venv = np.clip(lp(np.abs(VO), 5) / .05, 0, 1)
duck = 1 - (.5 if LEGACY else .68) * venv                        # konuşurken müzik ~ -10 dB
sx = M['sfx'] / .4 if not LEGACY else 1.0                          # profil efekt düzeyi (trajedi: 0)
mix = VO + mus * M['drone'] * duck + pia * M['piano'] * (.5 + .5 * duck) + perc * .07 * duck + sfx * .4 * sx + crowd_bus * .1 * M.get('crowd', 0) * (.35 + .65 * duck)
mix *= np.interp(t, [0, .02, DUR - .5, DUR], [0, 1, 1, 0]); mix = mix / max(1e-9, np.max(np.abs(mix))) * .89
wavfile.write('build/mix.wav', SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16)); print('ok', DUR, 'profil', P.get('series'), 'müzik', P.get('music'))
