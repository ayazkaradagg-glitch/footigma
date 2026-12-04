# Sahne derleyicisi: storyboard (sahneler + kelimeye bağlı nesneler) -> sahne.js + build/events.json
# Zamanlar build/aligned.json'daki kelime başlangıçlarından; pano/karanlık sahnelerde yerleşim ve kamera otomatik.
import json, math, re, sys, os
# Kullanım: python3 sinematik/motor/derle.py <klasör>   (klasör/build/storyboard.py + build/aligned.json → klasör/sahne.js)
R = os.path.abspath(sys.argv[1]); D = os.path.join(R, 'build')
# ---------- FOOTIGMA v1.2: prodüksiyon profili (tools/director.py) ----------
# production.json yoksa varsayılan seri kullanılır. FOOTIGMA_LEGACY=1 -> v1.1 görünümü (profil görünümü, çekim katmanı ve
# pano dönüştürme kapalı; eski videoları birebir yeniden üretmek için).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
LEGACY = os.environ.get('FOOTIGMA_LEGACY') == '1'
try:
    from director import profile as _profile
    PROF = _profile(R)
except Exception as _e:
    print('UYARI: profil okunamadı, v1.1 varsayılanları:', _e); PROF = {}
LOOK = None if LEGACY else PROF.get('look')
PROFILE = dict(transition=PROF.get('transition', .8), camera_drift=PROF.get('camera_drift', .05), caption_words=PROF.get('caption_words', 3), accent=PROF.get('accent', '#F5F5F5'), series=PROF.get('series'))
if os.path.exists(os.path.join(R, 'profile.json')): PROFILE.update(json.load(open(os.path.join(R, 'profile.json'))))
if True:  # görsel ölçüleri ve akıllı kırpma odakları img/'den otomatik (tools/imgmeta.py, önbellekli)
    import imgmeta
    _old = json.load(open(os.path.join(D, 'imgs.json'))) if os.path.exists(os.path.join(D, 'imgs.json')) else {}
    META = imgmeta.scan(R, _old.get('meta'))
    _sz = {k: m['size'] for k, m in META.items()}
    json.dump({'map': {}, 'size': _sz, 'meta': META}, open(os.path.join(D, 'imgs.json'), 'w'), indent=0)
A = json.load(open(f'{D}/aligned.json')); SZ = json.load(open(f'{D}/imgs.json'))['size']
TR = str.maketrans({'İ': 'i'})
norm = lambda w: re.sub(r'[^0-9a-zçğıöşü]', '', w.translate(TR).lower())
TOK = [norm(x['w']) for x in A]
CUR = [0]
def T(ph):
    q = [norm(w) for w in ph.split()]; q = [w for w in q if w]
    for i in range(CUR[0], len(TOK) - len(q) + 1):
        if TOK[i:i + len(q)] == q: CUR[0] = i; return A[i]['s']
    sys.exit(f'bulunamadı: {ph!r} (imleç {CUR[0]}: {" ".join(TOK[CUR[0]:CUR[0]+8])})')
# ---------- kapanış (v1.3): slogan söylendiği an logo kartı açılır, ardından gelen soru kartta yazılır; toplam ~4-5 sn ----------
SLOGAN = 'Every legend hides a story'
def _find_seq(words, start=0):
    q = [norm(w) for w in words.split()]
    for i in range(start, len(TOK) - len(q) + 1):
        if TOK[i:i + len(q)] == q: return i
    return None
CLOSE = None
if LOOK:
    _cl = LOOK.get('closing', {}); _min, _max = _cl.get('min', 3.0), _cl.get('max', 4.2)
    _i = _find_seq(SLOGAN, max(0, len(TOK) - 30))
    if _i is not None:
        _t0 = A[_i]['s'] - .08; _q = A[_i + 5:]
        END = max(A[-1]['e'] + .55, _t0 + _min)
        CLOSE = dict(t0=round(_t0, 3), say=[round(A[_i + k]['s'], 3) for k in range(5)], q=' '.join(w['w'] for w in _q).strip() or None,
                     qT=round(_q[0]['s'], 3) if _q else None, cta=None)
        if CLOSE['q']:   # "Luck or belief? Comment below." -> soru + çağrı
            m_ = re.match(r'(.*?\?)\s*(.*)$', CLOSE['q'])
            if m_ and m_.group(2): CLOSE['q'], CLOSE['cta'] = m_.group(1), m_.group(2)
        if CLOSE['q'] and not CLOSE['cta']: CLOSE['cta'] = _cl.get('cta')   # v1.4: çağrı seslendirilmez, yalnızca ekranda (kapanış 3-4 sn)
        if END - _t0 > _max: print(f'UYARI kapanış {END - _t0:.1f} sn (hedef {_min}-{_max}); slogandan sonraki metni kısalt')
    else:
        _t0 = A[-1]['e'] + .2; END = _t0 + _cl.get('logo_only', 2.2); CLOSE = dict(t0=round(_t0, 3), say=None, q=None, qT=None, cta=None)
else:
    END = A[-1]['e'] + 2.3
FPS = 30; NF = round(END * FPS)

# ---------- nesne kurucuları ----------
def P(img, at, name=None, w=760, crop=None, **k): return dict(type='polaroid', img=img, at=at, name=name, w=w, crop=crop, **k)
def TG(at, small, big, sub=None, w=680, **k): return dict(type='tag', at=at, small=small, big=big, sub=sub, w=w, **k)
def BD(at, text, red=False, size=78, **k): return dict(type='band', at=at, text=text, red=red, size=size, **k)
def DC(at, head, key, keyAt=None, h=1150, **k): return dict(type='doc', at=at, head=head, key=key, keyAt=keyAt, w=1000, h=h, **k)
def TI(at, text, size=170, **k): return dict(type='title', at=at, text=text, size=size, **k)
def ST(at, text, strikeAt, size=130, **k): return dict(type='strike', at=at, text=text, strikeAt=strikeAt, size=size, **k)
def HT(img, at, crop=None, w=1150, **k): return dict(type='halftone', img=img, at=at, crop=crop, w=w, **k)
def RG(at, text, size=60, **k): return dict(type='region', at=at, text=text, size=size, **k)
def CT(at, frm, to, fmt, size=260, **k): return dict(type='counter', at=at, frm=frm, to=to, fmt=fmt, size=size, **k)
def SB(at, home, away, score, minute='', **k): return dict(type='scoreboard',at=at,home=home,away=away,score=score,minute=minute,w=900,h=360,**k)
def TB(at, players, arrows=(), **k): return dict(type='tactical',at=at,players=players,arrows=arrows,w=900,h=580,**k)
def FX(at, kind, title, lines=(), **k):
    if kind not in ('trophy','clock','player','versus','quote','jersey','ticket','career','news','evidence'): raise ValueError(kind)
    return dict(type='footballfx',at=at,kind=kind,title=title,lines=list(lines),w=900,h=650,**k)
def TH(a, b, at=None): return dict(type='thread', a=a, b=b, at=at)
def GD(at, ll, label, **k): return dict(type='glowdot', at=at, ll=ll, label=label, **k)
def RT(at, pts, dur=1.2, **k): return dict(type='route', at=at, pts=pts, dur=dur, **k)

PL = {'selanik': (22.94, 40.64), 'manastir': (21.33, 41.03), 'istanbul': (28.97, 41.01), 'canakkale': (26.4, 40.15), 'mus': (41.5, 38.75), 'bitlis': (42.1, 38.4),
      'diyarbakir': (40.22, 37.91), 'halep': (37.16, 36.2), 'sam': (36.3, 33.51), 'samsun': (36.33, 41.29), 'amasya': (35.83, 40.65), 'erzurum': (41.27, 39.9), 'sivas': (37.02, 39.75),
      'ankara': (32.85, 39.93), 'yozgat': (34.8, 39.82), 'polatli': (32.15, 39.58), 'afyon': (30.54, 38.76), 'izmir': (27.14, 38.42), 'hatay': (36.16, 36.2), 'bilecik': (29.98, 40.14), 'adana': (35.32, 37.0)}
def proj(lo, la): return ((lo - 20) * 600 * math.cos(math.radians(30)), (46 - la) * 600)


