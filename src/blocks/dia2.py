from dia1 import *

def var(h, l=0, r=0, t=0, yc=-37, stem=-38):
    a, b = (0.6428 * h, 0.766 * h)
    s = src
    n = 0.8391
    q1 = 'M((x-32, y)); Lt((x+30, y-74))'
    q2 = 'M((x-30, y+74)); Lt((x+32, y)); d = (v[0]+32, v[1])'
    st = 'M((x, y-38)); d = (v[0], v[1]-38)'
    assert st in s
    p = f'M((x-{a:.1f}+{t}, y+{yc}+{b:.1f}+{t * n:.1f})); Lt((x-{a:.1f}-{l}, y+{yc}+{b:.1f}-{l * n:.1f})); Lt((x-{a:.1f}, y+{yc}+{b:.1f})); Lt((x+{a:.1f}, y+{yc}-{b:.1f})); Lt((x+{a:.1f}+{r}, y+{yc}-{b:.1f}+{r * n:.1f}))'
    if not l and (not t):
        p = p.replace(p[:p.index('; Lt((x-') + 0], f'M((x-{a:.1f}, y+{yc}+{b:.1f}))', 1).replace(f'; Lt((x-{a:.1f}-0, y+{yc}+{b:.1f}-0.0)); Lt((x-{a:.1f}, y+{yc}+{b:.1f}))', '', 1)
    s = s.replace(q1, p).replace(st, f'M((x, y+{stem})); d = (v[0], v[1]+{stem})').replace(q2, f'M((x-{a:.1f}, y+37+{b:.1f})); Lt((x+{a:.1f}, y+37-{b:.1f})); d = (v[0]+{a:.1f}, v[1]+37-{b:.1f})')
    m = {'__name__': 'lv'}
    exec(compile(s, 'lv', 'exec'), m)
    return m['way']
