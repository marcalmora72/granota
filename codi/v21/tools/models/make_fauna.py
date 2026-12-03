#!/usr/bin/env python3
"""Fauna de paper nova per a Perezigami (GLB a assets/glb_nous/).

Blauet, cigne, colom, aneguet, conill, esquirol, llangardaix ocel·lat, eriçó fosc, gat, gos, corb i guineu,
amb el mateix kit d'origami que els models de make_models.py (cares planes,
color per cara, paper mat). Les parts que es mouen són nodes amb nom:
cap, cua, ala.L/ala.R, pota.DL/DR/TL/TR, orella.L/orella.R.

Unitat: 1 = granota adulta. Davant cap a +Z, origen a terra. El joc reescala
cada model amb makeImported(nom, mida), així que aquí només compten les proporcions.
Ús: python3 tools/models/make_fauna.py [nom ...]
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Model, ellipsoid, box, tube

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'glb_nous')
MODELS = {}
EYE, SHINE = '#1e1a18', '#f4eedc'


def model(fn):
    MODELS[fn.__name__] = fn
    return fn


def R(seed):
    return np.random.default_rng(seed)


def eyes(node, x, y, z, r, color=EYE, ring=None):
    for sx in (1, -1):
        if ring:
            node.hull(ellipsoid((sx * x, y, z), (r * 1.35, r * 1.35, r * .8), 1, 5), ring, None)
        node.hull(ellipsoid((sx * (x + r * .25), y, z + r * .2), (r, r, r * .8), 1, 5), color, None)
        node.hull(ellipsoid((sx * (x + r * .55), y + r * .35, z + r * .55), (r * .3, r * .3, r * .3), 1, 4), SHINE, None)


def quad_legs(m, r, pos, top, length, r0, r1, color, paw=None, paw_len=0.0):
    """Quatre potes: pos = [(nom, x, z)], cada una penja de l'altura top."""
    for name, x, z in pos:
        l = m.node(name, (x, top, z))
        l.hull(tube((0, 0, 0), (0, -length, .02), r0, r1, 5, .3), color, r)
        if paw:
            l.hull(ellipsoid((0, -length + r1 * .4, .03 + paw_len * .3), (r1 * 1.25, r1 * .7, r1 * 1.25 + paw_len), 1, 5), paw, r)


# =====================================================================
# OCELLS
# =====================================================================
@model
def blauet():
    """Blauet (Alcedo atthis): cap gros, bec llarg de punyal, cua curta, potes vermelles."""
    m, r = Model('blauet'), R(21)
    BL, TU, OR, WH, DK, LG = '#2f7fc0', '#4cc0d8', '#e07a2e', '#f2ece0', '#1f4f88', '#e0503a'
    body = m.node('cos')
    body.hull(ellipsoid((0, .5, -.02), (.22, .23, .36), 3, 7, r, .04), BL, r)
    body.hull(ellipsoid((0, .42, .05), (.2, .18, .3), 2, 6, r, .03), OR, r)
    body.hull([(-.05, .64, -.1), (.05, .64, -.1), (0, .7, .1), (0, .66, -.34), (-.04, .58, -.3), (.04, .58, -.3)], TU, r)
    head = m.node('cap', (0, .74, .24))
    head.hull(ellipsoid((0, 0, 0), (.19, .18, .2), 2, 7, r, .03), BL, r)
    head.hull(ellipsoid((0, -.07, .06), (.16, .1, .13), 2, 6, r, .02), OR, r)
    for sx in (1, -1):
        head.hull([(sx * .12, -.02, .02), (sx * .19, -.04, -.05), (sx * .17, -.1, .1), (sx * .1, -.08, .12)], OR, r)
        head.hull([(sx * .1, -.1, -.08), (sx * .18, -.09, -.14), (sx * .15, -.16, -.02), (sx * .08, -.15, -.04)], WH, r)
    head.hull([(0, -.12, .12), (-.06, -.1, .08), (.06, -.1, .08), (0, -.16, .02)], WH, r)
    head.hull([(-.045, .0, .15), (.045, .0, .15), (-.04, -.07, .15), (.04, -.07, .15), (0, -.03, .55), (0, -.045, .54)], '#2a2a2a', r)
    eyes(head, .12, .03, .1, .035)
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .19, .56, .06))
        w.hull([(0, .07, .14), (sx * .05, -.06, .12), (sx * .06, -.1, -.2), (0, .0, -.34), (sx * .02, .09, -.05)], DK, r)
        w.hull([(sx * .055, -.02, .05), (sx * .065, -.06, -.12), (sx * .06, .02, -.1), (sx * .058, .04, .02)], TU, r, .02)
    tail = m.node('cua', (0, .52, -.36))
    tail.hull([(-.06, .02, 0), (.06, .02, 0), (0, .05, 0), (-.07, -.03, -.2), (.07, -.03, -.2), (0, .0, -.22)], DK, r)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .07, .28, .04))
        l.hull(tube((0, .02, 0), (0, -.2, .02), .022, .016, 4), LG, None)
        for a in (-.45, 0, .45):
            l.hull(tube((0, -.2, .02), (math.sin(a) * .07, -.2, .02 + math.cos(a) * .07), .012, .007, 3), LG, None)
    return m