YATAY = bool(os.environ.get('YATAY')); FW, FH = (1920, 1080) if YATAY else (1080, 1920)
def yerlestir_yatay(o, kind, h, w, L):
    """Yatay (16:9) yerleşim: pano soldan sağa akar, bantlar ebeveynin altına; karanlıkta yazılar görselin sağına."""
    o['_h'], o['_w'] = h, w; big = L['big']; ty = o['type']
    visual = ty in ('polaroid', 'tag', 'doc', 'halftone')
    if kind == 'board':
        if ty == 'band' and big is not None:
            px, py, ph_, pw = big['x'], big['y'], big['_h'], big['_w']
            o['y'] = py + ph_ / 2 + (o['size'] * .8 if big['type'] in ('tag', 'doc') else -40) + L['nb'] * (o['size'] * 1.9); L['nb'] += 1
            o['x'] = px + (90 if L['nb'] % 2 else -60); o['x'] = min(max(o['x'], px - pw / 2 + w / 2 - 60), px + pw / 2 - w / 2 + 60)
            o['rot'] = o.get('rot', [-.04, .03, -.02, .05][L['nb'] % 4]); o['_parent'] = big['id']; return
        o.pop('x', None); o.pop('y', None)
        o['x'] = L['cx'] + w / 2; o['y'] = L['side'] * (150 if visual else 60) - (h / 2 - 450 if h > 900 else 0) * 0
        if ty in ('title', 'strike'): o['_cy'] = o['y']; o['y'] = o['_cy'] - h / 2 + o['size'] * .74
        L['side'] = -L['side']; L['cx'] += w + 170; L['nb'] = 0
        if 'rot' not in o and visual: o['rot'] = [-.035, .03, -.02, .045, -.05, .02][(L['k'] + int(L['cx'])) % 6]
        if visual or ty == 'counter': L['big'] = o
        return
    # karanlık
    if 'x' in o and 'y' in o and not visual:  # elle verilmiş (yalnız tek sütun sahneler)
        if big is None:
            if ty in ('title', 'strike'): o['_cy'] = o['y'] + h / 2 - o['size'] * .74
            return
    if visual:
        x0 = max(L['cx'], L['sw'] + 220) if big is None and 'sw' in L else (L['cx'] if big is None else big['x'] + big['_w'] / 2 + 220 + (L.get('colw', 0)))
        o['x'] = x0 + w / 2; o['y'] = 0; L['big'] = o; L['col_y'] = None; L['colw'] = 0; L['cx'] = o['x'] + w / 2 + 220; return
    if big is None:  # yalnız yazı: ortada üst üste
        o['x'] = 0; top = L['cy']
        o['y'] = top + h / 2
        if ty in ('title', 'strike'): o['_cy'] = o['y']; o['y'] = top + o['size'] * .74
        L['cy'] = top + h + 110; L['sw'] = max(L.get('sw', 0), w / 2); return
    # görselin sağında sütun
    if L['col_y'] is None: L['col_y'] = -big['_h'] / 2 + 40
    top = L['col_y']; o['x'] = big['x'] + big['_w'] / 2 + 140 + w / 2; L['colw'] = max(L.get('colw', 0), w + 140)
    o['y'] = top + h / 2
    if ty in ('title', 'strike'): o['_cy'] = o['y']; o['y'] = top + o['size'] * .74
    L['col_y'] = top + h + 90; o['_colof'] = big['id']
SCENES = []
def SC(kind, ph, items=(), year=None, cam=None, glitch=None, boom=False, lead=.3, tr=None, peak=False, board=None):
    t = T(ph) - lead; CUR0 = CUR[0]   # board=True: pano olarak kalması zorunlu; board=False: çekime dönüştür
    SCENES.append(dict(kind=kind, t=t, items=list(items), year=year, cam=cam, glitch=glitch or [], boom=boom, cur=CUR0, tr=tr, peak=peak, board=board))

# ---------- v1.2 çekim (shot) sahneleri: tam ekran kompozisyonlar ----------
LAYOUTS = ('full', 'pan', 'blur', 'parallax', 'split', 'type', 'spotlight', 'auto')
def SH(layout, ph, items=(), img=None, img2=None, move=None, focus=None, focus2=None, color=None, bg=None, colors=None, labels=None,
       tr=None, peak=False, year=None, lead=.3, grade=None, fx=None, reveal=None, kb=None, glitch=None, boom=False,
       imgs=None, climax=None, lock=False, about=None, key=False, reuse=False, vs=None, calm=False, cuts=None, foci=None, card=None):
    """imgs: aynı sahnede sırayla gösterilecek ek görseller (uzun cümlede görsel değişimi, climax montajı).
    climax=True: hikâyenin zirvesi (özel sahne). lock=True: yönetmen kompozisyonu değiştirmez. about: sahnenin anlattığı (görsel ilişki kontrolü)."""
    if layout not in LAYOUTS: sys.exit(f'bilinmeyen kompozisyon: {layout!r} (seçenekler: {", ".join(LAYOUTS)})')
    for k_ in (img, img2, *(imgs or [])):
        if k_ and k_ not in SZ: sys.exit(f'görsel yok: img/{k_}.jpg')
    t = T(ph) - lead; CUR0 = CUR[0]
    SCENES.append(dict(kind='shot', layout=layout, t=t, items=list(items), img=img, img2=img2, move=move, focus=focus, focus2=focus2, color=color, bg=bg,
                       colors=colors, labels=labels, tr=tr, peak=peak, year=year, grade=grade, fx=fx, reveal=reveal, kb=kb, glitch=glitch or [], boom=boom, cur=CUR0, cam=None,
                       imgs=list(imgs or []), climax=climax, lock=lock, about=about, key=key, reuse=reuse, vs=vs, calm=calm,
                       cuts=[T(c_) - .12 for c_ in (cuts or [])], foci=foci or {}, card=card))   # cuts: imgs sırayla bu kelimelerde gelir (montaj kesmesi söylenen kelimeye oturur)
def K(at, text, size=150, style=None, color=None, slot=None, y=None, sub=None, until=None, **k): return dict(type='k', at=at, text=text, size=size, style=style, color=color, slot=slot, y=y, sub=sub, until=until, **k)
def N(at, frm, to, prefix='', suffix='', sub=None, dur=1.2, size=260, dec=0, slot=None, y=None, until=None, roll=None, **k):
    # roll: sayının saydırılması. Küçük sayılarda (fark < 20) varsayılan KAPALI: ara değerler ("5 OF 9") yanlış bilgi gibi görünmesin.
    if roll is None: roll = abs(to - frm) >= 20
    return dict(type='num', at=at, frm=frm, to=to, prefix=prefix, suffix=suffix, sub=sub, dur=dur, size=size, dec=dec, slot=slot, y=y, until=until, roll=roll, **k)
def LT(at, name, sub=None, color=None, y=None, until=None, **k): return dict(type='lt', at=at, name=name, sub=sub, color=color, y=y, until=until, **k)
GKINDS = ('score', 'clock', 'versus', 'stats', 'career', 'timeline', 'trophy', 'player', 'tactic', 'transfer', 'table', 'streak', 'final', 'icons', 'pact', 'ekg', 'icd', 'cpr', 'ruling')
def G(kind, at, **p):
    if kind not in GKINDS: sys.exit(f'bilinmeyen grafik: {kind!r} (seçenekler: {", ".join(GKINDS)})')
    if 'focus' in p: p['fc'] = p.pop('focus')
    return dict(type='g', kind=kind, at=at, **p)
_K, _N, _LT, _G = K, N, LT, G   # iç kullanım: storyboard bu adları (ör. G = renk) yeniden tanımlayabilir

exec(open(f'{D}/storyboard.py').read())

# ---------- v1.2 yönetmen katmanı ----------
import random as _rnd
DIRLOG = []; CHECKS = []
def _strip(s): return re.sub(r'[*]', '', s)
_LAST_SCORE = [None]   # skor değişimi sahneler arası izlenir (3-0 -> 3-1 animasyonu)
def _convert_items(items):
    """Dünya (pano/karanlık) öğelerini ekran öğelerine çevirir. Döner: [(görsel_anahtarı|None, at, [ekran öğeleri])] grupları."""
    groups = [[None, None, []]]; last_score = _LAST_SCORE
    for it in items:
        ty = it['type']; at = it.get('at')
        if ty in ('polaroid', 'halftone'):
            if groups[-1][0] is None and not groups[-1][2]: groups[-1][0], groups[-1][1] = it['img'], at
            else: groups.append([it['img'], at, []])
            if it.get('name'): groups[-1][2].append(_LT(at, it['name']))
            continue
        out = None
        if ty == 'title': out = _K(at, it['text'], size=min(170, it.get('size', 150)), color=it.get('color'))
        elif ty == 'strike': out = _K(at, it['text'], size=min(150, it.get('size', 130)), style='rise')
        elif ty == 'band': out = _LT(at, it['text'])
        elif ty == 'tag': out = _K(at, it['big'], size=200, sub=' · '.join(x for x in (it.get('small'), it.get('sub')) if x))
        elif ty == 'scoreboard':
            sc_ = re.sub(r'\s', '', it['score']); out = _G('score', at, home=it['home'], away=it['away'], score=sc_, prev=last_score[0], minute=it.get('minute') or None); last_score[0] = sc_
        elif ty == 'counter':
            f = str(it.get('fmt', '')); suf = re.search(r'\+\s*"([^"]*)"\s*$', f); pre = re.search(r'"([^"]*)"\s*\+\s*Math', f)
            out = _N(at, it['frm'], it['to'], prefix=pre.group(1) if pre else '', suffix=suf.group(1) if suf else '', sub=it.get('sub'), dur=it.get('dur', 1.2), size=min(260, it.get('size', 240)))
        elif ty == 'tactical':
            cols = []; pl = []
            for pp in it['players']:
                c = pp[2] if len(pp) > 2 else '#C9A66B'
                if c not in cols: cols.append(c)
                pl.append([pp[0], pp[1], cols.index(c)])
            out = _G('tactic', at, players=pl, arrows=it.get('arrows', []), colors=cols or None)
        elif ty == 'footballfx':
            kd, L_ = it['kind'], it.get('lines') or []
            if kd == 'trophy': out = _G('trophy', at, title=it['title'], sub=L_[-1] if L_ else None)
            elif kd == 'versus' and len(L_) >= 2: out = _G('versus', at, names=L_[:2])
            elif kd == 'career' and L_: out = _G('career', at, nodes=[[x, ''] for x in L_[:5]])
            elif kd == 'player': out = _G('player', at, name=it['title'], lines=[[x, ''] for x in L_[:3]])
            else: out = _K(at, it['title'], sub=' · '.join(L_[:2]) if L_ else None)
        elif ty == 'doc': out = _K(at, it.get('key') or (it.get('head') or [''])[0], size=110, style='type', sub=(it.get('head') or [None])[0])
        if out is not None: groups[-1][2].append(out)
    return groups
