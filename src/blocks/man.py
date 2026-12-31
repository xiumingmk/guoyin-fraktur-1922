import sys
import re, numpy as np, bl4
from bl4 import ink, nib, Image, io, cairosvg
from pathops import op, PathOp, Path
MIN = 24
TIGHT = 74
from bl1 import way, wr
GUARD = []
_I = {}
KX = 1.0

def sh(st, dx, dy):
    o = []
    for z in st.split('|'):
        n = [0]

        def f(m):
            n[0] += 1
            D = z.strip().startswith('D')
            a, b = (float(m[1]), float(m[2]))
            if D and n[0] == 2:
                return m[0]
            if D and n[0] == 3:
                return f'{a + dx:.2f},{b:.2f}'
            return f'{a + dx:.2f},{b + dy:.2f}'
        o.append(re.sub('(-?[\\d.]+),(-?[\\d.]+)', f, z))
    return '|'.join(o)

def tryw(st, dx, dy):
    try:
        return wr(sh(st, dx, dy)).transform(1, 0, 0, 1, -dx, -dy)
    except Exception:
        return None

def inkA(s, w=100.0):
    global KX
    k, KX = (KX, 1.0)
    try:
        return ink(s, w)
    finally:
        KX = k

def ink(s, w=100.0):
    kx = 1.0 if s.startswith('M 74,') else KX
    if (s, w, kx) in _I:
        return _I[s, w, kx]
    o = (nib.W, nib.T, nib.R)
    nib.W = w
    nib.T = 20.0
    nib.R = 10.0
    L = []
    for part in s.split('|'):
        st = way(part, kx)
        c = [p for p in (tryw(st, dx, dy) for dx, dy in ((0, 0), (7.37, 3.11), (-5.13, 8.73))) if p is not None]
        a = [abs(p.area) for p in c]
        L.append(c[0] if a[0] > 0.997 * max(a) else c[a.index(max(a))])
        r = tryw(way(part, kx + 0.017), 2.1, -1.7)
        if r is not None and abs(L[-1].area) < 0.965 * abs(r.area):
            GUARD.append((s[:30], w, kx, round(abs(L[-1].area) / abs(r.area), 2)))
            L[-1] = r
    nib.W, nib.T, nib.R = o
    P = L[0]
    for q in L[1:]:
        u = op(P, q, PathOp.UNION)
        if abs(u.area) < 0.997 * max(abs(P.area), abs(q.area)):
            u = op(P.transform(1, 0, 0, 1, 0.3, 0.2), q, PathOp.UNION)
            print('union', s[:30])
        P = u
    _I[s, w, kx] = P
    return P
