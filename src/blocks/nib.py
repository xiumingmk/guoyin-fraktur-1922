import re, math, pathops
W, T, ANG = (140.0, 23.0, 40.0)
_a = math.radians(ANG)
E = (math.cos(_a), math.sin(_a))
F = (-E[1], E[0])
R = T / 2
add = lambda p, q, k=1.0: (p[0] + k * q[0], p[1] + k * q[1])
sub = lambda p, q: (p[0] - q[0], p[1] - q[1])
dot = lambda p, q: p[0] * q[0] + p[1] * q[1]
norm = lambda v: (lambda l: (v[0] / l, v[1] / l))(math.hypot(*v))

def parse(s):
    t = re.findall('[MLC]|-?[\\d.]+', s)
    i = 0
    p = None
    o = []
    while i < len(t):
        c = t[i]
        n = {'M': 1, 'L': 1, 'C': 3}[c]
        q = [(float(t[i + 1 + 2 * k]), float(t[i + 2 + 2 * k])) for k in range(n)]
        i += 1 + 2 * n
        if c == 'L' and q[0] != p:
            o.append((p, q[0]))
        if c == 'C':
            o.append((p, *q))
        p = q[-1]
    return o

def split(b, t):
    lerp = lambda p, q: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    a, c, d, e = b
    ac, cd, de = (lerp(a, c), lerp(c, d), lerp(d, e))
    x, y = (lerp(ac, cd), lerp(cd, de))
    m = lerp(x, y)
    return ((a, ac, x, m), (m, y, de, e))

def turns(b):
    d = [dot(sub(b[i + 1], b[i]), F) for i in range(3)]
    A, B, C = (d[0] - 2 * d[1] + d[2], 2 * (d[1] - d[0]), d[0])
    if abs(A) < 1e-09:
        s = [-C / B] if abs(B) > 1e-09 else []
    else:
        q = B * B - 4 * A * C
        s = [(-B + k * math.sqrt(q)) / 2 / A for k in (1, -1)] if q >= 0 else []
    return sorted((x for x in s if 0.02 < x < 0.98))

def ends(b):
    u = lambda p, qs: norm(next((sub(q, p) for q in qs if math.dist(p, q) > 0.001)))
    v = u(b[-1], b[-2::-1])
    return (u(b[0], b[1:]), (-v[0], -v[1]))

def poly(pts):
    P = pathops.Path()
    g = P.getPen()
    g.moveTo(pts[0])
    [g.lineTo(p) for p in pts[1:]]
    g.closePath()
    return P

def side(b, s):
    t0, t1 = ends(b)
    m = ends(split(b, 0.5)[1])[0] if len(b) == 4 else t0
    n = lambda t: (-s * t[1], s * t[0])
    k = math.copysign(W / 2, dot(n(m), E))
    a, e = [add(add(p, E, k), n(t), R) for p, t in ((b[0], t0), (b[-1], t1))]
    if len(b) == 2:
        return [a, e]
    f = math.dist(a, e) / math.dist(b[0], b[3])
    return [a, add(a, sub(b[1], b[0]), f), add(e, sub(b[2], b[3]), f), e]
CORN = ((-1, -1), (1, -1), (1, 1), (-1, 1))

def corners(p, k=1.0):
    return [add(add(p, E, k * i * W / 2), F, k * j * R) for i, j in CORN]

def hull(P):
    P = sorted(set(((round(x, 2), round(y, 2)) for x, y in P)))
    o = []
    for Q in (P, P[::-1]):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        o += h[:-1]
    return poly(o)

def cap(p, t, l, r, back, mitre):
    o = -1 if back else 1
    c = dot(t, F)
    h = math.copysign(R, o * c)
    q = [l, r]
    if mitre and abs(c) > 0.55 and (abs(t[1]) > 0.3):
        q += [add(z, t, x) for z in (l, r) for x in [(h - dot(sub(z, p), F)) / c] if o * x > 0]
    return hull(corners(p) + q)

def write(s):
    out = pathops.Path()
    G = []
    for st in s.split('|'):
        S = parse(st)
        ps = []
        for i, b in enumerate(S):
            t0, t1 = ends(b)
            along = lambda t: abs(dot(t, E)) > 0.985
            j0 = (1 if 'Y' in st else 2) if i == 0 else (lambda v: 0 if dot(v, t0) > 0.985 else 2 if along(v) else 1)(ends(S[i - 1])[1])
            j1 = (1 if 'Z' in st else 2) if i == len(S) - 1 else (lambda v: 0 if dot(v, t1) > 0.985 else 2 if along(v) else 1)(ends(S[i + 1])[0])
            cut = turns(b) if len(b) == 4 else []
            u = 0.0
            pc = []
            for t in cut:
                a, b = split(b, (t - u) / (1 - u))
                pc.append(a)
                u = t
            pc.append(b)
            q = []
            for z in pc:
                q += [z] if len(z) == 2 else [y for x in split(z, 0.5) for y in split(x, 0.5)]
            m = len(q) // len(pc)
            ps += [(z, j0 if j == 0 else 0, j1 if j == len(q) - 1 else 0, j % m == 0 and j > 0) for j, z in enumerate(q)]
        for z, c0, c1, turn in ps:
            l, r = (side(z, 1), side(z, -1))
            P = pathops.Path()
            g = P.getPen()
            g.moveTo(l[0])
            if len(z) == 4:
                g.curveTo(*l[1:])
                g.lineTo(r[-1])
                g.curveTo(*r[-2::-1])
            else:
                g.lineTo(l[1])
                g.lineTo(r[1])
                g.lineTo(r[0])
            g.closePath()
            G.append(P)
            t0, t1 = ends(z)
            G.append(cap(z[0], t0, l[0], r[0], True, c0 == 2) if c0 else poly(corners(z[0], 1.0 if turn else 0.97)))
            if c1:
                G.append(cap(z[-1], t1, l[-1], r[-1], False, c1 == 2))
        for i in range(1, len(S)):
            a, b = (S[i - 1], S[i])
            u, v = (ends(a)[1], ends(b)[0])
            if dot(u, v) < 0.99999 and abs(dot(u, E)) <= 0.985 and (abs(dot(v, E)) <= 0.985):
                near = lambda z: z if len(z) == 2 else split(split(z, 0.5)[1], 0.5)[1]
                x, y = (near(a), near(b[::-1])[::-1])
                G.append(hull(corners(a[-1]) + [side(x, 1)[-1], side(x, -1)[-1], side(y, 1)[0], side(y, -1)[0]]))
    for q in G:
        out = pathops.op(out, q, pathops.PathOp.UNION, fix_winding=True)
    return out

def svgd(P):
    from fontTools.pens.svgPathPen import SVGPathPen
    p = SVGPathPen(None, ntos=lambda v: f'{v:.1f}')
    P.draw(p)
    return p.getCommands()
