"""Wikimedia Commons görsel indirici (lisans bilgisiyle). Görsel adımında Yandex'ten ÖNCE çalıştırılır.

  python3 tools/cdl.py <çıktı-klasörü> jobs.json [sorgu başına adet=6]
  jobs.json: [["anahtar", "arama sorgusu"], ...]   (tools/ydl.py ile aynı biçim)

Her dosya <anahtar>_c<i>.jpg olarak kaydedilir; <çıktı>/_index.json içine kaynak sayfası, lisans, yazar yazılır.
İlk 429 ya da bağlantı hatasında "COMMONS ERİŞİLEMİYOR → Yandex" yazıp hemen çıkar (çıkış kodu 3);
her istekte 15 sn zaman aşımı, toplam 120 sn'yi geçerse durur. _index.json her görselden sonra yazılır.
Çağrı: timeout 150 python3 tools/cdl.py ...
v1.4: klasörde zaten olan bir fotoğrafın aynısı/çok benzeri (dHash farkı <= 6) kaydedilmez ("KOPYA" yazar);
aynı kişi için farklı arşiv fotoğrafları aramak üzere sorguları çeşitlendir (yıl, maç, yer, "portrait", "bench", "training").
"""
import io, json, os, sys, time, urllib.parse, urllib.request, re
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imgmeta
UA = {"User-Agent": "FootigmaBot/1.0 (football documentary research; contact via GitHub repo owner)"}
API = "https://commons.wikimedia.org/w/api.php?"


T0, LIMIT = time.time(), 120


def save():
    json.dump(idx, open(mp, "w"), ensure_ascii=False, indent=1)


def fail(why):
    save(); print(f"COMMONS ERİŞİLEMİYOR → Yandex ({why})", flush=True); sys.exit(3)


def get(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15).read()
    except urllib.error.HTTPError as e:
        if e.code == 429: fail("429 Too Many Requests")
        raise
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
        fail(f"bağlantı hatası: {e}")


def clean(h): return re.sub(r"<[^>]+>", "", h or "").strip()


def search(q, n):
    p = dict(action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=n * 2,
             prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1600, format="json")
    pages = json.loads(get(API + urllib.parse.urlencode(p))).get("query", {}).get("pages", {})
    return sorted(pages.values(), key=lambda x: x.get("index", 0))


out, jobs = sys.argv[1], json.load(open(sys.argv[2])); per = int(sys.argv[3]) if len(sys.argv) > 3 else 6
os.makedirs(out, exist_ok=True); mp = os.path.join(out, "_index.json")
idx = json.load(open(mp)) if os.path.exists(mp) else {}
HS = {}
for f_ in os.listdir(out):
    if f_.lower().endswith(('.jpg', '.jpeg', '.png')):
        try: HS[f_] = imgmeta.dhash(imgmeta.gray(Image.open(os.path.join(out, f_))))
        except Exception: pass
def dup(im):
    h = imgmeta.dhash(imgmeta.gray(im)); m = next((k for k, v in HS.items() if imgmeta.hamming(h, v) <= 6), None); return h, m
for n, (key, q) in enumerate(jobs, 1):
    if time.time() - T0 > LIMIT:
        save(); print(f"SÜRE DOLDU ({LIMIT} sn): kalan sorgular Yandex'e", flush=True); sys.exit(3)
    print(f"[{n}/{len(jobs)}] {key}: {q} ({time.time() - T0:.0f} sn)", flush=True)
    try: pages = search(q, per)
    except SystemExit: raise
    except Exception as e: print("ERR", q, e, flush=True); continue
    got = 0
    for pg in pages:
        if got >= per: break
        ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = clean(md.get("LicenseShortName", {}).get("value"))
        if min(ii.get("width", 0), ii.get("height", 0)) < 500 or not lic: continue
        try:
            im = Image.open(io.BytesIO(get(ii.get("thumburl") or ii["url"]))); im.load()
        except SystemExit: raise
        except Exception: continue
        h_, m_ = dup(im)
        if m_: print("KOPYA", key, "=", m_, "(atlandı)", flush=True); continue
        fn = f"{key}_c{got}.jpg"; im.convert("RGB").save(os.path.join(out, fn), quality=92); HS[fn] = h_
        idx[fn] = dict(q=q, source="commons", page=ii.get("descriptionurl"), license=lic,
                       artist=clean(md.get("Artist", {}).get("value"))[:120], size=im.size)
        got += 1; save(); print("OK", fn, lic, flush=True)
        time.sleep(1)
    if not got: print("YOK", q, "→ Yandex ile ara", flush=True)
    time.sleep(2)
save()