I = {'ㄅ': 'A 90,990 q 90,480 B 205,365,165,42 | i 165,42,105', 'ㄆ': 'A 80,990 L 80,750 C 108,775 126,790 180,780 C 225,770 270,760 322,804 C 322,580 175,220 10,44 | M 56,530 C 140,430 225,235 325,42 E 400', 'ㄇ': 'Q 66,870 q 66,38 | M 96,756 E 215 L 300,790 q 300,38 E 412', 'ㄈ': 'W 0,330,870 | M 225,850 E 145 C 85,690 50,560 50,420 C 50,180 120,46 230,46 C 285,46 320,70 365,112', 'ㄉ': 'A 180,990 C 180,810 172,680 132,530 r 26,-31 B 362,470,395,40 | i 395,40,90 | M 258,585 C 258,400 180,190 20,44', 'ㄊ': 'W 0,290,780 | A 150,990 L 150,700 E 56 L 56,110 r 56,-67 E 165 | M 160,420 r 58,-70 q 218,40', 'ㄋ': 'M 40,870 C 84,810 130,800 175,810 C 210,818 222,825 250,850 C 322,820 330,770 302,715 C 270,650 225,600 150,520 E 222 C 295,560 340,460 340,340 C 340,200 275,120 200,42 | i 200,42,115', 'ㄌ': 'Q 40,830 L -20,420 r 36,-43 B 315,405,300,42 | i 300,42,90 | A 215,1010 C 215,620 150,150 -50,-60', 'ㄍ': 'M 20,860 L 92,946 C 106,962 120,976 142,978 C 180,980 204,952 234,980 | M 20,860 L 96,120 L 142,64 E 198 | M 188,860 L 260,946 C 274,962 288,976 310,978 C 340,980 354,962 372,980 | M 188,860 L 264,120 L 310,64 E 380', 'ㄎ': 'W 0,330,870 | M 195,847 C 190,730 155,630 115,555 | M 80,585 r 56,-67 B 250,365,195,42 | i 195,42,110', 'ㄐ': 'Q 70,860 q 70,300 E 270 | Q 270,985 q 270,-120', 'ㄑ': 'M 420,980 E 388 C 355,922 300,910 240,934 C 190,952 165,945 140,905 L 30,640 L 285,42 E 365', 'ㄓ': 'Q 90,890 q 90,330 | X 90,390,390 | Q 390,890 q 390,330 | A 240,990 L 240,70 | W 20,445,50', 'ㄔ': 'M 330,985 E 275 C 240,910 180,965 120,900 C 68,845 60,780 112,758 C 175,732 288,742 288,630 C 288,530 155,470 0,310 | M 215,545 L 215,90 r 44,-52 E 335', 'ㄕ': 'W 0,335,870 L 290,520 | M 90,500 L 270,500 | Q 78,600 L 78,380 N -45,-130', 'ㄖ': 'A 62,880 L 62,190 L 205,42 | K 62 200,890 C 320,790 385,640 385,480 C 385,300 285,130 205,42 | M 180,560 r 72,-86 | M 100,340 E 350', 'ㄗ': 'W 0,360,870 C 360,730 352,520 265,390 | i 265,390,56 | A 78,700 L 78,190 C 78,80 66,0 20,-60', 'ㄘ': 'A 170,990 q 170,430 E 280 C 345,395 355,84 205,-60 | W 0,350,750', 'ㄙ': 'M 205,890 L 205,500 E 45 L 165,42 E 250 | M 290,262 r 130,-155'}
I.update({'ㄪ': 'W 0,350,870 | M 172,850 C 172,600 126,250 -30,44 | M 148,545 B 262,385,320,42 | i 320,42,95', 'ㄫ': 'W 0,360,870 | M 128,850 C 128,600 90,250 -40,44 | M 262,850 q 262,38 E 375'})
IN = {'ㄉ': 'A 145,990 C 145,810 137,680 104,530 r 26,-31 B 285,380,318,40 | i 318,40,80 | M 218,585 C 218,400 145,190 10,44', 'ㄌ': 'Q 40,830 L -10,420 r 34,-41 B 275,355,255,42 | i 255,42,80 | A 195,1010 C 195,620 135,150 -50,-60', 'ㄖ': 'A 62,880 L 62,190 L 180,42 | K 62 180,890 C 285,790 335,640 335,480 C 335,300 250,130 180,42 | M 158,560 r 66,-79 | M 100,350 E 300', 'ㄕ': 'W 0,290,870 L 250,520 | M 90,500 L 230,500 | Q 78,600 L 78,380 N -45,-130', 'ㄗ': 'W 0,310,870 C 310,730 302,520 225,390 | i 225,390,50 | A 78,700 L 78,190 C 78,80 66,0 20,-60', 'ㄑ': 'M 355,980 E 325 C 295,922 250,910 200,934 C 162,952 142,945 122,905 L 30,640 L 230,42 E 305', 'ㄋ': 'M 40,870 C 78,810 115,800 155,810 C 185,818 195,825 220,850 C 282,820 290,770 265,715 C 238,650 200,600 135,520 E 200 C 262,560 298,460 298,340 C 298,200 240,120 172,42 | i 172,42,100', 'ㄆ': 'A 80,990 L 80,750 C 104,775 120,790 165,780 C 203,770 240,760 284,804 C 284,580 155,220 10,44 | M 56,530 C 126,430 198,235 285,42 E 350', 'ㄇ': 'Q 66,870 q 66,38 | M 96,756 E 190 L 262,790 q 262,38 E 368', 'ㄈ': 'W 0,290,870 | M 200,850 E 128 C 78,690 48,560 48,420 C 48,180 112,46 205,46 C 252,46 282,68 322,106', 'ㄎ': 'W 0,300,870 | M 178,847 C 174,730 142,630 104,555 | M 72,585 r 54,-65 B 225,330,175,42 | i 175,42,95'}
IN.update({'ㄪ': 'W 0,310,870 | M 150,850 C 150,600 110,250 -30,44 | M 128,520 B 222,335,272,42 | i 272,42,85', 'ㄫ': 'W 0,315,870 | M 112,850 C 112,600 80,250 -40,44 | M 224,850 q 224,38 E 325', 'ㄘ': 'A 150,990 q 150,430 E 235 C 298,395 308,84 170,-60 | W 0,295,750', 'ㄙ': 'M 178,890 L 178,470 E 45 L 150,42 E 225 | M 250,250 r 112,-134'})

