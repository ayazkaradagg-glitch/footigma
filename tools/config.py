"""Ayar okuma: önce ortam değişkeni, sonra depo kökündeki .env (git'e girmez)."""
import os
from pathlib import Path


def get(name, default=''):
    if os.environ.get(name): return os.environ[name]
    f = Path(__file__).resolve().parents[1] / '.env'
    if f.exists():
        for line in f.read_text().splitlines():
            k, sep, v = line.partition('=')
            if sep and k.strip() == name: return v.strip().strip('"').strip("'") or default
    return default