@model
def corb():
    """Corb (Corvus corax): negre, bec fort, cua en falca."""
    m, r = Model('corb'), R(22)
    BK, BK2, BK3, BE = '#2a2a30', '#34343c', '#1f1f25', '#1a1a1e'
    body = m.node('cos')
    body.hull(ellipsoid((0, .62, -.05), (.26, .28, .48), 3, 7, r, .04), BK, r)
    body.hull(ellipsoid((0, .55, .14), (.22, .22, .26), 2, 6, r, .03), BK2, r)
    head = m.node('cap', (0, .96, .36))
    head.hull(ellipsoid((0, 0, 0), (.17, .17, .2), 2, 7, r, .03), BK, r)
    head.hull([(-.06, -.02, .14), (.06, -.02, .14), (0, .05, .14), (0, -.08, .14), (0, -.02, .44), (0, -.07, .4)], BE, r)
    head.hull([(0, -.1, .02), (-.08, -.12, -.06), (.08, -.12, -.06), (0, -.2, -.02)], BK3, r)
    eyes(head, .11, .04, .1, .03, '#141414')
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .23, .7, .08))
        w.hull([(0, .09, .18), (sx * .06, -.08, .14), (sx * .07, -.12, -.3), (0, .02, -.6), (sx * .02, .12, -.1)], BK2, r)
        w.hull([(sx * .05, -.06, -.3), (sx * .06, -.1, -.45), (0, -.02, -.66), (sx * .03, .0, -.5)], BK3, r)
    tail = m.node('cua', (0, .6, -.5))
    tail.hull([(-.08, .03, 0), (.08, .03, 0), (0, .06, 0), (-.14, -.06, -.36), (.14, -.06, -.36), (0, -.02, -.42)], BK3, r)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .09, .34, .06))
        l.hull(tube((0, .02, 0), (0, -.32, .02), .028, .02, 4), '#2a2a2a', None)
        for a in (-.5, 0, .5):
            l.hull(tube((0, -.32, .02), (math.sin(a) * .1, -.32, .02 + math.cos(a) * .1), .014, .008, 3), '#2a2a2a', None)
        l.hull(tube((0, -.32, .02), (0, -.32, -.08), .014, .008, 3), '#2a2a2a', None)
    return m


@model
def cigne():
    """Cigne mut (Cygnus olor): blanc, coll en S, bec taronja amb el tubercle negre. Nedant."""
    m, r = Model('cigne'), R(31)
    WH, WH2, WH3, OR, BK = '#f6f2ea', '#ece6da', '#e2dccf', '#e8862a', '#1e1c1c'
    body = m.node('cos')
    body.hull(ellipsoid((0, .3, -.05), (.42, .3, .7), 3, 8, r, .03), WH, r, top_light=.05)
    body.hull([(-.3, .1, .5), (.3, .1, .5), (0, .02, .62), (-.34, .05, -.2), (.34, .05, -.2), (0, .0, -.4)], WH3, r)
    # coll en S: tres trams de tub
    neck = [(0, .42, .45), (0, .72, .62), (0, 1.05, .56), (0, 1.32, .46)]
    for i, (a, b) in enumerate(zip(neck[:-1], neck[1:])):
        body.hull(tube(a, b, .13 - i * .025, .11 - i * .025, 6, .2), [WH, WH2][i % 2], r)
    head = m.node('cap', (0, 1.36, .48))
    head.hull(ellipsoid((0, 0, .02), (.1, .1, .15), 2, 6, r, .02), WH, r)
    head.hull([(-.045, .02, .12), (.045, .02, .12), (0, .07, .1), (-.04, -.05, .13), (.04, -.05, .13), (0, -.04, .42), (0, -.06, .4)], OR, r)
    head.hull(ellipsoid((0, .05, .13), (.04, .045, .045), 1, 5), BK, None)
    head.hull([(-.06, .0, .1), (.06, .0, .1), (0, -.06, .14), (0, .04, .16)], BK, None)
    eyes(head, .085, .02, .07, .02, '#141414')
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .3, .42, .12))
        w.hull([(0, .12, .25), (sx * .14, -.08, .2), (sx * .16, -.06, -.5), (sx * .02, .3, -.35), (0, .22, -.68), (sx * .1, .05, -.75)], WH2, r, top_light=.1)
        w.hull([(sx * .02, .3, -.35), (sx * .05, .38, -.1), (0, .16, .1), (sx * .1, .18, -.4)], WH, r)
    tail = m.node('cua', (0, .4, -.72))
    tail.hull([(-.12, .0, .05), (.12, .0, .05), (0, .06, .05), (-.08, .1, -.22), (.08, .1, -.22), (0, .16, -.26)], WH3, r)
    return m


