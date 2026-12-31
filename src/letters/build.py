"""python3 build.py -> guoyin-fraktur-1922.ttf, .woff2 and one SVG for each letter"""
import os, sys, nib, letters
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.ttLib import TTFont
OUT = sys.argv[1] if len(sys.argv) > 1 else '../fonts'
os.makedirs(OUT + '/svg', exist_ok=True)
SB, DEEP, NEAR = (48, 90, 30)
if os.environ.get('NIBW'):
    nib.W = float(os.environ['NIBW'])
if os.environ.get('SP'):
    SB, NEAR = map(int, os.environ['SP'].split(','))
G = {'.notdef': TTGlyphPen(None).glyph(), 'space': TTGlyphPen(None).glyph()}
A = {'.notdef': (500, 0), 'space': (210, 0)}
cm = {32: 'space', 160: 'space', 12288: 'space'}
SX = {'ㄊ': 1.14, 'ㄘ': 1.16, 'ㄝ': 1.1, 'ㄛ': 1.13, 'ㄜ': 1.13, 'ㄣ': 1.14, 'ㄢ': 1.08, 'ㄙ': 1.08, 'ㄚ': 0.86}
ROWS = range(-110, 850, 10)

def edges(P):
    """left and right end of the ink in every row of 10 units, None where there is none"""
    import pathops
    from fontTools.pens.recordingPen import RecordingPen
    x0, _, x1, _ = P.bounds
    o = []
    for y in ROWS:
        q = pathops.Path()
        g = q.getPen()
        g.moveTo((x0 - 9, y))
        g.lineTo((x1 + 9, y))
        g.lineTo((x1 + 9, y + 10))
        g.lineTo((x0 - 9, y + 10))
        g.closePath()
        c = pathops.op(P, q, pathops.PathOp.INTERSECTION)
        o.append((c.bounds[0], c.bounds[2]) if len(list(c.segments)) else None)
    return o

def white(E):
    """the two sides of the letter as the eye sees them: the mean of the white between the lines, thin tails counting little"""
    v = [e for y, e in zip(ROWS, E) if 0 <= y < 720]
    o = []
    for s, k in ((0, 1), (1, -1)):
        V = sorted((k * e[s] for e in v if e))
        m = V[len(V) // 12]
        o.append(k * (sum((min(DEEP, max(-30, k * e[s] - m)) if e else DEEP for e in v)) / len(v) + m))
    return o
PROF = {}
for c in letters.ORDER:
    P = nib.write(letters.way(letters.R[c], SX.get(c, 1.0)))
    e = edges(P)
    l, r = white(e)
    l, r = (l - SB, r + SB)
    w = round(r - l)
    n = 'uni%04X' % ord(c)
    PROF[n] = [(a[0] - l, w - (a[1] - l)) if a else None for a in e]
    p = TTGlyphPen(None)
    P.draw(TransformPen(Cu2QuPen(p, 0.4, all_quadratic=True), (1, 0, 0, 1, -l, 0)))
    G[n] = p.glyph()
    A[n] = (w, 0)
    cm[ord(c)] = n
    y = f'{-l:.1f}'
    open(f'{OUT}/svg/{c}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -820 {w} 1000"><path transform="translate({y}) scale(1,-1)" d="{nib.svgd(P)}"/></svg>\n')
import json, pathops
EX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get('EXTRA', 'extra.json'))))
BASE = list(PROF)

def path(S):
    P = pathops.Path()
    q = P.getPen()
    for v, a in S:
        getattr(q, v)(*[tuple(p) for p in a])
    return P
for c, S in EX['letters'].items():
    P = path(S)
    e = edges(P)
    l, r = white(e)
    l, r = (min(l - SB, P.bounds[0] + 20), max(r + SB, P.bounds[2] - 60))
    w = round(r - l)
    n = 'uni%04X' % ord(c)
    PROF[n] = [(a[0] - l, w - (a[1] - l)) if a else None for a in e]
    p = TTGlyphPen(None)
    P.draw(TransformPen(Cu2QuPen(p, 0.4, all_quadratic=True), (1, 0, 0, 1, -l, 0)))
    G[n] = p.glyph()
    A[n] = (w, 0)
    cm[ord(c)] = n
