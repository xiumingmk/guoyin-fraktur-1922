from ex1 import *
import numpy as np, sptest
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from av4 import pushes
TN = {'ˉ': 'X 0,230,700', 'ˊ': 'M 130,830 L 10,610', 'ˇ': 'M 0,736 r 100,-119 E 240', 'ˋ': 'M 0,812 r 176,-210', '˙': 'M 0,756 r 64,-76', '˪': 'M 40,820 L 40,610 L 210,610', '˫': 'M 40,850 L 40,530 | X 40,220,680'}
F0 = 'out/letters/guoyin-fraktur-1922.ttf'
Z = 0.25
HH = 360
BASE = 250

def img(svg, w):
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {HH}">{svg}</svg>'.encode(), output_width=w, output_height=HH))).split()[-1]).astype(float)

def letters_(t, p=F0):
    F = TTFont(p)
    gs = F.getGlyphSet()
    b = sptest.shape(p, t)
    s = ''
    x = 20
    for g, q in zip(b.glyph_infos, b.glyph_positions):
        pen = SVGPathPen(gs)
        gs[F.getGlyphName(g.codepoint)].draw(pen)
        s += f'<path transform="translate({x + q.x_offset * Z},{BASE}) scale({Z},{-Z})" d="{pen.getCommands()}"/>'
        x += q.x_advance * Z
    return img(s, int(x) + 60)

def mark(s):
    P = nib.write(letters.way(s))
    q = P.bounds
    return img(f'<path transform="translate({10 - q[0] * Z},{BASE}) scale({Z},{-Z})" d="{nib.svgd(P)}"/>', int((q[2] - q[0]) * Z) + 20)

def trim(a):
    c = np.where(a.max(0) > 40)[0]
    return a[:, c[0]:c[-1] + 1]

def join(a, b, gap, v=9):
    B = b > 90
    A = a > 90
    r = [np.where(A[y])[0].max() if A[y].any() else -999 for y in range(HH)]
    l = [np.where(B[y])[0].min() if B[y].any() else 9999 for y in range(HH)]
    x = max((max(r[max(0, y - v):y + v + 1]) + gap - l[y] for y in range(HH) if l[y] < 9999)) + 1
    w = max(a.shape[1], x + b.shape[1])
    o = np.zeros((HH, w))
    o[:, :a.shape[1]] = a
    o[:, x:x + b.shape[1]] = np.maximum(o[:, x:x + b.shape[1]], b)
    return o

def syl(t, T=TN, gap=11):
    m = [c for c in t if c in T]
    a = trim(letters_(''.join((c for c in t if c not in T))))
    for c in m:
        a = join(a, trim(mark(T[c])), gap)
    return a

def line(ws, T=TN, sp=48):
    P = [syl(w, T) for w in ws.split()]
    o = []
    for p in P:
        o += [p, np.zeros((HH, sp))]
    return np.hstack(o)

def stack(L):
    w = max((a.shape[1] for a in L))
    return np.vstack([np.hstack([a, np.zeros((a.shape[0], w - a.shape[1]))]) for a in L])