@model
def colom():
    """Colom roquer (Columba livia): gris, coll irisat, dues barres fosques a l'ala, potes roses."""
    m, r = Model('colom'), R(32)
    GR, GR2, GRL, GN, PU, DK, PK = '#8f8d98', '#7d7a88', '#a8a6b0', '#5f8a6a', '#7a5a8a', '#3a3a44', '#c86a6a'
    body = m.node('cos')
    body.hull(ellipsoid((0, .52, -.04), (.26, .27, .44), 3, 7, r, .04), GR, r)
    body.hull(ellipsoid((0, .5, .14), (.24, .24, .28), 2, 6, r, .03), GRL, r)
    body.hull(ellipsoid((0, .78, .2), (.16, .14, .16), 2, 6, r, .03), PU, r)
    for sx in (1, -1):
        body.hull([(sx * .1, .84, .18), (sx * .17, .74, .14), (sx * .15, .7, .3), (sx * .07, .8, .3)], GN, r)
    head = m.node('cap', (0, .9, .28))
    head.hull(ellipsoid((0, 0, 0), (.13, .13, .15), 2, 6, r, .03), GR2, r)
    head.hull([(-.035, -.01, .12), (.035, -.01, .12), (0, .03, .12), (0, -.04, .12), (0, -.02, .25)], '#3a3436', r)
    head.hull([(-.03, .03, .12), (.03, .03, .12), (0, .05, .1), (0, .03, .16)], '#eeeae2', None)
    eyes(head, .085, .03, .06, .025, '#a8401c', ring='#e8a040')
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .24, .6, .06))
        w.hull([(0, .08, .16), (sx * .06, -.08, .12), (sx * .07, -.12, -.28), (0, .02, -.52), (sx * .02, .1, -.08)], GRL, r)
        for z in (-.08, -.2):
            w.hull([(sx * .065, .03, z), (sx * .072, -.07, z - .02), (sx * .072, -.06, z - .07), (sx * .065, .04, z - .05), (sx * .08, -.02, z - .035)], DK, None)
        w.hull([(sx * .04, -.02, -.34), (sx * .05, -.08, -.42), (0, .0, -.56), (sx * .02, .02, -.44)], '#4a4a54', r)
    tail = m.node('cua', (0, .5, -.46))
    tail.hull([(-.08, .03, 0), (.08, .03, 0), (0, .06, 0), (-.1, -.04, -.3), (.1, -.04, -.3), (0, -.02, -.32)], GR2, r)
    tail.hull([(-.1, -.035, -.26), (.1, -.035, -.26), (-.1, -.04, -.31), (.1, -.04, -.31), (0, -.01, -.33)], DK, None)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .08, .3, .06))
        l.hull(tube((0, .02, 0), (0, -.28, .02), .025, .018, 4), PK, None)
        for a in (-.5, 0, .5):
            l.hull(tube((0, -.28, .02), (math.sin(a) * .09, -.28, .02 + math.cos(a) * .09), .013, .008, 3), PK, None)
        l.hull(tube((0, -.28, .02), (0, -.28, -.07), .013, .008, 3), PK, None)
    return m


