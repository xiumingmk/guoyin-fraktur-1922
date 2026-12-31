import sys
import hak, can, man, side, flat, lie
from can import *
from hak import ALL, four as _four
from lie import clear, base, lid
from flat import over, under
from wide import W_
from syllables import hokkien

def ring(x, y, k):
    f = lambda a, b: f'{x + a * k:.0f},{y + b * k:.0f}'
    return f'M {x},{y} E {x - 80 * k:.0f} C {f(-132, -111)} {f(-236, -141)} {f(-236, -200)} C {f(-236, -287)} {f(-179, -345)} {f(-104, -345)} C {f(-61, -345)} {f(-38, -321)} {f(0, -284)}'

def box(x, y, xr, x1, y1):
    a = y + (xr - 55 - x) * 0.8391
    return f'M {x},{y} E {xr - 55} L {xr},{a - 66:.0f} L {xr},{y1 + (xr - x1) * 0.8391:.0f} E {x1}'

def V(c, t):
    r = lambda k: round(t * k)
    m = round((t + 40) / 2)
    if c == 'ㆤ':
        return f'A 80,{t} L 80,170 L 285,42 E 365 | W -40,375,{t - 290} L 338,{t - 460}'
    if c == 'ㆥ':
        return f'A 80,{t} L 80,170 L 270,42 | W -40,375,{t - 300} | ' + box(200, 190, 415, 270, 42)
    if c == 'ㆦ':
        return f'W 0,370,{t - 130} | M 250,{t - 150} L 45,165 r 82,-98 L 285,64 E 375'
    if c == 'ㆧ':
        return f'W 0,370,{t - 130} | M 250,{t - 150} L 45,165 r 82,-98 L 268,64 | ' + box(195, 190, 415, 268, 62)
    if c == 'ㆨ':
        return f'Q 215,{t} L 215,{m + 80} L 10,{m - 90} q 10,40 | Q 10,{t} L 10,{m + 80} L 215,{m - 90} q 215,40 E 323 | M 180,{m + 165} L 300,{m + 165} E 375'
    if c == 'ㆩ':
        return f'Q 20,{t - 5} L 20,{t - 90} L 170,{t - 215} | Q 320,{t - 5} L 320,{t - 80} L 170,{t - 215} q 170,40 | ' + ring(170, 350, 0.87)
    if c == 'ㆪ':
        return f'Q 200,{t} q 200,40 | ' + ring(200, 420, 0.95)
    if c == 'ㆫ':
        return f'Q 195,{t} L 195,{m + 80} L 0,{m - 80} q 0,40 | Q 0,{t} L 0,{m + 80} L 172,{m - 65} L 205,42 | ' + box(180, 215, 350, 205, 42)
    if c == 'ㆬ':
        return f'Q 62,{t - 20} q 62,40 | M 92,{t - 140} E 170 L 238,{t - 105} q 238,40 | M 268,{t - 140} E 346 L 414,{t - 105} q 414,40 E 520'
    if c == 'ㆭ':
        return f'W -10,470,{t - 90} | M 95,{t - 110} C 95,{r(0.6)} 62,250 -40,44 | M 232,{t - 110} q 232,40 | M 372,{t - 110} q 372,40 E 480'
    if c == 'ㆮ':
        return f'W 0,425,{t - 120} | Q 45,{r(0.7)} L 45,{r(0.53)} r 38,-46 E 300 L 368,{r(0.63)} q 368,40 E 478 | M 210,{t - 138} q 210,40 | ' + ring(210, 330, 0.82)
    if c == 'ㆯ':
        z = lambda v: round(v * t / 990)
        return f'M 400,{t - 5} E 366 C 315,{z(895)} 255,{z(980)} 188,{z(920)} C 118,{z(862)} 62,{z(820)} 62,{z(740)} C 62,{z(670)} 135,{z(590)} 218,{z(490)} | M 310,{z(735)} C 350,{z(675)} 345,{z(590)} 296,{z(530)} C 220,{z(440)} 75,{z(350)} 50,190 L 165,42 L 285,42 | ' + box(150, 165, 440, 285, 42)
    if c == 'ㆰ':
        return f'Q 75,{t - 5} L 75,{t - 90} L 225,{t - 210} | Q 375,{t - 5} L 375,{t - 85} L 225,{t - 210} q 225,40 | Q 58,{r(0.53)} q 58,40 | X 70,398,{r(0.49)} | M 398,{r(0.49) - 18} q 398,40 E 505'
    if c == 'ㆱ':
        return f'W 0,450,{t - 130} | Q 50,{r(0.66)} q 50,40 | X 60,405,{r(0.62)} | M 405,{r(0.62) - 18} q 405,40 E 512 | M 232,{t - 150} L 232,{r(0.38)} E 172 r 68,-81 E 315'
    if c == 'ㆲ':
        return f'W 0,390,{t - 90} | M 200,{t - 108} L 200,70 | W -10,410,52'