def FN(c, t):
    r = lambda k: round(t * k)
    if c == 'ㄚ':
        return f'Q 0,{t - 5} L 0,{t - 85} L 120,{t - 186} | Q 240,{t - 5} L 240,{t - 75} L 120,{t - 186} L 120,90 r 44,-52 E 250'
    if c == 'ㄛ':
        return f'W 0,300,{t - 130} | M 160,{t - 150} q 160,{r(0.58)} E 112 C 72,{r(0.45)} 40,{r(0.36)} 40,{r(0.25)} C 40,110 95,44 170,44 C 217,44 255,70 292,106'
    if c == 'ㄜ':
        return f'W 0,300,{t - 230} | A 155,{t} L 155,{r(0.58)} E 112 C 72,{r(0.47)} 40,{r(0.37)} 40,{r(0.26)} C 40,110 95,44 170,44 C 217,44 255,70 292,106'
    if c == 'ㄝ':
        return f'A 70,{t} L 70,155 L 235,42 E 305 | Q 236,{t - 20} L 236,{r(0.43)} r 40,-48 | W -35,345,{t - 300}'
    if c == 'ㄞ':
        return f'W 0,350,{t - 120} | Q 55,{r(0.67)} L 55,{r(0.45)} E 238 r 56,-67 L 294,90 r 40,-48 E 390 | M 196,{t - 138} C 196,{r(0.58)} 130,220 8,44'
    if c == 'ㄟ':
        return f'M 0,{t - 245} E 32 C 68,{t - 160} 112,{t - 155} 152,{t - 210} C 174,{t - 240} 188,{t - 242} 208,{t - 225} E 252 C 274,{r(0.56)} 300,250 346,42 E 415'
    if c == 'ㄠ':
        k = t / 990
        z = lambda v: round(v * k)
        return f'M 332,{t - 5} E 302 C 258,{z(895)} 208,{z(980)} 154,{z(920)} C 98,{z(862)} 55,{z(820)} 55,{z(740)} C 55,{z(670)} 115,{z(590)} 186,{z(490)} | M 266,{z(735)} C 300,{z(675)} 296,{z(590)} 256,{z(530)} C 192,{z(440)} 68,{z(350)} 44,190 L 145,42 E 235 | M 262,{z(330)} r 112,-134'
    if c == 'ㄡ':
        return f'M 0,{t - 145} C 26,{t - 123} 50,{t - 80} 108,{t - 100} C 156,{t - 115} 196,{t - 130} 228,{t - 95} C 228,{r(0.65)} 128,220 -28,40 | M 38,{r(0.667)} C 104,{r(0.55)} 165,290 226,40 E 292'
    if c == 'ㄥ':
        return f'A {round(t * 0.108)},{t} L 0,132 r 54,-65 L 165,67 E 245'
    if c == 'ㄦ':
        return f'A 80,{t - 10} C 76,{r(0.55)} 36,180 -44,44 | A 240,{t - 10} L 240,90 r 44,-52 E 360'
    return F(c, t)