@model
def aneguet():
    """Aneguet: bola de plomissol groc, bec pla taronja, aletes curtes i peus palmats."""
    m, r = Model('aneguet'), R(33)
    YE, YE2, YE3, OR = '#f2c84b', '#f6dc7a', '#e8b83a', '#e8892e'
    body = m.node('cos')
    body.hull(ellipsoid((0, .42, -.02), (.3, .27, .38), 3, 7, r, .05), YE, r)
    body.hull(ellipsoid((0, .36, .08), (.26, .2, .28), 2, 6, r, .04), YE2, r)
    head = m.node('cap', (0, .78, .22))
    head.hull(ellipsoid((0, 0, 0), (.22, .21, .21), 2, 7, r, .04), YE, r)
    head.hull(ellipsoid((0, .12, -.04), (.12, .1, .12), 1, 6, r, .04), YE3, r)
    head.hull([(-.08, -.04, .15), (.08, -.04, .15), (-.07, .0, .15), (.07, .0, .15), (-.07, -.05, .34), (.07, -.05, .34), (-.06, -.02, .33), (.06, -.02, .33)], OR, r)
    eyes(head, .13, .05, .12, .035)
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .27, .5, .0))
        w.hull([(0, .06, .1), (sx * .07, -.06, .06), (sx * .06, -.08, -.2), (0, .02, -.26), (sx * .03, .08, -.05)], YE3, r)
    tail = m.node('cua', (0, .48, -.38))
    tail.hull([(-.06, .0, .04), (.06, .0, .04), (0, .05, .04), (0, .1, -.1), (-.03, .03, -.08), (.03, .03, -.08)], YE3, r)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .1, .2, .04))
        l.hull(tube((0, .04, 0), (0, -.16, .02), .03, .024, 4), OR, None)
        l.poly([(0, -.17, -.01), (sx * .1, -.19, .14), (0, -.19, .17), (-sx * .1, -.19, .14)], OR, r)
        l.poly([(0, -.165, -.01), (-sx * .1, -.185, .14), (0, -.185, .17), (sx * .1, -.185, .14)], OR, r)
    return m


# =====================================================================
# MAMÍFERS
# =====================================================================
@model
def conill():
    """Conill (Oryctolagus cuniculus): ajupit, orelles llargues, cua blanca."""
    m, r = Model('conill'), R(23)
    BR, BR2, BE, WH, PK = '#9a8670', '#8a765f', '#ded2bc', '#f4eee2', '#d8a898'
    body = m.node('cos')
    body.hull(ellipsoid((0, .62, -.15), (.42, .5, .62), 3, 7, r, .04), BR, r)
    body.hull(ellipsoid((0, .5, .2), (.32, .36, .3), 2, 6, r, .03), BR2, r)
    body.hull(ellipsoid((0, .4, .12), (.24, .22, .34), 2, 6, r, .03), BE, r)
    for sx in (1, -1):  # cuixes
        body.hull(ellipsoid((sx * .3, .42, -.38), (.16, .3, .34), 2, 6, r, .04), BR2, r)
    head = m.node('cap', (0, .98, .42))
    head.hull(ellipsoid((0, 0, 0), (.26, .27, .3), 2, 7, r, .03), BR, r)
    head.hull(ellipsoid((0, -.08, .2), (.15, .13, .14), 2, 6, r, .02), BE, r)
    head.hull(ellipsoid((0, -.03, .32), (.04, .03, .03), 1, 4), PK, None)
    eyes(head, .17, .06, .14, .045)
    for side, sx in (('orella.L', 1), ('orella.R', -1)):
        e = m.node(side, (sx * .1, 1.2, .36))
        e.hull([(0, 0, .05), (sx * .1, 0, .0), (0, 0, -.06), (sx * .1, .62, -.12), (sx * .17, .58, -.08), (sx * .13, .66, -.1)], BR, r)
        e.hull([(sx * .03, .06, .045), (sx * .1, .05, .01), (sx * .12, .55, -.07), (sx * .09, .5, -.06)], PK, r, .02)
    tail = m.node('cua', (0, .62, -.74))
    tail.hull(ellipsoid((0, 0, -.05), (.13, .13, .11), 1, 5, r, .08), WH, r)
    quad_legs(m, r, [('pota.DL', .16, .26), ('pota.DR', -.16, .26)], .38, .36, .07, .055, BR2, BE, .04)
    for name, sx in (('pota.TL', 1), ('pota.TR', -1)):
        l = m.node(name, (sx * .3, .16, -.28))
        l.hull(ellipsoid((0, -.07, .12), (.11, .09, .28), 1, 5, r, .04), BR2, r)
    return m


