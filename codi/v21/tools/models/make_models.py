#!/usr/bin/env python3
"""Genera els models nous de Perezigami en GLB (assets/glb_nous/).

Fauna, persones i màquines: pit-roig, vaca, anyell, pagès, tractor.
Plantes: boga, jonc, canyís, nenúfar, vegetació submergida, salze, pollancre,
àlber, pi blanc, rosella, orquídia piramidal, espiga, lliri groc, espígol, gespa.
Escenaris i objectes: masia, pou, molí de vent, tanca, roca, roca amb molsa,
tronc caigut, llosa, camí, marge, muntanya de fons, bassa (base de diorama).

Unitat: 1 = granota adulta (1,00 G). Davant cap a +Z, origen a terra.
Ús: python3 tools/models/make_models.py [nom ...]
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Model, ellipsoid, box, ring, tube, xf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'glb_nous')
MODELS = {}


def model(fn):
    MODELS[fn.__name__] = fn
    return fn


def R(seed):
    return np.random.default_rng(seed)


def mirror(p):
    p = np.array(p, float).copy()
    p[..., 0] *= -1
    return p


# =====================================================================
# FAUNA, PERSONES I MÀQUINES
# =====================================================================
@model
def pit_roig():
    """Pit-roig (Erithacus rubecula), 0,85 G d'alçada."""
    m, r = Model('pit_roig'), R(1)
    BR, OR, CR, GR = '#8a7350', '#d8683a', '#efe6d2', '#a49a88'
    body = m.node('cos')
    body.hull(ellipsoid((0, .42, -.02), (.25, .25, .33), 3, 7, r, .04), BR, r)
    body.hull(ellipsoid((0, .43, .12), (.215, .2, .2), 3, 6, r, .03), OR, r)
    body.hull(ellipsoid((0, .33, .02), (.19, .14, .22), 2, 6, r, .03), CR, r)
    body.hull(ellipsoid((0, .47, .16), (.215, .17, .16), 2, 6, r, .02), GR, r, jit=.03)
    head = m.node('cap', (0, .64, .14))
    head.hull(ellipsoid((0, 0, 0), (.15, .14, .15), 2, 6, r, .03), BR, r)
    head.hull(ellipsoid((0, -.04, .055), (.125, .11, .11), 2, 6, r, .02), OR, r)
    head.hull([(0, -.02, .14), (.03, -.01, .2), (-.03, -.01, .2), (0, .015, .2), (0, -.03, .26)], '#3a3028', r)
    for sx in (1, -1):
        head.hull(ellipsoid((sx * .1, .03, .07), (.03, .03, .03), 1, 4), '#1e1a18', None)
        head.hull(ellipsoid((sx * .118, .045, .085), (.009, .009, .009), 1, 4), '#f4eedc', None)
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .19, .47, .0))
        pts = [(0, .08, .14), (sx * .05, -.02, .12), (sx * .06, -.08, -.12), (0, .02, -.3), (sx * .02, .1, -.06)]
        w.hull(np.vstack([pts, np.array(pts) + [-sx * .03, 0, 0]]), '#7a6448', r)
        w.hull([(0, .01, -.08), (sx * .065, -.06, -.1), (0, .0, -.3), (sx * .03, -.03, -.28), (-sx * .02, .0, -.1)], '#5e4c38', r)
    tail = m.node('cua', (0, .44, -.33))
    tail.hull([(-.08, .02, 0), (.08, .02, 0), (0, .04, 0), (-.12, .14, -.26), (.12, .14, -.26), (0, .17, -.28), (0, .11, -.27)], '#6e5a40', r)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .07, .2, .02))
        l.hull(tube((0, .02, 0), (0, -.2, .02), .018, .012, 4), '#8a6a50', None)
        for a in (-.5, 0, .5):
            l.hull(tube((0, -.2, .02), (math.sin(a) * .08, -.2, .02 + math.cos(a) * .08), .01, .006, 3), '#8a6a50', None)
        l.hull(tube((0, -.2, .02), (0, -.2, -.06), .01, .006, 3), '#8a6a50', None)
    return m


@model
def vaca():
    """Vaca de paper, 6 G de llargada (proposta d'escala)."""
    m, r = Model('vaca'), R(2)
    W, SP, PK, NO, HO, HF = '#efe6d6', '#9a6440', '#e8b4a4', '#b06a5a', '#efe2c2', '#4a3628'
    body = m.node('cos', (0, 2.35, 0))
    core = [(-.85, .55, 1.4), (.85, .55, 1.4), (-.9, .62, -1.5), (.9, .62, -1.5), (0, .9, 1.35), (0, .88, -1.45), (0, .82, 0),
            (-1.0, -.1, 1.3), (1.0, -.1, 1.3), (-1.0, -.05, -1.5), (1.0, -.05, -1.5), (-.85, -.85, 1.1), (.85, -.85, 1.1),
            (-.85, -.8, -1.35), (.85, -.8, -1.35), (0, -1.0, 0), (-1.02, .1, 0), (1.02, .1, 0), (0, .2, 1.85), (0, .3, -1.95),
            (-.6, .45, 1.75), (.6, .45, 1.75), (-.6, -.5, 1.6), (.6, -.5, 1.6)]
    body.hull(core, W, r, .04)
    for (x, y, z, sz) in [(1.0, .15, .5, .55), (-1.0, .05, -.6, .6), (.55, .82, -.9, .45), (-.45, .86, .7, .4), (.98, -.05, -1.0, .35), (-.98, .3, .9, .38)]:
        rad = (.05, sz * .8, sz) if abs(x) > .9 else (sz, .05, sz * .8)
        body.hull(ellipsoid((x * 1.01, y + (.04 if abs(x) <= .9 else 0), z), rad, 1, 6, r, .15), SP, r)
    body.hull(ellipsoid((0, -.98, -.75), (.38, .22, .32), 2, 6, r, .03), PK, r)
    head = m.node('cap', (0, 2.75, 2.05))
    head.hull([(-.42, .35, -.2), (.42, .35, -.2), (0, .55, -.15), (-.45, -.15, -.25), (.45, -.15, -.25), (-.32, .2, .55), (.32, .2, .55),
               (-.28, -.45, .45), (.28, -.45, .45), (0, .35, .45), (0, -.3, -.35)], W, r)
    head.hull([(-.36, -.15, .5), (.36, -.15, .5), (-.34, -.6, .55), (.34, -.6, .55), (0, -.1, .75), (-.3, -.35, .85), (.3, -.35, .85), (0, -.62, .75)], PK, r)
    for sx in (1, -1):
        head.hull(ellipsoid((sx * .14, -.3, .87), (.06, .07, .03), 1, 4), NO, None)
        head.hull(ellipsoid((sx * .34, .2, .28), (.07, .07, .05), 1, 4), '#1e1a18', None)
        head.hull(tube((sx * .32, .45, -.05), (sx * .62, .72, .02), .08, .02, 4), HO, r)
        ear = m.node('orella.' + ('L' if sx > 0 else 'R'), (sx * .45, 2.95, 1.95))
        ear.hull([(0, .05, 0), (0, -.08, .05), (sx * .42, -.12, -.05), (sx * .38, .02, .1), (sx * .1, .0, -.08), (sx * .42, -.05, .02)], SP, r)
    head.hull(ellipsoid((0, .38, .1), (.2, .12, .2), 1, 5, r, .05), SP, r)
    neck = m.node('coll', (0, 2.45, 1.55))
    neck.hull([(-.55, .55, -.4), (.55, .55, -.4), (-.6, -.5, -.4), (.6, -.5, -.4), (-.4, .55, .55), (.4, .55, .55), (-.35, -.45, .55), (.35, -.45, .55), (0, -.75, .1)], W, r)
    for name, x, z in (('pota.DL', .6, 1.15), ('pota.DR', -.6, 1.15), ('pota.TL', .6, -1.25), ('pota.TR', -.6, -1.25)):
        l = m.node(name, (x, 1.7, z))
        l.hull(tube((0, .2, 0), (0, -1.2, .03), .26, .17, 5, .3), W, r)
        l.hull(tube((0, -1.2, .03), (0, -1.65, .06), .2, .23, 5, .3), W, r)
        l.hull(tube((0, -1.5, .06), (0, -1.7, .08), .23, .25, 5, .3), HF, r)
    tail = m.node('cua', (0, 2.9, -1.95))
    tail.hull(tube((0, 0, 0), (0, -1.5, -.25), .07, .04, 4), W, r)
    tail.hull(ellipsoid((0, -1.62, -.27), (.12, .22, .12), 1, 5, r, .05), '#7a5038', r)
    return m


