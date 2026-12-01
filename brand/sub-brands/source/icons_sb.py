import sys; sys.path.insert(0,'/workspace/haxel-brand/subbrands/src')
from sb import *
import icons as I
def disc(fg,scale=0.68,cx=500,cy=500,small=False): return I.sym_g(small,fg,scale,cx,cy)
# Direction A: master icon unchanged, colour-coded tiles
A={'customer':(BLUE,WHITE),'rider':(INK,SPARK),'vendor':(MIST,BLUE),'admin':(WHITE,INK)}
def tileA(k,small=False,shape='square'):
    bg,fg=A[k]
    edge='' if k!='admin' else '<rect x="6" y="6" width="988" height="988" fill="none" stroke="#0B1030" stroke-opacity=".14" stroke-width="12"/>'
    if shape=='rounded':
        r=f'<rect width="1000" height="1000" rx="225" fill="{bg}"/>'
    else: r=f'<rect width="1000" height="1000" fill="{bg}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{r}{edge}{disc(fg,small=small)}</svg>'
# Direction B: icon modifiers + colour swaps
def tileB(k,small=False):
    if k=='customer': return tileA('customer',small)
    if k=='rider':
        bg,fg=SPARK,WHITE
        lines=''.join(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{fg}" stroke-width="{56 if not small else 70}" stroke-linecap="round"/>' for x0,x1,y in [(150,290,395),(95,290,500),(150,290,605)])
        g=lines+disc(fg,0.6,cx=590)
    elif k=='vendor':
        bg,fg=INK,WHITE
        # awning: band + 4 scallops
        aw=f'<rect x="230" y="170" width="540" height="70" rx="18" fill="{fg}"/>'+''.join(f'<path d="M{230+i*135} 236 a67.5 67.5 0 0 0 135 0 Z" fill="{fg}"/>' for i in range(4))
        g=aw+disc(fg,0.5,cy=625)
    else:
        bg,fg=MIST,INK
        c=''.join(f'<path d="{d}" fill="none" stroke="{fg}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>' for d in ['M170 300 V200 Q200 170 300 170 H300'.replace('Q200 170 300 170 H300','H300'),'M700 170 H830 V300','M830 700 V830 H700','M300 830 H170 V700'])
        g=c+disc(fg,0.58)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000"><rect width="1000" height="1000" fill="{bg}"/>{g}</svg>'
