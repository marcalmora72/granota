"""Kit de modelatge d'origami per a Perezigami (sense Blender).

Cada peça és un sòlid de cares planes fet amb l'envolupant convexa de punts clau
(el mateix mètode que la granota v2) o una làmina plegada. El color va per cara
(COLOR_0), amb una petita variació de to a cada faceta perquè es llegeixin els plecs.
Material únic de paper: rugositat 1, metall 0, dues cares.

Convencions: Y amunt, el davant de l'animal o de la màquina mira cap a +Z,
l'origen és a terra, al centre. Unitat: 1 = la granota adulta (1,00 G).
"""
import json, math, struct
import numpy as np
from scipy.spatial import ConvexHull


def hex2lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


def rot_matrix(rx=0, ry=0, rz=0):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Y @ X @ Z


def xf(points, t=(0, 0, 0), r=(0, 0, 0), s=1.0):
    p = np.asarray(points, float) * s
    return p @ rot_matrix(*r).T + np.asarray(t, float)


# ---------- punts clau ----------
def ellipsoid(c, rad, n_lat=3, n_lon=6, rng=None, jit=0.0, phase=0.0):
    pts = [(0, 1, 0), (0, -1, 0)]
    for i in range(1, n_lat + 1):
        th = math.pi * i / (n_lat + 1)
        for j in range(n_lon):
            ph = 2 * math.pi * j / n_lon + phase + (i % 2) * math.pi / n_lon
            pts.append((math.sin(th) * math.cos(ph), math.cos(th), math.sin(th) * math.sin(ph)))
    p = np.array(pts) * np.asarray(rad, float)
    if rng is not None and jit:
        p *= 1 + rng.uniform(-jit, jit, p.shape)
    return p + np.asarray(c, float)


def box(c, size):
    sx, sy, sz = np.asarray(size, float) / 2
    return np.array([(x, y, z) for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)]) + np.asarray(c, float)


def ring(c, rx, rz, n, phase=0.0):
    return np.array([(c[0] + rx * math.cos(2 * math.pi * k / n + phase), c[1],
                      c[2] + rz * math.sin(2 * math.pi * k / n + phase)) for k in range(n)])


def tube(p0, p1, r0, r1, n=5, phase=0.0):
    """Prisma (o tronc de piràmide) entre dos punts."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    d /= np.linalg.norm(d) or 1
    a = np.array([1, 0, 0]) if abs(d[0]) < .9 else np.array([0, 0, 1])
    u = np.cross(d, a); u /= np.linalg.norm(u)
    v = np.cross(d, u)
    pts = []
    for k in range(n):
        an = 2 * math.pi * k / n + phase
        off = u * math.cos(an) + v * math.sin(an)
        pts += [p0 + off * r0, p1 + off * r1]
    return np.array(pts)


class Node:
    def __init__(self, name, translation=(0, 0, 0)):
        self.name = name
        self.translation = list(map(float, translation))
        self.tris = []      # (3,3)
        self.cols = []      # (3,)
        self.children = []

    def child(self, name, translation=(0, 0, 0)):
        n = Node(name, translation)
        self.children.append(n)
        return n

    # --- peces ---
    def hull(self, points, color, rng=None, jit=0.05, top_light=0.0):
        pts = np.asarray(points, float)
        h = ConvexHull(pts)
        cen = pts[h.vertices].mean(0)
        base = np.array(hex2lin(color))
        for simp in h.simplices:
            tri = pts[simp]
            n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
            if np.dot(n, tri.mean(0) - cen) < 0:
                tri = tri[[0, 2, 1]]
                n = -n
            nn = n / (np.linalg.norm(n) or 1)
            f = 1 + (rng.uniform(-jit, jit) if rng is not None else 0) + top_light * max(0, nn[1] - .5)
            self.tris.append(tri)
            self.cols.append(np.clip(base * f, 0, 1))
        return self

    def tri(self, a, b, c, color, rng=None, jit=0.05):
        base = np.array(hex2lin(color))
        f = 1 + (rng.uniform(-jit, jit) if rng is not None else 0)
        self.tris.append(np.array([a, b, c], float))
        self.cols.append(np.clip(base * f, 0, 1))
        return self

    def poly(self, pts, color, rng=None, jit=0.05):
        """Polígon pla en ventall (làmina de paper)."""
        pts = np.asarray(pts, float)
        for k in range(1, len(pts) - 1):
            self.tri(pts[0], pts[k], pts[k + 1], color, rng, jit)
        return self

    def leaf(self, base, tip, width, color, rng=None, fold=0.25, up=(0, 1, 0), jit=0.06):
        """Fulla o tira amb un plec central: dues meitats que fan una V."""
        base, tip = np.asarray(base, float), np.asarray(tip, float)
        d = tip - base
        L = np.linalg.norm(d)
        d /= L or 1
        side = np.cross(d, np.asarray(up, float))
        if np.linalg.norm(side) < 1e-6:
            side = np.array([1, 0, 0])
        side /= np.linalg.norm(side)
        lift = np.cross(side, d)
        mid = base + d * L * .45
        l = mid + side * width / 2 + lift * width * fold
        r = mid - side * width / 2 + lift * width * fold
        self.tri(base, l, tip, color, rng, jit)
        self.tri(base, tip, r, color, rng, jit)
        return self

    def strip(self, path, width, color, rng=None, jit=0.06, up=(0, 1, 0)):
        """Tira plegada en ziga-zaga al llarg d'un camí (joncs, algues, gespa)."""
        path = np.asarray(path, float)
        for i in range(len(path) - 1):
            w0 = width * (1 - i / (len(path) - 1))
            w1 = width * (1 - (i + 1) / (len(path) - 1))
            d = path[i + 1] - path[i]
            side = np.cross(d, np.asarray(up, float))
            if np.linalg.norm(side) < 1e-6:
                side = np.array([1, 0, 0])
            side /= np.linalg.norm(side)
            a, b = path[i] + side * w0 / 2, path[i] - side * w0 / 2
            c, e = path[i + 1] + side * w1 / 2, path[i + 1] - side * w1 / 2
            self.tri(a, b, c, color, rng, jit)
            if w1 > 1e-6:
                self.tri(b, e, c, color, rng, jit)
        return self

    def count(self):
        return len(self.tris) + sum(c.count() for c in self.children)