@model
def anyell():
    """Anyell de paper, 3 G de llargada (proposta d'escala)."""
    m, r = Model('anyell'), R(3)
    WO, WO2, WO3, FA, EA, LE = '#efe4cc', '#f4ebd6', '#e8dcc0', '#e9dcc2', '#e2cfb0', '#7a5a40'
    body = m.node('cos', (0, 1.25, 0))
    body.hull(ellipsoid((0, 0, 0), (.62, .52, .95), 3, 7, r, .04), WO, r)
    for k in range(16):
        a, b = r.uniform(0, 2 * math.pi), r.uniform(-.2, 1.1)
        p = (math.cos(a) * .55 * math.cos(b * .6), .1 + math.sin(b) * .45, r.uniform(-.8, .8))
        body.hull(ellipsoid(p, (.26, .17, .26), 2, 6, r, .05), [WO2, WO3, WO][k % 3], r)
    head = m.node('cap', (0, 1.6, 1.05))
    head.hull([(-.22, .2, -.25), (.22, .2, -.25), (0, .3, -.2), (-.25, -.15, -.2), (.25, -.15, -.2), (-.15, .05, .35), (.15, .05, .35),
               (-.12, -.22, .3), (.12, -.22, .3), (0, -.05, .45)], FA, r)
    head.hull(ellipsoid((0, .25, -.08), (.24, .14, .22), 1, 5, r, .06), WO2, r)
    for sx in (1, -1):
        head.hull(ellipsoid((sx * .17, .06, .14), (.04, .045, .03), 1, 4), '#2a2420', None)
        head.hull(ellipsoid((sx * .05, -.1, .42), (.025, .02, .02), 1, 4), '#8a6a5a', None)
        ear = m.node('orella.' + ('L' if sx > 0 else 'R'), (sx * .24, 1.72, .98))
        ear.hull([(0, .04, 0), (0, -.04, .06), (sx * .34, -.14, -.02), (sx * .3, -.06, .08), (sx * .05, -.02, -.06)], EA, r)
    for name, x, z in (('pota.DL', .3, .6), ('pota.DR', -.3, .6), ('pota.TL', .3, -.6), ('pota.TR', -.3, -.6)):
        l = m.node(name, (x, .95, z))
        l.hull(tube((0, .1, 0), (0, -.95, .02), .1, .07, 5), LE, r)
        l.hull(tube((0, -.85, .02), (0, -.95, .05), .08, .09, 5), '#4a3628', r)
    tail = m.node('cua', (0, 1.4, -.95))
    tail.hull(ellipsoid((0, -.1, -.12), (.13, .2, .12), 1, 5, r, .08), WO2, r)
    return m


@model
def pages():
    """Pagès de paper amb barret de palla i aixada, 7 G d'alçada (proposta)."""
    m, r = Model('pages'), R(4)
    SK, SH, OV, BO, HA, HB, WD, MT = '#e2b48c', '#b8553e', '#4f6b8a', '#4a3628', '#d8b86a', '#8a6a3a', '#8a6a44', '#8a8a84'
    body = m.node('cos', (0, 3.6, 0))
    body.hull([(-.85, 1.4, -.35), (.85, 1.4, -.35), (-.85, 1.4, .35), (.85, 1.4, .35), (-.75, 0, -.42), (.75, 0, -.42), (-.75, 0, .42), (.75, 0, .42),
               (0, 1.55, 0), (0, .7, .5), (0, .7, -.48)], SH, r)
    body.hull([(-.78, .95, .43), (.78, .95, .43), (-.8, -.6, .45), (.8, -.6, .45), (-.8, -.6, -.45), (.8, -.6, -.45), (-.78, .1, -.45), (.78, .1, -.45),
               (-.5, .95, .45), (.5, .95, .45)], OV, r)
    for sx in (1, -1):
        body.hull(tube((sx * .45, .95, .45), (sx * .55, 1.45, .3), .07, .07, 4), OV, r)
    body.hull(box((0, .35, .47), (.5, .35, .04)), '#3f5872', r)
    head = m.node('cap', (0, 5.5, 0))
    head.hull(ellipsoid((0, .05, 0), (.42, .5, .42), 2, 7, r, .03), SK, r)
    head.hull([(0, .05, .4), (.08, -.1, .48), (-.08, -.1, .48), (0, -.2, .44)], '#d49c78', r)
    for sx in (1, -1):
        head.hull(ellipsoid((sx * .16, .12, .37), (.05, .05, .03), 1, 4), '#2a2420', None)
        head.hull(ellipsoid((sx * .42, .02, 0), (.07, .12, .08), 1, 4), SK, r)
    head.hull([(-.25, -.25, .36), (.25, -.25, .36), (0, -.32, .4), (-.3, -.15, .3), (.3, -.15, .3)], '#a8886a', r)
    hat = m.node('barret', (0, 5.82, 0))
    hat.hull(np.vstack([ring((0, 0, 0), 1.05, 1.05, 10), ring((0, .07, 0), 1.0, 1.0, 10)]), HA, r)
    hat.hull(np.vstack([ring((0, .05, 0), .5, .5, 8), ring((0, .55, 0), .4, .4, 8), [(0, .62, 0)]]), HA, r)
    hat.hull(np.vstack([ring((0, .08, 0), .52, .52, 8), ring((0, .2, 0), .51, .51, 8)]), HB, r)
    for side, sx in (('bras.L', 1), ('bras.R', -1)):
        a = m.node(side, (sx * .92, 4.85, 0))
        a.hull(tube((0, 0, 0), (sx * .2, -.95, .25), .2, .17, 5), SH, r)
        a.hull(tube((sx * .2, -.95, .25), (sx * .15, -1.7, .7), .16, .14, 5), SH, r)
        a.hull(ellipsoid((sx * .15, -1.85, .8), (.14, .16, .14), 1, 5), SK, r)
    hoe = m.node('aixada', (-1.07, 3.0, .8))
    hoe.hull(tube((0, -2.9, .1), (0, 2.2, -.1), .06, .06, 4), WD, r)
    hoe.hull([(-.05, -2.9, .1), (.05, -2.9, .1), (-.25, -2.95, .75), (.25, -2.95, .75), (-.22, -3.05, .72), (.22, -3.05, .72), (0, -2.8, .12)], MT, r)
    for side, sx in (('cama.L', 1), ('cama.R', -1)):
        l = m.node(side, (sx * .38, 3.0, 0))
        l.hull(tube((0, 0, 0), (0, -2.6, .05), .32, .26, 6), OV, r)
        l.hull([(-.28, -2.5, -.3), (.28, -2.5, -.3), (-.3, -2.5, .55), (.3, -2.5, .55), (-.3, -3.0, -.32), (.3, -3.0, -.32), (-.32, -3.0, .65), (.32, -3.0, .65), (0, -2.6, .7)], BO, r)
    return m


