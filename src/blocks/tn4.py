import tn2, nib
from tn2 import *
from PIL import ImageDraw, ImageFont
TN.update({'ˉ': 'W 0,280,720', 'ˊ': 'Q 130,850 L 130,800 C 130,720 90,640 0,570', 'ˇ': 'M -56,703 E 0 r 100,-119 E 250', 'ˋ': 'M -56,763 E 10 C 50,770 110,690 180,630', '˙': 'M -34,731 E 0 r 66,-79 E 100', '˪': 'Q 40,860 L 40,650 r 30,-36 L 150,614 E 220', '˫': 'Q 40,870 q 40,540 | M 40,694 L 160,694 E 240'})
om = tn2.mark
W0 = nib.W

def mk(s):
    nib.W = 100.0
    a = om(s)
    nib.W = W0
    return a
tn2.mark = mk
