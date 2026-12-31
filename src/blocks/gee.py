import sys, io
import sysm, nib, letters, cairosvg
from PIL import Image, ImageOps
S = sysm.S

def two(f, d):
    return f(0) + ' | ' + f(d)

def mk(neck, bx, by, ex, ey, ban, ban2, foot, d):
    nx, ny = neck

    def f(o):
        p = lambda x, y: f'{x + o},{y}'

        def B(b, dx=0, dy=0):
            return ' '.join((c if isinstance(c, str) else p(nx + dx + c[0], ny + dy + c[1]) for c in b))
        s = 'M ' + p(nx, ny) + ' ' + B(ban)
        s += ' | M ' + p(nx + 6, ny - 30) + ' ' + B(ban2)
        s += ' | M ' + p(nx, ny) + ' L ' + p(bx, by) + ' ' + foot(p, ex, ey)
        return s
    return two(f, d)
ban = ['C', (30, 34), (74, 30), (112, 14), 'C', (140, 2), (166, 8), (196, 38), 'L', (236, 71.6)]
ban2 = ['C', (40, -34), (84, -44), (120, -30), 'C', (150, -16), (170, 14), (196, 38)]
f1 = lambda p, ex, ey: f'L {p(ex, ey)} r 44,-52 E {ex + 134:.0f}'.replace(f'E {ex + 134:.0f}', 'E ' + p(ex + 134, 0).split(',')[0])
f2 = lambda p, ex, ey: f'L {p(ex - 14, ey + 90)} C {p(ex - 6, ey + 40)} {p(ex + 16, ey - 18)} {p(ex + 50, ey - 48)} E ' + p(ex + 140, 0).split(',')[0]
V = {'A': mk((160, 690), 60, 500, 136, 94, ban, ban2, f1, 236), 'B': mk((140, 690), 56, 520, 136, 94, ban, ban2, f2, 226), 'C': mk((130, 700), 50, 520, 146, 94, ban, ban2, f1, 226), 'now': S['ㄍ']}