@model
def tractor():
    """Tractor vermell (com el del capítol 7), 10 G de llargada (proposta)."""
    m, r = Model('tractor'), R(5)
    RE, RE2, GL, TI, HU, MT = '#b5452c', '#c95a3e', '#bfd3d8', '#2e2a26', '#d8b44a', '#7a7a74'
    S = 2.6
    body = m.node('cos')
    body.hull(box((0, 1.25, .2), (1.9, 1.1, 3.4)), RE, r, .04)
    body.hull([(-.85, 1.75, 1.9), (.85, 1.75, 1.9), (-.85, .75, 1.9), (.85, .75, 1.9), (-.95, 1.8, .3), (.95, 1.8, .3), (-.95, .7, .3), (.95, .7, .3), (0, 1.9, 1.7)], RE, r)
    body.hull(box((0, 1.25, 1.93), (1.4, .8, .06)), '#3a3430', r)
    for k in range(5):
        body.hull(box((0, .95 + k * .13, 1.96), (1.3, .03, .03)), '#8a3a26', None)
    body.hull(box((0, .55, -.6), (1.6, .3, 2.4)), '#5a4a40', r)
    cab = m.node('cabina', (0, 1.8, -.75))
    cab.hull(box((0, .05, 0), (1.8, .1, 1.6)), RE2, r)
    for sx in (1, -1):
        for sz in (1, -1):
            cab.hull(tube((sx * .82, .05, sz * .72), (sx * .78, 1.45, sz * .68), .06, .06, 4), RE2, r)
    cab.hull([(-.95, 1.45, -.85), (.95, 1.45, -.85), (-.95, 1.45, .9), (.95, 1.45, .9), (-.9, 1.62, -.8), (.9, 1.62, -.8), (-.9, 1.62, .85), (.9, 1.62, .85)], RE2, r)
    for sx in (1, -1):
        cab.poly([(sx * .8, .5, -.66), (sx * .8, .5, .66), (sx * .77, 1.38, .62), (sx * .77, 1.38, -.62)], GL, r, .02)
    cab.poly([(-.76, .5, .7), (.76, .5, .7), (.73, 1.38, .66), (-.73, 1.38, .66)], GL, r, .02)
    cab.poly([(-.76, .6, -.7), (.76, .6, -.7), (.73, 1.38, -.66), (-.73, 1.38, -.66)], GL, r, .02)
    cab.hull(box((0, .55, -.15), (.7, .5, .5)), '#5a4a40', r)
    cab.hull(tube((.3, .9, .2), (.2, .95, .45), .25, .25, 6), '#2a2420', None)
    pipe = m.node('tub', (.55, 1.8, 1.35))
    pipe.hull(tube((0, 0, 0), (0, 1.3, 0), .08, .07, 5), MT, r)
    pipe.hull(tube((0, 1.25, 0), (0, 1.4, .1), .09, .09, 5), '#3a3430', None)
    for name, x, z, rad, w in (('roda.TL', 1.25, -1.0, 1.05, .55), ('roda.TR', -1.25, -1.0, 1.05, .55), ('roda.DL', 1.15, 1.25, .6, .4), ('roda.DR', -1.15, 1.25, .6, .4)):
        wh = m.node(name, (x, rad, z))
        sx = 1 if x > 0 else -1
        rim = []
        for k in range(10):
            a = 2 * math.pi * k / 10
            rim += [(sx * w / 2, math.cos(a) * rad, math.sin(a) * rad), (-sx * w / 2, math.cos(a) * rad, math.sin(a) * rad)]
        wh.hull(rim, TI, r, .06)
        for k in range(10):
            a = 2 * math.pi * (k + .5) / 10
            c = np.array([0, math.cos(a) * rad, math.sin(a) * rad])
            wh.hull(xf(box((0, 0, 0), (w * 1.02, .14, .2)), c, (-a, 0, 0)), '#3a3430', None)
        wh.hull(tube((sx * (w / 2 - .02), 0, 0), (sx * (w / 2 + .05), 0, 0), rad * .5, rad * .45, 8), HU, r)
        wh.hull(tube((sx * (w / 2 + .04), 0, 0), (sx * (w / 2 + .12), 0, 0), rad * .15, rad * .12, 6), '#b08a2a', None)
        if z < 0:
            wh.hull([(sx * .3, rad + .05, -1.2), (sx * .3, rad + .05, 1.2), (sx * -.3, rad + .05, -1.2), (sx * -.3, rad + .05, 1.2),
                     (sx * .3, rad * .3, -1.3), (sx * -.3, rad * .3, -1.3), (sx * .3, rad * .3, 1.25), (sx * -.3, rad * .3, 1.25),
                     (sx * .3, rad + .15, -1.1), (sx * -.3, rad + .15, -1.1), (sx * .3, rad + .15, 1.1), (sx * -.3, rad + .15, 1.1)], RE, r)
    lights = m.node('llums', (0, 1.5, 1.92))
    for sx in (-.65, .65):
        lights.hull(ellipsoid((sx, 0, .02), (.16, .16, .06), 1, 6), '#f4e6a0', None)
    for n in m.root.children:
        n.translation = [v * S / 2.6 for v in n.translation]
    return m


