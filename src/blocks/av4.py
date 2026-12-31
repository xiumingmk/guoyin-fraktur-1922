import sys
import math
import gee2b as G
from gee2b import S
from letters import way
T = {'ㄧ': 'Q 60,665 q 60,38 E 200', 'ㄩ': 'Q 60,665 q 60,120 L 240,42 | Q 346,665 L 346,131 E 240', 'ㄒ': 'W 10,430,670 | M 224,652 q 224,38 E 364', 'ㄇ': 'Q 66,630 q 66,38 | M 96,556 E 240 L 344,585 q 344,38 E 484', 'ㄐ': 'Q 60,665 q 60,190 E 300 | Q 300,780 q 300,-150', 'ㄛ': 'W 20,400,670 | M 214,650 q 214,400 E 158 C 112,288 60,262 60,206 C 60,106 130,46 230,46 C 290,46 330,78 376,116.6', 'ㄕ': 'W 20,390,670 L 340,390 | M 100,374 L 320,374 | Q 84,462 L 84,300 N -50,-150', 'ㄍ': 'M 20.2,650.0 L 112.2,755.8 C 126.2,771.9 140.2,786.8 172.2,787.8 C 236.2,789.8 280.2,754.8 331.2,797.6 L 355.2,817.7 | M 20.2,650.0 L 134,120 L 194,42 E 290 | M 284.2,650.0 L 376.2,755.8 C 390.2,771.9 404.2,786.8 436.2,787.8 C 500.2,789.8 544.2,754.8 595.2,797.6 L 619.2,817.7 | M 284.2,650.0 L 398,120 L 458,42 E 532'}
NX, NY = (math.cos(math.radians(40)), math.sin(math.radians(40)))

def pts(s, sx=1.0):
    import re
    out = []
    for st in way(s, sx).split('|'):
        t = st.replace(',', ' ').split()
        i = 0
        p = []
        n = {'M': 2, 'L': 2, 'C': 6}
        while i < len(t):
            k = t[i]
            if k not in n:
                i += 1
                continue
            v = list(map(float, t[i + 1:i + 1 + n[k]]))
            i += 1 + n[k]
            if k != 'C':
                p.append(tuple(v))
            else:
                a = p[-1]
                b, c, d = (v[:2], v[2:4], v[4:])
                p += [tuple(((1 - u) ** 3 * a[j] + 3 * (1 - u) ** 2 * u * b[j] + 3 * (1 - u) * u * u * c[j] + u ** 3 * d[j] for j in (0, 1))) for u in [q / 24 for q in range(1, 25)]]
        if len(p) > 1:
            out.append(p)
    return out

def pushes(s):
    bad = []
    for p in pts(s):
        for a, b in zip(p, p[1:]):
            dx, dy = (b[0] - a[0], b[1] - a[1])
            l = math.hypot(dx, dy)
            if l < 1:
                continue
            wide = abs(dx * NY - dy * NX) / l
            if wide > 0.21 and -dx * -NY - dy * NX < 0:
                bad.append((tuple(map(round, a)), tuple(map(round, b)), round(wide, 2)))
    return bad
