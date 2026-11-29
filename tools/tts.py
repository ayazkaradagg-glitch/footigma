"""FOOTIGMA ElevenLabs seslendirme (İngilizce, Eleven v4; ses etiketleri [dramatic], [curious]... desteklenir).

Kullanım: python3 tools/tts.py <tts.txt> <çıktı.mp3>
Ses: klasörde voice.txt varsa o kimlik, yoksa ELEVENLABS_VOICE_ID (ortam değişkeni ya da .env). Varsayılan ses YOK.
Model: ELEVENLABS_MODEL_ID (varsayılan eleven_v4).
Anahtar: ELEVENLABS_API_KEY ortam değişkeni ya da depo kökündeki .env (git'e girmez).
"""
import json, os, sys, urllib.error, urllib.request

def env(name, default=""):
    if os.environ.get(name): return os.environ[name]
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")
    if os.path.exists(f):
        for line in open(f):
            k, sep, v = line.strip().partition("=")
            if sep and k == name and v.strip(): return v.strip().strip('"').strip("'")
    return default


VOICE = env("ELEVENLABS_VOICE_ID")
MODEL = env("ELEVENLABS_MODEL_ID", "eleven_v4")


def key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    env = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")
    if not k and os.path.exists(env):
        for line in open(env):
            if line.startswith("ELEVENLABS_API_KEY="):
                k = line.split("=", 1)[1].strip()
    if not k:
        sys.exit("ELEVENLABS_API_KEY yok: ortam değişkeni olarak ekle ya da .env dosyasına yaz.")
    return k


def main(src, out):
    text = open(src).read().strip()
    vf = os.path.join(os.path.dirname(os.path.abspath(src)), "voice.txt")
    voice = open(vf).read().strip() if os.path.exists(vf) else VOICE
    if not voice:
        sys.exit("ELEVENLABS_VOICE_ID yok: İngilizce bir ElevenLabs ses kimliğini .env dosyasına ya da ortam değişkenine ekle.")
    body = json.dumps({"text": text, "model_id": MODEL}).encode()
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128"
    req = urllib.request.Request(url, data=body, headers={"xi-api-key": key(), "Content-Type": "application/json"})
    try:
        data = urllib.request.urlopen(req, timeout=600).read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs hata {e.code}: {e.read()[:400]}")
    open(out, "wb").write(data)
    print(f"{out}: {len(data) // 1024} KB, {len(text)} karakter")


if __name__ == "__main__":
    main(*sys.argv[1:3])
