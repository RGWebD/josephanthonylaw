"""Redraw of Joe Anthony's real nameplate logo (ATTORNEY / rule / JOE ANTHONY on a dark plaque) as clean vector.
Letters: Cinzel (Trajan-style caps, closest free match to the original), converted to paths with fontTools."""
import os, io, cairosvg
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=f'{R}/brand'; os.makedirs(B,exist_ok=True)
FONTS={}
def font(w):
    if w not in FONTS: FONTS[w]=instancer.instantiateVariableFont(TTFont(f'{R}/fonts/src_Cinzel.ttf'),{'wght':w})
    return FONTS[w]
def text_path(txt,x,y_base,cap_h,w=500,track=0.0,width=None):
    """returns (d, x0, x1). cap_h in px; track in em; width forces total ink width (scales x)"""
    f=font(w); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    capu=f['OS/2'].sCapHeight or 700; s=cap_h/capu
    adv=[]; cur=0; parts=[]
    for ch in txt:
        g=cmap.get(ord(ch)); 
        if ch==' ': cur+=gs[g].width+track*upm; continue
        parts.append((g,cur)); cur+=gs[g].width+track*upm
    # ink bounds
    xs=[]
    for g,ox in parts:
        bp=BoundsPen(gs); gs[g].draw(bp)
        if bp.bounds: xs+= [ox+bp.bounds[0], ox+bp.bounds[2]]
    ink0,ink1=min(xs),max(xs); sx=s; extra=0
    if width is not None and len(parts)>1: extra=(width/s-(ink1-ink0))/(len(parts)-1)
    d=''
    for i,(g,ox) in enumerate(parts):
        ox=ox+i*extra
        sp=SVGPathPen(gs); tp=TransformPen(sp,(sx,0,0,-s,x+(ox-ink0)*sx,y_base)); gs[g].draw(tp); d+=sp.getCommands()
    return d, x, x+(ink1-ink0+extra*(len(parts)-1))*sx
CREAM='#EEE9D6'; INK='#0E0D0D'; BRASS='#C9A24A'; GREEN='#123D30'
def wordmark(fg,rule=None,ox=0,oy=0):
    a,_,_=text_path('ATTORNEY',ox+92,oy+86,33,w=500,width=863)
    j,_,_=text_path('JOE ANTHONY',ox+66,oy+196,72,w=500,width=884)
    r=f'<rect x="{ox+86}" y="{oy+101}" width="864" height="2.4" fill="{rule or fg}" opacity="{0.55 if rule is None else 1}"/>'
    return f'<g fill="{fg}"><path d="{a}"/><path d="{j}"/></g>{r}'
def plaque(face=INK,fg=CREAM,edge=True):
    grad=f'''<defs><linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2827"/><stop offset=".5" stop-color="{face}"/><stop offset="1" stop-color="#1b1a19"/></linearGradient>
<linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9CF8A"/><stop offset=".45" stop-color="{BRASS}"/><stop offset="1" stop-color="#8A6A27"/></linearGradient></defs>'''
    e=f'<rect x="2" y="2" width="1016" height="256" rx="16" fill="url(#br)"/>' if edge else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 260">{grad}{e}<rect x="9" y="9" width="1002" height="242" rx="11" fill="url(#pf)"/>{wordmark(fg,ox=-8,oy=0)}</svg>'
def flat(fg,rule=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 30 940 200">{wordmark(fg,rule)}</svg>'
def mark(bg=INK,fg=CREAM,edge=True,size=512):
    d,x0,x1=text_path('JA',0,330,230,w=700)
    wdt=x1-x0; d,_,_=text_path('JA',(512-wdt)/2,345,230,w=700)
    e=f'<rect x="8" y="8" width="496" height="496" rx="70" fill="url(#br)"/>' if edge else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9CF8A"/><stop offset=".45" stop-color="{BRASS}"/><stop offset="1" stop-color="#8A6A27"/></linearGradient></defs>{e}<rect x="{30 if edge else 0}" y="{30 if edge else 0}" width="{452 if edge else 512}" height="{452 if edge else 512}" rx="{52 if edge else 80}" fill="{bg}"/><rect x="110" y="410" width="292" height="9" fill="{BRASS}"/><path d="{d}" fill="{fg}"/></svg>'''
def png(svg,out,w):
    cairosvg.svg2png(bytestring=svg.encode(),write_to=out,output_width=w); return out
assets={'logo-plaque':plaque(),'logo-plaque-green':plaque(face=GREEN),'logo-cream':flat(CREAM,BRASS),'logo-ink':flat(INK,BRASS),'logo-onecolor-white':flat('#ffffff'),'logo-onecolor-black':flat('#000000'),'mark':mark(),'mark-flat':mark(edge=False)}
for k,s in assets.items():
    open(f'{B}/{k}.svg','w').write(s)
    png(s,f'{B}/{k}.png',1200 if k.startswith('logo') else 512)
    Image.open(f'{B}/{k}.png').save(f'{B}/{k}.webp',quality=92)
for n in (16,32,48,180,192,512): png(assets['mark-flat' if n<=48 else 'mark'],f'{B}/favicon-{n}.png',n)
Image.open(f'{B}/favicon-48.png').save(f'{B}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
print('ok',sorted(os.listdir(B)))
