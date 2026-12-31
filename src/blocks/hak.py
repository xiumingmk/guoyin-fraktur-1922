import sys
import can, lie, lid, side, flat, wide, ei
from can import *
from lie import clear, base
from flat import under, over, fb
from syllables import hakka, mandarin, laoguoyin, cantonese
from wide import W_
W_.update({'ㄓ': 'Q 90,600 q 90,235 | X 90,430,275 | Q 430,600 q 430,235 | A 260,720 L 260,30 | W -10,520,10', 'ㄔ': 'M 440,715 E 372 C 325,660 245,692 165,640 C 95,592 90,548 160,530 C 245,512 392,520 392,440 C 392,370 210,335 5,215 | M 285,385 L 285,48 r 44,-52 E 440', 'ㄕ': 'W 0,460,650 L 400,390 | M 110,378 L 375,378 | Q 95,470 L 95,270 N -45,-100', 'ㄖ': 'A 85,700 L 85,140 L 280,0 | K 85 280,715 C 430,620 495,500 495,365 C 495,220 385,70 280,0 | M 240,440 r 72,-86 | M 130,255 E 450'})
II = dict(I2)
II['ㄪ'] = I['ㄪ']
IN3 = dict(IN2)
IN3['ㄪ'] = IN['ㄪ']
ALL = 'ㄅㄆㄇㄈㄪㄉㄊㄋㄌㄍㄎㄫㄏㄐㄑㄒㄓㄔㄕㄖㄗㄘㄙ'
side.EN.update({'ㄅ': I['ㄅ'], 'ㄉ': I['ㄉ'], 'ㄍ': I['ㄍ'], 'ㄣ': F('ㄣ', 990).replace('~', ''), 'ㄥ': F('ㄥ', 990)})
ZH = 'W 0,470,{a} | M 235,{b} L 235,-30 | Q 52,{c} q 52,{d} | X 52,418,{e} | M 418,{e} q 418,{d}'.format(a=870, b=850, c=700, d=235, e=600)

def right(r, T):
    if r == 'ㄭ':
        return ink(ZH)
    if len(r) == 2 and r[1] == 'ㄧ':
        return base(r[0], T)
    if len(r) == 2:
        return stack(r[0], r[1], T)
    return ink(full(r, T, False, True).split('~')[0])

def four(s, i, r):
    a = stack(i, 'ㄨ', 990)
    b = stack(r[0], r[1], 990)
    PARTS[s] = [a, mv(b, round(shift(a, b, 78)))]
    return un(PARTS[s])

def ue(i):
    q = ink(H('ㄝ', 500), 92.0).transform(1, 0, 0, 1, 0, 40)
    xs = [p[0] for v, a in q.segments for p in a if p[1] > 150]
    c = (min(xs) + max(xs)) / 2
    for h in range(470, 330, -6):
        u = ink(H('ㄨ', h), 92.0).transform(1, 0, 0, 1, c - 125 * man.KX, 990 - h)
        if clear(u, q) >= 34:
            break
    else:
        print('tight ㄨㄝ', h)
    a = ink(II[i])
    B = un([u, q])
    PARTS[i + 'ㄨㄝ'] = [a, mv(B, round(shift(a, B, 78)))]
    return un(PARTS[i + 'ㄨㄝ'])

def mid(s, i, r, T, B=None, C=None):
    P = [ink('M 74,872 L 74,500 N -30,-70' if i == 'ㄏ' else IN3.get(i, II[i]))]
    if r[1] == 'ㄧ':
        for d in range(120, 300, 6):
            q = C(T - d) if C else right(r[0], T - d)
            p = over(q, T)
            if clear(p, q) >= 34:
                break
        P += [un([p, q]), ink(F('ㄧ', T))]
    else:
        P += [ink(F('ㄧ', T, inner=True)), B or right(r, T)]
    acc = [P[0]]
    for p in P[1:]:
        acc.append(mv(p, round(shift(un(acc), p, 64))))
    PARTS[s] = acc
    o = un(acc)
    return op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION) if i == 'ㄏ' else o

def hb(s):
    if len(s) == 3 and s[0] == 'ㄧ':
        a = ink(F('ㄧ', 990, inner=True))
        b = right(s[1:], 990)
        PARTS[s] = [a, mv(b, round(shift(a, b, 78)))]
        return un(PARTS[s])
    if s in DONE or s in CAN:
        return fb(s)
    if len(s) == 1:
        return block(s)
    i = s[0] if s[0] in ALL else ''
    r = s[len(i):]
    T = 805 if i == 'ㄏ' else 990
    if s == 'ㄏㄋ':
        B = ink(ei.U['ㄋ'].replace('40,690', '40,705'))
        m = ''
    else:
        m = ''
        if r == 'ㄧ':
            return under(i)
        if r == 'ㄨㄝ' and i and (i != 'ㄏ'):
            return ue(i)
        M, f = (r[0], r[1:]) if r[0] in 'ㄧㄨㄩ' else ('', r)
        if len(f) <= 1 and f not in ('ㄨ', 'ㄧ', 'ㄇ', 'ㄅ', 'ㄉ', 'ㄍ', 'ㄭ'):
            return lid.mb(s) if M == 'ㄧ' and f and i else block(s)
        if len(r) == 2 and r[1] in 'ㄧ':
            m = ''
        elif len(r) == 2 and r[0] == 'ㄧ':
            m = 'ㄧ'
        elif len(r) == 3:
            m, r = (r[0], r[1:])
        if m == 'ㄧ' and i and len(r) == 2 and r[0] != 'ㄧ':
            return mid(s, i, r, T)
        if m == 'ㄧ':
            if len(r) == 2 and r[0] == 'ㄧ':
                r = r[1]
            for d in range(120, 300, 6):
                t = T - d
                B = ink(H(r, t - 40), 90.0).transform(1, 0, 0, 1, 0, 40) if r in 'ㄇㄅㄉㄍ' else right(r, t)
                p = over(B, T)
                if clear(p, B) >= 34:
                    break
            else:
                print('tight', s)
            if not i and len(r) == 1:
                return side.sb(s)
            B = un([p, B])
            m = ''
        elif not i and len(r) == 2 and (r[1] != 'ㄧ') and (not m):
            return side.sb(s)
        else:
            B = right(r, T)
    if m == 'ㄨ' and i and (i != 'ㄏ'):
        return four(s, i, r)
    P = []
    if i == 'ㄏ':
        P.append(ink('M 74,872 L 74,500 N -30,-70'))
    elif i:
        P.append(ink(IN3.get(i, II.get(i)) if m else II[i]))
    if m:
        P.append(ink(F('ㄨ', T)))
    P.append(B)
    acc = [P[0]]
    for p in P[1:]:
        acc.append(mv(p, round(shift(un(acc), p, 78 if len(P) < 3 else 64)) + (24 if r == 'ㄭ' else 0)))
    PARTS[s] = acc
    o = un(acc)
    return op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION) if i == 'ㄏ' else o
CAN = cantonese()
NEW = hakka() - DONE - CAN
O_ = 'ㄅㄆㄇㄈㄪㄉㄊㄋㄌㄍㄎㄫㄏㄐㄑㄒㄓㄔㄕㄖㄗㄘㄙㄭㄚㄛㄜㄝㄞㄟㄠㄡㄢㄣㄤㄥㄧㄨㄩ'

def order(S):
    return sorted(S, key=lambda s: [O_.index(c) for c in s])
