import os
import ex3
OLD = dict(ex3.X)
import ex4
from ex4 import *
from dia2 import row, way0
from rg1 import bowl
from av4 import pushes
OLD = {c: OLD[c] for c in 'ㆮㆨㆢㆡㆩㆪ'}
import re
OLD['ㆮ'] = re.search("X\\['ㆮ'\\] = '([^']*)'", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ex4.py')).read()).group(1) + lr(250, 190, -150)
NEW = {'ㆢ': 'Q 60,665 q 60,330 E 300 | Q 300,780 q 300,-150 | ' + bowl(300, 228, -105, 236), 'ㆡ': 'W 10,450,670 C 450,570 444,420 350,320 | i 350,320,60 | Q 96,540 q 96,-90 | ' + bowl(96, 290, -55, 236), 'ㆮ': 'W -10,530,670 | Q 40,520 L 40,330 r 40,-48 E 380 L 460,470 q 460,38 E 600 | M 250,652 q 250,-150 | ' + bowl(250, 240, -105, 236), 'ㆨ': X['ㆨ'], 'ㆩ': 'Q 40,665 L 40,500 L 226,360 | Q 412,665 L 412,516 L 226,360 q 226,-150 | ' + bowl(226, 240, -105, 236), 'ㆪ': 'Q 230,665 q 230,38 | ' + bowl(230, 430, 84, 236), 'ㆳ': 'Q 230,665 q 230,38 | ' + bowl(230, 430, 84, 236)}
