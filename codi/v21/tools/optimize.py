#!/usr/bin/env python3
"""Optimitza els GLB del joc en dues carpetes:

  models/hd/     ordinador: textura JPEG de 1024 px com a màxim, malla sencera
  models/mobil/  mòbil (versió lleugera): textura JPEG de 512 px i malla
                 simplificada fins a uns 2.500 triangles

Les posicions dels vèrtexs NO es quantitzen (-noq), perquè el joc anima
alguns models movent els vèrtexs (ànec, larva, tortuga, peix).
Les malles es comprimeixen amb meshopt (-c); el joc carrega MeshoptDecoder.

Ús: python3 tools/optimize.py [fitxer.glb ...]   (per defecte, assets/glb_original/*.glb i assets/glb_nous/*.glb)
"""
import glob, io, json, os, struct, subprocess, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILES = {
    'hd': {'tex': 1024, 'q': 82, 'tris': None},
    'mobil': {'tex': 512, 'q': 72, 'tris': 2500},
}
GLTFPACK = os.environ.get('GLTFPACK', 'gltfpack')


def read_glb(path):
    b = open(path, 'rb').read()
    jl = struct.unpack('<I', b[12:16])[0]
    j = json.loads(b[20:20 + jl])
    off = 20 + jl
    bin_chunk = b''
    if off < len(b):
        bl = struct.unpack('<I', b[off:off + 4])[0]
        bin_chunk = b[off + 8:off + 8 + bl]
    return j, bin_chunk


def write_glb(path, j, bin_chunk):
    js = json.dumps(j, separators=(',', ':')).encode()
    js += b' ' * ((4 - len(js) % 4) % 4)
    bin_chunk += b'\0' * ((4 - len(bin_chunk) % 4) % 4)
    total = 12 + 8 + len(js) + 8 + len(bin_chunk)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, total))
        f.write(struct.pack('<II', len(js), 0x4E4F534A) + js)
        f.write(struct.pack('<II', len(bin_chunk), 0x004E4942) + bin_chunk)


def triangles(j):
    n = 0
    for m in j.get('meshes', []):
        for p in m['primitives']:
            acc = p.get('indices', p['attributes']['POSITION'])
            n += j['accessors'][acc]['count'] // 3
    return n


def recompress_textures(j, bin_chunk, size, quality):
    """Torna a escriure el buffer amb les imatges en JPEG reduït."""
    views = j.get('bufferViews', [])
    img_views = {im['bufferView']: k for k, im in enumerate(j.get('images', [])) if 'bufferView' in im}
    new_bin = bytearray()
    for vi, v in enumerate(views):
        data = bin_chunk[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
        if vi in img_views:
            im = Image.open(io.BytesIO(data))
            has_alpha = im.mode in ('RGBA', 'LA') and im.getextrema()[-1][0] < 250
            im.thumbnail((size, size), Image.LANCZOS)
            buf = io.BytesIO()
            if has_alpha:
                im.save(buf, 'PNG', optimize=True)
                j['images'][img_views[vi]]['mimeType'] = 'image/png'
            else:
                im.convert('RGB').save(buf, 'JPEG', quality=quality, optimize=True)
                j['images'][img_views[vi]]['mimeType'] = 'image/jpeg'
            data = buf.getvalue()
        while len(new_bin) % 4:
            new_bin.append(0)
        v['byteOffset'] = len(new_bin)
        v['byteLength'] = len(data)
        new_bin += data
    if j.get('buffers'):
        j['buffers'][0]['byteLength'] = len(new_bin)
    return bytes(new_bin)


def optimize(src):
    name = os.path.splitext(os.path.basename(src))[0]
    j0, b0 = read_glb(src)
    tris = triangles(j0)
    report = [name, f'{os.path.getsize(src)//1024} KB', f'{tris} tri']
    for prof, cfg in PROFILES.items():
        j, b = read_glb(src)
        b = recompress_textures(j, b, cfg['tex'], cfg['q'])
        tmp = os.path.join(ROOT, 'build', f'{name}.{prof}.tmp.glb')
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        write_glb(tmp, j, b)
        out_dir = os.path.join(ROOT, 'models', prof)
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, name + '.glb')
        cmd = [GLTFPACK, '-i', tmp, '-o', out, '-noq', '-kn', '-km', '-ke', '-kv', '-c']
        if cfg['tris'] and tris > cfg['tris'] * 1.2 and not j.get('skins'):
            cmd += ['-si', f'{cfg["tris"] / tris:.3f}']
        subprocess.run(cmd, check=True, capture_output=True)
        report.append(f'{prof}: {os.path.getsize(out)//1024} KB')
    print(' · '.join(report))


if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'assets', 'glb_original', '*.glb')) +
                                   glob.glob(os.path.join(ROOT, 'assets', 'glb_nous', '*.glb')))
    for f in files:
        optimize(f)
