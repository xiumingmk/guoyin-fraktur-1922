import sys, uharfbuzz as hb, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
L = ['ㄨㄣㄒㄧㄛㄕ ㄈㄚㄧㄣㄒㄧㄛ ㄕㄥㄩㄣㄒㄧㄛ', 'ㄏㄨㄟㄏㄨㄚ ㄒㄩㄝ ㄏㄠ ㄍㄡ ㄏㄞ ㄊㄟ ㄑㄧㄩ', 'ㄒㄧㄢㄔㄥ ㄧㄡㄔㄤ ㄕㄥㄔㄢ ㄌㄧㄓㄢ ㄅㄟㄐㄧㄥ', 'ㄎㄨㄞ ㄊㄧㄢ ㄑㄩㄢ ㄔㄤ ㄖㄣ ㄇㄛ ㄗㄞ ㄅㄛ']

def shape(p, t, d='ltr'):
    fo = hb.Font(hb.Face(hb.Blob.from_file_path(p)))
    b = hb.Buffer()
    b.add_str(t)
    b.guess_segment_properties()
    b.direction = d
    hb.shape(fo, b)
    return b
