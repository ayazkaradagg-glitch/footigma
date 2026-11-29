"""Görsel ölçümleri (derle.py ve img_check.py ortak kullanır).
- focus: akıllı kırpma için odak noktası (0-1). Önce OpenCV yüz algılama (varsa), yoksa detay/kenar yoğunluğu ağırlık merkezi.
- sharp: netlik (Laplasyen varyansı, 512 px'e küçültülmüş gri görüntüde). < 60 bulanık sayılır.
- dhash: 64 bit fark özeti; iki görsel arası Hamming mesafesi <= 6 ise aynı/çok benzer fotoğraf.
Sonuçlar build/imgs.json'da önbelleklenir (dosya boyutu + değişiklik zamanı ile)."""
import json, os
import numpy as np
from PIL import Image, ImageOps

try:
    import cv2
    _CASC = [os.path.join(cv2.data.haarcascades, n) for n in ('haarcascade_frontalface_default.xml', 'haarcascade_profileface.xml')] if hasattr(cv2, 'data') else []
    _CASC = [cv2.CascadeClassifier(p) for p in _CASC if os.path.exists(p)]
except Exception:
    cv2, _CASC = None, []


def gray(im, maxs=512):
    g = ImageOps.exif_transpose(im).convert('L'); s = maxs / max(g.size)
    return np.asarray(g.resize((max(1, int(g.width * s)), max(1, int(g.height * s))))).astype(np.float32) if s < 1 else np.asarray(g).astype(np.float32)


def laplacian_var(a):
    k = a[1:-1, 1:-1] * -4 + a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:]
    return float(k.var())


def dhash(a):
    im = Image.fromarray(a.astype(np.uint8)).resize((9, 8)); x = np.asarray(im).astype(np.int16)
    bits = (x[:, 1:] > x[:, :-1]).flatten(); return int(''.join('1' if b else '0' for b in bits), 2)


def hamming(a, b): return bin(a ^ b).count('1')


def faces(a):
    if not _CASC: return []
    u8 = a.astype(np.uint8); found = []
    for c in _CASC:
        r = c.detectMultiScale(u8, scaleFactor=1.1, minNeighbors=5, minSize=(int(min(u8.shape) * .06),) * 2)
        found += [tuple(map(int, f)) for f in (r if len(r) else [])]
    return found


def focus_of(a):
    h, w = a.shape; F = faces(a)
    if F:
        x, y, fw, fh = max(F, key=lambda f: f[2] * f[3])
        return [round((x + fw / 2) / w, 3), round((y + fh * .45) / h, 3)], True
    gx = np.abs(np.diff(a, axis=1))[:-1, :]; gy = np.abs(np.diff(a, axis=0))[:, :-1]; e = gx + gy
    wy = np.linspace(1.15, .75, e.shape[0])[:, None]; e = e * wy           # üst bölgeler (yüzler, başlar) biraz önde
    thr = max(float(np.quantile(e, .85)), float(e.max()) * .25, 1e-6); m = e >= thr; ys, xs = np.nonzero(m)
    if not len(xs): return [.5, .4], False
    fx, fy = float(xs.mean()) / w, float(ys.mean()) / h
    return [round(min(.8, max(.2, fx)), 3), round(min(.62, max(.2, fy)), 3)], False


def measure(path):
    im = Image.open(path); W, H = ImageOps.exif_transpose(im).size; a = gray(im)
    f, face = focus_of(a)
    return dict(size=[W, H], aspect=round(W / H, 3), focus=f, face=face, sharp=round(laplacian_var(a), 1), dhash=dhash(gray(im, 64)))


def scan(folder, cache=None):
    """folder/img içindeki görsellerin ölçümleri: {anahtar: {...}}. cache: önceki imgs.json 'meta' sözlüğü."""
    out, cache = {}, cache or {}; d = os.path.join(folder, 'img')
    if not os.path.isdir(d): return out
    for fn in sorted(os.listdir(d)):
        if not fn.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')): continue
        p = os.path.join(d, fn); k = os.path.splitext(fn)[0]; st = os.stat(p); sig = f'{st.st_size}:{int(st.st_mtime)}'
        if cache.get(k, {}).get('sig') == sig: out[k] = cache[k]; continue
        try: m = measure(p)
        except Exception as e: m = dict(error=str(e), size=[0, 0], aspect=1, focus=[.5, .4], face=False, sharp=0, dhash=0)
        m['sig'] = sig; m['file'] = fn; out[k] = m
    return out