_H = can.H

def H(c, h):
    r = lambda k: round(h * k)
    if c == 'ㆤ':
        return f'A 75,{h} L 75,95 L 250,-2 E 325 | W -35,345,{h - 135} L 312,{h - 135 - r(0.27)}'
    if c == 'ㆥ':
        return f'A 75,{h} L 75,95 L 230,-2 | W -35,335,{h - 135} | ' + box(170, 120, 370, 230, -2)
    if c == 'ㆦ':
        return f'W 0,350,{h - 62} | M 235,{h - 80} L 48,100 r 70,-83 L 262,16 E 345'
    if c == 'ㆧ':
        return f'W 0,350,{h - 62} | M 235,{h - 80} L 48,100 r 70,-83 L 245,16 | ' + box(175, 125, 380, 245, 14)
    if c == 'ㆨ':
        return f'Q 225,{h} L 225,{h - 95} L 0,{r(0.26)} r 36,-43 | Q 18,{h} L 18,{h - 95} L 232,{r(0.1)} E 310 | M 185,{r(0.61)} L 305,{r(0.61)} E 375'
    if c == 'ㆩ':
        return f'Q 0,{h} L 0,{h - 60} L 145,{h - 172} | Q 290,{h} L 290,{h - 54} L 145,{h - 172} q 145,0 | ' + ring(145, 205, 0.6)
    if c == 'ㆪ':
        return f'Q 165,{h} q 165,0 | ' + ring(165, min(r(0.66), 290), min(0.7, h * 0.0019))
    if c == 'ㆫ':
        return f'Q 225,{h} L 225,{h - 95} L 0,{r(0.26)} r 36,-43 | Q 18,{h} L 18,{h - 95} L 205,{r(0.26)} L 225,0 | ' + box(205, 130, 355, 225, 0)
    if c == 'ㆬ':
        return f'Q 58,{h - 20} q 58,0 | M 88,{h - 125} E 160 L 220,{h - 92} q 220,0 | M 250,{h - 125} E 322 L 382,{h - 92} q 382,0 E 470'
    if c == 'ㆭ':
        return f'W 0,420,{h - 62} | M 90,{h - 80} C 90,{r(0.5)} 62,90 -25,4 | M 215,{h - 80} q 215,0 | M 342,{h - 80} q 342,0 E 432'
    if c == 'ㆮ':
        return f'W 0,410,{h - 62} | Q 40,{r(0.66)} L 40,{r(0.48)} r 32,-38 E 285 L 345,{r(0.58)} q 345,0 E 430 | M 200,{h - 80} q 200,0 | ' + ring(200, min(180, r(0.36)), 0.5)
    if c == 'ㆯ':
        z = lambda v: round(v * h / 990) - 14
        return f'M 375,{h} E 345 C 298,{z(900)} 240,{z(1010)} 175,{z(940)} C 112,{z(872)} 62,{z(830)} 62,{z(750)} C 62,{z(680)} 130,{z(600)} 205,{z(520)} | M 295,{z(760)} C 335,{z(690)} 330,{z(620)} 285,{z(555)} C 215,{z(455)} 75,{z(370)} 50,120 L 150,0 L 262,0 | ' + box(140, 115, 410, 262, 0)
    if c == 'ㄠ':
        z = lambda v: round(v * h / 990) - 14
        return f'M 375,{h} E 345 C 298,{z(900)} 240,{z(1010)} 175,{z(940)} C 112,{z(872)} 62,{z(830)} 62,{z(750)} C 62,{z(680)} 130,{z(600)} 205,{z(520)} | M 295,{z(760)} C 335,{z(690)} 330,{z(620)} 285,{z(555)} C 215,{z(455)} 75,{z(370)} 50,120 L 150,0 E 245 | M 285,{z(300)} r 105,-125'
    if c == 'ㄜ':
        return f'W 0,345,{h - 135} | A 180,{h} L 180,{h - 190} E 122 C 88,{r(0.42)} 62,{r(0.33)} 62,{r(0.22)} C 62,42 108,-10 184,-10 C 236,-10 281,14 322,50'
    if c == 'ㄞ':
        return f'W 0,400,{h - 62} | M 222,{h - 80} C 222,{r(0.58)} 150,{r(0.2)} 20,0 | Q 50,{r(0.72)} L 50,{r(0.42)} E 262 r 50,-60 L 312,50 r 38,-45 E 425'
    if c == 'ㄏ':
        return f'M 66,{h - 84} L 66,{r(0.48)} N -20,-20 | M 66,{h - 84} E 128 C 186,{h} 250,{h - 56} 350,{h - 26}'
    if c == 'ㄌ':
        return f'Q 50,{h - 85} L 8,{r(0.46)} r 32,-38 B 285,{r(0.62)},278,0 | i 278,0,76 | A 215,{h} C 215,{r(0.6)} 150,{r(0.27)} -30,4'
    if c == 'ㄗ':
        return f'W 0,350,{h - 62} C 350,{r(0.72)} 340,{r(0.52)} 250,{r(0.4)} | i 250,{r(0.4)},52 | A 88,{h - 150} L 88,110 C 88,55 72,22 8,0'
    if c == 'ㄘ':
        return f'A 172,{h} q 172,{r(0.42)} E 295 C 358,{r(0.42)} 365,{r(0.15)} 200,0 | W 0,365,{h - 135}'
    if c == 'ㄙ':
        return f'M 205,{h - 20} L 205,{r(0.46)} E 45 L 160,0 E 250 | M 292,{r(0.36)} r 118,-140'
    if c == 'ㆠ':
        return f'A 85,{h} q 85,{r(0.5)} B 215,{r(0.62)},215,-6 | M 340,300 E 85 L 85,84 L 215,-6'
    if c == 'ㆣ':
        return f'M 14,{h - 100} L 76,{h - 26} C 88,{h - 13} 100,{h - 4} 120,{h - 2} C 150,{h} 168,{h - 22} 196,{h - 2} | M 14,{h - 100} L 74,66 L 128,2 E 182 | M 172,{h - 100} L 234,{h - 26} C 246,{h - 13} 258,{h - 4} 278,{h - 2} C 304,{h} 318,{h - 14} 336,{h - 2} | M 172,{h - 100} L 228,66 L 282,2 | ' + box(240, 125, 410, 282, 2)
    if c == 'ㆡ':
        return f'W 0,360,{h - 62} C 360,{r(0.72)} 350,{r(0.52)} 265,{r(0.42)} | i 265,{r(0.42)},52 | A 125,{h - 150} q 125,0 | ' + ring(125, 190, 0.55)
    return _H(c, h)