@model
def esquirol():
    """Esquirol (Sciurus vulgaris): vermellós, cua enorme enlaire, plomalls a les orelles."""
    m, r = Model('esquirol'), R(24)
    RD, RD2, CR, DK = '#b8642e', '#a3542a', '#efe2c8', '#8a4422'
    body = m.node('cos')
    body.hull(ellipsoid((0, .62, -.05), (.3, .42, .38), 3, 7, r, .04), RD, r)
    body.hull(ellipsoid((0, .6, .14), (.2, .32, .2), 2, 6, r, .03), CR, r)
    for sx in (1, -1):
        body.hull(ellipsoid((sx * .22, .34, -.14), (.13, .22, .26), 2, 6, r, .04), RD2, r)
    head = m.node('cap', (0, 1.08, .2))
    head.hull(ellipsoid((0, 0, 0), (.22, .21, .24), 2, 7, r, .03), RD, r)
    head.hull(ellipsoid((0, -.08, .17), (.12, .1, .11), 2, 6, r, .02), CR, r)
    head.hull(ellipsoid((0, -.04, .27), (.03, .025, .025), 1, 4), '#3a2620', None)
    eyes(head, .14, .05, .12, .042)
    for side, sx in (('orella.L', 1), ('orella.R', -1)):
        e = m.node(side, (sx * .11, 1.24, .14))
        e.hull([(0, 0, .04), (sx * .08, 0, -.02), (0, 0, -.05), (sx * .05, .2, -.03)], RD, r)
        e.hull([(sx * .04, .16, -.03), (sx * .07, .19, -.05), (sx * .06, .3, -.06), (sx * .02, .26, -.02)], DK, r)
    tail = m.node('cua', (0, .4, -.38))
    pts = [(0, 0, 0), (0, .35, -.3), (0, .85, -.32), (0, 1.25, -.12), (0, 1.38, .1)]
    for (a, b, w) in zip(pts[:-1], pts[1:], (.16, .22, .24, .18)):
        tail.hull(np.vstack([ellipsoid(a, (w * .7, w, w), 1, 5, r, .1), ellipsoid(b, (w * .7, w, w), 1, 5, r, .1)]), RD2, r)
    quad_legs(m, r, [('pota.DL', .12, .22), ('pota.DR', -.12, .22)], .48, .42, .05, .04, RD, CR, .03)
    for name, sx in (('pota.TL', 1), ('pota.TR', -1)):
        l = m.node(name, (sx * .22, .12, -.1))
        l.hull(ellipsoid((0, -.05, .1), (.08, .06, .22), 1, 5, r, .04), RD2, r)
    return m


@model
def erico():
    """Eriçó fosc (Erinaceus europaeus): bola de punxes, musell clar i nas negre."""
    m, r = Model('erico'), R(25)
    SP, SP2, FA, NO = '#6a4a32', '#82603f', '#d8b88a', '#2a2018'
    body = m.node('cos')
    body.hull(ellipsoid((0, .42, -.05), (.48, .38, .6), 3, 8, r, .03), SP, r)
    body.hull(ellipsoid((0, .26, .12), (.36, .2, .42), 2, 6, r, .03), FA, r)
    rng = R(250)
    for k in range(70):
        th, ph = rng.uniform(.1, 1.45), rng.uniform(0, 2 * math.pi)
        d = np.array([math.sin(th) * math.cos(ph) * .48, math.cos(th) * .38, math.sin(th) * math.sin(ph) * .6])
        if d[2] > .42 and d[1] < .25:
            continue
        base = np.array([0, .42, -.05]) + d * .92
        n = d / np.linalg.norm(d)
        tip = base + (n * .7 + np.array([0, .1, -.55])) * .32
        body.leaf(base, tip, .12, [SP, SP2][k % 2], rng, .35, up=tuple(n))
    head = m.node('cap', (0, .4, .52))
    head.hull([(-.2, .1, -.1), (.2, .1, -.1), (0, .2, -.1), (-.22, -.12, -.12), (.22, -.12, -.12), (0, -.15, -.1), (0, -.03, .38), (-.05, .0, .3), (.05, .0, .3)], FA, r)
    head.hull(ellipsoid((0, -.02, .39), (.055, .045, .045), 1, 5), NO, None)
    eyes(head, .11, .05, .1, .04)
    for sx in (1, -1):
        head.hull(ellipsoid((sx * .17, .14, -.05), (.06, .07, .03), 1, 4), '#b08a62', None)
    quad_legs(m, r, [('pota.DL', .2, .3), ('pota.DR', -.2, .3), ('pota.TL', .22, -.35), ('pota.TR', -.22, -.35)], .2, .2, .06, .05, FA, '#8a6a4a', .02)
    return m


