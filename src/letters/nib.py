"""One flat nib, held at one angle, never turned, pressed or reshaped.
A letter is a list of paths of the nib's centre. What the nib covers on the way is the letter: nothing is added or cut away.
The nib is a straight edge W long; its line of ink is T thick. The outline of such a sweep is the path itself,
moved to the two ends of the edge, so it stays a clean Bezier curve and every cut is straight at the nib's angle."""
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
    """'M x,y L x,y C x,y x,y x,y ...' -> list of cubics"""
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
    """where the path runs along the edge of the nib: there the leading end of the edge changes"""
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
    """one edge of the band: the path at one end of the nib, half a line of ink further out"""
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
    """the straight cut where the nib is set down, taken up, or changes direction"""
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
import sys, math
LEAN = True
W0 = write
nib = sys.modules[__name__]

def star(x, y, kind, l, fx, P, sh=0.0):
    """kind 1: head (free point up); -1: foot; -2: last foot, its right point runs out into the flick, whose tip is at x=fx; 0: free star. l: where the lower curve meets the stem"""
    if LEAN and kind:
        return lstar(x, y, kind, l, fx, P, sh)
    a, h, l0, k, r = P
    o = pathops.Path()
    g = o.getPen()
    s = 61.0 + 45 * sh
    up = 1 if kind >= 0 else -1
    f = lambda u, v: (x + u, y + up * v)
    l = min(l, l0)
    if kind == 0:
        a, h, k = (a * 1.02, h * 1.1, 0.82)
        T = [(-a, 0), (0, h), (a, 0), (0, -h)]
        g.moveTo(f(-a + r * 0.6, -r))
        for u, v in T:
            n = math.hypot(u, v)
            e = (u / n, v / n)
            p = (-e[1], e[0])
            P1 = (u - e[0] * r * 0.6 + p[0] * r, v - e[1] * r * 0.6 + p[1] * r)
            P2 = (u - e[0] * r * 0.6 - p[0] * r, v - e[1] * r * 0.6 - p[1] * r)
            if (u, v) != T[0]:
                g.curveTo(f(*q0), f(P1[0] * k, P1[1] * k), f(*P1))
            else:
                g.lineTo(f(*P1))
            g.curveTo(f(u + e[0] * r * 0.5 + p[0] * r * 0.5, v + e[1] * r * 0.5 + p[1] * r * 0.5), f(u + e[0] * r * 0.5 - p[0] * r * 0.5, v + e[1] * r * 0.5 - p[1] * r * 0.5), f(*P2))
            q0 = (P2[0] * k, P2[1] * k)
        P1 = (-a + r * 0.6, -r)
        g.curveTo(f(*q0), f(P1[0] * k, P1[1] * k), f(*P1))
        g.closePath()
        return o
    g.moveTo(f(-s + sh * l, -l))
    g.curveTo(f(-s + sh * l * 0.6, -l * 0.45), f(-a + l * 0.18, -r * 1.6), f(-a + r * 0.6, -r))
    g.curveTo(f(-a - r * 0.5, -r * 0.5), f(-a - r * 0.5, r * 0.5), f(-a + r * 0.6, r))
    g.curveTo(f(-a * k, h * (1 - k) * 0.55), f(-a * (1 - k) * 0.45, h * k), f(-r, h - r * 0.6))
    g.curveTo(f(-r * 0.5, h + r * 0.5), f(r * 0.5, h + r * 0.5), f(r, h - r * 0.6))
    if kind == -2:
        n = 0.8391
        X = fx - x
        yt = lambda u: -(h - r) + u * n
        F = lambda u, v: (x + u, y + v)
        g.curveTo(F(0.22 * X, yt(0.22 * X) + 4), F(0.55 * X, yt(0.55 * X) - 3), F(X, yt(X) - 9))
        g.lineTo(F(X - 10, yt(X) + 8))
        g.curveTo(F(0.62 * X, yt(0.62 * X) + 22), F(s, yt(s) + 42), F(s, l * 0.75))
        g.lineTo(F(s, l * 0.75 + 82))
        g.lineTo(F(-s, l))
    else:
        g.curveTo(f(a * (1 - k) * 0.45, h * k), f(a * k, h * (1 - k) * 0.55), f(a - r * 0.6, r))
        g.curveTo(f(a + r * 0.5, r * 0.5), f(a + r * 0.5, -r * 0.5), f(a - r * 0.6, -r))
        g.curveTo(f(a - l * 0.18, -r * 1.6), f(s + sh * (l + 91) * 0.7, -l * 0.45), f(s + sh * (l + 91), -l))
        z = 82
        g.lineTo(f(-s + sh * (l + z), -l - z)) if up > 0 else (g.lineTo(f(s, -l - z)), g.lineTo(f(-s, -l)))
    g.closePath()
    return o