# =====================================================================
# PLANTES
# =====================================================================
@model
def jonc():
    """Mata de joncs (Juncus sp.), 8 G."""
    m, r = Model('jonc'), R(10)
    g = m.node('mata')
    for k in range(17):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, .6)
        b = np.array([math.cos(a) * d, 0, math.sin(a) * d])
        h = r.uniform(5.5, 8)
        lean = np.array([math.cos(a), 0, math.sin(a)]) * r.uniform(.3, 1.2)
        g.hull(tube(b, b + [0, h, 0] + lean, .07, .01, 3, r.uniform(0, 3)), ['#7a8f4a', '#8ea056', '#6c8240'][k % 3], r)
        if k % 4 == 0:
            tip = b + [0, h * .8, 0] + lean * .8
            g.hull(ellipsoid(tip + [.08, 0, 0], (.1, .18, .1), 1, 4, r, .1), '#8a6a3a', r)
    return m


@model
def boga():
    """Boga (Typha), 10 G, amb les espigues marrons."""
    m, r = Model('boga'), R(11)
    g = m.node('mata')
    for k in range(9):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, .7)
        b = np.array([math.cos(a) * d, 0, math.sin(a) * d])
        h = r.uniform(6.5, 9.5)
        lean = np.array([math.cos(a), 0, math.sin(a)]) * r.uniform(.6, 2.2)
        g.leaf(b, b + [0, h, 0] + lean, .35, ['#7a8f4a', '#8ea056', '#6c8240'][k % 3], r, fold=.35)
    for k in range(4):
        a = r.uniform(0, 2 * math.pi)
        b = np.array([math.cos(a) * .3, 0, math.sin(a) * .3])
        h = r.uniform(7.5, 10)
        g.hull(tube(b, b + [0, h, 0], .06, .04, 4), '#7d8a4a', r)
        g.hull(np.vstack([ring(b + [0, h - 1.9, 0], .22, .22, 6), ring(b + [0, h - .5, 0], .22, .22, 6, .5), [b + [0, h - 2.05, 0], b + [0, h - .35, 0]]]), '#7a5536', r)
        g.hull(tube(b + [0, h - .4, 0], b + [0, h + .5, 0], .03, .01, 3), '#a08a5a', r)
    return m


@model
def canyis():
    """Canyís (Phragmites), 14 G, amb el plomall."""
    m, r = Model('canyis'), R(12)
    g = m.node('mata')
    for k in range(6):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, .6)
        b = np.array([math.cos(a) * d, 0, math.sin(a) * d])
        h = r.uniform(11, 14)
        top = b + [r.uniform(-.6, .6), h, r.uniform(-.6, .6)]
        g.hull(tube(b, top, .1, .05, 4), '#9aa06a', r)
        for j in range(5):
            t = .25 + j * .13
            p = b + (top - b) * t
            an = r.uniform(0, 2 * math.pi)
            g.leaf(p, p + [math.cos(an) * 2.2, -.4 + r.uniform(0, .8), math.sin(an) * 2.2], .3, '#87945B', r, fold=.3)
        g.hull(ellipsoid(top + [0, .4, 0], (.35, .9, .35), 2, 5, r, .15), '#c8b48a', r)
    return m


@model
def nenufar():
    """Nenúfar: fulla flotant plegada i flor rosa, 2 G de diàmetre."""
    m, r = Model('nenufar'), R(13)
    leaf = m.node('fulla', (0, .02, 0))
    n, R0 = 12, 1.0
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n + .25, 2 * math.pi * (k + 1) / n + .25
        if k == 0:
            continue
        p0 = (math.cos(a0) * R0, .04 * (k % 2), math.sin(a0) * R0)
        p1 = (math.cos(a1) * R0, .04 * ((k + 1) % 2), math.sin(a1) * R0)
        leaf.tri((0, .06, 0), p0, p1, '#83986C' if k % 2 else '#7a9062', r)
    flower = m.node('flor', (.25, .05, -.2))
    for ring_i, (rad, h, cnt, col) in enumerate(((.42, .25, 8, '#f2d6dc'), (.3, .38, 6, '#e8a8b8'), (.18, .45, 5, '#e090a6'))):
        for k in range(cnt):
            a = 2 * math.pi * k / cnt + ring_i * .4
            tip = (math.cos(a) * rad, h, math.sin(a) * rad)
            flower.leaf((math.cos(a) * .05, .02, math.sin(a) * .05), tip, .2 + .05 * (2 - ring_i), col, r, fold=.45)
    flower.hull(ellipsoid((0, .18, 0), (.08, .06, .08), 1, 5), '#e8c440', r)
    return m


@model
def vegetacio_submergida():
    """Algues i plantes de sota l'aigua (potamogetó, elodea), 3 G."""
    m, r = Model('vegetacio_submergida'), R(14)
    g = m.node('mata')
    for k in range(10):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, .7)
        b = np.array([math.cos(a) * d, 0, math.sin(a) * d])
        h = r.uniform(1.8, 3.2)
        path = [b + [math.sin(j * 1.3 + k) * .25, h * j / 5, math.cos(j * 1.1 + k) * .2] for j in range(6)]
        g.strip(path, r.uniform(.22, .35), ['#87945B', '#6d8a50', '#7f976b'][k % 3], r)
    for k in range(4):
        a = r.uniform(0, 2 * math.pi)
        b = np.array([math.cos(a) * .4, 0, math.sin(a) * .4])
        g.hull(tube(b, b + [0, 2.6, 0], .03, .02, 3), '#5f7a4a', r)
        for j in range(6):
            p = b + [0, .4 + j * .38, 0]
            for an in (0, 2.1, 4.2):
                an += j
                g.leaf(p, p + [math.cos(an) * .35, .12, math.sin(an) * .35], .14, '#6d8a50', r, fold=.3)
    return m


def tree_trunk(node, r, base, top, r0, r1, col, bends=3, n=6):
    pts = [np.asarray(base, float)]
    for i in range(1, bends + 1):
        t = i / bends
        p = np.asarray(base) + (np.asarray(top) - np.asarray(base)) * t
        if i < bends:
            p = p + [r.uniform(-.5, .5), 0, r.uniform(-.5, .5)]
        pts.append(p)
    for i in range(bends):
        ra = r0 + (r1 - r0) * i / bends
        rb = r0 + (r1 - r0) * (i + 1) / bends
        node.hull(tube(pts[i], pts[i + 1], ra, rb, n, r.uniform(0, 1)), col, r)
    return pts[-1]


@model
def salze():
    """Salze (Salix), 40 G, amb les branques que pengen."""
    m, r = Model('salze'), R(20)
    t = m.node('tronc')
    top = tree_trunk(t, r, (0, 0, 0), (0, 18, 0), 3.0, 1.6, '#7d5c3c', 3)
    for a in (0, 2.2, 4.3):
        tree_trunk(t, r, top - [0, 2, 0], top + [math.cos(a) * 7, 7, math.sin(a) * 7], 1.2, .4, '#7d5c3c', 2)
    for k in range(4):
        tree_trunk(t, r, (0, .5, 0), (math.cos(k * 1.6) * 3.5, -.3, math.sin(k * 1.6) * 3.5), 1.1, .3, '#6e5034', 1, 4)
    c = m.node('capçada')
    for k in range(6):
        a = 2 * math.pi * k / 6
        c.hull(ellipsoid((math.cos(a) * 6, 25 + r.uniform(-1, 2), math.sin(a) * 6), (6, 4.5, 6), 2, 6, r, .12), ['#8fa35e', '#7d9a52', '#a4b06a'][k % 3], r)
    c.hull(ellipsoid((0, 28, 0), (8, 5, 8), 2, 7, r, .1), '#8fa35e', r)
    for k in range(34):
        a = 2 * math.pi * k / 34 + r.uniform(-.05, .05)
        rad = r.uniform(9, 13)
        top_p = np.array([math.cos(a) * rad, r.uniform(22, 26), math.sin(a) * rad])
        bot = top_p + [math.cos(a) * 1.5, -r.uniform(10, 16), math.sin(a) * 1.5]
        path = [top_p + (bot - top_p) * j / 4 + [0, 0, 0] for j in range(5)]
        c.strip(path, r.uniform(1.0, 1.6), ['#8fa35e', '#7d9a52', '#a4b06a'][k % 3], r, up=(math.cos(a + 1.57), 0, math.sin(a + 1.57)))
    return m


