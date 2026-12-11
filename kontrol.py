"""Yaprak veri deposu denetimi.

manifest.json'daki her paketin dosyası var mı, adı ve sürümü tutuyor mu,
tarihler geçerli mi bakar. Hata varsa 1 ile çıkar (GitHub Actions kırmızı olur).
Kullanım: python kontrol.py [depo_klasoru]
"""
import json
import sys
from datetime import date
from pathlib import Path

kok = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
hatalar = []


def tarih(s, yer):
    try:
        return date.fromisoformat(s)
    except Exception:
        hatalar.append(f'{yer}: geçersiz tarih {s!r}')
        return None


manifest = json.loads((kok / 'manifest.json').read_text(encoding='utf-8'))
for ad, bilgi in manifest['packs'].items():
    yol = kok / bilgi['file']
    if not yol.exists():
        hatalar.append(f'{ad}: dosya yok ({bilgi["file"]})')
        continue
    try:
        p = json.loads(yol.read_text(encoding='utf-8'))
    except Exception as e:
        hatalar.append(f'{ad}: JSON okunamadı ({e})')
        continue
    if p.get('pack') != ad:
        hatalar.append(f'{ad}: dosyadaki "pack" alanı {p.get("pack")!r}')
    if p.get('version') != bilgi['version']:
        hatalar.append(f'{ad}: manifest sürümü {bilgi["version"]}, dosya sürümü {p.get("version")}')
    if p.get('status', 'official') not in ('official', 'provisional', 'approximate'):
        hatalar.append(f'{ad}: bilinmeyen status {p.get("status")!r}')
    if ad == 'din_diyanet':
        for i, gun in enumerate(p.get('days', [])):
            if not gun.get('type'):
                hatalar.append(f'{ad}.days[{i}]: "type" eksik')
            tarih(gun.get('date', ''), f'{ad}.days[{i}]')
        for i, ay in enumerate(p.get('monthStarts', [])):
            tarih(ay.get('date', '') if isinstance(ay, dict) else ay, f'{ad}.monthStarts[{i}]')
        continue
    for i, it in enumerate(p.get('items', [])):
        yer = f'{ad}.items[{i}]'
        if not it.get('def'):
            hatalar.append(f'{yer}: "def" eksik')
        bas = tarih(it.get('date', ''), yer)
        if it.get('end'):
            bit = tarih(it['end'], yer)
            if bas and bit and bit < bas:
                hatalar.append(f'{yer}: bitiş başlangıçtan önce')

if hatalar:
    print('\n'.join(hatalar))
    sys.exit(1)
print(f'Tamam: {len(manifest["packs"])} paket denetlendi.')
