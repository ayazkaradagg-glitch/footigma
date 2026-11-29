"""Görsel seçim kontrolü (render'dan önce): python3 tools/img_check.py <klasör> [--strict]
Ölçer: çözünürlük, en-boy oranı, netlik, aynı/çok benzer fotoğraflar, storyboard'da kullanılmayan ya da 2'den fazla kullanılan görseller,
tam ekran kompozisyonda düşük çözünürlük. Sonuç: build/img_report.json + ekrana tablo. --strict: hata varsa çıkış kodu 1.
Filigran, yanlış kişi ve dönem uyumu otomatik ölçülemez: tools/sheet.py temas sayfasına Claude bakar ve README'ye yazar."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imgmeta

d = os.path.abspath(sys.argv[1]); strict = '--strict' in sys.argv
os.makedirs(os.path.join(d, 'build'), exist_ok=True)
cache_p = os.path.join(d, 'build', 'imgs.json'); cache = json.load(open(cache_p)).get('meta') if os.path.exists(cache_p) else None
M = imgmeta.scan(d, cache)
sb = open(os.path.join(d, 'build', 'storyboard.py')).read() if os.path.exists(os.path.join(d, 'build', 'storyboard.py')) else ''
used = {}
for k in M: used[k] = len(re.findall(r"['\"]" + re.escape(k) + r"['\"]", sb))
full = set(re.findall(r"SH\(\s*['\"]full['\"][^)]*?img\s*=\s*['\"](\w+)['\"]", sb, re.S))
errors, warns, rows = [], [], []
for k, m in sorted(M.items()):
    w, h = m['size']; short = min(w, h); flags = []
    if m.get('error'): errors.append(f'{k}: okunamadı ({m["error"]})'); continue
    if short < 500: errors.append(f'{k}: çok düşük çözünürlük ({w}x{h})'); flags.append('ÇOK-KÜÇÜK')
    elif short < 900: warns.append(f'{k}: düşük çözünürlük ({w}x{h}); tam ekran yerine blur/parallax kullanılır'); flags.append('düşük')
    if k in full and short < 1000: errors.append(f'{k}: tam ekran (full) için yetersiz çözünürlük ({w}x{h})')
    if m['sharp'] < 60: warns.append(f'{k}: bulanık olabilir (netlik {m["sharp"]})'); flags.append('bulanık?')
    if m['aspect'] > 2.4 or m['aspect'] < .35: warns.append(f'{k}: aşırı en-boy oranı ({m["aspect"]})'); flags.append('oran')
    if sb and used[k] == 0: warns.append(f'{k}: storyboard\'da kullanılmıyor'); flags.append('kullanılmıyor')
    if used[k] > 2: warns.append(f'{k}: {used[k]} kez kullanılıyor (gereksiz tekrar)'); flags.append('tekrar')
    rows.append((k, f'{w}x{h}', m['aspect'], m['sharp'], 'yüz' if m['face'] else 'detay', m['focus'], ','.join(flags)))
keys = sorted(M); dup = []
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        a, b = M[keys[i]], M[keys[j]]
        if a.get('dhash') and b.get('dhash') and imgmeta.hamming(a['dhash'], b['dhash']) <= 6: dup.append((keys[i], keys[j]))
for a, b in dup: warns.append(f'{a} ve {b} aynı/çok benzer fotoğraf')
json.dump(dict(meta=M, errors=errors, warnings=warns, duplicates=dup, used=used), open(os.path.join(d, 'build', 'img_report.json'), 'w'), indent=1, ensure_ascii=False)
print(f"{'anahtar':16} {'boyut':11} {'oran':>5} {'netlik':>7} odak")
for r in rows: print(f'{r[0]:16} {r[1]:11} {r[2]:5} {r[3]:7} {r[4]} {r[5]} {r[6]}')
for e in errors: print('HATA  ', e)
for w in warns: print('UYARI ', w)
print(f'{len(M)} görsel, {len(errors)} hata, {len(warns)} uyarı')
sys.exit(1 if strict and errors else 0)
