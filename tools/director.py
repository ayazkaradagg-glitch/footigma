"""FOOTIGMA Director: seriyi (prodüksiyon profilini) seçer ve profili okur.

  python3 tools/director.py <klasör> <seri>      -> <klasör>/production.json oluşturur, profili yazdırır
  python3 tools/director.py <klasör>             -> mevcut profili yazdırır
Seriler: brand/production-profiles/*.json (mysteries, comebacks, legendary-moments, untold-stories,
dark-side, tragedies, rivalries, forgotten-legends).
production.json'a Claude ayrıca "overrides" yazabilir (ör. {"look": {"captions": {"words": 2}}}); bunlar profilin
üzerine derin birleştirilir. Profil yoksa (eski videolar) DEFAULT kullanılır, hiçbir şey bozulmaz.
"""
import copy, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROF = os.path.join(ROOT, 'brand', 'production-profiles')
DEFAULT_SERIES = 'legendary-moments'


def series_list():
    return sorted(f[:-5] for f in os.listdir(PROF) if f.endswith('.json'))


def load(p):
    return json.load(open(p))


def merge(a, b):
    out = copy.deepcopy(a)
    for k, v in (b or {}).items():
        out[k] = merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else copy.deepcopy(v)
    return out


def profile(d, required=False):
    """Klasörün profili (production.json + overrides). Yoksa required=False ise varsayılan seri."""
    p = os.path.join(d, 'production.json')
    if not os.path.exists(p):
        if required: raise SystemExit('production.json yok: önce python3 tools/director.py <klasör> <seri>')
        prod = {'series': DEFAULT_SERIES, '_default': True}
    else:
        prod = load(p)
    s = prod.get('series')
    if s not in series_list(): raise SystemExit(f'Bilinmeyen seri: {s!r}. Seçenekler: {", ".join(series_list())}')
    return merge(load(os.path.join(PROF, s + '.json')), prod.get('overrides', {}))


def create(d, series):
    if series not in series_list(): raise SystemExit(f'Bilinmeyen seri: {series!r}. Seçenekler: {", ".join(series_list())}')
    os.makedirs(d, exist_ok=True); p = os.path.join(d, 'production.json')
    if os.path.exists(p):
        prod = load(p)
        if prod.get('series') != series: prod['series'] = series; json.dump(prod, open(p, 'w'), indent=2)
    else:
        json.dump({'series': series}, open(p, 'w'), indent=2)
    return profile(d)


if __name__ == '__main__':
    if len(sys.argv) == 3: print(json.dumps(create(sys.argv[1], sys.argv[2]), indent=2))
    elif len(sys.argv) == 2: print(json.dumps(profile(sys.argv[1]), indent=2))
    else: print(__doc__); sys.exit(1)
