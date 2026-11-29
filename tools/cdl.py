"""Wikimedia Commons görsel indirici (lisans bilgisiyle). Görsel adımında Yandex'ten ÖNCE çalıştırılır.

  python3 tools/cdl.py <çıktı-klasörü> jobs.json [sorgu başına adet=6]
  jobs.json: [["anahtar", "arama sorgusu"], ...]   (tools/ydl.py ile aynı biçim)

Her dosya <anahtar>_c<i>.jpg olarak kaydedilir; <çıktı>/_index.json içine kaynak sayfası, lisans, yazar yazılır.
Commons 429 (çok istek) verirse bekleyip bir kez dener, yine olmazsa o sorguyu atlar: o zaman Yandex'e geç.
"""
import io, json, os, sys, time, urllib.parse, urllib.request, re
from PIL import Image
UA = {"User-Agent": "FootigmaBot/1.0 (football documentary research; contact via GitHub repo owner)"}
API = "https://commons.wikimedia.org/w/api.php?"


def get(url, tries=2):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and k + 1 < tries: time.sleep(20); continue
            raise


def clean(h): return re.sub(r"<[^>]+>", "", h or "").strip()


def search(q, n):
    p = dict(action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=n * 2,
             prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1600, format="json")
    pages = json.loads(get(API + urllib.parse.urlencode(p))).get("query", {}).get("pages", {})
    return sorted(pages.values(), key=lambda x: x.get("index", 0))


out, jobs = sys.argv[1], json.load(open(sys.argv[2])); per = int(sys.argv[3]) if len(sys.argv) > 3 else 6
os.makedirs(out, exist_ok=True); mp = os.path.join(out, "_index.json")
idx = json.load(open(mp)) if os.path.exists(mp) else {}
for key, q in jobs:
    try: pages = search(q, per)
    except Exception as e: print("ERR", q, e); continue
    got = 0
    for pg in pages:
        if got >= per: break
        ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = clean(md.get("LicenseShortName", {}).get("value"))
        if min(ii.get("width", 0), ii.get("height", 0)) < 500 or not lic: continue
        try:
            im = Image.open(io.BytesIO(get(ii.get("thumburl") or ii["url"]))); im.load()
        except Exception: continue
        fn = f"{key}_c{got}.jpg"; im.convert("RGB").save(os.path.join(out, fn), quality=92)
        idx[fn] = dict(q=q, source="commons", page=ii.get("descriptionurl"), license=lic,
                       artist=clean(md.get("Artist", {}).get("value"))[:120], size=im.size)
        got += 1; print("OK", fn, lic, flush=True)
        time.sleep(1)
    if not got: print("YOK", q, "→ Yandex ile ara")
    time.sleep(2)
json.dump(idx, open(mp, "w"), ensure_ascii=False, indent=1)
