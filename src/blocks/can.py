import sys
import man, ei
from man import *
from syllables import cantonese, mandarin, laoguoyin, CF
CF = set(CF)
DONE = set(mandarin()[0]) | laoguoyin()
NW = 90.0

def H(c, h):
    r = lambda k: round(h * k)
    if h < 385 and c == 'ㄎ':
        return f'W 0,290,{h - 55} | M 165,{h - 70} C 160,{h - 105} 135,{h - 140} 100,{h - 165} r 30,-36 B 215,285,185,0 | i 185,0,66'
    if h < 385 and c == 'ㄋ':
        return f'M 20,{h - 42} C 50,{h - 80} 82,{h - 85} 115,{h - 78} C 140,{h - 72} 152,{h - 66} 175,{h - 48} C 222,{h - 72} 226,{h - 105} 202,{h - 135} C 178,{h - 162} 148,{h - 185} 104,{h - 215} E 160 C 215,{h - 185} 250,{r(0.4)} 250,{r(0.29)} C 250,80 208,36 152,0 | i 152,0,66'
    return {'ㄚ': f'Q 0,{h} L 0,{h - 60} L 135,{h - 170} | Q 270,{h} L 270,{h - 54} L 135,{h - 170} q 135,0', 'ㄛ': f'W 0,350,{h - 62} | M 195,{h - 80} L 195,{h - 135} E 130 C 95,{r(0.47)} 66,{r(0.37)} 66,{r(0.24)} C 66,42 112,-10 188,-10 C 240,-10 285,14 326,50', 'ㄝ': f'A 75,{h} L 75,100 L 250,-2 E 325 | Q 250,{h - 14} L 250,{r(0.46)} r 32,-38 | W -35,350,{h - 135}', 'ㆾ': f'Q 15,{h} L 165,0 | Q 315,{h} L 165,0 | W -35,385,{h - 150}', 'ㆿ': f'Q 78,{h - 50} L 76,{h - 140} C 70,{r(0.45)} 40,60 -30,4 | Q 210,{h} L 212,{h - 90} C 220,{r(0.5)} 262,95 335,0 E 395', 'ㄧ': f'Q 0,{h} q 0,0', 'ㄨ': f'Q 225,{h} L 225,{h - 95} L 0,{r(0.26)} r 36,-43 | Q 18,{h} L 18,{h - 95} L 232,{r(0.1)} E 310', 'ㄩ': f'Q 0,{h} L 0,85 L 120,0 | Q 240,{h} L 240,{102 * man.KX - 0 * (man.KX - 1):.0f} E 120', 'ㄇ': f'Q 62,{h - 30} q 62,0 | M 92,{h - 150} E 205 L 285,{h - 110} q 285,0 E 375', 'ㄋ': f'M 20,{h - 50} C 55,{h - 95} 90,{h - 100} 125,{h - 92} C 152,{h - 85} 165,{h - 78} 190,{h - 58} C 245,{h - 85} 248,{h - 125} 222,{h - 160} C 195,{h - 195} 160,{h - 225} 112,{h - 265} E 175 C 235,{h - 225} 272,{r(0.42)} 272,{r(0.31)} C 272,90 225,40 165,0 | i 165,0,78', 'ㄫ': f'W 0,340,{h - 62} | M 122,{h - 80} C 122,{r(0.5)} 85,90 -20,4 | M 245,{h - 80} q 245,0 E 345', 'ㄆ': f'A 70,{h} L 70,{h - 125} C 95,{h - 102} 112,{h - 95} 155,{h - 104} C 195,{h - 112} 225,{h - 116} 268,{h - 82} C 268,{r(0.55)} 150,100 10,0 | M 52,{r(0.5)} C 125,{r(0.4)} 190,90 268,0 E 335', 'ㄊ': f'W 0,285,{h - 95} | A 145,{h} L 145,{h - 150} E 52 L 52,62 r 48,-57 E 150 | M 155,{r(0.42)} r 46,-55 q 201,0 E 300', 'ㄅ': f'A 70,{h} q 70,{r(0.47)} B 190,310,160,0 | i 160,0,84', 'ㄉ': f'A 125,{h} C 125,{r(0.84)} 118,{r(0.66)} 92,{r(0.5)} r 26,-31 B 262,362,300,0 | i 300,0,64 | M 200,{r(0.5)} C 190,{r(0.34)} 120,{r(0.17)} -10,26', 'ㄍ': f'M 14,{h - 100} L 76,{h - 26} C 88,{h - 13} 100,{h - 4} 120,{h - 2} C 150,{h} 168,{h - 22} 196,{h - 2} | M 14,{h - 100} L 74,66 L 128,2 E 182 | M 172,{h - 100} L 234,{h - 26} C 246,{h - 13} 258,{h - 4} 278,{h - 2} C 304,{h} 318,{h - 14} 336,{h - 2} | M 172,{h - 100} L 232,66 L 286,2 E 350', 'ㄣ': f'A 60,{h} q 60,{r(0.42)} E 215 C 290,{r(0.42) + 45} 300,90 120,-22', 'ㄥ': f'A 170,{h} L 20,74 r 56,-67 L 210,7 E 300', 'ㄭ': f'W -10,390,{h - 62} | M 190,{h - 80} L 190,0 | Q 38,{h - 150} q 38,{r(0.3)} | X 38,342,{r(0.44)} | M 342,{r(0.44)} q 342,{r(0.24)}', 'ㄎ': f'W 0,310,{h - 62} | M 175,{h - 78} C 170,{h - 130} 142,{h - 180} 102,{h - 218} r 34,-40 B 232,318,200,0 | i 200,0,82'}[c]