@model
def pollancre():
    """Pollancre (Populus nigra), 55 G, columnar."""
    m, r = Model('pollancre'), R(21)
    t = m.node('tronc')
    tree_trunk(t, r, (0, 0, 0), (0, 30, 0), 2.0, .8, '#8a7458', 3)
    c = m.node('capçada')
    for k, (dx, dz, y0, y1, rad) in enumerate(((0, 0, 10, 56, 6.2), (2.2, 1.0, 14, 46, 4.6), (-2.0, -1.2, 16, 50, 4.4), (.6, -2.2, 22, 53, 3.6))):
        pts = [(dx, y0, dz), (dx + r.uniform(-.5, .5), y1, dz + r.uniform(-.5, .5))]
        for j, t in enumerate((.18, .38, .6, .8)):
            y = y0 + (y1 - y0) * t
            rr = rad * (1 - abs(t - .35) * 1.1)
            pts += list(ring((dx, y, dz), rr, rr * .9, 7, j * .4 + k))
        pts = np.array(pts)
        pts[2:] *= 1 + r.uniform(-.06, .06, pts[2:].shape) * [1, 0, 1]
        c.hull(pts, ['#7f976b', '#8a9b70', '#6f8a5a', '#879a68'][k], r, .07)
    return m


@model
def alber():
    """Àlber (Populus alba): tronc blanquinós i capçada verd platejat, 45 G."""
    m, r = Model('alber'), R(22)
    t = m.node('tronc')
    top = tree_trunk(t, r, (0, 0, 0), (0, 22, 0), 2.2, 1.1, '#d8d2c2', 3)
    for a in (.4, 2.5, 4.6):
        tree_trunk(t, r, top - [0, 4, 0], top + [math.cos(a) * 6, 8, math.sin(a) * 6], 1.0, .4, '#cfc8b6', 2)
    for k in range(6):
        an = r.uniform(0, 2 * math.pi)
        y = r.uniform(3, 19)
        t.hull(ellipsoid((math.cos(an) * 1.6, y, math.sin(an) * 1.6), (.5, .15, .5), 1, 4), '#5a5448', None)
    c = m.node('capçada')
    for (x, y, z, rad) in ((0, 34, 0, 10), (7, 28, 3, 7.5), (-6.5, 29, -3.5, 7.5), (2, 26, -6, 6.5), (-3, 39, 2, 6.5)):
        c.hull(ellipsoid((x, y, z), (rad, rad * .85, rad), 2, 6, r, .14), ['#8a9b70', '#a7b08a', '#7f976b'][int(rad) % 3], r)
    return m


@model
def pi_blanc():
    """Pi blanc (Pinus halepensis): tronc retorçat i capçada plana, 45 G."""
    m, r = Model('pi_blanc'), R(23)
    t = m.node('tronc')
    pts = [np.array([0, 0, 0.]), np.array([3, 12, 1.]), np.array([-1, 24, 3.]), np.array([2, 33, 1.])]
    for i in range(3):
        t.hull(tube(pts[i], pts[i + 1], 2.2 - i * .5, 1.7 - i * .5, 6, i), '#8a6a50', r)
    for a in (.3, 2.4, 4.3):
        tree_trunk(t, r, pts[3] - [0, 3, 0], pts[3] + [math.cos(a) * 9, 4, math.sin(a) * 9], .9, .3, '#7a5a42', 2)
    t.hull(np.vstack([ring((0, .3, 0), 3.6, 3.6, 7), ring((0, 1.5, 0), 2.4, 2.4, 7, .3)]), '#7a5a42', r)
    c = m.node('capçada')
    for k, (x, y, z, rx, ry) in enumerate(((2, 37, 1, 13, 3.5), (9, 34, 5, 7, 2.6), (-7, 35, -4, 8, 2.8), (4, 40, -3, 8, 2.4), (-3, 39.5, 6, 6, 2.2))):
        c.hull(ellipsoid((x, y, z), (rx, ry, rx * .85), 2, 8, r, .12), ['#5f7a4a', '#6d805e', '#536B50'][k % 3], r)
    return m


@model
def rosella():
    """Rosella (fitxa «Paparola»), 3,5 G."""
    m, r = Model('rosella'), R(30)
    g = m.node('planta')
    for k, (h, lean, open_) in enumerate(((3.4, (.3, 0, .1), 1), (2.7, (-.4, 0, .3), 1), (2.2, (.1, 0, -.5), 0))):
        top = np.array([lean[0], h, lean[2]])
        g.hull(tube((0, 0, 0), top, .045, .03, 3, k), '#6f8a45', r)
        if open_:
            for j in range(4):
                a = 2 * math.pi * j / 4 + k
                g.leaf(top, top + [math.cos(a) * .55, .35, math.sin(a) * .55], .55, '#d8402a' if j % 2 else '#c8362a', r, fold=.5)
            g.hull(ellipsoid(top + [0, .08, 0], (.1, .1, .1), 1, 5), '#2a2420', None)
        else:
            g.hull(ellipsoid(top + [0, .12, 0], (.12, .2, .12), 1, 5, r, .05), '#7d9a52', r)
    for k in range(5):
        a = 2 * math.pi * k / 5
        g.leaf((0, .05, 0), (math.cos(a) * 1.1, .5, math.sin(a) * 1.1), .35, '#7d9a52', r, fold=.3)
    return m


@model
def orquidia_piramidal():
    """Orquídia piramidal (Anacamptis pyramidalis; fitxa «caputxina»), 3,5 G."""
    m, r = Model('orquidia_piramidal'), R(31)
    g = m.node('planta')
    g.hull(tube((0, 0, 0), (.05, 3.0, 0), .05, .035, 4), '#6f8a45', r)
    for k in range(4):
        a = 2 * math.pi * k / 4 + .4
        g.leaf((0, .05 + k * .2, 0), (math.cos(a) * 1.0, 1.2 + k * .3, math.sin(a) * 1.0), .3, '#7d9a52', r, fold=.25)
    for i in range(7):
        y = 2.4 + i * .17
        rad = .38 * (1 - i / 8)
        cnt = max(3, 7 - i)
        for k in range(cnt):
            a = 2 * math.pi * k / cnt + i * .5
            p = np.array([.05 + math.cos(a) * rad, y, math.sin(a) * rad])
            g.hull(ellipsoid(p, (.09, .07, .09), 1, 4, r, .1), ['#d86a9a', '#e08aac', '#c85a8a'][(i + k) % 3], r)
    return m


