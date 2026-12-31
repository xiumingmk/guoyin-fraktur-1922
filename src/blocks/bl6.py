import bl4
from bl4 import *
from pathops import Path, op, PathOp
MID = 1220

def mark(c, w=None):
    w = w or 88
    z = w / 72
    if c == 'ˇ':
        return ink(f'M {-95 * z},0 r {78 * z},{-93 * z} E {110 * z}', w)
    r = rise.__globals__
    s = f'Q 0,0 L 0,{-55 * z} C 0,{-100 * z} {-28 * z},{-140 * z} {-85 * z},{-180 * z}'
    P = ink(s, w)
    if c == 'ˋ':
        P = P.transform(-1, 0, 0, 1, 0, 0)
        P.simplify()
    return P

def full(k, w=None):
    if k[-1] not in 'ˊˇˋ':
        return ink(N4[k])
    P = ink(N4[k[:-1]])
    m = mark(k[-1], w)
    b = m.bounds
    u = op(P, ink('M -400,500 L -400,1500 L 1400,1500'), PathOp.UNION) if 0 else P
    xs = [p[0] for v, a in P.segments for p in a if p[1] > 300]
    cx = (min(xs) + max(xs)) / 2
    return op(P, m.transform(1, 0, 0, 1, cx - (b[0] + b[2]) / 2, MID - (b[1] + b[3]) / 2), PathOp.UNION)
S = 'ㄊㄧㄢ ㄉㄧˋ ㄒㄩㄢˊ ㄏㄨㄤˊ ㄩˇ ㄓㄡˋ ㄏㄨㄥˊ ㄏㄨㄤ ㄍㄨㄛˊ ㄧㄣ'.split()
