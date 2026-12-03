#!/usr/bin/env python3
"""Genera la carpeta dist/ que es publica:

  dist/index.html        codi del joc (src/perezigami.html)
  dist/models/hd/*.js    models per a l'ordinador (GLB en base64, mòdul JS)
  dist/models/mobil/*.js models per a la versió lleugera (mòbil)
  dist/fotos/*.jpg       fotos del quadern

Ús: python3 tools/build.py
"""
import base64, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')


def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copy(os.path.join(ROOT, 'src', 'perezigami.html'), os.path.join(DIST, 'index.html'))
    shutil.copytree(os.path.join(ROOT, 'fotos'), os.path.join(DIST, 'fotos'))
    # Els models es publiquen com a mòduls JS amb el GLB en base64:
    # l'allotjament dels artifacts no serveix .glb (sí .js, comprimit).
    for q in ('hd', 'mobil'):
        src = os.path.join(ROOT, 'models', q)
        dst = os.path.join(DIST, 'models', q)
        os.makedirs(dst)
        for f in sorted(os.listdir(src)):
            if f.endswith('.glb'):
                b64 = base64.b64encode(open(os.path.join(src, f), 'rb').read()).decode()
                open(os.path.join(dst, f[:-4] + '.js'), 'w').write('export default "' + b64 + '";\n')
    total = 0
    for base, _, files in os.walk(DIST):
        total += sum(os.path.getsize(os.path.join(base, f)) for f in files)
    print(f'dist/ generat: {total / 1024 / 1024:.1f} MB')


if __name__ == '__main__':
    main()
