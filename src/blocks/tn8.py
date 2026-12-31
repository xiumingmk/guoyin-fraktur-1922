import tn2, tn4, nib, math, pathops
from tn2 import *
from tn4 import TN
import letters

def mir(s):
    P = nib.write(letters.way(s))
    o = pathops.Path()
    q = o.getPen()
    for v, a in P.segments:
        a = [(-x, y) for x, y in a]
        {'moveTo': lambda: q.moveTo(*a), 'lineTo': lambda: q.lineTo(*a), 'curveTo': lambda: q.curveTo(*a), 'qCurveTo': lambda: q.qCurveTo(*a), 'closePath': q.closePath, 'endPath': q.closePath}[v]()
    return o

def turn(head, c, a1, n=48):
    P = nib.write(letters.way(head))
    W, T = (nib.W, nib.T)
    pr = None
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        p = [u ** 3 * c[0][k] + 3 * u * u * t * c[1][k] + 3 * u * t * t * c[2][k] + t ** 3 * c[3][k] for k in (0, 1)]
        a = math.radians(40 + (a1 - 40) * (t * t * (3 - 2 * t)))
        e = (math.cos(a), math.sin(a))
        f = (-e[1], e[0])
        q = [(p[0] + i_ * W / 2 * e[0] + j * T / 2 * f[0], p[1] + i_ * W / 2 * e[1] + j * T / 2 * f[1]) for i_, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        if pr:
            P = pathops.op(P, nib.hull(pr + q), pathops.PathOp.UNION, fix_winding=True)
        pr = q
    return P
SP = {'~M': lambda: mir(TN['ˊ']), '~T': lambda: turn('M -31,850 r 62,-74', ((0, 813), (0, 740), (40, 660), (120, 570)), -48)}

def mk(s):
    if s not in SP:
        return tn4.mk(s)
    nib.W = 100.0
    P = SP[s]()
    nib.W = 140.0
    q = P.bounds
    return img(f'<path transform="translate({10 - q[0] * Z},{BASE}) scale({Z},{-Z})" d="{nib.svgd(P)}"/>', int((q[2] - q[0]) * Z) + 20)
tn2.mark = mk