def canid(name, seed, L, colors, ears, tail_kind, slim=1.0, extra=None):
    """Quadrúpede de musell llarg o curt (gos, gat, guineu)."""
    m, r = Model(name), R(seed)
    C, B, C2, NO, EAR, LEG, PAW = colors
    h = .9 * slim
    body = m.node('cos', (0, h + .25, 0))
    body.hull(ellipsoid((0, 0, 0), (.3 * slim, .3, L * .5), 3, 7, r, .04), C, r)
    body.hull(ellipsoid((0, -.12, .1), (.24 * slim, .2, L * .38), 2, 6, r, .03), B, r)
    body.hull(ellipsoid((0, .05, L * .38), (.27 * slim, .3, .26), 2, 6, r, .03), C2, r)
    head = m.node('cap', (0, h + .62, L * .5 + .12))
    head.hull(ellipsoid((0, 0, 0), (.28, .26, .27), 2, 7, r, .03), C, r)
    sn = .34 if name != 'gat' else .14
    head.hull([(-.13, -.02, .1), (.13, -.02, .1), (-.1, -.17, .08), (.1, -.17, .08), (0, .06, .12), (-.06, -.06, .1 + sn), (.06, -.06, .1 + sn), (0, -.14, .1 + sn * .9), (0, -.03, .1 + sn)], B if name != 'gos' else C2, r)
    head.hull(ellipsoid((0, -.04, .11 + sn), (.045, .035, .035), 1, 4), NO, None)
    eyes(head, .12, .07, .14, .04, ring='#c8c040' if name == 'gat' else None)
    for side, sx in (('orella.L', 1), ('orella.R', -1)):
        e = m.node(side, (sx * .13, h + .8, L * .5 + .08))
        if ears == 'up':
            e.hull([(0, 0, .05), (sx * .12, 0, .02), (0, 0, -.06), (sx * .07, .26, -.02)], C, r)
            e.poly([(sx * .02, .03, .055), (sx * .09, .03, .035), (sx * .06, .2, .012)], EAR, r, .02)
        else:
            e.hull([(0, .02, .06), (0, .02, -.08), (sx * .12, .02, -.02), (sx * .16, -.24, .02), (sx * .12, -.28, -.05)], EAR, r)
    tail = m.node('cua', (0, h + .35, -L * .5))
    if tail_kind == 'bushy':
        tail.hull(np.vstack([ellipsoid((0, -.05, -.1), (.1, .1, .1), 1, 5), ellipsoid((0, -.3, -.6), (.17, .17, .22), 1, 6, r, .05)]), C, r)
        tail.hull(ellipsoid((0, -.38, -.82), (.12, .12, .14), 1, 5, r, .05), '#f2e6d2', r)
    elif tail_kind == 'up':
        tail.hull(tube((0, 0, 0), (0, .25, -.3), .06, .05, 5), C, r)
        tail.hull(tube((0, .25, -.3), (0, .62, -.28), .05, .04, 5), C, r)
        tail.hull(tube((0, .62, -.28), (0, .78, -.14), .04, .03, 5), C2, r)
    else:
        tail.hull(tube((0, 0, 0), (0, .12, -.42), .07, .04, 5), C, r)
    legs = [('pota.DL', .17 * slim, L * .36), ('pota.DR', -.17 * slim, L * .36), ('pota.TL', .17 * slim, -L * .36), ('pota.TR', -.17 * slim, -L * .36)]
    quad_legs(m, r, legs, h + .12, h + .06, .105, .075, LEG, PAW, .03)
    if extra:
        extra(m, r)
    return m


@model
def gos():
    """Gos de masia: color mel, orelles caigudes, cua amunt."""
    return canid('gos', 26, 1.5, ('#d8a868', '#f2e2c2', '#cf9c5c', '#2a2018', '#a8703a', '#d8a868', '#f2e2c2'), 'floppy', 'up', 1.05)


