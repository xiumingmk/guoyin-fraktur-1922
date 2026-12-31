import can, lie, side
from can import *
from lie import clear

def lidf(f, T):
    w = 100.0 if T > 900 else 95.0
    for need in (34, 26, 18):
        for t in range(T - 110, 420, -6):
            z = F(f, t)
            q = ink(z.split('~')[0])
            b = q.bounds
            xs = [p[0] for v, a in q.segments for p in a if p[1] > t - 260]
            c = (min(xs) + max(xs)) / 2
            L = max(270, min(360 * man.KX, max(xs) - min(xs) + 10))
            p = inkA(f'W {c - L / 2:.0f},{c + L / 2:.0f},{T - 62}', w)
            if clear(p, q) >= need:
                return (p, q, z)

def mb(s):
    i, m, f = man.split(s)
    if m != 'ㄧ' or not f:
        return block(s)
    T = 675 if i == 'ㄬ' else 805 if i == 'ㄏ' else 990
    p, q, z = lidf(f, T)
    B = un([p, q])
    st = stand if f in 'ㄢㄣ' else str
    if not i:
        x = 0
        acc = []
    else:
        a = ink('M 74,737 L 74,365 N -30,-70' if i == 'ㄬ' else 'M 74,872 L 74,500 N -30,-70' if i == 'ㄏ' else st(I2.get(i) or I[i]))
        acc = [a]
        x = round(shift(a, B, 78))
        if '~' in z and i in ('ㄐ', 'ㆢ'):
            x += 36
    if '~' in z:
        B = un([p, ink(tail(z, x, max(410 if i in ('ㄐ', 'ㆢ') else 100, 0.21 * (x + 250)) if i else -260))])
    acc.append(mv(B, x))
    PARTS[s] = acc
    o = un(acc)
    if i == 'ㄏ':
        o = op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION)
    if i == 'ㄬ':
        o = op(o, ink(arch(max(round(o.bounds[2] - 45), 400), 135)), PathOp.UNION)
    return o
