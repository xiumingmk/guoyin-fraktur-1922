import numpy as np, cv2, pathops
from fontTools.pens.basePen import decomposeQuadraticSegment as dq
CY = 500
COL = 540
GAP = 54
NEAR = 34
LOOSE = 150

def ras(gl, k=0.25, o=400, W=600, H=560):
    P = pathops.Path()
    gl.draw(P.getPen(), None)
    P.simplify()
    im = np.zeros((H, W), np.uint8)
    cs = []
    for c in P.contours:
        pts = []
        cur = None
        for v, p in c.segments:
            if v in ('moveTo', 'lineTo'):
                cur = p[0]
                pts.append(cur)
            elif v == 'qCurveTo':
                for a, b in dq(p):
                    pts += [tuple(((1 - t) ** 2 * cur[j] + 2 * t * (1 - t) * a[j] + t * t * b[j] for j in (0, 1))) for t in (1 / 6, 1 / 3, 0.5, 2 / 3, 5 / 6, 1)]
                    cur = b
        cs.append(np.array([[(x + o) * k * 16, (H - 1 - (y + o) * k) * 16] for x, y in pts]).round().astype(np.int32))
    cv2.fillPoly(im, cs, 1, shift=4)
    return im

def edge(gl, right):
    im = ras(gl)
    r = [(n, np.nonzero(q)[0]) for n, q in enumerate(im)]
    return np.array([((559 - n) * 4 - 400, x[-1 if right else 0] * 4 - 400) for n, x in r if len(x)])

def heart(t, gl):
    p = gl.getCoordinates(None)[0]
    X = [a for a, _ in p]
    Y = [a for _, a in p]
    if t not in 'ˊˇˋ':
        return ((min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2)
    d = cv2.distanceTransform(ras(gl, 1.0, 300, 700, 1700), cv2.DIST_L2, 5)
    y, x = np.unravel_index(d.argmax(), d.shape)
    return (float(x) - 300, 1699 - float(y) - 300)
_E = {}

def place(s, gl, mid, t, mk):
    if s not in _E:
        _E[s] = edge(gl, True)
    if t not in _E:
        _E[t] = (heart(t, mk), edge(mk, False))
    (hx, hy), M = _E[t]
    B = _E[s]
    need = max((B[abs(B[:, 0] - (CY + y - hy)) <= NEAR][:, 1].max(initial=-9999) - (x - hx) for y, x in M)) + GAP - mid
    return (round(mid + max(need, min(COL, need + LOOSE)) - hx), round(CY - hy))
