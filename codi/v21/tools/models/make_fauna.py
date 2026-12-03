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
    """Cigne d'origami: paper crema, cos de barca, ales alçades en ventall, coll gruixut en S, bec taronja."""
    m, r = Model('cigne'), R(31)
    CR, CR2, CR3, OR = '#efe7d6', '#e6dcc6', '#d9ccb2', '#d9822f'
    body = m.node('cos')
    # barca: fons pla, pit en punta, popa estreta
    body.hull([(-.34, .0, .2), (.34, .0, .2), (-.3, .0, -.45), (.3, .0, -.45), (0, .02, .62), (0, .05, -.7),
               (-.4, .3, .25), (.4, .3, .25), (0, .42, .55), (-.36, .32, -.3), (.36, .32, -.3), (0, .3, -.62),
               (-.2, .48, .1), (.2, .48, .1)], CR, r, .05)
    body.hull([(-.28, .02, .3), (.28, .02, .3), (0, .04, .66), (-.24, .26, .48), (.24, .26, .48), (0, .44, .56)], CR2, r)
    # coll: prisma quadrat que puja, es corba enrere i torna endavant
    neck = [(0, .4, .5), (0, .78, .4), (0, 1.12, .3), (0, 1.36, .36), (0, 1.48, .5)]
    for k, (a, b) in enumerate(zip(neck[:-1], neck[1:])):
        body.hull(tube(a, b, .16 - k * .014, .145 - k * .014, 4, math.pi / 4), [CR, CR2][k % 2], r)
    head = m.node('cap', (0, 1.47, .55))
    head.hull([(-.12, .08, -.12), (.12, .08, -.12), (0, .16, -.06), (-.12, -.08, -.1), (.12, -.08, -.1),
               (-.09, .06, .12), (.09, .06, .12), (-.08, -.1, .1), (.08, -.1, .1), (0, .14, .08)], CR, r)
    # màscara i bec taronja, inclinat avall
    for sx in (1, -1):
        head.hull([(sx * .09, .05, .0), (sx * .11, -.02, .08), (sx * .08, -.09, .12), (sx * .07, .04, .13), (sx * .12, .02, .04)], OR, None)
    head.hull([(-.065, .02, .12), (.065, .02, .12), (0, .07, .11), (-.055, -.08, .12), (.055, -.08, .12), (0, -.24, .34), (0, -.2, .37)], OR, r)
    eyes(head, .1, .04, .03, .018, '#2a2420')
    # ales: planxes grans alçades en ventall cap enrere
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .3, .3, .2))
        w.hull([(0, .05, .12), (sx * .12, -.12, .0), (sx * .1, -.08, -.55), (sx * .02, .42, -.5), (sx * .03, .58, -.82), (sx * .08, .2, -.85)], CR, r, .05)
        w.hull([(sx * .02, .42, -.5), (sx * -.08, .62, -.6), (sx * .03, .58, -.82), (sx * -.05, .4, -.3)], CR3, r)
        w.hull([(sx * .1, -.1, -.1), (sx * .13, -.04, -.5), (sx * .11, .14, -.7), (sx * .14, .02, -.3)], CR2, r)
    tail = m.node('cua', (0, .3, -.62))
    tail.hull([(-.1, .0, .06), (.1, .0, .06), (0, -.06, .0), (0, .1, .02), (-.03, .34, -.32), (.03, .34, -.32), (0, .3, -.36)], CR2, r)
    return m