TONE = []
TB = {}
for c, S in EX['tones'].items():
    P = path(S)
    x0, y0, x1, y1 = P.bounds
    n = 'uni%04X' % ord(c)
    TONE.append(n)
    TB[n] = (x1 - x0, y0, y1)
    cm[ord(c)] = n
    for m, l, w in ((n, x0 - 40, round(x1 - x0 + 110)), (n + '.vert', x0, round(x1 - x0))):
        p = TTGlyphPen(None)
        P.draw(TransformPen(Cu2QuPen(p, 0.4, all_quadratic=True), (1, 0, 0, 1, -l, 0)))
        G[m] = p.glyph()
        A[m] = (w, 0)
cm[94] = 'uni02C6'
LIE = 'uni3127.vert'
P = nib.write(letters.way('W 20,440,350'))
x0, y0, x1, y1 = P.bounds
p = TTGlyphPen(None)
P.draw(TransformPen(Cu2QuPen(p, 0.4, all_quadratic=True), (1, 0, 0, 1, 40 - x0, 0)))
G[LIE] = p.glyph()
A[LIE] = (round(x1 - x0 + 80), 0)
fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder(list(G))
fb.setupCharacterMap(cm)
fb.setupGlyf(G)
g = fb.font['glyf']
fb.setupHorizontalMetrics({n: (A[n][0], getattr(g[n], 'xMin', 0) if g[n].numberOfContours else 0) for n in G})
fb.setupHorizontalHeader(ascent=900, descent=-200)
GAP, AIR = (62, 54)
V = {n: (round(g[n].yMax - g[n].yMin) + GAP, GAP // 2) if g[n].numberOfContours else (A[n][0], 0) for n in G}
for n in TONE:
    V[n + '.vert'] = (0, 0)
V[LIE] = (V[LIE][0] + 2 * AIR, V[LIE][1] + AIR)
fb.setupVerticalHeader(ascent=500, descent=-500, lineGap=0)
fb.setupVerticalMetrics(V)
fb.setupNameTable(dict(familyName='Guoyin Fraktur 1922', styleName='Regular', uniqueFontIdentifier='GuoyinFraktur1922-Regular;0.2', fullName='Guoyin Fraktur 1922', version='Version 0.200', psName='GuoyinFraktur1922-Regular', description='The letters of 注音 after the gothic of 1922, with the letters for Taiwanese and Cantonese and the tone marks.'))
fb.setupOS2(sTypoAscender=900, sTypoDescender=-200, sTypoLineGap=0, usWinAscent=950, usWinDescent=250, fsType=0, sxHeight=700, sCapHeight=700, ulUnicodeRange1=1 << 5, ulUnicodeRange2=1 << 19, ulCodePageRange1=1 << 20)
import numpy as np
CAP = 230
Z = [i for i, y in enumerate(ROWS) if 0 <= y < 730]

def gap(a, b):
    A, B = (PROF[a], PROF[b])
    return min((A[i][1] + B[j][0] for i in range(len(A)) if A[i] for j in range(max(0, i - 4), min(len(B), i + 5)) if B[j]))

def between(a, b, k):
    A, B = (PROF[a], PROF[b])
    return np.mean([min(CAP, (A[i][1] if A[i] else CAP) + (B[i][0] if B[i] else CAP) + k) for i in Z])
N = list(PROF)
K = {}
T = np.median([between(a, b, 0) for a in BASE for b in BASE])
for a in N:
    for b in N:
        lo, hi = (-220, 120)
        for _ in range(12):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if between(a, b, m) < T else (lo, m)
        K[a, b] = round(max(max(-150, 0.85 * lo), NEAR - gap(a, b)))
for w, v in {'ㄣㄒ': -80}.items():
    K['uni%04X' % ord(w[0]), 'uni%04X' % ord(w[1])] = v

def rows(n):
    q = pathops.Path()
    G[n].draw(q.getPen(), g)
    o = {}
    for y in range(-200, 1000, 10):
        r = pathops.Path()
        p = r.getPen()
        p.moveTo((-900, y))
        p.lineTo((1900, y))
        p.lineTo((1900, y + 10))
        p.lineTo((-900, y + 10))
        p.closePath()
        t = pathops.op(q, r, pathops.PathOp.INTERSECTION)
        if len(list(t.segments)):
            o[y] = (t.bounds[0], A[n][0] - t.bounds[2])
    return o
RW = {n: rows(n) for n in N + TONE}
for a in N:
    for b in TONE:
        d = [RW[a][y][1] + RW[b][z][0] for y in RW[a] for z in range(y - 40, y + 50, 10) if z in RW[b]]
        K[a, b] = round(max(44 - min(d) if d else -999, -A[a][0] + (g[a].xMin if chr(int(a[3:], 16)) in 'ㆴㆵㆶㆷㆻ' else A[a][0] * 0.55) - 40 + 30))
K = {k: v for k, v in K.items() if abs(v) > 5}

def cols(n):
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    import pathops
    q = pathops.Path()
    G[n].draw(q.getPen(), fb.font['glyf'])
    c = A[n][0] / 2
    o = {}
    for x in range(-460, 460, 10):
        r = pathops.Path()
        p = r.getPen()
        p.moveTo((c + x, -300))
        p.lineTo((c + x, 1100))
        p.lineTo((c + x + 10, 1100))
        p.lineTo((c + x + 10, -300))
        p.closePath()
        t = pathops.op(q, r, pathops.PathOp.INTERSECTION)
        if len(list(t.segments)):
            o[x] = (t.bounds[1] - g[n].yMin, g[n].yMax - t.bounds[3])
    return o
VC = {n: cols(n) for n in N + [LIE]}
VK = {}
for a in VC:
    for b in VC:
        if 'uni3127' in (a, b):
            continue
        d = min((VC[a][x][0] + VC[b][x + h][1] for x in VC[a] for h in range(-40, 50, 10) if x + h in VC[b]), default=0)
        if d > 12:
            VK[a, b] = -round(min(70, 0.8 * d))
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
MK = ''.join((f'markClass {n}.vert <anchor 0 {round((TB[n][1] + TB[n][2]) / 2)}> @TONE;\n' for n in TONE))

def side(n):
    y = max(g[n].yMin, g[n].yMax - 240)
    m = [r for z, (l, r) in RW[n].items() if y - 90 <= z <= y + 90] if n in RW else [0]
    return (round(A[n][0] - min(m) + 50) if n in RW else g[n].xMax + 36, round(y))
AN = ''.join((f'pos base {n} <anchor {side(n)[0]} {side(n)[1]}> mark @TONE;\n' for n in N + [LIE]))
SUB = 'sub uni3127 by uni3127.vert;' + ''.join((f' sub {n} by {n}.vert;' for n in TONE))
fea = 'languagesystem DFLT dflt; languagesystem bopo dflt;\n' + MK + 'feature kern {\n' + ''.join((f'pos {a} {b} {v};\n' for (a, b), v in K.items())) + '} kern;\nfeature vert { ' + SUB + ' } vert;\nfeature vrt2 { ' + SUB + ' } vrt2;\nfeature mark {\n' + AN + '} mark;\nfeature vkrn {\n' + ''.join((f'pos {a} <0 0 0 {v}> {b} <0 0 0 0>;\n' for (a, b), v in VK.items())) + '} vkrn;'
fb.setupPost()
addOpenTypeFeaturesFromString(fb.font, fea)
print(len(VK), 'vertical pairs;', len(K), 'pairs, from', min(K.values()), 'to', max(K.values()))
fb.save(OUT + '/guoyin-fraktur-1922.ttf')
f = TTFont(OUT + '/guoyin-fraktur-1922.ttf')
f.flavor = 'woff2'
f.save(OUT + '/guoyin-fraktur-1922.woff2')
print(len(N), 'letters,', len(TONE), 'tone marks')
if '-v' in sys.argv:
    print(sorted(K.items(), key=lambda z: z[1])[:8], sorted(K.items(), key=lambda z: -z[1])[:8], {chr(int(n[3:], 16)): A[n][0] for n in N})
