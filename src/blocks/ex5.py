import os
import re, sys
import ex4, tn8, tn2, ex3, letters, nib, soft
from ex4 import *
from pk2 import C9
way, wr = soft.make(soft.PP)
letters.way = way
nib.write = wr
S.update(soft.N)
import rg4
X.update(rg4.NEW)
fix = lambda v: re.sub('L (-?[\\d.]+),90 r 44,-52', 'q \\1,38', v)
X['ㄮ'] = X['ㄮ'].replace('M 186,850 r 76,-90', 'D 222,812')
for c in X:
    X[c] = fix(X[c])
X.update(eval(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ex5_fix.py')).read()))
S['small t'] = S['ㄉ'].replace('C 130,660 124,530 90,424', 'L 129,600 C 126,540 116,490 90,424')
ex3.SM['ㆵ'] = 'small t'
TM = {**tn4.TN, 'ˊ': 'Q 130,850 L 130,745 C 130,680 90,630 0,570', 'ˋ': '~M', 'ˆ': C9, '˙': 'D 33,692'}
tn2.mark = tn8.mk
ex4.tn2.mark = tn8.mk
ex4.TN.clear()
ex4.TN.update(TM)
tn8.TN = ex4.TN