can.H = H
hak.H = H
lie.H = H
flat.H = H
SH.update({'ㆤ': 1.15, 'ㆥ': 1.25, 'ㆦ': 1.05, 'ㆧ': 1.15, 'ㆨ': 1.1, 'ㆩ': 1.25, 'ㆪ': 1.05, 'ㆫ': 1.2, 'ㆬ': 1.0, 'ㆭ': 1.0, 'ㆮ': 1.4, 'ㆯ': 1.55, 'ㄠ': 1.5, 'ㄜ': 1.2, 'ㄞ': 1.25, 'ㄏ': 0.72, 'ㄌ': 1.1, 'ㄗ': 1.0, 'ㄘ': 1.0, 'ㄙ': 1.0, 'ㆠ': 1.05, 'ㆣ': 1.1, 'ㆡ': 1.15})
I2.update({'ㆠ': 'A 90,990 q 90,500 B 225,420,225,8 | M 365,332 E 90 L 90,100 L 225,8', 'ㆣ': 'M 20,860 L 92,946 C 106,962 120,976 142,978 C 180,980 204,952 234,980 | M 20,860 L 96,120 L 142,64 E 198 | M 188,860 L 260,946 C 274,962 288,976 310,978 C 340,980 354,962 372,980 | M 188,860 L 264,115 L 322,46 | ' + box(278, 190, 452, 322, 46), 'ㆢ': 'Q 70,860 q 70,520 E 275 | Q 275,985 q 275,-70 | ' + ring(275, 310, 0.92), 'ㆡ': 'W 0,375,870 C 375,730 367,540 290,420 | i 290,420,56 | A 140,700 q 140,-50 | ' + ring(140, 320, 0.88)})
hak.II.update({k: I2[k] for k in 'ㆠㆣㆢㆡ'})
W_.update({'ㆠ': 'A 170,720 q 170,340 B 300,470,275,-12 | M 450,344 E 150 L 150,92 L 275,-12', 'ㆣ': 'M 20,600 L 112,696 C 132,714 152,724 182,724 C 230,726 262,696 302,726 | M 20,600 L 125,80 L 184,14 E 262 | M 255,600 L 347,696 C 367,714 387,724 417,724 C 455,726 480,704 505,726 | M 255,600 L 352,76 L 418,2 | ' + box(375, 150, 580, 418, 2), 'ㆢ': 'Q 90,600 q 90,370 E 370 | Q 370,725 q 370,-10 | ' + ring(370, 300, 0.88)})
man.I.update({k: I2[k] for k in 'ㆠㆣㆢㆡ'})
_sp = man.split

