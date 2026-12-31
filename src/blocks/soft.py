from dia1 import *
import pathops, nib, math
W0 = nib.write
import os
LEAN = os.environ.get('LEAN', '1') == '1'
TOPS = os.environ.get('TOPS', '1') == '1'

def star(x, y, kind, l, fx, P, sh=0.0):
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

def make(P):
    q1 = "M((x-32, y)); Lt((x+30, y-74)); out.append(o); o = []; o.append(('Y',)); M((x, y-38)); d = (v[0], v[1]-38)"
    q2 = "Lt((x, y+38)); o.append(('Z',)); out.append(o); o = []; M((x-30, y+74)); Lt((x+32, y)); d = (v[0]+32, v[1])"
    s = src
    assert q1 in s and q2 in s
    HEAD = "yn = float(T[i+2])*sy if i < len(T) and T[i] in 'LCq' else y-300*QW()\n                sh = (float(T[i+1])*sx-x)/(y-yn) if i < len(T) and T[i]=='L' and abs(float(T[i+1])*sx-x) < .6*(y-yn) else SHC(x,y,T,i,sx,sy) if i < len(T) and T[i]=='C' else 0\n                out.append([('D',(x,y-46*QW()),(1,HL*(y-46*QW()-yn)),(0,sh))]); o = [('Y',)]; M((x+sh*66*QW(), y-66*QW())); d = ((x+sh*66*QW())/sx, (y-66*QW())/sy)"
    if LEAN:
        HEAD = HEAD.replace('66', '110').replace('A 210', 'A 210')
    s = s.replace(q1, HEAD)
    qA = 'M((x-46, y-30)); Lt((x+26, y-6)); out.append(o); o = []; M((x, y-22)); d = (v[0], v[1]-22)'
    assert qA in s
    if TOPS:
        s = s.replace(qA, HEAD)
    s = s.replace(q2, "ym = c[1]; Lt((x, y+STOP*QW())); o.append(('Z',)); out.append(o); o = []; last = i < len(T) and T[i]=='E' and not (i+2 < len(T) and T[i+2]=='C') and float(T[i+1])-v[0] < 170\n                out.append([('D',(x,y+46*QW()),(-2 if last else -1,FL*(ym-y-46*QW())),((float(T[i+1])*sx+50*QW() if last else 0),0))])\n                if last: i += 2\n                elif i < len(T) and T[i] in 'EBL': k_ = 60 if float(T[i+1])*sx > x else -15; k_ *= QW(); M((x+k_, y+(k_-32*QW())*.8391)); d = (c[0]/sx, c[1]/sy)")
    i0 = s.index("elif k == 'D':")
    i1 = s.index('elif k ==', i0 + 5)
    s = s[:i0] + "elif k == 'D': x, y = m(*v); out.append([('D',(x,y),(0,0),(0,0))])\n            " + s[i1:]
    s += '\ndef QW():\n    import nib\n    return nib.W/140\ndef SHC(x,y,T,i,sx,sy):\n    p=[(x,y)]+[(float(T[i+1+2*k])*sx,float(T[i+2+2*k])*sy) for k in range(3)]\n    for j in range(1,200):\n        t=j/200; u=1-t; X,Y=[u**3*p[0][k]+3*u*u*t*p[1][k]+3*u*t*t*p[2][k]+t**3*p[3][k] for k in (0,1)]\n        if Y<y-170: return (X-x)/(y-Y)\n    return 0\n'
    s = s.replace('STOP', '104' if LEAN else '60').replace('HL*', '1.*' if LEAN else '.5*').replace('FL*', '1.*' if LEAN else '.62*')
    m = {'__name__': 'lv'}
    exec(compile(s, 'lv', 'exec'), m)
    globals()['LAST'] = s
    return (m['way'], writer(P))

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
import re
S0 = dict(S)
N = {c: re.sub('L (-?[\\d.]+),90 r 44,-52', 'q \\1,38', v) for c, v in S0.items()}
N['ㄊ'] = S0['ㄊ'].replace('r 68,-81 q 304,42', 'r 77.5,-92 q 304,42')
N['ㄦ'] = N['ㄦ'] if not TOPS else N['ㄦ'].replace('292,', '336,' if LEAN else '342,').replace('E 426', 'E 470' if LEAN else 'E 476')
N['ㄖ'] = (S0['ㄖ'].replace('A 66,661', 'A 66,676') if TOPS else S0['ㄖ']).replace('M 210,423.5 r 80,-95', 'D 250,374')
N['ㄩ'] = 'Q 60,665 L 60,120 L 240,42 | Q 346,665 L 346,131 E 240'
N['ㄇ'] = 'Q 66,665 q 66,38 | M 126,581 E 240 L 344,585 q 344,38 E 484'
A5 = ['ㄅㄆㄇㄈㄉㄊㄋㄌ', 'ㄍㄎㄏㄐㄑㄒㄓㄔ', 'ㄕㄖㄗㄘㄙㄧㄨㄩ', 'ㄚㄛㄜㄝㄞㄟㄠㄡ', 'ㄢㄣㄤㄥㄦ']
if LEAN:
    N['ㄝ'] = N['ㄝ'].replace('Q 306,779 L 306,298', 'Q 322,779 L 322,298')
PP = (112, 100, 140, 0.66, 9)