def F(c, t=990, low=False, inner=False):
    n = t < 600
    if c == 'ㄚ':
        return f'Q 0,{t - 5} L 0,{t - 90} L 150,{t - 215} | Q 300,{t - 5} L 300,{t - 80} L 150,{t - 215} L 150,90 r 44,-52 E 290' if not n else f'Q 0,{t} L 0,{t - 65} L 140,{t - 182} | Q 280,{t} L 280,{t - 58} L 140,{t - 182} L 140,90 r 44,-52 E 276'
    if c == 'ㄛ':
        return 'W 0,395,430 | M 212,413 L 212,345 E 142 C 102,240 70,200 70,135 C 70,68 120,24 202,24 C 260,24 305,50 352,90' if n else f'W 0,360,{t - 130} | M 190,{t - 150} q 190,{round(t * 0.58)} E 138 C 90,{round(t * 0.45)} 45,{round(t * 0.36)} 45,{round(t * 0.25)} C 45,110 110,44 200,44 C 255,44 300,74 345,116'
    if c == 'ㄜ':
        return f'W 0,350,{t - 230} | A 185,{t} L 185,{round(t * 0.58)} E 138 C 90,{round(t * 0.47)} 45,{round(t * 0.37)} 45,{round(t * 0.26)} C 45,110 110,44 200,44 C 255,44 300,74 345,116'
    if c == 'ㄝ':
        return f'A 80,{t} L 80,170 L 285,42 E 365 | Q 270,{t - 20} L 270,{round(t * 0.43)} r 40,-48 | W -40,400,{t - 300}'
    if c == 'ㄞ':
        return 'W 0,400,450 | M 222,430 C 222,300 150,130 20,40 | Q 50,330 L 50,140 E 272 r 54,-65 L 326,84 r 38,-45 E 440' if n else f'W 0,420,{t - 120} | Q 60,{round(t * 0.67)} L 60,{round(t * 0.44)} E 285 r 62,-74 L 347,90 r 40,-48 E 455 | M 232,{t - 138} C 232,{round(t * 0.58)} 150,220 10,44'
    if c == 'ㄟ':
        return 'M 0,300 E 40 C 90,385 150,390 205,345 C 235,318 255,316 282,338 E 340 C 360,250 385,130 430,42 E 510' if n else f'M 0,{t - 250} E 40 C 85,{t - 160} 140,{t - 155} 190,{t - 210} C 215,{t - 240} 232,{t - 242} 255,{t - 222} E 310 C 335,{round(t * 0.56)} 365,250 420,42 E 500'
    if c == 'ㄠ':
        k = t / 990
        z = lambda v: round(v * k)
        return f'M 400,{t - 5} E 366 C 315,{z(895)} 255,{z(980)} 188,{z(920)} C 118,{z(862)} 62,{z(820)} 62,{z(740)} C 62,{z(670)} 135,{z(590)} 218,{z(490)} | M 310,{z(735)} C 350,{z(675)} 345,{z(590)} 296,{z(530)} C 220,{z(440)} 75,{z(350)} 50,190 L 165,42 E 265 | M 298,{z(330)} r 128,-153'
    if c == 'ㄡ':
        return f'M 0,{t - 150} C 30,{t - 125} 58,{t - 80} 127,{t - 100} C 183,{t - 115} 230,{t - 130} 267,{t - 90} C 267,{round(t * 0.65)} 150,220 -33,40 | M 43,{round(t * 0.667)} C 120,{round(t * 0.55)} 193,290 265,40 E 337'
    if c == 'ㄢ':
        return 'M 0,360 E 150 C 200,425 215,385 172,345 L 45,238 | A 0,490 q 0,185 E 150 C 222,235 235,0 52,-60~' if n else f'M 0,{t - 200} E 155 C 208,{t - 124} 226,{t - 178} 181,{t - 224} L 45,{t - 340} | A 0,{t} q 0,{round(t * 0.394)} E 156 C 232,{round(t * 0.394) + 55} 242,20 58,-55~'
    if c == 'ㄣ':
        return 'A 0,490 q 0,200 E 172 C 248,255 262,0 80,-60~' if n else f'A 0,{t} q 0,{round(t * 0.434)} E 184 C 266,{round(t * 0.434) + 60} 283,0 96,-60~'
    if c == 'ㄤ':
        return f'A 138,{t} L 138,{t - 60} C 138,{t - 210} 110,107 20,40 | W 0,305,{t - 125} | Q 222,{t - 190} q 222,40 E 328' if n else f'A 138,{t} L 138,{t - 105} C 138,{t - 345} 110,107 30,40 | W 0,305,{t - 155} | Q 222,{t - 325} q 222,40 E 328'
    if c == 'ㄥ':
        return f'A {(175 if not n else 150)},{t} L 0,132 r 58,-70 L 185,60 E 270'
    if c == 'ㄦ':
        return f'A 90,{t - 10} C 86,{round(t * 0.55)} 40,180 -50,44 | A 265,{t - 10} L 265,90 r 44,-52 E 390'
    if c == 'ㄧ':
        return f'Q 0,{t - (0 if t < 900 else 5)} q 0,40' + ('' if inner else ' E 108')
    if c == 'ㄩ':
        return f'Q 0,{t - (0 if t < 900 else 10)} L 0,120 L 80,40 | Q 164,{t - (0 if t < 900 else 10)} L 164,{40 + 70 * KX:.0f} E 80'
    if c == 'ㄩw':
        return f'Q 0,{t - 20} L 0,130 L 140,40 | Q 270,{t - 20} L 270,{40 + 109 * KX:.0f} E 140'
    if c == 'ㄨ':
        m = round((t + 40) / 2)
        return f'Q 185,{t - (0 if t < 900 else 15)} L 185,{m + 80} L 0,{m - 80} q 0,40 | Q 0,{t - (0 if t < 900 else 15)} L 0,{m + 80} L 185,{m - 80} q 185,40' + (' E 293' if low else '')
    if c == 'ㄨt':
        return 'Q 225,970 L 225,870 L 0,650 r 40,-48 | Q 18,970 L 18,870 L 232,600 E 310'