LP = dict(L=(-144, -13), T=(-20, 103), R=(61, 20), c=(-14, -4), k=0.8)

def lstar(x, y, kind, l, fx, P, sh=0.0):
    """the soft diamond leaning out to one side: a head to the left, a foot (the head turned by 180 degrees) to the right"""
    x += 46 * sh
    _, _, l0, _, r = P
    l = min(l, l0)
    z_ = nib.W / 140
    s = 53.6 + 46 * sh + (4 + 0.643 * nib.R) / z_
    g_ = 1 if kind > 0 else -1
    o = pathops.Path()
    g = o.getPen()
    f = lambda u, v: (x + g_ * u, y + g_ * v)
    (cx, cy), k = (LP['c'], LP['k'])

    def co(p):
        u, v = (p[0] - cx, p[1] - cy)
        n = math.hypot(u, v)
        e = (u / n, v / n)
        q = (-e[1], e[0])
        b = (p[0] - e[0] * r * 0.6, p[1] - e[1] * r * 0.6)
        return ((b[0] - q[0] * r, b[1] - q[1] * r), (b[0] + q[0] * r, b[1] + q[1] * r), e, q, p)

    def point(c):
        i, j, e, q, p = c
        g.curveTo(f(p[0] + e[0] * r * 0.5 - q[0] * r * 0.5, p[1] + e[1] * r * 0.5 - q[1] * r * 0.5), f(p[0] + e[0] * r * 0.5 + q[0] * r * 0.5, p[1] + e[1] * r * 0.5 + q[1] * r * 0.5), f(*j))
    to = lambda p: (cx + (p[0] - cx) * k, cy + (p[1] - cy) * k)
    R_, T_, L_ = (co((LP['R'][0] + 45 * sh, LP['R'][1])), co(LP['T']), co(LP['L']))
    Ln = (-s + sh * l, -l)
    t_ = max(l, 112) + 4
    g.moveTo(f(s + sh * 34, -34))
    i = R_[0]
    g.lineTo(f(s - sh * 8, 8))
    g.curveTo(f(s, LP['R'][1] + 4), f(s - 3, LP['R'][1] + 10), f(s - 8, LP['R'][1] + 16))
    g.curveTo(f(s - 30, 46), f(T_[0][0] + 10, T_[0][1] - 22), f(*T_[0]))
    point(T_)
    if kind != -2:
        g.curveTo(f(*to(T_[1])), f(*to(L_[0])), f(*L_[0]))
        point(L_)
    else:
        n = 0.8391
        X = fx - x + 16
        u0, v0 = (-LP['T'][0], -LP['T'][1])
        F = lambda u, v: (x + u, y + v)
        yt = lambda u: v0 + (u - u0) * n
        b = -LP['L'][0]
        t = T_[1]
        g.curveTo(F(u0 + 38, yt(u0 + 38) + 9), F(b - 34, yt(b - 34) + 3), F(b, yt(b) - 3))
        g.lineTo(F(X, yt(X) - 9))
        g.lineTo(F(X - 15, yt(X - 15) + 14))
        g.lineTo(F(b - 4, yt(b - 4) + 20))
    j = L_[1]
    j = j if kind != -2 else (-b + 4, -yt(b - 4) - 20)
    g.curveTo(f(j[0] + l * 0.2, j[1] - r * 0.9), f(-s + sh * l * 0.6, -l * 0.45), f(*Ln))
    g.lineTo(f(-s + sh * t_, -t_))
    g.closePath()
    return o

def writer(P):

    def scaled(p, z, x, y):
        o = pathops.Path()
        p.draw(__import__('fontTools.pens.transformPen', fromlist=['x']).TransformPen(o.getPen(), (z, 0, 0, z, x, y)))
        return o

    def write(p):
        st = p.split('|')
        D = [z for z in st if z.strip().startswith('D')]
        R = [z for z in st if not z.strip().startswith('D') and nib.parse(z)]
        q = W0('|'.join(R)) if R else pathops.Path()
        for z in D:
            (x, y), (u, l), (fx, sh) = [tuple(map(float, t.split(','))) for t in z.split()[1:]]
            z_ = nib.W / 140
            q = pathops.op(q, star(x, y, int(u), l, fx, P, sh) if z_ == 1 else scaled(star(0, 0, int(u), l / z_, (fx - x) / z_, P, sh), z_, x, y), pathops.PathOp.UNION, fix_winding=True)
        return q
    return write
write = writer((112, 100, 140, 0.66, 9))
