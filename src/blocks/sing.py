import subprocess, os, json, re
NW = 92.0
TALL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tall.json')))

def glyph(c, k=1.28, SB=85):
    global F
    from fontTools.ttLib import TTFont
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    if 'F' not in globals():
        F = TTFont('out/single/guoyin-fraktur-1922.ttf')
    gs = F.getGlyphSet()
    n = F.getBestCmap()[ord(c)]
    r = DecomposingRecordingPen(gs)
    gs[n].draw(r)
    if c in TALL:
        import pathops
        from fontTools.pens.cu2quPen import Cu2QuPen
        q = pathops.Path()
        o = q.getPen()
        r = DecomposingRecordingPen(gs)
        z = Cu2QuPen(r, 0.4, all_quadratic=True)
        for v, a in TALL[c]:
            getattr(o, v)(*[tuple(p) for p in a])
        q.draw(z)
    P = [p for _, a in r.value for p in a if p]
    x0 = min((p[0] for p in P)) * k
    x1 = max((p[0] for p in P)) * k
    h = [p[0] * k for p in P if p[1] * k > 300]
    dx = SB - x0
    p = TTGlyphPen(None)
    r.replay(TransformPen(p, (k, 0, 0, k, dx, 0)))
    return (p.glyph(), round(x1 - x0 + 2 * SB), round((min(h) + max(h)) / 2 + dx))