def tail(s, x, xe):
    if '~' not in s:
        return s
    e = float(s.split('~')[0].split()[-1].split(',')[0])
    d = max(230, x + e - xe)
    if KX > 1:
        n = [tuple(map(float, q.split(','))) for q in s.split('~')[0].split()[-2:]]
        k = (n[0][1] - n[1][1]) / (n[0][0] - n[1][0])
        y = n[1][1]
        return s.replace('~', f' C {e - 0.25 * d:.0f},{y - 0.25 * d * k:.0f} {e - 0.57 * d:.0f},-30 {e - d:.0f},-160')
    return s.replace('~', f' C {e - 0.25 * d:.0f},-98 {e - 0.57 * d:.0f},-15 {e - d:.0f},-160')

def arch(xe, h=0):
    w = xe - 150
    p = lambda f: round(150 + f * w)
    z = lambda v: v - h
    return f'M 74,{z(872)} L 74,{z(500)} N -30,-70 | M 74,{z(872)} E 150 C {p(0.14)},{z(1018)} {p(0.333)},{z(960)} {p(0.52)},{z(930)} C {p(0.726)},{z(896)} {p(0.89)},{z(895)} {xe},{z(958)}' + (f' | Q {p(0.42)},1035 L {p(0.42)},{z(962)}' if h else '')
_r = {}

def edges(P):
    b = P.bounds
    x0 = int(b[0]) - 10
    w = int(b[2] - x0) // 2 + 8
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} -1040 {w * 2} 1240"><rect x="{x0}" y="-1040" width="{w * 2}" height="1240" fill="#fff"/><path transform="scale(1,-1)" d="{nib.svgd(P)}"/></svg>'
    a = np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=w, output_height=620))).convert('L')) < 150
    a = a.reshape(124, 5, w).any(1)
    L = np.where(a.any(1), x0 + 2 * a.argmax(1), 9000.0)
    R = np.where(a.any(1), x0 + 2 * (w - a[:, ::-1].argmax(1)), -9000.0)
    return (L, R)

def near(A, n=2):
    return A

