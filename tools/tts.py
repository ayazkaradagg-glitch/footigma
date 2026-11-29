"""FOOTIGMA ElevenLabs seslendirme (İngilizce; ses etiketleri [dramatic], [curious]... desteklenir).

Kullanım: python3 tools/tts.py <tts.txt> <çıktı.mp3>
Ses: tools/voice_selector.py (voice.txt -> profil anlatıcısı -> ELEVENLABS_VOICE_ID). Ayarlar brand/voices.json.
Telaffuz: brand/pronunciations.json "map" eşlemesi yalnızca API'ye giden metne uygulanır (altyazı değişmez).
Model: ELEVENLABS_MODEL_ID (varsayılan eleven_v4). Çıkış mp3_44100_128 (Starter planla uyumlu).
Anahtar: ELEVENLABS_API_KEY ortam değişkeni ya da depo kökündeki .env (git'e girmez).
"""
import json, os, re, sys, urllib.error, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import get
from voice_selector import select

MODEL = get("ELEVENLABS_MODEL_ID", "eleven_v4")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def key():
    k = get("ELEVENLABS_API_KEY")
    if not k: sys.exit("ELEVENLABS_API_KEY yok: ortam değişkeni olarak ekle ya da .env dosyasına yaz.")
    return k


def pronounce(text):
    p = os.path.join(ROOT, 'brand', 'pronunciations.json')
    m = json.load(open(p)).get('map', {}) if os.path.exists(p) else {}
    for a, b in m.items(): text = re.sub(r'(?<![\w])' + re.escape(a) + r'(?![\w])', b, text)
    return text


def main(src, out):
    text = pronounce(open(src).read().strip())
    d = os.environ.get('FOOTIGMA_VIDEO_DIR') or os.path.dirname(os.path.abspath(src))
    v = select(d)
    if not v['voice']: sys.exit("Ses kimliği yok: ELEVENLABS_VOICE_ID (ya da profil anlatıcısının değişkeni) tanımlanmalı.")
    body = {"text": text, "model_id": MODEL}
    if v['settings'] and os.environ.get('FOOTIGMA_NO_VOICE_SETTINGS') != '1': body['voice_settings'] = v['settings']
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{v['voice']}?output_format=mp3_44100_128"
    def call(b):
        req = urllib.request.Request(url, data=json.dumps(b).encode(), headers={"xi-api-key": key(), "Content-Type": "application/json"})
        return urllib.request.urlopen(req, timeout=600).read()
    try:
        data = call(body)
    except urllib.error.HTTPError as e:
        msg = e.read()[:400]
        if e.code in (400, 422) and 'voice_settings' in body:  # bazı modeller bazı ayarları reddedebilir: ayarsız bir kez dene
            print(f"ElevenLabs {e.code} (ses ayarları reddedildi?): {msg!r}; ayarsız deneniyor", file=sys.stderr)
            body.pop('voice_settings')
            try: data = call(body)
            except urllib.error.HTTPError as e2: sys.exit(f"ElevenLabs hata {e2.code}: {e2.read()[:400]!r}")
        else:
            sys.exit(f"ElevenLabs hata {e.code}: {msg!r}")
    open(out, "wb").write(data)
    print(f"{out}: {len(data) // 1024} KB, {len(text)} karakter, anlatıcı {v['narrator']} ({v['source']}), seri {v['series']}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
