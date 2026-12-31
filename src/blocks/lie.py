import can, side
from can import *

def low(P):
    return edges(P.transform(0, 1, 1, 0, 0, 0))[0]

def top(P):
    return edges(P.transform(0, 1, 1, 0, 0, 0))[1]

def clear(p, q):
    a, b = (low(p), top(q))
    return min([a[k] - b[max(0, k - 2):k + 3].max() for k in range(124) if a[k] < 8000.0 and b[max(0, k - 2):k + 3].max() > -8000.0] or [999])

def lid(e, T):
    for h in range(T - 150, 300, -8):
        q = ink(H(e, h), NWT(T))
        c = (q.bounds[0] + q.bounds[2]) / 2
        q = q.transform(1, 0, 0, 1, 0, 40)
        L = 300 if e != 'ㄇ' else 330
        L *= man.KX
        p = inkA(f'W {c - L / 2:.0f},{c + L / 2 + 10:.0f},{T - 62}', NWT(T))
        if clear(p, q) >= 34:
            return un([p, q])

def base(v, T):
    for h in range(T - 130, 300, -8):
        z = {'ㄨ': F('ㄨ', h)}.get(v) or full(v, h, False, True)
        q = ink(z, 100.0 if T > 900 else 90.0).transform(1, 0, 0, 1, 0, T - h)
        c = (q.bounds[0] + q.bounds[2]) / 2
        p = inkA(f'W {c - 155 * man.KX:.0f},{c + 165 * man.KX:.0f},85', NWT(T))
        if clear(q, p) >= 34:
            return un([q, p])
NWT = lambda T: 78.0 if T < 900 else 95.0

def lb(s):
    i, m, r = parse(s)
    T = 805 if i == 'ㄏ' else 990
    if s in DONE or len(r) != 2 or (not (r[0] == 'ㄧ' and r[1] != 'ㄨ' or r[1] == 'ㄧ')):
        return can.cb(s)
    B = lid(r[1], T) if r[0] == 'ㄧ' else base(r[0], T)
    P = []
    if i == 'ㄏ':
        P.append(ink('M 74,872 L 74,500 N -30,-70'))
    elif i:
        P.append(ink(I2[i]))
    if m:
        P.append(ink(I2[m] if m == 'ㄧ' else F('ㄨ', T)))
    P.append(B)
    acc = [P[0]]
    for p in P[1:]:
        acc.append(mv(p, round(shift(un(acc), p, 78 if len(P) < 3 else 64))))
    PARTS[s] = acc
    o = un(acc)
    if i == 'ㄏ':
        o = op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION)
    return o
