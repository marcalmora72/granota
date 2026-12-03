#!/usr/bin/env python3
"""Divideix el Perezigami v20 (un sol HTML de 26 MB) en fitxers separats.

- Treu els GLB incrustats en base64 a assets/glb_original/.
- Treu les fotos del quadern a fotos/*.jpg.
- Deixa el codi a src/perezigami.html amb marcadors en lloc de les dades.

Ús: python3 tools/split.py src/perezigami_v20_original.html
"""
import base64, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    out_glb = os.path.join(ROOT, 'assets', 'glb_original')
    out_foto = os.path.join(ROOT, 'fotos')
    os.makedirs(out_glb, exist_ok=True)
    os.makedirs(out_foto, exist_ok=True)
    names = []
    for i, line in enumerate(lines):
        if len(line) < 100000:
            continue
        if line.startswith('const JOURNAL_PHOTOS='):
            data = json.loads(line[line.index('(') + 1:line.rindex(')')])
            index = {}
            for key, uri in data.items():
                head, b64 = uri.split(',', 1)
                ext = 'jpg' if 'jpeg' in head else 'png'
                fname = re.sub(r'[^a-z0-9]+', '_', unicodedata.normalize('NFKD', key.lower()).encode('ascii', 'ignore').decode()).strip('_') + '.' + ext
                open(os.path.join(out_foto, fname), 'wb').write(base64.b64decode(b64))
                index[key] = 'fotos/' + fname
            lines[i] = 'const JOURNAL_PHOTOS=Object.freeze(' + json.dumps(index, ensure_ascii=False) + ');'
            print('fotos:', len(index))
            continue
        found = re.findall(r"([A-Za-z_]+)\s*[:=]\s*'(Z2xU[A-Za-z0-9+/=]+)'", line)
        if not found:
            continue
        for name, b64 in found:
            key = {'FROG_GLB': 'granota', 'TAD_GLB': 'capgros', 'FISH_GLB': 'peix'}.get(name, name)
            open(os.path.join(out_glb, key + '.glb'), 'wb').write(base64.b64decode(b64))
            names.append(key)
        lines[i] = '/*__GLB_DATA_' + str(i) + '__*/'
    open(os.path.join(ROOT, 'src', 'perezigami.html'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('glb:', names)


if __name__ == '__main__':
    main(sys.argv[1])