@model
def colom():
    """Colom d'origami: gris, coll verd, pit blau, banda crema a l'ala, potes grises."""
    m, r = Model('colom'), R(32)
    GR, GR2, GRD, GN, BL, CRM, TE = '#a09e9a', '#8e8c88', '#76746f', '#6f9a54', '#4f7fa3', '#ece2c8', '#5f8f86'
    body = m.node('cos')
    body.hull(ellipsoid((0, .56, -.04), (.28, .3, .46), 3, 7, r, .04), GR, r)
    body.hull(ellipsoid((0, .38, .04), (.22, .16, .32), 2, 6, r, .03), GR2, r)
    # pit blau i coll verd, en dues peces que es toquen
    body.hull([(-.27, .54, .14), (.27, .54, .14), (0, .44, .5), (-.2, .52, .42), (.2, .52, .42), (-.21, .78, .14), (.21, .78, .14),
               (0, .78, .46), (-.17, .74, .38), (.17, .74, .38), (-.18, .64, .0), (.18, .64, .0)], BL, r)
    body.hull([(-.2, .74, .16), (.2, .74, .16), (0, .74, .45), (-.16, .76, .38), (.16, .76, .38), (-.14, 1.0, .2), (.14, 1.0, .2),
               (0, .98, .36), (0, .98, .08), (-.17, .82, .04), (.17, .82, .04)], GN, r)
    head = m.node('cap', (0, 1.08, .28))
    head.hull(ellipsoid((0, 0, 0), (.15, .15, .16), 2, 6, r, .03), GR, r)
    head.hull([(-.035, .0, .13), (.035, .0, .13), (0, .03, .12), (0, -.04, .13), (0, -.05, .27), (0, -.03, .27)], GRD, r)
    head.hull([(-.04, .025, .12), (.04, .025, .12), (0, .055, .11), (0, .035, .18), (0, -.005, .16)], CRM, None)
    eyes(head, .1, .03, .06, .022, '#8a3a1a', ring='#d88a3a')
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .22, .6, .1))
        # ala plegada enganxada al cos, de l'espatlla fins a la punta
        w.hull([(-sx * .02, .14, .08), (sx * .05, -.04, .1), (sx * .08, -.18, -.12), (sx * .06, -.1, -.42),
                (0, .02, -.66), (-sx * .03, .16, -.3), (sx * .09, .02, -.15)], GR, r)
        for z0, col in ((-.18, CRM), (-.29, GRD)):
            w.hull([(sx * .085, .1, z0), (sx * .1, -.15, z0 - .02), (sx * .1, -.14, z0 - .08), (sx * .085, .1, z0 - .06),
                    (sx * .11, -.02, z0 - .04)], col, None)
        w.hull([(sx * .03, -.04, -.44), (sx * .05, -.1, -.5), (0, .0, -.68), (sx * .02, .04, -.52)], GR2, r)
    tail = m.node('cua', (0, .5, -.48))
    tail.hull([(-.1, .04, .02), (.1, .04, .02), (0, .08, .02), (0, -.04, .02), (-.14, -.08, -.42), (.14, -.08, -.42), (0, -.04, -.47)], GR2, r)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .11, .32, .08))
        l.hull(tube((0, .06, 0), (0, -.3, .03), .05, .03, 5), GR2, None)
        for a in (-.55, 0, .55):
            l.hull(tube((0, -.3, .03), (math.sin(a) * .13, -.31, .03 + math.cos(a) * .13), .022, .01, 3), GR2, None)
        l.hull(tube((0, -.3, .03), (0, -.31, -.09), .02, .01, 3), GR2, None)
    return m


@model
def aneguet():
    """Aneguet d'origami: esquena groga, pit i cara crema, bec, aletes i peus de paper kraft."""
    m, r = Model('aneguet'), R(33)
    YE, YE3, CR, KR = '#e9cf3a', '#dcbf2e', '#f1ead6', '#c9b892'
    body = m.node('cos')
    body.hull(ellipsoid((0, .44, -.04), (.3, .29, .38), 3, 7, r, .04), YE, r)
    # pit crema que ocupa tot el davant
    body.hull([(-.22, .2, .1), (.22, .2, .1), (0, .14, .3), (-.25, .5, .14), (.25, .5, .14), (0, .5, .42), (-.18, .7, .16), (.18, .7, .16),
               (0, .7, .34), (-.2, .36, .38), (.2, .36, .38), (0, .3, .4)], CR, r)
    head = m.node('cap', (0, .84, .2))
    head.hull(ellipsoid((0, 0, 0), (.21, .21, .2), 2, 7, r, .03), YE, r)
    # cara crema: màscara davant i als costats
    head.hull([(-.17, .06, .04), (.17, .06, .04), (-.16, -.12, .06), (.16, -.12, .06), (0, .1, .18), (0, -.14, .17),
               (-.1, .06, .17), (.1, .06, .17), (-.1, -.1, .17), (.1, -.1, .17)], CR, r)
    head.hull([(-.07, -.02, .16), (.07, -.02, .16), (0, .02, .16), (-.06, -.08, .16), (.06, -.08, .16), (0, -.06, .36), (0, -.08, .35)], KR, r)
    for sx in (1, -1):
        head.hull([(sx * .15, .06, .1), (sx * .18, .02, .07), (sx * .15, .0, .14), (sx * .13, .05, .15), (sx * .185, .035, .12)], '#3a3430', None)
    for side, sx in (('ala.L', 1), ('ala.R', -1)):
        w = m.node(side, (sx * .27, .5, .0))
        w.hull([(0, .08, .12), (sx * .06, -.06, .08), (sx * .06, -.08, -.22), (0, .02, -.3), (sx * .04, .07, -.05)], KR, r)
    tail = m.node('cua', (0, .46, -.38))
    tail.hull([(-.07, .0, .04), (.07, .0, .04), (0, .05, .04), (0, .14, -.12), (-.04, .04, -.1), (.04, .04, -.1)], YE3, r)
    for side, sx in (('pota.L', 1), ('pota.R', -1)):
        l = m.node(side, (sx * .1, .2, .04))
        l.hull(tube((0, .04, 0), (0, -.16, .02), .035, .028, 4), KR, None)
        l.poly([(0, -.17, -.01), (sx * .1, -.19, .14), (0, -.19, .17), (-sx * .1, -.19, .14)], KR, r)
        l.poly([(0, -.165, -.01), (-sx * .1, -.185, .14), (0, -.185, .17), (sx * .1, -.185, .14)], KR, r)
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
