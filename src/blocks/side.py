import can
from can import *
EN = {'ㄇ': full('ㄇ', 990, False, True), 'ㄫ': I['ㄫ'], 'ㄋ': I['ㄋ'], 'ㄆ': I['ㄆ'], 'ㄊ': I['ㄊ'], 'ㄎ': I['ㄎ'], 'ㄨ': F('ㄨ', 990, low=True)}
VO = {'ㆿ': 'Q 90,930 L 88,800 C 82,560 45,200 -45,44 | Q 235,985 L 237,850 C 246,520 290,190 372,42 E 440'}

def sb(s):
    v, e = s
    p = ink(VO.get(v) or full(v, 990, False, False))
    q = ink(EN[e])
    x = round(shift(p, q, 78))
    PARTS[s] = [p, mv(q, x)]
    return un(PARTS[s])
SS = [v + e for v in 'ㄚㆿㄛㄝㆾㄧㄨㄩ' for e in 'ㄇㄋㄫㄆㄊㄎㄨ' if v + e in CF and v + e != 'ㄧㄨ']