def _choose(si, sc, prev_layout):
    W_ = dict((LOOK or {}).get('layouts', {})); W_.pop('board', None)
    img = sc.get('img'); m = META.get(img, {}) if img else {}
    if not img: return 'type'
    if sc.get('img2') and W_.get('split', 0) > 0: return 'split'
    W_.pop('split', None)
    has_g = any(i['type'] == 'g' and i['kind'] != 'score' for i in sc['items']); has_big = sum(1 for i in sc['items'] if i['type'] in ('k', 'num'))
    if has_g: return 'type'
    short = min(m.get('size', [0, 0])) if m.get('size') else 0; asp = m.get('aspect', 1)
    W_['blur'] = W_.get('blur', 0) if short < 700 else 0          # v1.3: bulanık arka plan yalnızca kullanılamayacak kadar küçük görselde
    if short < 700: return 'blur'
    if asp > 1.25: W_['pan'] = max(W_.get('pan', 0), 3); W_['full'] = W_.get('full', 0) * (.6 if m.get('face') else .25)   # yatay: pan & scan
    else: W_['pan'] = 0
    if asp < .9: W_['full'] = W_.get('full', 0) * 2
    if si == 0 and short >= 900: return 'full'   # açılış: net, tam ekran görsel (kanca karesi)
    W_['type'] = W_.get('type', 0) * (1.2 if has_big >= 2 else .25)
    if prev_layout in W_ and len([k for k, v in W_.items() if v > 0]) > 1: W_[prev_layout] = 0      # art arda aynı kompozisyon yok
    ks = [k for k, v in W_.items() if v > 0] or ['full']; r = _rnd.Random(si * 7919 + len(TOK)); tot = sum(W_[k] for k in ks); x = r.random() * tot
    for k in ks:
        x -= W_[k]
        if x <= 0: return k
    return ks[-1]