I2 = dict(I)
I2.update({'ㄒ': 'W 0,310,930 | M 185,912 q 185,40', 'ㆼ': 'M 225,975 L 40,600 L 320,42 E 395 | Q 330,800 L 328,640 C 322,480 160,210 0,44', 'ㆽ': 'W 0,370,870 | M 185,850 L 40,560 L 320,42 E 395 | Q 330,650 L 328,530 C 320,400 165,190 0,44', 'ㄧ': 'Q 0,985 q 0,40', 'ㄨ': F('ㄨ', 990)})
IN2 = dict(IN)
IN2.update({'ㆼ': 'M 200,975 L 40,610 L 285,42 E 350 | Q 292,800 L 290,640 C 284,480 145,210 0,44', 'ㆽ': 'W 0,330,870 | M 168,850 L 40,570 L 285,42 E 350 | Q 292,650 L 290,530 C 282,400 145,190 0,44'})
ei.U.update({'ㄐ': 'Q 62,650 q 62,250 E 240 | Q 240,765 q 240,-120', 'ㄑ': 'M 330,765 E 300 C 275,715 235,705 190,725 C 155,740 138,735 118,703 L 30,500 L 215,42 E 290', 'ㄒ': 'W 0,300,690 | M 180,672 q 180,40 E 290', 'ㄧ': 'Q 60,765 q 60,40 E 168', 'ㆼ': 'M 195,755 L 40,480 L 285,42 E 350 | Q 290,640 L 288,510 C 282,390 145,180 0,44', 'ㆽ': 'W 0,325,690 | M 165,672 L 40,450 L 285,42 E 350 | Q 290,530 L 288,420 C 280,320 145,170 0,44'})

def full(c, t, nar, last):
    if c == 'ㆾ':
        d = 130 if nar else 160
        return f'Q 15,{t - 5} L {15 + d},40 | Q {15 + 2 * d},{t - 5} L {15 + d},40 | W -40,{2 * d + 75},{t - 300}'
    if c == 'ㄇ':
        return f'Q 66,{t - 20} q 66,40 | M 96,{t - 140} E 215 L 300,{t - 105} q 300,40 E 405'
    if c == 'ㄫ':
        return f'W 0,360,{t - 90} | M 128,{t - 110} C 128,{round(t * 0.6)} 90,250 -20,44 | M 262,{t - 110} q 262,40 E 375'
    if c == 'ㄧ':
        return F('ㄧ', t, inner=not last)
    if c == 'ㄩ':
        return F('ㄩw', t)
    return (FN if nar else F)(c, t) if c != 'ㄨ' else F('ㄨ', t, low=True)

