#!/usr/bin/env python3
"""Régénère catalogue/index.json (le menu du Spectrum Viewer).
À lancer après avoir ajouté ou retiré un fichier *_spectrum.txt :  python3 make_catalogue_index.py"""
import json, os

d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catalogue')
out = []
for f in sorted(os.listdir(d), key=str.lower):
    if not f.endswith('_spectrum.txt'):
        continue
    family = ''
    with open(os.path.join(d, f), encoding='utf-8', errors='replace') as fh:
        fh.readline()
        parts = [p for p in fh.readline().split(';', 1)[0].split('/') if p]
        if parts:
            family = parts[0]
    name = f[:-len('_spectrum.txt')].replace('+', ' + ').replace('_', ' ').replace('-', ' ')
    out.append({'file': f, 'name': ' '.join(name.split()), 'family': family,
                'size': os.path.getsize(os.path.join(d, f))})
with open(os.path.join(d, 'index.json'), 'w', encoding='utf-8') as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(len(out), 'instruments dans catalogue/index.json')
