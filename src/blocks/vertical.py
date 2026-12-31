from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
import copy
f = TTFont('out/letters/guoyin-fraktur-1922.ttf')
g = f['glyf']
H = f['hmtx']
V = f['vmtx']
cm = f.getBestCmap()
order = list(f.getGlyphOrder())
OLD = {}
[OLD.update(s.mapping) for l in f['GSUB'].table.LookupList.Lookup for s in l.SubTable]
tw = {}
sh = {}
for n in sorted({n for n in cm.values() if n != 'space'}):
    if n in OLD:
        m = OLD[n]
        a = V[m][0]
        d = round((a - H[m][0]) / 2)
        c = g[m].coordinates
        c.translate((d, 0))
        g[m].recalcBounds(g)
        H[m] = (a, g[m].xMin)
        sh[m] = d
        continue
    a, o = V[n]
    d = round((a - H[n][0]) / 2)
    q = TTGlyphPen(g.glyphs)
    q.addComponent(n, (1, 0, 0, 1, d, 0))
    m = n + '.vert'
    order.append(m)
    g.glyphs[m] = q.glyph()
    g.glyphs[m].recalcBounds(g)
    H[m] = (a, g[m].xMin)
    V[m] = (a, o)
    tw[n] = m
    sh[m] = d
f.setGlyphOrder(order)
g.glyphOrder = order
f['maxp'].numGlyphs = len(order)
for l in f['GSUB'].table.LookupList.Lookup:
    for s in l.SubTable:
        s.mapping.update(tw)
T = f['GPOS'].table.LookupList.Lookup
s = T[1].SubTable[0]
B = s.BaseCoverage.glyphs
R = s.BaseArray.BaseRecord
rec = dict(zip(B, R))
for m in s.MarkCoverage.glyphs:
    s.MarkArray.MarkRecord[s.MarkCoverage.glyphs.index(m)].MarkAnchor.XCoordinate += sh[m]
for n, r in list(rec.items()):
    m = tw.get(n, n)
    q = copy.deepcopy(r)
    for a in q.BaseAnchor:
        a.XCoordinate += sh.get(m, 0)
    rec[m] = q
s.BaseCoverage.glyphs = sorted(rec, key=order.index)
s.BaseArray.BaseRecord = [rec[n] for n in s.BaseCoverage.glyphs]
s.BaseArray.BaseCount = len(rec)
for s in T[2].SubTable:
    assert s.Format == 1
    P = dict(zip(s.Coverage.glyphs, s.PairSet))
    for ps in P.values():
        for r in ps.PairValueRecord:
            r.SecondGlyph = tw.get(r.SecondGlyph, r.SecondGlyph)
        ps.PairValueRecord.sort(key=lambda r: order.index(r.SecondGlyph))
    P = {tw.get(k, k): v for k, v in P.items()}
    s.Coverage.glyphs = sorted(P, key=order.index)
    s.PairSet = [P[k] for k in s.Coverage.glyphs]
if 'GDEF' in f and f['GDEF'].table.GlyphClassDef:
    f['GDEF'].table.GlyphClassDef.classDefs.update({m: 1 for m in tw.values()})
f.save('out/fonts/guoyin-fraktur-1922.ttf')
