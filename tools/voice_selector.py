"""Profile göre ElevenLabs sesi ve ses ayarları.
Sıra: klasörde voice.txt -> profil anlatıcısının ortam değişkeni (ELEVENLABS_VOICE_MYSTERY vb.) -> ELEVENLABS_VOICE_ID.
Dört anlatıcı: brand/voices.json (mystery, commentator, storyteller, chronicler)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from director import ROOT, profile
from config import get


def select(d):
    p = profile(d); voices = json.load(open(os.path.join(ROOT, 'brand', 'voices.json')))
    narr = voices.get(p.get('voice'), {}); settings = narr.get('settings')
    vf = os.path.join(d, 'voice.txt')
    if os.path.exists(vf): vid, src = open(vf).read().strip(), 'voice.txt'
    elif narr and get(narr['env']): vid, src = get(narr['env']), narr['env']
    else: vid, src = get('ELEVENLABS_VOICE_ID'), 'ELEVENLABS_VOICE_ID'
    return dict(voice=vid, source=src, narrator=p.get('voice'), settings=settings, series=p['series'])


if __name__ == '__main__':
    r = select(sys.argv[1]); r['voice'] = (r['voice'][:4] + '…') if r['voice'] else None; print(json.dumps(r, indent=2))
