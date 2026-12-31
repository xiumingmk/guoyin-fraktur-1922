import ex2, nib
from ex2 import *
X.update({'ㆣ': S['ㄍ'].replace('L 458,42 E 532', 'L 470,28') + ' | ' + rr(430, 250, 650, 179, 470), 'ㆥ': 'A 90,790 L 90,170 L 300,42 | W -40,430,520 | ' + rr(230, 220, 470, 185, 300), 'ㆧ': 'W 10,410,670 | M 290,652 L 50,170 r 88,-104 L 300,62 | ' + rr(230, 210, 470, 205, 300), 'ㆫ': S['ㄨ'].replace('L 412,182 L 412,90 r 44,-52 E 546', 'L 380,212 L 420,42') + ' | ' + rr(390, 250, 610, 201, 420), 'ㆯ': 'M 470,786 E 432 C 370,702 300,786 220,732 C 140,680 72,640 70,576 C 70,522 160,460 256,370 | M 366,584 C 410,534 404,464 350,418 C 260,344 80,290 56,168 L 192,42 L 340,42 | ' + rr(330, 240, 550, 218, 340), 'ㄯ': 'W 30,440,670 L 100,440 L 100,90 r 44,-52 | M 100,330 B 280,440,330,42 | i 330,42,80'})
SM = {'ㆴ': 'ㄅ', 'ㆵ': 'ㄉ', 'ㆶ': 'ㄎ', 'ㆷ': 'ㄏ', 'ㆻ': 'ㄍ'}

def small(c, z=0.6, w=100.0):
    W0 = nib.W
    nib.W = w
    s = letters.way(S[SM[c]], z, z)
    P = nib.write(s)
    nib.W = W0
    return P

def glyph(c):
    return small(c) if c in SM else nib.write(letters.way(X.get(c) or S[c]))

def ln3(cs, H=300, vb=(-940, 1260), g=110):
    x = 0
    o = ''
    for c in cs:
        P = glyph(c)
        q = P.bounds
        o += f'<path transform="translate({x - q[0]:.0f},0) scale(1,-1)" d="{nib.svgd(P)}"/>'
        x += q[2] - q[0] + g
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {vb[0]} {x} {vb[1]}"><rect y="{vb[0]}" width="{x}" height="{vb[1]}" fill="#fff"/>{o}</svg>'.encode(), output_height=H))).convert('L')