def shift(PL, PR, white, lo=30, hi=990):
    R = edges(PL)[1]
    L = edges(PR)[0]
    k = 3
    g = min((L[max(0, i - k):i + k + 1].min() - R[i] for i in range(124) if R[i] > -8000.0))
    rows = slice((1040 - hi) // 10, (1040 - lo) // 10)
    r = R[rows]
    l = L[rows]
    ok = (r > -8000.0) | (l < 8000.0)
    r = np.where(r < -8000.0, r[r > -8000.0].max() - 150, r)
    l = np.where(l > 8000.0, l[l < 8000.0].min() + 150, l)
    s = MIN - g
    d = np.sort(l - r)[:len(l) // 4]
    s = max(s, TIGHT - d.mean())
    while np.minimum(l - r + s, 170).mean() < white:
        s += 4
    return s

def mv(P, x):
    return P.transform(1, 0, 0, 1, x, 0)

def un(L):
    o = L[0]
    for p in L[1:]:
        o = op(o, p, PathOp.UNION)
    return o

def split(s):
    i = s[0] if s[0] in 'ㄅㄆㄇㄈㄉㄊㄋㄌㄍㄎㄏㄐㄑㄒㄓㄔㄕㄖㄗㄘㄙㄪㄫㄬ' else ''
    r = s[len(i):]
    m = r[0] if r and r[0] in 'ㄧㄨㄩ' else ''
    return (i, m, r[len(m):])
PARTS = {}
STAND = {'C 345,395 355,84 205,-60': 'C 338,400 352,190 212,44', 'C 298,395 308,84 170,-60': 'C 292,400 302,190 176,44', 'L 78,190 C 78,80 66,0 20,-60': 'L 78,235 C 78,150 60,95 4,44', 'C 215,620 150,150 -50,-60': 'C 215,640 150,230 -30,44', 'C 195,620 135,150 -50,-60': 'C 195,640 135,230 -30,44', 'N -45,-130': 'N -45,-15'}

def stand(p):
    for a, b in STAND.items():
        p = p.replace(a, b)
    return p

def block(s):
    i, m, f = split(s)
    if f == 'ㄟ' and (i and (not m) and (i not in 'ㄏㄬ') or (m == 'ㄨ' and (not i))):
        import ei
        return ei.bl(s)
    n = bool(i) + bool(m) + bool(f)
    three = n > 2 and (not (m == 'ㄨ' and i != 'ㄏ' and i))
    W3 = (46 if m == 'ㄩ' else 64) if n > 2 else 78
    if n == 1:
        if i:
            return ink(I[i]) if i in I else ink('W 0,430,930 | M 215,912 q 215,40 E 330') if i == 'ㄒ' else ink(arch(480, 135 if i == 'ㄬ' else 0))
        c = m or f
        return ink(tail(f'Q 0,970 L 0,130 L 160,40 | Q 310,970 L 310,{40 + 126 * KX:.0f} E 160' if c == 'ㄩ' else F(c, low=True), 0, -9000.0 if 0 else -260))
    T = 805 if i == 'ㄏ' else 675 if i == 'ㄬ' else 990
    items = []
    if i in I:
        items.append((stand if f and f in 'ㄢㄣ' else str)(IN.get(i, I[i]) if three else I[i]))
    if i == 'ㄒ':
        items.append('M 112,912 q 112,40')
    if i == 'ㄏ':
        items.append('M 74,872 L 74,500 N -30,-70')
    if i == 'ㄬ':
        items.append('M 74,737 L 74,365 N -30,-70')
    if m == 'ㄨ' and i and f and (i != 'ㄏ'):
        items.append(('ㄨt', f))
    else:
        if m:
            items.append(F('ㄩw' if m == 'ㄩ' and (not f) and (i != 'ㄒ') else m, 785 if i == 'ㄒ' else T, low=not f, inner=bool(f)))
        if f:
            items.append((FN if three else F)(f, T))
    xs = [0]
    acc = [ink(items[0].replace('~', ''))] if not isinstance(items[0], tuple) else []
    for it in items[1:]:
        if isinstance(it, tuple):
            u = ink(F('ㄨt'))
            p0 = F(it[1], 490)
            q = ink(p0.split('~')[0])
            b = q.bounds
            cx = (b[0] + b[2]) / 2
            dx = round(128 * KX - cx) if it[1] not in 'ㄛ' else round(-80 * KX)
            P = un([u, mv(q, dx)])
            LOW = (u, mv(q, dx))
        else:
            p0 = it
            dx = 0
            P = ink(it.split('~')[0])
        x = round(shift(un(acc), P, W3))
        if '~' in p0:
            P = un(([u] if isinstance(it, tuple) else []) + [mv(ink(tail(p0, x + dx, max(410 if i == 'ㄐ' else 100, 0.21 * (x + dx + 250)))), dx)])
        acc.append(mv(P, x))
        xs.append(x + dx)
    o = un(acc)
    b = o.bounds
    PARTS[s] = acc
    if i == 'ㄒ':
        e = xs[-1] - (178 if f else -110)
        l = edges(acc[-1])[0]
        o = op(o, inkA(f'W 0,{round(e)},930'), PathOp.UNION)
    if i == 'ㄏ':
        o = op(o, ink(arch(round(b[2] - 45))), PathOp.UNION)
    if i == 'ㄬ':
        o = op(o, ink(arch(max(round(b[2] - 45), 400), 135)), PathOp.UNION)
    return o