def parse(s):
    i = s[0] if len(s) > 1 and s[0] in 'ㄅㄆㄇㄈㄉㄊㄋㄌㄍㄎㄫㄏㄐㄑㄒㆼㆽ' else ''
    r = s[len(i):]
    m = ''
    if r not in CF and len(r) > 1 and (r[0] in 'ㄧㄨ') and (r[1:] in CF):
        m, r = (r[0], r[1:])
    return (i, m, r)
SH = {'ㄝ': 1.2, 'ㄧ': 0.85, 'ㄊ': 1.08, 'ㄇ': 0.95, 'ㄫ': 0.95, 'ㄅ': 0.95, 'ㄉ': 1.0, 'ㄍ': 0.95, 'ㄣ': 0.9, 'ㄥ': 0.8, 'ㄭ': 1.05}
_s = {}

def stack(v, e, T):
    if (v, e, T, man.KX) in _s:
        return _s[v, e, T, man.KX]
    a = T - 40
    NW = 78.0 if T < 900 else 90.0
    w = SH.get(v, 1) / (SH.get(v, 1) + SH.get(e, 1))
    c = lambda P: (P.bounds[0] + P.bounds[2]) / 2
    ce = {'ㄇ': -25, 'ㄫ': -20, 'ㄊ': -20, 'ㄆ': -15, 'ㄨ': -20, 'ㄅ': -10, 'ㄉ': 0, 'ㄍ': 0, 'ㄣ': -10, 'ㄥ': -20}.get(e, 0)
    for gap in range(20, 120, 8):
        hv = round((a - gap) * w)
        he = round((a - gap) * (1 - w))
        p = ink(H(v, hv), NW).transform(1, 0, 0, 1, 0, T - hv)
        q = ink(H(e, he), NW)
        q = q.transform(1, 0, 0, 1, c(p) - c(q) - ce, 40)
        lo = edges(p.transform(0, 1, 1, 0, 0, 0))[0]
        hi = edges(q.transform(0, 1, 1, 0, 0, 0))[1]
        if min((lo[k] - hi[max(0, k - 2):k + 3].max() for k in range(124) if lo[k] < 8000.0)) >= 26:
            break
    else:
        print('tight', v, e, T)
    _s[v, e, T, man.KX] = un([p, q])
    return _s[v, e, T, man.KX]

def cb(s):
    i, m, r = parse(s)
    if s in DONE or s in ('ㄒㄨ', 'ㄒㄧㄨ', 'ㄏㄧㄨ'):
        return block(s)
    if r == 'ㄟ' and i != 'ㄏ' and (not (i and m)):
        return ei.bl(s)
    T = 805 if i == 'ㄏ' else 990
    K = []
    if m:
        K.append(m)
    if len(r) == 2 and (r[1] == 'ㄧ' or r == 'ㄧㄨ'):
        K += list(r)
    elif len(r) == 2:
        K.append(r)
    else:
        K.append(r)
    three = len(K) + bool(i) > 2
    W3 = 64 if three else 78
    P = []
    if i == 'ㄏ':
        P.append(ink('M 74,872 L 74,500 N -30,-70'))
    elif i:
        P.append(ink(IN2.get(i, I2[i]) if three else I2[i]))
    tl = None
    for k, c in enumerate(K):
        last = k == len(K) - 1
        if len(c) == 2:
            P.append(stack(c[0], c[1], T))
        else:
            z = full(c, T, three, last)
            if '~' in z:
                tl = z
            P.append(ink(z.split('~')[0]))
    acc = [P[0]]
    for k, p in enumerate(P[1:], 1):
        x = round(shift(un(acc), p, W3))
        if tl and i == 'ㄐ' and (len(P) == 2):
            x += 36
        if tl and k == len(P) - 1:
            p = ink(tail(tl, x, max(410 if i == 'ㄐ' else 100, 0.21 * (x + 250))))
        acc.append(mv(p, x))
    PARTS[s] = acc
    o = un(acc)
    if i == 'ㄏ':
        o = op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION)
    return o
O = 'ㄅㄆㄇㄈㄉㄊㄋㄌㄍㄎㄫㄏㆼㆽㄐㄑㄒㄚㆿㄛㄝㆾㄞㄟㄠㄡㄢㄣㄤㄥㄧㄨㄩ'

def order():
    S = cantonese()
    return sorted(S, key=lambda s: [O.index(c) for c in s])