@model
def gat():
    """Gat atigrat gris: musell curt, orelles punxegudes, cua llarga enlaire."""
    mdl = canid('gat', 27, 1.15, ('#8f8a84', '#e2dcd2', '#9a958e', '#d49a90', '#d49a90', '#8f8a84', '#e2dcd2'), 'up', 'up', .8)
    return mdl


@model
def guineu():
    """Guineu (Vulpes vulpes): taronja, pit blanc, potes fosques, cua gruixuda amb punta blanca."""
    return canid('guineu', 28, 1.6, ('#d8652a', '#f2e6d2', '#cf5c24', '#2a2018', '#3a2a20', '#3a2a20', '#2a2018'), 'up', 'bushy', .9)


# =====================================================================
# RÈPTILS
# =====================================================================
@model
def llangardaix():
    """Llangardaix ocel·lat (Timon lepidus): verd, ocels blaus als flancs, cua llarga."""
    m, r = Model('llangardaix'), R(29)
    GR, GR2, BE, BL, DK = '#8ab83a', '#76a232', '#e8d890', '#2f78c4', '#5a7a2a'
    body = m.node('cos', (0, .32, 0))
    seg = [(0, 0, .55), (0, .02, .25), (0, .02, -.05), (0, 0, -.35)]
    wid = [.17, .22, .22, .18]
    for (a, b, wa, wb) in zip(seg[:-1], seg[1:], wid[:-1], wid[1:]):
        body.hull(np.vstack([ellipsoid(a, (wa, wa * .7, .05), 1, 6, r, .05), ellipsoid(b, (wb, wb * .7, .05), 1, 6, r, .05)]), GR, r)
    body.hull(ellipsoid((0, -.08, .1), (.18, .07, .42), 1, 6, r, .03), BE, r)
    rng = R(290)
    for k in range(14):
        z = .45 - k * .065
        for sx in (1, -1):
            if rng.uniform() < .8:
                body.hull(ellipsoid((sx * (.2 + rng.uniform(-.01, .02)), .05 + rng.uniform(-.02, .04), z), (.02, .035, .035), 1, 5), BL, None)
    head = m.node('cap', (0, .4, .66))
    head.hull([(-.13, .06, -.08), (.13, .06, -.08), (0, .12, -.06), (-.13, -.08, -.08), (.13, -.08, -.08), (-.06, .02, .26), (.06, .02, .26), (0, -.05, .26), (0, .06, .18)], GR2, r)
    head.hull([(-.12, -.08, -.06), (.12, -.08, -.06), (-.05, -.07, .24), (.05, -.07, .24), (0, -.11, .05)], BE, r)
    eyes(head, .1, .04, .06, .03)
    tail = m.node('cua', (0, .32, -.35))
    pts = [(0, 0, 0), (.06, -.05, -.4), (.18, -.12, -.8), (.36, -.18, -1.15), (.58, -.21, -1.4)]
    for i, (a, b) in enumerate(zip(pts[:-1], pts[1:])):
        w0, w1 = .17 * (1 - i / 4.2), .17 * (1 - (i + 1) / 4.2)
        tail.hull(tube(a, b, max(w0, .02), max(w1, .012), 5, .3), [GR, DK][i % 2], r)
    for name, x, z in (('pota.DL', .2, .42), ('pota.DR', -.2, .42), ('pota.TL', .2, -.25), ('pota.TR', -.2, -.25)):
        sx = 1 if x > 0 else -1
        l = m.node(name, (x, .3, z))
        l.hull(tube((0, 0, 0), (sx * .2, -.08, .03), .06, .05, 5), GR2, r)
        l.hull(tube((sx * .2, -.08, .03), (sx * .24, -.28, .06), .05, .04, 5), GR2, r)
        for a in (-.6, -.2, .2, .6):
            l.hull(tube((sx * .24, -.29, .06), (sx * .24 + math.sin(a) * .11, -.3, .06 + math.cos(a) * .11), .015, .008, 3), GR2, None)
    return m


def main(names):
    os.makedirs(OUT, exist_ok=True)
    for name in names or MODELS:
        mdl = MODELS[name]()
        path = os.path.join(OUT, name + '.glb')
        mdl.save(path)
        lo, hi = mdl.bounds()
        size = hi - lo
        print(f'{name:14s} {mdl.root.count():5d} tri  mida {size[0]:5.2f} x {size[1]:5.2f} x {size[2]:5.2f}  {os.path.getsize(path)//1024} KB')


if __name__ == '__main__':
    main(sys.argv[1:])
