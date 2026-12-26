"""Reproduce the original standalone V19 build from this release."""
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'Sunset-Circuit-GT-v19.html'
EXPECTED = '2eed5f73a9f4a1a98c9b6750f7a0be73c9a2866770388327baa3dfc9f4218354'
TAG = re.compile(
    r'<script type="application/octet-stream" id="(asset[1-6])"></script>'
    r'<script src="(assets/[a-z0-9-]+\.js)"></script>'
)


def embed(match):
    key, name = match.groups()
    script = (ROOT / name).read_text(encoding='utf-8')
    data = re.fullmatch(
        rf'document\.getElementById\("{key}"\)\.textContent="([A-Za-z0-9+/=]+)";\s*',
        script,
    )
    if not data:
        raise ValueError(f'Fahrzeugdaten in {name} fehlen oder wurden geändert.')
    return f'<script type="application/octet-stream" id="{key}">{data[1]}</script>'


def pack():
    source = (ROOT / 'index.html').read_text(encoding='utf-8')
    html, count = TAG.subn(embed, source)
    payload = html.encode('utf-8')
    if count != 6 or sha256(payload).hexdigest() != EXPECTED:
        raise ValueError('Die Dateien entsprechen nicht dem Originalstand von V19.')
    if DEST.exists() and DEST.read_bytes() != payload:
        raise FileExistsError(f'Abweichende Datei bereits vorhanden: {DEST}')
    DEST.write_bytes(payload)
    print(f'Geprüft und gespeichert: {DEST.name}')


if __name__ == '__main__':
    pack()
