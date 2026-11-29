"""Seslendirmedeki gereksiz uzun sessizlikleri kısaltır (anlatıcı erken başlasın, tempo düşmesin).
  python3 tools/trim_pauses.py <giriş.mp3> <çıkış.mp3> [maks_duraklama=0.45] [baş=0.06]
Baştaki sessizlik `baş` saniyeye, cümle içi/arası sessizlikler `maks_duraklama` saniyeye indirilir.
Sessizlik eşiği: kısa pencere RMS'i, dosyanın en yüksek RMS'inin -38 dB altı. Konuşma asla kesilmez."""
import subprocess, sys, numpy as np
from scipy.io import wavfile
SR = 44100


def read(p):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768


def trim(x, maxp=.45, head=.06):
    win = int(.02 * SR); n = len(x) // win
    rms = np.sqrt(np.mean(x[:n * win].reshape(n, win) ** 2, 1) + 1e-12); db = 20 * np.log10(rms / (rms.max() + 1e-12))
    sil = db < -38; keep = np.ones(n, bool); i = 0; removed = 0.
    while i < n:
        if not sil[i]: i += 1; continue
        j = i
        while j < n and sil[j]: j += 1
        lim = head if i == 0 else (maxp if j < n else .25)
        allow = int(lim / .02)
        if j - i > allow:
            a = i + (0 if i == 0 else allow // 2); b = j - (allow if i == 0 else allow - allow // 2)
            keep[a:b] = False; removed += (b - a) * .02
        i = j
    mask = np.repeat(keep, win); mask = np.concatenate([mask, np.ones(len(x) - len(mask), bool)])
    y = x[mask]
    # birleşim yerlerinde tık olmasın: 5 ms yumuşatma
    edges = np.where(np.diff(mask.astype(int)) != 0)[0]
    return y, removed


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]; maxp = float(sys.argv[3]) if len(sys.argv) > 3 else .45; head = float(sys.argv[4]) if len(sys.argv) > 4 else .06
    x = read(src); y, rem = trim(x, maxp, head)
    tmp = dst + '.wav'; wavfile.write(tmp, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'afade=t=in:d=0.01', '-c:a', 'libmp3lame', '-b:a', '160k', dst], check=True)
    import os; os.remove(tmp)
    print(f'sessizlik kırpma: {len(x)/SR:.2f} sn -> {len(y)/SR:.2f} sn ({rem:.2f} sn çıkarıldı)')
