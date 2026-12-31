import os
import ex4, letters, inspect
from ex4 import *
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'letters.py')).read()
way0 = letters.way

def row(cs, w, H=330):
    letters.way = w
    r = ln3(cs, H, (-940, 1250), 70)
    letters.way = way0
    return r
