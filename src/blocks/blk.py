import sys, os
import man, can, bl6, flat
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from syllables import mandarin, laoguoyin, cantonese, hakka, hokkien
from multiprocessing import Pool
import hak, hok, wid, sing, tonepos
from pathops import op, PathOp
OUT = 'out/fonts'
EM = 1400
SB = 85
VGAP = 230
VTHIN = 9000
TN = 'ˉˊˇˋ˙˪˫ˆ'
SIDE = 'above' not in sys.argv
OUT += '' if SIDE else 'a'
nm = lambda s: 'b' + '_'.join(('%04X' % ord(c) for c in s))

def mark(c):
    if c in 'ˊˇˋ':
        return bl6.mark(c)
    import ex5, tn8, letters
    from ex5 import nib
    w = nib.W
    nib.W = 88.0
    t = ex5.TM[c]
    P = tn8.SP[t]() if t in tn8.SP else nib.write(letters.way(t))
    nib.W = w
    return P

def ends(gl):
    from PIL import Image, ImageDraw
    import numpy as np
    c, e, _ = gl.getCoordinates(None)
    k = 8
    oy = 400
    W = max((x for x, y in c)) // k + 30
    ims = np.zeros((2200 // k, W), int)
    a = 0
    from fontTools.pens.basePen import decomposeQuadraticSegment as dq

    class R_:
        pass
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    r = DecomposingRecordingPen({})
    gl.draw(r, None)
    poly = []
    cur = []
    for v, p in r.value:
        if v == 'moveTo':
            cur = [p[0]]
        elif v == 'lineTo':
            cur.append(p[0])
        elif v == 'qCurveTo':
            for c1, p1 in dq(p):
                p0 = cur[-1]
                cur += [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c1[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c1[1] + t * t * p1[1]) for t in (0.25, 0.5, 0.75, 1)]
        elif v in ('closePath', 'endPath'):
            poly.append(cur)
    for q in poly:
        im = Image.new('1', (W, 2200 // k))
        ImageDraw.Draw(im).polygon([((x + 100) / k, (y + oy) / k) for x, y in q], fill=1)
        ar = sum((q[i - 1][0] * q[i][1] - q[i][0] * q[i - 1][1] for i in range(len(q))))
        ims += np.array(im).astype(int) * (1 if ar > 0 else -1)
    row = (ims != 0).sum(1) * k * k
    up = np.cumsum(row)
    dn = np.cumsum(row[::-1])
    n = len(row)
    bot = int(np.argmax(up >= VTHIN)) * k - oy
    top = (n - int(np.argmax(dn >= VTHIN))) * k - oy
    return (top, bot)

def right(gl, lo, hi):
    import pathops
    from fontTools.pens.recordingPen import DecomposingRecordingPen as DR
    r = DR({})
    gl.draw(r, None)
    P = pathops.Path()
    r.replay(P.getPen())
    q = pathops.Path()
    z = q.getPen()
    z.moveTo((-500, lo))
    z.lineTo((3000, lo))
    z.lineTo((3000, hi))
    z.lineTo((-500, hi))
    z.closePath()
    return round(op(P, q, PathOp.INTERSECTION).bounds[2])
_M = {}

def MID(s, gl):
    if s not in _M:
        import pathops
        from fontTools.pens.recordingPen import DecomposingRecordingPen as DR
        r = DR({})
        gl.draw(r, None)
        P = pathops.Path()
        r.replay(P.getPen())
        L = []
        for x in range(int(P.bounds[0]), int(P.bounds[2]) + 1, 14):
            q = pathops.Path()
            z = q.getPen()
            z.moveTo((x, -400))
            z.lineTo((x + 14, -400))
            z.lineTo((x + 14, 1500))
            z.lineTo((x, 1500))
            z.closePath()
            L.append((x + 7, abs(op(P, q, PathOp.INTERSECTION).area) / 14))
        b = [x for x, a in L if a > 70]
        _M[s] = (max(b) + 7, ((min(b) + max(b)) / 2 + sum((x * a for x, a in L)) / sum((a for x, a in L))) / 2)
    return _M[s]

def make(a):
    k, s = a
    if k != 't' and len(s) == 1:
        return (k, s, *sing.glyph(s), 0)
    man.PARTS.clear()
    P = wid.fit(hok.kb, s) if k != 't' else mark(s)
    b = P.bounds
    A = man.PARTS.get(s, [])
    ov = round(sum((abs(op(A[x], A[y], PathOp.INTERSECTION).area) for x in range(len(A)) for y in range(x))))
    if k == 't':
        dx = -(b[0] + b[2]) / 2
        dy = max(bl6.MID - (b[1] + b[3]) / 2, 1090 - b[1])
        w = 0
        cx = 0
    else:
        xs = [p[0] for v, q in P.segments for p in q if p[1] > 300]
        dx = SB - b[0]
        dy = 0
        w = round(b[2] - b[0] + 2 * SB)
        cx = round((min(xs) + max(xs)) / 2 + dx)
    p = TTGlyphPen(None)
    P.draw(TransformPen(Cu2QuPen(p, 0.6, all_quadratic=True), (1, 0, 0, 1, dx, dy)))
    return (k, s, p.glyph(), w, cx, ov)

def build(name, family, S, R):
    f = TTFont('out/letters/guoyin-fraktur-1922.ttf')
    g = f['glyf']
    cm = f.getBestCmap()
    u = lambda s: ' '.join((cm[ord(c)] for c in s))
    order = list(f.getGlyphOrder())
    T = [t for t in TN if ord(t) in cm]
    for t in ('GSUB', 'GPOS', 'GDEF'):
        if t in f:
            del f[t]

    def add(n, gl, w, O, adv):
        order.append(n)
        g.glyphs[n] = gl
        gl.recalcBounds(g)
        f['hmtx'][n] = (w, gl.xMin)
        f['vmtx'][n] = (adv, O - gl.yMax)

    def comp(*c):
        q = TTGlyphPen(g.glyphs)
        for n, x, y in c:
            q.addComponent(n, (1, 0, 0, 1, round(x), round(y)))
        return q.glyph()
    TOP = max((y for x, y in R['ˊ'][0].getCoordinates(None)[0])) - 25
    for t in T:
        gl = R[t][0]
        add(nm(t) + '.t', gl, 0, 0, 0)
    f.setGlyphOrder(order)
    hv = []
    lig = []
    ligv = []
    LT = sorted({c for s in S for c in s} | set(T))
    for c in LT:
        n = cm[ord(c)]
        w = f['hmtx'][n][0]
        a, o = f['vmtx'][n]
        add(n + '.vt', comp((n, (a - w) / 2, 0)), a, g[n].yMax + o, a)
    for s in S:
        gl, w, cx = R[s]
        n = nm(s)
        P = gl.getCoordinates(None)[0]
        top, bot = ends(gl)
        bot = min(bot, min((y for x, y in P if abs(x - w / 2) < 260), default=bot) + 75)
        up = max(0, round(max((y for x, y in P if abs(x - cx) < 170), default=0) + 30 - 1090))
        br, c = MID(s, gl)
        dx = round(w / 2 - c)
        dx = 0 if abs(dx) < 6 else dx
        O = top + 70 + VGAP // 2
        adv = O - bot + VGAP // 2
        O2 = max(top, TOP - 70 + up) + VGAP // 2
        adv2 = O2 - bot + VGAP // 2
        add(n, gl, w, O, adv)
        e = round((adv - w) / 2)
        e2 = round((adv2 - w) / 2)
        add(n + '.v', comp((n, dx + e, 0)), adv, O, adv)
        hv.append(n)
        for i, t in enumerate(T, 1):
            m = f'{n}.{i}'
            add(m, comp((n, 0, 0), (nm(t) + '.t', cx, up)), w, O2, adv2)
            hv.append(m)
            lig.append(f'sub {n} {cm[ord(t)]} by {m};')
            ligv.append(f'sub {n}.v {cm[ord(t)]}.vt by {m}.v;')
            if t == '˙':
                add(m + '.v', comp((n, dx + e2, 0), (nm(t) + '.t', cx + dx + e2, up)), adv2, O2, adv2)
            else:
                q = tonepos.place(s, gl, c, t, R[t][0])
                add(m + '.v', comp((n, dx + e, 0), (nm(t) + '.t', dx + e + q[0], q[1])), adv, O, adv)
    f.setGlyphOrder(order)
    g.glyphOrder = order
    L = sorted((s for s in S if len(s) > 1), key=lambda s: (-len(s), s))
    v = lambda s: ' '.join((cm[ord(c)] + '.vt' for c in s))
    X = lambda n, L: f'lookup {n} useExtension {{ ' + ' '.join(L) + f' }} {n};\n'
    fea = 'languagesystem DFLT dflt; languagesystem bopo dflt;\n' + X('VT', [f'sub {cm[ord(c)]} by {cm[ord(c)]}.vt;' for c in LT])
    fea += X('LIG', [f'sub {u(s)} by {nm(s)};' for s in L]) + X('LIGV', [f'sub {v(s)} by {nm(s)}.v;' for s in L]) + X('ONE', [f'sub {u(s)} by {nm(s)};' for s in S if len(s) == 1]) + X('ONEV', [f'sub {v(s)} by {nm(s)}.v;' for s in S if len(s) == 1])
    fea += X('TON', lig) + X('TONV', ligv) + X('HV', [f'sub {n} by {n}.v;' for n in hv])
    fea += 'feature ccmp { lookup LIG; lookup LIGV; lookup ONE; lookup ONEV; lookup TON; lookup TONV; } ccmp;\nfeature vert { lookup VT; lookup HV; } vert;\n'
    addOpenTypeFeaturesFromString(f, fea)
    f['head'].unitsPerEm = EM
    f['hhea'].ascent = 1430
    f['hhea'].descent = -270
    o = f['OS/2']
    o.sTypoAscender, o.sTypoDescender, o.sTypoLineGap, o.usWinAscent, o.usWinDescent = (1430, -270, 0, 1430, 300)
    f['vhea'].ascent = 700
    f['vhea'].descent = -700
    f['hmtx']['space'] = (300, 0)
    f['vmtx']['space'] = (300, 0)
    f['maxp'].numGlyphs = len(order)
    f['post'].formatType = 3.0
    ps = family.replace(' ', '')
    for r in f['name'].names:
        v = {1: family, 3: ps + '-Regular;0.2', 4: family, 5: 'Version 0.200', 6: ps + '-Regular'}.get(r.nameID)
        if v:
            r.string = v
    p = f'{OUT}/{name}'
    f.save(p + '.ttf')
    f = TTFont(p + '.ttf')
    f.flavor = 'woff2'
    f.save(p + '.woff2')
    print(name, len(S), 'blocks', len(order), 'glyphs', os.path.getsize(p + '.ttf') // 1000, 'kB,', os.path.getsize(p + '.woff2') // 1000, 'kB')
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    M = sorted(set(mandarin()[0]) | laoguoyin())
    C = sorted(cantonese())
    one = [c for c in 'ㄅㄆㄇㄈㄪㄉㄊㄋㄌㄍㄎㄫㄏㄐㄑㄬㄒㄓㄔㄕㄖㄗㄘㄙ' if c not in M]
    M += one
    H = sorted(hakka())
    K = sorted(hokkien() | set('ㆠㆣㆢㆡㆤㆥㆦㆧㆨㆩㆪㆫㆬㆭㆮㆯㆰㆱㆲㆴㆵㆻㆷ'))
    X = sorted(set(M) | set(C) | set(H) | set(K))
    with Pool() as p:
        import pickle
        CF_ = 'out/blocks.pkl'
        Q = pickle.load(open(CF_, 'rb')) if os.path.exists(CF_) and 'fresh' not in sys.argv else []
        have = {(q[0], q[1]) for q in Q}
        for n, q in enumerate(p.imap_unordered(make, [z for z in [('t', t) for t in TN] + [('b', s) for s in X] if z not in have], 8)):
            Q.append(q)
            if n % 400 == 399:
                pickle.dump(Q, open(CF_, 'wb'))
                print(n + 1, flush=True)
        pickle.dump(Q, open(CF_, 'wb'))
    R = {s: (gl, w, cx) for k, s, gl, w, cx, ov in Q}
    print('touching:', [(s, ov) for k, s, _, _, _, ov in Q if ov > 3])
    build('guoyin-fraktur-1922-blocks', 'Guoyin Fraktur 1922 Blocks', M, R)
    build('guoyin-fraktur-1922-blocks-cantonese', 'Guoyin Fraktur 1922 Blocks Cantonese', sorted(set(C) | set(M)), R)
    build('guoyin-fraktur-1922-blocks-hakka', 'Guoyin Fraktur 1922 Blocks Hakka', sorted(set(H) | set(M)), R)
    build('guoyin-fraktur-1922-blocks-hokkien', 'Guoyin Fraktur 1922 Blocks Hokkien', sorted(set(K) | set(M)), R)