@model
def espiga():
    """Espiga de cereal (blat), 9 G."""
    m, r = Model('espiga'), R(32)
    g = m.node('planta')
    top = np.array([.3, 6.2, 0])
    g.hull(tube((0, 0, 0), top, .07, .05, 4), '#BDAB74', r)
    for k in range(2):
        a = k * 3.1 + .3
        g.leaf((0, 1.2 + k * 1.2, 0), (math.cos(a) * 1.6, 3 + k * 1.2, math.sin(a) * 1.6), .3, '#c8b680', r, fold=.2)
    for i in range(9):
        for sx in (-1, 1):
            p = top + [sx * .16, .2 + i * .27, 0]
            g.hull(ellipsoid(p, (.13, .22, .12), 1, 4, r, .06), '#d4bd7c', r)
            g.hull(tube(p + [0, .15, 0], p + [sx * .3, 1.0, 0], .015, .005, 3), '#c9b27a', None)
    g.hull(tube(top + [0, 2.5, 0], top + [0, 3.4, 0], .02, .005, 3), '#c9b27a', None)
    return m


@model
def lliri_groc():
    """Lliri groc (Iris pseudacorus), 6 G."""
    m, r = Model('lliri_groc'), R(33)
    g = m.node('planta')
    for k in range(8):
        a = 2 * math.pi * k / 8 + r.uniform(-.2, .2)
        g.leaf((math.cos(a) * .15, 0, math.sin(a) * .15), (math.cos(a) * 1.4, r.uniform(4, 5.5), math.sin(a) * 1.4), .45, ['#7a8f4a', '#87945B'][k % 2], r, fold=.15)
    for k, (h, dx) in enumerate(((5.6, .2), (4.8, -.5))):
        top = np.array([dx, h, .2])
        g.hull(tube((0, 0, 0), top, .05, .04, 4), '#7a8f4a', r)
        for j in range(3):
            a = 2 * math.pi * j / 3 + k
            g.leaf(top, top + [math.cos(a) * .7, -.35, math.sin(a) * .7], .5, '#e8c440', r, fold=.4)
            g.leaf(top, top + [math.cos(a + 1.05) * .35, .55, math.sin(a + 1.05) * .35], .3, '#f0d460', r, fold=.4)
    return m


@model
def espigol():
    """Mata d'espígol (Lavandula), 4 G."""
    m, r = Model('espigol'), R(34)
    g = m.node('mata')
    g.hull(ellipsoid((0, .7, 0), (1.3, .8, 1.3), 2, 7, r, .15), '#8a9b70', r)
    for k in range(22):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, .9)
        b = np.array([math.cos(a) * d, .8, math.sin(a) * d])
        tip = b + [math.cos(a) * r.uniform(.3, 1), r.uniform(2.2, 3.2), math.sin(a) * r.uniform(.3, 1)]
        g.hull(tube(b, tip, .025, .02, 3), '#8a9b70', None)
        g.hull(tube(tip - (tip - b) * .18, tip + (tip - b) * .02, .09, .05, 4, k), ['#8a6aa8', '#7a5a98', '#9a7ab8'][k % 3], r)
    return m


@model
def gespa():
    """Mata d'herba en tires plegades, 1,5 G."""
    m, r = Model('gespa'), R(35)
    g = m.node('mata')
    for k in range(16):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, .4)
        b = np.array([math.cos(a) * d, 0, math.sin(a) * d])
        h = r.uniform(.9, 1.6)
        out = np.array([math.cos(a), 0, math.sin(a)]) * r.uniform(.3, .8)
        path = [b, b + out * .3 + [0, h * .5, 0], b + out + [0, h, 0]]
        g.strip(path, .22, ['#8ea056', '#7d9a52', '#a4b06a'][k % 3], r, up=(math.cos(a + 1.57), 0, math.sin(a + 1.57)))
    return m


# =====================================================================
# ESCENARIS I OBJECTES
# =====================================================================
@model
def masia():
    """Masia catalana amb teulada a dues aigües, 60 G d'amplada."""
    m, r = Model('masia'), R(40)
    WA, CO, RO, RO2, WD, WI, SH = '#e4d9bd', '#c8bca0', '#b4643c', '#a85a34', '#7a5536', '#4a3a30', '#6d805e'
    W, D, H = 30, 20, 22
    b = m.node('cos')
    b.hull(box((0, H / 2, 0), (W, H, D)), WA, r, .03)
    b.hull([(-W / 2, H, -D / 2), (W / 2, H, -D / 2), (-W / 2, H, D / 2), (W / 2, H, D / 2), (-W / 2, H + 9, 0), (W / 2, H + 9, 0)], WA, r, .03)
    for sx in (1, -1):
        for sz in (1, -1):
            for k in range(6):
                b.hull(box((sx * (W / 2 - .9), 1.8 + k * 3.6, sz * (D / 2 - .9)), (2.0, 3.2, 2.0)) + [sx * .15, 0, sz * .15], CO, r)
    roof = m.node('teulada', (0, H, 0))
    for sz in (1, -1):
        pts = [(-W / 2 - 1.5, -.6, sz * (D / 2 + 1.5)), (W / 2 + 1.5, -.6, sz * (D / 2 + 1.5)), (-W / 2 - 1.5, 9.3, 0), (W / 2 + 1.5, 9.3, 0)]
        pts = np.array(pts)
        roof.hull(np.vstack([pts, pts + [0, .9, 0]]), RO if sz > 0 else RO2, r, .03)
        for k in range(9):
            x = -W / 2 + k * W / 8
            roof.hull(tube((x, .4, sz * (D / 2 + 1.4)), (x, 10.1, 0), .35, .35, 3, .5), '#9a4e2c', None)
    roof.hull(box((6, 11, 2), (2.4, 5, 2.4)), WA, r)
    roof.hull(box((6, 13.8, 2), (3, .6, 3)), RO2, r)
    f = m.node('façana', (0, 0, D / 2))
    f.hull([(-2.6, 0, 0), (2.6, 0, 0), (-2.6, 6, 0), (2.6, 6, 0), (0, 8, 0), (-1.8, 7.5, 0), (1.8, 7.5, 0), (-2.6, 0, .4), (2.6, 0, .4), (0, 8, .4), (-2.6, 6, .4), (2.6, 6, .4)], WD, r)
    for (x, y) in ((-9.5, 7), (9.5, 7), (-9.5, 15.5), (0, 15.5), (9.5, 15.5)):
        f.hull(box((x, y, .15), (2.6, 3.8, .3)), WI, r)
        for sx in (1, -1):
            f.hull(box((x + sx * 2.1, y, .3), (1.5, 3.9, .25)), SH, r)
        f.hull(box((x, y - 2.1, .5), (3.2, .35, .9)), CO, r)
    f.hull([(-1.4, 18.8, .1), (1.4, 18.8, .1), (0, 20.4, .1), (-1.4, 18.8, .4), (1.4, 18.8, .4), (0, 20.4, .4)], WI, r)
    s = m.node('banc', (-6, 0, D / 2 + 1.5))
    s.hull(box((0, .9, 0), (5, .5, 1.4)), CO, r)
    return m


