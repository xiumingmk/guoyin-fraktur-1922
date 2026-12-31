"""each syllable with each mark, both directions: exactly one glyph; and no mark nearer than 10 units to its block"""
import uharfbuzz as hb, sys, pathops; sys.path.insert(0,'blocks'); from syllables import mandarin,hakka,cantonese,hokkien
from fontTools.ttLib import TTFont; from fontTools.pens.transformPen import TransformPen
for n in(sys.argv[1:] or ('','-cantonese','-hakka','-hokkien')):
    p=f'out/fonts/guoyin-fraktur-1922-blocks{n}.ttf'; h=hb.Font(hb.Face(hb.Blob.from_file_path(p))); f=TTFont(p); g=f['glyf']; gs=f.getGlyphSet(); order=f.getGlyphOrder(); bad=[]; near=[]; k=0; done=set()
    for s in sorted({'':mandarin()[0],'-cantonese':cantonese(),'-hakka':hakka(),'-hokkien':hokkien()}[n]):
        for t in ('','ˉ','ˊ','ˇ','ˋ','˙','˪','˫','ˆ'):
            for d in('ltr','ttb'):
                u=hb.Buffer(); u.add_str(s+t); u.direction=d; u.script='Bopo'; hb.shape(h,u); k+=1
                if len(u.glyph_infos)!=1: bad.append((s+t,d)); continue
                if not t: continue
                G=order[u.glyph_infos[0].codepoint]
                if G in done: continue
                done.add(G); c=g[G].components; assert len(c)==2
                P=pathops.Path(); gs[c[0].glyphName].draw(TransformPen(P.getPen(glyphSet=gs),(1,0,0,1,c[0].x,c[0].y)))
                b=g[c[1].glyphName]; pts=[(x+c[1].x,y+c[1].y) for x,y in b.getCoordinates(g)[0]]
                for dx,dy in((10,0),(-10,0),(0,10),(0,-10)):
                    Q=pathops.Path(); gs[c[1].glyphName].draw(TransformPen(Q.getPen(glyphSet=gs),(1,0,0,1,c[1].x+dx,c[1].y+dy)))
                    if abs(pathops.op(P,Q,pathops.PathOp.INTERSECTION).area)>1: near.append((s+t,d)); break
    print(n or 'mandarin',k,'not one glyph',len(bad),bad[:8],'too near',len(near),near[:12],flush=True)
