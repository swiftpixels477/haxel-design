import sys, os, json; sys.path.insert(0,'/workspace/haxel-brand/final/src')
from logo import *; import cairosvg
K='/workspace/haxel-brand/deliver/final-brand-kit'
VAR={'fullcolour':(BLUE,INK,None),'white-on-blue':(WHITE,WHITE,BLUE),'ink':(INK,INK,None),'black':(BLACK,BLACK,None),'white':(WHITE,WHITE,None)}
# PNG plan: (base dimension type, base px, large px)
PNG={'horizontal':('h',40,2400),'stacked':('w',160,1600),'icon':('h',48,1024),'wordmark':('h',24,2400)}
def out(*a):
    p=os.path.join(K,*a); os.makedirs(os.path.dirname(p),exist_ok=True); return p
def render(s,path,w=None,h=None):
    cairosvg.svg2png(bytestring=s.encode(),write_to=path,output_width=w,output_height=h)
def run():
    for lay,fn in LAYOUTS.items():
        parts=fn()
        for v,(ic,wc,bg) in VAR.items():
            if lay=='wordmark' and v=='fullcolour': wc=BLUE
            name=f'haxel-{lay}-{v}'
            # svg with a sensible default display size
            dt,base,big=PNG[lay]
            s,vb=svg(parts,ic,wc,bg=bg,**({'height':base*4} if dt=='h' else {'width':base*2}))
            open(out('logo',lay,'svg',name+'.svg'),'w').write(s)
            cairosvg.svg2pdf(bytestring=s.encode(),write_to=out('logo',lay,'pdf',name+'.pdf'))
            for m in (1,2,3):
                kw={'h':base*m} if dt=='h' else {'w':base*m}
                tag=f'{dt}{base}@{m}x'
                render(s,out('logo',lay,'png',f'{name}-{tag}.png'),**kw)
            render(s,out('logo',lay,'png',f'{name}-{big}px.png'),**({'h':big} if lay=='icon' else {'w':big}))
    # small-size icon variant (16-24 px): wider slots, no hub hole
    parts=icononly(small=True)
    for v,(ic,wc,bg) in VAR.items():
        name=f'haxel-icon-small-{v}'
        s,vb=svg(parts,ic,wc,bg=bg,pad=X if bg else 0,height=96)
        open(out('logo','icon-small-16-24px','svg',name+'.svg'),'w').write(s)
        cairosvg.svg2pdf(bytestring=s.encode(),write_to=out('logo','icon-small-16-24px','pdf',name+'.pdf'))
        for px in (16,20,24): render(s,out('logo','icon-small-16-24px','png',f'{name}-{px}px.png'),h=px)
def app_ui():
    # the four lockups the app UI team uses, saved at the top of /logo
    for lay in ('horizontal','stacked'):
        for v,(ic,wc) in {'colour':(BLUE,INK),'white':(WHITE,WHITE)}.items():
            s,vb=svg(LAYOUTS[lay](),ic,wc,**({'height':160} if lay=='horizontal' else {'width':320}))
            open(out('logo',f'haxel-lockup-{lay}-{v}.svg'),'w').write(s)
if __name__=='__main__': run(); app_ui(); print('ok')