@model
def pou():
    """Pou de pedra amb teuladeta i corriola, 8 G."""
    m, r = Model('pou'), R(41)
    g = m.node('pou')
    g.hull(np.vstack([ring((0, 0, 0), 2.2, 2.2, 9), ring((0, 2.2, 0), 2.1, 2.1, 9, .2)]), '#b4aa8d', r, .06)
    g.hull(np.vstack([ring((0, 2.2, 0), 2.35, 2.35, 9), ring((0, 2.6, 0), 2.35, 2.35, 9)]), '#c8bca0', r)
    g.poly(ring((0, 2.65, 0), 1.7, 1.7, 9)[::-1], '#344D60', None)
    for sx in (1, -1):
        g.hull(tube((sx * 1.9, 2.4, 0), (sx * 1.9, 6.8, 0), .2, .18, 4), '#8a6a44', r)
    g.hull(tube((-2.1, 6.0, 0), (2.1, 6.0, 0), .12, .12, 5), '#7a5a3a', r)
    g.hull(tube((-.25, 6.0, 0), (.25, 6.0, 0), .5, .5, 8), '#6a4a2e', r)
    g.hull([(-2.6, 6.6, -1.8), (2.6, 6.6, -1.8), (-2.6, 6.6, 1.8), (2.6, 6.6, 1.8), (-2.6, 8.2, 0), (2.6, 8.2, 0), (-2.6, 6.9, -1.8), (2.6, 6.9, -1.8)], '#b4643c', r)
    g.hull(tube((0, 5.6, 0), (0, 3.6, 0), .02, .02, 3), '#c8b48a', None)
    g.hull(np.vstack([ring((0, 2.9, 0), .45, .45, 7), ring((0, 3.7, 0), .55, .55, 7)]), '#7a7a74', r)
    return m


@model
def moli_vent():
    """Molí de vent blau i groc, 70 G. Les aspes són el node «aspes» (es poden fer girar)."""
    m, r = Model('moli_vent'), R(42)
    t = m.node('torre')
    t.hull(np.vstack([ring((0, 0, 0), 10, 10, 10), ring((0, 42, 0), 6.5, 6.5, 10, .15)]), '#e4d9bd', r, .03)
    t.hull(np.vstack([ring((0, 42, 0), 7.2, 7.2, 10), ring((0, 43.2, 0), 7.2, 7.2, 10)]), '#c8bca0', r)
    t.hull(np.vstack([ring((0, 43, 0), 7.4, 7.4, 10), [(0, 55, 0)]]), '#4f7aa8', r, .05)
    t.hull([(-2.2, 0, 9.7), (2.2, 0, 9.7), (-2.2, 7, 9.5), (2.2, 7, 9.5), (0, 9, 9.4), (-2.2, 0, 10.3), (2.2, 0, 10.3), (0, 9, 10.0)], '#4f7aa8', r)
    for (y, z) in ((20, 8.9), (32, 7.6)):
        t.hull(box((0, y, z), (2.2, 3.2, .6)), '#4a3a30', r)
        t.hull(box((0, y - 1.9, z + .2), (2.8, .4, .8)), '#4f7aa8', r)
    t.hull(tube((0, 46, 6), (0, 46, 9.5), .7, .6, 6), '#7a5536', r)
    a = m.node('aspes', (0, 46, 9.8))
    a.hull(np.vstack([ring((0, 0, 0), 1.6, 1.6, 8).dot(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])) + [0, 0, -.6],
                      ring((0, 0, 0), 1.6, 1.6, 8).dot(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])) + [0, 0, .6]]), '#4f7aa8', r)
    for k in range(4):
        ang = math.pi / 4 + k * math.pi / 2
        d = np.array([math.cos(ang), math.sin(ang), 0])
        side = np.array([-math.sin(ang), math.cos(ang), 0])
        a.hull(tube(d * 1.2, d * 24, .35, .25, 4), '#7a5536', r)
        p0, p1 = d * 5, d * 24
        sail = [p0, p1, p1 + side * 5, p0 + side * 4]
        a.poly(np.array(sail) + [0, 0, .25], '#e8c440', r)
        for j in range(5):
            q = d * (6 + j * 3.6)
            a.hull(tube(q, q + side * (4.1 + j * .2), .12, .12, 3), '#7a5536', None)
    return m


@model
def tanca():
    """Tram de tanca de fusta (la granota hi passa per sota), 12 G."""
    m, r = Model('tanca'), R(43)
    g = m.node('tanca')
    for k, x in enumerate((-5.6, 0, 5.6)):
        g.hull(tube((x, 0, 0), (x + r.uniform(-.1, .1), 4.6, 0), .38, .32, 5, k), '#8a6a44', r)
        g.hull([(x - .32, 4.6, -.3), (x + .32, 4.6, -.3), (x - .32, 4.6, .3), (x + .32, 4.6, .3), (x, 5.0, 0)], '#7a5a3a', r)
    for y in (2.4, 3.9):
        g.hull(box((0, y, .4), (12.4, .45, .25)), '#9a7a52', r)
    g.hull(tube((-5.6, 2.4, .5), (0, 3.9, .5), .14, .14, 4), '#9a7a52', r)
    return m


def rock(name, seed, size, moss=False):
    m, r = Model(name), R(seed)
    g = m.node('roca')
    pts = ellipsoid((0, size[1] * .45, 0), (size[0] / 2, size[1] / 2, size[2] / 2), 2, 6, r, .25)
    pts[:, 1] = np.maximum(pts[:, 1], 0)
    g.hull(pts, '#a8a08a', r, .07, top_light=.35)
    if moss:
        top = pts[pts[:, 1] > size[1] * .6]
        for k in range(4):
            c = top[r.integers(len(top))] * [.8, 1, .8]
            g.hull(ellipsoid(c, (size[0] * .2, size[1] * .07, size[2] * .2), 1, 5, r, .2), ['#7d9a52', '#6d805e', '#8ea056'][k % 3], r)
    return m


@model
def roca():
    """Roca polièdrica amb la cara de dalt més clara, 4 G."""
    return rock('roca', 50, (4, 2.6, 3.4))


@model
def roca_molsa():
    """Roca amb molsa, 5 G."""
    return rock('roca_molsa', 51, (5, 3.0, 4.2), moss=True)


@model
def llosa():
    """Llosa de pas plana, 3 G."""
    m, r = Model('llosa'), R(52)
    g = m.node('llosa')
    p = ring((0, 0, 0), 1.5, 1.2, 7, .3) * [1, 1, 1]
    p = p * (1 + r.uniform(-.15, .15, p.shape)) * [1, 0, 1]
    g.hull(np.vstack([p, p * [.95, 1, .95] + [0, .35, 0]]), '#b4aa8d', r, .06, top_light=.3)
    return m