class Model:
    def __init__(self, name):
        self.name = name
        self.root = Node(name)

    def node(self, name, translation=(0, 0, 0)):
        return self.root.child(name, translation)

    def bounds(self):
        pts = []

        def walk(n, off):
            o = off + np.array(n.translation)
            for t in n.tris:
                pts.extend(t + o)
            for c in n.children:
                walk(c, o)
        walk(self.root, np.zeros(3))
        p = np.array(pts)
        return p.min(0), p.max(0)

    def save(self, path):
        nodes, meshes, accessors, views = [], [], [], []
        blob = bytearray()

        def add_view(data, target=34962):
            while len(blob) % 4:
                blob.append(0)
            views.append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(data), 'target': target})
            blob.extend(data)
            return len(views) - 1

        def emit(n):
            idx = len(nodes)
            nd = {'name': n.name}
            if any(n.translation):
                nd['translation'] = n.translation
            nodes.append(nd)
            if n.tris:
                P = np.array(n.tris, np.float32).reshape(-1, 3)
                N = []
                for t in n.tris:
                    nn = np.cross(t[1] - t[0], t[2] - t[0])
                    nn = nn / (np.linalg.norm(nn) or 1)
                    N += [nn] * 3
                N = np.array(N, np.float32)
                C = np.repeat(np.array(n.cols, np.float32), 3, axis=0)
                UV = []
                for t, nn in zip(n.tris, N[::3]):
                    ax = int(np.argmax(np.abs(nn)))
                    keep = [i for i in range(3) if i != ax]
                    UV += [(np.asarray(v)[keep] + np.array(n.translation)[keep]) * 1.6 for v in t]
                UV = np.array(UV, np.float32)
                pa = len(accessors)
                accessors.append({'bufferView': add_view(P.tobytes()), 'componentType': 5126, 'count': len(P), 'type': 'VEC3',
                                  'min': P.min(0).tolist(), 'max': P.max(0).tolist()})
                accessors.append({'bufferView': add_view(N.tobytes()), 'componentType': 5126, 'count': len(N), 'type': 'VEC3'})
                accessors.append({'bufferView': add_view(C.tobytes()), 'componentType': 5126, 'count': len(C), 'type': 'VEC3'})
                accessors.append({'bufferView': add_view(UV.tobytes()), 'componentType': 5126, 'count': len(UV), 'type': 'VEC2'})
                meshes.append({'name': n.name, 'primitives': [{'attributes': {'POSITION': pa, 'NORMAL': pa + 1, 'COLOR_0': pa + 2, 'TEXCOORD_0': pa + 3}, 'material': 0}]})
                nd['mesh'] = len(meshes) - 1
            kids = [emit(c) for c in n.children]
            if kids:
                nd['children'] = kids
            return idx

        root = emit(self.root)
        gltf = {
            'asset': {'version': '2.0', 'generator': 'Perezigami origami kit (tools/models/kit.py)'},
            'scene': 0, 'scenes': [{'nodes': [root]}], 'nodes': nodes, 'meshes': meshes,
            'materials': [{'name': 'paper', 'doubleSided': True,
                           'pbrMetallicRoughness': {'baseColorFactor': [1, 1, 1, 1], 'metallicFactor': 0, 'roughnessFactor': 1}}],
            'accessors': accessors, 'bufferViews': views, 'buffers': [{'byteLength': len(blob)}],
        }
        js = json.dumps(gltf, separators=(',', ':')).encode()
        js += b' ' * ((4 - len(js) % 4) % 4)
        while len(blob) % 4:
            blob.append(0)
        with open(path, 'wb') as f:
            f.write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(blob)))
            f.write(struct.pack('<II', len(js), 0x4E4F534A) + js)
            f.write(struct.pack('<II', len(blob), 0x004E4942) + bytes(blob))
