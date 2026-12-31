"""Write author, licence and version into the five fonts of out/fonts and save them as .ttf and .woff2 in ../fonts"""
import os
from fontTools.ttLib import TTFont
WHO='樺修朙 Maxim Klyashtornyy'; CR=f'Copyright (c) 2026 {WHO}'
MIT=CR+'''

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.'''
CREDIT='Inspired by the 美術體 in 國音字母書法體式 (中華書局, 1922).'
HOW='Every stroke was written in code by Claude Opus 5.6, moving a simulated flat-nib pen held at a fixed angle, like a real Fraktur scribe. The pointed tops and feet were then drawn by hand-set curves. No outline was traced or copied from another font. Directed and chosen letter by letter by 樺修朙.'
WHAT={'guoyin-fraktur-1922':'The letters of 注音, with the letters for Taiwanese and Cantonese and the tone marks.','guoyin-fraktur-1922-blocks':'Mandarin syllables of 注音 as blocks.','guoyin-fraktur-1922-blocks-cantonese':'Cantonese and Mandarin syllables of 注音 as blocks.','guoyin-fraktur-1922-blocks-hokkien':'Hokkien (Taiwanese) and Mandarin syllables of 注音 as blocks.','guoyin-fraktur-1922-blocks-hakka':'Hakka and Mandarin syllables of 注音 as blocks.'}
def stamp(src,dst,n):
    f=TTFont(src); N=f['name']
    for i in (0,9,10,13,14): N.removeNames(nameID=i)
    for i,t in {0:CR,9:WHO,10:f'{WHAT[n]} {CREDIT} {HOW}',13:'MIT License\n\n'+MIT,14:'https://opensource.org/license/mit'}.items(): N.setName(t,i,3,1,0x409)
    for r in list(N.names):
        if r.nameID==5: r.string='Version 1.000'
        if r.nameID==3: r.string=str(r).split(';')[0]+';1.0'
    f['head'].fontRevision=1.0; o=f['OS/2']; o.fsSelection|=64; o.achVendID='NONE'
    from fontTools.ttLib import newTable; f['gasp']=newTable('gasp'); f['gasp'].version=1; f['gasp'].gaspRange={65535:15}
    f.flavor=None; f.save(dst+'.ttf'); f.flavor='woff2'; f.save(dst+'.woff2')
if __name__=='__main__':
    for d in ('desktop','web'): os.makedirs('../fonts/'+d,exist_ok=True)
    for n in WHAT:
        stamp('out/fonts/'+n+'.ttf','out/'+n,n); ps=str(TTFont('out/'+n+'.ttf')['name'].getName(6,3,1,0x409))
        os.replace('out/'+n+'.ttf',f'../fonts/desktop/{ps}.ttf'); os.replace('out/'+n+'.woff2',f'../fonts/web/{n}.woff2'); print(n)