@model
def tronc_caigut():
    """Tronc caigut amb molsa, 14 G de llargada."""
    m, r = Model('tronc_caigut'), R(53)
    g = m.node('tronc')
    a, b = np.array([-7, 1.0, 0]), np.array([7, 1.3, .4])
    g.hull(tube(a, b, 1.1, .95, 7), '#7d5c3c', r, .08)
    g.poly(tube(a, a + [.01, 0, 0], 1.05, 1.05, 7)[::2], '#c8a878', r)
    g.hull(np.vstack([tube(b, b + [.4, 0, 0], .9, .2, 7), [b + [1.0, .3, .2], b + [.8, -.2, -.3]]]), '#c8a878', r)
    g.hull(tube(a + [3, 0, 0], a + [4.5, 2.6, -1.0], .3, .15, 4), '#6e5034', r)
    for k in range(4):
        c = a + (b - a) * r.uniform(.1, .9) + [0, .95, 0]
        g.hull(ellipsoid(c, (1.2, .18, .7), 1, 5, r, .2), ['#7d9a52', '#6d805e'][k % 2], r)
    return m


@model
def cami():
    """Tram de camí de terra amb roderes i herba als marges, 20 G de llargada."""
    m, r = Model('cami'), R(54)
    g = m.node('cami')
    L, W = 20, 7
    xs = np.linspace(-L / 2, L / 2, 7)
    zs = [-W / 2, -1.8, -1.2, 1.2, 1.8, W / 2]
    for i in range(len(xs) - 1):
        for j in range(len(zs) - 1):
            col = '#8C7457' if j in (1, 3) else '#AD916A'
            y0, y1 = (-.06 if j in (1, 3) else 0), 0
            a, b = (xs[i], y0, zs[j]), (xs[i + 1], y0, zs[j])
            c, d = (xs[i + 1], y0, zs[j + 1]), (xs[i], y0, zs[j + 1])
            g.tri(a, c, b, col, r, .07)
            g.tri(a, d, c, col, r, .07)
    for k in range(14):
        sz = (W / 2 + .3) * (1 if k % 2 else -1)
        x = r.uniform(-L / 2, L / 2)
        for j in range(3):
            an = r.uniform(0, 2 * math.pi)
            g.leaf((x, 0, sz), (x + math.cos(an) * .4, r.uniform(.6, 1.1), sz + math.sin(an) * .4), .25, '#8ea056', r, fold=.3)
    return m


@model
def marge():
    """Marge de terra amb estrats i herba a dalt, 20 G de llargada."""
    m, r = Model('marge'), R(55)
    g = m.node('marge')
    cols = ['#8C7457', '#A28A68', '#AD916A', '#B4AA8D']
    y = 0
    for k, h in enumerate((1.6, 1.3, 1.5, 1.1)):
        back = 2.2 + k * .9
        pts = []
        for x in np.linspace(-10, 10, 6):
            pts += [(x, y, -6), (x, y + h, -6), (x, y, -back + r.uniform(-.2, .2)), (x, y + h, -back - .5 + r.uniform(-.2, .2))]
        g.hull(pts, cols[k], r, .06)
        y += h
    for k in range(20):
        x = r.uniform(-9.5, 9.5)
        an = r.uniform(0, 2 * math.pi)
        g.leaf((x, y, -6.3 + 6 * .0), (x + math.cos(an) * .5, y + r.uniform(.8, 1.4), -6.3 + math.sin(an) * .5), .3, '#8ea056', r, fold=.3)
    g.hull(box((0, y + .05, -9), (20, .1, 6)), '#87945B', r)
    return m


@model
def muntanya_fons():
    """Serralada de paper per al fons dels escenaris, 200 G d'amplada."""
    m, r = Model('muntanya_fons'), R(56)
    g = m.node('muntanyes')
    for k, (x, h, w, col) in enumerate(((-60, 55, 70, '#87945B'), (-5, 80, 85, '#7f976b'), (55, 62, 75, '#8a9b70'), (95, 40, 50, '#87945B'), (-95, 38, 45, '#8a9b70'))):
        base = ring((x, 0, 0), w / 2, w / 3, 7, r.uniform(0, 1))
        ridge = [(x + r.uniform(-8, 8), h, r.uniform(-4, 4)), (x - w * .18, h * .7, 0), (x + w * .2, h * .75, r.uniform(-3, 3))]
        g.hull(np.vstack([base, ridge]), col, r, .1, top_light=.12)
    return m


@model
def bassa():
    """Base de diorama de la bassa: aigua de triangles de paper i vora de cartolina sorra, 30 G."""
    m, r = Model('bassa'), R(57)
    shore = m.node('vora')
    n = 14
    outer = ring((0, 0, 0), 15, 13, n)
    inner = ring((0, .5, 0), 11.5, 9.5, n, .1)
    for k in range(n):
        a, b = outer[k], outer[(k + 1) % n]
        c, d = inner[(k + 1) % n], inner[k]
        shore.tri(a, c, b, '#BAAC80', r, .08)
        shore.tri(a, d, c, '#BAAC80', r, .08)
        shore.tri(a + [0, -.8, 0], a, b, '#AD916A', r, .05)
        shore.tri(a + [0, -.8, 0], b, b + [0, -.8, 0], '#AD916A', r, .05)
    water = m.node('aigua', (0, .35, 0))
    w_in = ring((0, 0, 0), 11.6, 9.6, n, .1)
    mid = ring((0, 0, 0), 6, 5, n // 2, .3)
    pts = np.vstack([w_in, mid, [(0, 0, 0)]])
    from scipy.spatial import Delaunay
    tri = Delaunay(pts[:, [0, 2]])
    for s in tri.simplices:
        a, b, c = pts[s]
        if np.cross(b - a, c - a)[1] < 0:
            b, c = c, b
        water.tri(a, b, c, ['#8FAE9C', '#8BAAA0', '#7C9F98', '#9ab8a8'][r.integers(4)], r, .03)
    for k in range(5):
        an = r.uniform(0, 2 * math.pi)
        p = np.array([math.cos(an) * 12.8, .5, math.sin(an) * 10.8])
        shore.hull(ellipsoid(p, (1.0, .6, .8), 1, 5, r, .25), '#a8a08a', r, top_light=.3)
    return m


def main(names):
    os.makedirs(OUT, exist_ok=True)
    for name in names or MODELS:
        mdl = MODELS[name]()
        path = os.path.join(OUT, name + '.glb')
        mdl.save(path)
        lo, hi = mdl.bounds()
        size = hi - lo
        print(f'{name:22s} {mdl.root.count():5d} tri  mida {size[0]:6.2f} x {size[1]:6.2f} x {size[2]:6.2f}  {os.path.getsize(path)//1024} KB')


if __name__ == '__main__':
    main(sys.argv[1:])