def split(s):
    if s[0] in 'ㆠㆣㆢㆡ':
        r = s[1:]
        m = r[0] if r and r[0] in 'ㄧㄨㄩ' else ''
        return (s[0], m, r[len(m):])
    return _sp(s)
man.split = split
XT = {'ㆴ': 'ㄅ', 'ㆵ': 'ㄉ', 'ㆻ': 'ㄍ', 'ㆷ': 'ㄏ'}
NV = 'ㆤㆥㆦㆧㆨㆩㆪㆫㆬㆭㆮㆯㆰㆱㆲ'
INI = ALL + 'ㆠㆣㆢㆡ'

def tall(c, t):
    return V(c, t) if c in NV else full(c, t, False, True).split('~')[0]

def col(v, e, T):
    if not e:
        return ink(tall(v, T), 100.0 if T > 900 else 92.0)
    return lidx(e, T) if v == 'ㄧ' else stack(v, e, T)

def lidx(e, T):
    q = ink(H(e, T - (150 if T > 900 else 135)), 92.0).transform(1, 0, 0, 1, 0, 40)
    for h in range(T - 150, 300, -8):
        q = ink(H(e, h), 92.0).transform(1, 0, 0, 1, 0, 40)
        p = over(q, T)
        if clear(p, q) >= 34:
            return un([p, q])

def lidv(v, e, T):
    for d in range(120, 300, 6):
        B = col(v, e, T - d)
        p = over(B, T)
        if clear(p, B) >= 34:
            return un([p, B])
    print('tight', v, e)
    return un([p, B])

def uv(v):
    if v == 'ㄧ':
        return base('ㄨ', 990)
    for g in range(500, 380, -8):
        q = ink(H(v, g), 92.0).transform(1, 0, 0, 1, 0, 40)
        xs = [p[0] for z, a in q.segments for p in a if p[1] > 150]
        c = (min(xs) + max(xs)) / 2
        u = ink(H('ㄨ', 470), 92.0).transform(1, 0, 0, 1, c - 125 * man.KX, 520)
        if clear(u, q) >= 34:
            return un([u, q])
    print('tight ㄨ', v)
    return un([u, q])

def parse_(s):
    i = s[0] if len(s) > 1 and s[0] in INI else ''
    r = s[len(i):]
    e = ''
    if len(r) > 1 and r[-1] in XT:
        e = XT[r[-1]]
        r = r[:-1]
    if r[-1] == 'ㄣ' and len(r) == 2 and (r[0] == 'ㆨ'):
        e = 'ㄣ'
        r = 'ㆨ'
    m = r[0] if len(r) == 2 else ''
    return (i, m, r[-1], e)

