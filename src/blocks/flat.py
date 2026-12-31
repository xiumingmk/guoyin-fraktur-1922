import can, lie, side, lid
from can import *
from wide import W_
from lie import clear, base, lid as lid_e
G = {**{k: v for k, v in ei.U.items()}, 'ㄐ': 'Q 62,650 q 62,270 E 240 | Q 240,765 q 240,40', 'ㄏ': 'M 74,650 L 74,330 N -30,-15 | M 74,650 E 140 C 172,796 215,738 262,708 C 312,674 340,673 385,736', 'ㄬ': 'M 74,540 L 74,280 N -30,-15 | M 74,540 E 140 C 172,686 215,628 262,598 C 312,564 340,563 385,626 | Q 238,765 L 238,640'}
ST2 = {'C 185,500 130,140 -40,-60': 'C 185,520 130,220 -25,44', 'N -45,-130': 'N -45,-15', 'C 76,70 64,0 18,-60': 'C 76,130 60,90 4,44', 'C 328,300 338,74 195,-60': 'C 322,300 334,160 205,44'}

def under(i):
    q = ink(W_[i])
    q = q.transform(1, 0, 0, 1, 0, 990 - q.bounds[3])
    b = q.bounds
    l = max(b[0], -30)
    for y in range(140, 60, -5):
        p = inkA(f'W {l - 10:.0f},{b[2] - 20:.0f},{y}')
        if clear(q, p) >= 38:
            break
    else:
        print('tight', i, round(clear(q, p)))
    PARTS[i + 'ㄧ'] = [q, p]
    return un([q, p])
WID = 70

def roof(i):
    h = 135 if i == 'ㄬ' else 0
    T = 675 if h else 805
    a = ink(f'M 74,{872 - h} L 74,{500 - h} N -30,-70')
    p = ink(F('ㄧ', T))
    x = round(shift(a, p, 78)) + WID
    PARTS[i + 'ㄧ'] = [a, mv(p, x)]
    return un([a, mv(p, x), ink(arch(x + 165, h))])

def yu(i, f):
    z = F(f, 490) if f != 'ㄝ' else H('ㄝ', 470)
    q = ink(z.split('~')[0], 100.0 if f != 'ㄝ' else 92.0)
    dy = 0 if f != 'ㄝ' else 40
    q = q.transform(1, 0, 0, 1, 0, dy)
    xs = [p[0] for v, a in q.segments for p in a if p[1] > 150]
    c = (min(xs) + max(xs)) / 2
    for h in range(480, 330, -6):
        u = ink(H('ㄩ', h), 95.0).transform(1, 0, 0, 1, c - 118 * man.KX, 990 - h)
        if clear(u, q) >= 34:
            break
    else:
        print('tight', i, f)
    st = stand if f in 'ㄢㄣ' else str
    a = ink(st(I2[i]))
    B = un([u, q])
    x = round(shift(a, B, 78)) + (36 if i == 'ㄐ' and '~' in z else 0)
    if '~' in z:
        B = un([u, ink(tail(z, x, max(410 if i == 'ㄐ' else 100, 0.21 * (x + 250))))])
    PARTS[i + 'ㄩ' + f] = [a, mv(B, x)]
    return un(PARTS[i + 'ㄩ' + f])

def over(P0, T):
    b = P0.bounds
    xs = [p[0] for v, a in P0.segments for p in a if p[1] > T - 420]
    c = (min(xs) + max(xs)) / 2
    L = max(270, min(360 * man.KX, max(xs) - min(xs) + 10))
    p = inkA(f'W {c - L / 2:.0f},{c + L / 2:.0f},{T - 62}', 95.0)
    return p

def fb(s):
    if s in ('ㄏㄧ', 'ㄬㄧ'):
        return roof(s[0])
    if len(s) == 1 or s in ('ㄏㄇ', 'ㄏㄫ', 'ㄒㄧ'):
        return block(s) if s in I or s in 'ㄒㄏㄬ' else can.cb(s)
    i, m, r = parse(s) if s not in DONE else man.split(s)
    if s in DONE:
        if m == 'ㄩ' and r and i and (i != 'ㄬ'):
            return yu(i, r)
        if m != 'ㄧ' or not i:
            return block(s)
        return lid.mb(s) if r else under(i)
    if not i:
        if m and len(r) == 2 and (r[1] == 'ㄧ'):
            return lie.lb(s)
        return side.sb(s) if not m and s in side.SS else can.cb(s)
    if r == 'ㄧ' and i:
        return under(i)
    if i and r == 'ㄧㄨ':
        m, r = ('ㄧ', 'ㄨ')
    if m == 'ㄧ':
        T = 805 if i == 'ㄏ' else 990
        for d in range(120, 220, 6):
            t = T - d
            if len(r) == 2 and r[1] == 'ㄧ':
                B = base(r[0], t)
            elif len(r) == 2:
                B = stack(r[0], r[1], t)
            else:
                B = ink(full(r, t, False, True))
            p = over(B, T)
            if clear(p, B) >= 34:
                break
        B = un([p, B])
        if not i:
            PARTS[s] = [B]
            return B
        a = ink('M 74,872 L 74,500 N -30,-70' if i == 'ㄏ' else I2[i])
        PARTS[s] = [a, mv(B, round(shift(a, B, 78)))]
        o = un(PARTS[s])
        return op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION) if i == 'ㄏ' else o
    if len(r) == 2 and (r[1] == 'ㄧ' or r[0] == 'ㄧ'):
        return lie.lb(s)
    if not i and (not m) and (s in side.SS):
        return side.sb(s)
    return can.cb(s)