if LOOK:
    MOVES = ['in', 'left', 'out', 'right', 'in', 'up']
    NEW = []; _nb = [0]; _last_board = [False]
    def _keep_board(sc):
        """Pano yalnızca profil izin veriyorsa, art arda değilse ve sahnelerin en fazla %40'ı kadar kalır."""
        if sc['kind'] != 'board' or not LOOK.get('board') or sc.get('board') is False: return False
        if sc is SCENES[0] and sc.get('board') is not True: return False   # açılış her zaman tam ekran kanca karesi
        ok = sc.get('board') is True or (not _last_board[0] and (_nb[0] + 1) / max(1, len(SCENES)) <= .4)
        return ok
    for si, sc in enumerate(SCENES):
        keep = _keep_board(sc)
        if sc['kind'] == 'board': _nb[0] += keep; _last_board[0] = keep
        elif sc['kind'] != 'map': _last_board[0] = False
        if sc['kind'] in ('board', 'dark') and not keep:
            gr = _convert_items(sc['items'])
            for gi, (im, at, its) in enumerate(gr):
                if gi > 0 and at is not None:
                    CUR[0] = sc['cur']; t0 = T(at) - .15; cur0 = CUR[0]
                else: t0, cur0 = sc['t'], sc['cur']
                NEW.append(dict(kind='shot', layout='auto', t=t0, items=its, img=im, img2=None, move=None, focus=None, focus2=None, color=None, bg=None, colors=None, labels=None,
                                tr=sc.get('tr'), peak=sc.get('peak') or any(x['type'] == 'g' and (x['kind'] == 'trophy' or (x['kind'] == 'score' and x.get('prev') and x.get('prev') != x.get('score'))) for x in its), year=sc.get('year'), grade=None, fx=None, reveal=None, kb=None,
                                glitch=sc.get('glitch') if gi == 0 else [], boom=sc.get('boom') and gi == 0, cur=cur0, cam=None, _from=sc['kind'], imgs=[], climax=None, lock=False, about=None, key=False, reuse=False))
            DIRLOG.append(f"{sc['kind']} sahnesi ({sc['t']:.1f} sn) -> {len(gr)} çekim")
        else: NEW.append(sc)
    SCENES[:] = sorted(NEW, key=lambda s: s['t'])
    prev = None
    for si, sc in enumerate(SCENES):
        if sc['kind'] != 'shot': prev = sc['kind']; continue
        if sc['layout'] == 'auto': sc['layout'] = _choose(si, sc, prev); sc['_auto'] = True
        if sc['move'] is None: sc['move'] = 'in' if sc.get('peak') else MOVES[si % len(MOVES)]
        if sc.get('peak') and sc['kb'] is None: sc['kb'] = (LOOK.get('kenburns') or .07) * 1.6
        prev = sc['layout']
    # ---- v1.3 kuralları ----
    CL_ = LOOK.get('climax', {}); HOLD = LOOK.get('max_hold', 4.2)
    def _short(k): m = META.get(k, {}); return min(m.get('size', [0, 0])) if k else 0
    def _asp(k): return META.get(k, {}).get('aspect', 1) if k else 1
    # a) slogan ve kapanış kartının üstünde kalacak öğeler: kart bunları kendisi gösterir (tekrar yok)
    if CLOSE:
        for sc in SCENES:
            if sc['kind'] != 'shot': continue
            keep = []
            for it in sc['items']:
                txt = norm(re.sub(r'\s+', '', str(it.get('text', ''))))
                if it['type'] == 'k' and ('everylegendhidesastory' in txt): DIRLOG.append(f"slogan tekrarı kaldırıldı ({sc['t']:.1f} sn): kapanış kartında gösteriliyor"); continue
                keep.append(it)
            sc['items'] = keep
        late = [s for s in SCENES if s['t'] >= CLOSE['t0'] - .3]
        for s in late: DIRLOG.append(f"kapanış kartının altında kalan sahne kaldırıldı ({s['t']:.1f} sn)")
        SCENES[:] = [s for s in SCENES if s not in late]
    # b) bulanık arka plan varsayılan değil: iyi görselde full/pan
    for sc in SCENES:
        if sc['kind'] == 'shot' and sc['layout'] == 'blur' and not sc.get('lock') and _short(sc.get('img')) >= 700:
            sc['layout'] = 'pan' if _asp(sc['img']) > 1.25 else 'full'; DIRLOG.append(f"blur -> {sc['layout']} ({sc['t']:.1f} sn, görsel yeterli)")
    # c) climax: işaretli değilse zirvelerden kupa/şampiyonluk anı ya da sonuncusu
    shots = [s for s in SCENES if s['kind'] == 'shot']
    if not any(s.get('climax') for s in shots) and CL_.get('auto', True):
        pk = [s for s in shots if s.get('peak')]
        def _champ(s): return any((i['type'] == 'g' and i['kind'] == 'trophy') or (i['type'] == 'k' and re.search(r'CHAMPION|TROPHY|TITLE|WIN', str(i.get('text', '')).upper())) for i in s['items'])
        cand = [s for s in pk if _champ(s)] or pk[-1:]
        if cand: cand[-1]['climax'] = True; DIRLOG.append(f"climax: {cand[-1]['t']:.1f} sn")
    for s in shots:
        if s.get('climax'):
            s['peak'] = True
            if s['layout'] in ('blur', 'type', 'split') and s.get('img') and not s.get('lock'): s['layout'] = 'pan' if _asp(s['img']) > 1.25 else 'full'
            if s.get('kb') is None: s['kb'] = (LOOK.get('kenburns') or .07) * 2.2
            if s.get('tr') is None: s['tr'] = dict(type='flash', dur=.3) if (LOOK.get('overlays') or {}).get('flash') else dict(type='zoom', dur=.4)
    # d) art arda aynı kompozisyon yok (açık seçimlerde de; lock=True hariç)
    ALT = {'full': ['pan', 'parallax'], 'pan': ['full', 'parallax'], 'parallax': ['full', 'pan'], 'blur': ['parallax', 'full'], 'split': ['full', 'type'], 'type': ['parallax', 'full'], 'spotlight': ['full', 'parallax']}
    for a_, b_ in zip(SCENES, SCENES[1:]):
        if a_.get('layout', a_['kind']) == b_.get('layout', b_['kind']) and b_['kind'] == 'shot' and not b_.get('lock'):
            for alt in ALT.get(b_['layout'], []):
                if alt in ('full', 'pan', 'parallax') and not b_.get('img'): continue
                if alt == 'pan' and _asp(b_.get('img')) <= 1.25: continue
                if alt == 'full' and _short(b_.get('img')) < 900: continue
                DIRLOG.append(f"art arda {b_['layout']} -> {alt} ({b_['t']:.1f} sn)"); b_['layout'] = alt; break
            else: CHECKS.append(f"art arda aynı kompozisyon: {b_['layout']} ({b_['t']:.1f} sn) — farklı görsel ya da kompozisyon gerekli")
    # d2) aynı fotoğrafın tekrarı: daha önce kullanılan görsel yerine aynı kişinin/olayın kullanılmamış başka fotoğrafı (IMGINFO'da ortak isim)
    IMGINFO_ = globals().get('IMGINFO', {})
    _GEN = {'european', 'cup', 'cups', 'final', 'finals', 'league', 'the', 'coach', 'champions', 'uefa', 'fifa', 'world', 'stadium', 'estádio', 'portrait', 'archive', 'january', 'february', 'march',
            'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december', 'premier', 'europa', 'club', 'football'}
    def _caps(k): return {w.lower() for w in re.findall(r"[A-ZÀ-ÖØ-Þ][\w'’\-]+", IMGINFO_.get(k, '')) if len(w) > 2} - _GEN
    _freq = {}
    for k_ in IMGINFO_:
        for w_ in _caps(k_): _freq[w_] = _freq.get(w_, 0) + 1
    _COMMON = {w_ for w_, n_ in _freq.items() if n_ >= max(3, .4 * len(IMGINFO_))}   # hikâyenin genel adları (ör. kulüp): kişi sayılmaz
    def _names(k): return _caps(k) - _COMMON
    def _years(s): return {int(y) for y in re.findall(r'\b(18\d\d|19\d\d|20\d\d)\b', s or '')}
    allimg = set(SZ); used_ = set()
    def _near(a_, b_): return a_ in META and b_ in META and META[a_].get('dhash') and META[b_].get('dhash') and imgmeta.hamming(META[a_]['dhash'], META[b_]['dhash']) <= 6
    def _isdup(k_): return k_ in used_ or any(_near(k_, u) for u in used_)
    def _swap(k_, sc, extra=()):
        si_ = SCENES.index(sc); t_e_ = SCENES[si_ + 1]['t'] if si_ + 1 < len(SCENES) else END
        sy = _years(' '.join(w['w'] for w in A if sc['t'] - .2 <= w['s'] <= t_e_ + .2) + ' ' + (sc.get('about') or ''))
        def ok_year(c): cy = _years(IMGINFO_.get(c)); return not (sy and cy) or min(abs(a - b) for a in sy for b in cy) <= 2
        cand = [c for c in sorted(allimg - used_ - set(extra)) if c in IMGINFO_ and _names(c) & _names(k_) and not _isdup(c) and ok_year(c)]
        if cand: DIRLOG.append(f"tekrar eden fotoğraf {k_} -> {cand[0]} ({sc['t']:.1f} sn, aynı kişinin başka fotoğrafı)"); return cand[0]
        CHECKS.append(f"aynı fotoğraf tekrar kullanılıyor ({sc['t']:.1f} sn): {k_} — aynı kişinin farklı bir arşiv fotoğrafını bul (IMGINFO'ya yaz) ya da reuse=True"); return k_
    for sc in SCENES:
        if sc['kind'] != 'shot':   # pano/harita sahnelerindeki fotoğraflar da sayılır
            for it in sc.get('items', []):
                if it.get('img'): used_.add(it['img'])
            continue
        if sc.get('img') and _isdup(sc['img']) and not sc.get('reuse'):
            new = _swap(sc['img'], sc, sc.get('imgs', []))
            if new != sc['img']: sc['img'] = new; sc['focus'] = None
        if sc.get('img'): used_.add(sc['img'])
        keep = []
        for k_ in sc.get('imgs', []):
            if _isdup(k_) and not sc.get('reuse'):
                new = _swap(k_, sc)
                if new == k_: continue   # bulunamadıysa ek görseli kullanma (kadraj değişimi devreye girer)
                k_ = new
            keep.append(k_); used_.add(k_)
        sc['imgs'] = keep
        if sc.get('img2'): used_.add(sc['img2'])
    # d3) anahtar anlar (key=True): profile özel kompozisyon (gizem/karanlık taraf: spotlight; diğerleri: hero)
    for sc in SCENES:
        if sc['kind'] == 'shot' and sc.get('key') and not sc.get('climax'):
            kl = LOOK.get('key_layout', 'hero')
            if kl == 'spotlight' and sc.get('img') and not sc.get('lock'): sc['layout'] = 'spotlight'
            sc['peak'] = sc.get('peak') or False; sc['kb'] = sc.get('kb') or (LOOK.get('kenburns') or .07) * 1.5
            if sc.get('tr') is None: sc['tr'] = dict(type='zoom', dur=.35) if kl != 'spotlight' else dict(type='dip', dur=.5)
    nkey = sum(1 for s in SCENES if s.get('key'))
    if nkey == 0: CHECKS.append("anahtar an yok: hikâyenin 2-3 önemli anını SH(..., key=True) ile işaretle (climax hariç)")
    # e) uzun tutuş: aynı görsel en fazla HOLD sn; sonra ek görsel (imgs) ya da yeni kadraj (dinamik kırpma)
    for si, sc in enumerate(SCENES):
        if sc['kind'] != 'shot' or sc['layout'] not in ('full', 'pan', 'parallax', 'type', 'blur', 'spotlight') or not sc.get('img'): continue
        t_e = SCENES[si + 1]['t'] if si + 1 < len(SCENES) else (CLOSE['t0'] if CLOSE else END)
        dur = t_e - sc['t']; pool = [sc['img']] + [k for k in sc.get('imgs', []) if k != sc['img']]
        if sc.get('cuts'):
            if len(sc['cuts']) != len(pool) - 1: sys.exit(f"cuts sayısı ({len(sc['cuts'])}) imgs sayısıyla ({len(pool) - 1}) aynı olmalı ({sc['t']:.1f} sn)")
            ts_ = [sc['t']] + sc['cuts']
            sc['segs'] = [dict(t=round(ts_[k], 3), img=im, f=sc['foci'].get(im) or (sc.get('focus') if im == sc['img'] else None) or META.get(im, {}).get('focus'), z=1.0, move=['in', 'left', 'out', 'right'][(k + si) % 4]) for k, im in enumerate(pool)]
            DIRLOG.append(f"kelimeye bağlı montaj ({sc['t']:.1f} sn): {len(pool)} görsel"); continue
        step = CL_.get('montage', .95) if sc.get('climax') and len(pool) > 2 else (HOLD * (1.5 if sc.get('climax') else 1))
        if dur <= step + .3 and len(pool) == 1: continue
        n = max(len(pool) if sc.get('climax') else 1, int(-(-dur // step))); segs = []
        for k in range(n):
            im = pool[k % len(pool)]; close = (k // len(pool)) % 2 == 1
            segs.append(dict(t=round(sc['t'] + dur * k / n, 3), img=im, f=(sc.get('focus') if im == sc['img'] else None) or META.get(im, {}).get('focus'), z=1.32 if close else 1.0,
                             move=['in', 'left', 'out', 'right'][(k + si) % 4]))
        if len(segs) > 1: sc['segs'] = segs; DIRLOG.append(f"uzun tutuş bölündü ({sc['t']:.1f} sn, {dur:.1f} sn): {len(segs)} kadraj, {len(set(x['img'] for x in segs))} görsel")
        if len(pool) == 1 and dur > HOLD * 1.6: CHECKS.append(f"aynı fotoğraf {dur:.1f} sn ekranda ({sc['img']}, yalnız kadraj değişiyor): imgs=[...] ile cümleye uygun ek görsel ver")
    # f) yalnızca yazıdan oluşan sahneler sınırlı
    to = [s for s in SCENES if s['kind'] == 'shot' and s['layout'] == 'type' and not s.get('img')]
    if len(to) > LOOK.get('text_max', 2): CHECKS.append(f"yalnızca yazı sahnesi sayısı {len(to)} (en fazla {LOOK.get('text_max', 2)}): " + ', '.join(f"{s['t']:.1f}s" for s in to) + " — hikâyeye uygun görsel ekle (img=...)")
    seq = [s.get('layout', s['kind']) + ('*' if s.get('climax') else '') for s in SCENES]
    print('yönetmen:', ' '.join(seq)); [print('  ' + x) for x in DIRLOG]

# ---------- v1.3 tutarlılık kontrolleri ----------
NUMW = {'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13,
        'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17, 'eighteen': 18, 'nineteen': 19, 'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'hundred': 100, 'thousand': 1000,
        'first': 1, 'second': 2, 'third': 3, 'once': 1, 'twice': 2, 'single': 1, 'nil': 0, 'half': None}
def _nums_in(s):
    out = {int(x) for x in re.findall(r'\d+', str(s).replace(',', ''))}
    for w in re.findall(r'[a-z]+', str(s).lower()):
        if NUMW.get(w) is not None: out.add(NUMW[w])
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s+(billion|million)', str(s).lower().replace(',', '')): out.add(int(float(m.group(1)) * (10 ** 9 if m.group(2) == 'billion' else 10 ** 6)))   # v1.4.1: "5 billion" = 5,000,000,000
    return out
def _said(t0, t1): return _nums_in(' '.join(w['w'] for w in A if t0 - .3 <= w['s'] <= t1 + .3))
ALL_SAID = _said(-1, 1e9)
def _shown(it):
    ty = it['type']
    if ty == 'k': return _nums_in(re.sub(r'[*]', '', it.get('text', '')))
    if ty == 'num': return {int(it['to'])} | ({int(it['frm'])} if it.get('frm') else set())
    if ty == 'g':
        k = it['kind']
        if k == 'score': return _nums_in(it.get('score', '')) | _nums_in(it.get('prev') or '')
        if k == 'stats': return {int(float(v)) for r in it.get('rows', []) for v in r[1:3]}
        if k == 'streak': return {int(it.get('n', 0))}
        if k == 'clock': return {int(it.get('to', 0))}
    return set()
STOPW = {'the', 'and', 'for', 'with', 'from', 'that', 'this', 'were', 'was', 'they', 'their', 'have', 'had', 'his', 'her', 'into', 'after', 'before', 'over', 'league', 'football', 'game', 'match', 'player', 'team'}
def _toks(s): return {x for x in re.findall(r'[a-zçğıöşü0-9]+', str(s).translate(TR).lower()) if len(x) >= 3 and x not in STOPW}
IMGINFO = globals().get('IMGINFO', {})
LASTSCORE = {}
GOALCUE = re.compile(r'\b(scor\w*|goals?|head\w*|equali[sz]\w*|struck|strike\w*|smash\w*|level\w*|back|net\w*|finish\w*|penalt\w*|rebound|won|win)\b')
if LOOK:
    for si, sc in enumerate(SCENES):
        if sc['kind'] != 'shot': continue
        t_e = SCENES[si + 1]['t'] if si + 1 < len(SCENES) else END
        CUR[0] = sc['cur']; win = _said(sc['t'] - 1, t_e + 1)
        wtxt = ' '.join(w['w'] for w in A if sc['t'] - 1.3 <= w['s'] <= t_e + 1.3).lower()
        for it in sc['items']:
            if it['type'] == 'g' and it['kind'] == 'score':   # skor: tek gollük ilerleme + gol ifadesi yeterli; söylenmemiş ara skora sıçrama hata
                pair = (it.get('home'), it.get('away')); cur_ = [int(x) for x in re.findall(r'\d+', it.get('score', ''))]; pv = [int(x) for x in re.findall(r'\d+', it.get('prev') or '')]
                last = LASTSCORE.get(pair)
                if pv and last is not None and pv != last and not set(pv) <= win:
                    CHECKS.append(f"skor sıçraması ({sc['t']:.1f} sn): önceki skor {it['prev']} ne gösterildi ne söylendi (son gösterilen {'-'.join(map(str, last))}) — seslendirmede hiç geçmiyor")
                LASTSCORE[pair] = cur_
                if pv and len(pv) == len(cur_) == 2 and sorted(c - q for c, q in zip(cur_, pv)) == [0, 1] and GOALCUE.search(wtxt): continue
            for n_ in sorted(_shown(it)):
                if n_ in win: continue
                CHECKS.append(f"sayı tutarsızlığı ({sc['t']:.1f} sn): ekranda {n_} " + ("başka bir yerde söyleniyor, bu sahnede değil" if n_ in ALL_SAID else "seslendirmede hiç geçmiyor") + f" — {it['type']} {str(it.get('text') or it.get('score') or it.get('to') or '')[:30]!r}")
        words = ' '.join(w['w'] for w in A if sc['t'] - .2 <= w['s'] <= t_e + .2) + ' ' + (sc.get('about') or '')
        for im in [sc.get('img'), sc.get('img2'), *sc.get('imgs', [])]:
            if not im: continue
            if im not in IMGINFO: CHECKS.append(f"görsel bilgisi yok: IMGINFO['{im}'] (kim/ne/ne zaman) — görsel-cümle ilişkisi doğrulanamadı"); continue
            if not (_toks(IMGINFO[im]) & _toks(words)): CHECKS.append(f"görsel-cümle ilişkisi zayıf ({sc['t']:.1f} sn): {im} = {IMGINFO[im]!r}, anlatılan: {' '.join(words.split()[:12])!r}")
    # rivayet: lanet/efsane/söylenti ifadeleri (RUMOURS) kesin gerçek gibi söylenemez — giriş cümlesi dahil
    RUM = [r.lower() for r in globals().get('RUMOURS', [])] + ['curse', 'cursed', 'jinx', 'hex', 'haunt', 'haunted', 'doomed', 'spell']
    HEDGE = re.compile(r"\b(legend|legends|reportedly|allegedly|supposedly|rumou?r\w*|myth\w*|so the story goes|story goes|they say|it is said|said to|according to|claimed|some say|some believe|fans believe|folklore|whispers?|later said|in his own words|in her own words|he says|she says|he said|she said|he admitted|calls himself|(?:later )?called (?:him|it|them)|(?:for|to) (?:\w+ )?fans)\b", re.I)  # v1.4.1: algı/atıf ("fans called it betrayal")
    sents = re.split(r'(?<=[.!?…])\s+', open(f'{R}/script.txt').read().strip()) if os.path.exists(f'{R}/script.txt') else []
    prev_h = False
    for si_, s_ in enumerate(sents):
        low = s_.lower(); has = any(re.search(r'\b' + re.escape(r) + r'\b', low) for r in RUM); hed = bool(HEDGE.search(s_))
        if has and not hed and not s_.rstrip().endswith("?") and not prev_h:
            CHECKS.append(f"rivayet kesin gerçek gibi sunuluyor{' (GİRİŞ CÜMLESİ)' if si_ < 2 else ''}: {s_!r} — 'Legend says', 'reportedly', 'so the story goes' gibi bir ifade ekle")
        prev_h = hed or (has and prev_h)
    for sc in SCENES:
        for it in sc.get('items', []):
            if it['type'] == 'k':
                tx = re.sub(r'[*\n]', ' ', it.get('text', '')).lower()
                if any(re.search(r'\b' + re.escape(r) + r'\b', tx) for r in RUM) and not HEDGE.search(tx) and '?' not in tx and not re.search(r'[“"]', it.get('text', '')):
                    CHECKS.append(f"rivayet: ekran başlığı rivayeti kesin gerçek gibi yazıyor ({sc['t']:.1f} sn): {it['text']!r} — soru, tırnak ya da 'LEGEND SAYS' ile ver")
    # dönem: görsel bilgisindeki yıl ile sahnede söylenen yıl uyuşmalı
    for si, sc in enumerate(SCENES):
        if sc['kind'] != 'shot': continue
        t_e = SCENES[si + 1]['t'] if si + 1 < len(SCENES) else END
        ys = {int(y) for y in re.findall(r'\b(18\d\d|19\d\d|20\d\d)\b', ' '.join(w['w'] for w in A if sc['t'] - .2 <= w['s'] <= t_e + .2) + ' ' + (sc.get('about') or ''))}
        for im in [sc.get('img'), *sc.get('imgs', [])]:
            iy = {int(y) for y in re.findall(r'\b(18\d\d|19\d\d|20\d\d)\b', IMGINFO.get(im, '') or '')}
            if ys and iy and min(abs(a - b) for a in ys for b in iy) > 2:
                CHECKS.append(f"dönem uyumsuz ({sc['t']:.1f} sn): {im} = {sorted(iy)}, anlatılan {sorted(ys)}")
    for c in dict.fromkeys(CHECKS): print('KONTROL', c)

# ---------- çözümleme ----------
OBJ, SPC, BEAT, GL, TLK, BOOMS = [], [], [], [], [], []
def ph_t(at, prev):
    if at is None: return prev + .4
    if isinstance(at, (int, float)): return prev + at
    return T(at) - .05
def height(o):
    if o['type'] in ('scoreboard','tactical','footballfx'): return o['h'],o['w']
    if o['type'] == 'polaroid':
        W, H = SZ[o['img']]; c = o.get('crop') or [0, 0, 1, 1]; ph = o['w'] * (H * c[3]) / (W * c[2]); bw = o['w'] * .045
        return ph + bw + bw * (3.6 if o.get('name') else 1.2), o['w'] + 2 * bw
    if o['type'] == 'halftone':
        W, H = SZ[o['img']]; c = o.get('crop') or [0, 0, 1, 1]; return o['w'] * (H * c[3]) / (W * c[2]), o['w']
    if o['type'] == 'tag': return o['w'] * .52, o['w']
    if o['type'] == 'doc': return o['h'], o['w']
    if o['type'] == 'title':
        n = o['text'].count('\n') + 1; return o['size'] * o.get('lh', 1.05) * n, o['size'] * .78 * max(len(s) for s in o['text'].split('\n'))
    if o['type'] == 'strike': return o['size'] * 1.2, o['size'] * .66 * len(o['text'])
    if o['type'] == 'counter': return o['size'] * (1.5 if o.get('sub') else 1.1), o['size'] * 3
    if o['type'] == 'band': return o['size'] * 1.7, o['size'] * .66 * len(o['text']) + o['size'] * 1.2
    if o['type'] == 'region': return o['size'] * 1.2, o['size'] * .9 * len(o['text'])
    return 0, 0
nid = [0]
def newid(p): nid[0] += 1; return f'{p}{nid[0]}'

def _tr(sc, si):
    if si == 0: return None
    v = sc.get('tr')
    if isinstance(v, str): return dict(type=v, dur=.3 if v in ('flash', 'push', 'glitch') else (.0001 if v == 'cut' else .55))
    if isinstance(v, dict): return v
    if LOOK and sc.get('peak') and not sc.get('_late_peak') and (LOOK.get('overlays') or {}).get('flash'): return dict(type='flash', dur=.3)
    return None
def _slots(sc):
    """Yerleşimi verilmemiş öğelere yuva: görselli kompozisyonlarda yazı yüzü kapatmasın diye üst/alt; tipografide orta."""
    lay = sc['layout']; ks = [i for i in sc['items'] if i['type'] in ('k', 'num') and i.get('slot') is None and i.get('y') is None]
    if lay == 'type' and sc.get('img'):   # görselli tipografi: görsel üst %60'ta, yazı görselin alt kenarında
        if len(ks) >= 2: ks[0]['y'], ks[1]['y'] = .43, .565
        elif ks: ks[0]['y'] = .52
    elif lay == 'type':
        if len(ks) == 2: ks[0]['y'], ks[1]['y'] = .36, .55
        else:
            for i in ks: i['slot'] = 'mid'
    else:
        has_score = any(i['type'] == 'g' and i['kind'] == 'score' for i in sc['items'])
        for n, i in enumerate(ks): i['slot'] = 'low' if has_score else (['top', 'low'][n % 2] if len(ks) <= 2 else 'top')
    for i in sc['items']:
        if i['type'] == 'g' and 'slot' not in i and 'y' not in i: i['slot'] = 'score' if i['kind'] == 'score' and lay != 'type' else ('top' if i['kind'] == 'score' else 'mid')
for si, sc in enumerate(SCENES):
    t_s = sc['t']; t_e = SCENES[si + 1]['t'] if si + 1 < len(SCENES) else END + 1
    CUR[0] = sc['cur']
    kind = sc['kind']
    if kind == 'shot':
        _slots(sc); prev = t_s + .15; byslot = {}
        for it in sc['items']:
            o = {k: v for k, v in it.items() if k not in ('at', 'until') and v is not None}
            t0 = ph_t(it['at'], prev) if it['at'] is not None else t_s + .15; prev = t0; t0 += o.pop('shift', 0)
            o['t0'] = round(max(t_s - .3, t0), 3); o['t1'] = round(min(t_e + .25, END), 3)
            if it.get('until'): c0 = CUR[0]; o['t1'] = round(T(it['until']) - .05, 3); CUR[0] = c0
            o['id'] = newid(o['type']); o['space'] = 'shot'; o['sc'] = si; o['_sc'] = si
            if o['type'] == 'k' and 'style' not in o: o['style'] = (LOOK or {}).get('type_style', 'slam')
            key = (o['type'] in ('k', 'num') and (o.get('slot'), o.get('y'))) or (o['type'] == 'lt' and ('lt',)) or (o['type'] == 'g' and ('g', o.get('slot'), o.get('y'))) or None
            if key in byslot and byslot[key]['t1'] > o['t0']: byslot[key]['t1'] = o['t0']   # aynı yuvadaki önceki öğe yerini bırakır
            byslot[key] = o; OBJ.append(o)
        for o in [o for o in OBJ if o.get('_sc') == si and o['type'] == 'g' and o['kind'] in ('table', 'icons', 'pact', 'ekg', 'icd', 'cpr', 'ruling')]:   # v1.4: satırlar sırayla, söylendiği an
            rows_ = o.get('rows') if o['kind'] == 'table' else (o.get('cues') if o['kind'] in ('pact', 'ekg', 'icd', 'cpr', 'ruling') else o.get('items'))
            if not rows_: continue
            avail = o['t1'] - o['t0'] - .5; step = min(.55, max(.22, avail / max(1, len(rows_)))); rt = []; last = o['t0'] + .1 - step
            for r_ in rows_:   # satır, yılı/adı söylendiği an gelir; söylenmiyorsa eşit aralıkla
                keys_ = [norm(str(x)) for x in (r_ if isinstance(r_, (list, tuple)) else [r_])[:2] if x is not None]
                hit = next((w['s'] for w in A if o['t0'] - .3 <= w['s'] <= o['t1'] - .3 and w['s'] > last + .05 and norm(w['w']) in keys_), None)
                last = hit if hit is not None else last + step; rt.append(round(max(o['t0'] + .05, last), 3))
            o['rowT'] = rt
            if rt[-1] > o['t1'] - .4: CHECKS.append(f"{o['kind']} ({o['t0']:.1f} sn): {len(rows_)} satır {o['t1'] - o['t0']:.1f} sn'ye sığmıyor — satır sayısını azalt, anlatımı uzat ya da sonraki öğeyi başka yuvaya al")
            if o['kind'] == 'table' and len(rows_) > 5: DIRLOG.append(f"  tablo {len(rows_)} satır: mobilde 5 satır görünür, kayarak ilerler")
        img, img2 = sc.get('img'), sc.get('img2')
        pk = None   # zirve anı: skor değişimi / kupa öğesinin zamanı (flaş, parçacık ve kalabalık sesi buna göre)
        if sc.get('peak'):
            ev_ = [o for o in OBJ if o.get('_sc') == si and o['type'] == 'g' and (o['kind'] == 'trophy' or (o['kind'] == 'score' and o.get('prev') and o.get('prev') != o.get('score')))]
            pk = round(ev_[0]['t0'] + (.45 if ev_[0]['kind'] == 'score' else .3), 3) if ev_ else round(t_s, 3)
            if pk - t_s > .5: sc['_late_peak'] = True
        if sc.get('climax') and pk is None: pk = round(t_s + .35, 3)
        e = dict(t=round(t_s, 3), s='shot', i=si, pk=pk, t1=round(min(t_e, END), 3), layout=sc['layout'], img=img, img2=img2,
                 f1=sc.get('focus') or (META.get(img, {}).get('focus') if img else None), f2=sc.get('focus2') or (META.get(img2, {}).get('focus') if img2 else None),
                 move=sc.get('move'), kb=sc.get('kb'), color=sc.get('color'), bg=sc.get('bg'), colors=sc.get('colors'), labels=sc.get('labels'),
                 grade=sc.get('grade'), fx=sc.get('fx'), reveal=sc.get('reveal'), peak=bool(sc.get('peak')), cam=[], segs=sc.get('segs'), climax=bool(sc.get('climax')) or None, key=bool(sc.get('key')) or None, vs=sc.get('vs'), calm=bool(sc.get('calm')) or None, card=sc.get('card'))
        e['tr'] = _tr(sc, si)
        SPC.append({k: v for k, v in e.items() if v is not None})
        if sc.get('year') is not None: TLK.append(dict(t=round(t_s + .4, 3), v=sc['year'], dur=1.2))
        for g in sc.get('glitch') or []:
            g0 = T(g[0]) - .05 if isinstance(g[0], str) else g[0]; GL.append([round(g0, 3), round(g0 + g[1], 3), g[2]])
        if sc.get('boom'): BOOMS.append(round(t_s + .3, 3))
        continue
    ox = 0 if kind == 'map' else 40000 * (si + 1)
    prev = t_s + .25; ev = []  # odak olayları
    side = -1; cy = 0; last_big = None; nb = 0; R_ = (si * 37) % 11
    L = dict(cx=0, side=-1, big=None, nb=0, col_y=None, cy=0, k=len(OBJ))
    for it in sc['items']:
        o = {k: v for k, v in it.items() if k not in ('at',)}
        if o['type'] == 'thread':
            o['t0'] = ph_t(it['at'], prev) if it['at'] is not None else None; OBJ.append(o); o['_sc'] = si; continue
        t0 = ph_t(it['at'], prev); prev = t0; t0 += o.pop('shift', 0); o['t0'] = round(t0, 3)
        o.setdefault('id', newid(o['type'][:2])); o['_sc'] = si
        if kind == 'map':
            OBJ.append(o); continue
        h, w = height(o)
        if YATAY:
            yerlestir_yatay(o, kind, h, w, L); OBJ.append(o); ev.append(o); continue
        if o['type'] in ('band',) and last_big is not None and 'x' not in o:
            px, py, ph_, pw = last_big['x'], last_big['y'], last_big['_h'], last_big['_w']
            o['x'] = px + (-1 if last_big.get('_side', 1) > 0 else 1) * min(250, pw * .25); o['y'] = py + ph_ / 2 + (o['size'] * .8 if last_big['type'] in ('tag', 'doc') else -40) + nb * (o['size'] * 1.9); nb += 1
            o['x'] = min(max(o['x'], px - pw / 2 + w / 2 - 60), px + pw / 2 - w / 2 + 60)
            o['rot'] = o.get('rot', [-.04, .03, -.02, .05][nb % 4]); cy = max(cy, o['y'] + o['size'] * 1.2 + 100)
            o['_h'], o['_w'] = h, w; o['_parent'] = last_big['id']
        else:
            if 'x' not in o:
                if kind == 'board' and o['type'] in ('polaroid', 'tag', 'doc'): o['x'] = side * (230 if o['type'] != 'doc' else 120); o['_side'] = side; side = -side
                else: o['x'] = 0
            if 'y' not in o:
                o['y'] = cy + h / 2
                if o['type'] in ('title', 'strike'): o['_cy'] = o['y']; o['y'] = cy + o['size'] * .74
            elif o['type'] in ('title', 'strike'): o['_cy'] = o['y'] + h / 2 - o['size'] * .74
            cy = max(cy, o.get('_cy', o['y']) + h / 2 + (150 if kind == 'board' else 110)); nb = 0
            if 'rot' not in o and kind == 'board' and o['type'] in ('polaroid', 'tag', 'doc'): o['rot'] = [-.035, .03, -.02, .045, -.05, .02][(R_ + len(OBJ)) % 6]
            o['_h'], o['_w'] = h, w
            if o['type'] in ('polaroid', 'tag', 'doc', 'halftone', 'counter'): last_big = o
        OBJ.append(o)
        ev.append(o)
    if YATAY and kind == 'dark':  # görsel yanındaki yazı sütununu görselin ortasına hizala
        for b in [q for q in OBJ if q.get('_sc') == si and q['id'] in {c.get('_colof') for c in OBJ if c.get('_sc') == si}]:
            col = [c for c in OBJ if c.get('_colof') == b['id']]; top = min(c.get('_cy', c['y']) - c['_h'] / 2 for c in col); bot = max(c.get('_cy', c['y']) + c['_h'] / 2 for c in col)
            dy = b['y'] - (top + bot) / 2
            for c in col:
                c['y'] += dy
                if '_cy' in c: c['_cy'] += dy
    # yerel -> dünya
    for o in OBJ:
        if o.get('_sc') == si and 'x' in o and kind != 'map': o['x'] += ox
        if o.get('_sc') == si: o['space'] = kind; o['_t1'] = t_e + .6
    for o in [o for o in OBJ if o.get('_sc') == si and o['type'] == 'thread']:
        def ref(r):
            mine = [x for x in OBJ if x.get('_sc') == si and x['type'] != 'thread']
            m = re.fullmatch(r'(tag|doc)(\d)', r)
            if m: return [x for x in mine if x['type'] == m.group(1)][int(m.group(2)) - 1]
            return next(x for x in mine if x.get('img') == r)
        a, b = ref(o['a']), ref(o['b'])
        o['from'], o['to'] = a['id'], b['id']; o['id'] = newid('th')
        if o['t0'] is None: o['t0'] = round(max(a['t0'], b['t0']) + .45, 3)
    # kamera
    def fit(objs, cap=.82):
        x0 = min(o['x'] - o['_w'] / 2 for o in objs); x1 = max(o['x'] + o['_w'] / 2 for o in objs)
        y0 = min(o.get('_cy', o['y']) - o['_h'] / 2 for o in objs); y1 = max(o.get('_cy', o['y']) + o['_h'] / 2 for o in objs)
        z = min(cap, .84 * FW / (x1 - x0 + 60), (.70 if YATAY else .68) * FH / (y1 - y0 + 60))
        return (x0 + x1) / 2, (y0 + y1) / 2 + 30 / z, z
    cam = []
    CUR[0] = sc['cur']
    if kind == 'map':
        for k in sc['cam']:
            tt = k[0] if isinstance(k[0], (int, float)) else T(k[0]); tt = t_s + tt if isinstance(k[0], (int, float)) else tt
            x, y = proj(*PL[k[1]]) if isinstance(k[1], str) else proj(*k[1]); cam.append([round(tt, 3), round(x + (k[3] if len(k) > 3 else 300 / k[2]), 1), round(y + (k[4] if len(k) > 4 else 0), 1), k[2]])
        BEAT.append(dict(t=round(t_s + .3, 3), hero=None, mapDim=.05))
    else:
        groups = []
        for o in ev:
            join = o.get('j', o['type'] in ('band',) or (kind == 'dark' and o['type'] in ('title', 'strike', 'counter') and groups and o['t0'] - groups[-1][-1]['t0'] < 9))
            if o.get('j') == 0: join = False
            if join and groups: groups[-1].append(o)
            else: groups.append([o])
        keys = []
        for gi, g in enumerate(groups):
            nxt = groups[gi + 1][0]['t0'] if gi + 1 < len(groups) else t_e
            # grup içindeki her yeni öğe kamerayı birleşik kutuya kaydırır
            for k, o in enumerate(g):
                x, y, z = fit(g[:k + 1], cap=g[0].get('zcap', .8))
                ta = o['t0'] + (.15 if k else 0.1)
                if gi == 0 and k == 0 and o['t0'] > t_s - .3: keys.append([round(t_s - .45, 3), x, y + 40 / z, z * .9])
                if k and o['t0'] - .7 > keys[-1][0] + .3: px_, py_, pz_ = keys[-1][1:]; keys.append([round(o['t0'] - .7, 3), px_, py_ + 12 / pz_, pz_ * 1.01])
                keys.append([round(ta, 3), x, y, z])
                hero = [q['id'] for q in g[:k + 1]] + [th['id'] for th in OBJ if th.get('_sc') == si and th['type'] == 'thread' and th['to'] in [q['id'] for q in g[:k + 1]]]
                hero += [p['id'] for p in OBJ if p.get('_sc') == si and p['type'] == 'region']
                BEAT.append(dict(t=round(o['t0'], 3), hero=hero, mapDim=.25 if kind == 'board' else .15))
            x, y, z = keys[-1][1:]
            gap = nxt - keys[-1][0]
            if gi + 1 < len(groups):
                if gap > 1.0: keys.append([round(nxt - min(1.1, gap * .45), 3), x, y + 18 / z, z * 1.02])
            else:
                if gap > 4.5 and kind == 'board' and len(ev) > 1:
                    keys.append([round(keys[-1][0] + 1.6, 3), x, y + 15 / z, z * 1.015])
                    X, Y, Z = fit(ev, cap=.6); keys.append([round(t_e + .4, 3), X, Y, max(Z, .2)])
                    BEAT.append(dict(t=round(keys[-2][0] + .3, 3), hero=None, mapDim=.1))
                else: keys.append([round(t_e + .4, 3), x, y + 50 / z, z * (1+PROFILE["camera_drift"])])
        # sıralı ve tekil zaman
        keys.sort(key=lambda k: k[0]); kk = []
        for k in keys:
            if kk and k[0] - kk[-1][0] < .12: kk[-1] = k
            else: kk.append(k)
        cam = [[k[0], round(k[1], 1), round(k[2], 1), round(k[3], 4)] for k in kk]
    SPC.append(dict(t=round(t_s, 3), s=kind, cam=[dict(t=k[0], x=k[1], y=k[2], z=k[3]) for k in cam], **({'tr': _tr(sc, si)} if _tr(sc, si) else {})))
    if sc['year'] is not None: TLK.append(dict(t=round(t_s + .4, 3), v=sc['year'], dur=1.2))
    CUR[0] = sc['cur']
    for g in sc['glitch']:
        g0 = T(g[0]) - .05 if isinstance(g[0], str) else g[0]; GL.append([round(g0, 3), round(g0 + g[1], 3), g[2]])
    if sc['boom']: BOOMS.append(round(t_s + .3, 3))

# ---------- JS ----------
def js_obj(o):
    q = {}
    ty = o['type']
    for k, v in o.items():
        if k.startswith('_') or v is None or k in ('a', 'b', 'j', 'zcap', 'focus'): continue
        if k == 'fc': k = 'focus'
        q[k] = v
    if ty == 'polaroid':
        if o.get('name'): q['nameT'] = round(o['t0'] + o.get('nameDelay', .45), 3)
    if ty == 'doc':
        c0 = CUR[0]; st_ = round(T(o['stamp']['t']) - .05, 3) if o.get('stamp') and isinstance(o['stamp']['t'], str) else None
        c1 = CUR[0]; CUR[0] = c0
        q['keyT'] = round(T(o['keyAt']) - .05 if isinstance(o.get('keyAt'), str) else o['t0'] + (o.get('keyAt') or .35), 3)
        q.setdefault('keyDur', round(min(1.3, .06 * len(o['key'])), 2)); q.setdefault('keySize', 70 if len(o['key']) < 16 else 58)
        q.setdefault('circleT', round(q['keyT'] + q['keyDur'] + .25, 3)); q.setdefault('rowsBefore', 3); q.setdefault('rowsAfter', 5); q.setdefault('seed', len(OBJ) % 40 + 1)
        q.pop('keyAt', None); CUR[0] = max(CUR[0], c1)
        if o.get('stamp'): s = dict(o['stamp']); s['t'] = st_ if st_ is not None else round(q['keyT'] + s['t'], 3); q['stamp'] = s
    if ty == 'strike': q['tStrike'] = round(T(o['strikeAt']) if isinstance(o['strikeAt'], str) else o['t0'] + o['strikeAt'], 3); q.pop('strikeAt')
    if ty == 'counter': q['from'] = q.pop('frm'); q['fmt'] = '__JS__' + o['fmt']; q.setdefault('dur', 1.2); q.setdefault('solid', '#f1efe8'); q.setdefault('glow', 'rgba(0,0,0,.6)')
    if o.get('crossT_at'): q['crossT'] = round(T(o['crossT_at']) - .05, 3); q.pop('crossT_at')
    if ty == 'glowdot': lo, la = PL[o['ll']] if isinstance(o['ll'], str) else o['ll']; q.pop('ll'); q['lon'], q['lat'] = lo, la; q.setdefault('size', 68)
    if ty == 'route': q['pts'] = [list(PL[p]) if isinstance(p, str) else p for p in o['pts']]; q['t1'] = round(o['t0'] + o.get('dur', 1.2), 3); q.pop('dur'); q['hide'] = round(o['_t1'], 3)
    if ty == 'title' and o.get('lineAt'): q['lineT'] = [round(T(x) - .05 if isinstance(x, str) else o['t0'] + x, 3) for x in o['lineAt']]; q.pop('lineAt')
    if ty in ('polaroid', 'tag', 'doc', 'band', 'title', 'strike', 'counter', 'halftone', 'glowdot', 'region', 'thread', 'scoreboard', 'tactical', 'footballfx') and '_t1' in o:
        if 't1' not in q: q['t1'] = round(o['_t1'], 3)
    if ty == 'thread': q.setdefault('dur', .7); q.setdefault('sag', .11)
    for k in ('x', 'y', 'rot'):
        if k in q: q[k] = round(q[k], 3 if k == 'rot' else 1)
    s = json.dumps(q, ensure_ascii=False)
    return re.sub(r'"__JS__(.*?)"(?=[,}])', lambda m: m.group(1).replace('\\"', '"'), s)
# lineAt/keyAt/strikeAt zamanları için imleç: nesne sırasıyla (sahne imlecinden) yeniden ara
out = []
for si, sc in enumerate(SCENES):
    CUR[0] = sc['cur']
    for o in [o for o in OBJ if o.get('_sc') == si]: out.append(js_obj(o))
imgs = sorted(SZ.keys())
CAPTIONS = [dict(w=x['w'],s=x['s'],e=x['e']) for x in A]
# ---------- v1.2 altyazı: anlamlı kısa parçalar, en fazla 2 satır, vurgulu isim/sayılar ----------
def caption_chunks(words, maxw=3, maxc=20):
    HL = {norm(x) for x in globals().get('HIGHLIGHT', [])}; STOP = {'i', 'a', 'the', 'but', 'and', 'then', 'so', 'in', 'on', 'it', 'he', 'she', 'they', 'we', 'you'}
    chunks, cur = [], []
    for i, w in enumerate(words):
        txt = w['w']; prevw = words[i - 1]['w'] if i else '.'
        sent_start = bool(re.search(r'[.!?…]["”]?$', prevw))
        core = re.sub(r'[^\w\-’\']', '', txt)
        h = bool(re.search(r'\d', txt)) or norm(txt) in HL or (core[:1].isupper() and not sent_start and norm(txt) not in STOP and len(core) > 1)
        if cur and (len(cur) >= maxw or (w['s'] - cur[-1]['e']) > .45): chunks.append(cur); cur = []
        cur.append(dict(w=txt, s=round(w['s'], 3), e=round(w['e'], 3), h=h))
        if re.search(r'[.!?…;:]["”]?$', txt) or (re.search(r',$', txt) and len(cur) >= 2): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    out = []
    for c in chunks:
        lines, L_ = [], []
        for w in c:
            if L_ and len(' '.join(x['w'] for x in L_ + [w])) > maxc: lines.append(L_); L_ = []
            L_.append(w)
        if L_: lines.append(L_)
        while len(lines) > 2: out.append(dict(s=lines[0][0]['s'], e=lines[1][-1]['e'], lines=lines[:2])); lines = lines[2:]
        out.append(dict(s=lines[0][0]['s'], e=lines[-1][-1]['e'], lines=lines))
    return out
CAPS = caption_chunks(A, ((LOOK or {}).get('captions') or {}).get('words', PROFILE.get('caption_words', 3))) if LOOK else None
if CAPS:
    _ST = {'the', 'a', 'an', 'and', 'of', 'to', 'in', 'on', 'is', 'are', 'was', 'were', 'it', 'he', 'she', 'they', 'his', 'her', 'their', 'at', 'for', 'by', 'with'}
    _Ks = [(o['t0'], o['t1'], {norm(w) for w in re.findall(r"[\w'’]+", re.sub(r'[*]', '', o.get('text', ''))) if norm(w)}) for o in OBJ if o.get('type') == 'k']
    nh = 0
    for c in CAPS:
        ws = {norm(w['w']) for L in c['lines'] for w in L} - _ST
        if ws and any(k0 - .1 <= c['s'] <= k1 and len(ws & kw) / len(ws) >= .6 for k0, k1, kw in _Ks): c['hide'] = True; nh += 1
    if nh: print(f'altyazı: {nh} parça gizlendi (aynı sözler ekranda büyük başlık olarak var)')
ENDC = dict(CLOSE, t1=round(END, 3), slogan=SLOGAN) if LOOK else None
if LOOK:
    import shutil as _sh
    _logo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'brand', 'logo.png')
    if os.path.exists(_logo): _sh.copy(_logo, os.path.join(D, '_logo.png'))
BEAT.sort(key=lambda b: b['t'])
TL = dict(show=bool(globals().get('TL_SHOW', LOOK is None)), t0=.6, t1=round(END - 1, 2), years=globals().get('TL_YEARS', [1950, 2026]), every=globals().get('TL_EVERY', 5 if YATAY else 10), tick=1, **({'bottom': 78} if YATAY else {}), keys=[dict(t=0, v=globals().get('TL_START', 1950))] + TLK)
IMGP = '../' + os.path.basename(R) + '/' if YATAY and not os.environ.get('YATAY_HERE') else ''
js = f"""// {globals().get("BASLIK", "Sinematik dosya")} ({END:.1f} sn, 9:16).
// build/derle.py + build/storyboard.py ile üretildi; elle düzenleme yerine storyboard'u değiştirip yeniden derle.
const FORMAT = {{ w: {FW}, h: {FH}, fps: 30, dur: {NF} / 30 }};
const WORLD = {{ lon0: 20, lat0: 46, k: 600, latc: 30 }};
const IMAGES = {{}}; for (const k of {json.dumps(imgs)}) IMAGES[k] = `{IMGP}img/${{k}}.jpg`;
const SPACES = {json.dumps(SPC, ensure_ascii=False)};
const CAMERA = SPACES[0].cam;
const OBJECTS = [
{(','+chr(10)).join(out)}
];
const BEATS = {json.dumps(BEAT, ensure_ascii=False)};
const GLITCH = {json.dumps(GL)};
const TIMELINE = {json.dumps(TL)};
const CAPTIONS = {json.dumps(CAPTIONS, ensure_ascii=False)};
const PROFILE = {json.dumps(PROFILE)};
{'' if not LOOK else f'''const LOOK = {json.dumps(LOOK, ensure_ascii=False)};
const CAPS = {json.dumps(CAPS, ensure_ascii=False)};
const ENDCARD = {json.dumps(ENDC)};
const BRAND = {{ logo: "{IMGP}build/_logo.png" }};'''}
const GRAIN = {os.environ.get("GRAIN", ".11")};
"""
OUT = R + '-yatay' if YATAY and not os.environ.get('YATAY_HERE') else R; os.makedirs(f'{OUT}/build', exist_ok=True); open(f'{OUT}/sahne.js', 'w').write(js)
json.dump(dict(s=[s['t'] for s in SPC], g=GL, b=BOOMS, kinds=[s['s'] for s in SPC], layouts=[s.get('layout', s['s']) for s in SPC], imgs=[[s.get('img'), s.get('img2')] for s in SPC], tr=[(s.get('tr') or {}).get('type') for s in SPC], peaks=[s.get('pk', s['t']) for s in SPC if s.get('peak')], series=PROFILE.get('series'), look=bool(LOOK), endcard=ENDC, caps=len(CAPS or []), checks=list(dict.fromkeys(CHECKS)) if LOOK else [], climax=[s['t'] for s in SPC if s.get('climax')], key=[s['t'] for s in SPC if s.get('key')], spot=sum(1 for s in SPC if s.get('layout') == 'spotlight'), segs=[len(s.get('segs') or []) for s in SPC], text_only=sum(1 for s in SPC if s.get('layout') == 'type' and not s.get('img')), o=[json.loads(re.sub(r'"fmt": [^,}]*', '"fmt": 0', js_o)) for js_o in out], end=END), open(f'{OUT}/build/events.json', 'w'), ensure_ascii=False)
print('sahne', len(SPC), 'nesne', len(OBJ), 'kare', NF, 'süre', round(END, 2))