def upright(s):
    r = s[2:]
    if len(r) == 1 and r in 'ㄚㄛㄜㄝㄞㄟㄠㄡㄢㄣㄤㄥ':
        return block(s)
    if len(r) == 2 and r[1] == 'ㄧ':
        return None
    e = XT.get(r[-1], r[-1]) if len(r) == 2 or r in XT else r
    B = col(r[0], e, 805) if len(r) == 2 else ink(tall(r, 805)) if r in NV or r in 'ㄇㄫㄨㄩㆾ' else ink(H(e, 765), 92.0).transform(1, 0, 0, 1, 0, 40)
    return hak.mid(s, 'ㄏ', '--', 805, B)

def kb(s):
    if len(s) > 2 and s[1] == 'ㄧ' and (s[0] in 'ㄏㄬ'):
        P = upright(s)
        if P is not None:
            return P
    if s == 'ㆠㄧ':
        P = [ink(I2['ㆠ']), ink(F('ㄧ', 990))]
        PARTS[s] = [P[0], mv(P[1], round(shift(*P, 78)))]
        return un(PARTS[s])
    if s in OLD:
        return hak.hb(s)
    i, m, v, e = parse_(s)
    T = 805 if i == 'ㄏ' else 990
    w = 78
    P = []
    if i and (not e) and (v in 'ㄚㄛㄜㄞㄠㄢㄣㄤㄥ') and (i != 'ㄏ'):
        return lid_mb(s) if m == 'ㄧ' else block(s)
    if not i:
        if m:
            P = [ink(F(m, 990, inner=m == 'ㄧ')), col(v, e, 990)]
        elif e and v != 'ㄧ':
            P = [ink(tall(v, 990)), ink({'ㄅ': I['ㄅ'], 'ㄉ': I['ㄉ'], 'ㄍ': I['ㄍ'], 'ㄣ': F('ㄣ', 990).replace('~', ''), 'ㄏ': 'M 74,872 L 74,500 N -30,-70 | M 74,872 E 150 C 215,992 290,925 400,955'}[e])]
        else:
            return col(v, e, 990) if e else ink(tall(v, 990))
    elif m == 'ㄧ' and e:
        return hak.mid(s, i, v + e, T, col(v, e, T))
    elif i == 'ㄏ':
        P = [ink('M 74,872 L 74,500 N -30,-70')]
        if m == 'ㄨ':
            P += [ink(F('ㄨ', T)), col(v, e, T)]
            w = 64
        else:
            P.append(lidv(v, e, T) if m else col(v, e, T))
    elif m == 'ㄨ' and e:
        P = [stack(i, 'ㄨ', 990), col(v, e, 990)]
    elif m == 'ㄨ':
        P = [ink(I2[i]), uv(v)]
    elif m == 'ㄧ':
        P = [ink(I2[i]), lidv(v, e, 990)]
    elif v == 'ㄧ' and (not e):
        return under(i)
    else:
        P = [ink(I2[i]), col(v, e, 990)]
    acc = [P[0]]
    for p in P[1:]:
        acc.append(mv(p, round(shift(un(acc), p, w))))
    PARTS[s] = acc
    o = un(acc)
    return op(o, ink(arch(round(o.bounds[2] - 45))), PathOp.UNION) if i == 'ㄏ' else o
OLD = DONE | cantonese() | hak.hakka()
NEW = hokkien() - OLD
O_ = 'ㄅㄆㄇㆠㄉㄊㄋㄌㄍㄎㄫㆣㄏㄐㄑㄒㆢㄗㄘㄙㆡㄚㆩㄛㆦㆧㄜㄝㆤㆥㄞㆮㄠㆯㆰㆱㆲㆬㆭㄢㄣㄤㄥㄧㆪㄨㆫㆨㄩㆴㆵㆻㆷ'

def order(S):
    return sorted(S, key=lambda s: [O_.index(c) for c in s])
import wid
from lid import mb as lid_mb
